from pathlib import Path
import re

def polish(text):
 # Preserve literal filenames, destinations, URLs and inline code.
 chunks=re.split(r'(`[^`]*`|\]\([^)]+\)|https?://\S+)',text)
 replacements={'ediçãoMarkdown':'edição Markdown','timestampsUTC':'timestamps UTC','BinanceSpot':'Binance Spot','baseBTC':'base BTC','respectivosSHA':'respectivos SHA','deagosto':'de agosto','debacktest':'de backtest','deanalistas':'de analistas','deindicadores':'de indicadores','porgráfico':'por gráfico','porgzip':'por gzip','primeiroSMA':'primeiro SMA','de4000':'de 4000','4,000 candles':'4.000 candles','de1h':'de 1h','de1m':'de 1m'}
 for i in range(0,len(chunks),2):
  s=chunks[i]
  for a,b in replacements.items():s=s.replace(a,b)
  s=re.sub(r'(?<=[a-zà-ÿ])(?=\d)',' ',s)
  s=re.sub(r'\b(do|da|dos|das|de|em|no|na|com|por|e)(?=[A-ZÀ-Ý])',r'\1 ',s)
  s=re.sub(r'(?<=\w)(?=`)', ' ',s)
  chunks[i]=s
 return ''.join(chunks)
if __name__=='__main__':
 p=Path(__file__).resolve().parents[1]/'relatorio_127_indicadores_tradingview.md';p.write_text(polish(p.read_text()))
