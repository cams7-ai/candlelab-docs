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
    data = json.loads((BASE / "data/grid-trading-processamento.json").read_text())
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
    fig, (price, volume, equity) = plt.subplots(
        3, 1, figsize=(15, 8.5), sharex=True, gridspec_kw={"height_ratios": [5, 1, 1.3]},
    )
    fig.subplots_adjust(left=0.075, right=0.985, top=0.88, bottom=0.12, hspace=0.1)
    fig.suptitle("04 — Grid Trading | BTC/USDT · 1h · backtest sintético", x=0.075, ha="left", fontsize=17, weight="bold", y=0.97)
    fig.text(0.075, 0.925, "66 candles · 12–14/01/2026 UTC · janela 25 · níveis 2 · espaçamento por faixa · stop 3% · taxa 0,10% por execução", fontsize=11)
    width = 0.026
    for x, c, color in zip(dates, candles, colors):
        o, h, l, close = [float(c[k]) for k in ("open", "high", "low", "close")]
        price.vlines(x, l, h, color=color, linewidth=1)
        price.add_patch(Rectangle((x - width / 2, min(o, close)), width, max(abs(close - o), 0.1), facecolor=color, edgecolor=color))
    for key, label, color in [("grid_center", "Centro", "#ffc358"), ("grid_lower", "Limite inferior / compra", "#76a9ff"), ("grid_upper", "Limite superior", "#aa94ff")]:
        values = [float(i["values"][key]) if i["values"].get(key) is not None else float("nan") for i in data["indicators"]]
        price.plot(dates, values, label=label, color=color, linewidth=1.6)
    fills = [e for e in data["events"] if e["kind"] == "fill"]
    signal_ids = {e["signal_id"] for e in fills}
    buy, sell = fills
    first_values = next(i["values"] for i in data["indicators"] if i["values"])
    spacing = (float(first_values["grid_upper"]) - float(first_values["grid_lower"])) / data["run"]["parameters"]["levels"]
    target = float(buy["price"]) + spacing
    start = dates[times.index(buy["open_time_ms"])]
    end = dates[times.index(sell["open_time_ms"])]
    price.hlines(target, start, end, color="#f4a0b0", linestyle="--", linewidth=1.7, label="Alvo de venda (derivado)")
    for event in data["events"]:
        x = dates[times.index(event["open_time_ms"])]
        buy = event["side"] == "BUY"
        color = "#80edba" if buy else "#ffa1ac"
        if event["kind"] == "signal" and event["id"] in signal_ids:
            price.axvline(x, color=color, linestyle=":", alpha=0.7, label="Candle do sinal" if buy else None)
        elif event["kind"] == "fill":
            value = float(event["price"])
            price.scatter([x], [value], marker="^" if buy else "v", s=110, c=color, edgecolors="#101827", zorder=6)
            label = "COMPRA\n13/01 02h · 93.430,91" if buy else "VENDA\ncandle 13/01 06h · 95.452,635"
            price.annotate(label, (x, value), xytext=(12, -42) if buy else (12, 38), ha="left", textcoords="offset points", color=color, fontsize=9, weight="bold", bbox={"facecolor": "#101827", "edgecolor": "none", "alpha": 0.9, "pad": 1.5}, arrowprops={"arrowstyle": "-", "color": color})
    price.set_ylim(min(float(c["low"]) for c in candles) - 1000, max(float(c["high"]) for c in candles) + 700)
    price.set_ylabel("Preço (USDT/BTC)")
    price.legend(loc="upper left", facecolor="#1e293b", labelcolor="#edf2fa", edgecolor="#526077", ncol=3)
    price.text(0.985, 0.96, "Retorno líquido: +0,9798%\nLucro: +9,79837041843 USDT", transform=price.transAxes, ha="right", va="top", color="#a7f3d0", bbox={"facecolor": "#183d37", "edgecolor": "#37806c", "boxstyle": "round,pad=0.4"})
    volume.bar(dates, [float(c["base_volume"]) for c in candles], width=width, color=colors)
    volume.set_ylabel("Volume\n(BTC)")
    equity.plot(dates, [float(e["equity"]) for e in data["equity"]], color="#b6a0ff", linewidth=1.6)
    equity.axhline(1000, color="#94a3b8", linewidth=0.7, linestyle="--")
    equity.set_ylabel("Patrimônio\n(USDT)")
    for ax in (price, volume, equity):
        ax.grid(True)
        ax.yaxis.set_major_formatter(number)
    equity.xaxis.set_major_locator(mdates.HourLocator(byhour=[0, 12], tz=timezone.utc))
    equity.xaxis.set_major_formatter(mdates.DateFormatter("%d/%m %Hh", tz=timezone.utc))
    equity.set_xlim(dates[0] - 0.08, dates[-1] + 0.08)
    equity.set_xlabel("Abertura do candle (UTC)")
    fig.text(0.075, 0.035, "Fonte: processamento 96296b6c756349a3b90309d1d1836ce5 · Níveis, eventos e patrimônio exportados da API local.\nCandles sintéticos · Venda limitada pelo OHLC do candle das 06h; registro às 06:59:59.999 UTC, sem instante intrabar conhecido.", fontsize=9, color="#aab8cb")
    fig.savefig(BASE / "images/grid-trading.png", dpi=140)
    plt.close(fig)


if __name__ == "__main__":
    main()
