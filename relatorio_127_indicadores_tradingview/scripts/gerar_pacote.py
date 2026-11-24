#!/usr/bin/env python3
"""Relatório127: preços reais, parâmetros fixos, cálculos offline e esquemas identificados."""
from pathlib import Path
from datetime import datetime,timezone
import ast,csv,gzip,json,math,re,unicodedata,warnings,hashlib
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
warnings.filterwarnings('ignore',category=RuntimeWarning)
import calculos_base as B
R=B.ROOT;n=B.n;ts=B.ts;o=B.op;h=B.high;l=B.low;c=B.close;v=B.vol;Q=B.specs;VIEW=240;lo=n-VIEW;X=np.arange(n)
rows=[dict(zip(['name','family','source','definition','example','caution','data'],line.split('|'))) for line in (R/'fontes/indicadores_base.txt').read_text().splitlines()]
sources=json.loads((R/'fontes/fontes_tradingview.json').read_text());pdftext=json.loads((R/'fontes/texto_extraido_pdf.json').read_text())
STATUS={3:'externo_ausente',4:'externo_ausente',35:'externo_ausente',63:'externo_ausente',74:'externo_ausente',83:'externo_ausente',11:'adaptacao',12:'adaptacao',13:'aproximacao',14:'adaptacao',15:'adaptacao',23:'aproximacao',26:'aproximacao',28:'aproximacao',29:'adaptacao',53:'adaptacao',57:'retrospectivo',66:'retrospectivo',77:'adaptacao',93:'adaptacao',94:'adaptacao',95:'adaptacao',96:'adaptacao',98:'adaptacao',108:'grupo_parcial',110:'recorte_horario',117:'retrospectivo',118:'adaptacao',125:'adaptacao',126:'retrospectivo'}
for i in range(1,128):
 if i not in Q:Q[i]={'series':[],'params':'','read':'','overlay':False,'levels':[],'units':'Índice','bar':False}
 Q[i]['status']=STATUS.get(i,'calculado');Q[i]['events']=[];Q[i]['details']={};Q[i]['structured_parameters']={}
def clean(v):
 if isinstance(v,np.ndarray):return [clean(x) for x in v]
 if isinstance(v,(float,np.floating)):return float(v) if np.isfinite(v) else None
 if isinstance(v,(np.integer,)):return int(v)
 if isinstance(v,np.bool_):return bool(v)
 if isinstance(v,dict):return {str(k):clean(x) for k,x in v.items()}
 if isinstance(v,(list,tuple)):return [clean(x) for x in v]
 return v
def dump(p,obj):
 p=R/p;p.parent.mkdir(parents=True,exist_ok=True);b=json.dumps(clean(obj),ensure_ascii=False,allow_nan=False,separators=(',',':')).encode()
 if p.suffix=='.gz':
  with gzip.GzipFile(filename=str(p),mode='wb',mtime=0) as f:f.write(b)
 else:p.write_bytes(b)
def utc(t):return datetime.fromtimestamp(int(t)/1000,timezone.utc).isoformat().replace('+00:00','Z')
def slug(s):return re.sub('[^a-z0-9]+','-',unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().lower()).strip('-')
def cross(a,b):
 b=np.broadcast_to(b,np.shape(a));return (a>b)&(B.shift(a,1)<=B.shift(b,1))
def below(a,b):
 b=np.broadcast_to(b,np.shape(a));return (a<b)&(B.shift(a,1)>=B.shift(b,1))
def update(i,series,params,read,overlay=None,structured=None,units=None):
 Q[i].update(series=series,params=params,read=read)
 if overlay is not None:Q[i]['overlay']=overlay
 if units is not None:Q[i]['units']=units
 if structured is not None:Q[i]['structured_parameters']=structured

def pivots(left,right):
 ev=[]
 for j in range(left,n-right):
  if h[j]==max(h[j-left:j+right+1]):ev.append({'type':'high','pivot_index':j,'confirmation_index':j+right,'price':float(h[j])})
  if l[j]==min(l[j-left:j+right+1]):ev.append({'type':'low','pivot_index':j,'confirmation_index':j+right,'price':float(l[j])})
 return sorted(ev,key=lambda e:(e['confirmation_index'],e['type']))

def prepare():
 # Source originals include synthetic examples; all replacement charts use real OHLCV.
 for i,q in Q.items():
  q['units']=q.get('units','Índice').replace('(u.m.)','(USDT)').replace('Valor (u.m.)','Valor (USDT)')
  if i not in STATUS or Q[i]['status'] not in ['externo_ausente']:
   q['params']=q['params'].replace('Volume-base sintético','Volume-base real Binance').replace('dia simulado','dia UTC').replace('preço típico × volume; moeda arbitrária','preço típico × volume; USDT')
 update(1,[('Volume financeiro24h exato emUSDT',B.roll(np.array([float(k[7]) for k in B.kl]),24,'sum'))],'Soma do quote asset volume Binance (campo7) de24 candles horários fechados.','Usa o valor negociado real emUSDT, sem aproximar por preço típico×volume.',structured={'rolling_hours':24,'field_index':7,'currency':'USDT'},units='Volume financeiro (USDT)')
 # UTC daily aggregates; completed prior days only in ADR and traditional pivots.
 dates=pd.to_datetime(ts,unit='ms',utc=True);days=ts//86400000;unique=np.unique(days);daily={}
 for day in unique:
  ids=np.flatnonzero(days==day);daily[int(day)]={'high':float(h[ids].max()),'low':float(l[ids].min()),'close':float(c[ids[-1]]),'first':int(ids[0]),'last':int(ids[-1]),'complete':len(ids)==24 and ts[ids[0]]%86400000==0}
 adr=np.full(n,np.nan);pc=adr.copy();pr=adr.copy();ps=adr.copy();twap=adr.copy();project=adr.copy()
 for day in unique:
  ids=np.flatnonzero(days==day);past=[daily[int(d)] for d in unique if d<day and daily[int(d)]['complete']][-5:]
  if len(past)==5:adr[ids]=np.mean([d['high']-d['low'] for d in past])
  prev=daily.get(int(day-1))
  if prev and prev['complete']:
   p=(prev['high']+prev['low']+prev['close'])/3;pc[ids]=p;pr[ids]=2*p-prev['low'];ps[ids]=2*p-prev['high']
  twap[ids]=np.cumsum((o[ids]+h[ids]+l[ids]+c[ids])/4)/np.arange(1,len(ids)+1)
  for k,j in enumerate(ids):project[j]=(max(h[ids[:k+1]])+min(l[ids[:k+1]])+c[j])/3
 update(6,[('ADR5: somente dias UTC anteriores completos',adr)],'Média das amplitudes H−L de5 dias UTC anteriores completos; valor constante no dia atual.','Não usa a máxima/mínima futura do próprio dia.',structured={'completed_prior_days':5,'timezone':'UTC','include_current_day':False},units='Amplitude (USDT)')
 update(78,[('P tradicional',pc),('R1',pr),('S1',ps)],'H/L/C do dia UTC anterior completo: P=(H+L+C)/3; R1=2P−L; S1=2P−H.','Níveis disponíveis desde a abertura do dia seguinte.',structured={'period':'1D UTC','type':'traditional','resistance_count':1,'support_count':1})
 update(109,[('TWAP diárioUTC OHLC4',twap)],'Média acumulada deOHLC4 por candles igualmente espaçados; reinício à00:00UTC.','Não usa volume nem o fechamento futuro do dia.',True,{'source':'OHLC4','reset':'00:00 UTC'})
 update(97,[('Pivô do próximo dia: projeção em formação',project)],'P=(máxima do dia até agora+mínima do dia até agora+C atual)/3.','A projeção muda ao longo do dia e não é o pivô de um dia futuro já conhecido.',True,{'period':'1D UTC','lookahead':False})
 # Actual correlation, complete Klinger VF and real Special K.
 update(33,[('Pearson dos retornos BTC/ETH,30h',B.corr)],'Pearson dos retornos percentuais de1h deBTCUSDT eETHUSDT, janela30; alinhamento por timestampUTC.','É correlação de retornos, não de preços brutos; ambas as séries são reais.',structured={'comparison_symbol':'ETHUSDT','window':30,'returns_lag':1,'method':'Pearson'},units='Correlação (−1 a1)')
 update(53,[('Klinger34/55: VF real calculada',B.ko),('SinalEMA13',B.ema(B.ko,13))],'VF=V×2×(dm/cm−1)×Trend×100; dm=H−L; cm acumula dm no mesmoTrend e reinicia com dm anterior+atual na mudança; EMAs34/55 e sinal13.','Fórmula da documentação sobre dados reais; inicialização própria. Não há VolumeForce senoidal.',structured={'fast_ema':34,'slow_ema':55,'signal_ema':13,'initial_cm':'first H-L','trend':'sign change H+L+C; ties negative'},units='Força de volume')
 update(85,[('SpecialK',B.special),('SinalSMA100+SMA100',B.sma(B.sma(B.special,100),100))],'12 ROCs10/15/20/30/40/65/75/100/195/265/390/530; SMAs10/10/10/15/50/65/75/100/130/130/130/195; pesos1/2/3/4 repetidos; sinalSMA100+SMA100.','Os4.000 candles reais fornecem aquecimento; mostra o trecho recente da mesma série BTC.',structured={'roc_lengths':[10,15,20,30,40,65,75,100,195,265,390,530],'sma_lengths':[10,10,10,15,50,65,75,100,130,130,130,195],'weights':[1,2,3,4]*3,'signal_smas':[100,100]})
 # Real lower-timeframe aggregation; the two documented doji rules differ.
 mins=json.load(gzip.open(R/'data/BTCUSDT-1m-intrabarras.json.gz','rt'));hourmap={int(t):j for j,t in enumerate(ts)};parts={};prev_close=None;delta_sign=1
 for row in mins:
  t,oo,cc,vv=int(row[0]),float(row[1]),float(row[4]),float(row[5]);hour=t//3600000*3600000
  cmp_prev=1 if prev_close is None or cc>=prev_close else -1
  upsign=1 if cc>oo else -1 if cc<oo else cmp_prev
  if cc>oo:delta_sign=1
  elif cc<oo:delta_sign=-1
  elif prev_close is not None and cc>prev_close:delta_sign=1
  elif prev_close is not None and cc<prev_close:delta_sign=-1
  parts.setdefault(hour,[]).append({'t':t,'up':vv if upsign>0 else 0.,'down':vv if upsign<0 else 0.,'delta':vv*delta_sign,'v':vv});prev_close=cc
 up=np.full(n,np.nan);down=up.copy();delta=up.copy();cvd=up.copy();cvdo=up.copy();cvdh=up.copy();cvdl=up.copy();dh=up.copy();dl=up.copy();coverage=[];curday=None;running=0.
 for hour in sorted(parts):
  if hour not in hourmap:continue
  j=hourmap[hour];p=parts[hour]
  if len(p)!=60 or any(p[k+1]['t']-p[k]['t']!=60000 for k in range(59)):continue
  assert abs(sum(x['v'] for x in p)-v[j])<1e-4,(hour,'minute/hour volume mismatch')
  day=hour//86400000
  if day!=curday:curday=day;running=0.
  path=np.r_[0.,np.cumsum([x['delta'] for x in p])];up[j]=sum(x['up'] for x in p);down[j]=sum(x['down'] for x in p);delta[j]=path[-1];dh[j]=path.max();dl[j]=path.min();cvdo[j]=running;cvdh[j]=running+path.max();cvdl[j]=running+path.min();running+=path[-1];cvd[j]=running;coverage.append(j)
 update(34,[('CVD intrabar1m, fechamento',cvd)],'Delta por direção dos candles reais de1m; doji usa C anterior e mantém polaridade em empate; soma diáriaUTC.','É estimativa por direção intrabar, não contagem de agressores. CamposOHLC deCVD estão noJSON.',structured={'intrabar':'1m','reset':'1D UTC','tick_based':False,'first_direction':'positive','doji_equal_previous':'carry_last_sign'},units='Delta acumulado (BTC)')
 update(116,[('UpVolume1m',up),('DownVolume1m (visual negativo)',-down)],'Soma dos volumes de1m conforme C>O ou C<O; doji compara C com C anterior e empate é alta.','Divisão por direção dos candles de1m; não deve ser chamada de agressão real.',structured={'intrabar':'1m','equal_open_close_and_previous':'up'},units='Volume (BTC)')
 Q[116]['bar']=True
 update(120,[('Delta1m, fechamento',delta)],'Delta por polaridade dos candles reais de1m; abertura do candle deDelta=0; H/L do caminho acumulado intrahora.','A barra final é o saldo; oJSON preserva abertura, máxima, mínima e fechamento doDelta estimado.',structured={'intrabar':'1m','tick_based':False,'open':0,'doji_equal_previous':'carry_last_sign'},units='Delta (BTC)')
 Q[120]['bar']=True;Q[34]['details']={'ohlc':{'open':cvdo,'high':cvdh,'low':cvdl,'close':cvd}};Q[120]['details']={'ohlc':{'open':np.where(np.isfinite(delta),0.,np.nan),'high':dh,'low':dl,'close':delta}}
 # Data requirements intentionally not replaced with synthetic numbers.
 missing={3:'Exige universo de ativos e contagens de altas/baixas. BTC isolado não representa amplitude.',4:'Exige universo de ativos e contagens de altas/baixas; universo não foi definido.',35:'Exige volumes de vários ativos em alta/baixa; não é CVD deBTC.',63:'Exige efemérides/calendário astronômico. OHLCV não contém fases reais daLua.',74:'OpenInterest pertence a contratos derivativos. Não há contratos em aberto emBTCUSDT Spot.',83:'Exige projeções publicadas por analistas; não há preços-alvo deBTC nesse conjunto deklines.'}
 for i,reason in missing.items():update(i,[],'Sem parâmetro numérico aplicado: dados externos ausentes.',reason,structured={'calculated':False,'missing_requirement':reason});Q[i]['details']={'reason':reason}
 # Confirmed pivots and geometry from real prices, with explicit independent selection.
 ev=pivots(3,3);recent=[e for e in ev if e['confirmation_index']>=lo]
 zig=[]
 for e in ev:
  p=(e['pivot_index'],e['price'],e['type'],e['confirmation_index'])
  if not zig:zig.append(p)
  elif p[2]==zig[-1][2]:
   if (p[1]>zig[-1][1] and p[2]=='high') or (p[1]<zig[-1][1] and p[2]=='low'):zig[-1]=p
  elif abs(p[1]/zig[-1][1]-1)>=.02:zig.append(p)
 for i,right in [(77,3),(125,2)]:
  events=pivots(right,right);hi=np.full(n,np.nan);ll=hi.copy()
  for e in events:(hi if e['type']=='high' else ll)[e['confirmation_index']]=e['price']
  update(i,[('Topo confirmado',hi),('Fundo confirmado',ll)],f'Pivôs{right}/{right}; empate de extremos aceito; valores alinhados na confirmação.',f'A marca só existe{right} barras após o extremo; linha pontilhada identifica o atraso.',True,{'left':right,'right':right,'alignment':'confirmation','equal_extrema_allowed':True});Q[i]['events']=events
 # Anchors are last alternating confirmed pivots, selected retrospectively for the example.
 altern=[]
 for e in ev:
  if not altern or e['type']!=altern[-1]['type']:altern.append(e)
  elif (e['price']>altern[-1]['price'] if e['type']=='high' else e['price']<altern[-1]['price']):altern[-1]=e
 anchors=altern[-3:]
 for i in [11,12,14]:Q[i]['details']['anchors']=anchors;Q[i]['structured_parameters']={'pivot_left':3,'pivot_right':3,'anchor_selection':'last confirmed alternating pivots','equivalence_to_builtin':False}
 a,b,cc=anchors;available=cc['confirmation_index'];start=available
 ext=[]
 for ratio in [1.,1.272,1.618]:
  arr=np.full(n,np.nan);arr[start:]=cc['price']+ratio*(b['price']-a['price']);ext.append((f'Extensão{ratio:g}',arr))
 update(11,ext,'Pivôs3/3 reais; três âncoras confirmadas; C+r×(B−A), r=1/1,272/1,618; níveis só após confirmação deC.','Adaptação geométrica independente; não replica a seleção automática doTradingView.',True);Q[11]['structured_parameters']['ratios']=[1,1.272,1.618]
 retr=[]
 for ratio in [.382,.5,.618]:
  arr=np.full(n,np.nan);arr[start:]=cc['price']-ratio*(cc['price']-b['price']);retr.append((f'Retração{ratio:g}',arr))
 update(12,retr,'Último movimento entre dois pivôs3/3 reais; retrações38,2/50/61,8%; só após confirmar o extremo final.','Âncoras mudam os níveis; não há probabilidade de acerto embutida.',True);Q[12]['structured_parameters']['ratios']=[.382,.5,.618]
 midpoint_x=(b['pivot_index']+cc['pivot_index'])/2;midpoint_y=(b['price']+cc['price'])/2;slope=(midpoint_y-a['price'])/(midpoint_x-a['pivot_index']);fork=[]
 for label,point in [('Mediana',a),('ParalelaB',b),('ParalelaC',cc)]:
  arr=point['price']+slope*(X-point['pivot_index']);arr[:start]=np.nan;fork.append((label,arr))
 update(14,fork,'Garfo deAndrews por três pivôs3/3 reais; medianaA→ponto médioBC; paralelas porB eC; desenho após confirmação deC.','Seleção independente de três âncoras; não reproduz filtros doAutoPitchfork.',True)
 lows=[e for e in ev if e['type']=='low'][-2:];aa,bb=lows;line=aa['price']+(bb['price']-aa['price'])/(bb['pivot_index']-aa['pivot_index'])*(X-aa['pivot_index']);line[:bb['confirmation_index']]=np.nan
 update(15,[('Linha por dois fundos confirmados',line)],'Dois últimos fundos3/3 confirmados; extensão linear após confirmação do segundo.','Adaptação independente; o built-in usa outros filtros e pode selecionar outras linhas.',True,{'left':3,'right':3,'anchor_type':'last two confirmed lows'});Q[15]['details']['anchors']=lows
 # Prior UTC day OHLC and volume profile approximation from real1m bars.
 prevday=int(days[-1]-1);minute_prev=[row for row in mins if row[0]//86400000==prevday];profile=[]
 if len(minute_prev)==1440:
  prices=np.array([(float(k[2])+float(k[3])+float(k[4]))/3 for k in minute_prev]);volumes=np.array([float(k[5]) for k in minute_prev]);edges=np.linspace(min(float(k[3]) for k in minute_prev),max(float(k[2]) for k in minute_prev),25);hist,edges=np.histogram(prices,bins=edges,weights=volumes);centers=(edges[:-1]+edges[1:])/2;imax=int(hist.argmax());left=right=imax;amount=hist[imax]
  while amount<.7*hist.sum() and (left>0 or right<23):
   lv=hist[left-1] if left>0 else -1;rv=hist[right+1] if right<23 else -1
   if rv>lv:right+=1;amount+=hist[right]
   else:left-=1;amount+=hist[left]
  for label,val in [('POC aprox.',centers[imax]),('VAL aprox.',edges[left]),('VAH aprox.',edges[right+1]),('High dia anterior',daily[prevday]['high']),('Low dia anterior',daily[prevday]['low'])]:
   arr=np.full(n,np.nan);arr[days==days[-1]]=val;profile.append((label,arr))
  Q[13]['details']['profile']={'edges':edges,'volume_per_bin':hist,'poc_bin':imax,'value_area_left':left,'value_area_right':right,'source_day_utc':utc(prevday*86400000)[:10]}
 update(13,profile,'DiaUTC anterior;24 faixas; volume de cada candle real de1m alocado ao preço típico; área de70% expandida contiguamente a partir doPOC.','Aproximação por candles de1m, não distribuição dos negócios por preço nem réplica exata doAutoKeyLevels.',True,{'bins':24,'value_area_fraction':.7,'source_interval':'1m','price_allocation':'HLC3','period':'previous complete UTC day'})
 update(21,[],'OHLC reais; pavios e corpo com largura visual igual; últimas60 horas.','É uma forma de desenhar candles, sem bandas estatísticas.',True,{'wide_wicks':True,'display_bars':60})
 angle=(B.ema(c,34)-B.shift(B.ema(c,34),1))/B.atr
 update(29,[('ΔEMA34 / ATR14',angle)],'Mapa simplificado: ΔEMA34/ATR14; positivo>0,10, negativo<−0,10, neutro entre ambos.','Adaptação normalizada por volatilidade, sem reproduzir o algoritmo exato doChopZone.',structured={'ema':34,'atr':14,'thresholds':[-.1,.1]},units='Inclinação / ATR')
 gaps=[]
 for j in range(1,n):
  if l[j]>h[j-1]:gaps.append({'index':j,'direction':'up','lower':float(h[j-1]),'upper':float(l[j])})
  elif h[j]<l[j-1]:gaps.append({'index':j,'direction':'down','lower':float(h[j]),'upper':float(l[j-1])})
 update(46,[],'Gap de amplitude: L atual>H anterior ou H atual<L anterior; busca nas4.000 horas reais.','Não confundir falta de sobreposição dos preços com um candle ausente no arquivo.',True,{'type':'non-overlapping consecutive ranges','search_bars':4000});Q[46]['events']=gaps
 xx=X[-120:];fitcoef=np.polyfit(xx,c[-120:],1);fit=np.polyval(fitcoef,xx);resstd=np.std(c[-120:]-fit);lines=[]
 for k in [0,2,-2]:
  arr=np.full(n,np.nan);arr[-120:]=fit+k*resstd;lines.append((f'Regressão +{k}σ resíduos',arr))
 update(57,lines,'RegressãoOLS das últimas120 barras; ±2 desvios populacionais dos resíduos; janela fixa.','Ajuste retrospectivo ao fim da janela. Não estava disponível na primeira barra do trecho.',True,{'length':120,'residual_stddev_ddof':0,'multiplier':2,'retrospective':True})
 update(66,[],'CaixasOHLC de cada diaUTC; dia atual parcial identificado; semHeikinAshi.','Máxima/mínima de dias fechados só eram definitivas no fechamento; a caixa atual ainda pode mudar.',True,{'period':'1D UTC','current_day':'partial','heikin_ashi':False});Q[66]['details']['daily']=daily
 # Missed pivots: identify only after an entire observation block has ended.
 for i,block in [(93,8),(95,24)]:
  line=np.full(n,np.nan);missed=[];groups=ts//(block*3600000)
  for group in np.unique(groups)[1:]:
   prev=np.flatnonzero(groups==group-1);cur=np.flatnonzero(groups==group)
   if len(prev)!=block or len(cur)!=block:continue
   p=(h[prev].max()+l[prev].min()+c[prev[-1]])/3
   if i==93:line[cur]=p
   if not np.any((l[cur]<=p)&(h[cur]>=p)):missed.append({'confirmation_index':int(cur[-1]),'price':float(p),'block_hours':block})
  update(i,[('Pivô do bloco anterior',line)] if i==93 else [],f'Pivô(H+L+C)/3 do blocoUTC anterior de{block}h; ausência de toque conhecida só ao fechar todo o bloco seguinte.','Adaptação: o nível não tocado não cria obrigação de retorno nem estava confirmado no início da observação.',True,{'block_hours':block,'missed_confirmation':'end of next complete block'});Q[i]['events']=missed
 # Causal divergence confirmations, with explicit independent rules.
 filter21=B.RSI(c,21)
 for i,osc,left,right,extra in [(94,B.close-B.shift(B.close,20),5,5,True),(98,B.rsi,5,5,False)]:
  events=pivots(left,right);bull=[];bear=[];previous={};series=np.full(n,np.nan)
  for e in events:
   old=previous.get(e['type']);j=e['pivot_index'];ok=old is not None and 5<=j-old['pivot_index']<=60
   if ok:
    q=old['pivot_index'];is_bear=e['type']=='high' and e['price']>old['price'] and osc[j]<osc[q];is_bull=e['type']=='low' and e['price']<old['price'] and osc[j]>osc[q]
    if extra:is_bear=is_bear and np.nanmax(filter21[q:j+1])>=70;is_bull=is_bull and np.nanmin(filter21[q:j+1])<=30
    if is_bear or is_bull:
     e=dict(e);e['previous_pivot_index']=q;e['direction']='bullish' if is_bull else 'bearish';(bull if is_bull else bear).append(e);series[e['confirmation_index']]=1 if is_bull else -1
   previous[e['type']]=e
  update(i,[('Momentum20' if extra else 'RSI14',osc)],'Pivôs5/5 do preço; distância5–60 barras; divergência regular pela comparação do oscilador nos mesmos extremos.'+(' FiltroRSI21 extremo30/70 entre os pivôs.' if extra else ''),'Detector independente, não reprodução certificada doKnoxville/RSIDivergence. Marcas só na confirmação.',structured={'left':5,'right':5,'min_pivot_distance':5,'max_pivot_distance':60,'oscillator':'Momentum20' if extra else 'RSI14','rsi_filter':[21,30,70] if extra else None});Q[i]['events']=bull+bear
 rk=B.stoch;rb=cross(B.macd,0)&(rk<20);rs=below(B.macd,0)&(rk>80)
 update(96,[('MACD12/26',B.macd),('EstocásticoK14,3',rk)],'MACD12/26 cruza zero junto comK(14,3)<20 para condição de alta; caso simétrico comK>80 para baixa.','Conjunção lógica em dados reais; pode não haver sinal no trecho. Não utiliza cruzamento MACD/sinal.',structured={'macd_fast':12,'macd_slow':26,'stochastic_length':14,'k_smoothing':3,'levels':[20,80]});Q[96]['events']=[{'confirmation_index':int(j),'direction':'bullish' if rb[j] else 'bearish'} for j in np.flatnonzero(rb|rs)]
 # Actual monthly seasonality, excluding partial/missing-hour months.
 full=json.load(gzip.open(R/'data/BTCUSDT-1h-historico-klines.json.gz','rt'));months={}
 for row in full:months.setdefault(utc(row[0])[:7],[]).append(row)
 samples=[]
 for tag,a in months.items():
  dt=pd.Timestamp(tag+'-01',tz='UTC');expected=dt.days_in_month*24
  if len(a)!=expected or a[0][0]!=int(dt.timestamp()*1000) or any(a[j+1][0]-a[j][0]!=3600000 for j in range(len(a)-1)):continue
  samples.append({'month':tag,'calendar_month':dt.month,'open':float(a[0][1]),'close':float(a[-1][4]),'return_pct':100*(float(a[-1][4])/float(a[0][1])-1)})
 stats=[]
 for m in range(1,13):
  vals=[s['return_pct'] for s in samples if s['calendar_month']==m];stats.append({'calendar_month':m,'sample_count':len(vals),'mean_return_pct':float(np.mean(vals)),'stddev_sample_pct':float(np.std(vals,ddof=1)) if len(vals)>1 else None})
 update(101,[],'Retorno mensal(C fim/O início−1)×100; somente mesesUTC completos e sem lacunas do histórico2017–2026; média e desvio amostral por mês.','Não inclui o mês atual nem agosto2017 parcial. Tamanhos de amostra por mês são informados; sazonalidade não é previsão.',structured={'return':'close/open-1','complete_months_only':True,'exclude_missing_hours':True,'stddev_ddof':1});Q[101]['details']={'samples':samples,'statistics':stats}
 # Real MAs group, same supported group choice as the preceding strategy report.
 votes=[]
 for p in [10,20,30,50,100,200]:
  for name,func in [('SMA',B.sma),('EMA',B.ema)]:
   ma=func(c,p);rv=np.where(np.isfinite(ma),np.sign(c-ma),np.nan);votes.append((name+str(p),rv))
 for name,ma in [('HMA9',B.hma(c,9)),('VWMA20',B.roll(c*v,20,'sum')/B.roll(v,20,'sum'))]:votes.append((name,np.where(np.isfinite(ma),np.sign(c-ma),np.nan)))
 cv=B.roll_mid(9);bs=B.roll_mid(26);sa=(cv+bs)/2;sb=B.roll_mid(52);rv=np.where((sa>sb)&(bs>sa)&(cv>bs)&(c>cv),1.,np.where((sa<sb)&(bs<sa)&(cv<bs)&(c<cv),-1.,0.));rv[~np.isfinite(sb)]=np.nan;votes.append(('Ichimoku9/26/52',rv));rating=np.mean([vv for name,vv in votes],axis=0)
 update(108,[('TechnicalRating: grupoMAs15',rating)],'GrupoMAs:12 SMA/EMA(10/20/30/50/100/200), HMA9, VWMA20, Ichimoku9/26/52; média dos15 votos−1/0/+1; limiares±0,1/±0,5.','Grupo de médias calculado com preços reais; grupo de11 osciladores e ratingAll não calculados nem inventados.',structured={'rating_group':'MAs','constituents':15,'sma_ema_lengths':[10,20,30,50,100,200],'hma':9,'vwma':20,'ichimoku':[9,26,52],'ichimoku_spans':'computed without graphical displacement','all_rating_calculated':False});Q[108]['details']={'component_votes':dict(votes)};Q[108]['levels']=[-.5,-.1,.1,.5]
 update(110,[],'Recortes analíticos UTC07–15 e13–21, sobrepostos sobre preços reais; não são horários oficiais de bolsas.','BTC Spot negocia24h; não simula abertura/fechamento de uma bolsa nem calendário de feriados.',True,{'timezone':'UTC','sessions':[[7,15],[13,21]],'official_exchange_sessions':False})
 visible=np.full(n,np.nan);visible[lo:]=c[lo:].mean()
 update(117,[('Média deC na janela visível',visible)],'Média aritmética dos240 fechamentos da janela gráfica fixa; cálculo retrospectivo.', 'Mudar a área visível muda a média; não é um indicador causal disponível na primeira barra da janela.',True,{'visible_bars':240,'source':'close','retrospective':True})
 update(126,[],'Pivôs3/3 alternados; reversão mínima2%; substitui pelo extremo mais forte do mesmo lado.','Zigzag simplificado e retrospectivo: última perna pode ser revisada. Eventos de confirmação estão separados.',True,{'left':3,'right':3,'minimum_reversal_pct':2,'repainting':True});Q[126]['details']['zigzag']=[{'pivot_index':j,'price':price,'type':typ,'confirmation_index':confirmed} for j,price,typ,confirmed in zig]
 # Supplement plotted standard indicators with all charted components.
 Q[64]['events']=[{'confirmation_index':int(j),'direction':'bullish' if cross(B.ma9,B.ma21)[j] else 'bearish'} for j in np.flatnonzero(cross(B.ma9,B.ma21)|below(B.ma9,B.ma21))]
 Q[67]['series'].append(('HistogramaMACD',B.macd-B.signal))
 Q[72]['series'] += [('SenkouA (valor no cálculo)',B.spanA),('SenkouB (valor no cálculo)',B.spanB)]
 Q[72]['details']['graphical_offsets']={'SenkouA':26,'SenkouB':26,'Chikou':-26};Q[72]['read']+=' As séries noJSON estão no instante de cálculo; deslocamentos gráficos ficam em campo separado.'
 Q[119]['params']='Volume-base real Binance emBTC; SMA20; cor do histograma conformeC−O.'
 with gzip.open(R/'calculos/intrabarras_classificadas.csv.gz','wt',encoding='utf-8',newline='') as f:
  w=csv.writer(f);w.writerow(['open_time_ms','hour_open_time_ms','volume_btc','up_volume_btc','down_volume_btc','signed_delta_volume_btc'])
  for hour in sorted(parts):
   for row in parts[hour]:w.writerow([row['t'],hour,row['v'],row['up'],row['down'],row['delta']])
 from revisao_dados import complementar
 revision_info=complementar(B,Q,update)
 return {'intrabar_covered_indices':coverage,'monthly_samples':len(samples),**revision_info}

COLORS=['#137d75','#ce8626','#7554a8','#bd4459','#537eae']
LABELS={'calculado':'Cálculo sobre dados reais','externo_ausente':'Dado externo ausente — sem valor inventado','adaptacao':'Adaptação explícita sobre dados reais','aproximacao':'Aproximação sobre dados reais','retrospectivo':'Visualização retrospectiva sobre dados reais','grupo_parcial':'Grupo MAs calculado — rating All não calculado','recorte_horario':'Recorte horário ilustrativo sobre preços reais'}
LABELS.update({'universo_definido':'Universo real definido: 5 pares Binance Spot','efemerides':'Calendário lunar calculado pelas datas UTC reais','derivativo_complementar':'Exemplo real de futuros · separado do mercado Spot','fonte_analistas_ausente':'Consenso de analistas não disponível neste estudo','grupo_selecionado':'Technical Ratings · opção Médias (15 componentes)'})
def drawcandles(ax,xx,oo,hh,ll,cc):
 for j,x in enumerate(xx):
  color='#168872' if cc[j]>=oo[j] else '#bd4d60';ax.vlines(x,ll[j],hh[j],color=color,lw=.6);ax.add_patch(Rectangle((x-.31,min(oo[j],cc[j])),.62,max(abs(oo[j]-cc[j]),.01),facecolor=color,edgecolor=color,lw=.3))
def plot(i,q):
 start=n-60 if i==21 else lo;xx=X[start:];osc=not q.get('overlay',False);special=i==101
 if i==83:
  import textwrap
  f,ax=plt.subplots(figsize=(12,5),layout='constrained');ax.set_axis_off();f.patch.set_facecolor('#f6f8fb')
  ax.text(.04,.87,'083 · Price target',transform=ax.transAxes,fontsize=21,color='#12304a',fontweight='bold')
  ax.text(.04,.70,'Este indicador exige uma fonte de previsões de analistas.',transform=ax.transAxes,fontsize=14,color='#12304a')
  lines=['Não foi obtida uma série verificada de consenso para o exemplo BTCUSDT deste pacote.','Mínimo, média e máximo precisam vir de projeções externas, com data de publicação e horizonte.','Esses valores não podem ser reconstruídos a partir dos candles. A ficha e o gráfico didático original estão preservados.']
  for yy,line in zip([.53,.36,.19],lines):ax.text(.04,yy,'\n'.join(textwrap.wrap(line,104)),transform=ax.transAxes,fontsize=12,color='#42566d',va='center')
  path=f'images/{i:03d}-{slug(rows[i-1]["name"])}.png';f.savefig(R/path,dpi=130);plt.close(f);return path,start

 if special:
  f,ax=plt.subplots(figsize=(12,6.8),layout='constrained');axes=[ax];stats=q['details']['statistics'];means=[s['mean_return_pct'] for s in stats];err=[s['stddev_sample_pct'] or 0 for s in stats]
  ax.bar(np.arange(1,13),means,yerr=err,capsize=4,color=np.where(np.array(means)>=0,'#168872','#bd4d60'));ax.axhline(0,color='gray',lw=.8);ax.set_xticks(np.arange(1,13),['Jan','Fev','Mar','Abr','Mai','Jun','Jul','Ago','Set','Out','Nov','Dez']);ax.set_ylabel('Retorno mensal médio ±1 desvio amostral (%)');ax.set_xlabel('Meses UTC completos e sem lacunas; amostras variam por mês')
  for j,s in enumerate(stats,1):ax.text(j,means[j-1],f" n={s['sample_count']}",fontsize=8,ha='center',va='bottom' if means[j-1]>=0 else 'top')
 else:
  f,aa=plt.subplots(2 if osc else 1,1,figsize=(12,6.8),squeeze=False,sharex=osc,gridspec_kw={'height_ratios':[2,1.25]} if osc else None,layout='constrained');axes=list(aa[:,0]);price=axes[0];sub=axes[-1]
  drawcandles(price,xx,o[start:],h[start:],l[start:],c[start:]);price.set_ylabel('BTC/USDT · USDT');price.plot([],[],color='#168872',label='Candles reais Binance1h')
  if q['status']=='externo_ausente':
   import textwrap
   sub.set_ylim(0,1);sub.set_yticks([]);sub.text(.02,.55,'\n'.join(textwrap.wrap(q['read'],105)),transform=sub.transAxes,fontsize=11,color='#733a42',va='center',bbox={'facecolor':'#fff2ee','edgecolor':'#e6c9bf','pad':10});sub.set_ylabel('Não calculado')
  elif i in [34,120]:
   dd=q['details']['ohlc'];ids=np.arange(start,n);good=np.isfinite(dd['open'][start:]);drawcandles(sub,ids[good],dd['open'][start:][good],dd['high'][start:][good],dd['low'][start:][good],dd['close'][start:][good]);sub.set_ylabel(q['units']);sub.axhline(0,color='gray',lw=.7);sub.plot([],[],color='#7554a8',label='OHLC do delta estimado por candles1m')
  elif i==96:
   sub.plot(xx,B.macd[start:],label='MACD12/26',color=COLORS[0]);sub.axhline(0,color='gray',lw=.7);twin=sub.twinx();twin.plot(xx,B.stoch[start:],label='K14,3',color=COLORS[1]);twin.set_ylim(0,100);twin.set_ylabel('EstocásticoK (0–100)');twin.axhline(20,color=COLORS[1],ls=':',lw=.6);twin.axhline(80,color=COLORS[1],ls=':',lw=.6);twin.legend(loc='upper right',fontsize=7);sub.set_ylabel('MACD (USDT)')
  else:
   for j,(name,y) in enumerate(q['series']):
    y=np.asarray(y);offset=26 if i==72 and name.startswith('Senkou') else 0
    if i in [77,125]:sub.scatter(xx,y[start:],marker='v' if j==0 else '^',s=18,color=COLORS[j],label=name,zorder=5)
    elif q.get('bar') and (j==0 or i==116):sub.bar(xx,y[start:],width=.85,color=np.where(y[start:]>=0,'#168872','#bd4d60') if i!=116 else COLORS[j],alpha=.65,label=name)
    else:sub.plot(xx+offset,y[start:],lw=1,label=name,color=COLORS[j%len(COLORS)])
   if i==72:sub.plot(xx-26,c[start:],color='gray',lw=.7,label='Chikou (C deslocado−26)')
   sub.set_ylabel(q['units'] if osc else 'BTC/USDT · USDT')
   for level in q.get('levels',[]):sub.axhline(level,color='gray',lw=.6,ls='--')
  if i==21:
   for j in xx:price.add_patch(Rectangle((j-.31,l[j]),.62,h[j]-l[j],facecolor='#567caa',alpha=.25))
  if i==66:
   for day,d in q['details']['daily'].items():
    if d['last']<start:continue
    price.add_patch(Rectangle((d['first']-.5,d['low']),d['last']-d['first']+1,d['high']-d['low'],facecolor='none',edgecolor='#7461a8',lw=1))
    if not d['complete']:price.text((d['first']+d['last'])/2,d['high'],'dia parcial',fontsize=7,ha='center',va='bottom')
  if i in [11,12,14,15]:
   anchors=q['details'].get('anchors',[])
   for e in anchors:
    if e['pivot_index']>=start:price.scatter(e['pivot_index'],e['price'],color='#ce8626',s=25,zorder=7)
  if i==46:
   for e in q['events']:
    if start<=e['index']<n:price.add_patch(Rectangle((e['index']-.5,e['lower']),min(12,n-e['index']),e['upper']-e['lower'],color='#ce8626',alpha=.2))
   count=sum(start<=e['index']<n for e in q['events']);price.text(.01,.96,f'{count} gap(s) de amplitude no trecho visível; {len(q["events"])} no bloco de cálculo',transform=price.transAxes,va='top',fontsize=8)
  if i in [93,95]:
   for e in q['events']:
    j=e['confirmation_index']
    if j>=start and j<n-1:price.plot([j,n-1],[e['price'],e['price']],ls='--',lw=.7,color='#7554a8')
  if i==110:
   day0=int(ts[start]//86400000);day1=int(ts[-1]//86400000)
   for day in range(day0,day1+1):
    for off,end,color in [(7,15,'#168872'),(13,21,'#ce8626')]:
     a=(day*86400000+off*3600000-ts[0])/3600000;b=(day*86400000+end*3600000-ts[0])/3600000;price.axvspan(a,b,color=color,alpha=.07)
  if i==126:
   zz=q['details']['zigzag'];zvis=[e for e in zz if e['pivot_index']>=start-20]
   if zvis:price.plot([e['pivot_index'] for e in zvis],[e['price'] for e in zvis],'-o',ms=3,lw=1.2,color='#ce8626',label='Zigzag2% retrospectivo')
  if i==63:
   for event in q['events']:
    ex=(event['time_ms']-ts[0])/3600000
    if start<=ex<=n:
     sub.axvline(ex,color='#7554a8',ls=':',lw=.7);sub.text(ex,50,event['phase'],rotation=90,fontsize=7,color='#7554a8',va='center')
  if i in [64,77,94,96,98,125]:
   selected=[e for e in q['events'] if start<=e['confirmation_index']<n]
   for e in selected:
    j=e['confirmation_index'];co='#168872' if e.get('direction','')=='bullish' or e.get('type')=='low' else '#bd4d60';price.axvline(j,color=co,lw=.6,ls=':')
    if 'pivot_index' in e:price.plot([e['pivot_index'],j],[e['price'],c[j]],lw=.5,ls=':',color=co)
   if i in [94,96,98]:price.text(.01,.97,f'{len(selected)} condição(ões) confirmada(s) no trecho; sem operações simuladas',transform=price.transAxes,va='top',fontsize=8)
  maxx=n+25 if i==72 else n-1;minx=start-26 if i==72 else start;price.set_xlim(minx,maxx)
  ticks=np.linspace(start,n-1,5,dtype=int)
  for ax in axes:ax.set_xticks(ticks);ax.set_xticklabels([utc(ts[t])[5:16].replace('T','\n') for t in ticks],fontsize=8)
  axes[-1].set_xlabel('Data e hora UTC · candles reais BTC/USDT de1h')
 for ax in axes:
  ax.grid(alpha=.15);handles,labels=ax.get_legend_handles_labels()
  if handles:ax.legend(loc='best',fontsize=7,ncol=2 if len(handles)>3 else 1)
 f.suptitle(f'{i:03d} · {rows[i-1]["name"]}\n{LABELS[q["status"]]}\n'+('Histórico mensal real2017–2026 · amostras completas' if special else f'BTC/USDT Spot · {utc(ts[start])[:16]} a {utc(ts[-1]+3599999)[:16]} UTC · sem sinais de rentabilidade'),fontsize=10,fontweight='bold')
 path=f'images/{i:03d}-{slug(rows[i-1]["name"])}.png';f.savefig(R/path,dpi=130);plt.close(f);return path,start

def parameter_md(q):
 params={'Configuração utilizada':q['params'],'Níveis de referência':q.get('levels',[]),'Tipo de exemplo':LABELS[q['status']]}
 params.update(q['structured_parameters']);return '| Parâmetro | Valor usado |\n|---|---|\n'+'\n'.join('| '+str(k).replace('|','\\|')+' | '+(v if isinstance(v,str) else json.dumps(v,ensure_ascii=False)).replace('|','\\|')+' |' for k,v in params.items())
def main():
 info=prepare();assert set(Q)==set(range(1,128))
 dump('data/BTCUSDT-1h-janela-recente-klines.json',B.kl[lo:]);dump('calculos/parametros_comuns.json',{'symbol':'BTCUSDT','interval':'1h','timezone':'UTC','calculation_bars':n,'display_bars':VIEW,'minimum_prior_bars_for_common_display':n-VIEW,'first_calculation_open_utc':utc(ts[0]),'last_closed_candle_utc':utc(ts[-1]+3599999),'nan_encoding':None,'parameter_optimization':False,'profitability_backtest':False,'revision':2,'additional_real_breadth_universe':info['breadth_symbols'],'moon_ephemeris_engine':info['moon_ephemeris_engine'],'oi_market_separate_from_spot':'BTCUSDT USD-M perpetual','remaining_missing_analyst_consensus_ids':[83],'historical_btc_bars_preserved':81149,'data_synthetic':False,'intrabar_interval':'1m','comparison_symbol':'ETHUSDT','minimum_continuous_window':True})
 # Store every numerical intermediate for independent audit, not just plotted lines.
 intermediates={key:clean(val) for key,val in vars(B).items() if isinstance(val,np.ndarray) and val.ndim==1 and len(val)==n}
 dump('calculos/intermediarios_completos.json.gz',{'alignment':'índice de data/BTCUSDT-1h-calculo.json.gz','columns':intermediates})
 (R/'calculos/intermediarios_completos.csv.gz').parent.mkdir(exist_ok=True)
 with gzip.open(R/'calculos/intermediarios_completos.csv.gz','wt',encoding='utf-8',newline='') as f:
  w=csv.writer(f);keys=list(intermediates);w.writerow(['index','open_time_utc']+keys)
  for j in range(n):w.writerow([j,utc(ts[j])]+[intermediates[key][j] for key in keys])
 summary=[];chapters=[];toc=[]
 for i,row in enumerate(rows,1):
  q=Q[i];path,start=plot(i,q);stem=f'{i:03d}-{slug(row["name"])}';orig=f'images/originais_pdf/indicador_{i:03d}.png';assert (R/orig).exists()
  params={'id':i,'name':row['name'],'configuration':q['params'],'specific':q['structured_parameters'],'levels':q.get('levels',[]),'units':q['units'],'status':q['status'],'common_parameters_file':'parametros_comuns.json'}
  dump(f'calculos/{stem}-parametros.json',params)
  calculated={'id':i,'name':row['name'],'status':q['status'],'parameters':params,'source_klines':'../data/BTCUSDT-1h-calculo.json.gz','bar_indices':list(range(n)),'open_time_ms':ts,'series':{name:val for name,val in q['series']},'events':q['events'],'details':q['details'],'reading':q['read'],'not_a_profitability_test':True}
  dump(f'calculos/{stem}-completo.json.gz',calculated)
  with gzip.open(R/f'calculos/{stem}-series.csv.gz','wt',encoding='utf-8',newline='') as f:
   w=csv.writer(f);w.writerow(['index','open_time_utc']+[name for name,y in q['series']])
   for j in range(n):w.writerow([j,utc(ts[j])]+[clean(y[j]) for name,y in q['series']])
  detail={}
  for key,value in q['details'].items():
   if key in ['ohlc','component_votes']:detail[key]={name:clean(vals[start:]) for name,vals in value.items()}
   else:detail[key]=clean(value)
  dump(f'data/{stem}-exemplo.json',{'id':i,'name':row['name'],'symbol':'BTCUSDT','interval':'1h','data_synthetic':False,'status':q['status'],'global_indices_in_calculation':list(range(start,n)),'klines_file':'BTCUSDT-1h-janela-recente-klines.json','klines_local_start_index':start-lo,'series':{name:clean(y[start:]) for name,y in q['series']},'events':[e for e in q['events'] if e.get('confirmation_index',e.get('index',0))>=start],'details':detail,'parameters_file':f'../calculos/{stem}-parametros.json','complete_calculation_file':f'../calculos/{stem}-completo.json.gz','original_pdf_page':i+4,'profitability':None})
  last=[]
  for name,y in q['series']:
   valid=np.flatnonzero(np.isfinite(y))
   if len(valid) and valid[-1]>=start:last.append(f'{name}: **{float(y[valid[-1]]):,.6g}** (barra {utc(ts[valid[-1]])})')
  sample=('\n\n'.join(last[:5]) if last else ('Sem valores de analistas: '+q['read'] if q['status'] in ['externo_ausente','fonte_analistas_ausente'] else 'Exemplo geométrico, visual ou de calendário; consulte as âncoras/eventos e tabelas doJSON.'))
  # Keep hypothetical arithmetic from the original text separate from the new actual-data chart.
  section=f'''<a id="indicador-{i:03d}"></a>
## {i:03d} — {row['name']}

**Família:** {row['family']} · **Natureza do exemplo novo:** {LABELS[q['status']]}.

### O que é e como interpretar

{row['definition']}

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** {row['example']}

**Cuidados:** {row['caution']}

**Dados necessários:** {row['data']}.

### Parâmetros usados no exemplo histórico

{parameter_md(q)}

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![{row['name']} — {LABELS[q['status']]}]({path})

**Como ler:** {q['read']}

**Valores do exemplo:** {sample}

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/{stem}-exemplo.json)
- [Parâmetros exatos — JSON](calculos/{stem}-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/{stem}-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/{stem}-series.csv.gz)
- [Candles reais da janela comum — JSON Binance12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído doPDF, com dados simulados]({orig})
- [Documentação oficial]({sources[row['source']]})

A ficha corresponde à **página{i+4} doPDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)
'''
  chapters.append(section);toc.append(f'| {i:03d} | [{row["name"]}](#indicador-{i:03d}) | {row["family"]} | {LABELS[q["status"]]} |')
  summary.append({'id':i,'name':row['name'],'family':row['family'],'status':q['status'],'series_count':len(q['series']),'image':path,'example_json':f'data/{stem}-exemplo.json','parameters_json':f'calculos/{stem}-parametros.json','original_pdf_page':i+4})
  if i%10==0:print(f'{i}/127 gerados',flush=True)
 dump('calculos/catalogo_indicadores.json',summary)
 counts={status:sum(s['status']==status for s in summary) for status in sorted(set(s['status'] for s in summary))}
 intro=f'''# Relatório dos127 indicadores doTradingView — ediçãoMarkdown com exemplos históricos

Preparado para César Antônio deMagalhães · 24 de novembro de2026.

Conversão ampliada do [relatorio_127_indicadores_tradingview.pdf](fontes/relatorio_127_indicadores_tradingview.pdf), seguindo a organização do tutorial `tutorial_estrategias_cripto_candles.md` e as decisões dos últimos prompts. As127 definições, os exemplos aritméticos e os cuidados do texto de origem foram preservados. Cada ficha inclui gráfico novo, parâmetros e arquivos numéricos separados. Os127 gráficos originais foram extraídos e vinculados para comparação.

## Revisão dos gráficos incompletos

Nesta revisão, as fichas003/004/035 usam um universo real e explícito de cinco pares; a ficha063 usa efemérides astronômicas; e a ficha074 usa OpenInterest real deBTCUSDT em futuros, separado doSpot. Os respectivos JSONs/CSVs e origens foram incluídos. Restou somente a ficha083 sem valores de consenso deanalistas, pois essa entrada não foi obtida e não pode ser deduzida dos candles. O Technical Ratings está configurado na opção MAs, com15 componentes calculados — uma opção válida do indicador.

## O que é real e o que é uma adaptação

Os novos gráficos utilizam **candles históricos reais BTC/USDT Spot de1h**, com timestampsUTC. O trecho gráfico comum contém as240 barras mais recentes disponíveis na coleta: **{utc(ts[lo])} a {utc(ts[-1]+3599999)}**. Os cálculos usam **{n:,} candles contínuos**, iniciados em **{utc(ts[0])}**, para aquecimento. O histórico de **81.149 candles**, deagosto2017 a24/11/2026, foi preservado para rastreabilidade e sazonalidade; os127 indicadores não foram recalculados em todas as81.149 barras, e não existe alegação debacktest desse universo.

Os arquivos deBTC/USDT usados no relatório anterior foram reaproveitados com os respectivosSHA-256 e a mesma data de corte. Os dados de **ETH/USDT de1h** para correlação e de **BTC/USDT de1m** para delta/UpDownVolume foram obtidos e preservados como complemento. A origem e os horários de coleta constam em [origemBTC](fontes/origem_btc_historico.json) e [dados complementares](fontes/origem_dados_complementares.json).

A classificação de cada ficha distingue cálculo, aproximação, adaptação, visualização retrospectiva e dados externos ausentes. Um algoritmo matemático implementado sobre cotações reais não é certificação de igualdade com a versão atual do built-in doTradingView. Seleção automática de âncoras, formatos visuais, inicialização e filtros podem diferir.

## Relação com os últimos pedidos sobre lucro

**Indicador não é estratégia.** ATR, volume, correlação, médias, fases daLua e ferramentas geométricas não definem por si só entrada, saída, quantidade e risco. Portanto, este pacote não inventa operações lucrativas para cada indicador, não transforma um toque numa linha em compra/venda e não atribui retorno a regras que oPDF não definiu.

Os exemplos são recentes e seus valores são reais; não foram escolhidos por lucro. Para procurar a operação lucrativa mais recente de uma estratégia baseada num indicador, é necessário definir regras completas e custos, como no pacote anterior das23 estratégias. Todos os sinais aqui representam condições de cálculo, não ordens preenchidas. Taxas e slippage não são aplicados a indicadores, porque não há carteira negociada neste documento.

## Convenções e limites

| Item | Convenção |
|---|---|
| Par / mercado / intervalo | BTCUSDT / BinanceSpot /1h |
| Fuso e tempos doJSON | UTC; Unix emmilissegundos |
| OHLCV | Abertura, máxima, mínima, fechamento e volume-baseBTC |
| Janela de cálculo |4.000 candles contínuos, sem preenchimento artificial de lacunas |
| Janela comum do gráfico | Últimas240 horas; exceções: WideLine60 horas e sazonalidade mensal |
| Precisão doJSON | Valores float64; ausência numérica=`null`, não zero inventado |
| Dados intrabar | Candles reais de1m; o cálculo por direção estima pressão, não classifica negócios individuais |
| Correlação | Pearson dos retornos deBTC/USDT eETH/USDT, alinhados peloUTC |
| Amplitude | Universo real fixo BTC/ETH/BNB/SOL/XRP contraUSDT; não é toda a bolsa |
| Fases lunares | Efemérides AstronomyEngine2.1.19 nas datasUTC dos candles |
| OpenInterest | Dataset separado BTCUSDT USD-M Futures; nunca atribuído aoSpot |
| Deslocamentos gráficos | Ichimoku eAlligator são identificados; não representam preços futuros |
| Pivôs/divergências | Confirmação registrada depois das barras à direita; não antecipada para o extremo |
| Parâmetros | Fixos e informados em cada ficha; sem otimização posterior |
| Carteira / resultado financeiro | Não simulados; indicador isolado não define negociação |

Os exemplos aritméticos do texto original podem usar preços redondos hipotéticos; estão identificados e não pertencem aos novos candles. Os gráficos antigos dentro de `images/originais_pdf` continuam simulados. Dados externos não disponíveis não são preenchidos com universos fictícios, OpenInterest Spot, projeções deanalistas ou fases lunares inventadas.

## Cálculos separados e uso noCandleLab

Os parâmetros e os cálculos completos ficam em `calculos/`. Os JSONs curtos em `data/` descrevem cada exemplo, com o índice e o vínculo para os cálculos integrais. O arquivo comum [BTCUSDT-1h-janela-recente-klines.json](data/BTCUSDT-1h-janela-recente-klines.json) é um array puro dos12 campos daBinance, adequado à importação de candles. Cada JSON de exemplo informa seu deslocamento dentro dessa janela comum.

Arquivos `.json.gz` e `.csv.gz` podem ser abertos porgzip/Python ou pelo script [descompactar anexos](scripts/descompactar_anexos.py). As imagens dependem da pasta `images` ao lado doMarkdown; extraia todo oZIP antes de abrir. O arquivo [metodologia_calculos.md](metodologia_calculos.md) explica fórmulas, inicialização, classificação e reprodução.

**Para análise porIA:** a referência a uma imagem não comprova leitura de seus pixels. Use os JSONs eCSV correspondentes para conferir os valores. Os campos`status`, `series`, `events` e`details` distinguem falta de dados, valores do indicador e confirmações temporais.

<a id="indice"></a>
## Índice dos127 indicadores

| Nº | Indicador | Família | Natureza do exemplo novo |
|---|---|---|---|
'''
 (R/'relatorio_127_indicadores_tradingview.md').write_text(intro+'\n'.join(toc)+'\n\n'+'\n'.join(chapters)+'\n## Fontes gerais\n\n- [Dados complementares da revisão](fontes/origem_revisao.json)\n- [Astronomy Engine — efemérides](https://github.com/cosinekitty/astronomy)\n- [BinancePublicData](https://github.com/binance/binance-public-data)\n- [Catálogo oficial deindicadores](https://www.tradingview.com/support/folders/43000587405-built-in-indicators/)\n\nOs artigos específicos estão vinculados nas127 fichas. A classificação e as adaptações desta edição são independentes doTradingView.\n',encoding='utf-8')
 dump('calculos/resumo_geracao.json',{'indicators':127,'new_figures':127,'original_figures':127,'calculation_bars':n,'historical_bars_preserved':81149,'classifications':counts,**info})
 from formatar_markdown import polish
 report=R/'relatorio_127_indicadores_tradingview.md';report.write_text(polish(report.read_text()))
 print('DONE',json.dumps(counts),flush=True)
if __name__=='__main__':main()
