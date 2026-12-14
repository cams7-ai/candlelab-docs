#!/usr/bin/env python3
"""Reproduz o exemplo 12 com os dados e parâmetros da sessão indicada.

Requer as dependências do candlelab-api (repositório irmão) e de requirements.txt
deste relatório. Não consulta a rede nem altera os anexos do teste histórico.
"""
import argparse
from decimal import Decimal
from datetime import date
import json
from pathlib import Path
import re

import atualizar_exemplos_warmup as w
from reproduzir_sessao import reproduce

R = w.R
STEM = '12-outside-bar-strategy'
NAME = 'Outside bar strategy'
SOURCE = 'fontes/12-outside-bar-sessao.json'
INPUT = f'data/{STEM}-klines-warmup-240.json'
PARAMS = f'calculos/{STEM}-warmup-240-parametros.json'
CALC = f'calculos/{STEM}-warmup-240-completo.json.gz'
EXAMPLE = f'data/{STEM}-warmup-240-exemplo.json'
IMAGE = f'images/{STEM}-warmup-240.png'


def patterns(kl):
    """Séries derivadas do OHLC, separadas dos indicadores nativos (vazios)."""
    outside, direction = [], []
    for i, row in enumerate(kl):
        o, h, l, c = map(Decimal, row[1:5])
        matched = i > 0 and h > Decimal(kl[i-1][2]) and l < Decimal(kl[i-1][3])
        outside.append(matched)
        direction.append((1 if c > o else -1 if c < o else 0) if matched else 0)
    return dict(outside=outside, direction=direction)


def chart(kl, result, series):
    import matplotlib.pyplot as plt
    from matplotlib.patches import Rectangle

    fig, (ax, equity, vol) = plt.subplots(3, 1, figsize=(16, 9), sharex=True,
                                         gridspec_kw={'height_ratios': [4, 1, 1]}, layout='constrained')
    for i, row in enumerate(kl):
        o, h, l, c = map(float, row[1:5])
        color = '#128773' if c >= o else '#c04b59'
        ax.vlines(i, l, h, color=color, lw=.6)
        ax.add_patch(Rectangle((i-.3, min(o, c)), .6, max(abs(c-o), .01), color=color, lw=.3))
    matched = [i for i, value in enumerate(result['derived_patterns']['outside']) if value]
    ax.scatter(matched, [float(kl[i][2]) for i in matched], marker='o', facecolors='none',
               edgecolors='#687c96', s=22, lw=.8, label='Outside bar estrito (derivado do OHLC)', zorder=5)
    for side, color, marker, label in [('buy', '#007a69', '^', 'Compras'), ('sell', '#a82b4b', 'v', 'Vendas')]:
        fills = [o for o in result['orders'] if o['status'] == 'filled' and o['side'] == side]
        ax.scatter([o['bar_index'] for o in fills], [o['execution_price'] for o in fills],
                   color=color, marker=marker, s=65, label=f'{label} ({len(fills)})', zorder=8)
    tr = result['summary']['selected_latest_profitable_trade']
    if tr:
        ax.scatter([tr['entry_index'], tr['exit_index']], [tr['entry_price'], tr['exit_price']],
                   facecolors='none', edgecolors='#a67900', s=170, lw=1.8, label='Operação selecionada', zorder=9)
    equity.plot([row[3] for row in result['equity']], label='Patrimônio marcado ao fechamento')
    vol.bar(range(len(kl)), [float(row[5]) for row in kl], color='#8397b0', width=.8)
    warmup = result['warmup_bars']
    for axis in (ax, equity, vol):
        axis.axvspan(-.5, warmup-.5, color='#c9d3e1', alpha=.4)
        axis.axvline(warmup-.5, color='#526078', ls='--', lw=1)
        axis.grid(alpha=.18)
    ax.legend(fontsize=8, ncol=4)
    equity.legend(fontsize=8)
    ticks = list(range(0, warmup, 60))+[warmup, len(kl)-1]
    vol.set_xticks(ticks, [w.m.utc(kl[i][0])[:16].replace('T', '\n') for i in ticks], fontsize=8)
    ax.set_ylabel('BTC/USDT · USDT'); equity.set_ylabel('USDT'); vol.set_ylabel('Volume BTC')
    vol.set_xlabel(f'Abertura dos candles · UTC · 1h · área sombreada: {warmup} barras de aquecimento')
    ax.set_xlim(-1, len(kl))
    s = result['summary']
    caption = f"Operação selecionada {tr['pnl_net_usdt']:+.4f} USDT" if tr else 'Sem saída natural lucrativa'
    fig.suptitle(f"12 · {NAME} · processamento reproduzido no CandleLab\n"
                 f"{caption} · retorno da sessão {s['net_return_pct']:+.2f}%\n"
                 'Outside bar estrito · mercado na abertura seguinte · todo o caixa disponível · taxa 0,10%/lado · slippage zero',
                 fontsize=11, fontweight='bold')
    fig.savefig(R/IMAGE, dpi=145)
    plt.close(fig)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--api-root', type=Path, default=R.parent.parent/'candlelab-api')
    args = parser.parse_args()
    source, kl, result, series = reproduce(args.api_root, SOURCE, INPUT, 12, NAME)
    result['derived_patterns'] = patterns(kl)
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
                           source_session=source['url'], source_run_id=source['id'], pattern_series=result['derived_patterns']))
    chart(kl, result, series)
    report = R/'relatorio_23_estrategias_tradingview.md'
    doc = report.read_text()
    start = doc.index('<a id="estrategia-12"></a>')
    end = doc.index('<a id="estrategia-13"></a>')
    section = w.update_section(doc[start:end], STEM, kl, result, EXAMPLE, CALC, IMAGE)
    revision_date = date.fromisoformat(source['verified_on']).strftime('%d/%m/%Y')
    provenance = (f"Intervalos, parâmetros e execuções reproduzidos em **{revision_date}** "
                  f"conforme o [processamento da sessão Outside bar]({source['url']}) (`{source['id']}`). "
                  f"O resumo e os {len(source['events'])} eventos do recálculo coincidem com o [snapshot da sessão]({SOURCE}). "
                  'Os 296 candles e seus intervalos coincidem com o arquivo já publicado; o recálculo usa a execução a mercado, a alocação, os custos e o passo de quantidade da sessão.\n\n')
    section = section.replace('1 operações encerradas naturalmente, das quais 1 com lucro e 0 com perda.',
                              '1 operação encerrada naturalmente, com lucro e nenhuma perda.')
    section = section.replace('O patrimônio e o retorno incluem eventuais liquidações contábeis.',
                              'O saldo final está integralmente em caixa; não houve liquidação forçada.')
    section = section.replace('[Importar candles', provenance+'[Importar candles', 1)
    table = '| Parâmetro | Valor utilizado |\n|---|---|\n'
    table += ''.join(f'| {key} | `{value}` |\n' for key, value in source['parameters'].items())
    table += ('| Regra fixa do executor | H>H anterior e L<L anterior; compra verde, venda vermelha; doji sem sinal |\n'
              '| Alocação | Todo o caixa disponível, reservando a taxa de compra |\n'
              f"| Taxa por lado | `{source['fee_rate']}` |\n"
              f"| Slippage por lado | `{source['policy']['slippage']}` |\n"
              '| Política final | `keep_open` |\n'
              f"| Passo de quantidade (BTC; política do motor) | `{source['policy']['quantity_step']}` |\n\n")
    section = re.sub(r'(?<=### Parâmetros usados\n\n).*?(?=\*\*Cálculo do exemplo:)', lambda _: table, section, flags=re.S)
    execution = ('**Execução e adaptações:** identifica o outside bar no fechamento e executa a ordem a mercado na abertura seguinte. '
                 'Usa o englobamento estrito de máxima e mínima, sem exigir rompimento posterior. Usa todo o caixa disponível, reservando a taxa de compra; '
                 'taxa de 0,10% por lado, slippage zero e passo de 0,000001 BTC. '
                 'Política final `keep_open`; não houve posição aberta no fim da janela. '
                 'O último sinal vendedor foi ignorado porque a posição já estava zerada (`NO_POSITION`).')
    section = re.sub(r'\*\*Execução e adaptações:\*\*[^\n]*', lambda _: execution, section)
    section = section.replace('- [Parâmetros completos — JSON](calculos/12-outside-bar-strategy-parametros.json)',
                              f'- [Parâmetros e política do exemplo atual — JSON]({PARAMS})\n'
                              '- [Parâmetros do teste contínuo histórico — JSON](calculos/12-outside-bar-strategy-parametros.json)')
    if '- [Snapshot do backtest da sessão — JSON]' not in section:
        section = section.replace('### Arquivos para conferir\n\n',
                                  f'### Arquivos para conferir\n\n- [Snapshot do backtest da sessão — JSON]({SOURCE})\n')
    historical_note = (' O teste contínuo acima preserva a alocação histórica de 95%, o slippage de 0,05% por lado '
                       'e o passo de 0,00001 BTC; não foi recalculado com a política da sessão atual.')
    if historical_note not in section:
        section = re.sub(r'(\*\*Limitação do método:\*\*[^\n]*)', lambda m: m[1].rstrip('.')+'.'+historical_note, section)
    doc = doc[:start]+section+doc[end:]
    tr = result['summary']['selected_latest_profitable_trade']
    exit_time = w.date(kl[tr['exit_index']][0]) if tr else 'Não encontrado'
    pnl = f"{tr['pnl_net_usdt']:+.4f}" if tr else '—'
    doc, count = re.subn(r'^(\| 12 \| .*? \| .*? \| )[^|]+\|[^|]+\|$',
                          lambda m: m[1]+f'{exit_time} | {pnl} |', doc, flags=re.M)
    assert count == 1
    report.write_text(doc)
    rows = json.loads((R/'calculos/resumo_exemplos_warmup_240.json').read_text())
    rows[11] = dict(input_file=INPUT, example_file=EXAMPLE, calculation_file=CALC, **result['summary'])
    w.m.dump('calculos/resumo_exemplos_warmup_240.json', rows)
    path = R/'manifest.json'
    manifest = json.loads(path.read_text())
    existing = {a['path'] for a in manifest['artifacts']}
    for artifact in [SOURCE, PARAMS, 'scripts/atualizar_outside_bar_sessao.py', 'scripts/reproduzir_sessao.py']:
        if artifact not in existing:
            manifest['artifacts'].append(dict(path=artifact))
    manifest.setdefault('example_revisions', {})['12'] = dict(date=source['verified_on'],
                                                             source_session_id=source['session_id'], source_run_id=source['id'])
    path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2)+'\n')
    w.refresh_integrity(rows)
    print(f"OK: {len(kl)} candles, resumo e {len(source['events'])} eventos idênticos à sessão; "
          f"exemplo {pnl} USDT; patrimônio {result['summary']['final_equity_usdt']:.4f} USDT.")


if __name__ == '__main__':
    main()
