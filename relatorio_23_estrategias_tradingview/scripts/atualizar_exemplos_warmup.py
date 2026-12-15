#!/usr/bin/env python3
"""Recalcula as 23 janelas de importação, preservando os anexos históricos.

Executar com as dependências de ../requirements.txt. Não baixa candles nem
altera o motor, os parâmetros ou os arquivos *-klines-warmup-240.json.
"""
import hashlib
import json
import re

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

import gerar_relatorio as m

R = m.R
RULE = 'última saída natural com lucro líquido positivo dentro do arquivo de entrada; sem busca fora da janela'


def date(ms):
    return m.utc(ms)[:16].replace('T', ' ')


def chart(k, name, a, z, ts, result, path):
    fig, (ax, sub) = plt.subplots(2, 1, figsize=(16, 8), sharex=True,
                                gridspec_kw={'height_ratios': [3, 1]}, layout='constrained')
    xs = np.arange(len(ts))
    for x, (o, h, l, c, _) in enumerate(a):
        color = '#128773' if c >= o else '#c04b59'
        ax.vlines(x, l, h, color=color, lw=.6)
        ax.add_patch(Rectangle((x-.3, min(o, c)), .6, max(abs(o-c), .01),
                               facecolor=color, edgecolor=color, lw=.3))
    drawn = {}
    for key in m.PLOT[k] + (['adx_box_upper', 'adx_box_lower'] if k == 17 else []):
        vals = m.shift(z[key]) if k in [4, 15, 16, 23] else z[key]
        if k == 4:
            vals = vals + (m.TICK if key == 'hh5' else -m.TICK)
        drawn[key] = m.clean(vals)
        target = sub if k in m.OSC and not key.startswith('adx_box') else ax
        target.plot(xs, vals, lw=.9, label=key)
    if k not in m.OSC:
        sub.bar(xs, a[:, 4], width=.8, color='#8397b0', label='Volume BTC')
    for level in ([25] if k == 17 else [30, 70] if k == 18 else
                  [20, 80] if k == 19 else [.5, -.5] if k == 21 else []):
        sub.axhline(level, color='gray', ls='--', lw=.7)
    for axis in (ax, sub):
        axis.axvspan(-.5, 239.5, color='#c9d3e1', alpha=.4,
                     label='Aquecimento: 240 candles' if axis is ax else None)
        axis.axvline(239.5, color='#526078', ls='--', lw=1)
        axis.grid(alpha=.18)
        axis.legend(fontsize=7, loc='best', ncol=3)
    tr = result['summary']['selected_latest_profitable_trade']
    if tr:
        for label, idx, price, color, marker in [
            ('Compra selecionada', tr['entry_index'], tr['entry_price'], '#007a69', '^'),
            ('Venda selecionada', tr['exit_index'], tr['exit_price'], '#a82b4b', 'v')]:
            ax.scatter(idx, price, color=color, marker=marker, s=85, zorder=8, label=label)
            ax.axvline(idx, color=color, ls=':', lw=.8)
        ax.legend(fontsize=7, loc='best', ncol=3)
    labels = [t for t in np.linspace(0, len(ts)-1, 8, dtype=int).tolist()
              if abs(t-240) >= len(ts)*.065]
    labels = sorted(set(labels + [240]))
    sub.set_xticks(labels, [m.utc(ts[t])[:16].replace('T', '\n') for t in labels], fontsize=8)
    sub.set_xlabel('Abertura dos candles · UTC · intervalo de 1h')
    sub.set_ylabel('Indicador' if k in m.OSC else 'Volume BTC')
    ax.set_ylabel('BTC/USDT · USDT')
    ax.set_xlim(-1, len(ts))
    caption = (f"Operação selecionada: {tr['pnl_net_usdt']:+.4f} USDT" if tr else
               'Nenhuma saída natural lucrativa nesta janela')
    fig.suptitle(f'{k:02d} · {name}\n{caption} · caixa inicial 10.000 USDT\n'
                 'Janela completa com aquecimento · taxa 0,10%/lado + slippage 0,05%/lado',
                 fontsize=11, fontweight='bold')
    fig.savefig(R/path, dpi=145)
    plt.close(fig)
    return drawn


def update_section(section, stem, kl, result, example_path, calc_path, image_path):
    s = result['summary']
    tr = s['selected_latest_profitable_trade']
    table = ('**Intervalos do exemplo — BTC/USDT, candles de 1h (UTC):**\n\n'
             '| Trecho | Início (UTC) | Fim (UTC) | Candles |\n|---|---|---|---:|\n'
             f'| Aquecimento | {date(kl[0][0])} | {date(kl[239][0])} | 240 |\n'
             f'| Período de negociação | {date(kl[240][0])} | {date(kl[-1][0])} | {len(kl)-240} |\n'
             f'| Intervalo completo, incluindo aquecimento | {date(kl[0][0])} | {date(kl[-1][0])} | {len(kl)} |\n\n')
    section = re.sub(r'\*\*Intervalos do exemplo.*?(?=\[Importar candles)', table, section, flags=re.S)
    section = re.sub(r'(!\[[^\n]*\]\()images/[^)]+(\))', rf'\g<1>{image_path}\2', section)
    if tr:
        text = (f"**Exemplo lucrativo recalculado na janela com aquecimento:** compra no candle de **{tr['entry_open_utc']}**, "
                f"por **{tr['entry_price']:.2f} USDT/BTC**; venda no candle de **{tr['exit_bar_open_utc']}**, "
                f"por **{tr['exit_price']:.2f} USDT/BTC**. Resultado líquido: **{tr['pnl_net_usdt']:+.4f} USDT "
                f"({tr['return_on_cost_pct']:+.2f}% sobre o custo da posição)**. Motivo da saída: `{tr['exit_reason']}`. "
                'É a última saída natural lucrativa deste arquivo. Os timestamps identificam os candles; horários intrabar não são inferidos. '
                'O percentual é da operação, não do capital inicial.\n\n')
    else:
        text = ('**Nenhuma operação naturalmente encerrada com lucro líquido foi encontrada nesta janela com estes parâmetros.** '
                'O gráfico mostra todos os candles do arquivo, incluindo o aquecimento. Liquidações no fim da amostra não contam como vencedoras.\n\n')
    text += (f"**Resultado da sessão deste arquivo:** {s['natural_closed_trades']} operações encerradas naturalmente, "
             f"das quais {s['winning_natural_trades']} com lucro e {s['losing_natural_trades']} com perda. "
             f"Patrimônio final: **{s['final_equity_usdt']:.4f} USDT**; retorno líquido da sessão: **{s['net_return_pct']:+.2f}%**; "
             f"drawdown máximo por fechamentos: **{s['max_drawdown_pct']:.2f}%**. "
             f"Liquidação contábil no fim da amostra: **{'sim' if s['last_open_position_liquidated_for_accounting'] else 'não'}**. "
             f"Ocorrências de ambiguidade: **{s['ambiguous_bars']}**. O patrimônio e o retorno incluem eventuais liquidações contábeis.\n\n")
    section, count = re.subn(r'\*\*(?:Exemplo lucrativo[^\n]*|Nenhuma operação naturalmente[^\n]*)\n\n(?:\*\*Resultado da sessão deste arquivo:[^\n]*\n\n)?(?=### Resultado do teste contínuo)',
                             lambda _: text, section)
    assert count == 1, stem
    section = re.sub(r'- \[Candles do exemplo — JSON Binance de 12 campos\]\([^)]+\)',
                     f'- [Candles do exemplo com 240 barras de aquecimento — JSON Binance de 12 campos](data/{stem}-klines-warmup-240.json)', section)
    section = re.sub(r'- \[Exemplo e séries desenhadas — JSON\]\([^)]+\)',
                     f'- [Exemplo recalculado e séries desenhadas — JSON]({example_path})\n'
                     f'- [Cálculos completos da sessão com aquecimento — JSON compactado]({calc_path})', section)
    section = section.replace('Busca por trimestre e arquivo da sessão selecionada — JSON',
                              'Busca trimestral da edição histórica — JSON')
    section = section.replace('Cálculos completos da sessão do exemplo]', 'Cálculos da sessão trimestral histórica]')
    section = section.replace('Cálculos, sinais, ordens, operações e patrimônio — JSON compactado',
                              'Teste contínuo histórico: cálculos, sinais, ordens, operações e patrimônio — JSON compactado')
    section = section.replace('[Todas as operações — CSV]', '[Operações do teste contínuo histórico — CSV]')
    section = section.replace('[Patrimônio por candle — CSV compactado]',
                              '[Patrimônio do teste contínuo histórico por candle — CSV compactado]')
    section = section.replace('Não há sessão com exemplo vencedor; as sessões examinadas constam no JSON da busca.',
                              'Na edição histórica, não houve sessão trimestral com vencedor; as sessões examinadas constam no JSON da busca.')
    return section


def main():
    report = R/'relatorio_23_estrategias_tradingview.md'
    doc = report.read_text()
    summaries = []
    files = sorted((R/'data').glob('*-klines-warmup-240.json'))
    assert len(files) == 23
    for f in files:
        k = int(f.name[:2])
        session_revisions = {
            1: ('fontes/01-bar-up-down-sessao.json', 'atualizar_bar_up_down_sessao.py'),
            2: ('fontes/02-bollinger-bands-sessao.json', 'atualizar_bollinger_sessao.py'),
            3: ('fontes/03-bollinger-directed-sessao.json', 'atualizar_bollinger_directed_sessao.py'),
            4: ('fontes/04-channel-breakout-sessao.json', 'atualizar_channel_breakout_sessao.py'),
            5: ('fontes/05-consecutive-up-down-sessao.json', 'atualizar_consecutive_sessao.py'),
            6: ('fontes/06-greedy-sessao.json', 'atualizar_greedy_sessao.py'),
            7: ('fontes/07-inside-bar-sessao.json', 'atualizar_inside_bar_sessao.py'),
            8: ('fontes/08-keltner-sessao.json', 'atualizar_keltner_sessao.py'),
            9: ('fontes/09-macd-sessao.json', 'atualizar_macd_sessao.py'),
            10: ('fontes/10-momentum-sessao.json', 'atualizar_momentum_sessao.py'),
            11: ('fontes/11-moving-average-sessao.json', 'atualizar_moving_average_sessao.py'),
            12: ('fontes/12-outside-bar-sessao.json', 'atualizar_outside_bar_sessao.py'),
            13: ('fontes/13-parabolic-sar-sessao.json', 'atualizar_parabolic_sar_sessao.py'),
            14: ('fontes/14-pivot-extension-sessao.json', 'atualizar_pivot_extension_sessao.py'),
            15: ('fontes/15-pivot-reversal-sessao.json', 'atualizar_pivot_reversal_sessao.py'),
            16: ('fontes/16-price-channel-sessao.json', 'atualizar_price_channel_sessao.py'),
            17: ('fontes/17-adx-breakout-sessao.json', 'atualizar_adx_breakout_sessao.py'),
            18: ('fontes/18-rsi-sessao.json', 'atualizar_rsi_sessao.py'),
            19: ('fontes/19-stochastic-slow-sessao.json', 'atualizar_stochastic_slow_sessao.py'),
            20: ('fontes/20-supertrend-sessao.json', 'atualizar_supertrend_sessao.py'),
            21: ('fontes/21-technical-ratings-sessao.json', 'atualizar_technical_ratings_sessao.py'),
            22: ('fontes/22-two-ma-sessao.json', 'atualizar_two_ma_sessao.py'),
            23: ('fontes/23-volatility-expansion-sessao.json', 'atualizar_volatility_expansion_sessao.py'),
        }
        if k in session_revisions and (R/session_revisions[k][0]).exists():
            # These examples use their session's versioned engine and parameters.
            rows = json.loads((R/'calculos/resumo_exemplos_warmup_240.json').read_text())
            summaries.append(next(row for row in rows if row['strategy_id'] == k))
            print(f'{k:02d}: preservado; reproduzir com scripts/{session_revisions[k][1]}')
            continue
        stem = f.name.removesuffix('-klines-warmup-240.json')
        original = json.loads((R/f'data/{stem}-exemplo.json').read_text())
        name = original['strategy']
        kl = json.loads(f.read_text())
        assert len(kl) > 240 and all(len(row) == 12 for row in kl)
        assert all(y[0]-x[0] == 3600000 for x, y in zip(kl, kl[1:]))
        a = np.array([[float(row[j]) for j in [1, 2, 3, 4, 5]] for row in kl])
        ts = np.array([row[0] for row in kl], dtype=np.int64)
        z = m.indicators(a)
        result = m.simulate(k, a, z, ts)
        calc_path = f'calculos/{stem}-warmup-240-completo.json.gz'
        example_path = f'data/{stem}-warmup-240-exemplo.json'
        image_path = f'images/{stem}-warmup-240.png'
        source = str(f.relative_to(R))
        result.update({'strategy': name, 'input_file': source,
                       'input_sha256': hashlib.sha256(f.read_bytes()).hexdigest(),
                       'index_alignment': 'índices locais, zero-based, do arquivo de entrada',
                       'warmup_bars': 240, 'trading_starts_at_local_index': 240,
                       'specific_parameters': m.PARAMS[k], 'selection_rule': RULE})
        m.dump(calc_path, m.clean(result))
        series = chart(k, name, a, z, ts, result, image_path)
        example = {'strategy': name, 'symbol': 'BTCUSDT', 'interval': '1h',
                   'klines_file': f.name, 'input_sha256': result['input_sha256'],
                   'ohlcv_synthetic': False, 'execution_simulated': True,
                   'selection_rule': RULE, 'parameters': m.PARAMS[k],
                   'warmup_bars': 240, 'initial_cash_usdt': m.INITIAL,
                   'local_bar_indices': list(range(len(kl))),
                   'window': {'start_index': 0, 'end_index_inclusive': len(kl)-1,
                              'visible_segments': [{'start': 0, 'end_exclusive': len(kl)}]},
                   'selected_trade': result['summary']['selected_latest_profitable_trade'],
                   'summary': result['summary'], 'indicator_series': series,
                   'calculation_file': '../'+calc_path, 'image_file': '../'+image_path}
        m.dump(example_path, m.clean(example))
        start = doc.index(f'<a id="estrategia-{k:02d}"></a>')
        end = doc.find('<a id="estrategia-', start+1)
        if end < 0:
            end = len(doc)
        doc = doc[:start] + update_section(doc[start:end], stem, kl, result, example_path, calc_path, image_path) + doc[end:]
        tr = example['selected_trade']
        exit_time = date(ts[tr['exit_index']]) if tr else 'Não encontrado'
        pnl = f"{tr['pnl_net_usdt']:+.4f}" if tr else '—'
        doc, count = re.subn(rf'^(\| {k:02d} \| .*? \| .*? \| )[^|]+\|[^|]+\|$',
                             lambda match: match[1]+f'{exit_time} | {pnl} |', doc, flags=re.M)
        assert count == 1
        summaries.append({'input_file': source, 'example_file': example_path,
                          'calculation_file': calc_path, **result['summary']})
        print(f"{k:02d}: {result['summary']['natural_closed_trades']} operações naturais; exemplo {pnl} USDT")
    m.dump('calculos/resumo_exemplos_warmup_240.json', m.clean(summaries))
    report.write_text(doc)
    refresh_integrity(summaries)


def refresh_integrity(summaries):
    """Atualiza o catálogo existente e acrescenta os artefatos desta revisão."""
    path = R/'manifest.json'
    manifest = json.loads(path.read_text())
    paths = {row['path'] for row in manifest['artifacts']}
    paths.update(['scripts/atualizar_exemplos_warmup.py', 'scripts/validar_exemplos_warmup.py',
                  'calculos/resumo_exemplos_warmup_240.json', 'candles_com_aquecimento_240.md'])
    for row in summaries:
        paths.update([row['input_file'], row['example_file'], row['calculation_file']])
        paths.add(row['example_file'].replace('data/', 'images/').replace('-exemplo.json', '.png'))
    manifest['search'] = RULE
    manifest['example_revision'] = '2026-12-11'
    manifest['example_initial_cash_usdt'] = m.INITIAL
    manifest['example_warmup_bars'] = 240
    manifest['historical_search'] = 'independent fixed-calendar quarters, newest first; preserved in historical artifacts'
    manifest['profitable_selected_examples'] = sum(row['selected_latest_profitable_trade'] is not None for row in summaries)
    manifest['no_profitable_example'] = [json.loads((R/row['example_file']).read_text())['strategy']
                                         for row in summaries if row['selected_latest_profitable_trade'] is None]
    manifest['artifacts'] = [{'path': p, 'bytes': (R/p).stat().st_size,
                              'sha256': hashlib.sha256((R/p).read_bytes()).hexdigest()}
                             for p in sorted(paths)]
    path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2)+'\n')
    paths.update(line.split('  ', 1)[1] for line in (R/'SHA256SUMS').read_text().splitlines())
    paths.add('manifest.json')
    (R/'SHA256SUMS').write_text(''.join(f'{hashlib.sha256((R/p).read_bytes()).hexdigest()}  {p}\n'
                                      for p in sorted(paths)))


if __name__ == '__main__':
    main()
