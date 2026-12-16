"""End-to-end tutorial 08 through a real Mockoon process, HTTP/WS and the API."""

# ruff: noqa: E402
import asyncio
import json
import shutil
import socket
import subprocess
import sys
import time
from decimal import Decimal
from pathlib import Path

import httpx
import mongomock
import pytest
from fastapi.testclient import TestClient

ROOT = Path(__file__).resolve().parents[1]
API = ROOT.parent / "candlelab-api"
sys.path.insert(0, str(API))
from candlelab.api import create_app
from candlelab.application.arbitrage_collection import ArbitrageCollector
from candlelab.config import Settings
from candlelab.domain.engine import simulate
from candlelab.domain.errors import AppError
from candlelab.domain.external_sources import SpotCollectionRequest
from candlelab.infrastructure.store import MongoStore

REFERENCE = json.loads(
    (
        ROOT / "tutorial_estrategias_cripto_candles/data/arbitragem-data-03.json"
    ).read_text()
)


@pytest.fixture
def provider(tmp_path, request):
    assert shutil.which("mockoon-cli"), "Install Mockoon CLI 9+"
    sock = socket.socket()
    sock.bind(("127.0.0.1", 0))
    port = sock.getsockname()[1]
    sock.close()
    data = json.loads((ROOT / "docs/mockoon/arbitragem.json").read_text())
    corruption = getattr(request, "param", None)
    if corruption == "bad_ws":
        bucket = data["data"][1]
        samples = json.loads(bucket["value"])
        samples[str(REFERENCE[-1]["open_time_ms"])]["tick"]["b"] = "1"
        bucket["value"] = json.dumps(samples)
    elif corruption == "bad_manifest":
        data["routes"][0]["responses"][0]["body"] = json.dumps(
            {"synthetic": True, "symbol": "BTCUSDT", "replay": {}}
        )

    def start(environment):
        path = tmp_path / "mockoon.json"
        path.write_text(json.dumps(environment))
        log = (tmp_path / "mockoon.log").open("w+")
        process = subprocess.Popen(
            [
                "mockoon-cli",
                "start",
                "--data",
                str(path),
                "--port",
                str(port),
                "--disable-log-to-file",
                "--disable-admin-api",
            ],
            stdout=log,
            stderr=subprocess.STDOUT,
        )
        url = f"http://127.0.0.1:{port}"
        deadline = time.monotonic() + 15
        while time.monotonic() < deadline:
            if process.poll() is not None:
                log.seek(0)
                raise AssertionError(log.read())
            try:
                if httpx.get(url + "/v1/mock-info", timeout=0.5).status_code == 200:
                    return process, log, url
            except httpx.HTTPError:
                pass
            time.sleep(0.1)
        process.terminate()
        raise AssertionError("Mockoon did not start")

    process, log, url = start(data)
    try:
        yield url, data, process
    finally:
        process.terminate()
        process.wait(timeout=10)
        log.close()


def configuration(url):
    return Settings(
        _env_file=None,
        queue_redis_url="",
        analysis_cache_enabled=False,
        binance_retries=0,
        arbitrage_mock_rest_url=url,
        arbitrage_mock_ws_url=url.replace("http:", "ws:"),
    )


def test_mockoon_matches_tutorial_observations_and_engine(provider):
    url, _, _ = provider
    settings = configuration(url)
    store = MongoStore(settings, mongomock.MongoClient(tz_aware=True).db)
    store.indexes()
    collector = ArbitrageCollector(settings, store)

    async def collect():
        for _ in range(2):
            await collector.start(SpotCollectionRequest(symbol="BTCUSDT", mode="mock"))
            await asyncio.wait_for(
                asyncio.gather(*list(collector.tasks.values())), timeout=50
            )
            status = collector.status("mock", "BTCUSDT")
            assert status["status"] == "COMPLETED", status
            assert status["replay_fixture"] == "ARBITRAGE_08"
            assert status["observation_count"] == 66
        await collector.close()

    asyncio.run(collect())
    assert store.db.arbitrage_observations.count_documents({}) == 66
    assert store.db.spot_observations.count_documents({}) == 0
    candles = (
        ROOT / "tutorial_estrategias_cripto_candles/data/arbitragem-binance-klines.json"
    ).read_text()
    with TestClient(create_app(settings, store)) as client:
        uploaded = client.post(
            "/api/v1/datasets",
            data={"symbol": "BTCUSDT", "interval": "1h"},
            files={"file": ("candles.json", candles, "application/json")},
        )
        assert uploaded.status_code == 200, uploaded.text
        dataset = uploaded.json()
        body = {"dataset_id": dataset["id"], "mode": "mock"}
        coverage = client.get(
            "/api/v1/external-sources/arbitrage/coverage", params=body
        ).json()
        assert coverage["available"] == coverage["required"] == 66
        assert coverage["missing"] == 0
        official = client.get(
            "/api/v1/external-sources/arbitrage/coverage",
            params={**body, "mode": "official"},
        ).json()
        assert official["available"] == 0
        result = client.post("/api/v1/external-sources/arbitrage/spot", json=body)
        assert result.status_code == 200, result.text
        source = result.json()
        assert source["synthetic"] is True
        assert source["provenance"]["replay"]["fixture"] == "ARBITRAGE_08"
        assert json.loads(source["snapshot_json"]) == REFERENCE
        outputs = [
            simulate(
                list(store.candles(dataset["id"])),
                "ARBITRAGE@1",
                {"auxiliary_json": raw},
                Decimal("1000"),
                Decimal(".001"),
                Decimal(".000001"),
            )
            for raw in (source["snapshot_json"], json.dumps(REFERENCE))
        ]
        assert outputs[0] == outputs[1]
        summary = outputs[0]["summary"]
        assert summary["closed_trades"] == 1
        assert summary["realized_pnl"] == "1.398415"
        assert summary["total_fees"] == "1.901585"
        assert summary["final_cash"] == "1001.398415"
        fills = [event for event in outputs[0]["events"] if event["kind"] == "fill"]
        assert [
            (event["side"], event["price"], event["quantity"], event["open_time_ms"])
            for event in fills
        ] == [
            ("BUY", "94914.25", "0.01", 1768269600000),
            ("SELL", "95244.25", "0.01", 1768269600000),
        ]
        applied = Decimal(fills[0]["gross"]) + Decimal(fills[0]["fee"])
        assert round(Decimal(summary["realized_pnl"]) / applied * 100, 4) == Decimal(
            "0.1472"
        )


@pytest.mark.parametrize("provider", ["bad_ws", "bad_manifest"], indirect=True)
def test_corrupt_replay_does_not_publish_partial_coverage(provider):
    url, _, _ = provider
    settings = configuration(url)
    store = MongoStore(settings, mongomock.MongoClient().db)
    collector = ArbitrageCollector(settings, store)

    async def run():
        stamp = int(time.time() * 1000)
        job = {
            "mode": "mock",
            "symbol": "BTCUSDT",
            "token": "test",
            "status": "RUNNING",
            "started_at_ms": stamp,
            "lease_until_ms": stamp + 45000,
        }
        key = collector.key("mock", "BTCUSDT")
        collector.collections.insert_one({"_id": key, **job})
        with pytest.raises(AppError):
            await asyncio.wait_for(collector.session(key, job), timeout=40)

    asyncio.run(run())
    assert store.db.arbitrage_observations.count_documents({}) == 0
    assert store.db.external_sources.count_documents({}) == 0
