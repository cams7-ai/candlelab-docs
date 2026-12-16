"""Generate the self-contained Mockoon HTTP/WS replay of tutorial 08."""

import copy
import hashlib
import json
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ROWS = json.loads(
    (
        ROOT / "tutorial_estrategias_cripto_candles/data/arbitragem-data-03.json"
    ).read_text()
)
SHA256 = hashlib.sha256(
    json.dumps(ROWS, sort_keys=True, separators=(",", ":")).encode()
).hexdigest()
FIXTURE = "ARBITRAGE_08"


def identifier(name):
    return str(uuid.uuid5(uuid.NAMESPACE_URL, "candlelab/arbitrage08/" + name))


def build():
    environment = copy.deepcopy(
        json.loads((ROOT / "docs/mockoon/scalping.json").read_text())
    )
    environment.update(
        uuid=identifier("environment"),
        name="CandleLab — Arbitragem 08 HTTP/WebSocket (SINTÉTICO)",
        port=3004,
        routes=[],
        rootChildren=[],
        data=[],
        callbacks=[],
        folders=[],
    )
    response_template = environment_template()["routes"][0]["responses"][0]

    def route(path, kind, body, rules=None):
        response = copy.deepcopy(response_template)
        response.update(
            uuid=identifier(path + "/response"),
            body=body,
            label="Arbitragem 08 — sintético",
            rules=rules or [],
            rulesOperator="AND",
            default=not bool(rules),
        )
        if rules:
            fallback = copy.deepcopy(response)
            fallback.update(
                uuid=identifier(path + "/fallback"),
                default=True,
                rules=[],
                statusCode=400,
                body='{"code":"INVALID_REPLAY_REQUEST","synthetic":true}',
                disableTemplating=True,
            )
        item = dict(
            uuid=identifier(path),
            type=kind,
            documentation="Replay sintético do tutorial 08; relógio simulado, datas originais.",
            method="get",
            endpoint=path,
            responses=[response] + ([fallback] if rules else []),
            responseMode=None,
            streamingMode=None,
            streamingInterval=0,
        )
        environment["routes"].append(item)
        environment["rootChildren"].append({"type": "route", "uuid": item["uuid"]})

    replay = dict(
        protocol="ARBITRAGE_REPLAY@1",
        fixture=FIXTURE,
        sha256=SHA256,
        open_times_ms=[r["open_time_ms"] for r in ROWS],
    )
    route(
        "v1/mock-info",
        "http",
        json.dumps(
            dict(synthetic=True, symbol="BTCUSDT", markets=["A", "B"], replay=replay)
        ),
    )
    for market in ("a", "b"):
        suffix = "" if market == "a" else "_b"
        bucket = "arbitrage08-" + market
        samples = []
        for i, row in enumerate(ROWS):
            bid, ask, qty = (
                row["bid" + suffix],
                row["ask" + suffix],
                row["capacity_base"],
            )
            samples.append(
                dict(
                    open_time_ms=row["open_time_ms"],
                    book=dict(lastUpdateId=i * 2, bids=[[bid, qty]], asks=[[ask, qty]]),
                    ticker=dict(
                        symbol="BTCUSDT",
                        bidPrice=bid,
                        askPrice=ask,
                        bidQty=qty,
                        askQty=qty,
                    ),
                    depth=dict(
                        e="depthUpdate",
                        E=row["open_time_ms"] - 1,
                        s="BTCUSDT",
                        U=i * 2 + 1,
                        u=i * 2 + 1,
                        b=[[bid, qty]],
                        a=[[ask, qty]],
                    ),
                    tick=dict(u=i * 2 + 1, s="BTCUSDT", b=bid, B=qty, a=ask, A=qty),
                )
            )
        environment["data"].append(
            dict(
                uuid=identifier(bucket),
                id=bucket,
                name="Mercado " + market.upper(),
                documentation="66 observações originais de arbitragem-data-03.json; fonte sintética.",
                value=json.dumps(
                    {str(sample["open_time_ms"]): sample for sample in samples}
                ),
            )
        )
        for endpoint, field in [
            ("api/v3/depth", "book"),
            ("api/v3/ticker/bookTicker", "ticker"),
            ("ws/btcusdt@depth", "depth"),
            ("ws/btcusdt@bookTicker", "tick"),
        ]:
            ws = endpoint.startswith("ws/")
            opening = (
                "(body 'open_time_ms' '0')" if ws else "(queryParam 'openTime' '0')"
            )
            path = "(concat " + opening + " '." + field + "')"
            body = (
                "{{#if (dataRaw '"
                + bucket
                + "' "
                + path
                + ")}}{{{data '"
                + bucket
                + "' "
                + path
                + '}}}{{else}}{"code":"INVALID_OPENING"}{{/if}}'
            )
            rules = [
                dict(
                    target="query",
                    modifier="sha256",
                    value=SHA256,
                    operator="equals",
                    invert=False,
                ),
                dict(
                    target="query",
                    modifier="symbol",
                    value="BTCUSDT",
                    operator="equals",
                    invert=False,
                ),
            ]
            if ws:
                rules.append(
                    dict(
                        target="query",
                        modifier="replay",
                        value=FIXTURE,
                        operator="equals",
                        invert=False,
                    )
                )
            route(market + "/" + endpoint, "ws" if ws else "http", body, rules)
    return environment


def environment_template():
    return json.loads((ROOT / "docs/mockoon/scalping.json").read_text())


if __name__ == "__main__":
    (ROOT / "docs/mockoon/arbitragem.json").write_text(
        json.dumps(build(), ensure_ascii=False, indent=2) + "\n"
    )
