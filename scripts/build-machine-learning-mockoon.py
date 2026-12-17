"""Build a self-contained synthetic prediction HTTP/WS replay for tutorial 12."""

import copy
import hashlib
import json
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ROWS = json.loads(
    (
        ROOT / "tutorial_estrategias_cripto_candles/data/machine-learning-data-01.json"
    ).read_text()
)
SHA256 = hashlib.sha256(
    json.dumps(ROWS, sort_keys=True, separators=(",", ":")).encode()
).hexdigest()


def identity(name):
    return str(uuid.uuid5(uuid.NAMESPACE_URL, "candlelab/machine-learning12/" + name))


def build():
    environment = copy.deepcopy(
        json.loads((ROOT / "docs/mockoon/scalping.json").read_text())
    )
    template = copy.deepcopy(environment["routes"][0]["responses"][0])
    environment.update(
        uuid=identity("environment"),
        name="CandleLab — Machine Learning 12 (SINTÉTICO, NÃO TREINADO)",
        port=3007,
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
            documentation="Replay sintético do exemplo 12; não executa treino ou inferência de um modelo real.",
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
                documentation="Probabilidades didáticas do exemplo 12.",
                value=json.dumps(value),
            )
        )

    bucket("ml12-observations", ROWS)
    bucket(
        "ml12-events",
        {
            str(r["open_time_ms"]): dict(
                event="prediction", symbol="BTCUSDT", interval="1h", observation=r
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
                    model_kind="synthetic-not-trained",
                    replay=dict(
                        protocol="ML_PREDICTIONS_REPLAY@1",
                        fixture="MACHINE_LEARNING_12",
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
    body = """{{setGlobalVar 'ml12Filtered' (array)}}
{{#each (dataRaw 'ml12-observations')}}
{{#if (gte open_time_ms (queryParam 'startTime' '0'))}}{{#if (lte open_time_ms (queryParam 'endTime' '253402300799999'))}}
{{setGlobalVar 'ml12Filtered' (concat (getGlobalVar 'ml12Filtered') (array this))}}
{{/if}}{{/if}}{{/each}}
{"synthetic":true,"symbol":"BTCUSDT","interval":"1h","observations":{{{stringify (slice (getGlobalVar 'ml12Filtered') 0 (parseInt (queryParam 'limit' '500')))}}} }"""
    route("v1/predictions", errors + [response("predictions", body)])
    checks = [
        rule("symbol", "BTCUSDT"),
        rule("interval", "1h"),
        rule("replay", "MACHINE_LEARNING_12"),
        rule("sha256", SHA256),
    ]
    body = "{{#if (dataRaw 'ml12-events' (body 'open_time_ms' '0'))}}{{{data 'ml12-events' (body 'open_time_ms' '0')}}}{{else}}{\"code\":\"INVALID_OPENING\"}{{/if}}"
    route(
        "ws/btcusdt@predictions",
        [
            response("prediction-event", body, checks),
            response("invalid-replay", dict(code="INVALID_REPLAY_REQUEST"), status=400),
        ],
        ws=True,
    )
    route(
        "v1/machine-learning/observations",
        [response("auxiliary-json", "{{{data 'ml12-observations'}}}")],
    )
    return environment


if __name__ == "__main__":
    (ROOT / "docs/mockoon/machine-learning.json").write_text(
        json.dumps(build(), ensure_ascii=False, indent=2) + "\n"
    )
