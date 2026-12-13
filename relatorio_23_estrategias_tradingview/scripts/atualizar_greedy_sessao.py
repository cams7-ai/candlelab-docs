#!/usr/bin/env python3
"""Reproduz offline o exemplo 06 no motor da sessão, sem alterar o histórico.

Use as dependências do candlelab-api (irmão deste repositório) e as bibliotecas
de requirements.txt deste relatório. Dados e snapshot da sessão já estão no pacote.
Execute novamente após atualizar o relatório para renovar também sua integridade.
"""
import argparse
from collections import defaultdict
from decimal import Decimal as D, localcontext
import hashlib
import json
from pathlib import Path
import re
import sys

import atualizar_exemplos_warmup as w

R = w.R
STEM = '06-greedy-strategy'
SOURCE = 'fontes/06-greedy-sessao.json'
PARAMS = f'calculos/{STEM}-warmup-240-parametros.json'
INPUT = f'data/{STEM}-klines-warmup-240.json'
CALC = f'calculos/{STEM}-warmup-240-completo.json.gz'
EXAMPLE = f'data/{STEM}-warmup-240-exemplo.json'
IMAGE = f'images/{STEM}-warmup-240.png'


def reproduce(api_root):
    sys.path.insert(0, str(api_root))
    from candlelab.domain.candles import parse_candles
    from candlelab.domain.engine import simulate
    from candlelab.domain.numbers import MONEY_CONTEXT
    from candlelab.domain.report_final_strategies import RISK_ENGINE_VERSION, RISK_EXECUTION_POLICY

    source = json.loads((R/SOURCE).read_text())
    kl = json.loads((R/INPUT).read_text())
    # Verify every Binance field against the preserved source history.
    import gzip
    with gzip.open(R/'data/BTCUSDT-1h-historico-klines.json.gz', 'rt') as f:
        historical = {row[0]: row for row in json.load(f)}
    assert all(row == historical[row[0]] for row in kl)
    assert len(kl) == 312 and kl[0][0] == 1761667200000 and kl[-1][0] == 1762786800000
    assert source['policy']['engine_version'] == RISK_ENGINE_VERSION
    assert source['policy']['execution_policy'] == RISK_EXECUTION_POLICY
    native = simulate(parse_candles(kl, '1h', 1000), source['strategy_id'], source['parameters'],
                      D(source['initial_cash']), D(source['fee_rate']), D(source['policy']['quantity_step']))
    assert native['summary'] == source['summary'], 'O motor local divergiu do resumo da sessão'
    assert len(native['events']) == len(source['events'])
    for actual, expected in zip(native['events'], source['events']):
        assert all(expected[k] == v for k, v in actual.items()), (actual, expected)

    positions = {row[0]: i for i, row in enumerate(kl)}
    events = {e['id']: e for e in native['events']}
    ledger = {r['fill_id']: r for r in native['ledger'][1:]}
    orders, trades, entries = [], [], []
    by_bar = defaultdict(list)
    with localcontext(MONEY_CONTEXT):
        for e in native['events']:
            if e['kind'] == 'signal':
                continue
            signal = events[e['signal_id']]
            t = positions[e['open_time_ms']]
            # Protection may be armed during the entry bar; it is not a close signal.
            j = positions[signal['open_time_ms']] if signal['order_type'] == 'REPORT_MARKET_RISK@1' else None
            orders.append(dict(order_id=e['id'], signal_index=j, bar_index=t,
                               side=e['side'].lower(), type=e['order_type'],
                               status='filled' if e['kind'] == 'fill' else 'skipped',
                               execution_price=float(e['price']) if e.get('price') else None,
                               quantity_btc=float(e['quantity']) if e.get('quantity') else None,
                               fee_usdt=float(e['fee']) if e.get('fee') else None,
                               reason=e['reason'], time_resolution=e.get('time_resolution'),
                               trigger_price=float(e['trigger_price']) if e.get('trigger_price') else None,
                               source_signal_id=e['signal_id']))
            if e['kind'] != 'fill':
                continue
            by_bar[t].append(ledger[e['id']])
            if e['side'] == 'BUY':
                entries.append(e)
                continue
            cost = sum(D(b['gross'])+D(b['fee']) for b in entries)
            gross_cost = sum(D(b['gross']) for b in entries)
            net = D(e['gross'])-D(e['fee'])
            first, last = entries[0], entries[-1]
            trades.append(dict(entry_index=positions[first['open_time_ms']],
                               entry_open_utc=w.m.utc(first['open_time_ms']),
                               entry_price=float(first['price']),
                               last_entry_index=positions[last['open_time_ms']],
                               last_entry_open_utc=w.m.utc(last['open_time_ms']),
                               average_entry_price=float(gross_cost/D(e['quantity'])),
                               exit_index=t, exit_bar_open_utc=w.m.utc(e['open_time_ms']),
                               exit_price=float(e['price']), quantity_btc=float(e['quantity']),
                               total_cost_usdt=float(cost), net_proceeds_usdt=float(net),
                               pnl_net_usdt=float(net-cost), return_on_cost_pct=float(100*(net-cost)/cost),
                               entries_in_position=len(entries), exit_reason=e['reason'],
                               forced_exit=e['reason']=='END_OF_DATASET',
                               intrabar_time_known=e['time_resolution']!='INTRABAR_UNKNOWN'))
            entries = []
    assert not entries and D(native['summary']['final_position_qty']) == 0
    equity = []
    cash, qty = 10000., 0.
    for t, point in enumerate(native['equity']):
        for row in by_bar[t]:
            cash, qty = float(row['cash_after']), float(row['position_after'])
        values = native['indicators'][t]['values']
        equity.append([t, cash, qty, float(point['equity']), None, t >= 240,
                       int(values['daily_fills']) >= source['parameters']['max_daily_fills']])
    natural = [t for t in trades if not t['forced_exit']]
    wins = [t for t in natural if t['pnl_net_usdt'] > 0]
    ambiguous = [e for e in native['events'] if e.get('reason') in
                 ('STOP_AND_TARGET_STOP_FIRST', 'ADVERSE_STOP_ON_ENTRY_BAR') and e['kind']=='fill']
    s = native['summary']
    summary = dict(strategy_id=6, closed_trades_all=len(trades), natural_closed_trades=len(natural),
                   winning_natural_trades=len(wins), losing_natural_trades=sum(t['pnl_net_usdt']<0 for t in natural),
                   final_equity_usdt=float(s['final_equity']), net_return_pct=float(s['return_pct']),
                   max_drawdown_pct=-float(s['max_drawdown_pct']), total_fees_usdt=float(s['total_fees']),
                   ambiguous_bars=len(ambiguous), selected_latest_profitable_trade=wins[-1] if wins else None,
                   last_open_position_liquidated_for_accounting=any(t['forced_exit'] for t in trades),
                   initial_cash_usdt=10000.)
    series = {key: [float(p['values'][key]) if p['values'][key] is not None else None
                    for p in native['indicators']] for key in native['indicators'][0]['values']}
    result = dict(summary=summary, orders=orders, trades=trades, equity=equity,
                  equity_columns=['bar_index','cash_usdt','btc_qty','equity_mark_to_close_usdt',
                                  'trailing_stop_next_bar','warmup_complete','daily_buys_blocked'],
                  ambiguities=ambiguous, strategy='Greedy strategy', input_file=INPUT,
                  input_sha256=hashlib.sha256((R/INPUT).read_bytes()).hexdigest(),
                  warmup_bars=240, trading_starts_at_local_index=240,
                  index_alignment='índices locais, zero-based, do arquivo de entrada',
                  specific_parameters=source['parameters'], execution_policy=source['policy'],
                  selection_rule=w.RULE, source_session=source['url'], source_run_id=source['id'],
                  native_result=native)
    return source, kl, result, series


def chart(kl, result, series):
    import matplotlib.pyplot as plt
    from matplotlib.patches import Rectangle

    fig, (ax, count, vol) = plt.subplots(3, 1, figsize=(16, 9), sharex=True,
                                        gridspec_kw={'height_ratios':[4,1,1]}, layout='constrained')
    for i, row in enumerate(kl):
        o,h,l,c = map(float, row[1:5])
        color = '#128773' if c >= o else '#c04b59'
        ax.vlines(i,l,h,color=color,lw=.6)
        ax.add_patch(Rectangle((i-.3,min(o,c)),.6,max(abs(c-o),.01),color=color,lw=.3))
    for key, label in [('average_entry','Preço médio'),('protective_stop','Stop'),('take_profit','Alvo')]:
        ax.plot(series[key], label=label, lw=1.3)
    for side, color, marker, label in [('buy','#007a69','^','Compras (10)'),('sell','#a82b4b','v','Venda por alvo')]:
        fills = [o for o in result['orders'] if o['status']=='filled' and o['side']==side]
        ax.scatter([o['bar_index'] for o in fills],[o['execution_price'] for o in fills],
                   color=color,marker=marker,s=55,label=label,zorder=8)
    count.step(range(len(kl)),series['entry_count'],where='post',label='Entradas na posição')
    count.step(range(len(kl)),series['daily_fills'],where='post',label='Execuções no dia',alpha=.65)
    vol.bar(range(len(kl)),[float(row[5]) for row in kl],color='#8397b0',width=.8)
    for axis in (ax,count,vol):
        axis.axvspan(-.5,239.5,color='#c9d3e1',alpha=.4)
        axis.axvline(239.5,color='#526078',ls='--',lw=1)
        axis.grid(alpha=.18)
    ax.legend(fontsize=8,ncol=5)
    count.legend(fontsize=8,ncol=2)
    ticks=sorted(set([0,60,120,180,240,275,311]))
    vol.set_xticks(ticks,[w.m.utc(kl[i][0])[:16].replace('T','\n') for i in ticks],fontsize=8)
    ax.set_ylabel('BTC/USDT · USDT'); count.set_ylabel('Execuções'); vol.set_ylabel('Volume BTC')
    vol.set_xlabel('Abertura dos candles · UTC · 1h · área sombreada: 240 barras de aquecimento')
    ax.set_xlim(-1,len(kl))
    fig.suptitle('06 · Greedy strategy · sessão reproduzida no CandleLab\n'
                 '10 compras e uma saída por alvo · lucro líquido +363,9434 USDT · retorno +3,64%\n'
                 'Tick 1 USDT · stop 2.000 ticks · alvo 4.000 ticks · taxa 0,10%/lado + slippage 0,05%/lado',
                 fontsize=11,fontweight='bold')
    fig.savefig(R/IMAGE,dpi=145)
    plt.close(fig)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--api-root',type=Path,default=R.parent.parent/'candlelab-api')
    args=parser.parse_args()
    source, kl, result, series = reproduce(args.api_root)
    w.m.dump(CALC,result)
    w.m.dump(PARAMS,dict(strategy='Greedy strategy', strategy_id=source['strategy_id'],
                        parameters=source['parameters'], initial_cash=source['initial_cash'],
                        fee_rate=source['fee_rate'], policy=source['policy'], source_snapshot=SOURCE))
    w.m.dump(EXAMPLE,dict(strategy='Greedy strategy',symbol='BTCUSDT',interval='1h',
                          klines_file=Path(INPUT).name,input_sha256=result['input_sha256'],
                          ohlcv_synthetic=False,execution_simulated=True,selection_rule=w.RULE,
                          parameters=source['parameters'],warmup_bars=240,initial_cash_usdt=10000.,
                          local_bar_indices=list(range(len(kl))),
                          window=dict(start_index=0,end_index_inclusive=len(kl)-1,
                                      visible_segments=[dict(start=0,end_exclusive=len(kl))]),
                          selected_trade=result['summary']['selected_latest_profitable_trade'],
                          summary=result['summary'],indicator_series=series,
                          calculation_file='../'+CALC,image_file='../'+IMAGE,
                          source_session=source['url'],source_run_id=source['id']))
    chart(kl,result,series)
    report=R/'relatorio_23_estrategias_tradingview.md'
    doc=report.read_text()
    start=doc.index('<a id="estrategia-06"></a>'); end=doc.index('<a id="estrategia-07"></a>')
    section=w.update_section(doc[start:end],STEM,kl,result,EXAMPLE,CALC,IMAGE)
    tr=result['summary']['selected_latest_profitable_trade']
    # A pyramid position must show every addition and the weighted average, not just its first fill.
    text=(f"**Exemplo lucrativo reproduzido com os parâmetros da sessão:** posição formada por **{tr['entries_in_position']} compras**, "
          f"da primeira no candle de **{tr['entry_open_utc']}**, a **{tr['entry_price']:.2f} USDT/BTC**, "
          f"até a última no candle de **{tr['last_entry_open_utc']}**. Preço médio das compras, sem taxas: "
          f"**{tr['average_entry_price']:.2f} USDT/BTC**; quantidade acumulada: **{tr['quantity_btc']:.6f} BTC**; "
          f"custo total com taxas de compra: **{tr['total_cost_usdt']:.4f} USDT**. Venda de toda a posição no candle de "
          f"**{tr['exit_bar_open_utc']}**, a **{tr['exit_price']:.2f} USDT/BTC**, por `TAKE_PROFIT`. "
          f"Resultado líquido: **{tr['pnl_net_usdt']:+.4f} USDT ({tr['return_on_cost_pct']:+.2f}% sobre o custo da posição)**. "
          'É a última saída natural lucrativa deste arquivo. O horário identifica o candle da venda; o instante intrabar é desconhecido. '
          'O gráfico marca todas as compras e a venda.\n\n')
    section=re.sub(r'\*\*Exemplo lucrativo recalculado.*?\n\n',lambda _:text,section,flags=re.S)
    section=section.replace('1 operações encerradas naturalmente, das quais 1 com lucro e 0 com perda.',
                            '1 operação encerrada naturalmente, com lucro e nenhuma perda.')
    provenance=(f"Intervalos, parâmetros e execuções reproduzidos em **13/12/2026** conforme o [processamento da sessão Greedy]({source['url']}) "
                f"(`{source['id']}`). O resumo e os 100 eventos do recálculo coincidem com o "
                f"[snapshot da sessão]({SOURCE}).\n\n")
    section=section.replace('[Importar candles',provenance+'[Importar candles',1)
    doc=doc[:start]+section+doc[end:]
    doc=re.sub(r'^(\| 06 \| .*? \| .*? \| )[^|]+\|[^|]+\|$',
               lambda match:match[1]+f"{w.date(kl[tr['exit_index']][0])} | {tr['pnl_net_usdt']:+.4f} |",doc,flags=re.M)
    report.write_text(doc)
    rows=json.loads((R/'calculos/resumo_exemplos_warmup_240.json').read_text())
    rows[5]=dict(input_file=INPUT,example_file=EXAMPLE,calculation_file=CALC,**result['summary'])
    w.m.dump('calculos/resumo_exemplos_warmup_240.json',rows)
    manifest_path=R/'manifest.json'
    manifest=json.loads(manifest_path.read_text())
    existing={a['path'] for a in manifest['artifacts']}
    for path in [SOURCE,PARAMS,'scripts/atualizar_greedy_sessao.py']:
        if path not in existing:
            manifest['artifacts'].append(dict(path=path))
    manifest['example_revisions']={'06':dict(date='2026-12-13',source_session_id=source['session_id'],source_run_id=source['id'])}
    manifest_path.write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
    w.refresh_integrity(rows)
    print('OK: 312 candles; resumo e 100 eventos idênticos à sessão; +363.9434 USDT; +3.64%.')


if __name__=='__main__':
    main()
