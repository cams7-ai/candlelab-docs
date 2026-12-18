"""Gera o PNG offline com as séries e quatro preenchimentos da API.

Dependência: matplotlib. Limite de compra e alvos são derivados do ATR
congelado; indicadores não são recalculados e registros vazios são mantidos.
"""

import json
from decimal import Decimal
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
    data = json.loads((BASE / "data/grid-adx-atr-processamento.json").read_text())
    candles, indicators = data["candles"], data["indicators"]
    times = [c["open_time_ms"] for c in candles]
    assert times == [i["open_time_ms"] for i in indicators]
    assert times == [e["open_time_ms"] for e in data["equity"]]
    dates = [mdates.date2num(datetime.fromtimestamp(t / 1000, timezone.utc)) for t in times]
    colors = ["#25c3a2" if float(c["close"]) >= float(c["open"]) else "#f26c7c" for c in candles]
    number = FuncFormatter(lambda v, _: f"{v:,.0f}".replace(",", "."))

    def series(key):
        return [float(i["values"][key]) if i["values"].get(key) is not None else float("nan") for i in indicators]

    plt.rcParams.update({
        "font.size": 10, "figure.facecolor": "#101827", "axes.facecolor": "#101827",
        "text.color": "#edf2fa", "axes.labelcolor": "#cbd5e1",
        "xtick.color": "#cbd5e1", "ytick.color": "#cbd5e1", "axes.edgecolor": "#526077",
        "grid.color": "#526077", "grid.alpha": 0.3,
    })
    fig, (price, adx, atr, volume, equity) = plt.subplots(
        5, 1, figsize=(15, 11.5), sharex=True,
        gridspec_kw={"height_ratios": [4.8, 1.3, 1.2, 1.1, 1.4]},
    )
    fig.subplots_adjust(left=0.08, right=0.985, top=0.88, bottom=0.12, hspace=0.13)
    fig.suptitle("17 — Grid + ADX + ATR | BTC/USDT · 1h · backtest sintético", x=0.08, ha="left", fontsize=15, weight="bold", y=0.97)
    fig.text(0.08, 0.925, "66 candles · 12–14/01/2026 UTC · janela 24 · ADX/ATR 5 · limite ADX 100 · espaçamento congelado 2,5 ATR", fontsize=10)
    width = 0.026
    for date, c, color in zip(dates, candles, colors):
        o, h, l, close = [float(c[k]) for k in ("open", "high", "low", "close")]
        price.vlines(date, l, h, color=color, linewidth=1)
        price.add_patch(Rectangle((date - width / 2, min(o, close)), width, max(abs(close - o), 0.1), facecolor=color, edgecolor=color))
    for key, label, color in [("grid_lower", "Piso (API)", "#76a9ff"), ("grid_center", "Centro (API)", "#ffc358"), ("grid_upper", "Teto (API)", "#aa94ff")]:
        price.plot(dates, series(key), label=label, color=color, linewidth=1.3)
    first = next(i for i, row in enumerate(indicators) if row["values"])
    initial = indicators[first]["values"]
    spacing = Decimal(initial["atr"]) * Decimal(data["run"]["parameters"]["atr_multiple"])
    limit = Decimal(initial["grid_center"]) - spacing
    price.hlines(float(limit), dates[first], dates[-1], color="#80edba", linestyle="--", linewidth=1, label="Limite de compra (derivado)")
    fills = [e for e in data["events"] if e["kind"] == "fill"]
    assert len(fills) == 4
    for n, (buy, sell) in enumerate(zip(fills[::2], fills[1::2])):
        target = Decimal(buy["price"]) + spacing
        price.hlines(float(target), dates[times.index(buy["open_time_ms"])], dates[times.index(sell["open_time_ms"])], color="#ffa1ac", linestyle="--", linewidth=2.2, label="Alvo de venda (derivado)" if n == 0 else None)
    counts = {"BUY": 0, "SELL": 0}
    for event in data["events"]:
        date = dates[times.index(event["open_time_ms"])]
        buy = event["side"] == "BUY"
        color = "#80edba" if buy else "#ffa1ac"
        if event["kind"] == "fill":
            value = float(event["price"])
            counts[event["side"]] += 1
            trade = counts[event["side"]]
            price.scatter([date], [value], marker="^" if buy else "v", s=75, c=color, edgecolors="#101827", zorder=6)
            label = f"{'C' if buy else 'V'}{trade}\n{'COMPRA' if buy else 'VENDA'}"
            price.annotate(label, (date, value), xytext=(0, -28 if buy else 28), ha="center", textcoords="offset points", color=color, fontsize=7, weight="bold", bbox={"facecolor": "#101827", "edgecolor": "none", "alpha": 0.9, "pad": 1}, arrowprops={"arrowstyle": "-", "color": color})
    price.set_ylim(min(float(c["low"]) for c in candles) - 650, max(float(c["high"]) for c in candles) + 1200)
    price.set_ylabel("Preço (USDT/BTC)")
    price.legend(loc="upper left", facecolor="#1e293b", labelcolor="#edf2fa", edgecolor="#526077", fontsize=8, ncol=2)
    price.text(0.985, 0.96, "Retorno líquido: +3,0602%\n2 operações encerradas · 38 descartes", transform=price.transAxes, ha="right", va="top", color="#a7f3d0", bbox={"facecolor": "#183d37", "edgecolor": "#37806c", "boxstyle": "round,pad=0.4"})
    adx.plot(dates, series("adx"), color="#69d5ef", linewidth=1.5)
    adx.axhline(float(data["run"]["parameters"]["adx_limit"]), color="#ffc358", linewidth=0.9, linestyle="--", label="Grade ativa: ADX < 100")
    adx.set_ylabel("ADX 5")
    adx.set_ylim(0, 110)
    adx.legend(loc="upper left", facecolor="#1e293b", labelcolor="#edf2fa", edgecolor="#526077", fontsize=8)
    atr.plot(dates, series("atr"), color="#c39dff", linewidth=1.5)
    atr.set_ylabel("ATR 5\n(USDT)")
    volume.bar(dates, [float(c["base_volume"]) for c in candles], width=width, color=colors)
    volume.set_ylabel("Volume\n(BTC)")
    equity.plot(dates, [float(e["equity"]) for e in data["equity"]], color="#b6a0ff", linewidth=1.5)
    equity.axhline(1000, color="#94a3b8", linestyle="--", linewidth=0.7)
    equity.set_ylabel("Patrimônio\n(USDT)")
    for axis in (price, adx, atr, volume, equity):
        axis.grid(True)
        axis.yaxis.set_major_formatter(number)
    equity.xaxis.set_major_locator(mdates.HourLocator(byhour=[0, 12], tz=timezone.utc))
    equity.xaxis.set_major_formatter(mdates.DateFormatter("%d/%m %Hh", tz=timezone.utc))
    equity.set_xlim(dates[0] - 0.08, dates[-1] + 0.08)
    equity.set_xlabel("Abertura do candle (UTC)")
    fig.text(0.08, 0.035, "Fonte: processamento f5f1ae1f668a448a883c7f3a298f04aa · Candles, indicadores, eventos e patrimônio exportados da API local.\nDados sintéticos · C1/C2 = COMPRA, V1/V2 = VENDA · Marcadores no candle de execução; toques intrabar sem horário exato · Taxa 0,10%.", fontsize=9, color="#aab8cb")
    fig.savefig(BASE / "images/grid-adx-atr.png", dpi=140)
    plt.close(fig)


if __name__ == "__main__":
    main()
