"""Build a self-contained synthetic ranking HTTP/WS replay for tutorial 18."""

import copy
import hashlib
import json
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ROWS = json.loads(
    (
        ROOT / "tutorial_estrategias_cripto_candles/data/momentum-ranking-data-01.json"
    ).read_text()
)
SHA256 = hashlib.sha256(
    json.dumps(ROWS, sort_keys=True, separators=(",", ":")).encode()
).hexdigest()


def identity(name):
    return str(uuid.uuid5(uuid.NAMESPACE_URL, "candlelab/momentum-ranking18/" + name))


def build():
    environment = copy.deepcopy(
        json.loads((ROOT / "docs/mockoon/scalping.json").read_text())
    )
    template = copy.deepcopy(environment["routes"][0]["responses"][0])
    environment.update(
        uuid=identity("environment"),
        name="CandleLab — Momentum Ranking 18 (SINTÉTICO, UNIVERSO BTC/ETH)",
        port=3008,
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
            documentation="Replay sintético do exemplo 18; universo sintético.",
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
                documentation="Universo didático do exemplo 18.",
                value=json.dumps(value),
            )
        )

    bucket("ranking18-observations", ROWS)
    bucket(
        "ranking18-events",
        {
            str(r["open_time_ms"]): dict(
                event="ranking", symbol="BTCUSDT", interval="1h", observation=r
            )
            for r in ROWS
        },
    )
    route(
        "v1/mock-info",
        [
            response(
                "manifest",
                dict(
                    synthetic=True,
                    symbol="BTCUSDT",
                    interval="1h",
                    universe_symbols=["BTCUSDT", "ETHUSDT"],
                    replay=dict(
                        protocol="MOMENTUM_RANKING_REPLAY@1",
                        fixture="MOMENTUM_RANKING_18",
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
            dict(code="INVALID_SYMBOL"),
            [rule("symbol", "BTCUSDT", invert=True)],
            400,
        ),
        response(
            "wrong-interval",
            dict(code="INVALID_INTERVAL"),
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
                dict(code="INVALID_PARAMETER", field=field),
                [rule(field, "", "null", True), rule(field, pattern, "regex", True)],
                400,
            )
        )
    body = """{{setGlobalVar 'ranking18Filtered' (array)}}
{{#each (dataRaw 'ranking18-observations')}}
{{#if (gte open_time_ms (queryParam 'startTime' '0'))}}{{#if (lte open_time_ms (queryParam 'endTime' '253402300899999'))}}
{{setGlobalVar 'ranking18Filtered' (concat (getGlobalVar 'ranking18Filtered') (array this))}}
{{/if}}{{/if}}{{/each}}
{"synthetic":true,"symbol":"BTCUSDT","interval":"1h","observations":{{{stringify (slice (getGlobalVar 'ranking18Filtered') 0 (parseInt (queryParam 'limit' '500')))}}} }"""
    route("v1/ranking", errors + [response("ranking", body)])
    checks = [
        rule("symbol", "BTCUSDT"),
        rule("interval", "1h"),
        rule("replay", "MOMENTUM_RANKING_18"),
        rule("sha256", SHA256),
    ]
    body = "{{#if (dataRaw 'ranking18-events' (body 'open_time_ms' '0'))}}{{{data 'ranking18-events' (body 'open_time_ms' '0')}}}{{else}}{\"code\":\"INVALID_OPENING\"}{{/if}}"
    route(
        "ws/btcusdt@ranking",
        [
            response("ranking-event", body, checks),
            response("invalid-replay", dict(code="INVALID_REPLAY_REQUEST"), status=400),
        ],
        ws=True,
    )
    route(
        "v1/momentum-ranking/observations",
        [response("auxiliary-json", "{{{data 'ranking18-observations'}}}")],
    )
    return environment


if __name__ == "__main__":
    (ROOT / "docs/mockoon/momentum-ranking.json").write_text(
        json.dumps(build(), ensure_ascii=False, indent=2) + "\n"
    )
