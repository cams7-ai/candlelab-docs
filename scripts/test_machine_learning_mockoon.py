"""Real Mockoon HTTP/WS, API library and Machine Learning backtest verification."""

# ruff: noqa: E402
import importlib.util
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
sys.path.insert(0, str(ROOT.parent / "candlelab-api"))
from candlelab.api import create_app
from candlelab.config import Settings
from candlelab.domain.engine import simulate
from candlelab.infrastructure.store import MongoStore

DATA = ROOT / "tutorial_estrategias_cripto_candles/data"
REFERENCE = json.loads((DATA / "machine-learning-data-01.json").read_text())


@pytest.fixture
def provider(tmp_path, request):
    assert shutil.which("mockoon-cli")
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        port = sock.getsockname()[1]
    environment = json.loads((ROOT / "docs/mockoon/machine-learning.json").read_text())
    if getattr(request, "param", None) in ("bad_ws", "bad_ws_type"):
        bucket = next(b for b in environment["data"] if b["id"] == "ml12-events")
        events = json.loads(bucket["value"])
        row = events[str(REFERENCE[-1]["open_time_ms"])]["observation"]
        if request.param == "bad_ws":
            row["probability"] = "0"
        else:
            row["open_time_ms"] = str(row["open_time_ms"])
        bucket["value"] = json.dumps(events)
    path = tmp_path / "mockoon.json"
    path.write_text(json.dumps(environment))
    with (tmp_path / "mockoon.log").open("w+") as log:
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
        try:
            deadline = time.monotonic() + 15
            while time.monotonic() < deadline:
                if process.poll() is not None:
                    log.seek(0)
                    raise AssertionError(log.read())
                try:
                    if httpx.get(url + "/v1/mock-info", timeout=0.5).status_code == 200:
                        break
                except httpx.HTTPError:
                    pass
                time.sleep(0.1)
            else:
                raise AssertionError("Mockoon did not start")
            yield url
        finally:
            process.terminate()
            process.wait(timeout=10)


def test_generator_is_reproducible():
    spec = importlib.util.spec_from_file_location(
        "ml_mock", ROOT / "scripts/build-machine-learning-mockoon.py"
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    assert module.build() == json.loads(
        (ROOT / "docs/mockoon/machine-learning.json").read_text()
    )


def configuration(url):
    return Settings(
        _env_file=None,
        queue_redis_url="",
        analysis_cache_enabled=False,
        binance_retries=0,
        machine_learning_mock_rest_url=url,
        machine_learning_mock_ws_url=url.replace("http:", "ws:"),
    )


def test_api_replay_matches_auxiliary_and_complete_ml_result(provider):
    settings = configuration(provider)
    store = MongoStore(settings, mongomock.MongoClient(tz_aware=True).db)
    with TestClient(create_app(settings, store)) as client:
        uploaded = client.post(
            "/api/v1/datasets",
            data={"symbol": "BTCUSDT", "interval": "1h"},
            files={
                "file": (
                    "candles.json",
                    (DATA / "machine-learning-binance-klines.json").read_text(),
                    "application/json",
                )
            },
        )
        assert uploaded.status_code == 200, uploaded.text
        dataset = uploaded.json()
        sources = []
        for _ in range(2):
            response = client.post(
                "/api/v1/external-sources/machine-learning/mockoon",
                json={"dataset_id": dataset["id"]},
            )
            assert response.status_code == 200, response.text
            source = response.json()
            assert source["synthetic"] is True
            assert source["indicator_id"] == "MACHINE_LEARNING@1"
            assert source["observation_count"] == 66
            assert json.loads(source["snapshot_json"]) == REFERENCE
            assert source["provenance"]["transports"] == ["HTTP", "WebSocket"]
            sources.append(source)
        assert sources[0]["id"] == sources[1]["id"]
        assert store.db.external_sources.count_documents({}) == 1
        outputs = [
            simulate(
                list(store.candles(dataset["id"])),
                "MACHINE_LEARNING@1",
                {"auxiliary_json": raw},
                Decimal("1000"),
                Decimal(".001"),
                Decimal(".000001"),
            )
            for raw in [source["snapshot_json"], json.dumps(REFERENCE)]
        ]
        assert outputs[0] == outputs[1]
        summary = outputs[0]["summary"]
        assert summary["closed_trades"] == 1
        assert summary["return_pct"] == "4.25103264849"
        assert summary["final_equity"] == "1042.5103264849"
        assert summary["final_position_qty"] == "0"
        fills = [e for e in outputs[0]["events"] if e["kind"] == "fill"]
        assert [(e["side"], e["price"]) for e in fills] == [
            ("BUY", "95230.41"),
            ("SELL", "99477.58"),
        ]


@pytest.mark.parametrize("provider", ["bad_ws", "bad_ws_type"], indirect=True)
def test_websocket_divergence_does_not_publish(provider):
    settings = configuration(provider)
    store = MongoStore(settings, mongomock.MongoClient().db)
    with TestClient(create_app(settings, store)) as client:
        dataset = client.post(
            "/api/v1/datasets",
            data={"symbol": "BTCUSDT", "interval": "1h"},
            files={
                "file": (
                    "candles.json",
                    (DATA / "machine-learning-binance-klines.json").read_text(),
                    "application/json",
                )
            },
        ).json()
        response = client.post(
            "/api/v1/external-sources/machine-learning/mockoon",
            json={"dataset_id": dataset["id"]},
        )
        assert response.status_code == 502, response.text
        assert store.db.external_sources.count_documents({}) == 0


def test_mock_prediction_filters(provider):
    with httpx.Client(base_url=provider) as client:
        response = client.get(
            "/v1/predictions",
            params={
                "symbol": "BTCUSDT",
                "interval": "1h",
                "startTime": REFERENCE[10]["open_time_ms"],
                "endTime": REFERENCE[-1]["open_time_ms"],
                "limit": 2,
            },
        )
        assert response.status_code == 200, response.text
        assert response.json()["observations"] == REFERENCE[10:12]
        assert (
            client.get(
                "/v1/predictions", params={"symbol": "ETHUSDT", "interval": "1h"}
            ).status_code
            == 400
        )
        assert (
            client.get(
                "/v1/predictions", params={"symbol": "BTCUSDT", "interval": "5m"}
            ).status_code
            == 400
        )
