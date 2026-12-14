#!/usr/bin/env python3
"""Reproduz o exemplo 16 com o backtest e a análise Donchian da sessão indicada.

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
    for key, label, color in [('channel_upper', 'HH20 no fechamento', '#8899a6'),
                               ('channel_lower', 'LL20 no fechamento', '#b7a789')]:
        ax.plot(series[key], label=label, lw=.9, color=color, alpha=.7)
    positions = {row[0]: i for i, row in enumerate(kl)}
    for side, color, marker, label in [('BUY', '#007a69', '^', 'Compra'), ('SELL', '#a82b4b', 'v', 'Venda')]:
        levels = [None]*len(kl)
        for event in result['native_result']['events']:
            if event['kind'] == 'signal' and event['side'] == side:
                idx = positions.get(event['valid_open_time_ms'])
                if idx is not None:
                    levels[idx] = float(event['trigger_price'])
        ax.step(range(len(kl)), levels, where='mid', label=f'Stop {label.lower()} na barra seguinte', color=color, ls='--', lw=1, marker='_', markersize=7)
        fills = [o for o in result['orders'] if o['status'] == 'filled' and o['side'] == side.lower()]
        ax.scatter([o['bar_index'] for o in fills], [o['execution_price'] for o in fills],
                   color=color, marker=marker, s=70, label=label, zorder=8)
    tr = result['summary']['selected_latest_profitable_trade']
    if tr:
        ax.scatter([tr['entry_index'], tr['exit_index']], [tr['entry_price'], tr['exit_price']],
                   facecolors='none', edgecolors='#a67900', s=170, lw=1.8,
                   label='Operação selecionada', zorder=9)
    equity.plot([row[3] for row in result['equity']], label='Patrimônio no fechamento')
    vol.bar(range(len(kl)), [float(row[5]) for row in kl], color='#8397b0', width=.8)
    for axis in (ax, equity, vol):
        axis.axvspan(-.5, 239.5, color='#c9d3e1', alpha=.4)
        axis.axvline(239.5, color='#526078', ls='--', lw=1)
        axis.grid(alpha=.18)
    ax.legend(fontsize=7, ncol=3)
    equity.legend(fontsize=8)
    ticks = [0, 60, 120, 180, 240, len(kl)-1]
    vol.set_xticks(ticks, [w.m.utc(kl[i][0])[:16].replace('T', '\n') for i in ticks], fontsize=8)
    ax.set_ylabel('BTC/USDT · USDT')
    equity.set_ylabel('USDT')
    vol.set_ylabel('Volume BTC')
    vol.set_xlabel('Abertura dos candles · UTC · 1h · área sombreada: 240 barras de aquecimento')
    ax.set_xlim(-1, len(kl))
    s = result['summary']
    caption = f"Operação selecionada: {tr['pnl_net_usdt']:+.4f} USDT" if tr else 'Sem saída natural lucrativa'
    fig.suptitle('16 · Price channel strategy · backtest e Donchian20 reproduzidos no CandleLab\n'
                 f"{caption} · retorno da sessão {s['net_return_pct']:+.2f}%\n"
                 'Stops HH20 / LL20, tick zero na barra seguinte · todo o caixa disponível · taxa 0,10%/lado · slippage zero',
                 fontsize=11, fontweight='bold')
    fig.savefig(R/image_path, dpi=145)
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--api-root', type=Path, default=R.parent.parent/'candlelab-api')
    args = parser.parse_args()
    number = 16
    stem = '16-price-channel-strategy'
    name = 'Price channel strategy'
    source_path = 'fontes/16-price-channel-sessao.json'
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
        for actual, reference in zip(result['native_result']['indicators'], analysis['indicators'], strict=True):
            assert actual['open_time_ms'] == reference['open_time_ms']
            values = reference['values']
            assert actual['values'] == {'channel_upper': values['indicador_1__upper'],
                                        'channel_lower': values['indicador_1__lower']}
        analysis_path = f'calculos/{stem}-warmup-240-analise.json.gz'
        w.m.dump(analysis_path, dict(source_snapshot=source['analysis_snapshot'], source_run_id=analysis_source['id'],
                                    input_file=input_path, input_sha256=result['input_sha256'], native_result=analysis,
                                    series_mapping={'channel_upper': 'indicador_1__upper',
                                                    'channel_lower': 'indicador_1__lower'}))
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
    revision_date = date.fromisoformat(source['verified_on']).strftime('%d/%m/%Y')
    provenance = (f"Intervalos, parâmetros e resultados reproduzidos em **{revision_date}** conforme o "
                  f"[backtest indicado]({source['url']}) (`{source['id']}`). Os 335 candles, o resumo, os "
                  f"{len(source['events'])} eventos e as séries de patrimônio e indicadores coincidem com o processamento. "
                  f"A [análise de indicadores]({analysis_source['url']}) (`{analysis_source['id']}`) usa `DONCHIAN@3`, "
                  'com 20 períodos e janela `including_current`; seus limites superior e inferior coincidem '
                  'exatamente com o canal da estratégia nas 335 observações. O backtest usa o executor canônico `TV_CHANNEL_BREAKOUT@1` '
                  'com `lookback=20` e `tick=0`; o motivo de saída `TV_04_STOP_SELL` pertence a esse executor compartilhado. '
                  'Os intervalos já publicados permanecem corretos.\n\n')
    section = section.replace('1 operações encerradas naturalmente, das quais 1 com lucro e 0 com perda.',
                              '1 operação encerrada naturalmente, com lucro e nenhuma perda.')
    section = section.replace('[Importar candles', provenance+'[Importar candles', 1)
    table = '| Parâmetro | Valor utilizado |\n|---|---|\n'
    table += ''.join(f'| {key} | `{value}` |\n' for key, value in source['parameters'].items())
    table += ('| Indicador de referência | `DONCHIAN@3`, período `20`, janela `including_current` |\n'
              '| Alocação | Todo o caixa disponível, incluindo a taxa de compra |\n'
              f"| Taxa por lado | `{source['fee_rate']}` |\n"
              f"| Slippage por lado | `{source['policy']['slippage']}` |\n"
              '| Política final | `keep_open` |\n'
              f"| Passo de quantidade (BTC; política do motor) | `{source['policy']['quantity_step']}` |\n\n")
    section = re.sub(r'(?<=### Parâmetros usados\n\n).*?(?=\*\*Cálculo do exemplo:)', lambda _: table, section, flags=re.S)
    section = re.sub(r'\*\*Cálculo do exemplo:\*\*[^\n]*',
                     '**Cálculo do exemplo:** Donchian20, incluindo o candle do sinal: HH20 e LL20 calculados no fechamento; stops nesses níveis, sem tick adicional, válidos somente na barra seguinte.', section)
    execution = ('**Execução e adaptações:** canal Donchian de 20 candles, incluindo o candle do sinal. '
                 'No fechamento, arma stop comprador em HH20 ou vendedor em LL20, sem tick adicional, válido somente na barra seguinte; '
                 'o candle que executa a ordem não entra no cálculo desse gatilho. Na compra, executa ao maior valor entre abertura e stop; '
                 'na venda, ao menor, se o nível for alcançado (alcance inclusivo, H≥stop ou L≤stop). '
                 'Usa todo o caixa disponível, reservando a taxa de compra; taxa de 0,10% por lado, slippage zero e passo de 0,000001 BTC. '
                 'Sem execuções nas 240 barras de aquecimento; a primeira ordem pode ser armada no fechamento da última delas. '
                 'As duas execuções desta sessão foram intrabar, com horário desconhecido (`INTRABAR_UNKNOWN`). '
                 'Política final `keep_open`, sem posição aberta no fim. A ordem criada no último fechamento é cancelada por `NO_FUTURE_BAR`, sem execução.')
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
                                  f'- [Análise reproduzida: canal Donchian20 — JSON compactado]({analysis_path})\n'
                                  f'- [Snapshot do backtest da sessão — JSON]({source_path})\n')
    historical_note = (' O teste contínuo acima preserva a alocação histórica de 95%, o slippage de 0,05% por lado '
                       'e o passo de 0,00001 BTC; não foi recalculado com a política da sessão atual.')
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
    artifacts = [source_path, params_path, 'scripts/atualizar_price_channel_sessao.py', 'scripts/reproduzir_sessao.py']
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
