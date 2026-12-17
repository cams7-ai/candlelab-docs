"""Verify tutorial 10 against a real Mockoon HTTP/WS process and the strategy engine."""
# ruff: noqa: E402 -- import the sibling API only for backtest validation

import asyncio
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
import pytest
from websockets.asyncio.client import connect

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT.parent / "candlelab-api"))
from candlelab.domain.candles import parse_candles
from candlelab.domain.engine import simulate

DATA = ROOT / "tutorial_estrategias_cripto_candles/data"
REFERENCE = json.loads((DATA / "market-making-data-02.json").read_text())


@pytest.fixture(scope="module")
def provider(tmp_path_factory):
    assert shutil.which("mockoon-cli"), "Install Mockoon CLI 9+"
    work = tmp_path_factory.mktemp("market-making-mockoon")
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        port = sock.getsockname()[1]
    url = f"http://127.0.0.1:{port}"
    with (work / "mockoon.log").open("w+") as log:
        process = subprocess.Popen(
            [
                "mockoon-cli",
                "start",
                "--data",
                str(ROOT / "docs/mockoon/market-making.json"),
                "--port",
                str(port),
                "--disable-log-to-file",
                "--disable-admin-api",
            ],
            stdout=log,
            stderr=subprocess.STDOUT,
        )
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
            with httpx.Client(base_url=url, timeout=5) as client:
                yield url, client
        finally:
            process.terminate()
            process.wait(timeout=10)


def test_generated_environment_is_reproducible():
    spec = importlib.util.spec_from_file_location(
        "mm_mockoon", ROOT / "scripts/build-market-making-mockoon.py"
    )
    generator = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(generator)
    checked_in = json.loads((ROOT / "docs/mockoon/market-making.json").read_text())
    assert generator.build() == checked_in
    assert checked_in["port"] == 3005
    assert checked_in["proxyMode"] is False


def test_rest_executions_match_tutorial_prices_and_account(provider):
    _, client = provider
    response = client.get("/api/v3/myTrades", params={"symbol": "BTCUSDT"})
    assert response.status_code == 200, response.text
    assert response.headers["X-CandleLab-Synthetic"] == "true"
    trades = response.json()
    assert [(r["isBuyer"], r["price"], r["qty"], r["time"]) for r in trades] == [
        (True, "93785.09", "0.010652", 1768262400000),
        (False, "97107.54", "0.010652", 1768323600000),
    ]
    assert all(trade["isMaker"] is True for trade in trades)
    assert [trade["commission"] for trade in trades] == [
        "0.99899877868",
        "1.03438951608",
    ]
    manifest = client.get("/v1/mock-info").json()
    assert manifest["synthetic"] is True
    assert manifest["authentication"] == "not-emulated"
    assert manifest["result"] == {
        "final_cash": "1033.35734910524",
        "final_position_qty": "0",
    }
    assert client.get("/v1/market-making/observations").json() == REFERENCE


@pytest.mark.parametrize(
    "filters,expected",
    [
        ({"limit": 1}, [900001]),
        ({"fromId": 900002, "limit": 1}, [900002]),
        ({"orderId": 100002, "limit": 1}, [900002]),
        ({"startTime": 1768323600000, "endTime": 1768323600000}, [900002]),
        ({"endTime": 1768262399999}, []),
        ({"fromId": 900003}, []),
    ],
)
def test_rest_filters(provider, filters, expected):
    _, client = provider
    response = client.get("/api/v3/myTrades", params={"symbol": "BTCUSDT", **filters})
    assert response.status_code == 200, response.text
    assert [trade["id"] for trade in response.json()] == expected


@pytest.mark.parametrize(
    "filters",
    [
        {"symbol": "ETHUSDT"},
        {"symbol": "BTCUSDT", "limit": 0},
        {"symbol": "BTCUSDT", "fromId": "invalid"},
    ],
)
def test_invalid_rest_requests(provider, filters):
    _, client = provider
    assert client.get("/api/v3/myTrades", params=filters).status_code == 400


def test_websocket_reports_match_rest_and_repeat_without_new_trade_ids(provider):
    url, client = provider
    trades = client.get("/api/v3/myTrades", params={"symbol": "BTCUSDT"}).json()

    async def receive():
        async with connect(
            url.replace("http:", "ws:") + "/ws/market-making-10", proxy=None
        ) as ws:
            return [json.loads(await asyncio.wait_for(ws.recv(), 5)) for _ in range(3)]

    reports = asyncio.run(receive())
    assert reports[0] == reports[2]  # replay cycles; consumers must deduplicate.
    for trade, wrapped in zip(trades, reports[:2]):
        event = wrapped["event"]
        assert wrapped["subscriptionId"] == 0
        assert (event["e"], event["x"], event["X"], event["m"]) == (
            "executionReport",
            "TRADE",
            "FILLED",
            True,
        )
        assert event["i"] == trade["orderId"]
        assert event["t"] == trade["id"]
        assert event["S"] == ("BUY" if trade["isBuyer"] else "SELL")
        assert (event["L"], event["l"], event["n"], event["T"]) == (
            trade["price"],
            trade["qty"],
            trade["commission"],
            trade["time"],
        )


def test_quotes_and_executions_reconstruct_auxiliary_and_backtest(provider):
    _, client = provider
    trades = client.get("/api/v3/myTrades", params={"symbol": "BTCUSDT"}).json()
    observations = []
    for row in REFERENCE:
        response = client.get(
            "/api/v3/ticker/bookTicker",
            params={"symbol": "BTCUSDT", "openTime": row["open_time_ms"]},
        )
        assert response.status_code == 200, response.text
        quote = response.json()
        executions = [
            t for t in trades if t["time"] == row["open_time_ms"] and t["isMaker"]
        ]
        for trade in executions:
            previous = REFERENCE[len(observations) - 1]
            assert trade["price"] == previous["bid" if trade["isBuyer"] else "ask"]
        observations.append(
            {
                "open_time_ms": row["open_time_ms"],
                "bid": quote["bidPrice"],
                "ask": quote["askPrice"],
                "capacity_base": str(
                    min(Decimal(quote["bidQty"]), Decimal(quote["askQty"]))
                ),
                "maker_buy_filled": any(t["isBuyer"] for t in executions),
                "maker_sell_filled": any(not t["isBuyer"] for t in executions),
            }
        )
    assert observations == REFERENCE
    candles = parse_candles(
        json.loads((DATA / "market-making-binance-klines.json").read_text()),
        "1h",
        100000,
    )
    outputs = [
        simulate(
            candles,
            "MARKET_MAKING@1",
            {"auxiliary_json": json.dumps(rows)},
            Decimal("1000"),
            Decimal("0.001"),
            Decimal("0.000001"),
        )
        for rows in [observations, REFERENCE]
    ]
    assert outputs[0] == outputs[1]
    summary = outputs[0]["summary"]
    assert summary["closed_trades"] == 1
    assert summary["realized_pnl"] == "33.35734910524"
    assert summary["total_fees"] == "2.03338829476"
    assert summary["return_pct"] == "3.335734910524"


def test_api_acquires_replay_and_persists_reusable_source(provider):
    import mongomock
    from fastapi.testclient import TestClient

    from candlelab.api import create_app
    from candlelab.config import Settings
    from candlelab.infrastructure.store import MongoStore

    url, _ = provider
    settings = Settings(
        _env_file=None,
        queue_redis_url="",
        analysis_cache_enabled=False,
        market_making_mock_rest_url=url,
        market_making_mock_ws_url=url.replace("http:", "ws:"),
    )
    store = MongoStore(settings, mongomock.MongoClient(tz_aware=True).db)
    candles = (DATA / "market-making-binance-klines.json").read_text()
    with TestClient(create_app(settings, store)) as client:
        uploaded = client.post(
            "/api/v1/datasets",
            data={"symbol": "BTCUSDT", "interval": "1h"},
            files={"file": ("candles.json", candles, "application/json")},
        )
        assert uploaded.status_code == 200, uploaded.text
        dataset = uploaded.json()
        body = {"dataset_id": dataset["id"]}
        sources = []
        for _ in range(2):
            response = client.post(
                "/api/v1/external-sources/market-making/mockoon", json=body
            )
            assert response.status_code == 200, response.text
            source = response.json()
            assert source["synthetic"] is True
            assert source["indicator_id"] == "MARKET_MAKING@1"
            assert source["observation_count"] == 66
            assert json.loads(source["snapshot_json"]) == REFERENCE
            assert source["provenance"]["transports"] == ["HTTP", "WebSocket"]
            assert source["provenance"]["replay"]["fixture"] == "MARKET_MAKING_10"
            sources.append(source)
        assert sources[0]["id"] == sources[1]["id"]
        assert store.db.external_sources.count_documents({}) == 1
        loaded = client.get("/api/v1/external-sources/" + sources[0]["id"])
        assert loaded.status_code == 200
        assert loaded.json()["snapshot_json"] == sources[0]["snapshot_json"]
        result = simulate(
            list(store.candles(dataset["id"])),
            "MARKET_MAKING@1",
            {"auxiliary_json": sources[0]["snapshot_json"]},
            Decimal("1000"),
            Decimal("0.001"),
            Decimal("0.000001"),
        )
        assert result["summary"]["closed_trades"] == 1
        assert result["summary"]["return_pct"] == "3.335734910524"
