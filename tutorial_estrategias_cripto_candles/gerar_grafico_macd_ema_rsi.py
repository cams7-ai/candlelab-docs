"""Gera o PNG offline com as séries da API, sem criar eventos de negociação.

Dependência: matplotlib. O processamento exportado não contém sinais nem
preenchimentos; as linhas e seus períodos de aquecimento são preservados.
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
    data = json.loads((BASE / "data/macd-ema-rsi-processamento.json").read_text())
    candles, indicators = data["candles"], data["indicators"]
    times = [c["open_time_ms"] for c in candles]
    assert times == [i["open_time_ms"] for i in indicators]
    assert times == [e["open_time_ms"] for e in data["equity"]]
    assert data["events"] == []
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
    fig, (price, macd, rsi, volume, equity) = plt.subplots(
        5, 1, figsize=(15, 11.5), sharex=True,
        gridspec_kw={"height_ratios": [4, 1.6, 1.4, 1.1, 1.2]},
    )
    fig.subplots_adjust(left=0.08, right=0.985, top=0.88, bottom=0.12, hspace=0.13)
    fig.suptitle("16 — MACD + EMA + RSI | BTC/USDT · 1h · backtest sintético", x=0.08, ha="left", fontsize=16, weight="bold", y=0.97)
    fig.text(0.08, 0.925, "66 candles · 12–14/01/2026 UTC · MACD 12/26/9 · EMA 21 · RSI 14 na faixa 40–70 · nenhuma operação", fontsize=10)
    width = 0.026
    for date, c, color in zip(dates, candles, colors):
        o, h, l, close = [float(c[k]) for k in ("open", "high", "low", "close")]
        price.vlines(date, l, h, color=color, linewidth=1)
        price.add_patch(Rectangle((date - width / 2, min(o, close)), width, max(abs(close - o), 0.1), facecolor=color, edgecolor=color))
    price.plot(dates, series("ema"), color="#ffc358", linewidth=1.5, label="EMA 21 (API)")
    price.set_ylim(min(float(c["low"]) for c in candles) - 200, max(float(c["high"]) for c in candles) + 900)
    price.set_ylabel("Preço (USDT/BTC)")
    price.legend(loc="upper left", facecolor="#1e293b", labelcolor="#edf2fa", edgecolor="#526077", fontsize=8)
    price.text(0.985, 0.96, "Sem sinais ou operações\nRetorno: 0% · taxas: 0 USDT", transform=price.transAxes, ha="right", va="top", color="#cbd5e1", bbox={"facecolor": "#1e293b", "edgecolor": "#526077", "boxstyle": "round,pad=0.4"})
    macd.plot(dates, series("macd"), color="#69d5ef", linewidth=1.5, label="MACD 12/26 (API)")
    macd.plot(dates, series("macd_signal"), color="#ffc358", linewidth=1.4, label="Sinal EMA 9 (API)")
    macd.axhline(0, color="#94a3b8", linestyle="--", linewidth=0.7)
    macd.set_ylabel("MACD / sinal\n(USDT)")
    macd.legend(loc="upper left", facecolor="#1e293b", labelcolor="#edf2fa", edgecolor="#526077", fontsize=8, ncol=2)
    rsi.plot(dates, series("rsi"), color="#b6a0ff", linewidth=1.5)
    lower = float(data["run"]["parameters"]["rsi_min"])
    upper = float(data["run"]["parameters"]["rsi_max"])
    rsi.axhspan(lower, upper, color="#80edba", alpha=0.08)
    for value in (lower, upper):
        rsi.axhline(value, color="#80edba", linestyle="--", linewidth=0.8)
    rsi.set_ylim(0, 100)
    rsi.set_ylabel("RSI 14\n(faixa 40–70)")
    volume.bar(dates, [float(c["base_volume"]) for c in candles], width=width, color=colors)
    volume.set_ylabel("Volume\n(BTC)")
    equity.plot(dates, [float(e["equity"]) for e in data["equity"]], color="#b6a0ff", linewidth=1.5)
    equity.set_ylim(999, 1001)
    equity.set_yticks([999, 1000, 1001])
    equity.set_ylabel("Patrimônio\n(USDT)")
    equity.text(0.985, 0.58, "1.000 USDT · todo o capital em caixa", transform=equity.transAxes, ha="right", color="#cbd5e1", fontsize=9)
    for axis in (price, macd, rsi, volume, equity):
        axis.grid(True)
        axis.yaxis.set_major_formatter(number)
    equity.xaxis.set_major_locator(mdates.HourLocator(byhour=[0, 12], tz=timezone.utc))
    equity.xaxis.set_major_formatter(mdates.DateFormatter("%d/%m %Hh", tz=timezone.utc))
    equity.set_xlim(dates[0] - 0.08, dates[-1] + 0.08)
    equity.set_xlabel("Abertura do candle (UTC)")
    fig.text(0.08, 0.035, "Fonte: processamento 5ec75f16352844c2b79c2bb830da0886 · Candles, indicadores, eventos vazios e patrimônio da API local.\nDados sintéticos · Não houve cruzamento altista do MACD após o aquecimento completo · Sem marcadores de compra ou venda.", fontsize=9, color="#aab8cb")
    fig.savefig(BASE / "images/macd-ema-rsi.png", dpi=140)
    plt.close(fig)


if __name__ == "__main__":
    main()
