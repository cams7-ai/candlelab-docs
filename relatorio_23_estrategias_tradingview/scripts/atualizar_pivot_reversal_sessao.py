#!/usr/bin/env python3
"""Reproduz o exemplo 15 com o backtest e a análise de pivôs da sessão indicada.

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

    fig, (ax, equity, vol) = plt.subplots(3, 1, figsize=(16, 9), sharex=True,
                                                     gridspec_kw={'height_ratios': [4, 1, 1]}, layout='constrained')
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
    for key, label, color in [('pivot_high', 'Topo confirmado (+2 barras)', '#a82b4b'),
                               ('pivot_low', 'Fundo confirmado (+2 barras)', '#007a69')]:
        points = [(i, value) for i, value in enumerate(series[key]) if value is not None]
        ax.scatter([i for i, _ in points], [value for _, value in points], marker='D',
                   facecolors='none', edgecolors=color, s=35, label=label, zorder=4)
    positions = {row[0]: i for i, row in enumerate(kl)}
    for side, color, label in [('BUY', '#007a69', 'Stop comprador vigente'), ('SELL', '#a82b4b', 'Stop vendedor vigente')]:
        levels = [None]*len(kl)
        for event in result['native_result']['events']:
            if event['kind'] == 'signal' and event['side'] == side:
                i = positions.get(event['valid_open_time_ms'])
                if i is not None:
                    levels[i] = float(event['trigger_price'])
        ax.step(range(len(kl)), levels, where='mid', color=color, ls='--', lw=.9, marker='_', markersize=8, label=label)
    position = result['open_position']
    ax.axvspan(position['entry_index']-.5, len(kl)-.5, color='#edc949', alpha=.18, label='Posição ainda aberta')
    equity.plot([row[3] for row in result['equity']], label='Patrimônio marcado ao fechamento')
    vol.bar(range(len(kl)), [float(row[5]) for row in kl], color='#8397b0', width=.8)
    warmup = result['warmup_bars']
    for axis in (ax, equity, vol):
        axis.axvspan(-.5, warmup-.5, color='#c9d3e1', alpha=.4)
        axis.axvline(warmup-.5, color='#526078', ls='--', lw=1)
        axis.grid(alpha=.18)
    ax.legend(fontsize=7, ncol=4)
    equity.legend(fontsize=8)
    ticks = list(range(0, warmup, 60))+[warmup, len(kl)-1]
    vol.set_xticks(ticks, [w.m.utc(kl[i][0])[:16].replace('T', '\n') for i in ticks], fontsize=8)
    ax.set_ylabel('BTC/USDT · USDT'); equity.set_ylabel('USDT'); vol.set_ylabel('Volume BTC')
    vol.set_xlabel(f'Abertura dos candles · UTC · 1h · área sombreada: {warmup} barras de aquecimento')
    ax.set_xlim(-1, len(kl))
    s = result['summary']
    caption = f"Operação selecionada {tr['pnl_net_usdt']:+.4f} USDT" if tr else 'Sem saída natural lucrativa'
    fig.suptitle('15 · Pivot reversal strategy · backtest e indicadores reproduzidos no CandleLab\n'
                 f"{caption} · sessão {s['net_return_pct']:+.2f}% · posição aberta {position['quantity_btc']:.6f} BTC\n"
                 'Pivôs 4/2 · stops na barra seguinte · todo o caixa disponível · taxa 0,10%/lado · slippage zero',
                 fontsize=11, fontweight='bold')
    fig.savefig(R/image_path, dpi=145)
    plt.close(fig)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--api-root', type=Path, default=R.parent.parent/'candlelab-api')
    args = parser.parse_args()
    number = 15
    stem = '15-pivot-reversal-strategy'
    name = 'Pivot reversal strategy'
    source_path = 'fontes/15-pivot-reversal-sessao.json'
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
        mapping = {'pivot_high': 'indicador_1__high', 'pivot_low': 'indicador_1__low'}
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
                           source_session=source['url'], source_run_id=source['id'], open_position=result['open_position'],
                           **(dict(analysis_file='../'+analysis_path, source_analysis_run_id=analysis_source['id'],
                                   source_analysis_url=analysis_source['url']) if analysis_source else {})))
    chart(kl, result, series, image_path)
    report = R/'relatorio_23_estrategias_tradingview.md'
    doc = report.read_text()
    start = doc.index(f'<a id="estrategia-{number:02d}"></a>')
    end = doc.index(f'<a id="estrategia-{number+1:02d}"></a>')
    section = w.update_section(doc[start:end], stem, kl, result, example_path, calc_path, image_path)
    section = section.replace('A seta aparece na confirmação, não sobre o extremo passado;',
                              'O pivô é marcado na confirmação e a ordem executa na abertura seguinte;')
    revision_date = date.fromisoformat(source['verified_on']).strftime('%d/%m/%Y')
    provenance = (f"Intervalos, parâmetros e resultados reproduzidos em **{revision_date}** conforme o "
                  f"[backtest indicado]({source['url']}) (`{source['id']}`). Os 295 candles, o resumo, os "
                  f"{len(source['events'])} eventos e as séries de patrimônio e indicadores coincidem com o processamento. "
                  f"A [análise de indicadores]({analysis_source['url']}) (`{analysis_source['id']}`) usa `PIVOTS@1`, "
                  'com quatro barras à esquerda e duas à direita; topos e fundos coincidem exatamente com as séries '
                  'da estratégia nas 295 observações. O campo complementar `pivot_time_ms` identifica o candle de origem, '
                  'duas barras antes do registro da confirmação. Os stops persistentes e o controle de ativação pertencem '
                  'à estratégia, sem fazer parte da análise independente. Os intervalos já publicados permanecem corretos.\n\n')
    section = section.replace('1 operações encerradas naturalmente, das quais 1 com lucro e 0 com perda.',
                              '1 operação encerrada naturalmente, com lucro e nenhuma perda.')
    section = section.replace('[Importar candles', provenance+'[Importar candles', 1)
    table = '| Parâmetro | Valor utilizado |\n|---|---|\n'
    table += ''.join(f'| {key} | `{value}` |\n' for key, value in source['parameters'].items())
    table += ('| Indicador de referência | `PIVOTS@1`, esquerda `4`, direita `2` |\n'
              '| Alocação | Todo o caixa disponível, incluindo a taxa de compra |\n'
              f"| Taxa por lado | `{source['fee_rate']}` |\n"
              f"| Slippage por lado | `{source['policy']['slippage']}` |\n"
              '| Política final | `keep_open` |\n'
              f"| Passo de quantidade (BTC; política do motor) | `{source['policy']['quantity_step']}` |\n\n")
    section = re.sub(r'(?<=### Parâmetros usados\n\n).*?(?=\*\*Cálculo do exemplo:)', lambda _: table, section, flags=re.S)
    section = re.sub(r'\*\*Cálculo do exemplo:\*\*[^\n]*',
                     '**Cálculo do exemplo:** pivôs com quatro barras à esquerda e duas à direita, em janela de sete candles; topo confirmado atualiza o stop comprador em topo+0,01, e fundo confirmado atualiza o stop vendedor em fundo−0,01. Empates com o máximo ou mínimo da janela são aceitos.', section)
    execution = ('**Execução e adaptações:** confirma o pivô no fechamento, sem antecipar o sinal ao extremo passado. '
                 'O nível persiste até novo pivô, mas cada ordem só vale na barra seguinte e é renovada no fechamento enquanto elegível. '
                 'Cada pivô/lado permite uma ativação; um toque no nível vendedor também o consome quando em caixa. '
                 'Na compra, usa o maior valor entre abertura e stop; na venda, o menor, se o gatilho for alcançado. '
                 'As três execuções desta sessão foram intrabar, com horário desconhecido (`INTRABAR_UNKNOWN`). '
                 'Usa todo o caixa disponível, reservando a taxa de compra; taxa de 0,10% por lado, slippage zero e passo de 0,000001 BTC. '
                 'Política final `keep_open`: a segunda compra permanece aberta, avaliada pelo último fechamento, sem taxa de venda final. '
                 'O último stop vendedor é cancelado por `NO_FUTURE_BAR`, sem execução.')
    section = re.sub(r'\*\*Execução e adaptações:\*\*[^\n]*', lambda _: execution, section)
    summary = result['summary']
    position = result['open_position']
    position_text = (f"O patrimônio inclui **{summary['final_cash_usdt']:.8f} USDT de caixa** e **{summary['final_position_qty_btc']:.6f} BTC** "
                     f"avaliados em **{summary['final_position_value_usdt']:.4f} USDT** no último fechamento. "
                     f"Lucro realizado: **{summary['realized_pnl_usdt']:+.4f} USDT**; resultado não realizado da posição aberta: "
                     f"**{summary['unrealized_pnl_usdt']:+.4f} USDT**. A posição aberta foi comprada no candle de "
                     f"**{position['entry_open_utc']}** e não conta como operação encerrada nem como vencedora selecionada.")
    section = section.replace('O patrimônio e o retorno incluem eventuais liquidações contábeis.', position_text)
    section = section.replace(f'- [Parâmetros completos — JSON](calculos/{stem}-parametros.json)',
                              f'- [Parâmetros e política do exemplo atual — JSON]({params_path})\n'
                              f'- [Parâmetros do teste contínuo histórico — JSON](calculos/{stem}-parametros.json)')
    if analysis_source and analysis_path not in section:
        section = section.replace('### Arquivos para conferir\n\n',
                                  '### Arquivos para conferir\n\n'
                                  f"- [Snapshot da análise de indicadores — JSON]({source['analysis_snapshot']})\n"
                                  f'- [Análise reproduzida: pivôs e horário de origem — JSON compactado]({analysis_path})\n'
                                  f'- [Snapshot do backtest da sessão — JSON]({source_path})\n')
    historical_note = (' O teste contínuo acima preserva quatro barras à esquerda e duas à direita, a alocação histórica de 95%, o slippage de 0,05% por lado, '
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
    artifacts = [source_path, params_path, 'scripts/atualizar_pivot_reversal_sessao.py', 'scripts/reproduzir_sessao.py']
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
