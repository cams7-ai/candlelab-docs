"""Gera o PNG usando somente as séries exportadas, sem recalcular indicadores.

Dependência: matplotlib. Executar a partir de qualquer diretório.
"""

import json
from datetime import datetime, timezone
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from matplotlib.ticker import FuncFormatter


BASE = Path(__file__).resolve().parent


def main():
    data = json.loads((BASE / "data/market-making-processamento.json").read_text())
    candles = data["candles"]
    times = [c["open_time_ms"] for c in candles]
    assert times == [i["open_time_ms"] for i in data["indicators"]]
    assert times == [e["open_time_ms"] for e in data["equity"]]
    dates = [mdates.date2num(datetime.fromtimestamp(t / 1000, timezone.utc)) for t in times]
    number = FuncFormatter(lambda v, _: f"{v:,.0f}".replace(",", "."))
    colors = ["#25c3a2" if float(c["close"]) >= float(c["open"]) else "#f26c7c" for c in candles]
    plt.rcParams.update({
        "font.size": 10, "figure.facecolor": "#101827", "axes.facecolor": "#101827",
        "text.color": "#edf2fa", "axes.labelcolor": "#cbd5e1",
        "xtick.color": "#cbd5e1", "ytick.color": "#cbd5e1", "axes.edgecolor": "#526077",
        "grid.color": "#526077", "grid.alpha": 0.3,
    })
    fig, (price, spread, flags, volume, equity) = plt.subplots(
        5, 1, figsize=(15, 11.5), sharex=True, gridspec_kw={"height_ratios": [4.5, 1, 1, 1.2, 1.3]},
    )
    fig.subplots_adjust(left=0.09, right=0.985, top=0.88, bottom=0.12, hspace=0.1)
    fig.suptitle("10 — Market Making | BTC/USDT · 1h · backtest sintético", x=0.075, ha="left", fontsize=17, weight="bold", y=0.97)
    fig.text(0.075, 0.925, "66 candles · 12–14/01/2026 UTC · ordens maker · confirmação externa · capacidade 0,02 BTC · stop 3% · taxa 0,10% por execução", fontsize=11)
    width = 0.026
    for x, c, color in zip(dates, candles, colors):
        o, h, l, close = [float(c[k]) for k in ("open", "high", "low", "close")]
        price.vlines(x, l, h, color=color, linewidth=1)
        price.add_patch(Rectangle((x - width / 2, min(o, close)), width, max(abs(close - o), 0.1), facecolor=color, edgecolor=color))
    auxiliary = json.loads(data["run"]["parameters"]["auxiliary_json"])
    assert times == [r["open_time_ms"] for r in auxiliary]
    for key, label, color in [("bid", "Bid (API)", "#76a9ff"), ("ask", "Ask (API)", "#ffc358")]:
        price.plot(dates, [float(i["values"][key]) for i in data["indicators"]], color=color, linewidth=1.2, label=label)
    fills = [e for e in data["events"] if e["kind"] == "fill"]
    signal_ids = {e["signal_id"] for e in fills}
    for event in data["events"]:
        x = dates[times.index(event["open_time_ms"])]
        buy = event["side"] == "BUY"
        color = "#80edba" if buy else "#ffa1ac"
        if event["kind"] == "signal" and event["id"] in signal_ids:
            price.axvline(x, color=color, linestyle=":", alpha=0.7, label="Candle do sinal executado" if event["id"] == fills[0]["signal_id"] else None)
        elif event["kind"] == "fill":
            value = float(event["price"])
            price.scatter([x], [value], marker="^" if buy else "v", s=110, c=color, edgecolors="#101827", zorder=6)
            stamp = datetime.fromtimestamp(event["occurred_at_ms"] / 1000, timezone.utc).strftime("%d/%m %Hh")
            formatted = f"{value:,.2f}".replace(",", "_").replace(".", ",").replace("_", ".")
            label = f"{'COMPRA' if buy else 'VENDA'}\n{stamp} · {formatted}\n{'bid anterior' if buy else 'ask anterior'}"
            offset = (-12, -55) if buy else (-12, 45)
            price.annotate(label, (x, value), xytext=offset, ha="left" if offset[0] > 0 else "right", textcoords="offset points", color=color, fontsize=9, weight="bold", bbox={"facecolor": "#101827", "edgecolor": "none", "alpha": 0.9, "pad": 1.5}, arrowprops={"arrowstyle": "-", "color": color})
    price.set_ylim(min(float(c["low"]) for c in candles) - 1300, max(float(c["high"]) for c in candles) + 1100)
    price.set_ylabel("Preço (USDT/BTC)")
    price.legend(loc="upper left", facecolor="#1e293b", labelcolor="#edf2fa", edgecolor="#526077", ncol=3)
    price.text(0.985, 0.96, "Retorno líquido: +3,3357%\nLucro: +33,35734910524 USDT", transform=price.transAxes, ha="right", va="top", color="#a7f3d0", bbox={"facecolor": "#183d37", "edgecolor": "#37806c", "boxstyle": "round,pad=0.4"})
    spread.plot(dates, [float(i["values"]["ask"]) - float(i["values"]["bid"]) for i in data["indicators"]], color="#69d5ef", linewidth=1.6)
    spread.set_ylim(0, 6)
    spread.set_ylabel("Spread derivado\n(USDT)")
    flags.axhline(0, color="#94a3b8", linewidth=0.7, linestyle="--")
    for key, value, color, marker in [("maker_buy_filled", 1, "#80edba", "^"), ("maker_sell_filled", -1, "#ffa1ac", "v")]:
        xs = [date for date, row in zip(dates, auxiliary) if row[key]]
        flags.vlines(xs, 0, value, color=color, linewidth=1)
        flags.scatter(xs, [value] * len(xs), color=color, marker=marker, s=55, zorder=5)
    flags.set_ylim(-1.4, 1.4)
    flags.set_yticks([-1, 0, 1], ["Venda", "Sem flag", "Compra"])
    flags.set_ylabel("Confirmação\n(auxiliar)")
    volume.bar(dates, [float(c["base_volume"]) for c in candles], width=width, color=colors)
    volume.set_ylabel("Volume\n(BTC)")
    equity.plot(dates, [float(e["equity"]) for e in data["equity"]], color="#b6a0ff", linewidth=1.6)
    equity.axhline(1000, color="#94a3b8", linewidth=0.7, linestyle="--")
    equity.set_ylabel("Patrimônio\n(USDT)")
    for ax in (price, spread, volume, equity):
        ax.grid(True)
        ax.yaxis.set_major_formatter(number)
    equity.xaxis.set_major_locator(mdates.HourLocator(byhour=[0, 12], tz=timezone.utc))
    equity.xaxis.set_major_formatter(mdates.DateFormatter("%d/%m %Hh", tz=timezone.utc))
    equity.set_xlim(dates[0] - 0.08, dates[-1] + 0.08)
    flags.grid(True)
    equity.set_xlabel("Abertura do candle (UTC)")
    fig.text(0.075, 0.035, "Fonte: processamento cee28b6590384c65b66651750f2db394 · Indicadores, eventos e patrimônio exportados da API local.\nCandles e auxiliar sintéticos · 0,010652 BTC · Preços cotados no candle anterior, confirmados pelas flags seguintes · 63 tentativas passivas sem fill.", fontsize=9, color="#aab8cb")
    fig.savefig(BASE / "images/market-making.png", dpi=140)
    plt.close(fig)


if __name__ == "__main__":
    main()
