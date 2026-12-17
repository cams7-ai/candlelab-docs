"""Build the self-contained ETH klines HTTP/WS replay for Pairs Trading 11."""

import copy
import hashlib
import json
import uuid
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ROWS = json.loads(
    (
        ROOT / "tutorial_estrategias_cripto_candles/data/pairs-trading-data-01.json"
    ).read_text()
)
SHA256 = hashlib.sha256(
    json.dumps(ROWS, sort_keys=True, separators=(",", ":")).encode()
).hexdigest()


def identity(name):
    return str(uuid.uuid5(uuid.NAMESPACE_URL, "candlelab/pairs-trading11/" + name))


def klines():
    return [
        [
            r["open_time_ms"],
            r["eth_price"],
            str(max(Decimal(r["eth_price"]), Decimal(r["eth_close"]))),
            str(min(Decimal(r["eth_price"]), Decimal(r["eth_close"]))),
            r["eth_close"],
            "0",
            r["open_time_ms"] + 3600000 - 1,
            "0",
            0,
            "0",
            "0",
            "0",
        ]
        for r in ROWS
    ]


def build():
    environment = copy.deepcopy(
        json.loads((ROOT / "docs/mockoon/scalping.json").read_text())
    )
    template = copy.deepcopy(environment["routes"][0]["responses"][0])
    environment.update(
        uuid=identity("environment"),
        name="CandleLab — Pairs Trading 11 ETHUSDT (SINTÉTICO)",
        port=3006,
        routes=[],
        rootChildren=[],
        folders=[],
        callbacks=[],
        data=[],
        proxyMode=False,
        proxyHost="",
        headers=[{"key": "X-CandleLab-Synthetic", "value": "true"}],
    )

    def response(name, body, rules=None, status=200):
        r = copy.deepcopy(template)
        r.update(
            uuid=identity(name),
            label=name,
            body=body if isinstance(body, str) else json.dumps(body),
            rules=rules or [],
            rulesOperator="AND",
            default=not bool(rules),
            statusCode=status,
            disableTemplating=not isinstance(body, str),
        )
        return r

    def route(path, responses, ws=False):
        r = dict(
            uuid=identity(path),
            type="ws" if ws else "http",
            method="get",
            endpoint=path,
            documentation="Replay sintético Pairs Trading 11; preserva timestamps e ETH open/close.",
            responses=responses,
            responseMode=None,
            streamingMode=None,
            streamingInterval=0,
        )
        environment["routes"].append(r)
        environment["rootChildren"].append(dict(type="route", uuid=r["uuid"]))

    def rule(field, value, operator="equals", invert=False):
        return dict(
            target="query",
            modifier=field,
            value=value,
            operator=operator,
            invert=invert,
        )

    def bucket(name, value):
        environment["data"].append(
            dict(
                uuid=identity(name),
                id=name,
                name=name,
                documentation="Dados sintéticos do exemplo 11.",
                value=json.dumps(value),
            )
        )

    rows = klines()
    bucket("pairs11-klines", rows)
    bucket("pairs11-observations", ROWS)
    events = {}
    for r in rows:
        events[str(r[0])] = dict(
            e="kline",
            E=r[6] + 1,
            s="ETHUSDT",
            k=dict(
                t=r[0],
                T=r[6],
                s="ETHUSDT",
                i="1h",
                f=0,
                L=0,
                o=r[1],
                c=r[4],
                h=r[2],
                l=r[3],
                v=r[5],
                n=r[8],
                x=True,
                q=r[7],
                V=r[9],
                Q=r[10],
                B=r[11],
            ),
        )
    bucket("pairs11-events", events)
    route(
        "v1/mock-info",
        [
            response(
                "manifest",
                dict(
                    synthetic=True,
                    symbol="ETHUSDT",
                    primary_symbol="BTCUSDT",
                    replay=dict(
                        protocol="PAIRS_TRADING_REPLAY@1",
                        fixture="PAIRS_TRADING_11",
                        sha256=SHA256,
                        open_times_ms=[r["open_time_ms"] for r in ROWS],
                    ),
                ),
            )
        ],
    )
    errors = [
        response(
            "wrong-symbol",
            dict(code=-1121, msg="Mock supports ETHUSDT only."),
            [rule("symbol", "ETHUSDT", invert=True)],
            400,
        ),
        response(
            "wrong-interval",
            dict(code=-1120, msg="Mock supports 1h only."),
            [rule("interval", "1h", invert=True)],
            400,
        ),
    ]
    for field, pattern in [
        ("limit", r"^(?:[1-9][0-9]{0,2}|1000)$"),
        ("startTime", r"^[0-9]{1,15}$"),
        ("endTime", r"^[0-9]{1,15}$"),
    ]:
        errors.append(
            response(
                "invalid-" + field,
                dict(code=-1100, msg="Invalid " + field),
                [rule(field, "", "null", True), rule(field, pattern, "regex", True)],
                400,
            )
        )
    body = """{{setGlobalVar 'pairs11Filtered' (array)}}
{{#each (dataRaw 'pairs11-klines')}}
{{#if (gte (lookup this 0) (queryParam 'startTime' '0'))}}{{#if (lte (lookup this 0) (queryParam 'endTime' '253402300799999'))}}
{{setGlobalVar 'pairs11Filtered' (concat (getGlobalVar 'pairs11Filtered') (array this))}}
{{/if}}{{/if}}{{/each}}
{{{stringify (slice (getGlobalVar 'pairs11Filtered') 0 (parseInt (queryParam 'limit' '500')))}}}"""
    route("api/v3/klines", errors + [response("eth-klines", body)])
    checks = [
        rule("symbol", "ETHUSDT"),
        rule("interval", "1h"),
        rule("replay", "PAIRS_TRADING_11"),
        rule("sha256", SHA256),
    ]
    body = "{{#if (dataRaw 'pairs11-events' (body 'open_time_ms' '0'))}}{{{data 'pairs11-events' (body 'open_time_ms' '0')}}}{{else}}{\"code\":\"INVALID_OPENING\"}{{/if}}"
    route(
        "ws/ethusdt@kline_1h",
        [
            response("eth-closed-kline", body, checks),
            response("invalid-replay", dict(code="INVALID_REPLAY_REQUEST"), status=400),
        ],
        ws=True,
    )
    route(
        "v1/pairs-trading/observations",
        [response("auxiliary-json", "{{{data 'pairs11-observations'}}}")],
    )
    return environment


if __name__ == "__main__":
    (ROOT / "docs/mockoon/pairs-trading.json").write_text(
        json.dumps(build(), ensure_ascii=False, indent=2) + "\n"
    )
