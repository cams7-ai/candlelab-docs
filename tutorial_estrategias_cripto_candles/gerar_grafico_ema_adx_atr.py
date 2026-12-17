"""Gera o PNG offline com as séries e os seis preenchimentos da API.

Dependência: matplotlib. Indicadores não são recalculados; ausências de
atr_stop separam as operações e pontos isolados são preservados.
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
    data = json.loads((BASE / "data/ema-adx-atr-processamento.json").read_text())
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
    fig.suptitle("13 — Trend Following + ADX + ATR | BTC/USDT · 1h · backtest sintético", x=0.08, ha="left", fontsize=15, weight="bold", y=0.97)
    fig.text(0.08, 0.925, "66 candles · 12–14/01/2026 UTC · EMA 8/21 · ADX/ATR 14 · trailing 2 ATR · C = COMPRA, V = VENDA", fontsize=10)
    width = 0.026
    for date, c, color in zip(dates, candles, colors):
        o, h, l, close = [float(c[k]) for k in ("open", "high", "low", "close")]
        price.vlines(date, l, h, color=color, linewidth=1)
        price.add_patch(Rectangle((date - width / 2, min(o, close)), width, max(abs(close - o), 0.1), facecolor=color, edgecolor=color))
    price.plot(dates, series("ema_short"), color="#ffc358", linewidth=1.5, label="EMA 8")
    price.plot(dates, series("ema_long"), color="#76a9ff", linewidth=1.5, label="EMA 21")
    price.plot(dates, series("atr_stop"), color="#c39dff", linewidth=1.3, marker=".", markersize=3, label="Trailing 2 ATR (API)")
    counts = {"BUY": 0, "SELL": 0}
    for event in data["events"]:
        date = dates[times.index(event["open_time_ms"])]
        buy = event["side"] == "BUY"
        color = "#80edba" if buy else "#ffa1ac"
        if event["kind"] == "signal":
            price.axvline(date, color=color, linestyle=":", linewidth=0.9, alpha=0.65, label="Candle do sinal" if event["seq"] == 1 else None)
        elif event["kind"] == "fill":
            value = float(event["price"])
            counts[event["side"]] += 1
            trade = counts[event["side"]]
            price.scatter([date], [value], marker="^" if buy else "v", s=75, c=color, edgecolors="#101827", zorder=6)
            label = f"{'C' if buy else 'V'}{trade}\n{'COMPRA' if buy else 'VENDA'}"
            price.annotate(label, (date, value), xytext=(0, -28 if buy else 28), ha="center", textcoords="offset points", color=color, fontsize=7, weight="bold", bbox={"facecolor": "#101827", "edgecolor": "none", "alpha": 0.9, "pad": 1}, arrowprops={"arrowstyle": "-", "color": color})
    price.set_ylim(min(float(c["low"]) for c in candles) - 250, max(float(c["high"]) for c in candles) + 1400)
    price.set_ylabel("Preço (USDT/BTC)")
    price.legend(loc="upper left", facecolor="#1e293b", labelcolor="#edf2fa", edgecolor="#526077", fontsize=8, ncol=2)
    price.text(0.985, 0.96, "Retorno líquido: +1,0216%\n1 vencedora · 2 perdedoras", transform=price.transAxes, ha="right", va="top", color="#a7f3d0", bbox={"facecolor": "#183d37", "edgecolor": "#37806c", "boxstyle": "round,pad=0.4"})
    adx.plot(dates, series("adx"), color="#69d5ef", linewidth=1.5)
    adx.axhline(float(data["run"]["parameters"]["adx_limit"]), color="#ffc358", linewidth=0.9, linestyle="--", label="Entrada: ADX > 25")
    adx.set_ylabel("ADX 14")
    adx.set_ylim(0, 100)
    adx.legend(loc="upper left", facecolor="#1e293b", labelcolor="#edf2fa", edgecolor="#526077", fontsize=8)
    atr.plot(dates, series("atr"), color="#c39dff", linewidth=1.5)
    atr.set_ylabel("ATR 14\n(USDT)")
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
    fig.text(0.08, 0.035, "Fonte: processamento fb9389edfce7483485f5c035fd15e464 · Candles, indicadores, eventos e patrimônio exportados da API local.\nDados sintéticos · Três saídas por fechamento abaixo da EMA 21; trailing ATR e stop percentual não dispararam · Taxa 0,10% por preenchimento.", fontsize=9, color="#aab8cb")
    fig.savefig(BASE / "images/ema-adx-atr.png", dpi=140)
    plt.close(fig)


if __name__ == "__main__":
    main()
