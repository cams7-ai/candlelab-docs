#!/usr/bin/env python3
from pathlib import Path
import gzip,json,warnings
import numpy as np
warnings.filterwarnings('ignore',category=RuntimeWarning)
import calculos_base as B
R=B.ROOT;prefix=json.load(gzip.open(R/'data/BTCUSDT-1h-calculo.json.gz','rt'))[:900]
source=(R/'scripts/calculos_base.py').read_text();needle="kl=json.load(gzip.open(ROOT/'data/BTCUSDT-1h-calculo.json.gz','rt'))";assert needle in source
ns={'__file__':str(R/'scripts/calculos_base.py'),'__name__':'prefix_test','TEST_KLINES':prefix};exec(compile(source.replace(needle,'kl=TEST_KLINES'),str(R/'scripts/calculos_base.py'),'exec'),ns)
checked=0
for i,q in B.specs.items():
 if i==6:continue # ADR base is replaced by completed-calendar-day logic in generator.
 for (name,a),(name2,b) in zip(q['series'],ns['specs'][i]['series']):
  assert name==name2
  assert np.allclose(np.asarray(a)[:900],np.asarray(b),equal_nan=True,rtol=1e-10,atol=1e-8),(i,name)
 checked+=1
assert checked>=100
print(f'OK: valores de{checked} cálculos-base invariantes à remoção das barras futuras; inicialização e causalidade preservadas.')
print('Geometrias retrospectivas e dados ausentes são tratados separadamente; teste não certifica paridade com TradingView.')
