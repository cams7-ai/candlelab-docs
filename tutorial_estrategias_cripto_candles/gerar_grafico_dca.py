"""Gera o PNG offline a partir da exportação do processamento DCA.

Dependência: matplotlib. O motor não exporta indicadores para DCA; preço médio
sem taxas e BTC acumulado são derivados dos preenchimentos de compra.
"""

import json
from datetime import datetime, timezone
from decimal import Decimal, localcontext
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from matplotlib.ticker import FuncFormatter


BASE = Path(__file__).resolve().parent


def main():
    data = json.loads((BASE / "data/dca-processamento.json").read_text())
    candles = data["candles"]
    times = [c["open_time_ms"] for c in candles]
    assert times == [i["open_time_ms"] for i in data["indicators"]]
    assert times == [e["open_time_ms"] for e in data["equity"]]
    assert data["run"]["series_metadata"] == {}
    assert all(i["values"] == {} for i in data["indicators"])
    fills = [e for e in data["events"] if e["kind"] == "fill"]
    assert len(fills) == 3 and all(e["side"] == "BUY" for e in fills)
    dates = [mdates.date2num(datetime.fromtimestamp(t / 1000, timezone.utc)) for t in times]
    averages, holdings = [], []
    with localcontext() as context:
        context.prec = 50
        gross = quantity = Decimal(0)
        for time in times:
            for fill in (e for e in fills if e["open_time_ms"] == time):
                gross += Decimal(fill["gross"])
                quantity += Decimal(fill["quantity"])
            averages.append(float(gross / quantity) if quantity else float("nan"))
            holdings.append(float(quantity))
    number = FuncFormatter(lambda v, _: f"{v:,.0f}".replace(",", "."))
    colors = ["#25c3a2" if float(c["close"]) >= float(c["open"]) else "#f26c7c" for c in candles]
    plt.rcParams.update({
        "font.size": 10, "figure.facecolor": "#101827", "axes.facecolor": "#101827",
        "text.color": "#edf2fa", "axes.labelcolor": "#cbd5e1",
        "xtick.color": "#cbd5e1", "ytick.color": "#cbd5e1", "axes.edgecolor": "#526077",
        "grid.color": "#526077", "grid.alpha": 0.3,
    })
    fig, (price, position, volume, equity) = plt.subplots(
        4, 1, figsize=(15, 10), sharex=True,
        gridspec_kw={"height_ratios": [4.5, 1.1, 1.1, 1.3]},
    )
    fig.subplots_adjust(left=0.08, right=0.985, top=0.88, bottom=0.12, hspace=0.12)
    fig.suptitle("09 — DCA — compras periódicas | BTC/USDT · 1h · backtest sintético", x=0.08, ha="left", fontsize=16, weight="bold", y=0.97)
    fig.text(0.08, 0.925, "66 candles · 12–14/01/2026 UTC · 3 parcelas de caixa inicial/3 · intervalo 24 candles · taxa 0,10% por compra", fontsize=10)
    width = 0.026
    for date, c, color in zip(dates, candles, colors):
        o, h, l, close = [float(c[k]) for k in ("open", "high", "low", "close")]
        price.vlines(date, l, h, color=color, linewidth=1)
        price.add_patch(Rectangle((date - width / 2, min(o, close)), width, max(abs(close - o), 0.1), facecolor=color, edgecolor=color))
    price.step(dates, averages, where="post", color="#ffc358", linewidth=1.6, label="Preço médio sem taxas (derivado)")
    for index, event in enumerate(e for e in data["events"] if e["kind"] == "signal"):
        price.axvline(dates[times.index(event["open_time_ms"])], color="#80edba", linestyle=":", alpha=0.7, label="Candle do sinal" if index == 0 else None)
    for index, fill in enumerate(fills, 1):
        date, value = dates[times.index(fill["open_time_ms"])], float(fill["price"])
        stamp = datetime.fromtimestamp(fill["occurred_at_ms"] / 1000, timezone.utc).strftime("%d/%m %Hh")
        formatted = f"{value:,.2f}".replace(",", "_").replace(".", ",").replace("_", ".")
        price.scatter([date], [value], marker="^", s=110, c="#80edba", edgecolors="#101827", zorder=6)
        offset = {1: (12, 40), 2: (-12, -45), 3: (12, -45)}[index]
        price.annotate(f"COMPRA {index}\n{stamp} · {formatted}", (date, value), xytext=offset, ha="right" if offset[0] < 0 else "left", textcoords="offset points", color="#80edba", fontsize=9, weight="bold", bbox={"facecolor": "#101827", "edgecolor": "none", "alpha": 0.9, "pad": 1.5}, arrowprops={"arrowstyle": "-", "color": "#80edba"})
    last_close = float(candles[-1]["close"])
    price.scatter([dates[-1]], [last_close], marker="o", s=50, c="#d4c1ff", edgecolors="#101827", zorder=6)
    price.annotate("POSIÇÃO ABERTA\n14/01 17h · fechamento 98.511,36", (dates[-1], last_close), xytext=(-10, -50), ha="right", textcoords="offset points", color="#d4c1ff", fontsize=9, weight="bold", bbox={"facecolor": "#101827", "edgecolor": "none", "alpha": 0.9, "pad": 1.5}, arrowprops={"arrowstyle": "-", "color": "#d4c1ff"})
    price.set_ylim(min(float(c["low"]) for c in candles) - 800, max(float(c["high"]) for c in candles) + 1600)
    price.set_ylabel("Preço (USDT/BTC)")
    price.legend(loc="upper left", facecolor="#1e293b", labelcolor="#edf2fa", edgecolor="#526077", fontsize=8)
    price.text(0.985, 0.96, "Retorno patrimonial: +3,1143%\nPosição aberta · sem venda", transform=price.transAxes, ha="right", va="top", color="#a7f3d0", bbox={"facecolor": "#183d37", "edgecolor": "#37806c", "boxstyle": "round,pad=0.4"})
    position.step(dates, holdings, where="post", color="#69d5ef", linewidth=1.6)
    position.set_ylabel("BTC acumulado\n(derivado)")
    position.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:.4f}".replace(".", ",")))
    volume.bar(dates, [float(c["base_volume"]) for c in candles], width=width, color=colors)
    volume.set_ylabel("Volume\n(BTC)")
    equity.plot(dates, [float(e["equity"]) for e in data["equity"]], color="#b6a0ff", linewidth=1.6)
    equity.axhline(1000, color="#94a3b8", linewidth=0.7, linestyle="--")
    equity.set_ylabel("Patrimônio\n(USDT)")
    for ax in (price, position, volume, equity):
        ax.grid(True)
    for ax in (price, volume, equity):
        ax.yaxis.set_major_formatter(number)
    equity.xaxis.set_major_locator(mdates.HourLocator(byhour=[0, 12], tz=timezone.utc))
    equity.xaxis.set_major_formatter(mdates.DateFormatter("%d/%m %Hh", tz=timezone.utc))
    equity.set_xlim(dates[0] - 0.08, dates[-1] + 0.08)
    equity.set_xlabel("Abertura do candle (UTC)")
    fig.text(0.08, 0.035, "Fonte: processamento 5209fcdd9f59419cbb002e306cd34145 · API local; média e BTC acumulado derivados das compras.\nCandles sintéticos · Posição final: 0,010466 BTC · Ganho não realizado; taxas somente de compra.", fontsize=9, color="#aab8cb")
    fig.savefig(BASE / "images/dca.png", dpi=140)
    plt.close(fig)


if __name__ == "__main__":
    main()
