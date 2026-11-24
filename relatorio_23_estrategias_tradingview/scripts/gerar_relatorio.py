#!/usr/bin/env python3
"""Reprodução offline: dados verificados -> indicadores causais -> Spot -> relatórios.
Não usa candles artificiais, ajuste automático de parâmetros ou entradas retroativas.
"""
from pathlib import Path
import csv,gzip,hashlib,json,math,re,unicodedata,zipfile,io,sys
from datetime import datetime,timezone
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
R=Path(__file__).resolve().parents[1]
FEE=.001; SLIP=.0005; ALLOCATION=.95; INITIAL=10000.; TICK=.01; STEP=.00001; MIN_NOTIONAL=5.; WARMUP=240

def dump(p,obj):
 p=R/p;p.parent.mkdir(parents=True,exist_ok=True)
 data=json.dumps(obj,ensure_ascii=False,allow_nan=False,separators=(',',':')).encode()
 if p.suffix=='.gz':
  with gzip.GzipFile(filename=str(p),mode='wb',mtime=0) as f:f.write(data)
 else:p.write_bytes(data)
def clean(v):
 if isinstance(v,(np.integer,)):return int(v)
 if isinstance(v,(np.floating,float)):return float(v) if np.isfinite(v) else None
 if isinstance(v,(np.bool_,)):return bool(v)
 if isinstance(v,np.ndarray):return [clean(x) for x in v]
 if isinstance(v,dict):return {k:clean(x) for k,x in v.items()}
 if isinstance(v,(list,tuple)):return [clean(x) for x in v]
 return v
def utc(t):return datetime.fromtimestamp(int(t)/1000,timezone.utc).isoformat().replace('+00:00','Z')
def slug(s):return re.sub('[^a-z0-9]+','-',unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().lower()).strip('-')
def csvwrite(p,rows):
 if not rows:return
 p=R/p;p.parent.mkdir(parents=True,exist_ok=True)
 opener=gzip.open if p.suffix=='.gz' else open
 with opener(p,'wt',encoding='utf-8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(dict.fromkeys(key for row in rows for key in row)));w.writeheader();w.writerows(rows)

def load_data():
 meta=json.loads((R/'fontes/origem_historico.json').read_text());kl=[]
 for m in meta['monthly_archives']:
  p=R/'fontes/arquivos'/Path(m['file']).name
  assert hashlib.sha256(p.read_bytes()).hexdigest()==m['sha256']
  with zipfile.ZipFile(p) as z:rows=csv.reader(io.StringIO(z.read(z.namelist()[0]).decode()))
  for row in rows:
   if len(row)!=12:raise ValueError('Not Binance 12 fields')
   if int(row[0])>10**14:row[0]=int(row[0])//1000;row[6]=int(row[6])//1000
   else:row[0]=int(row[0]);row[6]=int(row[6])
   row[8]=int(row[8]);kl.append(row)
 kl+=json.loads((R/'fontes/ultimo_mes_api.json').read_text())
 bytime={int(k[0]):k for k in kl};assert len(bytime)==len(kl),'Duplicate candles'
 kl=sorted(kl,key=lambda k:k[0]);arr=np.asarray([[float(k[v]) for v in [1,2,3,4,5]] for k in kl]);ts=np.array([k[0] for k in kl],dtype='int64')
 assert np.all(arr[:,1]>=np.maximum(arr[:,0],arr[:,3]));assert np.all(arr[:,2]<=np.minimum(arr[:,0],arr[:,3]));assert np.all(arr[:,4]>=0)
 gaps=[{'after':utc(ts[j]),'before':utc(ts[j+1]),'missing_hours':int((ts[j+1]-ts[j])/3600000-1)} for j in np.flatnonzero(np.diff(ts)!=3600000)]
 assert all(k[6]<meta['server_time_ms'] for k in kl),'Open candle'
 dump('data/BTCUSDT-1h-historico-klines.json.gz',kl)
 meta.update({'bars':len(kl),'first_open_utc':utc(ts[0]),'last_close_utc':utc(kl[-1][6]),'timestamp_output_unit':'milliseconds','ohlcv_synthetic':False,'gaps':gaps,'gap_policy':'Sem preenchimento artificial; cancelar ordens, liquidar exposição no primeiro preço posterior e reiniciar aquecimento de 240 barras; barras são observações, não horas garantidas junto à lacuna.'})
 dump('data/origem_dados.json',meta)
 return kl,arr,ts,meta

S=lambda a:pd.Series(a)
def roll(a,p,how='mean'):return getattr(S(a).rolling(p),how)().to_numpy()
def sma(a,p):return roll(a,p)
def ema(a,p):return S(a).ewm(span=p,adjust=False).mean().to_numpy()
def shift(a,p=1):return S(a).shift(p).to_numpy()
def rma(a,p):
 a=np.asarray(a,float);b=np.full(len(a),np.nan)
 valid=np.flatnonzero(S(a).rolling(p).count().to_numpy()==p)
 if not len(valid):return b
 j=valid[0];b[j]=a[j-p+1:j+1].mean()
 for t in range(j+1,len(a)):b[t]=(b[t-1]*(p-1)+a[t])/p
 return b
def over(a,b):
 b=np.broadcast_to(b,np.shape(a));return (a>b)&(shift(a)<=shift(b))
def under(a,b):
 b=np.broadcast_to(b,np.shape(a));return (a<b)&(shift(a)>=shift(b))
def divide(a,b):return np.divide(a,b,out=np.full_like(np.asarray(a,float),np.nan),where=np.asarray(b)!=0)
def wma(a,p):return S(a).rolling(p).apply(lambda x:np.dot(x,np.arange(1,p+1))/(p*(p+1)/2),raw=True).to_numpy()

def indicators(a):
 o,h,l,c,v=a.T;n=len(c);z={}
 z['prev_close']=pc=shift(c);pc[0]=c[0]
 z['change']=d=c-shift(c);z['true_range']=tr=np.maximum.reduce([h-l,abs(h-pc),abs(l-pc)])
 for p in [10,14]:z[f'atr{p}']=rma(tr,p)
 z['avg_gain14']=g=rma(np.maximum(d,0),14);z['avg_loss14']=loss=rma(np.maximum(-d,0),14)
 z['rsi14']=rsi=np.where(loss==0,np.where(g==0,50,100),100-100/(1+divide(g,loss)))
 for p in [9,18,20]:z[f'sma{p}']=sma(c,p)
 for p in [12,20,26]:z[f'ema{p}']=ema(c,p)
 z['bb_std20']=std=S(c).rolling(20).std(ddof=0).to_numpy();z['bb_upper']=z['sma20']+2*std;z['bb_lower']=z['sma20']-2*std
 z['kc_upper']=z['ema20']+1.5*z['atr10'];z['kc_lower']=z['ema20']-1.5*z['atr10']
 z['macd']=z['ema12']-z['ema26'];z['macd_signal']=ema(z['macd'],9);z['macd_hist']=z['macd']-z['macd_signal']
 z['momentum12']=c-shift(c,12);z['acceleration']=z['momentum12']-shift(z['momentum12'])
 z['hh14']=hh=roll(h,14,'max');z['ll14']=ll=roll(l,14,'min');z['stoch_raw']=100*divide(c-ll,hh-ll);z['stoch_k']=sma(z['stoch_raw'],3);z['stoch_d']=sma(z['stoch_k'],3)
 for p in [5,20]:z[f'hh{p}']=roll(h,p,'max');z[f'll{p}']=roll(l,p,'min')
 z['volty_range']=.75*sma(tr,5);z['volty_upper']=c+z['volty_range'];z['volty_lower']=c-z['volty_range']
 up=h-shift(h);dn=shift(l)-l;z['plus_dm']=pdm=np.where((up>dn)&(up>0),up,0.);z['minus_dm']=mdm=np.where((dn>up)&(dn>0),dn,0.)
 z['plus_di']=pdi=100*divide(rma(pdm,14),z['atr14']);z['minus_di']=mdi=100*divide(rma(mdm,14),z['atr14']);z['dx']=dx=100*divide(abs(pdi-mdi),pdi+mdi);z['adx14']=rma(dx,14)
 ups=np.zeros(n);downs=np.zeros(n)
 for t in range(1,n):ups[t]=ups[t-1]+1 if c[t]>c[t-1] else 0;downs[t]=downs[t-1]+1 if c[t]<c[t-1] else 0
 z['up_count']=ups;z['down_count']=downs
 # Confirmed 4/2 pivots aligned to confirmation time, never earlier.
 tops=np.full(n,np.nan);bots=tops.copy()
 for t in range(6,n):
  j=t-2
  if h[j]==np.max(h[j-4:t+1]):tops[t]=h[j]
  if l[j]==np.min(l[j-4:t+1]):bots[t]=l[j]
 z['pivot_high_confirmed']=tops;z['pivot_low_confirmed']=bots
 z['pivot_buy_stop']=S(tops).ffill().to_numpy()+TICK;z['pivot_sell_stop']=S(bots).ffill().to_numpy()-TICK
 # SAR deterministic bullish seed; initial 240 bars excluded from trading.
 sar=np.zeros(n);bull=True;ep=h[0];af=.02;sar[0]=l[0]
 for t in range(1,n):
  q=sar[t-1]+af*(ep-sar[t-1])
  if bull:
   q=min(q,l[t-1],l[max(0,t-2)])
   if l[t]<q:bull=False;q=ep;ep=l[t];af=.02
   elif h[t]>ep:ep=h[t];af=min(.2,af+.02)
  else:
   q=max(q,h[t-1],h[max(0,t-2)])
   if h[t]>q:bull=True;q=ep;ep=h[t];af=.02
   elif l[t]<ep:ep=l[t];af=min(.2,af+.02)
  sar[t]=q
 z['sar']=sar
 upper=(h+l)/2+3*z['atr10'];lower=(h+l)/2-3*z['atr10'];state=np.full(n,np.nan);st=state.copy()
 for t in range(9,n):
  if t==9:state[t]=-1;st[t]=upper[t];continue
  upper[t]=min(upper[t],upper[t-1]) if c[t-1]<=upper[t-1] else upper[t]
  lower[t]=max(lower[t],lower[t-1]) if c[t-1]>=lower[t-1] else lower[t]
  state[t]=(1 if c[t]>upper[t] else -1) if state[t-1]==-1 else (-1 if c[t]<lower[t] else 1)
  st[t]=lower[t] if state[t]==1 else upper[t]
 z['supertrend']=st;z['supertrend_state']=state
 # ADX adaptation: trailing box while ADX<25 for >=20 bars; held otherwise.
 boxu=np.full(n,np.nan);boxl=boxu.copy();count=0;bu=bl=np.nan
 for t in range(n):
  boxu[t]=bu;boxl[t]=bl;count=count+1 if z['adx14'][t]<25 else 0
  if count>=20:bu=z['hh20'][t];bl=z['ll20'][t]
 z['adx_box_upper']=boxu;z['adx_box_lower']=boxl
 # Native allowed group MAs: 12 SMA/EMA + HMA9 + VWMA20 + Ichimoku.
 ratings=[]
 for p in [10,20,30,50,100,200]:
  for kind,fn in [('sma',sma),('ema',ema)]:
   ma=fn(c,p);z[f'rating_{kind}{p}']=rv=np.where(np.isfinite(ma),np.sign(c-ma),np.nan);ratings.append(rv)
 z['hma9']=hm=wma(2*wma(c,4)-wma(c,9),3);z['vwma20']=vw=divide(sma(c*v,20),sma(v,20))
 for name,ma in [('hma9',hm),('vwma20',vw)]:z['rating_'+name]=rv=np.where(np.isfinite(ma),np.sign(c-ma),np.nan);ratings.append(rv)
 z['ichimoku_conversion']=(roll(h,9,'max')+roll(l,9,'min'))/2;z['ichimoku_base']=(roll(h,26,'max')+roll(l,26,'min'))/2
 z['ichimoku_span_a']=(z['ichimoku_conversion']+z['ichimoku_base'])/2;z['ichimoku_span_b']=(roll(h,52,'max')+roll(l,52,'min'))/2
 cv=z['ichimoku_conversion'];bs=z['ichimoku_base'];sa=z['ichimoku_span_a'];sb=z['ichimoku_span_b']
 rv=np.where((sa>sb)&(bs>sa)&(cv>bs)&(c>cv),1.,np.where((sa<sb)&(bs<sa)&(cv<bs)&(c<cv),-1.,0.));rv[~np.isfinite(sb)]=np.nan;z['rating_ichimoku']=rv;ratings.append(rv)
 z['rating_mas15']=np.mean(ratings,axis=0)
 return z

SPECS={
1:('C>O e O>C anterior; venda no caso simétrico.','Mercado; limite intradiário 1% do pico diário, verificado nos fechamentos e liquidado na abertura seguinte.'),
2:('SMA20 ± 2 desvios populacionais; retorno pela banda inferior/superior.','Stops nas bandas, válidos por uma barra após o sinal; venda encerra o long.'),
3:('Mesmo cálculo de Bollinger; direção somente comprada.','No Spot, mesma execução da 02; as duas ficam iguais nesta adaptação.'),
4:('Canal5; stop HH5+0,01 / LL5−0,01.','Níveis calculados no fechamento anterior e atualizados a cada barra.'),
5:('Três altas ou três baixas consecutivas dos fechamentos.','Mercado na abertura seguinte; não conta a cor do candle.'),
6:('Gap O>H anterior para compra; gap O<L anterior para saída. Adições em candles verdes.','TP/SL10 ticks de 0,01; até100 entradas, no máximo5 preenchimentos/dia UTC; parcela de10% do caixa inicial por adição, limitada ao caixa. Limite suspende novas compras; saídas protetivas permanecem permitidas.'),
7:('Inside estrito H<H anterior e L>L anterior; direção pela cor.','Mercado na abertura posterior ao fechamento do padrão.'),
8:('EMA20 ± 1,5 ATR10 Wilder; cruzamento para fora do canal.','Mercado na abertura seguinte ao sinal.'),
9:('MACD12/26, sinalEMA9; histograma cruza zero.','Mercado na abertura seguinte.'),
10:('Momentum12 e sua variação concordam no sinal.','Stop H+0,01 na compra / L−0,01 na venda; atualizar ou cancelar após cada fechamento.'),
11:('SMA9; três fechamentos consecutivos do mesmo lado.','Mercado na abertura seguinte à confirmação.'),
12:('Outside estrito H>H anterior e L<L anterior; direção pela cor.','Mercado na abertura seguinte.'),
13:('ParabolicSAR0,02/0,02/0,20, semente inicial comprada.','Adaptação por mudança de lado ao fechamento, a mercado na abertura seguinte; não replica stops nativos do SAR.'),
14:('Pivôs4 barras à esquerda e2à direita; fundo compra, topo vende.','Mercado somente após fechamento da confirmação; nunca no extremo passado.'),
15:('Topo4/2 confirmado arma compra+tick; fundo confirmado arma venda−tick.','Nível persistente até novo pivô; uma ativação por pivô e lado; sem inversão short.'),
16:('Canal20; stops no HH20/LL20, sem tick adicional.','Níveis conhecidos antes da barra; alcance é >= ou <=.'),
17:('ADX14 Wilder; após20 barras comADX<25, guarda e atualiza caixaHH20/LL20.','Adaptação explícita: caixa congelada fora da fase de consolidação; fechamento cruzando borda gera mercado na abertura seguinte. Não é réplica nativa RobBooker.'),
18:('RSI14 Wilder; cruza acima30 para compra / abaixo70 para saída.','Mercado na abertura seguinte.'),
19:('Estocástico14, SMA3 K, SMA3 D; crossover comK<20 / crossunder comK>80.','Mercado na abertura seguinte.'),
20:('Supertrend ATR10 Wilder, fator3; continuidade das bandas.','Mudança de estado confirmada no fechamento; mercado na abertura seguinte.'),
21:('TechnicalRatings, grupo MAs:15 componentes (12 SMA/EMA10/20/30/50/100/200, HMA9, VWMA20, Ichimoku9/26/52).','Compra quando rating>0,5; saída quando<−0,5. Stop3ATR14 da entrada; trailing ativa em+5ATR e fica2ATR abaixo do melhor avanço, atualizado para a próxima barra. Ichimoku usa spans calculados na barra, sem deslocamento gráfico. Implementação independente, não certificada pelo TradingView.'),
22:('SMA9 cruza SMA18.','Mercado na abertura seguinte.'),
23:('Fechamento±0,75×SMA(TR,5).','Stops baseados no candle anterior; não requer fechamento além do nível.')}

def strategy(k,a,z):
 o,h,l,c,v=a.T;n=len(c);b=np.zeros(n,bool);s=b.copy();bt=np.full(n,np.nan);st=bt.copy();kind='market';extra={}
 if k==1:b=(c>o)&(o>shift(c));s=(c<o)&(o<shift(c))
 elif k in [2,3]:b=over(c,z['bb_lower']);s=under(c,z['bb_upper']);bt=z['bb_lower'];st=z['bb_upper'];kind='stop'
 elif k in [4,16]:
  p=5 if k==4 else 20;bt=z[f'hh{p}']+(TICK if k==4 else 0);st=z[f'll{p}']-(TICK if k==4 else 0);b=np.isfinite(bt);s=np.isfinite(st);kind='stop'
 elif k==5:b=z['up_count']>=3;s=z['down_count']>=3
 elif k==6:b=o>shift(h);s=o<shift(l)
 elif k in [7,12]:
  p=((h<shift(h))&(l>shift(l))) if k==7 else ((h>shift(h))&(l<shift(l)));b=p&(c>o);s=p&(c<o)
 elif k==8:b=over(c,z['kc_upper']);s=under(c,z['kc_lower'])
 elif k==9:b=over(z['macd_hist'],0);s=under(z['macd_hist'],0)
 elif k==10:b=(z['momentum12']>0)&(z['acceleration']>0);s=(z['momentum12']<0)&(z['acceleration']<0);bt=h+TICK;st=l-TICK;kind='stop'
 elif k==11:b=roll((c>z['sma9']).astype(float),3,'sum')==3;s=roll((c<z['sma9']).astype(float),3,'sum')==3
 elif k==13:b=over(c,z['sar']);s=under(c,z['sar'])
 elif k==14:b=np.isfinite(z['pivot_low_confirmed']);s=np.isfinite(z['pivot_high_confirmed'])
 elif k==15:bt=z['pivot_buy_stop'];st=z['pivot_sell_stop'];b=np.isfinite(bt);s=np.isfinite(st);kind='stop'
 elif k==17:b=over(c,z['adx_box_upper']);s=under(c,z['adx_box_lower'])
 elif k==18:b=over(z['rsi14'],30);s=under(z['rsi14'],70)
 elif k==19:b=over(z['stoch_k'],z['stoch_d'])&(z['stoch_k']<20);s=under(z['stoch_k'],z['stoch_d'])&(z['stoch_k']>80)
 elif k==20:b=(z['supertrend_state']==1)&(shift(z['supertrend_state'])==-1);s=(z['supertrend_state']==-1)&(shift(z['supertrend_state'])==1)
 elif k==21:b=z['rating_mas15']>.5;s=z['rating_mas15']<-.5
 elif k==22:b=over(z['sma9'],z['sma18']);s=under(z['sma9'],z['sma18'])
 elif k==23:bt=z['volty_upper'];st=z['volty_lower'];b=np.isfinite(bt);s=np.isfinite(st);kind='stop'
 return b,s,bt,st,kind

def simulate(k,a,z,ts):
 """Long-only, ordens criadas no fechamento, execução posterior; sem filtro de lucro."""
 o,h,l,c,v=a.T;n=len(c);b,s,bt,st,kind=strategy(k,a,z)
 cash=INITIAL;qty=0.;entry=None;cost=0.;fees=0.;slippage_cost=0.;orders=[];trades=[];equity=[];amb=[];trail=np.nan;peak=0.;atr_entry=np.nan
 usedL=usedS=None;newday=None;fillsday=0;blocked=False;daily_peak=INITIAL;cooldown=WARMUP;last_fill=-1;adds=0;risk_exit_pending=False
 def log(t,side,typ,status,level=None,reason='',signal_index=None,price=None,q=None,fee=None):
  orders.append({'order_id':len(orders)+1,'signal_index':signal_index,'signal_close_utc':utc(ts[signal_index]+3599999) if signal_index is not None else None,'bar_index':t,'bar_open_utc':utc(ts[t]),'side':side,'type':typ,'status':status,'trigger_price':clean(level),'execution_price':price,'quantity_btc':q,'fee_usdt':fee,'reason':reason,'time_resolution':'hora; instante intrabar desconhecido' if typ!='market_next_open' else 'abertura'})
 def buy(t,base,typ,j):
  nonlocal cash,qty,entry,cost,fees,slippage_cost,atr_entry,peak,trail,fillsday,last_fill,adds
  price=base*(1+SLIP);budget=min(cash,INITIAL*.10 if k==6 else cash*ALLOCATION);q=math.floor(budget/(price*(1+FEE))/STEP)*STEP
  if q*price<MIN_NOTIONAL:log(t,'buy',typ,'rejected',reason='saldo/min_notional hipotético',signal_index=j);return False
  notional=q*price;fee=notional*FEE;cash-=notional+fee;qty+=q;cost+=notional+fee;fees+=fee;slippage_cost+=q*(price-base);fillsday+=1;last_fill=t;adds+=1
  if entry is None:entry={'entry_index':t,'entry_signal_index':j,'entry_open_utc':utc(ts[t]),'entry_type':typ,'entry_price':price,'entry_signal_close_utc':utc(ts[j]+3599999),'entry_fee_usdt':fee};atr_entry=z['atr14'][j];peak=price;trail=np.nan
  log(t,'buy',typ,'filled',base,signal_index=j,price=price,q=q,fee=fee);return True
 def sell(t,base,typ,reason,j=None):
  nonlocal cash,qty,entry,cost,fees,slippage_cost,fillsday,last_fill,adds,trail
  price=base*(1-SLIP);gross=qty*price;fee=gross*FEE;net=gross-fee;pnl=net-cost;cash+=net;fees+=fee;slippage_cost+=qty*(base-price);fillsday+=1;last_fill=t
  tr=dict(entry or {});tr.update({'exit_index':t,'exit_signal_index':j,'exit_bar_open_utc':utc(ts[t]),'exit_type':typ,'exit_price':price,'quantity_btc':qty,'total_cost_usdt':cost,'net_proceeds_usdt':net,'exit_fee_usdt':fee,'pnl_net_usdt':pnl,'return_on_cost_pct':100*pnl/cost,'exit_reason':reason,'entries_in_position':adds,'forced_exit':reason in ['fim_amostra','lacuna_historica'],'intrabar_time_known':typ in ['market_next_open','forced_close']})
  trades.append(tr);log(t,'sell',typ,'filled',base,reason,j,price,qty,fee);qty=0.;entry=None;cost=0.;adds=0;trail=np.nan
 for t in range(n):
  day=ts[t]//86400000
  if day!=newday:newday=day;fillsday=0;blocked=False;daily_peak=cash+qty*o[t]
  gap=t>0 and ts[t]-ts[t-1]!=3600000
  if gap:
   if qty:sell(t,o[t],'market_next_open','lacuna_historica')
   cooldown=t+WARMUP;usedL=usedS=None
  active=t>=cooldown
  had=qty>0;closed=False
  # Risk known before current bar. Profit targets never assumed before an entry.
  if active and qty:
   avg=(cost/(1+FEE))/qty
   stop=(avg-10*TICK if k==6 else (entry['entry_price']-3*atr_entry if k==21 else np.nan))
   if k==21 and np.isfinite(trail):stop=max(stop,trail)
   target=avg+10*TICK if k==6 else np.nan
   hitstop=np.isfinite(stop) and l[t]<=stop;hittarget=np.isfinite(target) and h[t]>=target
   if hitstop and hittarget:amb.append({'index':t,'type':'stop_e_alvo','policy':'stop prioritário'})
   # Scheduled market exits at open precede intrabar protection, unless stop gaps through open.
   j=t-1;scheduled=kind=='market' and bool(s[j])
   if k==1 and risk_exit_pending:scheduled=True
   if hitstop and o[t]<=stop:sell(t,o[t],'protective_stop','stop_gap');closed=True
   elif scheduled:sell(t,o[t],'market_next_open','limite_diario' if risk_exit_pending else 'sinal_oposto',j);closed=True
   elif hitstop:sell(t,stop,'protective_stop','stop');closed=True
   elif hittarget:sell(t,max(o[t],target),'take_profit_limit','alvo');closed=True
  if active and not closed:
   j=t-1
   lb=bool(b[j]);ss=bool(s[j]);bl=bt[j];sl=st[j]
   if k==15:
    if np.isfinite(z['pivot_high_confirmed'][j]):usedL=None
    if np.isfinite(z['pivot_low_confirmed'][j]):usedS=None
    lb=lb and usedL!=bl;ss=ss and usedS!=sl
   if k==6 and qty and c[j]>o[j]:lb=True
   if kind=='stop':
    buyhit=lb and h[t]>=bl;sellhit=ss and l[t]<=sl
    if buyhit and sellhit:
     amb.append({'index':t,'type':'dois_gatilhos','policy':'flat ignora compra; comprado só vende; sem reversão na barra'})
    if qty:
     if ss:
      if sellhit:sell(t,min(o[t],sl),'entry_stop_as_spot_exit','sinal_oposto',j);closed=True
      else:log(t,'sell','stop','expired',sl,'validade1barra; pivô renova o mesmo nível',j)
     if lb:log(t,'buy','stop','ignored',bl,'posição já comprada; sem pirâmide',j)
    elif lb:
     if buyhit and sellhit:log(t,'buy','stop','skipped',bl,'ambiguidade intrabar',j)
     elif buyhit:
      if buy(t,max(o[t],bl),'entry_stop',j) and k==15:usedL=bl
     else:log(t,'buy','stop','expired',bl,'não atingido nesta barra',j)
    if k==15 and sellhit:usedS=sl
   else:
    if not qty:
     if lb and ss:log(t,'buy','market_next_open','skipped',reason='sinais conflitantes',signal_index=j)
     elif lb and not blocked and (k!=6 or fillsday<5):buy(t,o[t],'market_next_open',j)
    elif k==6 and lb and fillsday<5 and adds<100:buy(t,o[t],'market_next_open',j)
    elif lb:log(t,'buy','market_next_open','ignored',reason='posição já comprada',signal_index=j)
  # Protective order after an entry/add: adverse same-bar stop allowed; favorable TP deferred.
  if active and qty and last_fill==t and not closed and k in [6,21]:
   avg=cost/(1+FEE)/qty;newstop=avg-10*TICK if k==6 else entry['entry_price']-3*atr_entry
   if l[t]<=newstop:
    amb.append({'index':t,'type':'stop_barra_entrada','policy':'stop adverso assumido após a entrada; alvo novo só próxima barra'})
    sell(t,min(o[t],newstop) if o[t]<newstop else newstop,'protective_stop','stop_barra_entrada');closed=True
  if qty and k==21:
   peak=max(peak,h[t])
   if peak>=entry['entry_price']+5*atr_entry:trail=max(trail if np.isfinite(trail) else -np.inf,peak-2*atr_entry)
  eq=cash+qty*c[t];daily_peak=max(daily_peak,eq)
  risk_exit_pending=False
  if k==1 and eq<=daily_peak*.99:blocked=True;risk_exit_pending=bool(qty)
  # End is fixed by available data, not selected to manufacture winning exits.
  if t==n-1 and qty:sell(t,c[t],'forced_close','fim_amostra');eq=cash
  equity.append([t,float(cash),float(qty),float(eq),float(trail) if np.isfinite(trail) else None,bool(active),bool(blocked)])
 actual=[x for x in trades if not x['forced_exit']];wins=[x for x in actual if x['pnl_net_usdt']>1e-8]
 latest=wins[-1] if wins else None
 eq=np.array([x[3] for x in equity]);dd=100*(eq/np.maximum.accumulate(eq)-1)
 summary={'strategy_id':k,'closed_trades_all':len(trades),'natural_closed_trades':len(actual),'winning_natural_trades':len(wins),'losing_natural_trades':sum(x['pnl_net_usdt']<0 for x in actual),'final_equity_usdt':float(eq[-1]),'net_return_pct':float(100*(eq[-1]/INITIAL-1)),'max_drawdown_pct':float(dd.min()),'total_fees_usdt':fees,'slippage_vs_reference_usdt':slippage_cost,'ambiguous_bars':len(amb),'selected_latest_profitable_trade':latest,'last_open_position_liquidated_for_accounting':bool(trades and trades[-1]['exit_reason']=='fim_amostra'),'initial_cash_usdt':INITIAL}
 return {'summary':summary,'orders':orders,'trades':trades,'equity_columns':['bar_index','cash_usdt','btc_qty','equity_mark_to_close_usdt','trailing_stop_next_bar','warmup_complete','daily_buys_blocked'],'equity':equity,'ambiguities':amb,'buy_condition_indices':np.flatnonzero(b).tolist(),'sell_condition_indices':np.flatnonzero(s).tolist(),'order_kind':kind,'buy_stop_at_signal_close':clean(bt) if kind=='stop' else None,'sell_stop_at_signal_close':clean(st) if kind=='stop' else None}

PLOT={1:[],2:['sma20','bb_upper','bb_lower'],3:['sma20','bb_upper','bb_lower'],4:['hh5','ll5'],5:['up_count','down_count'],6:[],7:[],8:['ema20','kc_upper','kc_lower'],9:['macd','macd_signal','macd_hist'],10:['momentum12','acceleration'],11:['sma9'],12:[],13:['sar'],14:['pivot_high_confirmed','pivot_low_confirmed'],15:['pivot_buy_stop','pivot_sell_stop'],16:['hh20','ll20'],17:['adx14'],18:['rsi14'],19:['stoch_k','stoch_d'],20:['supertrend'],21:['rating_mas15'],22:['sma9','sma18'],23:['volty_upper','volty_lower']}
OSC={5,9,10,17,18,19,21}
def plot(k,row,a,z,ts,result):
 tr=result['summary']['selected_latest_profitable_trade'];n=len(ts)
 if tr:
  start=max(0,tr['entry_index']-20);end=min(n,tr['exit_index']+21)
 else:start=max(0,n-120);end=n
 # Split a very long trade into entry/exit panels instead of hiding most candles.
 segments=[(start,end)] if end-start<=240 else [(start,min(tr['entry_index']+80,n)),(max(tr['exit_index']-80,0),end)]
 fig,axes=plt.subplots(2,len(segments),figsize=(13,7.3),squeeze=False,gridspec_kw={'height_ratios':[3,1]},layout='constrained')
 for col,(lo,hi) in enumerate(segments):
  ax=axes[0,col];sub=axes[1,col];xs=np.arange(lo,hi);o,h,l,c,v=a[lo:hi].T
  for j,x in enumerate(xs):
   color='#128773' if c[j]>=o[j] else '#c04b59';ax.vlines(x,l[j],h[j],color=color,lw=.7);ax.add_patch(Rectangle((x-.3,min(o[j],c[j])),.6,max(abs(o[j]-c[j]),.01),facecolor=color,edgecolor=color,lw=.4))
  for label in PLOT[k]:
   target=sub if k in OSC else ax
   vals=shift(z[label])[lo:hi] if k in [4,15,16,23] else z[label][lo:hi]
   if k==4:vals=vals+(TICK if label=='hh5' else -TICK)
   target.plot(xs,vals,lw=1,label=label,marker='.' if 'pivot_' in label or label=='sar' else None,markersize=2)
  if k not in OSC:sub.bar(xs,v,width=.8,color='#8397b0',alpha=.6,label='Volume BTC');sub.set_ylabel('BTC')
  if k==17:sub.axhline(25,color='gray',ls='--',lw=.8);ax.plot(xs,z['adx_box_upper'][lo:hi],ls='--',lw=.8,label='Caixa superior conhecida');ax.plot(xs,z['adx_box_lower'][lo:hi],ls='--',lw=.8,label='Caixa inferior conhecida')
  for level in ([30,70] if k==18 else [20,80] if k==19 else [.5,-.5] if k==21 else []):sub.axhline(level,color='gray',ls='--',lw=.7)
  if tr:
   for name,ind,price,color,marker in [('Compra simulada',tr['entry_index'],tr['entry_price'],'#007a69','^'),('Venda simulada',tr['exit_index'],tr['exit_price'],'#a82b4b','v')]:
    if lo<=ind<hi:ax.scatter(ind,price,c=color,s=80,marker=marker,edgecolors='white',zorder=8,label=name);ax.axvline(ind,color=color,ls=':',lw=.8)
   ax.axvspan(max(lo,tr['entry_index']),min(hi-1,tr['exit_index']),color='#008c87',alpha=.055)
  labels=np.linspace(lo,hi-1,min(5,hi-lo),dtype=int)
  for axis in [ax,sub]:axis.set_xticks(labels);axis.set_xticklabels([utc(ts[t])[5:16].replace('T','\n') for t in labels],fontsize=8);axis.grid(alpha=.18)
  ax.set_ylabel('BTC/USDT · USDT');ax.legend(fontsize=7,loc='best',ncol=2);sub.legend(fontsize=7,loc='best');sub.set_xlabel('Data e hora UTC · candles de 1h')
  ax.set_title('Janela completa' if len(segments)==1 else ('Entrada (trecho)' if col==0 else 'Saída (trecho; intervalo omitido)'))
 caption=(f"Exemplo lucrativo selecionado · líquido {tr['pnl_net_usdt']:+.4f} USDT ({tr['return_on_cost_pct']:+.2f}% sobre o custo)" if tr else 'Nenhuma operação naturalmente encerrada com lucro líquido no histórico analisado')
 fig.suptitle(f'{k:02d} · {row["name"]}\n{caption}\nCandles reais Binance · execução simulada Spot · taxa 0,10%/lado + slippage 0,05%/lado',fontsize=11,fontweight='bold')
 p=f'images/{k:02d}-{slug(row["name"])}.png';fig.savefig(R/p,dpi=145);plt.close(fig)
 # Standalone full contiguous trade window, including skipped middle if chart was split.
 kl_indices=range(start,end)
 return p,list(kl_indices),{'start_index':start,'end_index_inclusive':end-1,'visible_segments':[{'start':lo,'end_exclusive':hi} for lo,hi in segments]}

PARAMS={1:{'max_intraday_loss_pct':1,'daily_timezone':'UTC'},2:{'length':20,'stddev_ddof':0,'stddev_multiplier':2},3:{'length':20,'stddev_ddof':0,'stddev_multiplier':2,'direction':1},4:{'length':5,'tick_offset':1},5:{'up_bars':3,'down_bars':3},6:{'take_profit_ticks':10,'stop_loss_ticks':10,'max_entry_fills_per_day':5,'max_pyramid_entries':100,'entry_budget_fraction_initial_cash':.1,'protective_exits_allowed_after_daily_limit':True},7:{'strict_inside':True,'direction':'candle_body'},8:{'center':'EMA','length':20,'range':'ATR_Wilder','atr_length':10,'multiplier':1.5},9:{'fast':12,'slow':26,'signal':9,'signal_ma':'EMA','trigger':'histogram_zero_cross'},10:{'momentum_length':12,'acceleration_length':1,'tick_offset':1},11:{'ma':'SMA','length':9,'confirm_bars':3},12:{'strict_outside':True,'direction':'candle_body'},13:{'start_af':.02,'step_af':.02,'max_af':.2,'initial_state':'bullish','execution_adaptation':'close_confirmed_next_open'},14:{'left_bars':4,'right_bars':2,'trigger':'pivot_confirmation'},15:{'left_bars':4,'right_bars':2,'tick_offset':1,'one_activation_per_pivot_per_side':True},16:{'length':20,'tick_offset':0},17:{'adapted_not_native':True,'di_length':14,'adx_length':14,'adx_threshold':25,'consecutive_low_adx_bars':20,'box_length':20,'trigger':'close_cross_frozen_box'},18:{'length':14,'smoothing':'Wilder','oversold':30,'overbought':70},19:{'length':14,'k_smoothing':3,'d_smoothing':3,'oversold':20,'overbought':80},20:{'atr_length':10,'factor':3,'smoothing':'Wilder'},21:{'rating_group':'MAs','constituents':15,'sma_lengths':[10,20,30,50,100,200],'ema_lengths':[10,20,30,50,100,200],'hma_length':9,'hma_half_length_rounding':'floor','hma_sqrt_length':3,'vwma_length':20,'ichimoku':[9,26,52],'ichimoku_comparison':'unshifted_computed_spans','buy_threshold':.5,'sell_threshold':-.5,'atr_length':14,'initial_stop_atr':3,'trailing_activation_atr':5,'trailing_distance_atr':2,'atr_reference':'signal_before_first_entry_frozen_for_position'},22:{'fast_sma':9,'slow_sma':18},23:{'tr_length':5,'range_average':'SMA','multiplier':.75}}

def table_params(d):
 return '| Parâmetro | Valor utilizado |\n|---|---|\n'+'\n'.join('| '+k+' | '+('`'+json.dumps(v,ensure_ascii=False)+'`')+' |' for k,v in d.items())

def scan_quarters(k,row,a,z,ts):
 dates=pd.to_datetime(ts,unit='ms',utc=True);quarter=dates.year*4+(dates.month-1)//3
 cuts=[0]+(np.flatnonzero(np.diff(quarter)!=0)+1).tolist()+[len(ts)];history=[]
 for start,end in reversed(list(zip(cuts[:-1],cuts[1:]))):
  lo=max(0,start-WARMUP);tag=f'{dates[start].year}Q{(dates[start].month-1)//3+1}'
  local=simulate(k,a[lo:end],{key:value[lo:end] for key,value in z.items()},ts[lo:end])
  path=f'calculos/busca-trimestral/{k:02d}-{slug(row["name"])}/{tag}-completo.json.gz'
  local['global_bar_offset']=lo;local['local_index_maps_to']='global_index = local_index + global_bar_offset';local['session']=tag
  local['initial_cash_usdt']=INITIAL;local['trading_starts_at_global_index']=lo+WARMUP;local['specific_parameters']=PARAMS[k]
  local['ohlcv_file']='data/BTCUSDT-1h-historico-klines.json.gz (caminho relativo à raiz do pacote)'
  local['indicator_file']='calculos/indicadores_completos.json.gz (índices globais)'
  local['strategy']=row['name'];local['common_parameters_file']='calculos/parametros_comuns.json'
  dump(path,clean(local))
  csvwrite(path.replace('-completo.json.gz','-operacoes.csv'),local['trades'])
  sm=local['summary'];tr=sm['selected_latest_profitable_trade']
  history.append({'session':tag,'calc_file':path,'global_offset':lo,'natural_trades':sm['natural_closed_trades'],'winning_trades':sm['winning_natural_trades'],'net_return_pct':sm['net_return_pct']})
  if tr:
   selected=dict(tr)
   for key in ['entry_index','exit_index','entry_signal_index','exit_signal_index']:
    if selected.get(key) is not None:selected[key]+=lo
   selected['source_session']=tag;selected['source_calculation_file']=path;selected['source_global_offset']=lo
   return selected,history
 return None,history

def main():
 kl,a,ts,meta=load_data();n=len(ts);print('LOADED',n,meta['first_open_utc'],meta['last_close_utc'],flush=True)
 # Each uninterrupted series is initialized independently, no forward fill over gaps.
 cuts=[0]+(np.flatnonzero(np.diff(ts)!=3600000)+1).tolist()+[n];chunks=[]
 for lo,hi in zip(cuts[:-1],cuts[1:]):chunks.append(indicators(a[lo:hi]))
 z={key:np.concatenate([chunk[key] for chunk in chunks]) for key in chunks[0]}
 # Rolling-signal calculations must never carry a previous segment's state.
 # First240 observations of each segment are excluded by simulate().
 dump('calculos/indicadores_completos.json.gz',{'columns':{key:clean(value) for key,value in z.items()},'alignment':'índice zero-based do data/BTCUSDT-1h-historico-klines.json.gz','missing_value':None,'formula_document':'metodologia_calculos.md'})
 common={'symbol':'BTCUSDT','market':'Binance Spot','interval':'1h','mode':'long_only','initial_cash_usdt':INITIAL,'allocation_fraction_available_cash':ALLOCATION,'fee_rate_per_side':FEE,'adverse_spread_and_slippage_rate_per_side':SLIP,'price_tick_assumption':TICK,'quantity_step_assumption_btc':STEP,'minimum_notional_assumption_usdt':MIN_NOTIONAL,'warmup_bars_per_contiguous_segment':WARMUP,'rounding':'quantidade para baixo; preços efetivos float64, custos emUSDT; sem arredondamento contábil por lançamento','historical_exchange_filters_reconstructed':False,'historical_order_book_used':False,'time_unit_output':'milliseconds','no_pyramiding_except_greedy':True,'same_bar_reentry':False,'taxes_or_funding_included':False,'parameters_optimized':False}
 dump('calculos/parametros_comuns.json',common)
 rows=[dict(zip(['name','family','source','definition','long','short','exit','risk'],line.split('|'))) for line in (R/'fontes/estrategias_base.txt').read_text().splitlines()]
 sources=json.loads((R/'fontes/fontes_tradingview.json').read_text());overview=[];chapters=[];index=[]
 for k,row in enumerate(rows,1):
  stem=f'{k:02d}-{slug(row["name"])}';res=simulate(k,a,z,ts);sm=res['summary'];params=PARAMS[k]
  dump(f'calculos/{stem}-parametros.json',{'strategy':row['name'],'specific':params,'common':'parametros_comuns.json','rules':SPECS[k]})
  res['strategy']=row['name'];res['specific_parameters']=params;res['common_parameters']='parametros_comuns.json';res['ohlcv_file']='../data/BTCUSDT-1h-historico-klines.json.gz';res['indicator_file']='indicadores_completos.json.gz'
  dump(f'calculos/{stem}-completo.json.gz',clean(res))
  csvwrite(f'calculos/{stem}-operacoes.csv',res['trades'])
  if not res['trades']:(R/f'calculos/{stem}-operacoes.csv').write_text('entry_index,exit_index,pnl_net_usdt\n')
  # Ledger CSV allows spreadsheet audit without unpacking JSON objects.
  csvwrite(f'calculos/{stem}-patrimonio.csv.gz',[dict(zip(res['equity_columns'],line)) for line in res['equity']])
  selected,search=scan_quarters(k,row,a,z,ts)
  sm['latest_profitable_continuous_trade']=sm['selected_latest_profitable_trade'];sm['selected_latest_profitable_trade']=selected;sm['quarter_search']=search
  res['summary']=sm
  dump(f'calculos/{stem}-busca.json',{'rule':'sessões trimestrais independentes em ordem decrescente; parâmetros fixos; parar no primeiro trimestre com uma saída natural lucrativa; em cada trimestre selecionar a saída lucrativa mais recente','sessions_analyzed':search,'selected_trade_global_indices':selected})
  img,inds,window=plot(k,row,a,z,ts,res);sm['name']=row['name'];sm['parameters_file']=f'calculos/{stem}-parametros.json';sm['chart']=img
  dump(f'data/{stem}-klines.json',[kl[j] for j in inds])
  series={}
  for key in PLOT[k]+(['adx_box_upper','adx_box_lower'] if k==17 else []):
   vals=shift(z[key]) if k in [4,15,16,23] else z[key]
   if k==4:vals=vals+(TICK if key=='hh5' else -TICK)
   series[key]=[clean(vals[j]) for j in inds]
  dump(f'data/{stem}-exemplo.json',{'strategy':row['name'],'symbol':'BTCUSDT','interval':'1h','ohlcv_synthetic':False,'execution_simulated':True,'selection_rule':'sessões trimestrais independentes, do mais recente para o mais antigo; selecionar última saída natural com PnL líquido positivo no primeiro trimestre com vencedor; parâmetros fixos; sem liquidações forçadas','selected_trade':selected,'window':window,'global_bar_indices':inds,'klines_file':f'{stem}-klines.json','indicator_series':series,'parameters':params,'continuous_calculation_file':f'../calculos/{stem}-completo.json.gz','selected_calculation_file':('../'+selected['source_calculation_file']) if selected else None})
  overview.append(sm);index.append(f'| {k:02d} | [{row["name"]}](#estrategia-{k:02d}) | '+(utc(ts[selected['exit_index']])[:16].replace('T',' ') if selected else 'Não encontrado')+' | '+(f"{selected['pnl_net_usdt']:+.4f}" if selected else '—')+' |')
  selected_text=(f"**Exemplo lucrativo selecionado em sessão trimestral independente:** compra no candle de **{selected['entry_open_utc']}**, por **{selected['entry_price']:.2f} USDT/BTC**; venda no candle de **{selected['exit_bar_open_utc']}**, por **{selected['exit_price']:.2f} USDT/BTC**. Resultado líquido: **{selected['pnl_net_usdt']:+.4f} USDT ({selected['return_on_cost_pct']:+.2f}% sobre o custo da posição)**. Motivo da saída: `{selected['exit_reason']}`. Horários intrabar não são inferidos; os timestamps identificam o candle. O percentual é da operação, não do capital inicial nem uma rentabilidade garantida." if selected else '**Nenhuma operação naturalmente encerrada com lucro líquido foi encontrada nas sessões trimestrais analisadas com estes parâmetros.** A figura mostra o trecho mais recente, sem fabricar uma operação vencedora. Isso não prova inexistência de lucro com outras regras ou custos.')
  # Keep original PDF explanation, but qualify old chart-specific limitations.
  risk=row['risk'].split(' O gráfico')[0].split(' A figura')[0].split('; a figura')[0]
  if k==21:risk='O rating foi calculado com os 15 componentes do grupo MAs; não inclui o grupo de osciladores. Consenso técnico não é probabilidade de lucro, e a implementação independente pode diferir da plataforma.'
  desc=f'''<a id="estrategia-{k:02d}"></a>
## {k:02d} — {row['name']}

**Categoria:** {row['family']} · **Dados:** BTC/USDT Spot, 1h, Binance real.

### Ideia e regras de referência

{row['definition']}

- **Compra:** {row['long']}
- **Short na referência:** {row['short']}
- **Saída e gestão na referência:** {row['exit']}

Na simulação Spot deste pacote, short significa **vender o BTC já comprado e aguardar**. Não há empréstimo nem posição vendida. A documentação de referência acima pode descrever inversões long/short que esta adaptação não executa.

### Parâmetros usados

{table_params(params)}

**Cálculo do exemplo:** {SPECS[k][0]}

**Execução e adaptações:** {SPECS[k][1]}

### Exemplo gráfico com dados reais

![{row['name']} — candles reais BTC/USDT 1h e execução simulada]({img})

{selected_text}

### Resultado do teste contínuo do histórico completo

O teste contínuo (sem reposição de caixa, distinto das sessões trimestrais de seleção) teve **{sm['natural_closed_trades']} operações encerradas naturalmente**, sendo **{sm['winning_natural_trades']} lucrativas** e **{sm['losing_natural_trades']} com perda**. Retorno líquido da carteira no período completo, incluindo liquidações contábeis: **{sm['net_return_pct']:+.2f}%**; drawdown máximo por fechamentos: **{sm['max_drawdown_pct']:.2f}%**. Os valores não são comparáveis a um teste com empréstimo/short. Houve **{sm['ambiguous_bars']} ocorrências registradas de ambiguidade**. Uma operação selecionada positiva pode coexistir com retorno total negativo.

**Limitação do método:** {risk}

### Arquivos para conferir

- [Candles do exemplo — JSON Binance de 12 campos](data/{stem}-klines.json)
- [Exemplo e séries desenhadas — JSON](data/{stem}-exemplo.json)
- [Parâmetros completos — JSON](calculos/{stem}-parametros.json)
- [Busca por trimestre e arquivo da sessão selecionada — JSON](calculos/{stem}-busca.json)
{('- [Cálculos completos da sessão do exemplo]('+selected['source_calculation_file']+')') if selected else 'Não há sessão com exemplo vencedor; as sessões examinadas constam no JSON da busca.'}

- [Cálculos, sinais, ordens, operações e patrimônio — JSON compactado](calculos/{stem}-completo.json.gz)
- [Todas as operações — CSV](calculos/{stem}-operacoes.csv)
- [Patrimônio por candle — CSV compactado](calculos/{stem}-patrimonio.csv.gz)
- [Fonte oficial da estratégia]({sources[row['source']]})

[Voltar ao índice](#indice)
'''
  chapters.append(desc);print(k,row['name'],'trades',sm['natural_closed_trades'],'wins',sm['winning_natural_trades'],'latest',selected['exit_bar_open_utc'] if selected else None,flush=True)
 dump('calculos/resumo_resultados.json',clean(overview))
 csvwrite('calculos/resumo_resultados.csv',[{key:value for key,value in s.items() if not isinstance(value,(dict,list))} for s in overview])
 intro=f'''# Relatório das23 estratégias do TradingView — BTC/USDT com candles reais

Edição histórica para César Antônio de Magalhães · 24 de novembro de2026.

Conversão ampliada do `relatorio_23_estrategias_tradingview.pdf`, organizada conforme o tutorial `tutorial_estrategias_cripto_candles.md`. O PDF original usava preços simulados. **Esta edição recalcula os indicadores e as operações sobre dados históricos reais da Binance**; os gráficos novos não são capturas do TradingView. O [PDF original](fontes/relatorio_23_estrategias_tradingview.pdf) é preservado como referência, com seus cenários fictícios claramente separados desta edição.

## Leitura e alcance

Os candles são reais; **as execuções e os custos são simulados**. Cada exemplo positivo é selecionado após analisar os resultados, não uma previsão. O relatório não é um ranking de estratégias. Os cálculos completos, as operações perdedoras e os parâmetros permanecem nos anexos, evitando sobrecarregar o texto principal.

Foram carregados **{n:,} candles**, de **{meta['first_open_utc']}** até **{meta['last_close_utc']}**, com111 arquivos mensais conferidos por SHA-256 e complemento da API. Somente candles fechados foram usados. A coleta terminou em **{meta['retrieval_utc']}**. Há **{len(meta['gaps'])} lacunas** registradas; não foram criados candles para preenchê-las. Confira os períodos exatos e a origem em [origem dos dados](data/origem_dados.json).

O teste contínuo é executado cronologicamente desde o início disponível, sem reposição de caixa. Separadamente, a seleção inicia no trimestre mais recente e recua em **sessões trimestrais independentes de 10.000 USDT**, com 240 barras anteriores para aquecimento. A sessão atual usa somente os candles já fechados. Dentro de cada sessão, o cálculo também avança do passado para o futuro e escolhe a saída natural lucrativa mais recente. A busca para no primeiro trimestre com vencedor. Não se altera parâmetro nem se encerra uma posição só porque ficou positiva; encerramentos no fim da sessão não contam como vencedores. A primeira sessão de 2017 tem 240 barras iniciais reservadas ao aquecimento.

A seleção trimestral representa iniciar uma nova sessão com caixa disponível; não é o resultado de uma única carteira mantida desde 2017. O teste contínuo preserva as perdas acumuladas, inclusive a eventual falta de saldo para negociar. “Mais recente” se refere ao universo de operações dessas sessões predefinidas, não a todas as entradas imagináveis. Posições não atravessam o limite entre sessões; saídas forçadas ficam nos anexos e não entram na seleção. Não se somam retornos de sessões independentes como se fossem uma carteira única.

## Parâmetros comuns

| Parâmetro | Valor utilizado |
|---|---|
| Mercado / par / intervalo | Binance Spot / BTCUSDT / 1h |
| Capital independente por estratégia |10.000 USDT |
| Alocação normal |95% do caixa disponível por entrada |
| Alocação Greedy | Até10% do caixa inicial por adição, limitada ao caixa disponível |
| Taxa assumida |0,10% na compra e0,10% na venda, em USDT |
| Spread e slippage adversos combinados |0,05% sobre cada preço de referência, por lado |
| Tick / passo de quantidade assumidos |0,01 USDT /0,00001 BTC |
| Mínimo de operação assumido |5 USDT |
| Aquecimento |240 candles de cada trecho sem lacunas; sem ordens nesse trecho |
| Direção / alavancagem | Somente comprado / nenhuma |
| Otimização de parâmetros | Nenhuma; parâmetros fixos antes da busca |
| Fechamento forçado final | Apenas contabilidade; não participa da escolha do exemplo lucrativo |

Taxas, spread, slippage e filtros são **hipóteses explícitas**, não uma reconstrução dos custos da sua conta ou dos filtros históricos da Binance. Não foram usados livro de ofertas, fila, latência ou impostos. USDT não é convertido para reais. Veja os [parâmetros em JSON](calculos/parametros_comuns.json).

## Regras de execução

Sinais confirmados no fechamento enviam ordens para a abertura seguinte. Stops só podem atuar após a criação do nível; gaps atravessando um stop são preenchidos no preço de abertura mais desfavorável, acrescido do custo de execução. Não há compra e venda por reversão na mesma barra. As séries de máximas/mínimas conhecidas até o fechamento anterior orientam os gatilhos de rompimento.

Se stop e alvo de uma posição existente forem alcançados no mesmo candle, vence o stop. Se dois gatilhos opostos forem alcançados quando o robô está sem posição, a compra é ignorada; se já estiver comprado, só a saída é considerada. Um stop novo pode ser aplicado adversamente no candle de entrada; seu alvo favorável só vale a partir da próxima barra. Essa convenção é conservadora, mas não revela a trajetória real intrabar. A gestão trailing só é atualizada para a barra posterior. Não existe certeza de preenchimento baseada apenas em OHLCV.

Os horários das operações identificam o candle; apenas operações a mercado na abertura e a liquidação predeterminada no fechamento têm ponto de referência temporal definido. Uma lacuna cancela a continuidade: a posição é liquidada no primeiro preço disponível depois dela e240 novas barras são exigidas antes de negociar. Indicadores são reinicializados em cada trecho contínuo.

## Como usar os arquivos

Abra este Markdown mantendo a pasta `images` ao lado. Para importar candles no CandleLab, use os arquivos `data/NN-…-klines.json`: são arrays puros no formato de 12 campos de `/api/v3/klines`, com timestamps em **milissegundos**. Os arquivos públicos Spot de2025 em diante usam microssegundos; a conversão está registrada e os arquivos ZIP originais estão preservados.

Os arquivos `.json.gz` e `.csv.gz` são anexos completos compactados com gzip. O script [descompactar anexos](scripts/descompactar_anexos.py) cria versões legíveis sem sobrescrever os compactados. [Metodologia e fórmulas](metodologia_calculos.md) explica a organização e a reprodução.

Para análise por IA, use o JSON e os dados numéricos correspondentes; o link para uma imagem não significa que o modelo tenha lido seus pixels. Preços dos candles e preços simulados de execução são campos diferentes.

<a id="indice"></a>
## Índice dos exemplos

Os valores abaixo pertencem exclusivamente às operações selecionadas, após custos. Não são o retorno total das estratégias.

| Nº | Estratégia | Candle da saída mais recente (UTC) | Lucro líquido do exemplo (USDT) |
|---|---|---|---|
'''
 # Insert missing spaces in prose, preserving paths, tickers, keys, and numeric signs.
 intro=intro.replace('das23','das 23').replace('de2026','de 2026').replace('com111','com 111').replace('e240','e 240').replace('de12','de 12').replace('de2025','de 2025').replace('|10.','| 10.').replace('|95%','| 95%').replace('Até10%','Até 10%').replace('|0,','| 0,').replace('e0,','e 0,').replace('/0,','/ 0,').replace('|5 USDT','| 5 USDT').replace('|240','| 240')
 (R/'relatorio_23_estrategias_tradingview.md').write_text(intro.replace(f'{n:,}',f'{n:,}'.replace(',','.'))+'\n'.join(index)+'\n\n'+'\n'.join(chapters)+'\n## Fontes e validação\n\n- [Arquivos públicos da Binance](https://github.com/binance/binance-public-data)\n- [Ordens e emulação de estratégias do TradingView](https://www.tradingview.com/pine-script-docs/concepts/strategies/)\n- [Technical Ratings — grupo de médias](https://www.tradingview.com/support/solutions/43000614331-technical-ratings/)\n\nOs links oficiais de cada estratégia estão nas respectivas fichas. Este pacote é uma implementação independente e didática; não houve certificação de igualdade numérica com os scripts atuais do TradingView. ADX Breakout é uma adaptação explícita; SAR usa mudança de lado ao fechamento. As regras de Spot e de execução também diferem do emulador nativo.\n',encoding='utf-8')
 print('REPORT_DONE',flush=True)
if __name__=='__main__':main()
