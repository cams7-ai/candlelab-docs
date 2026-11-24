#!/usr/bin/env python3
"""Verificações de causalidade e execução; não afirmam paridade com TradingView."""
from pathlib import Path
import importlib.util,numpy as np,gzip,json
spec=importlib.util.spec_from_file_location('motor',Path(__file__).with_name('gerar_relatorio.py'));m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
n=250;ts=np.arange(n,dtype='int64')*3600000+1704067200000
a=np.column_stack([np.full(n,100.),np.full(n,101.),np.full(n,99.),np.full(n,100.),np.full(n,100.)])
a[244:,:4]+=10
z={'atr14':np.full(n,1.)}
b=np.zeros(n,bool);s=b.copy();b[240]=True;s[243]=True;na=np.full(n,np.nan);original=m.strategy
m.strategy=lambda *args:(b,s,na,na,'market')
r=m.simulate(22,a,z,ts);t=r['trades'][0]
assert t['entry_index']==241 and t['exit_index']==244,'Execution must follow signal'
assert abs(t['entry_price']-100.05)<1e-10 and abs(t['exit_price']-109.945)<1e-10
assert abs(t['pnl_net_usdt']-(t['net_proceeds_usdt']-t['total_cost_usdt']))<1e-8
assert t['entry_signal_index']<t['entry_index'];assert t['exit_signal_index']<t['exit_index']
# Future price changes cannot change a trade already closed.
a2=a.copy();a2[246:,:4]*=2
r2=m.simulate(22,a2,z,ts);assert r2['trades'][0]==t
# Both entry stops touched while flat -> do not pick the favorable route.
a3=np.column_stack([np.full(n,100.),np.full(n,101.),np.full(n,99.),np.full(n,100.),np.full(n,100.)]);a3[241,1]=106;a3[241,2]=94
bs=np.zeros(n,bool);ss=bs.copy();bs[240]=ss[240]=True
m.strategy=lambda *args:(bs,ss,np.full(n,105.),np.full(n,95.),'stop')
r3=m.simulate(4,a3,z,ts)
assert not r3['trades'] and any(x['status']=='skipped' for x in r3['orders'])
# A pre-known buy stop cannot be filled below the opening gap.
ss[:]=False;a3[241,:4]=[110,111,109,110]
r4=m.simulate(4,a3,z,ts);assert abs(r4['trades'][0]['entry_price']-110*1.0005)<1e-9
# Newly installed favorable target is not fabricated on the entry candle.
m.strategy=lambda *args:(b,np.zeros(n,bool),na,na,'market')
a4=np.column_stack([np.full(n,100.),np.full(n,101.),np.full(n,99.),np.full(n,100.),np.full(n,100.)]);a4[241,2]=99.0
r5=m.simulate(6,a4,z,ts)
assert r5['trades'][0]['exit_reason']=='stop_barra_entrada' and r5['trades'][0]['pnl_net_usdt']<0
m.strategy=original
# Prefix invariance of indicator values, including pivot confirmation.
R=Path(__file__).resolve().parents[1]
with gzip.open(R/'data/BTCUSDT-1h-historico-klines.json.gz','rt') as f:kl=json.load(f)
a=np.array([[float(row[k]) for k in [1,2,3,4,5]] for row in kl[:1000]])
full=m.indicators(a);prefix=m.indicators(a[:700])
for key in full:assert np.allclose(full[key][:700],prefix[key],equal_nan=True),f'Look-ahead in {key}'
print('OK: sinal -> próxima abertura; custos/PnL; invariância a preços futuros; stops ambíguos; gap; stop adverso na entrada; indicadores/pivôs causais.')
