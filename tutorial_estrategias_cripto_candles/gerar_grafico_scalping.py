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
    data = json.loads((BASE / "data/scalping-processamento.json").read_text())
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
    fig, (price, spread, flow, volume, equity) = plt.subplots(
        5, 1, figsize=(15, 11.5), sharex=True, gridspec_kw={"height_ratios": [4.5, 1, 1, 1.2, 1.3]},
    )
    fig.subplots_adjust(left=0.075, right=0.985, top=0.88, bottom=0.12, hspace=0.1)
    fig.suptitle("07 — Scalping | BTC/USDT · 1h · backtest sintético", x=0.075, ha="left", fontsize=17, weight="bold", y=0.97)
    fig.text(0.075, 0.925, "66 candles · 12–14/01/2026 UTC · VWAP diária UTC · spread ≤ 10 bps · fluxo > 0 · max_hold 6 · stop 3% · taxa 0,10% por execução", fontsize=11)
    width = 0.026
    for x, c, color in zip(dates, candles, colors):
        o, h, l, close = [float(c[k]) for k in ("open", "high", "low", "close")]
        price.vlines(x, l, h, color=color, linewidth=1)
        price.add_patch(Rectangle((x - width / 2, min(o, close)), width, max(abs(close - o), 0.1), facecolor=color, edgecolor=color))
    for day_index, day in enumerate(sorted({t // 86400000 for t in times})):
        indexes = [n for n, t in enumerate(times) if t // 86400000 == day]
        price.plot([dates[n] for n in indexes], [float(data["indicators"][n]["values"]["vwap"]) for n in indexes], color="#ffc358", linewidth=1.6, label="VWAP diária UTC" if day_index == 0 else None)
    counts = {"BUY": 0, "SELL": 0}
    for event in data["events"]:
        x = dates[times.index(event["open_time_ms"])]
        buy = event["side"] == "BUY"
        color = "#80edba" if buy else "#ffa1ac"
        if event["kind"] == "signal":
            price.axvline(x, color=color, linestyle=":", alpha=0.7, label="Candle do sinal" if event["seq"] == 1 else None)
        elif event["kind"] == "fill":
            value = float(event["price"])
            price.scatter([x], [value], marker="^" if buy else "v", s=110, c=color, edgecolors="#101827", zorder=6)
            counts[event["side"]] += 1
            trade = counts[event["side"]]
            stamp = datetime.fromtimestamp(event["occurred_at_ms"] / 1000, timezone.utc).strftime("%d/%m %Hh")
            formatted = f"{value:,.2f}".replace(",", "_").replace(".", ",").replace("_", ".")
            label = f"{'COMPRA' if buy else 'VENDA'} {trade}\n{stamp} · {formatted}"
            offset = {("BUY", 1): (10, -45), ("SELL", 1): (10, 35), ("BUY", 2): (-10, -45), ("SELL", 2): (10, 40), ("BUY", 3): (-10, -45), ("SELL", 3): (10, 40)}[(event["side"], trade)]
            price.annotate(label, (x, value), xytext=offset, ha="left" if offset[0] > 0 else "right", textcoords="offset points", color=color, fontsize=9, weight="bold", bbox={"facecolor": "#101827", "edgecolor": "none", "alpha": 0.9, "pad": 1.5}, arrowprops={"arrowstyle": "-", "color": color})
    price.set_ylim(min(float(c["low"]) for c in candles) - 200, max(float(c["high"]) for c in candles) + 700)
    price.set_ylabel("Preço (USDT/BTC)")
    price.legend(loc="upper left", facecolor="#1e293b", labelcolor="#edf2fa", edgecolor="#526077", ncol=3)
    price.text(0.985, 0.96, "Retorno líquido: +0,9593%\nLucro: +9,5932958 USDT", transform=price.transAxes, ha="right", va="top", color="#a7f3d0", bbox={"facecolor": "#183d37", "edgecolor": "#37806c", "boxstyle": "round,pad=0.4"})
    spread.plot(dates, [float(i["values"]["spread_bps"]) for i in data["indicators"]], color="#69d5ef", linewidth=1.6)
    spread.axhline(10, color="#ffc358", linewidth=1, linestyle="--", label="Limite: 10 bps")
    spread.set_ylim(0, 11)
    spread.set_ylabel("Spread\n(bps)")
    spread.legend(loc="upper left", facecolor="#1e293b", labelcolor="#edf2fa", edgecolor="#526077", fontsize=8)
    flow.plot(dates, [float(i["values"]["flow"]) for i in data["indicators"]], color="#a0edba", linewidth=1.6)
    flow.axhline(0, color="#94a3b8", linewidth=0.7, linestyle="--")
    flow.set_ylim(-1, 1)
    flow.set_ylabel("Fluxo")
    flow.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:.1f}".replace(".", ",")))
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
    flow.grid(True)
    equity.set_xlabel("Abertura do candle (UTC)")
    fig.text(0.075, 0.035, "Fonte: processamento fe9669a6a72e404d92200589a3fc5706 · Indicadores, eventos e patrimônio exportados da API local.\nCandles e auxiliar sintéticos · Compras no ask, vendas no bid · 0,01 BTC por operação, limitado pela capacidade do snapshot.", fontsize=9, color="#aab8cb")
    fig.savefig(BASE / "images/scalping.png", dpi=140)
    plt.close(fig)


if __name__ == "__main__":
    main()
