#!/usr/bin/env python3
"""Confere os complementos sem fabricar valores nos casos ainda sem fonte."""
from pathlib import Path
from datetime import datetime,timezone
import gzip,json
import numpy as np
import astronomy
R=Path(__file__).resolve().parents[1]
def read(p):
 p=R/p
 with (gzip.open(p,'rt') if p.suffix=='.gz' else p.open()) as f:return json.load(f)
cat=read('calculos/catalogo_indicadores.json')
def result(i):
 q=cat[i-1];e=read(q['example_json']);return read(e['complete_calculation_file'].removeprefix('../'))
universe=read('calculos/amplitude-universo-5-pares.json');prices=np.array(universe['close_prices']);quote=np.array(universe['quote_volumes_usdt']);assert prices.shape==(5,4000)
up=prices[:,1:]>prices[:,:-1];dn=prices[:,1:]<prices[:,:-1];ac=up.sum(axis=0);dc=dn.sum(axis=0)
expected=np.r_[0,np.cumsum(ac-dc)];actual=list(result(3)['series'].values())[0];assert np.allclose(actual,expected)
ratio=np.r_[np.nan,np.divide(ac,dc,out=np.full(3999,np.nan),where=dc!=0)];assert np.allclose(np.array(list(result(4)['series'].values())[0],float),ratio,equal_nan=True)
net=np.sum(np.where(up,quote[:,1:],0),axis=0)-np.sum(np.where(dn,quote[:,1:],0),axis=0);assert np.allclose(list(result(35)['series'].values())[0],np.r_[0,np.cumsum(net)])
lunar=read('data/fases-lunares-efemerides.json');assert lunar['synthetic_cycle'] is False;assert all(0<=x<=1 for x in lunar['illuminated_fraction']);assert all(0<=x<360 for x in lunar['phase_angle_degrees'])
assert np.allclose(list(result(63)['series'].values())[0],100*np.array(lunar['illuminated_fraction']))
for e in lunar['events']:
 t=astronomy.Time.Parse(e['utc']);angle=astronomy.MoonPhase(t);target=e['quarter']*90;distance=abs((angle-target+180)%360-180);assert distance<.01,(e,distance)
 assert int((e['time_ms']-lunar['open_time_ms'][0])//3600000)==e['confirmation_index']
oi=read('data/BTCUSDT-USD-M-open-interest.json');q=result(74);values=np.array(list(q['series'].values())[0],float);times=q['details']['observation_time_ms'];start=q['open_time_ms'][0]
expected={}
for row in oi:
 stamp=int(datetime.fromisoformat(row['create_time']).replace(tzinfo=timezone.utc).timestamp()*1000);j=int((stamp-start)//3600000)
 if 0<=j<4000 and (j not in expected or stamp>=expected[j][0]):expected[j]=(stamp,float(row['sum_open_interest']))
for j in range(4000):
 if j not in expected:assert np.isnan(values[j]) and times[j] is None
 else:assert values[j]==expected[j][1] and times[j]==expected[j][0]
assert q['details']['separate_from_spot'] is True and np.isfinite(values[-240:]).all()
assert result(83)['series']=={} and result(83)['parameters']['specific']['source_obtained'] is False
assert result(108)['parameters']['specific']['rating_group']=='MAs' and len(result(108)['details']['component_votes'])==15
print('OK: A/D e CVI conferidos contra os preços e volumes reais dos5 pares; razão indefinida preservada como null.')
print('OK: iluminação lunar e eventos de fase consistentes com efemérides e horáriosUTC reais.')
print('OK:240 horas de OpenInterest conferidas contra observações reais de futuros, sem interpolação nem atribuição aoSpot.')
print('OK: apenas PriceTarget permanece sem fonte externa; TechnicalRatings MAs tem15 votos reais.')
