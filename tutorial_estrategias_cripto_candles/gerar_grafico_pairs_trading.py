"""Gera o PNG offline com as duas pernas e as séries exportadas da API.

Dependência: matplotlib. O painel ETH usa fechamentos; o auxiliar não contém
OHLC completo. Eventos identificam o ativo e os preços de abertura executados.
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
    data = json.loads((BASE / "data/pairs-trading-processamento.json").read_text())
    candles, indicators = data["candles"], data["indicators"]
    times = [c["open_time_ms"] for c in candles]
    auxiliary = json.loads(data["run"]["parameters"]["auxiliary_json"])
    assert times == [i["open_time_ms"] for i in indicators]
    assert times == [e["open_time_ms"] for e in data["equity"]]
    assert times == [r["open_time_ms"] for r in auxiliary]
    dates = [mdates.date2num(datetime.fromtimestamp(t / 1000, timezone.utc)) for t in times]
    colors = ["#25c3a2" if float(c["close"]) >= float(c["open"]) else "#f26c7c" for c in candles]
    number = FuncFormatter(lambda v, _: f"{v:,.0f}".replace(",", "."))
    plt.rcParams.update({
        "font.size": 9, "figure.facecolor": "#101827", "axes.facecolor": "#101827",
        "text.color": "#edf2fa", "axes.labelcolor": "#cbd5e1",
        "xtick.color": "#cbd5e1", "ytick.color": "#cbd5e1", "axes.edgecolor": "#526077",
        "grid.color": "#526077", "grid.alpha": 0.3,
    })
    fig, (btc, eth, zscore, positions, volume, equity) = plt.subplots(
        6, 1, figsize=(15, 14), sharex=True,
        gridspec_kw={"height_ratios": [3.5, 2.1, 1.4, 1.2, 1, 1.4]},
    )
    fig.subplots_adjust(left=0.085, right=0.915, top=0.89, bottom=0.105, hspace=0.16)
    fig.suptitle("11 — Pairs Trading | BTC comprado / ETH vendido · 1h · backtest sintético", x=0.085, ha="left", fontsize=15, weight="bold", y=0.97)
    fig.text(0.085, 0.935, "66 candles · 12–14/01/2026 UTC · z-score 20 · entrada < -2 · saída ≥ 0 ou < -4 · taxa 0,10% por preenchimento", fontsize=10)
    width = 0.026
    for date, c, color in zip(dates, candles, colors):
        o, h, l, close = [float(c[k]) for k in ("open", "high", "low", "close")]
        btc.vlines(date, l, h, color=color, linewidth=1)
        btc.add_patch(Rectangle((date - width / 2, min(o, close)), width, max(abs(close - o), 0.1), facecolor=color, edgecolor=color))
    btc.set_ylabel("BTC/USDT\n(candles)")
    btc.set_ylim(min(float(c["low"]) for c in candles) - 700, max(float(c["high"]) for c in candles) + 1200)
    eth_values = [float(i["values"]["eth_price"]) for i in indicators]
    eth.plot(dates, eth_values, color="#76a9ff", linewidth=1.5, label="Fechamento ETH (API: eth_price)")
    eth.set_ylim(min(eth_values) - 20, max(eth_values) + 25)
    eth.set_ylabel("ETH/USDT\n(fechamento)")
    eth.legend(loc="upper left", facecolor="#1e293b", labelcolor="#edf2fa", edgecolor="#526077", fontsize=8)
    cycle = 0
    cycles = {}
    for event in data["events"]:
        if event["kind"] == "signal":
            if event["side"] == "BUY":
                cycle += 1
            cycles[event["id"]] = cycle
            date = dates[times.index(event["open_time_ms"])]
            color = "#80edba" if event["side"] == "BUY" else "#ffa1ac"
            btc.axvline(date, color=color, linestyle=":", alpha=0.6)
            zscore.axvline(date, color=color, linestyle=":", alpha=0.6)
        elif event["kind"] == "fill":
            date, value = dates[times.index(event["open_time_ms"])], float(event["price"])
            asset, buy = event["asset"], event["side"] == "BUY"
            color = "#80edba" if buy else "#ffa1ac"
            axis = btc if asset == "BTC" else eth
            axis.scatter([date], [value], marker="^" if buy else "v", s=75, c=color, edgecolors="#101827", zorder=6)
            stamp = datetime.fromtimestamp(event["occurred_at_ms"] / 1000, timezone.utc).strftime("%d/%m %Hh")
            formatted = f"{value:,.2f}".replace(",", "_").replace(".", ",").replace("_", ".")
            action = "COMPRA BTC" if asset == "BTC" and buy else "VENDA BTC" if asset == "BTC" else "RECOMPRA ETH" if buy else "VENDA ETH (short)"
            offset = (-12, -38) if asset == "BTC" and buy else (12, 35) if asset == "BTC" else (12, -32) if buy else (-12, 30)
            axis.annotate(f"{action} · par {cycles[event['signal_id']]}\n{stamp} · {formatted}", (date, value), xytext=offset, ha="right" if offset[0] < 0 else "left", textcoords="offset points", color=color, fontsize=8, weight="bold", bbox={"facecolor": "#101827", "edgecolor": "none", "alpha": 0.9, "pad": 1.5}, arrowprops={"arrowstyle": "-", "color": color})
    btc.scatter([dates[-1]], [float(candles[-1]["close"])], c="#d4c1ff", s=35, edgecolors="#101827", zorder=6)
    btc.annotate("PAR 2 ABERTO", (dates[-1], float(candles[-1]["close"])), xytext=(-10, 38), ha="right", textcoords="offset points", color="#d4c1ff", fontsize=8, weight="bold", arrowprops={"arrowstyle": "-", "color": "#d4c1ff"})
    btc.text(0.985, 0.96, "Retorno patrimonial: +0,05189167%\n1 par encerrado · 1 par aberto", transform=btc.transAxes, ha="right", va="top", color="#a7f3d0", bbox={"facecolor": "#183d37", "edgecolor": "#37806c", "boxstyle": "round,pad=0.4"})
    zscore.plot(dates, [float(i["values"]["zscore"]) if i["values"]["zscore"] is not None else float("nan") for i in indicators], color="#69d5ef", linewidth=1.5)
    for value, label, color in [(0, "Normalização: 0", "#94a3b8"), (-2, "Entrada: -2", "#80edba"), (-4, "Stop relativo: -4", "#ffa1ac")]:
        zscore.axhline(value, color=color, linestyle="--", linewidth=0.8, label=label)
    zscore.set_ylabel("Z-score\n(20 razões)")
    zscore.legend(loc="upper left", facecolor="#1e293b", labelcolor="#edf2fa", edgecolor="#526077", fontsize=7, ncol=3)
    positions.step(dates, [float(i["values"]["btc_position"]) for i in indicators], where="post", color="#80edba", linewidth=1.5, label="BTC comprado")
    short_axis = positions.twinx()
    short_axis.step(dates, [float(i["values"]["eth_short_position"]) for i in indicators], where="post", color="#ffa1ac", linestyle="--", linewidth=1.3, label="ETH vendido (magnitude)")
    positions.set_ylabel("Posição BTC")
    short_axis.set_ylabel("ETH vendido")
    positions.set_ylim(-0.0002, 0.0065)
    short_axis.set_ylim(-0.005, 0.22)
    positions.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:.3f}".replace(".", ",")))
    short_axis.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:.2f}".replace(".", ",")))
    positions.legend(loc="upper left", facecolor="#1e293b", labelcolor="#edf2fa", edgecolor="#526077", fontsize=7)
    short_axis.legend(loc="upper right", facecolor="#1e293b", labelcolor="#edf2fa", edgecolor="#526077", fontsize=7)
    volume.bar(dates, [float(c["base_volume"]) for c in candles], width=width, color=colors)
    volume.set_ylabel("Volume BTC")
    equity.plot(dates, [float(e["equity"]) for e in data["equity"]], color="#b6a0ff", linewidth=1.5)
    equity.axhline(1000, color="#94a3b8", linestyle="--", linewidth=0.7)
    equity.set_ylabel("Patrimônio\n(USDT)")
    equity.set_xlabel("Abertura do candle (UTC)")
    for axis in (btc, eth, zscore, positions, volume, equity):
        axis.grid(True)
    for axis in (btc, eth, volume):
        axis.yaxis.set_major_formatter(number)
    equity.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:,.1f}".replace(",", "_").replace(".", ",").replace("_", ".")))
    equity.xaxis.set_major_locator(mdates.HourLocator(byhour=[0, 12], tz=timezone.utc))
    equity.xaxis.set_major_formatter(mdates.DateFormatter("%d/%m %Hh", tz=timezone.utc))
    equity.set_xlim(dates[0] - 0.08, dates[-1] + 0.08)
    fig.text(0.085, 0.035, "Fonte: processamento db0d25d5fddf460db72ce510f4c2a2f5 · API local e auxiliar ETH de demonstração.\nBTC e ETH sintéticos · Seis preenchimentos, não seis pares · Custos incluem taxas e empréstimo; o segundo par permanece exposto.", fontsize=9, color="#aab8cb")
    fig.savefig(BASE / "images/pairs-trading.png", dpi=140)
    plt.close(fig)


if __name__ == "__main__":
    main()
