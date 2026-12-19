"""Gera o PNG offline com séries, eventos e auxiliar exportados da API.

Dependência: matplotlib. Indicadores não são recalculados. O ROC e a
liquidez auxiliares vêm do snapshot Mockoon preservado no processamento.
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
    data = json.loads((BASE / "data/momentum-ranking-processamento.json").read_text())
    candles, indicators = data["candles"], data["indicators"]
    auxiliary = json.loads(data["run"]["parameters"]["auxiliary_json"])
    times = [c["open_time_ms"] for c in candles]
    assert times == [i["open_time_ms"] for i in indicators]
    assert times == [e["open_time_ms"] for e in data["equity"]]
    assert times == [a["open_time_ms"] for a in auxiliary]
    dates = [mdates.date2num(datetime.fromtimestamp(t / 1000, timezone.utc)) for t in times]
    colors = ["#25c3a2" if float(c["close"]) >= float(c["open"]) else "#f26c7c" for c in candles]
    number = FuncFormatter(lambda v, _: f"{v:,.0f}".replace(",", "."))

    def series(key):
        return [float(i["values"][key]) if i["values"][key] is not None else float("nan") for i in indicators]

    plt.rcParams.update({
        "font.size": 10, "figure.facecolor": "#101827", "axes.facecolor": "#101827",
        "text.color": "#edf2fa", "axes.labelcolor": "#cbd5e1",
        "xtick.color": "#cbd5e1", "ytick.color": "#cbd5e1", "axes.edgecolor": "#526077",
        "grid.color": "#526077", "grid.alpha": 0.3,
    })
    fig, (price, roc, rank, liquidity, volume, equity) = plt.subplots(
        6, 1, figsize=(15, 13), sharex=True,
        gridspec_kw={"height_ratios": [4.8, 1.4, 0.9, 1.2, 1.2, 1.4]},
    )
    fig.subplots_adjust(left=0.08, right=0.985, top=0.89, bottom=0.10, hspace=0.16)
    fig.suptitle("18 — Momentum + Ranking de moedas | BTC/USDT · 1h · backtest sintético", x=0.08, ha="left", fontsize=15, weight="bold", y=0.97)
    fig.text(0.08, 0.938, "66 candles · 12–14/01/2026 UTC · ROC 5 · EMA 2 · média de volume 2 · top 3 · liquidez mínima 1 milhão USDT", fontsize=10)
    fig.text(0.08, 0.916, "Fonte: replay Mockoon BTC/ETH · ROC auxiliar > −1% · stop 3% · taxa 0,10% por preenchimento", fontsize=10)
    width = 0.026
    for date, c, color in zip(dates, candles, colors):
        o, h, l, close = [float(c[k]) for k in ("open", "high", "low", "close")]
        price.vlines(date, l, h, color=color, linewidth=1)
        price.add_patch(Rectangle((date - width / 2, min(o, close)), width, max(abs(close - o), 0.1), facecolor=color, edgecolor=color))
    price.plot(dates, series("ema"), color="#ffc358", linewidth=1.5, label="EMA 2 (API)")
    counts = {"BUY": 0, "SELL": 0}
    fills = [e for e in data["events"] if e["kind"] == "fill"]
    assert len(fills) == 12
    for event in fills:
        date = dates[times.index(event["open_time_ms"])]
        buy = event["side"] == "BUY"
        color = "#80edba" if buy else "#ffa1ac"
        value = float(event["price"])
        counts[event["side"]] += 1
        trade = counts[event["side"]]
        price.scatter([date], [value], marker="^" if buy else "v", s=65, c=color, edgecolors="#101827", zorder=6)
        # Alternate offsets separate consecutive fills without changing candle positions.
        offset = -34 if buy else 30
        if trade in (5, 6):
            offset += (-17 if buy else 17) * (trade % 2)
        price.annotate(f"{'C' if buy else 'V'}{trade}", (date, value), xytext=(0, offset), ha="center", textcoords="offset points", color=color, fontsize=8, weight="bold", bbox={"facecolor": "#101827", "edgecolor": "none", "alpha": 0.9, "pad": 1}, arrowprops={"arrowstyle": "-", "color": color})
    price.set_ylim(min(float(c["low"]) for c in candles) - 450, max(float(c["high"]) for c in candles) + 1100)
    price.set_ylabel("Preço (USDT/BTC)")
    legend = dict(facecolor="#1e293b", labelcolor="#edf2fa", edgecolor="#526077", fontsize=8)
    price.legend(loc="upper left", **legend)
    price.text(0.985, 0.96, "Retorno líquido: +0,598648%\n4 vencedoras · 2 perdedoras", transform=price.transAxes, ha="right", va="top", color="#a7f3d0", bbox={"facecolor": "#183d37", "edgecolor": "#37806c", "boxstyle": "round,pad=0.4"})
    roc.plot(dates, series("roc"), color="#69d5ef", linewidth=1.4, label="ROC 5 interno (fechamento)")
    roc.plot(dates, [float(a["universe"]["BTCUSDT"]["roc"]) for a in auxiliary], color="#ffc358", linewidth=1.1, label="ROC BTC auxiliar (snapshot da abertura)")
    roc.axhline(0, color="#94a3b8", linewidth=0.7, linestyle=":")
    roc.axhline(-1, color="#f26c7c", linewidth=0.8, linestyle="--", label="Limiar auxiliar −1%")
    roc.set_ylabel("ROC (%)")
    roc.set_ylim(-1.1, 1.65)
    roc.legend(loc="upper left", ncol=3, **legend)
    roc.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:.1f}".replace(".", ",")))
    rank.plot(dates, series("rank"), color="#69d5ef", linewidth=1.4, drawstyle="steps-mid", label="Posição de BTC no universo elegível (API)")
    rank.axhline(3, color="#ffc358", linewidth=0.8, linestyle="--")
    rank.set_yticks([1, 2, 3]); rank.set_ylim(3.3, 0.7)
    rank.set_ylabel("Ranking\n(top 3)")
    rank.legend(loc="lower right", **legend)
    for symbol, color in [("BTCUSDT", "#ffc358"), ("ETHUSDT", "#aa94ff")]:
        liquidity.plot(dates, [float(a["universe"][symbol]["liquidity"]) / 1_000_000 for a in auxiliary], color=color, linewidth=1.3, label=symbol)
    liquidity.axhline(1, color="#f26c7c", linewidth=0.8, linestyle="--", label="Mínimo 1 milhão USDT")
    liquidity.set_ylabel("Liquidez auxiliar\n(milhões USDT)")
    liquidity.legend(loc="upper left", ncol=3, **legend)
    volume.bar(dates, [float(c["base_volume"]) for c in candles], width=width, color=colors)
    volume.plot(dates, series("volume_mean"), color="#ffc358", linewidth=1.5, label="Média dos 2 volumes anteriores (API)")
    volume.set_ylabel("Volume\n(BTC)")
    volume.legend(loc="upper right", **legend)
    equity.plot(dates, [float(e["equity"]) for e in data["equity"]], color="#b6a0ff", linewidth=1.5)
    equity.axhline(1000, color="#94a3b8", linestyle="--", linewidth=0.7)
    equity.set_ylabel("Patrimônio\n(USDT)")
    for axis in (price, roc, rank, liquidity, volume, equity):
        axis.grid(True)
        if axis != roc:
            axis.yaxis.set_major_formatter(number)
    equity.xaxis.set_major_locator(mdates.HourLocator(byhour=[0, 12], tz=timezone.utc))
    equity.xaxis.set_major_formatter(mdates.DateFormatter("%d/%m %Hh", tz=timezone.utc))
    equity.set_xlim(dates[0] - 0.08, dates[-1] + 0.08)
    equity.set_xlabel("Abertura do candle (UTC)")
    fig.text(0.08, 0.03, "Fonte: processamento 6af67e7093484d3fb6db115cee2234b1 · Candles, indicadores, eventos, patrimônio e auxiliar preservados da API.\nDados sintéticos · C1–C6 = COMPRA; V1–V6 = VENDA · Preenchimentos na abertura seguinte ao sinal · Sem posição final.", fontsize=9, color="#aab8cb")
    fig.savefig(BASE / "images/momentum-ranking.png", dpi=140)
    plt.close(fig)


if __name__ == "__main__":
    main()
