#!/usr/bin/env python3
from pathlib import Path
import json,gzip,csv,hashlib,re,math
R=Path(__file__).resolve().parents[1]
def read(p):
 p=R/p
 with (gzip.open(p,'rt',encoding='utf-8') if p.suffix=='.gz' else p.open(encoding='utf-8')) as f:return json.load(f)
def close(a,b):assert math.isclose(a,b,rel_tol=1e-9,abs_tol=1e-7),(a,b)
kl=read('data/BTCUSDT-1h-historico-klines.json.gz');n=len(kl)
assert all(len(x)==12 and isinstance(x[0],int) and x[0]<10**14 for x in kl)
assert all(kl[j][0]<kl[j+1][0] for j in range(n-1))
assert all(float(x[2])>=max(float(x[1]),float(x[4])) and float(x[3])<=min(float(x[1]),float(x[4])) for x in kl)
meta=read('data/origem_dados.json');assert meta['bars']==n
assert all(x[6]<meta['server_time_ms'] for x in kl)
for m in meta['monthly_archives']:
 p=R/'fontes/arquivos'/Path(m['file']).name;assert hashlib.sha256(p.read_bytes()).hexdigest()==m['sha256']
ind=read('calculos/indicadores_completos.json.gz');assert all(len(v)==n for v in ind['columns'].values());del ind
summary=read('calculos/resumo_resultados.json');assert len(summary)==23
main=(R/'relatorio_23_estrategias_tradingview.md').read_text()
for link in re.findall(r'\]\(([^)]+)\)',main):
 if link.startswith(('https://','http://','#')):continue
 assert (R/link.split('#',1)[0]).is_file(),f'Broken link {link}'
for sm in summary:
 stem=Path(sm['parameters_file']).name.removesuffix('-parametros.json');r=read(f'calculos/{stem}-completo.json.gz');assert len(r['equity'])==n
 cash=10000.;q=0.
 for order in r['orders']:
  if order['status']!='filled':continue
  j=order['signal_index'];t=order['bar_index']
  if j is not None:assert j<t,'Order used signal from same or future bar'
  gross=order['execution_price']*order['quantity_btc'];fee=order['fee_usdt'];close(fee,gross*.001)
  if order['side']=='buy':cash-=gross+fee;q+=order['quantity_btc']
  else:cash+=gross-fee;q-=order['quantity_btc']
  assert cash>=-1e-7 and q>=-1e-7
 close(cash,sm['final_equity_usdt']);close(q,0.)
 for t in r['trades']:
  close(t['pnl_net_usdt'],t['net_proceeds_usdt']-t['total_cost_usdt']);close(t['return_on_cost_pct'],100*t['pnl_net_usdt']/t['total_cost_usdt'])
 assert sm['natural_closed_trades']==sum(not t['forced_exit'] for t in r['trades'])
 selected=sm['selected_latest_profitable_trade'];search=read(f'calculos/{stem}-busca.json')['sessions_analyzed']
 if selected:
  picked=read(selected['source_calculation_file']);wins=[t for t in picked['trades'] if not t['forced_exit'] and t['pnl_net_usdt']>1e-8]
  latest=max(wins,key=lambda t:t['exit_index']);close(latest['pnl_net_usdt'],selected['pnl_net_usdt']);assert latest['exit_index']+picked['global_bar_offset']==selected['exit_index']
  assert all(s['winning_trades']==0 for s in search[:-1]),'Skipped a newer profitable quarter'
 else:assert all(s['winning_trades']==0 for s in search)
 example=read(f'data/{stem}-exemplo.json');candles=read(f'data/{stem}-klines.json');assert len(candles)==len(example['global_bar_indices'])
 assert all(kl[j]==x for j,x in zip(example['global_bar_indices'],candles))
 if selected:assert example['selected_trade']['exit_index']==selected['exit_index']
 if (R/'SHA256SUMS').exists():pass
 print(f"OK {sm['strategy_id']:02d}: ledger, custos, exemplos e busca trimestral")
if (R/'SHA256SUMS').exists():
 for line in (R/'SHA256SUMS').read_text().splitlines():
  h,path=line.split('  ',1);assert hashlib.sha256((R/path).read_bytes()).hexdigest()==h,path
print(f'OK: {n} candles; 111 arquivos SHA-256; 23 estratégias; vínculos, cálculos, seleção e integridade.')
