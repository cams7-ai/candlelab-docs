#!/usr/bin/env python3
"""Reproduz offline o exemplo 06 no motor da sessão, sem alterar o histórico.

Use as dependências do candlelab-api (irmão deste repositório) e as bibliotecas
de requirements.txt deste relatório. Dados e snapshot da sessão já estão no pacote.
Execute novamente após atualizar o relatório para renovar também sua integridade.
"""
import argparse
from datetime import date
import json
from pathlib import Path
import re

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
    from reproduzir_sessao import reproduce as reproduce_session

    return reproduce_session(api_root, SOURCE, INPUT, 6, 'Greedy strategy')

def chart(kl, result, series, source):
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
    for side, color, marker, label in [('buy','#007a69','^','Compras'),('sell','#a82b4b','v','Vendas')]:
        fills = [o for o in result['orders'] if o['status']=='filled' and o['side']==side]
        ax.scatter([o['bar_index'] for o in fills],[o['execution_price'] for o in fills],
                   color=color,marker=marker,s=55,label=f'{label} ({len(fills)})',zorder=8)
    count.step(range(len(kl)),series['entry_count'],where='post',label='Entradas na posição')
    count.step(range(len(kl)),series['daily_fills'],where='post',label='Execuções no dia',alpha=.65)
    vol.bar(range(len(kl)),[float(row[5]) for row in kl],color='#8397b0',width=.8)
    warmup = result['warmup_bars']
    for axis in (ax,count,vol):
        axis.axvspan(-.5,warmup-.5,color='#c9d3e1',alpha=.4)
        axis.axvline(warmup-.5,color='#526078',ls='--',lw=1)
        axis.grid(alpha=.18)
    ax.legend(fontsize=8,ncol=5)
    count.legend(fontsize=8,ncol=2)
    ticks=sorted(set(list(range(0,warmup,60))+[warmup,(warmup+len(kl)-1)//2,len(kl)-1]))
    vol.set_xticks(ticks,[w.m.utc(kl[i][0])[:16].replace('T','\n') for i in ticks],fontsize=8)
    ax.set_ylabel('BTC/USDT · USDT'); count.set_ylabel('Execuções'); vol.set_ylabel('Volume BTC')
    vol.set_xlabel(f'Abertura dos candles · UTC · 1h · área sombreada: {warmup} barras de aquecimento')
    ax.set_xlim(-1,len(kl))
    native = result['native_result']['summary']
    params = source['parameters']
    sell_label = 'venda' if native['sell_fills'] == 1 else 'vendas'
    fig.suptitle('06 · Greedy strategy · sessão reproduzida no CandleLab\n'
                 f"{native['buy_fills']} compras e {native['sell_fills']} {sell_label} · lucro realizado {float(native['realized_pnl']):+.4f} USDT · retorno {float(native['return_pct']):+.2f}%\n"
                 f"Tick {params['tick']} USDT · stop {params['stop_ticks']} ticks · alvo {params['target_ticks']} ticks · taxa {float(source['fee_rate'])*100:.2f}%/lado + slippage {float(source['policy']['slippage'])*100:.2f}%/lado",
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
                          parameters=source['parameters'],warmup_bars=result['warmup_bars'],initial_cash_usdt=float(source['initial_cash']),
                          local_bar_indices=list(range(len(kl))),
                          window=dict(start_index=0,end_index_inclusive=len(kl)-1,
                                      visible_segments=[dict(start=0,end_exclusive=len(kl))]),
                          selected_trade=result['summary']['selected_latest_profitable_trade'],
                          summary=result['summary'],indicator_series=series,
                          calculation_file='../'+CALC,image_file='../'+IMAGE,
                          source_session=source['url'],source_run_id=source['id']))
    chart(kl,result,series,source)
    report=R/'relatorio_23_estrategias_tradingview.md'
    doc=report.read_text()
    start=doc.index('<a id="estrategia-06"></a>'); end=doc.index('<a id="estrategia-07"></a>')
    section=w.update_section(doc[start:end],STEM,kl,result,EXAMPLE,CALC,IMAGE)
    params = source['parameters']
    table = '| Parâmetro | Valor utilizado |\n|---|---|\n'
    table += ''.join(f'| {key} | `{value}` |\n' for key, value in params.items())
    table += (f"| Taxa por lado | `{source['fee_rate']}` |\n"
              f"| Passo de quantidade (BTC; política do motor) | `{source['policy']['quantity_step']}` |\n"
              '| Saídas protetivas após o limite diário | Permitidas |\n\n')
    section = re.sub(r'(?<=### Parâmetros usados\n\n).*?(?=\*\*Cálculo do exemplo:)', lambda _: table, section, flags=re.S)
    tick = float(params['tick'])
    fee_pct = f"{float(source['fee_rate'])*100:.2f}".replace('.', ',')
    slip_pct = f"{float(source['policy']['slippage'])*100:.2f}".replace('.', ',')
    execution = (f"**Execução e adaptações:** alvo de {params['target_ticks']} ticks ({int(params['target_ticks'])*tick:g} USDT/BTC) "
                 f"e stop de {params['stop_ticks']} ticks ({int(params['stop_ticks'])*tick:g} USDT/BTC), relativos ao preço médio das compras sem taxas. "
                 f"Até {params['max_entries']} entradas por posição; limite diário de {params['max_daily_fills']} preenchimentos bloqueia novas compras, "
                 f"mantendo saídas permitidas. Cada compra usa até {params['entry_budget_pct']}% do caixa inicial, limitada ao caixa disponível. "
                 f"Taxa de {fee_pct}% e slippage de {slip_pct}% por lado; passo de quantidade de {source['policy']['quantity_step']} BTC. "
                 f"Política final `{params['end_policy']}`; posição final de {source['summary']['final_position_qty']} BTC.")
    section = re.sub(r'\*\*Execução e adaptações:\*\*[^\n]*', lambda _: execution, section)
    tr=result['summary']['selected_latest_profitable_trade']
    # A pyramid position must show every addition and the weighted average, not just its first fill.
    text=(f"**Exemplo lucrativo reproduzido com os parâmetros da sessão:** posição formada por **{tr['entries_in_position']} compras**, "
          f"da primeira no candle de **{tr['entry_open_utc']}**, a **{tr['entry_price']:.2f} USDT/BTC**, "
          f"até a última no candle de **{tr['last_entry_open_utc']}**. Preço médio das compras, sem taxas: "
          f"**{tr['average_entry_price']:.2f} USDT/BTC**; quantidade acumulada: **{tr['quantity_btc']:.6f} BTC**; "
          f"custo total com taxas de compra: **{tr['total_cost_usdt']:.4f} USDT**. Venda de toda a posição no candle de "
          f"**{tr['exit_bar_open_utc']}**, a **{tr['exit_price']:.2f} USDT/BTC**, por `{tr['exit_reason']}`. "
          f"Resultado líquido: **{tr['pnl_net_usdt']:+.4f} USDT ({tr['return_on_cost_pct']:+.2f}% sobre o custo da posição)**. "
          'É a última saída natural lucrativa deste arquivo. O horário identifica o candle da venda; o instante intrabar é desconhecido. '
          'O gráfico marca todas as compras e a venda.\n\n')
    section=re.sub(r'\*\*Exemplo lucrativo recalculado.*?\n\n',lambda _:text,section,flags=re.S)
    section=section.replace('1 operações encerradas naturalmente, das quais 1 com lucro e 0 com perda.',
                            '1 operação encerrada naturalmente, com lucro e nenhuma perda.')
    revision_date = date.fromisoformat(source['verified_on']).strftime('%d/%m/%Y')
    provenance=(f"Intervalos, parâmetros e execuções reproduzidos em **{revision_date}** conforme o [processamento da sessão Greedy]({source['url']}) "
                f"(`{source['id']}`). O resumo e os {len(source['events'])} eventos do recálculo coincidem com o "
                f"[snapshot da sessão]({SOURCE}). As séries de patrimônio, preço médio, proteções e contagens "
                f"coincidem nas {len(kl)} observações.\n\n")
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
    for path in [SOURCE,PARAMS,'scripts/atualizar_greedy_sessao.py','scripts/reproduzir_sessao.py']:
        if path not in existing:
            manifest['artifacts'].append(dict(path=path))
    manifest.setdefault('example_revisions', {})['06']=dict(date=source['verified_on'],source_session_id=source['session_id'],source_run_id=source['id'])
    manifest_path.write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
    w.refresh_integrity(rows)
    summary = result['summary']
    print(f"OK: {len(kl)} candles; resumo e {len(source['events'])} eventos idênticos à sessão; "
          f"patrimônio {summary['final_equity_usdt']:.4f} USDT; retorno {summary['net_return_pct']:+.2f}%.")


if __name__=='__main__':
    main()
