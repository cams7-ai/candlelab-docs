#!/usr/bin/env python3
from pathlib import Path
import csv,gzip,hashlib,json,math,re
import numpy as np
R=Path(__file__).resolve().parents[1]
def load(path):
 p=R/path
 with (gzip.open(p,'rt',encoding='utf-8') if p.suffix=='.gz' else p.open(encoding='utf-8')) as f:return json.load(f)
def arrays(a,b):assert np.allclose(np.array(a,dtype=float),np.array(b,dtype=float),equal_nan=True,rtol=1e-10,atol=1e-8)
kl=load('data/BTCUSDT-1h-calculo.json.gz');full=load('data/BTCUSDT-1h-historico-klines.json.gz');window=load('data/BTCUSDT-1h-janela-recente-klines.json')
assert len(kl)==4000 and len(full)==81149 and len(window)==240
assert kl==full[-4000:] and window==kl[-240:]
assert all(len(row)==12 and isinstance(row[0],int) and row[0]<10**14 for row in full)
assert all(full[j+1][0]>full[j][0] for j in range(len(full)-1))
assert all(kl[j+1][0]-kl[j][0]==3600000 for j in range(len(kl)-1))
for row in full:assert float(row[2])>=max(float(row[1]),float(row[4])) and float(row[3])<=min(float(row[1]),float(row[4])) and float(row[5])>=0
meta=load('fontes/origem_btc_historico.json');assert all(row[6]<meta['server_time_ms'] for row in full)
extra=load('fontes/origem_dados_complementares.json')
for m in meta['monthly_archives']+extra['archives']+load('fontes/origem_revisao.json')['archives']:
 p=R/'fontes/arquivos'/Path(m['file']).name;digest=hashlib.sha256(p.read_bytes()).hexdigest();assert digest==m['sha256'];assert p.with_suffix('.zip.CHECKSUM').read_text().split()[0]==digest
cat=load('calculos/catalogo_indicadores.json');assert len(cat)==127 and [s['id'] for s in cat]==list(range(1,128))
missing=[]
for q in cat:
 i=q['id'];example=load(q['example_json']);params=load(q['parameters_json']);complete=load(example['complete_calculation_file'].removeprefix('../'));n=len(kl)
 assert example['data_synthetic'] is False and example['profitability'] is None
 assert len(complete['bar_indices'])==n and complete['bar_indices']==list(range(n));assert complete['open_time_ms']==[k[0] for k in kl]
 assert all(len(v)==n for v in complete['series'].values());assert complete['status']==q['status']==params['status']
 indices=example['global_indices_in_calculation'];local=example['klines_local_start_index'];assert len(indices)==240-local
 assert [kl[j] for j in indices]==window[local:]
 for key,values in example['series'].items():arrays(values,[complete['series'][key][j] for j in indices])
 if q['status']=='fonte_analistas_ausente':assert not complete['series'] and complete['details']['reason'];missing.append(i)
 for e in complete['events']:
  if 'pivot_index' in e:
   assert e['confirmation_index']>e['pivot_index']
   if i in [77,125]:
    right=3 if i==77 else 2;j=e['pivot_index'];assert e['confirmation_index']==j+right
    price=float(kl[j][2 if e['type']=='high' else 3]);assert e['price']==price
 assert (R/q['image']).is_file() and (R/f'images/originais_pdf/indicador_{i:03d}.png').is_file()
 for p in [R/q['example_json'],R/q['parameters_json']]:json.loads(p.read_text(),parse_constant=lambda x:(_ for _ in ()).throw(ValueError(x)))
assert missing==[83]
for name in ['relatorio_127_indicadores_tradingview.md','README.md','metodologia_calculos.md']:
 text=(R/name).read_text()
 for target in re.findall(r'\]\(([^)]+)\)',text):
  if target.startswith(('http://','https://','#')):continue
  assert (R/target).is_file(),(name,target)
main=(R/'relatorio_127_indicadores_tradingview.md').read_text();assert len(re.findall(r'^## \d{3} — ',main,re.M))==127
# Direct independent checks of several core calculations.
price=np.array([float(k[4]) for k in kl]);vol=np.array([float(k[5]) for k in kl])
def ind(i):
 item=cat[i-1];e=load(item['example_json']);return load(e['complete_calculation_file'].removeprefix('../'))
arrays(list(ind(102)['series'].values())[0][-1:],[price[-20:].mean()])
arrays(list(ind(87)['series'].values())[0][-1:],[100*(price[-1]/price[-11]-1)])
arrays(list(ind(1)['series'].values())[0][-1:],[sum(float(k[7]) for k in kl[-24:])])
eth=load('data/ETHUSDT-1h-comparacao.json.gz');assert [x[0] for x in eth]==[x[0] for x in kl];ep=np.array([float(x[4]) for x in eth]);br=100*(price[1:]/price[:-1]-1);er=100*(ep[1:]/ep[:-1]-1)
arrays(list(ind(33)['series'].values())[0][-1:],[np.corrcoef(br[-30:],er[-30:])[0,1]])
# Intrabar classifications: separate Up/Down doji rule and carried Delta sign.
minutes=load('data/BTCUSDT-1m-intrabarras.json.gz');byhour={};lastclose=None;sign=1
for k in minutes:
 t,oo,cc,vv=k[0],float(k[1]),float(k[4]),float(k[5]);up=cc>oo or (cc==oo and (lastclose is None or cc>=lastclose))
 if cc>oo:sign=1
 elif cc<oo:sign=-1
 elif lastclose is not None and cc>lastclose:sign=1
 elif lastclose is not None and cc<lastclose:sign=-1
 hour=t//3600000*3600000;byhour.setdefault(hour,[]).append((vv if up else 0.,0. if up else vv,vv*sign));lastclose=cc
updown=ind(116)['series'];up,down=list(updown.values());delta=ind(120);cvd=ind(34);day=None;running=0.;hours=0
for j,k in enumerate(kl):
 if k[0] not in byhour:continue
 p=byhour[k[0]];assert len(p)==60;us=sum(x[0] for x in p);ds=sum(x[1] for x in p);path=np.r_[0.,np.cumsum([x[2] for x in p])]
 arrays([up[j],down[j]],[us,-ds]);assert abs(us+ds-vol[j])<1e-4
 arrays([delta['details']['ohlc'][z][j] for z in ['open','high','low','close']],[0.,path.max(),path.min(),path[-1]])
 newday=k[0]//86400000
 if newday!=day:running=0.;day=newday
 arrays([cvd['details']['ohlc'][z][j] for z in ['open','high','low','close']],[running,running+path.max(),running+path.min(),running+path[-1]]);running+=path[-1];hours+=1
assert hours>=240
# Exact preservation of arithmetic examples and definitions from reference source.
rows=[dict(zip(['name','family','source','definition','example','caution','data'],l.split('|'))) for l in (R/'fontes/indicadores_base.txt').read_text().splitlines()]
normalize=lambda t:re.sub(r'\s+','',t).casefold()
for row in rows:
 assert normalize(row['definition']) in normalize(main)
 assert normalize(row['example']) in normalize(main)
if (R/'SHA256SUMS').exists():
 for line in (R/'SHA256SUMS').read_text().splitlines():
  h,path=line.split('  ',1);assert hashlib.sha256((R/path).read_bytes()).hexdigest()==h,path
print('OK: 127 fichas,254 imagens, parâmetros, JSONs, séries, vínculos e definições preservadas.')
print('OK: 81.149 candles reais;4.000 barras contínuas de cálculo;240 barras recentes; origens SHA-256 verificadas.')
print(f'OK: volume financeiro, SMA, ROC, correlação BTC/ETH e{hours} horas de agregação intrabar/CVD conferidos.')
print('OK: uma ausência de consenso de analistas declarada; nenhuma rentabilidade inventada; confirmação temporal de pivôs validada.')
