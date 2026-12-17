"""Build a self-contained Mockoon example of maker executions for tutorial 10."""

import copy
import hashlib
import json
import uuid
from decimal import Decimal, ROUND_DOWN, localcontext
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "tutorial_estrategias_cripto_candles/data"
ROWS = json.loads((DATA / "market-making-data-02.json").read_text())
FIXTURE = "MARKET_MAKING_10"
SHA256 = hashlib.sha256(
    json.dumps(ROWS, sort_keys=True, separators=(",", ":")).encode()
).hexdigest()
PARAMETERS = {
    "initial_cash": "1000",
    "fee_rate": "0.001",
    "quantity_step": "0.000001",
    "stop_pct": "3",
}


def identifier(name):
    return str(uuid.uuid5(uuid.NAMESPACE_URL, "candlelab/market-making10/" + name))


def wire(value):
    text = format(value, "f")
    return text.rstrip("0").rstrip(".") if "." in text else text


def executions():
    """One prefunded maker buy then one inventory-limited sell at prior quotes."""
    trades, reports = [], []
    cash, inventory = Decimal(PARAMETERS["initial_cash"]), Decimal(0)
    fee, step = Decimal(PARAMETERS["fee_rate"]), Decimal(PARAMETERS["quantity_step"])
    with localcontext() as context:
        context.prec = 120
        for index, row in enumerate(ROWS):
            for side, flag in [
                ("BUY", "maker_buy_filled"),
                ("SELL", "maker_sell_filled"),
            ]:
                if not row[flag]:
                    continue
                if index == 0:
                    raise ValueError(
                        "A maker fill requires a quote from the previous candle"
                    )
                price = Decimal(ROWS[index - 1]["bid" if side == "BUY" else "ask"])
                capacity = Decimal(row["capacity_base"])
                limit = cash / (price * (1 + fee)) if side == "BUY" else inventory
                quantity = (min(capacity, limit) / step).to_integral_value(
                    rounding=ROUND_DOWN
                ) * step
                if quantity <= 0:
                    raise ValueError(
                        "The reference fill cannot execute with the sample account"
                    )
                gross, commission = price * quantity, price * quantity * fee
                cash += -gross - commission if side == "BUY" else gross - commission
                inventory += quantity if side == "BUY" else -quantity
                number = len(trades) + 1
                order_id, trade_id = 100000 + number, 900000 + number
                stamp = row["open_time_ms"]
                trade = dict(
                    symbol="BTCUSDT",
                    id=trade_id,
                    orderId=order_id,
                    orderListId=-1,
                    price=wire(price),
                    qty=wire(quantity),
                    quoteQty=wire(gross),
                    commission=wire(commission),
                    commissionAsset="USDT",
                    time=stamp,
                    isBuyer=side == "BUY",
                    isMaker=True,
                    isBestMatch=True,
                )
                trades.append(trade)
                event = dict(
                    e="executionReport",
                    E=stamp,
                    s="BTCUSDT",
                    c=f"mock-mm10-{side.lower()}",
                    S=side,
                    o="LIMIT_MAKER",
                    f="GTC",
                    q=wire(quantity),
                    p=wire(price),
                    P="0",
                    F="0",
                    g=-1,
                    C="",
                    x="TRADE",
                    X="FILLED",
                    r="NONE",
                    i=order_id,
                    l=wire(quantity),
                    z=wire(quantity),
                    L=wire(price),
                    n=wire(commission),
                    N="USDT",
                    T=stamp,
                    t=trade_id,
                    I=700000 + number,
                    w=False,
                    m=True,
                    M=True,
                    O=stamp - 1,
                    Z=wire(gross),
                    Y=wire(gross),
                    Q="0",
                    W=stamp - 1,
                    V="NONE",
                )
                reports.append(dict(subscriptionId=0, event=event))
    return (
        trades,
        reports,
        dict(final_cash=wire(cash), final_position_qty=wire(inventory)),
    )


def build():
    environment = copy.deepcopy(
        json.loads((ROOT / "docs/mockoon/scalping.json").read_text())
    )
    environment.update(
        uuid=identifier("environment"),
        name="CandleLab — Market Making 10 (SINTÉTICO)",
        port=3005,
        routes=[],
        rootChildren=[],
        data=[],
        callbacks=[],
        folders=[],
        proxyMode=False,
        proxyHost="",
        headers=[{"key": "X-CandleLab-Synthetic", "value": "true"}],
    )
    response_template = json.loads((ROOT / "docs/mockoon/scalping.json").read_text())[
        "routes"
    ][0]["responses"][0]

    def response(name, body, *, rules=None, status=200):
        result = copy.deepcopy(response_template)
        result.update(
            uuid=identifier(name),
            label=name,
            body=body if isinstance(body, str) else json.dumps(body),
            rules=rules or [],
            rulesOperator="AND",
            default=not bool(rules),
            statusCode=status,
            disableTemplating=not isinstance(body, str),
        )
        return result

    def route(path, responses, *, ws=False, sequential=False):
        item = dict(
            uuid=identifier(path),
            type="ws" if ws else "http",
            documentation="Demonstração sintética do tutorial 10; não consulta a Binance.",
            method="get",
            endpoint=path,
            responses=responses,
            responseMode="SEQUENTIAL" if sequential else None,
            streamingMode="UNICAST" if sequential else None,
            streamingInterval=1000 if sequential else 0,
        )
        environment["routes"].append(item)
        environment["rootChildren"].append({"type": "route", "uuid": item["uuid"]})

    def rule(target, modifier, value, operator="equals", invert=False):
        return dict(
            target=target,
            modifier=modifier,
            value=value,
            operator=operator,
            invert=invert,
        )

    def bucket(name, values):
        environment["data"].append(
            dict(
                uuid=identifier(name),
                id=name,
                name=name,
                documentation="Dados sintéticos derivados do exemplo 10.",
                value=json.dumps(values),
            )
        )

    trades, reports, summary = executions()
    bucket("mm10-trades", trades)
    bucket("mm10-observations", ROWS)
    bucket(
        "mm10-quotes",
        {
            str(row["open_time_ms"]): dict(
                symbol="BTCUSDT",
                bidPrice=row["bid"],
                askPrice=row["ask"],
                bidQty=row["capacity_base"],
                askQty=row["capacity_base"],
            )
            for row in ROWS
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
                    authentication="not-emulated",
                    replay=dict(
                        protocol="MARKET_MAKING_ACCOUNT_REPLAY@1",
                        fixture=FIXTURE,
                        sha256=SHA256,
                        open_times_ms=[r["open_time_ms"] for r in ROWS],
                    ),
                    parameters=PARAMETERS,
                    result=summary,
                    order_ids=[t["orderId"] for t in trades],
                ),
            )
        ],
    )
    errors = [
        response(
            "invalid-symbol",
            {"code": -1121, "msg": "Mock supports BTCUSDT only."},
            status=400,
            rules=[rule("query", "symbol", "BTCUSDT", invert=True)],
        )
    ]
    for field, pattern in [
        ("limit", r"^(?:[1-9][0-9]{0,2}|1000)$"),
        ("fromId", r"^[0-9]{1,16}$"),
        ("orderId", r"^[0-9]{1,16}$"),
        ("startTime", r"^[0-9]{1,16}$"),
        ("endTime", r"^[0-9]{1,16}$"),
    ]:
        errors.append(
            response(
                "invalid-" + field,
                {"code": -1100, "msg": "Invalid " + field},
                status=400,
                rules=[
                    rule("query", field, "", "null", True),
                    rule("query", field, pattern, "regex", True),
                ],
            )
        )
    # Build filtered trades first, then apply limit to that result (not the original indices).
    body = """{{setGlobalVar 'mm10Filtered' (array)}}
{{#each (dataRaw 'mm10-trades')}}
{{#if (gte id (queryParam 'fromId' '0'))}}{{#if (gte time (queryParam 'startTime' '0'))}}{{#if (lte time (queryParam 'endTime' '8640000000000000'))}}
{{#if (gte orderId (queryParam 'orderId' '0'))}}{{#if (lte orderId (queryParam 'orderId' '9999999999999999'))}}
{{setGlobalVar 'mm10Filtered' (concat (getGlobalVar 'mm10Filtered') (array this))}}
{{/if}}{{/if}}{{/if}}{{/if}}{{/if}}{{/each}}
{{{stringify (slice (getGlobalVar 'mm10Filtered') 0 (parseInt (queryParam 'limit' '500')))}}}"""
    route("api/v3/myTrades", errors + [response("maker-trades", body)])
    quote_path = "(queryParam 'openTime' '1768176000000')"
    quote_body = (
        "{{#if (dataRaw 'mm10-quotes' "
        + quote_path
        + ")}}{{{data 'mm10-quotes' "
        + quote_path
        + '}}}{{else}}{"code":"INVALID_OPENING"}{{/if}}'
    )
    route(
        "api/v3/ticker/bookTicker",
        [
            response(
                "ticker-invalid-symbol",
                {"code": -1121, "msg": "Mock supports BTCUSDT only."},
                status=400,
                rules=[rule("query", "symbol", "BTCUSDT", invert=True)],
            ),
            response("book-ticker", quote_body),
        ],
    )
    route(
        "v1/market-making/observations",
        [response("auxiliary-json", "{{{data 'mm10-observations'}}}")],
    )
    route(
        "ws/market-making-10",
        [
            response("execution-" + str(index), report)
            for index, report in enumerate(reports)
        ],
        ws=True,
        sequential=True,
    )
    return environment


if __name__ == "__main__":
    (ROOT / "docs/mockoon/market-making.json").write_text(
        json.dumps(build(), ensure_ascii=False, indent=2) + "\n"
    )
