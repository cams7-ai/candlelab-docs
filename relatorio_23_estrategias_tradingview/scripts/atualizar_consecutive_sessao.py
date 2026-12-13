#!/usr/bin/env python3
"""Reproduz o exemplo 05 com os dados e parâmetros da sessão indicada.

Requer as dependências do candlelab-api (repositório irmão) e de requirements.txt
deste relatório. Não consulta a rede nem altera os anexos do teste histórico.
"""
import argparse
from datetime import date
import json
from pathlib import Path
import re

import atualizar_exemplos_warmup as w
from reproduzir_sessao import reproduce

R = w.R
STEM = '05-consecutive-up-down-strategy'
NAME = 'Consecutive up/down strategy'
SOURCE = 'fontes/05-consecutive-up-down-sessao.json'
INPUT = f'data/{STEM}-klines-warmup-240.json'
PARAMS = f'calculos/{STEM}-warmup-240-parametros.json'
CALC = f'calculos/{STEM}-warmup-240-completo.json.gz'
EXAMPLE = f'data/{STEM}-warmup-240-exemplo.json'
IMAGE = f'images/{STEM}-warmup-240.png'


def chart(kl, result, series):
    import matplotlib.pyplot as plt
    from matplotlib.patches import Rectangle

    fig, (ax, counts, equity) = plt.subplots(3, 1, figsize=(16, 9), sharex=True,
                                            gridspec_kw={'height_ratios': [4, 1.2, 1]}, layout='constrained')
    for i, row in enumerate(kl):
        o, h, l, c = map(float, row[1:5])
        color = '#128773' if c >= o else '#c04b59'
        ax.vlines(i, l, h, color=color, lw=.6)
        ax.add_patch(Rectangle((i-.3, min(o, c)), .6, max(abs(c-o), .01), color=color, lw=.3))
    for side, color, marker, label in [('buy', '#007a69', '^', 'Compras'), ('sell', '#a82b4b', 'v', 'Vendas')]:
        fills = [o for o in result['orders'] if o['status'] == 'filled' and o['side'] == side]
        ax.scatter([o['bar_index'] for o in fills], [o['execution_price'] for o in fills],
                   color=color, marker=marker, s=65, label=label, zorder=8)
    tr = result['summary']['selected_latest_profitable_trade']
    if tr:
        ax.scatter([tr['entry_index'], tr['exit_index']], [tr['entry_price'], tr['exit_price']],
                   facecolors='none', edgecolors='#a67900', s=170, lw=1.8, label='Operação selecionada', zorder=9)
    pos = result['open_position']
    ax.axvspan(pos['entry_index']-.5, len(kl)-.5, color='#edc949', alpha=.18, label='Posição ainda aberta')
    counts.plot(series['up_count'], color='#007a69', label='Altas consecutivas de fechamento')
    counts.plot(series['down_count'], color='#a82b4b', label='Baixas consecutivas de fechamento')
    counts.axhline(3, color='gray', ls=':', lw=1, label='Limiar: 3')
    equity.plot([row[3] for row in result['equity']], label='Patrimônio marcado ao fechamento')
    for axis in (ax, counts, equity):
        axis.axvspan(-.5, 239.5, color='#c9d3e1', alpha=.4)
        axis.axvline(239.5, color='#526078', ls='--', lw=1)
        axis.grid(alpha=.18)
    ax.legend(fontsize=8, ncol=4)
    counts.legend(fontsize=8, ncol=3)
    equity.legend(fontsize=8)
    ticks = [0, 60, 120, 180, 240, len(kl)-1]
    equity.set_xticks(ticks, [w.m.utc(kl[i][0])[:16].replace('T', '\n') for i in ticks], fontsize=8)
    ax.set_ylabel('BTC/USDT · USDT'); counts.set_ylabel('Contagem'); equity.set_ylabel('USDT')
    equity.set_xlabel('Abertura dos candles · UTC · 1h · área sombreada: 240 barras de aquecimento')
    ax.set_xlim(-1, len(kl))
    s = result['summary']
    fig.suptitle(f"05 · {NAME} · processamento reproduzido no CandleLab\n"
                 f"Operação selecionada {tr['pnl_net_usdt']:+.4f} USDT · sessão {s['net_return_pct']:+.2f}% · posição aberta {pos['quantity_btc']:.6f} BTC\n"
                 'Mercado na abertura seguinte · todo o caixa disponível · taxa 0,10%/lado · slippage zero · sem venda forçada final',
                 fontsize=11, fontweight='bold')
    fig.savefig(R/IMAGE, dpi=145)
    plt.close(fig)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--api-root', type=Path, default=R.parent.parent/'candlelab-api')
    args = parser.parse_args()
    source, kl, result, series = reproduce(args.api_root, SOURCE, INPUT, 5, NAME)
    w.m.dump(CALC, result)
    w.m.dump(PARAMS, dict(strategy=NAME, strategy_id=source['strategy_id'], parameters=source['parameters'],
                          initial_cash=source['initial_cash'], fee_rate=source['fee_rate'],
                          policy=source['policy'], source_snapshot=SOURCE))
    w.m.dump(EXAMPLE, dict(strategy=NAME, symbol='BTCUSDT', interval='1h', klines_file=Path(INPUT).name,
                           input_sha256=result['input_sha256'], ohlcv_synthetic=False, execution_simulated=True,
                           selection_rule=w.RULE, parameters=source['parameters'], warmup_bars=240,
                           initial_cash_usdt=float(source['initial_cash']), local_bar_indices=list(range(len(kl))),
                           window=dict(start_index=0, end_index_inclusive=len(kl)-1,
                                       visible_segments=[dict(start=0, end_exclusive=len(kl))]),
                           selected_trade=result['summary']['selected_latest_profitable_trade'],
                           summary=result['summary'], indicator_series=series,
                           calculation_file='../'+CALC, image_file='../'+IMAGE,
                           source_session=source['url'], source_run_id=source['id'], open_position=result['open_position']))
    chart(kl, result, series)
    report = R/'relatorio_23_estrategias_tradingview.md'
    doc = report.read_text()
    start = doc.index('<a id="estrategia-05"></a>')
    end = doc.index('<a id="estrategia-06"></a>')
    section = w.update_section(doc[start:end], STEM, kl, result, EXAMPLE, CALC, IMAGE)
    revision_date = date.fromisoformat(source['verified_on']).strftime('%d/%m/%Y')
    provenance = (f"Intervalos, parâmetros e execuções reproduzidos em **{revision_date}** "
                  f"conforme o [processamento da sessão Consecutive up/down]({source['url']}) (`{source['id']}`). "
                  f"O resumo e os {len(source['events'])} eventos do recálculo coincidem com o [snapshot da sessão]({SOURCE}). "
                  'Os 294 candles e seus intervalos coincidem com o arquivo já publicado; o recálculo usa o motor, a alocação, os custos e a política de posição aberta da sessão.\n\n')
    section = section.replace('[Importar candles', provenance+'[Importar candles', 1)
    s = result['summary']
    pos = result['open_position']
    position_text = (f"O patrimônio inclui **{s['final_cash_usdt']:.8f} USDT de caixa** e **{s['final_position_qty_btc']:.6f} BTC** "
                     f"avaliados em **{s['final_position_value_usdt']:.4f} USDT** no último fechamento. "
                     f"Lucro realizado das duas operações encerradas: **{s['realized_pnl_usdt']:+.4f} USDT**; "
                     f"resultado não realizado da posição aberta: **{s['unrealized_pnl_usdt']:+.4f} USDT**. "
                     f"A posição aberta foi comprada no candle de **{pos['entry_open_utc']}**; "
                     'não há venda simulada nem taxa de venda final. O último sinal vendedor foi cancelado por `NO_FUTURE_OPEN`.')
    section = section.replace('O patrimônio e o retorno incluem eventuais liquidações contábeis.', position_text)
    table = '| Parâmetro | Valor utilizado |\n|---|---|\n'
    table += ''.join(f'| {key} | `{value}` |\n' for key, value in source['parameters'].items())
    table += ('| Alocação | Todo o caixa disponível, reservando a taxa de compra |\n'
              f"| Taxa por lado | `{source['fee_rate']}` |\n"
              f"| Slippage por lado | `{source['policy']['slippage']}` |\n"
              '| Política final | `keep_open` |\n'
              f"| Passo de quantidade (BTC; política do motor) | `{source['policy']['quantity_step']}` |\n\n")
    section = re.sub(r'(?<=### Parâmetros usados\n\n).*?(?=\*\*Cálculo do exemplo:)', lambda _: table, section, flags=re.S)
    execution = ('**Execução e adaptações:** três deslocamentos consecutivos dos fechamentos geram o sinal; '
                 'um empate interrompe a sequência. Ordens a mercado na abertura seguinte, usando todo o caixa disponível '
                 'e reservando a taxa de compra. Taxa de 0,10% por lado, slippage zero e passo de 0,000001 BTC. '
                 'Política final `keep_open`: a terceira compra permanece aberta e é avaliada pelo último fechamento. '
                 'O sinal vendedor do último candle não é executado por falta de abertura seguinte (`NO_FUTURE_OPEN`).')
    section = re.sub(r'\*\*Execução e adaptações:\*\*[^\n]*', lambda _: execution, section)
    section = section.replace('- [Parâmetros completos — JSON](calculos/05-consecutive-up-down-strategy-parametros.json)',
                              f'- [Parâmetros e política do exemplo atual — JSON]({PARAMS})\n'
                              '- [Parâmetros do teste contínuo histórico — JSON](calculos/05-consecutive-up-down-strategy-parametros.json)')
    historical_note = (' O teste contínuo acima preserva a alocação histórica de 95%, o slippage de 0,05% por lado, '
                       'o passo de 0,00001 BTC e suas liquidações contábeis; não foi recalculado com a política da sessão atual.')
    if historical_note not in section:
        section = re.sub(r'(\*\*Limitação do método:\*\*[^\n]*)', lambda m: m[1].rstrip('.')+'.'+historical_note, section)
    doc = doc[:start]+section+doc[end:]
    tr = result['summary']['selected_latest_profitable_trade']
    exit_time = w.date(kl[tr['exit_index']][0]) if tr else 'Não encontrado'
    pnl = f"{tr['pnl_net_usdt']:+.4f}" if tr else '—'
    doc, count = re.subn(r'^(\| 05 \| .*? \| .*? \| )[^|]+\|[^|]+\|$',
                          lambda m: m[1]+f'{exit_time} | {pnl} |', doc, flags=re.M)
    assert count == 1
    report.write_text(doc)
    rows = json.loads((R/'calculos/resumo_exemplos_warmup_240.json').read_text())
    rows[4] = dict(input_file=INPUT, example_file=EXAMPLE, calculation_file=CALC, **result['summary'])
    w.m.dump('calculos/resumo_exemplos_warmup_240.json', rows)
    path = R/'manifest.json'
    manifest = json.loads(path.read_text())
    existing = {a['path'] for a in manifest['artifacts']}
    for artifact in [SOURCE, PARAMS, 'scripts/atualizar_consecutive_sessao.py', 'scripts/reproduzir_sessao.py']:
        if artifact not in existing:
            manifest['artifacts'].append(dict(path=artifact))
    manifest.setdefault('example_revisions', {})['05'] = dict(date=source['verified_on'],
                                                             source_session_id=source['session_id'], source_run_id=source['id'])
    path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2)+'\n')
    w.refresh_integrity(rows)
    print(f"OK: {len(kl)} candles, resumo e {len(source['events'])} eventos idênticos à sessão; "
          f"exemplo {pnl} USDT; patrimônio {result['summary']['final_equity_usdt']:.4f} USDT.")


if __name__ == '__main__':
    main()
