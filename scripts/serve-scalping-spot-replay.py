"""Deterministic synthetic Binance-shaped REST/WS replay for Scalping 07.

Run with the API virtualenv's Python; no additional dependencies are required.
"""

import argparse
import hashlib
import json
from decimal import Decimal
from pathlib import Path

import uvicorn
from fastapi import FastAPI, HTTPException, WebSocket
from starlette.websockets import WebSocketDisconnect

ROWS = json.loads(
    (
        Path(__file__).resolve().parents[1]
        / "tutorial_estrategias_cripto_candles/data/scalping-data-01.json"
    ).read_text()
)
BY_TIME = {row["open_time_ms"]: (index, row) for index, row in enumerate(ROWS)}
FIXTURE = "SCALPING_07"
SHA256 = hashlib.sha256(
    json.dumps(ROWS, sort_keys=True, separators=(",", ":")).encode()
).hexdigest()
app = FastAPI(title="CandleLab — Scalping 07 REST/WebSocket replay")


def sample(openTime: int, symbol: str, sha256: str):
    if symbol != "BTCUSDT" or sha256 != SHA256 or openTime not in BY_TIME:
        raise HTTPException(400, "Unsupported symbol, opening or fixture hash")
    return BY_TIME[openTime]


def data(index, row):
    opening = row["open_time_ms"]
    quantity = row["capacity_base"]
    book = {
        "lastUpdateId": index * 2,
        "bids": [[row["bid"], quantity]],
        "asks": [[row["ask"], quantity]],
    }
    ticker = {
        "symbol": "BTCUSDT",
        "bidPrice": row["bid"],
        "askPrice": row["ask"],
        "bidQty": quantity,
        "askQty": quantity,
    }
    flow = Decimal(row["flow"])
    trades = [
        {
            "a": index * 2 + side + 1,
            "p": row["bid"] if side else row["ask"],
            "q": str((1 - flow if side else 1 + flow) / 2),
            "f": index * 2 + side + 1,
            "l": index * 2 + side + 1,
            "T": opening - (10000 if side else 30000),
            "m": bool(side),
            "M": True,
        }
        for side in range(2)
    ]
    return book, ticker, trades


@app.get("/health")
def health():
    return {"status": "ok", "synthetic": True}


@app.get("/v1/mock-info")
def info():
    return {
        "synthetic": True,
        "symbol": "BTCUSDT",
        "replay": {
            "protocol": "SPOT_REPLAY@1",
            "fixture": FIXTURE,
            "sha256": SHA256,
            "open_times_ms": list(BY_TIME),
        },
    }


@app.get("/api/v3/depth")
def depth(openTime: int, sha256: str, symbol: str = "BTCUSDT", limit: int = 5000):
    if not 1 <= limit <= 5000:
        raise HTTPException(400, "Invalid limit")
    return data(*sample(openTime, symbol, sha256))[0]


@app.get("/api/v3/ticker/bookTicker")
def ticker(openTime: int, sha256: str, symbol: str = "BTCUSDT"):
    return data(*sample(openTime, symbol, sha256))[1]


@app.get("/api/v3/aggTrades")
def trades(
    openTime: int,
    sha256: str,
    symbol: str = "BTCUSDT",
    limit: int = 1000,
    startTime: int = 0,
    endTime: int = 8640000000000000,
    fromId: int = 0,
):
    if not 1 <= limit <= 1000:
        raise HTTPException(400, "Invalid limit")
    return [
        t
        for t in data(*sample(openTime, symbol, sha256))[2]
        if startTime <= t["T"] <= endTime and t["a"] >= fromId
    ][:limit]


@app.websocket("/ws/{stream}")
async def events(ws: WebSocket, stream: str):
    if (
        ws.query_params.get("replay") != FIXTURE
        or ws.query_params.get("sha256") != SHA256
        or stream not in ("btcusdt@depth", "btcusdt@bookTicker", "btcusdt@aggTrade")
    ):
        await ws.close(code=1008)
        return
    await ws.accept()
    try:
        for index, row in enumerate(ROWS):
            book, quote, recent = data(index, row)
            opening = row["open_time_ms"]
            if stream.endswith("@depth"):
                await ws.send_json(
                    {
                        "e": "depthUpdate",
                        "E": opening - 1,
                        "s": "BTCUSDT",
                        "U": index * 2 + 1,
                        "u": index * 2 + 1,
                        "b": book["bids"],
                        "a": book["asks"],
                    }
                )
            elif stream.endswith("@bookTicker"):
                await ws.send_json(
                    {
                        "u": index * 2 + 1,
                        "s": "BTCUSDT",
                        "b": quote["bidPrice"],
                        "B": quote["bidQty"],
                        "a": quote["askPrice"],
                        "A": quote["askQty"],
                    }
                )
            else:
                for trade in recent:
                    await ws.send_json(
                        {**trade, "e": "aggTrade", "E": trade["T"], "s": "BTCUSDT"}
                    )
        # Keep the stream open until the collector has consumed all buffered events.
        await ws.receive_text()
    except WebSocketDisconnect:
        pass


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=3003)
    args = parser.parse_args()
    uvicorn.run(app, host=args.host, port=args.port)
