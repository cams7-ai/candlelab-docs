"""Gera o PNG offline com a exportação da API e seu snapshot auxiliar.

Dependência: matplotlib. A margem líquida A→B é derivada das quotes e custos;
edge_bps, candles e patrimônio são usados sem recalcular as séries da API.
"""

import json
from datetime import datetime, timezone
from decimal import Decimal
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from matplotlib.ticker import FuncFormatter


BASE = Path(__file__).resolve().parent


def main():
    data = json.loads((BASE / "data/arbitragem-processamento.json").read_text())
    candles = data["candles"]
    params = data["run"]["parameters"]
    auxiliary = json.loads(params["auxiliary_json"])
    times = [c["open_time_ms"] for c in candles]
    assert times == [i["open_time_ms"] for i in data["indicators"]]
    assert times == [e["open_time_ms"] for e in data["equity"]]
    assert times == [r["open_time_ms"] for r in auxiliary]
    dates = [mdates.date2num(datetime.fromtimestamp(t / 1000, timezone.utc)) for t in times]
    colors = ["#25c3a2" if float(c["close"]) >= float(c["open"]) else "#f26c7c" for c in candles]
    number = FuncFormatter(lambda v, _: f"{v:,.0f}".replace(",", "."))
    plt.rcParams.update({
        "font.size": 10, "figure.facecolor": "#101827", "axes.facecolor": "#101827",
        "text.color": "#edf2fa", "axes.labelcolor": "#cbd5e1",
        "xtick.color": "#cbd5e1", "ytick.color": "#cbd5e1", "axes.edgecolor": "#526077",
        "grid.color": "#526077", "grid.alpha": 0.3,
    })
    fig, (price, quotes, edge, volume, equity) = plt.subplots(
        5, 1, figsize=(15, 11.5), sharex=True,
        gridspec_kw={"height_ratios": [4, 1.6, 1.5, 1, 1.2]},
    )
    fig.subplots_adjust(left=0.075, right=0.985, top=0.88, bottom=0.12, hspace=0.12)
    fig.suptitle("08 — Arbitragem | BTC/USDT · 1h · backtest sintético", x=0.075, ha="left", fontsize=17, weight="bold", y=0.97)
    fig.text(0.075, 0.925, "66 candles · 12–14/01/2026 UTC · mínimo líquido 1 bp · transferência 0 · taxa 0,10% por perna", fontsize=11)
    width = 0.026
    for date, c, color in zip(dates, candles, colors):
        o, h, l, close = [float(c[k]) for k in ("open", "high", "low", "close")]
        price.vlines(date, l, h, color=color, linewidth=1)
        price.add_patch(Rectangle((date - width / 2, min(o, close)), width, max(abs(close - o), 0.1), facecolor=color, edgecolor=color))
    signal = next(e for e in data["events"] if e["kind"] == "signal")
    price.axvline(dates[times.index(signal["open_time_ms"])] , color="#80edba", linestyle=":", alpha=0.7, label="Candle do primeiro sinal")
    skipped = next(e for e in data["events"] if e["kind"] == "skipped")
    skip_date = dates[times.index(skipped["open_time_ms"])]
    price.axvline(skip_date, color="#aab8cb", linestyle="-.", linewidth=1, alpha=0.7, label="Segundo sinal descartado")
    price.text(skip_date + 0.05, 0.12, "13/01 03h\nNET_EDGE_DISAPPEARED", transform=price.get_xaxis_transform(), fontsize=8, color="#cbd5e1", bbox={"facecolor": "#101827", "edgecolor": "none", "alpha": 0.9})
    for e in (e for e in data["events"] if e["kind"] == "fill"):
        date = dates[times.index(e["open_time_ms"])]
        buy = e["side"] == "BUY"
        value = float(e["price"])
        color = "#80edba" if buy else "#ffa1ac"
        price.scatter([date], [value], marker="^" if buy else "v", s=110, c=color, edgecolors="#101827", zorder=6)
        label = "COMPRA A · ask 94.914,25\n13/01 02h" if buy else "VENDA B · bid 95.244,25\n13/01 02h (mesmo instante)"
        price.annotate(label, (date, value), xytext=(-15, -42) if buy else (15, 42), ha="right" if buy else "left", textcoords="offset points", color=color, fontsize=9, weight="bold", bbox={"facecolor": "#101827", "edgecolor": "none", "alpha": 0.9, "pad": 1.5}, arrowprops={"arrowstyle": "-", "color": color})
    price.set_ylim(min(float(c["low"]) for c in candles) - 350, max(float(c["high"]) for c in candles) + 500)
    price.set_ylabel("Preço (USDT/BTC)")
    price.legend(loc="upper left", facecolor="#1e293b", labelcolor="#edf2fa", edgecolor="#526077", fontsize=8)
    price.text(0.985, 0.96, "Retorno da carteira: +0,1398415%\nLucro líquido: +1,398415 USDT", transform=price.transAxes, ha="right", va="top", color="#a7f3d0", bbox={"facecolor": "#183d37", "edgecolor": "#37806c", "boxstyle": "round,pad=0.4"})
    quotes.plot(dates, [float(r["ask"]) for r in auxiliary], color="#ffc358", linewidth=1.4, label="Ask A (compra)")
    quotes.plot(dates, [float(r["bid_b"]) for r in auxiliary], color="#aa94ff", linewidth=1.2, label="Bid B (venda)")
    quotes.set_ylabel("Quotes\n(USDT/BTC)")
    quotes.legend(loc="upper left", facecolor="#1e293b", labelcolor="#edf2fa", edgecolor="#526077", fontsize=8, ncol=2)
    fee = Decimal(data["session"]["fee_rate"])
    transfer = Decimal(params["transfer_rate"])
    net = [float((Decimal(r["bid_b"]) * (1 - fee) - Decimal(r["ask"]) * (1 + fee + transfer)) / Decimal(r["ask"]) * 10000) for r in auxiliary]
    edge.plot(dates, [float(i["values"]["edge_bps"]) for i in data["indicators"]], color="#69d5ef", linewidth=1.4, label="edge_bps bruto (API)")
    edge.plot(dates, net, color="#b6a0ff", linewidth=1.2, label="Margem líquida A→B (derivada)")
    edge.axhline(float(params["min_edge_bps"]), color="#ffc358", linewidth=0.8, linestyle="--", label="Mínimo líquido: 1 bp")
    edge.set_ylabel("Margem\n(bps)")
    edge.legend(loc="upper right", facecolor="#1e293b", labelcolor="#edf2fa", edgecolor="#526077", fontsize=7, ncol=3)
    volume.bar(dates, [float(c["base_volume"]) for c in candles], width=width, color=colors)
    volume.set_ylabel("Volume\n(BTC)")
    equity.plot(dates, [float(e["equity"]) for e in data["equity"]], color="#b6a0ff", linewidth=1.6)
    equity.set_ylabel("Patrimônio\n(USDT)")
    equity.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:,.1f}".replace(",", "_").replace(".", ",").replace("_", ".")))
    for ax in (price, quotes, edge, volume, equity):
        ax.grid(True)
    for ax in (price, quotes, volume):
        ax.yaxis.set_major_formatter(number)
    equity.xaxis.set_major_locator(mdates.HourLocator(byhour=[0, 12], tz=timezone.utc))
    equity.xaxis.set_major_formatter(mdates.DateFormatter("%d/%m %Hh", tz=timezone.utc))
    equity.set_xlim(dates[0] - 0.08, dates[-1] + 0.08)
    equity.set_xlabel("Abertura do candle (UTC)")
    fig.text(0.075, 0.035, "Fonte: processamento 8fcc8e703366409896e02bae9cc1a247 · API local e snapshot auxiliar de demonstração.\nCandles e quotes sintéticos · 0,01 BTC por perna · Compra e venda atômicas no mesmo instante, com contas pré-financiadas.", fontsize=9, color="#aab8cb")
    fig.savefig(BASE / "images/arbitragem.png", dpi=140)
    plt.close(fig)


if __name__ == "__main__":
    main()
