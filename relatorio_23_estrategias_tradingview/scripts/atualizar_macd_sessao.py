#!/usr/bin/env python3
"""Reproduz o exemplo 09 com o backtest e a análise MACD da sessão indicada.

Requer as dependências do candlelab-api e de requirements.txt deste relatório.
Preserva os anexos históricos e confere parâmetros, eventos e séries da sessão.
"""
import argparse
from datetime import date
from decimal import Decimal, localcontext
import json
from pathlib import Path
import re

import atualizar_exemplos_warmup as w
from reproduzir_sessao import reproduce, reproduce_analysis

R = w.R


def chart(kl, result, series, image_path):
    import matplotlib.pyplot as plt
    from matplotlib.patches import Rectangle

    fig, (ax, oscillator, equity, vol) = plt.subplots(4, 1, figsize=(16, 10), sharex=True,
                                                     gridspec_kw={'height_ratios': [4, 1.5, 1, 1]}, layout='constrained')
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
    position = result['open_position']
    ax.axvspan(position['entry_index']-.5, len(kl)-.5, color='#edc949', alpha=.18, label='Posição ainda aberta')
    histogram = series['macd_histogram']
    oscillator.bar(range(len(kl)), histogram, color=['#128773' if v >= 0 else '#c04b59' for v in histogram],
                   width=.8, alpha=.45, label='Histograma')
    oscillator.plot(series['macd'], label='MACD12/26', lw=1)
    oscillator.plot(series['macd_signal'], label='Sinal EMA9', lw=1)
    oscillator.axhline(0, color='gray', ls=':', lw=.8)
    equity.plot([row[3] for row in result['equity']], label='Patrimônio marcado ao fechamento')
    vol.bar(range(len(kl)), [float(row[5]) for row in kl], color='#8397b0', width=.8)
    warmup = result['warmup_bars']
    for axis in (ax, oscillator, equity, vol):
        axis.axvspan(-.5, warmup-.5, color='#c9d3e1', alpha=.4)
        axis.axvline(warmup-.5, color='#526078', ls='--', lw=1)
        axis.grid(alpha=.18)
    ax.legend(fontsize=8, ncol=4)
    oscillator.legend(fontsize=8, ncol=3); equity.legend(fontsize=8)
    ticks = list(range(0, warmup, 60))+[warmup, len(kl)-1]
    vol.set_xticks(ticks, [w.m.utc(kl[i][0])[:16].replace('T', '\n') for i in ticks], fontsize=8)
    ax.set_ylabel('BTC/USDT · USDT'); oscillator.set_ylabel('MACD'); equity.set_ylabel('USDT'); vol.set_ylabel('Volume BTC')
    vol.set_xlabel(f'Abertura dos candles · UTC · 1h · área sombreada: {warmup} barras de aquecimento')
    ax.set_xlim(-1, len(kl))
    s = result['summary']
    caption = f"Operação selecionada {tr['pnl_net_usdt']:+.4f} USDT" if tr else 'Sem saída natural lucrativa'
    fig.suptitle('09 · MACD strategy · backtest e indicadores reproduzidos no CandleLab\n'
                 f"{caption} · sessão {s['net_return_pct']:+.2f}% · posição aberta {position['quantity_btc']:.6f} BTC\n"
                 'MACD12/26/9 · first_close · mercado na abertura seguinte · todo o caixa disponível · taxa 0,10%/lado · slippage zero',
                 fontsize=11, fontweight='bold')
    fig.savefig(R/image_path, dpi=145)
    plt.close(fig)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--api-root', type=Path, default=R.parent.parent/'candlelab-api')
    args = parser.parse_args()
    number = 9
    stem = '09-macd-strategy'
    name = 'MACD strategy'
    source_path = 'fontes/09-macd-sessao.json'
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
        mapping = {'macd': 'indicador_1__macd', 'macd_signal': 'indicador_1__signal',
                   'macd_histogram': 'indicador_1__histogram'}
        maxima = {key: Decimal(0) for key in mapping}
        with localcontext() as context:
            context.prec = 120
            for actual, reference in zip(result['native_result']['indicators'], analysis['indicators'], strict=True):
                assert actual['open_time_ms'] == reference['open_time_ms']
                for key, alias in mapping.items():
                    left, right = actual['values'][key], reference['values'][alias]
                    assert (left is None) == (right is None)
                    if left is not None:
                        difference = abs(Decimal(left)-Decimal(right))
                        assert difference <= Decimal('1e-24'), (key, difference)
                        maxima[key] = max(maxima[key], difference)
        comparison = dict(absolute_tolerance='1e-24', max_abs_difference={k: str(v) for k, v in maxima.items()})
        analysis_path = f'calculos/{stem}-warmup-240-analise.json.gz'
        w.m.dump(analysis_path, dict(source_snapshot=source['analysis_snapshot'], source_run_id=analysis_source['id'],
                                    input_file=input_path, input_sha256=result['input_sha256'], native_result=analysis,
                                    series_mapping=mapping, series_comparison=comparison))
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
    revision_date = date.fromisoformat(source['verified_on']).strftime('%d/%m/%Y')
    provenance = (f"Intervalos, parâmetros e resultados reproduzidos em **{revision_date}** conforme o "
                  f"[backtest indicado]({source['url']}) (`{source['id']}`). Os 300 candles, o resumo, os "
                  f"{len(source['events'])} eventos e as séries de patrimônio e indicadores coincidem com o processamento. "
                  f"A [análise de indicadores]({analysis_source['url']}) (`{analysis_source['id']}`) usa `MACD@3`, "
                  'com períodos 12/26/9 e inicialização `first_close`. Cada processamento foi reproduzido exatamente com suas séries nativas. '
                  f"A maior diferença observada entre suas séries é de aproximadamente **{max(maxima.values()):.4E} USDT**, "
                  'por diferenças de precisão decimal; a tolerância absoluta de conferência é `1e-24 USDT`. '
                  'As séries originais de ambos foram preservadas. Os intervalos já publicados permanecem corretos.\n\n')
    section = section.replace('1 operações encerradas naturalmente, das quais 1 com lucro e 0 com perda.',
                              '1 operação encerrada naturalmente, com lucro e nenhuma perda.')
    section = section.replace('[Importar candles', provenance+'[Importar candles', 1)
    table = '| Parâmetro | Valor utilizado |\n|---|---|\n'
    table += ''.join(f'| {key} | `{value}` |\n' for key, value in source['parameters'].items())
    table += ('| Indicador de referência | `MACD@3`, inicialização `first_close` |\n'
              '| Alocação | Todo o caixa disponível, incluindo a taxa de compra |\n'
              f"| Taxa por lado | `{source['fee_rate']}` |\n"
              f"| Slippage por lado | `{source['policy']['slippage']}` |\n"
              '| Política final | `keep_open` |\n'
              f"| Passo de quantidade (BTC; política do motor) | `{source['policy']['quantity_step']}` |\n\n")
    section = re.sub(r'(?<=### Parâmetros usados\n\n).*?(?=\*\*Cálculo do exemplo:)', lambda _: table, section, flags=re.S)
    section = re.sub(r'\*\*Cálculo do exemplo:\*\*[^\n]*',
                     '**Cálculo do exemplo:** MACD12/26 com sinal EMA9 e inicialização no primeiro fechamento; histograma cruza zero.', section)
    execution = ('**Execução e adaptações:** confirma o cruzamento do histograma no fechamento e executa a mercado na abertura seguinte. '
                 'Usa todo o caixa disponível, reservando a taxa de compra; taxa de 0,10% por lado, slippage zero '
                 'e passo de 0,000001 BTC. Política final `keep_open`: a segunda compra permanece aberta e é avaliada pelo último fechamento; '
                 'não há venda forçada nem taxa de venda final.')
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
                                  f'- [Análise reproduzida: MACD, sinal e histograma — JSON compactado]({analysis_path})\n'
                                  f'- [Snapshot do backtest da sessão — JSON]({source_path})\n')
    historical_note = (' O teste contínuo acima preserva a alocação histórica de 95%, o slippage de 0,05% por lado, '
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
    artifacts = [source_path, params_path, 'scripts/atualizar_macd_sessao.py', 'scripts/reproduzir_sessao.py']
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
