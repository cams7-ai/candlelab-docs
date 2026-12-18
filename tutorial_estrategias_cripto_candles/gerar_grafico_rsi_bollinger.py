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
    data = json.loads((BASE / "data/rsi-bollinger-processamento.json").read_text())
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
    fig, (price, rsi, volume, equity) = plt.subplots(
        4, 1, figsize=(15, 10), sharex=True, gridspec_kw={"height_ratios": [4.5, 1.3, 1.3, 1.3]},
    )
    fig.subplots_adjust(left=0.075, right=0.985, top=0.88, bottom=0.12, hspace=0.1)
    fig.suptitle("14 — RSI + Bollinger Bands | BTC/USDT · 1h · backtest sintético", x=0.075, ha="left", fontsize=17, weight="bold", y=0.97)
    fig.text(0.075, 0.925, "66 candles · 12–14/01/2026 UTC · Bollinger 30 × 1 · SMA 30 · RSI 14 · recuperação 43 · stop 3% · taxa 0,10% por execução", fontsize=11)
    width = 0.026
    for x, c, color in zip(dates, candles, colors):
        o, h, l, close = [float(c[k]) for k in ("open", "high", "low", "close")]
        price.vlines(x, l, h, color=color, linewidth=1)
        price.add_patch(Rectangle((x - width / 2, min(o, close)), width, max(abs(close - o), 0.1), facecolor=color, edgecolor=color))
    for key, label, color in [("sma", "SMA 30", "#ffc358"), ("bollinger_lower", "Banda inferior", "#76a9ff"), ("bollinger_upper", "Banda superior", "#aa94ff")]:
        values = [float(i["values"][key]) if i["values"][key] is not None else float("nan") for i in data["indicators"]]
        price.plot(dates, values, label=label, color=color, linewidth=1.6)
    lower = [float(i["values"]["bollinger_lower"]) if i["values"]["bollinger_lower"] is not None else float("nan") for i in data["indicators"]]
    upper = [float(i["values"]["bollinger_upper"]) if i["values"]["bollinger_upper"] is not None else float("nan") for i in data["indicators"]]
    price.fill_between(dates, lower, upper, color="#76a9ff", alpha=0.08)
    for event in data["events"]:
        x = dates[times.index(event["open_time_ms"])]
        buy = event["side"] == "BUY"
        color = "#80edba" if buy else "#ffa1ac"
        if event["kind"] == "signal":
            price.axvline(x, color=color, linestyle=":", alpha=0.7, label="Candle do sinal" if event["seq"] == 1 else None)
        elif event["kind"] == "fill":
            value = float(event["price"])
            price.scatter([x], [value], marker="^" if buy else "v", s=110, c=color, edgecolors="#101827", zorder=6)
            stamp = datetime.fromtimestamp(event["occurred_at_ms"] / 1000, timezone.utc).strftime("%d/%m %Hh")
            formatted = f"{value:,.2f}".replace(",", "_").replace(".", ",").replace("_", ".")
            label = f"{'COMPRA' if buy else 'VENDA'}\n{stamp} · {formatted}"
            offset = (-15, -48) if buy else (15, 48)
            price.annotate(label, (x, value), xytext=offset, ha="left" if offset[0] > 0 else "right", textcoords="offset points", color=color, fontsize=9, weight="bold", bbox={"facecolor": "#101827", "edgecolor": "none", "alpha": 0.9, "pad": 1.5}, arrowprops={"arrowstyle": "-", "color": color})
    price.set_ylim(min(float(c["low"]) for c in candles) - 600, max(float(c["high"]) for c in candles) + 700)
    price.set_ylabel("Preço (USDT/BTC)")
    price.legend(loc="upper left", facecolor="#1e293b", labelcolor="#edf2fa", edgecolor="#526077", ncol=3)
    price.text(0.985, 0.96, "Retorno líquido: +0,4865%\nLucro: +4,86542700875 USDT", transform=price.transAxes, ha="right", va="top", color="#a7f3d0", bbox={"facecolor": "#183d37", "edgecolor": "#37806c", "boxstyle": "round,pad=0.4"})
    rsi.plot(dates, [float(i["values"]["rsi"]) if i["values"]["rsi"] is not None else float("nan") for i in data["indicators"]], color="#69d5ef", linewidth=1.6, label="RSI 14")
    rsi.axhline(float(data["run"]["parameters"]["recovery"]), color="#ffc358", linewidth=1, linestyle="--", label="Recuperação: 43")
    rsi.set_ylim(0, 100)
    rsi.set_ylabel("RSI 14")
    rsi.legend(loc="upper left", facecolor="#1e293b", labelcolor="#edf2fa", edgecolor="#526077", fontsize=8, ncol=2)
    volume.bar(dates, [float(c["base_volume"]) for c in candles], width=width, color=colors)
    volume.set_ylabel("Volume\n(BTC)")
    equity.plot(dates, [float(e["equity"]) for e in data["equity"]], color="#b6a0ff", linewidth=1.6)
    equity.axhline(1000, color="#94a3b8", linewidth=0.7, linestyle="--")
    equity.set_ylabel("Patrimônio\n(USDT)")
    for ax in (price, rsi, volume, equity):
        ax.grid(True)
        ax.yaxis.set_major_formatter(number)
    equity.xaxis.set_major_locator(mdates.HourLocator(byhour=[0, 12], tz=timezone.utc))
    equity.xaxis.set_major_formatter(mdates.DateFormatter("%d/%m %Hh", tz=timezone.utc))
    equity.set_xlim(dates[0] - 0.08, dates[-1] + 0.08)
    equity.set_xlabel("Abertura do candle (UTC)")
    fig.text(0.075, 0.035, "Fonte: processamento 94160f17f1534967ae3efbafbd36d313 · Indicadores, eventos e patrimônio exportados da API local.\nCandles sintéticos; resultado de uma única operação, sem comprovação de desempenho em mercado real.", fontsize=9, color="#aab8cb")
    fig.savefig(BASE / "images/rsi-bollinger.png", dpi=140)
    plt.close(fig)


if __name__ == "__main__":
    main()
