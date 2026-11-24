"""Complementos reais para amplitude, calendário lunar e OI em mercado separado."""
from pathlib import Path
from datetime import datetime,timezone
import json,gzip,math
import numpy as np
import pandas as pd

def complementar(B,Q,update):
 R=B.ROOT;ts=B.ts;n=B.n;symbols=['BTCUSDT','ETHUSDT','BNBUSDT','SOLUSDT','XRPUSDT'];series={'BTCUSDT':B.kl}
 for sym in symbols[1:]:
  name='ETHUSDT-1h-comparacao.json.gz' if sym=='ETHUSDT' else f'{sym}-1h-amplitude.json.gz'
  with gzip.open(R/'data'/name,'rt') as f:series[sym]=json.load(f)
  assert [k[0] for k in series[sym]]==list(ts),sym
 prices=np.array([[float(k[4]) for k in series[sym]] for sym in symbols]);quote=np.array([[float(k[7]) for k in series[sym]] for sym in symbols]);returns=np.column_stack([np.full(len(symbols),np.nan),prices[:,1:]/prices[:,:-1]-1])
 adv=(returns>0).sum(axis=0).astype(float);dec=(returns<0).sum(axis=0).astype(float);same=(returns==0).sum(axis=0).astype(float);adv[0]=dec[0]=same[0]=np.nan
 net=np.nan_to_num(adv-dec,nan=0.);adl=np.cumsum(net);ratio=np.divide(adv,dec,out=np.full(n,np.nan),where=dec!=0)
 upvalue=np.where(returns>0,quote,0).sum(axis=0);downvalue=np.where(returns<0,quote,0).sum(axis=0);netvalue=upvalue-downvalue;netvalue[0]=0.;cvi=np.cumsum(netvalue)
 params={'universe':symbols,'universe_size':5,'interval':'1h','market':'Binance Spot','classification':'C atual comparado a C anterior por ativo','unchanged':'excluído de A/D; registrado separadamente','initial_bar':'linha inicia zero; comparação inicial ausente','complete_market_index':False}
 for i in [3,4,35]:Q[i]['status']='universo_definido'
 update(3,[('Linha A/D: 5 pares Spot',adl)],'Universo fixo BTC/ETH/BNB/SOL/XRP contra USDT; soma cumulativa de ativos em alta menos em baixa, por fechamento horário.','Amplitude calculada com preços reais de cinco pares; não representa toda a Binance nem um índice de ações.',structured=params,units='Saldo acumulado de ativos')
 update(4,[('Razão A/D: 5 pares Spot',ratio)],'Mesmo universo real de cinco pares; número em alta dividido pelo número em baixa; fechamento contra hora anterior.','Se nenhum ativo caiu, o denominador é zero: a razão fica ausente nessa hora. Isso é indefinição matemática, não falta do conjunto de dados.',structured={**params,'zero_declines':'null; razão indefinida'},units='Razão A/D')
 update(35,[('CVI: volume financeiro de 5 pares',cvi)],'Mesmo universo de cinco pares; acumula volume financeiro em USDT dos ativos em alta menos dos ativos em baixa.','Todos os volumes são quote asset volume em USDT; não soma BTC, ETH e outras unidades-base como se fossem iguais. Não é CVD de BTC.',structured={**params,'volume_field':7,'volume_currency':'USDT'},units='Saldo acumulado de volume (USDT)')
 details={'universe':symbols,'up_count':adv.tolist(),'down_count':dec.tolist(),'unchanged_count':same.tolist(),'quote_up_usdt':upvalue.tolist(),'quote_down_usdt':downvalue.tolist(),'alignment':'índices das 4.000 barras de BTCUSDT-1h-calculo.json.gz'}
 for i in [3,4,35]:Q[i]['details']=details
 (R/'calculos/amplitude-universo-5-pares.json').write_text(json.dumps({'symbol_order':symbols,'open_time_ms':list(map(int,ts)),'close_prices':prices.tolist(),'quote_volumes_usdt':quote.tolist(),'up_count':[None if not np.isfinite(v) else int(v) for v in adv],'down_count':[None if not np.isfinite(v) else int(v) for v in dec],'unchanged_count':[None if not np.isfinite(v) else int(v) for v in same]},ensure_ascii=False,separators=(',',':')))
 # Geocentric lunar ephemerides at actual UTC candle openings.
 import astronomy,importlib.metadata
 version=importlib.metadata.version('astronomy-engine');path=R/'data/fases-lunares-efemerides.json'
 if path.exists():
  lunar=json.loads(path.read_text());assert lunar['open_time_ms']==list(map(int,ts)) and lunar['engine_version']==version
 else:
  angles=[];fractions=[]
  for stamp in ts:
   d=datetime.fromtimestamp(int(stamp)/1000,timezone.utc);t=astronomy.Time.Make(d.year,d.month,d.day,d.hour,d.minute,d.second)
   angles.append(astronomy.MoonPhase(t));fractions.append(astronomy.Illumination(astronomy.Body.Moon,t).phase_fraction)
  events=[];d=datetime.fromtimestamp(int(ts[0])/1000,timezone.utc);q=astronomy.SearchMoonQuarter(astronomy.Time.Make(d.year,d.month,d.day,d.hour,d.minute,d.second))
  while True:
   stamp=int(datetime.fromisoformat(str(q.time).replace('Z','+00:00')).timestamp()*1000)
   if stamp>int(ts[-1])+3599999:break
   events.append({'quarter':q.quarter,'phase':['Lua nova','Quarto crescente','Lua cheia','Quarto minguante'][q.quarter],'utc':str(q.time),'time_ms':stamp,'confirmation_index':int((stamp-ts[0])//3600000)})
   q=astronomy.NextMoonQuarter(q)
  lunar={'source':'https://github.com/cosinekitty/astronomy','engine':'Astronomy Engine','engine_version':version,'time_reference':'UTC opening of each real candle','open_time_ms':list(map(int,ts)),'phase_angle_degrees':angles,'illuminated_fraction':fractions,'events':events,'synthetic_cycle':False}
  path.write_text(json.dumps(lunar,ensure_ascii=False,separators=(',',':')))
 Q[63]['status']='efemerides'
 update(63,[('Superfície lunar iluminada (%)',100*np.array(lunar['illuminated_fraction']))],'Efemérides geocêntricas Astronomy Engine2.1.19, calculadas no horário UTC real de abertura de cada candle; quatro fases por ângulo eclíptico.','O calendário lunar é calculado pelas datas, não pelo preço. Não há ciclo com origem fictícia nem evidência de efeito sobre a rentabilidade.',structured={'engine':'Astronomy Engine','version':version,'location':'geocentric','time':'UTC candle open','phase_angle_degrees':{'new':0,'first_quarter':90,'full':180,'last_quarter':270}},units='Fração iluminada (%)')
 Q[63]['details']={'phase_angle_degrees':lunar['phase_angle_degrees'],'data_file':'data/fases-lunares-efemerides.json','time_alignment':'índices das 4.000 barras'};Q[63]['events']=lunar['events']
 # OI is deliberately a separate futures dataset; never invent Spot OI.
 oi=json.loads((R/'data/BTCUSDT-USD-M-open-interest.json').read_text());quantity=np.full(n,np.nan);value=quantity.copy();observed=np.full(n,np.nan)
 for row in oi:
  stamp=int(pd.Timestamp(row['create_time'],tz='UTC').timestamp()*1000);j=int((stamp-ts[0])//3600000)
  if 0<=j<n and stamp<=ts[-1]+3599999 and (not np.isfinite(observed[j]) or stamp>=observed[j]):quantity[j]=float(row['sum_open_interest']);value[j]=float(row['sum_open_interest_value']);observed[j]=stamp
 assert np.isfinite(quantity[-240:]).sum()>0,'No recent actual futures OI'
 Q[74]['status']='derivativo_complementar'
 update(74,[('Open Interest: BTCUSDT USD-M Futures',quantity)],'Binance BTCUSDT perpétuo USD-M; última observação realmente disponível dentro de cada hora; campos sum_open_interest e valor nocional preservados.','Exemplo complementar de futuros, separado do BTCUSDT Spot. Não existe OI do Spot. Lacunas de observação não são preenchidas nem interpoladas.',structured={'market':'USD-M Futures','instrument':'BTCUSDT perpetual','aggregation':'last observation within each hour','forward_fill':False,'value_currency':'USDT','quantity_unit':'original Binance sum_open_interest units'},units='OI (unidades Binance)')
 Q[74]['details']={'observation_time_ms':[None if not np.isfinite(x) else int(x) for x in observed],'open_interest_value_usdt':[None if not np.isfinite(x) else float(x) for x in value],'separate_from_spot':True,'source_data':'data/BTCUSDT-USD-M-open-interest.json'}
 # Keep one honest unavailability rather than invent consensus analyst targets.
 Q[83]['status']='fonte_analistas_ausente'
 update(83,[],'Nenhuma série de consenso de analistas verificada foi obtida para este exemplo BTCUSDT.','Price Target depende de previsões externas mínimo/médio/máximo e data de publicação; não pode ser derivado dos candles. Esta ficha permanece sem alvo numérico.',structured={'source_type':'consensus analyst forecasts','source_obtained':False,'estimated_from_candles':False,'reason':'No verified analyst consensus series in this package'})
 Q[83]['details']={'reason':'Consenso de analistas não fornecido. Não substituído por máximas, Fibonacci ou projeções inventadas.','source':'https://www.tradingview.com/support/solutions/43000730980-price-target-indicator/'}
 # MAs is a valid selected configuration, not a failed All calculation.
 B.adv=adv;B.dec=dec;B.av=upvalue;B.dv=downvalue;B.oi=quantity
 Q[108]['status']='grupo_selecionado';Q[108]['read']='Opção MAs selecionada: 15 componentes de médias calculados com preços reais. A opção All inclui também os osciladores e não foi selecionada neste estudo.'
 return {'revision':2,'external_missing_ids':[83],'breadth_symbols':symbols,'moon_ephemeris_engine':version,'oi_recent_hourly_observations':int(np.isfinite(quantity[-240:]).sum()),'oi_last_observation_utc':datetime.fromtimestamp(int(np.nanmax(observed))/1000,timezone.utc).isoformat()}
