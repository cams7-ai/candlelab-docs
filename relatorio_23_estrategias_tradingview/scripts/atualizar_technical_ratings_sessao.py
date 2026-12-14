#!/usr/bin/env python3
"""Reproduz o exemplo 21 com o backtest e a análise Technical Ratings/ATR da sessão indicada.

Requer as dependências do candlelab-api e de requirements.txt deste relatório.
Preserva os anexos históricos e confere parâmetros, eventos e séries da sessão.
"""
import argparse
from datetime import date
import json
from pathlib import Path
import re

import atualizar_exemplos_warmup as w
from reproduzir_sessao import reproduce, reproduce_analysis

R = w.R


def chart(kl, result, series, image_path):
    import matplotlib.pyplot as plt
    from matplotlib.patches import Rectangle

    fig, (ax, rating, atr, equity, vol) = plt.subplots(5, 1, figsize=(16, 12), sharex=True,
                                                     gridspec_kw={'height_ratios': [4, 1.2, 1, 1, 1]}, layout='constrained')
    for i, row in enumerate(kl):
        o, h, l, c = map(float, row[1:5])
        color = '#128773' if c >= o else '#c04b59'
        ax.vlines(i, l, h, color=color, lw=.6)
        ax.add_patch(Rectangle((i-.3, min(o, c)), .6, max(abs(c-o), .01), color=color, lw=.3))
    for side, color, marker, label in [('buy', '#007a69', '^', 'Compras'), ('sell', '#a82b4b', 'v', 'Vendas')]:
        fills = [o for o in result['orders'] if o['status'] == 'filled' and o['side'] == side]
        ax.scatter([o['bar_index'] for o in fills], [o['execution_price'] for o in fills],
                   color=color, marker=marker, s=65, label=f'{label} ({len(fills)})', zorder=8)
    tr = result['summary']['selected_latest_profitable_trade']
    if tr:
        ax.scatter([tr['entry_index'], tr['exit_index']], [tr['entry_price'], tr['exit_price']],
                   facecolors='none', edgecolors='#a67900', s=170, lw=1.8, label='Operação selecionada', zorder=9)
    for key, label, color in [('protective_stop', 'Stop efetivo calculado no fechamento', '#a82b4b'),
                               ('trailing_stop', 'Trailing calculado no fechamento', '#d28e32')]:
        ax.step(range(len(kl)), series[key], where='post', label=label, color=color, lw=1.1, ls='--')
    gap = [e for e in result['native_result']['events'] if e['kind'] == 'fill' and e.get('reason') == 'PROTECTIVE_STOP_GAP']
    positions = {row[0]: i for i, row in enumerate(kl)}
    if gap:
        ax.scatter([positions[e['open_time_ms']] for e in gap], [float(e['trigger_price']) for e in gap],
                   marker='x', color='#a82b4b', s=65, label='Stop vigente na abertura do gap', zorder=8)
    rating.plot(series['rating'], label='Rating all · 15 médias + 11 osciladores', color='#7863a1', lw=1)
    rating.axhline(.5, color='#128773', ls='--', lw=.8, label='Strong Buy >0,5')
    rating.axhline(-.5, color='#c04b59', ls='--', lw=.8, label='Strong Sell <−0,5')
    rating.set_ylim(-1.05, 1.05)
    rating.set_ylabel('Rating')
    rating.legend(fontsize=8, ncol=3)
    atr.plot(series['atr'], label='ATR14 corrente', color='#7863a1', lw=1)
    atr.plot(series['entry_atr'], label='ATR do sinal de entrada (congelado)', color='#d28e32', lw=1.2)
    atr.set_ylabel('ATR · USDT')
    atr.legend(fontsize=8, ncol=2)
    equity.plot([row[3] for row in result['equity']], label='Patrimônio marcado ao fechamento')
    vol.bar(range(len(kl)), [float(row[5]) for row in kl], color='#8397b0', width=.8)
    warmup = result['warmup_bars']
    for axis in (ax, rating, atr, equity, vol):
        axis.axvspan(-.5, warmup-.5, color='#c9d3e1', alpha=.4)
        axis.axvline(warmup-.5, color='#526078', ls='--', lw=1)
        axis.grid(alpha=.18)
    ax.legend(fontsize=8, ncol=4)
    equity.legend(fontsize=8)
    ticks = sorted(set(list(range(0, len(kl)-24, 60))+[warmup, len(kl)-1]))
    vol.set_xticks(ticks, [w.m.utc(kl[i][0])[:16].replace('T', '\n') for i in ticks], fontsize=8)
    ax.set_ylabel('BTC/USDT · USDT'); equity.set_ylabel('USDT'); vol.set_ylabel('Volume BTC')
    vol.set_xlabel(f'Abertura dos candles · UTC · 1h · área sombreada: {warmup} barras de aquecimento')
    ax.set_xlim(-1, len(kl))
    s = result['summary']
    caption = f"Operação selecionada {tr['pnl_net_usdt']:+.4f} USDT" if tr else 'Sem saída natural lucrativa'
    fig.suptitle('21 · Technical ratings strategy · backtest e indicadores reproduzidos no CandleLab\n'
                 f"{caption} · sessão {s['net_return_pct']:+.2f}%\n"
                 'Ratings @2 · all/confirmed_cloud · stop/trailing ATR14 · alocação 95% · taxa 0,10%/lado · slippage 0,05%/lado',
                 fontsize=11, fontweight='bold')
    fig.savefig(R/image_path, dpi=145)
    plt.close(fig)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--api-root', type=Path, default=R.parent.parent/'candlelab-api')
    args = parser.parse_args()
    number = 21
    stem = '21-technical-ratings-strategy'
    name = 'Technical ratings strategy'
    source_path = 'fontes/21-technical-ratings-sessao.json'
    input_path = f'data/{stem}-klines-warmup-240.json'
    params_path = f'calculos/{stem}-warmup-240-parametros.json'
    calc_path = f'calculos/{stem}-warmup-240-completo.json.gz'
    example_path = f'data/{stem}-warmup-240-exemplo.json'
    image_path = f'images/{stem}-warmup-240.png'
    source, kl, result, series = reproduce(args.api_root, source_path, input_path, number, name)
    analysis_source = analysis_path = None
    if 'analysis_snapshot' in source:
        analysis_source, analysis = reproduce_analysis(args.api_root, source['analysis_snapshot'], input_path)
        assert analysis_source['session_id'] == source['session_id']
        assert analysis_source['dataset_snapshot'] == source['dataset_snapshot']
        mapping = {'rating': 'indicador_1__rating', 'atr': 'indicador_2__value'}
        for actual, reference in zip(result['native_result']['indicators'], analysis['indicators'], strict=True):
            assert actual['open_time_ms'] == reference['open_time_ms']
            assert {key: actual['values'][key] for key in mapping} == {key: reference['values'][alias] for key, alias in mapping.items()}
        analysis_path = f'calculos/{stem}-warmup-240-analise.json.gz'
        w.m.dump(analysis_path, dict(source_snapshot=source['analysis_snapshot'], source_run_id=analysis_source['id'],
                                    input_file=input_path, input_sha256=result['input_sha256'], native_result=analysis,
                                    series_mapping=mapping))
        result.update(analysis_file=analysis_path, source_analysis_run_id=analysis_source['id'],
                      source_analysis_url=analysis_source['url'])
    w.m.dump(calc_path, result)
    w.m.dump(params_path, dict(strategy=name, strategy_id=source['strategy_id'], parameters=source['parameters'],
                          initial_cash=source['initial_cash'], fee_rate=source['fee_rate'],
                          policy=source['policy'], source_snapshot=source_path))
    w.m.dump(example_path, dict(strategy=name, symbol='BTCUSDT', interval='1h', klines_file=Path(input_path).name,
                           input_sha256=result['input_sha256'], ohlcv_synthetic=False, execution_simulated=True,
                           selection_rule=w.RULE, parameters=source['parameters'], warmup_bars=240,
                           initial_cash_usdt=float(source['initial_cash']), local_bar_indices=list(range(len(kl))),
                           window=dict(start_index=0, end_index_inclusive=len(kl)-1,
                                       visible_segments=[dict(start=0, end_exclusive=len(kl))]),
                           selected_trade=result['summary']['selected_latest_profitable_trade'],
                           summary=result['summary'], indicator_series=series,
                           calculation_file='../'+calc_path, image_file='../'+image_path,
                           source_session=source['url'], source_run_id=source['id'],
                           **(dict(analysis_file='../'+analysis_path, source_analysis_run_id=analysis_source['id'],
                                   source_analysis_url=analysis_source['url']) if analysis_source else {})))
    chart(kl, result, series, image_path)
    report = R/'relatorio_23_estrategias_tradingview.md'
    doc = report.read_text()
    start = doc.index(f'<a id="estrategia-{number:02d}"></a>')
    end = doc.index(f'<a id="estrategia-{number+1:02d}"></a>')
    section = w.update_section(doc[start:end], stem, kl, result, example_path, calc_path, image_path)
    section = section.replace('O exemplo e os anexos continuam usando a política do alias @1.',
                              'O exemplo atual usa `TV_TECHNICAL_RATINGS@2`, com `group="all"` e `ma_rules="confirmed_cloud"`; o teste contínuo e a busca trimestral históricos mantêm a política @1.')
    section = section.replace('preserve o alias ao reexecutar o exemplo.', 'preserve o alias ao reexecutar os anexos históricos.')
    section = section.replace('`all` nas execuções comparadas', '`all` no exemplo atual')
    section = section.replace('Os parâmetros, gráficos e resultados históricos abaixo correspondem à edição local de 15 componentes de médias.',
                              'O teste contínuo e a busca trimestral históricos correspondem à edição local de 15 componentes de médias; os parâmetros, gráfico e resultados do exemplo atual seguem a versão @2, grupo `all`.')
    section = section.replace('O rating foi calculado com os 15 componentes do grupo MAs; não inclui o grupo de osciladores.',
                              'O exemplo atual combina 15 componentes de médias e 11 osciladores; somente os anexos históricos mantêm o grupo MAs da versão @1.')
    revision_date = date.fromisoformat(source['verified_on']).strftime('%d/%m/%Y')
    provenance = (f"Intervalos, parâmetros e resultados reproduzidos em **{revision_date}** conforme o "
                  f"[backtest indicado]({source['url']}) (`{source['id']}`). Os 303 candles, o resumo, os "
                  f"{len(source['events'])} eventos e as séries de patrimônio e indicadores coincidem com o processamento. "
                  f"A [análise de indicadores]({analysis_source['url']}) (`{analysis_source['id']}`) usa `TECHNICAL_RATINGS@3` "
                  'com `group=all`, `ma_rules=confirmed_cloud` e saída `rating`, além de `ATR@2` de 14 períodos. '
                  'Rating e ATR coincidem exatamente nas 303 observações, incluindo os valores indisponíveis iniciais. '
                  'ATR congelado da entrada, stop efetivo e trailing são estado da posição, preservado no backtest; '
                  'não são saídas da análise independente, que permanece sem ordens ou resultado financeiro. '
                  'Os intervalos já publicados permanecem corretos.\n\n')
    section = section.replace('1 operações encerradas naturalmente, das quais 1 com lucro e 0 com perda.',
                              '1 operação encerrada naturalmente, com lucro e nenhuma perda.')
    section = section.replace('[Importar candles', provenance+'[Importar candles', 1)
    section = section.replace('Os timestamps identificam os candles; horários intrabar não são inferidos.',
                              'As duas execuções ocorreram nas aberturas desses candles (`OPEN`); os preços incluem slippage.')
    trade = result['summary']['selected_latest_profitable_trade']
    for key in ('entry_price', 'exit_price'):
        section = section.replace(f"{trade[key]:.2f} USDT/BTC", f"{trade[key]:.6f} USDT/BTC")
    table = '| Parâmetro | Valor utilizado |\n|---|---|\n'
    table += ''.join(f'| {key} | `{value}` |\n' for key, value in source['parameters'].items())
    table += ('| Indicador de referência | `TECHNICAL_RATINGS@3`, `all`, `confirmed_cloud`; `ATR@2` (14) |\n'
              '| Alocação | 95% do caixa disponível, incluindo a taxa de compra |\n'
              f"| Taxa por lado | `{source['fee_rate']}` |\n"
              f"| Slippage por lado | `{source['policy']['slippage']}` |\n"
              '| Política final | `keep_open` |\n'
              f"| Passo de quantidade (BTC; política do motor) | `{source['policy']['quantity_step']}` |\n\n")
    section = re.sub(r'(?<=### Parâmetros usados\n\n).*?(?=\*\*Cálculo do exemplo:)', lambda _: table, section, flags=re.S)
    section = re.sub(r'\*\*Cálculo do exemplo:\*\*[^\n]*',
                     '**Cálculo do exemplo:** Technical Ratings @2, grupo `all`: 15 componentes de médias e 11 de osciladores. O rating é a média entre o rating do grupo de médias e o do grupo de osciladores, com pesos iguais entre os dois grupos; usa `ma_rules=confirmed_cloud`. Compra com rating>0,5 e solicita saída com rating<−0,5, sem exigir cruzamento.', section)
    execution = ('**Execução e adaptações:** sinais de rating confirmados no fechamento, com execução a mercado na abertura seguinte. '
                 'Aloca 95% do caixa, reservando a taxa de compra; taxa de 0,10% e slippage adverso de 0,05% por lado, mínimo de 5 USDT e passo de 0,000001 BTC. '
                 'O ATR14 do candle do sinal de compra fica congelado na posição. O stop inicial é preço executado de entrada−3ATR; '
                 'o trailing ativa quando a máxima desde a entrada alcança entrada+5ATR e acompanha o pico a distância de 2ATR, sem recuar. '
                 'A proteção efetiva é o maior entre o stop inicial e o trailing; as atualizações no fechamento valem a partir da próxima barra. '
                 'As séries de stop do gráfico são as calculadas no fechamento, e o marcador do gap mostra o stop vigente na saída. '
                 'Nesta sessão, o gap atravessou a proteção: a venda ocorreu na abertura menos slippage, abaixo do stop, por `PROTECTIVE_STOP_GAP`. '
                 'Política final `keep_open`, sem posição aberta no fim e sem venda forçada.')
    section = re.sub(r'\*\*Execução e adaptações:\*\*[^\n]*', lambda _: execution, section)
    section = section.replace('O patrimônio e o retorno incluem eventuais liquidações contábeis.',
                              'O saldo final está integralmente em caixa; não houve liquidação forçada.')
    section = section.replace(f'- [Parâmetros completos — JSON](calculos/{stem}-parametros.json)',
                              f'- [Parâmetros e política do exemplo atual — JSON]({params_path})\n'
                              f'- [Parâmetros do teste contínuo histórico — JSON](calculos/{stem}-parametros.json)')
    if analysis_source and analysis_path not in section:
        section = section.replace('### Arquivos para conferir\n\n',
                                  '### Arquivos para conferir\n\n'
                                  f"- [Snapshot da análise de indicadores — JSON]({source['analysis_snapshot']})\n"
                                  f'- [Análise reproduzida: rating all e ATR14 — JSON compactado]({analysis_path})\n'
                                  f'- [Snapshot do backtest da sessão — JSON]({source_path})\n')
    historical_note = (' O teste contínuo acima preserva a versão histórica @1, com 15 médias e nuvem sem deslocamento, alocação de 95%, o slippage de 0,05% por lado, '
                       'o passo de 0,00001 BTC e suas liquidações contábeis; não foi recalculado com a política da sessão atual.')
    if historical_note not in section:
        section = re.sub(r'(\*\*Limitação do método:\*\*[^\n]*)', lambda m: m[1].rstrip('.')+'.'+historical_note, section)
    doc = doc[:start]+section+doc[end:]
    tr = result['summary']['selected_latest_profitable_trade']
    exit_time = w.date(kl[tr['exit_index']][0]) if tr else 'Não encontrado'
    pnl = f"{tr['pnl_net_usdt']:+.4f}" if tr else '—'
    doc, count = re.subn(rf'^(\| {number:02d} \| .*? \| .*? \| )[^|]+\|[^|]+\|$',
                          lambda m: m[1]+f'{exit_time} | {pnl} |', doc, flags=re.M)
    assert count == 1
    report.write_text(doc)
    rows = json.loads((R/'calculos/resumo_exemplos_warmup_240.json').read_text())
    rows[number-1] = dict(input_file=input_path, example_file=example_path, calculation_file=calc_path, **result['summary'])
    w.m.dump('calculos/resumo_exemplos_warmup_240.json', rows)
    path = R/'manifest.json'
    manifest = json.loads(path.read_text())
    existing = {a['path'] for a in manifest['artifacts']}
    artifacts = [source_path, params_path, 'scripts/atualizar_technical_ratings_sessao.py', 'scripts/reproduzir_sessao.py']
    if analysis_source:
        artifacts += [source['analysis_snapshot'], analysis_path]
    for artifact in artifacts:
        if artifact not in existing:
            manifest['artifacts'].append(dict(path=artifact))
    manifest.setdefault('example_revisions', {})[f'{number:02d}'] = dict(date=source['verified_on'],
                                                             source_session_id=source['session_id'], source_run_id=source['id'])
    if analysis_source:
        manifest['example_revisions'][f'{number:02d}']['source_analysis_run_id'] = analysis_source['id']
    path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2)+'\n')
    w.refresh_integrity(rows)
    print(f"OK: {len(kl)} candles, resumo e {len(source['events'])} eventos idênticos à sessão; "
          f"exemplo {pnl} USDT; patrimônio {result['summary']['final_equity_usdt']:.4f} USDT.")


if __name__ == '__main__':
    main()
