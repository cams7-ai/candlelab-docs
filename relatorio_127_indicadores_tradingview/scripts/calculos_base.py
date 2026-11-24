from pathlib import Path
import json,gzip,math,warnings
import numpy as np
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]
kl=json.load(gzip.open(ROOT/'data/BTCUSDT-1h-calculo.json.gz','rt'))
ts=np.array([v[0] for v in kl],dtype='int64')
op,high,low,close,vol=np.array([[float(v[k]) for k in [1,2,3,4,5]] for v in kl]).T
n=len(close);x=np.arange(n);S=lambda a:pd.Series(a)
ema=lambda a,p:S(a).ewm(span=p,adjust=False).mean().to_numpy()
sma=lambda a,p:S(a).rolling(p).mean().to_numpy()
def rma(a,p):
 a=np.asarray(a,float);b=np.full(len(a),np.nan)
 valid=np.flatnonzero(S(a).rolling(p).count().to_numpy()==p)
 if not len(valid):return b
 j=valid[0];b[j]=a[j-p+1:j+1].mean()
 for t in range(j+1,len(a)):b[t]=(b[t-1]*(p-1)+a[t])/p
 return b
diff=np.diff(close,prepend=np.nan);gain=rma(np.maximum(diff,0),14);loss=rma(np.maximum(-diff,0),14)
with np.errstate(divide='ignore',invalid='ignore'):rsi=np.where(loss==0,np.where(gain==0,50,100),100-100/(1+gain/loss))
tr=np.maximum.reduce([high-low,np.abs(high-np.r_[close[0],close[:-1]]),np.abs(low-np.r_[close[0],close[:-1]])]);atr=rma(tr,14)
bbm=sma(close,20);bbs=S(close).rolling(20).std(ddof=0).to_numpy();bbu=bbm+2*bbs;bbl=bbm-2*bbs
ema12=ema(close,12);ema26=ema(close,26);macd=ema12-ema26;signal=ema(macd,9)
specs={}
def put(i,series,params,read,overlay=False,levels=(),units='Índice',kind='Cálculo didático',bar=False):
    specs[i]=dict(series=series,params=params,read=read,overlay=overlay,levels=levels,units=units,kind=kind,bar=bar)
def roll(a,p,how='mean'):
    r=S(a).rolling(p)
    return getattr(r,how)().to_numpy()
def shift(a,p):return S(a).shift(p).to_numpy()
def roc(a,p):return 100*(a/shift(a,p)-1)
def wma(a,p):return S(a).rolling(p).apply(lambda z:np.dot(z,np.arange(1,p+1))/(p*(p+1)/2),raw=True).to_numpy()
def hma(a,p):return wma(2*wma(a,p//2)-wma(a,p),int(np.sqrt(p)))
def RSI(a,p):
    z=np.diff(a,prepend=np.nan);g=rma(np.maximum(z,0),p);l=rma(np.maximum(-z,0),p)
    with np.errstate(divide='ignore',invalid='ignore'):out=100-100/(1+g/l)
    return np.where((g==0)&(l==0),50,out)
def cci(a,p):
    m=roll(a,p);dev=S(a).rolling(p).apply(lambda z:np.mean(abs(z-z.mean())),raw=True).to_numpy()
    return (a-m)/(.015*dev)
def roll_mid(p):return (roll(high,p,'max')+roll(low,p,'min'))/2
def norm_lines(ax,values):
    for lev in values:ax.axhline(lev,color='#8c99a8',ls='--',lw=.7)
tp=(high+low+close)/3;hl2=(high+low)/2
dm=np.diff(close,prepend=close[0]);mul=(2*close-high-low)/(high-low);mfv=mul*vol;adl=np.cumsum(mfv)
arup=100*roll(high,26,'count') # replaced below with recency calculation
arup=S(high).rolling(26).apply(lambda z:100*(25-np.argmax(z[::-1]))/25,raw=True).to_numpy()
ardn=S(low).rolling(26).apply(lambda z:100*(25-np.argmin(z[::-1]))/25,raw=True).to_numpy()
up=np.diff(high,prepend=np.nan);dn=-np.diff(low,prepend=np.nan)
pdm=np.where((up>dn)&(up>0),up,0.);mdm=np.where((dn>up)&(dn>0),dn,0.)
pdi=100*rma(pdm,14)/atr;mdi=100*rma(mdm,14)/atr
adx=rma(100*abs(pdi-mdi)/(pdi+mdi),14)
bbpct=(close-bbl)/(bbu-bbl);bbw=100*(bbu-bbl)/bbm
hh=roll(high,14,'max');ll=roll(low,14,'min');stoch=sma(100*(close-ll)/(hh-ll),3);stochd=sma(stoch,3)
obv=np.cumsum(np.sign(dm)*vol)
# No fake breadth or aggression data: missing breadth is explicit NaN.
adv=np.full(n,np.nan);dec=adv.copy()
buy=np.array([float(v[9]) for v in kl]);sell=vol-buy;delta=buy-sell;cvd=np.cumsum(delta)
put(1,[('Volume financeiro nas últimas 24 h',roll(tp*vol,24,'sum'))],'24 barras horárias; soma de preço típico × volume; moeda arbitrária.','A linha mostra atividade em uma janela móvel de 24 horas, e não o volume de um dia fixo.',units='Valor (u.m.)')
put(2,[('ADL',adl)],'Multiplicador (2C-H-L)/(H-L), aplicado ao volume e acumulado desde a primeira barra.','Compare o rumo da ADL ao preço. A linha pode discordar dele porque considera a posição do fechamento no candle.',units='Volume ponderado')
put(3,[('Linha A/D: soma de altas - baixas',np.cumsum(adv-dec))],'Universo hipotético de 100 ativos; contagens simuladas a cada período.','A inclinação resume a participação dos ativos. É um exemplo de amplitude coletiva, e não uma transformação só de BTCUSDT.',kind='Dados externos simulados',units='Saldo de ativos')
put(4,[('Razão A/D: ativos em alta / em baixa',adv/dec)],'Mesmo universo hipotético de 100 ativos; contagens sem empates.','Acima de 1 há mais ativos em alta do que em baixa. Não confundir com a contagem de candles do próprio ativo.',levels=[1],kind='Dados externos simulados',units='Razão')
green=(close>op).astype(float);red=(close<op).astype(float)
put(5,[('Razão de candles de alta / baixa',roll(green,20,'sum')/roll(red,20,'sum'))],'Janela 20; alta se C>O e baixa se C<O; dojis excluídos.','O tamanho do corpo não entra na contagem: predominância numérica de altas não equivale a retorno positivo.',levels=[1],units='Razão')
dailyH=np.array([high[i:i+24].max() for i in range(0,n,24)]);dailyL=np.array([low[i:i+24].min() for i in range(0,n,24)])
adr=np.repeat(sma(dailyH-dailyL,5),24)[:n]
put(6,[('ADR de 5 dias',adr)],'Cinco dias completos; cada dia contém 24 barras horárias. Valor conhecido ao fim do dia é exibido retrospectivamente para fins visuais.','A curva descreve a média H-L diária. É um gráfico descritivo; os valores não estavam todos disponíveis no início do próprio dia.',units='Amplitude (u.m.)')
put(7,[('ATR 14',atr)],'True Range suavizado por Wilder em 14 barras.','ATR maior significa maior amplitude típica; a direção do preço é observada no painel superior.',units='Amplitude (u.m.)')
weights=np.exp(-((np.arange(20)-.85*19)**2)/(2*(20/6)**2));weights/=weights.sum()
alma=S(close).rolling(20).apply(lambda z:z@weights,raw=True).to_numpy()
put(8,[('ALMA 20',alma)],'Janela 20; offset 0,85; sigma 6; pesos gaussianos.','Observe como o peso maior nas posições recentes acompanha mudanças do preço sem repetir cada oscilação.',overlay=True,units='Preço (u.m.)')
put(9,[('Aroon Up 25',arup),('Aroon Down 25',ardn)],'25 intervalos entre extremos; janela de 26 barras; empate favorece o extremo mais recente.','Up perto de 100 significa máxima recente; Down perto de 100 significa mínima recente.',levels=[30,70],units='Recência (0-100)')
put(10,[('Aroon Up - Down',arup-ardn)],'Mesmas linhas Aroon 25; diferença em pontos.','O sinal da linha resume qual extremo é mais recente. Zero não é garantia de mudança de tendência.',levels=[0],units='Pontos (-100 a 100)')
put(16,[('ADX 14',adx)],'Suavização Wilder; DMI 14 e ADX 14.','Leia intensidade, não direção: a linha pode subir durante quedas persistentes.',levels=[20,25],units='Índice ADX')
ao=sma(hl2,5)-sma(hl2,34)
put(17,[('Awesome Oscillator 5/34',ao)],'SMA5 - SMA34 do ponto médio H/L.','Barras acima de zero correspondem à média curta maior que a longa.',levels=[0],bar=True,units='Diferença (u.m.)')
put(18,[('BOP',sma((close-op)/(high-low),5))],'BOP bruto = (C-O)/(H-L); gráfico suavizado por SMA5.','A posição do corpo dentro da amplitude gera uma leitura de força estimada; não há contagem real de compradores.',levels=[0],units='Razão')
put(19,[('SMA 20',bbm),('Banda superior',bbu),('Banda inferior',bbl)],'SMA20 ± 2 desvios-padrão populacionais do fechamento.','Compare a expansão das bandas com a dispersão do preço e observe que um toque pode ocorrer em plena tendência.',overlay=True,units='Preço (u.m.)')
put(20,[('%B',bbpct)],'Bandas SMA20/2 desvios; escala em razão 0-1.','0 fica na banda inferior e 1 na superior; sair dessa faixa significa que o preço ultrapassou uma banda.',levels=[0,1],units='Razão %B')
longm=sma(close,50);longs=S(close).rolling(50).std(ddof=0).to_numpy()
bbtrend=100*(abs(bbl-(longm-2*longs))-abs(bbu-(longm+2*longs)))/bbm
put(22,[('BBTrend 20/50',bbtrend)],'Bandas curtas 20 e longas 50, ambas com 2 desvios-padrão.','Positivo e negativo mostram o viés do modelo; a distância de zero descreve sua intensidade.',levels=[0],bar=True,units='Índice BBTrend')
cci14=cci(tp,14);cci6=cci(tp,6)
put(23,[('CCI principal 14',cci14),('CCI turbo 6',cci6)],'Dois CCIs do preço típico; não são reproduzidas todas as cores e regras dos padrões Woodies.','A comparação destaca impulso curto frente ao principal. Um cruzamento isolado não representa o sistema Woodies completo.',levels=[-100,0,100],kind='Componentes calculados; visual simplificado')
put(24,[('CMF 20',roll(mfv,20,'sum')/roll(vol,20,'sum'))],'Soma do volume ponderado pelo fechamento na amplitude / soma de volume; janela 20.','Acima de zero prevalece contribuição de fechamentos na metade superior dos candles.',levels=[0],units='Razão CMF')
put(25,[('Chaikin 3/10',ema(adl,3)-ema(adl,10))],'EMA3 da ADL - EMA10 da ADL.','A linha mede a aceleração da ADL, em vez de somar o volume bruto da bolsa.',levels=[0],units='Diferença de ADL')
ckatr=rma(tr,10);cklong=roll(roll(high,10,'max')-ckatr,9,'max');ckshort=roll(roll(low,10,'min')+ckatr,9,'min')
put(26,[('Referência comprada',cklong),('Referência vendida',ckshort)],'ATR10 × 1; extremos de 10 barras; segunda janela de 9 barras.','São níveis calculados para acompanhamento. As linhas podem cruzar e não representam ordens executadas.',overlay=True,units='Preço (u.m.)')
g=roll(np.maximum(dm,0),14,'sum');l=roll(np.maximum(-dm,0),14,'sum')
put(27,[('CMO 14',100*(g-l)/(g+l))],'100 × (altas - baixas)/(altas + baixas); janela 14.','O resultado resume o saldo entre deslocamentos positivos e negativos, com extremos em ±100.',levels=[-50,0,50])
put(28,[('Saída comprada: HH22 - 3 ATR22',roll(high,22,'max')-3*rma(tr,22)),('Saída vendida: LL22 + 3 ATR22',roll(low,22,'min')+3*rma(tr,22))],'Extremos de 22 e ATR22 × 3; fórmulas brutas dos dois lados, sem estado de posição.','A distância muda com os extremos e a volatilidade. Uma estratégia precisa escolher seu lado e a regra de execução.',overlay=True,units='Preço (u.m.)')
put(30,[('CHOP 14',100*np.log10(roll(tr,14,'sum')/(roll(high,14,'max')-roll(low,14,'min')))/np.log10(14))],'14 barras; razão logarítmica entre caminho por True Range e amplitude total.','Valores mais altos descrevem caminho relativamente mais irregular ou lateral, sem dizer a direção de saída.',levels=[38.2,61.8])
put(31,[('CCI 20',cci(tp,20))],'Preço típico; SMA20; desvio absoluto médio; constante 0,015.','O afastamento da linha zero é normalizado pelo desvio médio; o indicador não está limitado a ±100.',levels=[-100,0,100])
put(32,[('Coppock 14/11; WMA10',wma(roc(close,14)+roc(close,11),10))],'ROC14 + ROC11, suavizados por WMA10. Barras horárias para ensino, sem equivalência ao uso mensal original.','A curva organiza impulso suavizado; mudar a unidade temporal muda a hipótese analisada.',levels=[0])
ret=roc(close,1)
eth=json.load(gzip.open(ROOT/'data/ETHUSDT-1h-comparacao.json.gz','rt'));ethmap={v[0]:float(v[4]) for v in eth};other=np.array([ethmap.get(int(t),np.nan) for t in ts]);ret2=roc(other,1)
corr=S(ret).rolling(30).corr(S(ret2)).to_numpy()
put(33,[('Correlação de retornos A/B (30)',corr)],'Duas séries sintéticas; Pearson entre retornos de 1 barra, janela 30.','A associação pode variar ao longo do tempo. O gráfico não compara níveis brutos de preço.',levels=[0],kind='Duas séries simuladas',units='Correlação (-1 a 1)')
put(34,[('CVD; âncora na primeira barra',cvd)],'Compras e vendas agressoras simuladas separadamente; CVD = soma de seus deltas.','A curva acumula os saldos, portanto uma queda pode apenas reduzir um saldo que ainda é positivo.',levels=[0],units='Volume acumulado')
av=np.full(n,np.nan);dv=av.copy()
put(35,[('CVI de universo hipotético',np.cumsum(av-dv))],'Volumes sintéticos agregados dos ativos em alta menos os dos ativos em baixa.','É volume coletivo de um universo, sem equivalência ao CVD ou ao OBV de um único par.',kind='Dados externos simulados',units='Saldo de volume')
put(36,[('DPO 20, sem centralização visual',shift(close,11)-sma(close,20))],'Preço de 11 barras atrás menos SMA20 atual; valor exibido na barra de cálculo, sem deslocar o desenho para o passado.','Oscilações em torno de zero destacam ciclos do trecho. Evitar centralização facilita preservar o tempo de disponibilidade.',levels=[0],units='Diferença (u.m.)')
put(37,[('Maior máxima anterior 20',shift(roll(high,20,'max'),1)),('Menor mínima anterior 20',shift(roll(low,20,'min'),1))],'Canal de 20 barras anteriores; candle atual excluído para ilustrar comparação de rompimentos.','O preço pode ultrapassar o canal anterior. Essa convenção difere do canal que inclui a barra atual.',overlay=True,units='Preço (u.m.)')
e1=ema(close,20);e2=ema(e1,20);e3=ema(e2,20)
put(38,[('DEMA 20',2*e1-e2)],'DEMA = 2 EMA20 - EMA20(EMA20).','A combinação tenta reduzir atraso, podendo mostrar maior resposta ao ruído.',overlay=True,units='Preço (u.m.)')
eom=(hl2-shift(hl2,1))*(high-low)/vol*10000
put(39,[('EOM; SMA14',sma(eom,14))],'Deslocamento do ponto médio × amplitude / volume; escala visual ×10.000; SMA14.','A alta com amplitude ampla e volume relativamente pequeno recebe maior contribuição positiva.',levels=[0],units='EOM (escala ×10.000)')
put(40,[('EFI 13',ema(dm*vol,13))],'Variação absoluta do fechamento × volume, suavizada por EMA13.','A linha relaciona deslocamento do preço e quantidade negociada, sem medir a agressão de cada negócio.',levels=[0],units='Preço × volume')
put(41,[('SMA20 + 2%',sma(close,20)*1.02),('SMA20 - 2%',sma(close,20)*.98)],'Envelope fixo de ±2% em torno da SMA20.','A largura percentual permanece fixa, ao contrário da expansão estatística das Bandas de Bollinger.',overlay=True,units='Preço (u.m.)')
put(42,[('%K (14,3)',stoch),('%D 3',stochd)],'Amplitude14; %K suavizado por SMA3; %D=SMA3 de %K.','As linhas mostram a posição suavizada do fechamento na amplitude, sem impor reversão ao tocar 20 ou 80.',levels=[20,80],units='Escala 0-100')
put(43,[('EMA 20',ema(close,20))],'Alfa=2/21; inicialização no primeiro fechamento.','O preço recente recebe maior peso, mas a linha ainda depende de dados passados.',overlay=True,units='Preço (u.m.)')
norm=2*((hl2-roll(hl2,10,'min'))/(roll(hl2,10,'max')-roll(hl2,10,'min'))-.5)
v=np.zeros(n);fish=np.zeros(n)
for j in range(1,n):
    z=norm[j] if np.isfinite(norm[j]) else 0
    v[j]=np.clip(.33*z+.67*v[j-1],-.999,.999);fish[j]=.5*np.log((1+v[j])/(1-v[j]))+.5*fish[j-1]
put(44,[('Fisher 10',fish),('Sinal: Fisher anterior',shift(fish,1))],'Normalização H/L em 10 barras; filtro recursivo 0,33/0,67; clipping ±0,999; transformação logarítmica.','Picos são realçados pela transformação; não são probabilidades estatísticas de reversão.',levels=[0])
put(45,[('Bull Power: H - EMA13',high-ema(close,13)),('Bear Power: L - EMA13',low-ema(close,13))],'Dois componentes exibidos separadamente para facilitar a leitura.','Distâncias positivas e negativas descrevem os extremos em relação à EMA, não o saldo real de ordens.',levels=[0],units='Distância (u.m.)')
put(47,[('Volatilidade histórica anualizada',S(np.log(close/shift(close,1))).rolling(30).std(ddof=0).to_numpy()*np.sqrt(365*24)*100)],'Desvio-padrão de retornos logarítmicos horários em 30 barras; anualização √(365×24).','A curva descreve dispersão histórica. Um intervalo diferente exige outro fator de anualização.',units='Volatilidade (% a.a.)')
put(48,[('HMA 20',hma(close,20))],'WMA4 de (2 WMA10 - WMA20); raiz de 20 arredondada para baixo.','Uma resposta rápida nas viradas também pode acompanhar oscilações pequenas.',overlay=True,units='Preço (u.m.)')
streak=np.zeros(n)
for j in range(1,n):streak[j]=(max(streak[j-1],0)+1 if dm[j]>0 else min(streak[j-1],0)-1 if dm[j]<0 else 0)
prank=S(roc(close,1)).rolling(101).apply(lambda z:100*np.sum(z[:-1]<z[-1])/100,raw=True).to_numpy()
crsi=(RSI(close,3)+RSI(streak,2)+prank)/3
put(49,[('Connors RSI (3,2,100)',crsi)],'Média de RSI3 do preço, RSI2 da sequência e rank da variação atual contra 100 anteriores.','O resultado combina intensidade, persistência de altas/baixas e excepcionalidade do retorno recente.',levels=[20,80],units='Escala 0-100')
put(50,[('Williams %R 14',-100*(hh-close)/(hh-ll))],'Maior máxima e menor mínima de 14 barras; escala -100 a 0.','Perto de zero, fechamento perto da máxima; perto de -100, fechamento perto da mínima.',levels=[-80,-20],units='Escala -100 a 0')
er=abs(close-shift(close,10))/roll(abs(dm),10,'sum');sc=(er*(2/3-2/31)+2/31)**2;kama=np.full(n,np.nan);kama[10]=close[10]
for j in range(11,n):kama[j]=kama[j-1]+sc[j]*(close[j]-kama[j-1])
put(51,[('KAMA (10,2,30)',kama)],'Eficiência10; limites de resposta 2/30; constante de suavização elevada ao quadrado.','A média muda sua velocidade conforme o caminho se torna mais direto ou mais irregular.',overlay=True,units='Preço (u.m.)')
put(52,[('EMA20 + 2 ATR14',ema(close,20)+2*atr),('EMA20 - 2 ATR14',ema(close,20)-2*atr)],'Canal de Keltner ilustrativo: EMA20 e ATR14 × 2.','O canal acompanha a amplitude média verdadeira; seus limites não são baseados em desvio-padrão.',overlay=True,units='Preço (u.m.)')
# Klinger VF from actual H/L/C/V; no hypothetical force.
vftrend=np.where((high+low+close)>shift(high+low+close,1),1.,-1.);vfdm=high-low;vfcm=np.zeros(n);vfcm[0]=vfdm[0]
for j in range(1,n):vfcm[j]=vfcm[j-1]+vfdm[j] if vftrend[j]==vftrend[j-1] else vfdm[j-1]+vfdm[j]
vf=vol*2*(np.divide(vfdm,vfcm,out=np.ones(n),where=vfcm!=0)-1)*vftrend*100
ko=ema(vf,34)-ema(vf,55)
put(53,[('KO sobre VF hipotética: EMA34 - EMA55',ko),('Sinal EMA13',ema(ko,13))],'Volume Force (VF) hipotética = seno(barra/17) × V × 100; apenas as duas EMAs finais são calculadas.','Ilustra a comparação entre força de volume curta e longa. Não reproduz a construção completa de VF do Klinger nem o código built-in.',levels=[0],kind='Esquema didático; força de volume hipotética',units='Diferença de VF')
kst=sum(w*sma(roc(close,p),q) for p,q,w in [(10,10,1),(15,10,2),(20,10,3),(30,15,4)])
put(54,[('KST',kst),('Sinal SMA9',sma(kst,9))],'ROCs 10/15/20/30; SMAs 10/10/10/15; pesos 1/2/3/4; sinal9.','O resultado combina vários horizontes de impulso, que ainda dependem do mesmo preço.',levels=[0])
put(55,[('BBW 20/2',bbw)],'100 × (banda superior - inferior)/SMA20; bandas de 2 desvios.','A largura relativa destaca compressões e expansões, sem indicar a direção de um rompimento.',units='Largura (%)')
lsma=S(close).rolling(25).apply(lambda z:np.polyval(np.polyfit(np.arange(len(z)),z,1),len(z)-1),raw=True).to_numpy()
put(56,[('LSMA 25',lsma)],'Regressão linear em 25 barras; valor da reta no extremo direito; offset zero.','A linha é o término de um ajuste local, e não uma projeção conhecida de preços futuros.',overlay=True,units='Preço (u.m.)')
mass=roll(ema(high-low,9)/ema(ema(high-low,9),9),25,'sum')
put(58,[('Mass Index (9,25)',mass)],'Soma25 de EMA9(H-L)/EMA9(EMA9(H-L)).','Expansão seguida de contração da curva pode motivar análise de reversão, sem apontar sua direção.',levels=[26.5,27])
mcg=np.zeros(n);mcg[0]=close[0]
for j in range(1,n):mcg[j]=mcg[j-1]+(close[j]-mcg[j-1])/(14*(close[j]/mcg[j-1])**4)
put(59,[('McGinley Dynamic N14',mcg)],'MD = MD anterior + (C-MD anterior)/(14 × (C/MD anterior)^4); sem fator adicional k.','A razão entre preço e média altera a velocidade da atualização; outras convenções podem usar fator adicional.',overlay=True,units='Preço (u.m.)')
med=roll(hl2,20,'median');medema=ema(med,20)
put(60,[('Mediana20 de HL2',med),('EMA20 da mediana',medema),('Mediana + 2 ATR14',med+2*atr),('Mediana - 2 ATR14',med-2*atr)],'Mediana20 da fonte HL2, EMA20 e bandas de ATR14 × 2.','Compare mediana e EMA para direção; compare as bandas para amplitude. Não é apenas desenhar (H+L)/2.',overlay=True,units='Preço (u.m.)')
put(61,[('Momentum 10',close-shift(close,10))],'Fechamento atual menos fechamento de dez barras atrás.','A escala representa deslocamento absoluto de preço; não é variação percentual.',levels=[0],units='Variação (u.m.)')
money=tp*vol;pos=np.where(tp>shift(tp,1),money,0);neg=np.where(tp<shift(tp,1),money,0)
mfi=100-100/(1+roll(pos,14,'sum')/roll(neg,14,'sum'))
put(62,[('MFI 14',mfi)],'Preço típico × volume; fluxo separado pela direção do preço típico; janela14.','A escala se assemelha ao RSI, mas o volume participa do cálculo. Não representa depósitos ou saques reais.',levels=[20,80],units='Escala 0-100')
ma9=sma(close,9);ma21=sma(close,21)
put(64,[('SMA 9',ma9),('SMA 21',ma21)],'Cruzamentos de duas médias simples, 9 e 21.','Os marcadores indicam mudanças de ordem entre as linhas depois de calcular a barra, sem executar operações.',overlay=True,units='Preço (u.m.)')
put(65,[(f'SMA {p}',sma(close,p)) for p in [5,10,20,40]],'Faixa com quatro SMAs: 5, 10, 20 e 40.','Alinhamento e espaçamento mostram organização de horizontes diferentes; as linhas não são evidências independentes.',overlay=True,units='Preço (u.m.)')
put(67,[('MACD 12/26',macd),('Sinal EMA9',signal)],'EMA12 - EMA26; EMA9 do MACD; histograma MACD - sinal.','Cruzar zero difere de cruzar a linha de sinal. O histograma mostra a distância entre as duas linhas.',levels=[0],units='Diferença (u.m.)')
vwma=roll(close*vol,20,'sum')/roll(vol,20,'sum')
put(68,[('VWMA 20',vwma)],'Soma20 de fechamento × volume / soma20 de volume.','A janela avança com o tempo; candles antigos são descartados, diferentemente de um VWAP ancorado.',overlay=True,units='Preço (u.m.)')
triple15=ema(ema(ema(close,15),15),15);trix=roc(triple15,1)
put(69,[('TRIX 15',trix),('Sinal EMA9',ema(trix,9))],'Variação percentual da terceira EMA15; sinal EMA9.','É variação da série suavizada; a TEMA de preço é outro cálculo e aparece na ficha112.',levels=[0],units='Variação (%)')
nvi=np.full(n,1000.);pvi=nvi.copy()
for j in range(1,n):
    nvi[j]=nvi[j-1]*(close[j]/close[j-1] if vol[j]<vol[j-1] else 1)
    pvi[j]=pvi[j-1]*(close[j]/close[j-1] if vol[j]>vol[j-1] else 1)
put(70,[('NVI; início 1.000',nvi)],'Atualização pelo retorno apenas quando V atual < V anterior.','A linha pode ficar parada se o volume aumenta, mesmo quando o preço muda.',units='Índice base 1.000')
put(71,[('Net Volume',np.sign(dm)*vol)],'Sinal pela variação C-C anterior; volume com sinal; empates produzem zero.','Uma pequena alta atribui sinal positivo a todo o volume da barra; isso não identifica o agressor de cada negócio.',levels=[0],bar=True,units='Volume com sinal')
tenkan=roll_mid(9);kijun=roll_mid(26);spanA=(tenkan+kijun)/2;spanB=roll_mid(52)
put(72,[('Tenkan9',tenkan),('Kijun26',kijun)],'Ichimoku 9/26/52; nuvem deslocada 26 barras à direita; Chikou 26 à esquerda.','A nuvem projetada é deslocamento de cálculos já conhecidos, sem usar preços futuros. A linha Chikou apenas reposiciona o fechamento.',overlay=True,units='Preço (u.m.)')
put(73,[('OBV; início zero',obv)],'Volume somado em altas de fechamento, subtraído em baixas, zero em empates.','Observe a direção da linha, cuja escala absoluta depende do início escolhido.',units='Volume acumulado')
oi=np.full(n,np.nan)
put(74,[('Contratos em aberto hipotéticos',oi)],'Série externa simulada de contratos de um derivativo; não calculada pelos candles Spot.','Um aumento significa mais contratos ainda abertos. O gráfico não informa isoladamente se o resultado favorecerá comprados ou vendidos.',kind='Dados externos simulados',units='Contratos')
pvo=100*(ema(vol,12)-ema(vol,26))/ema(vol,26)
put(75,[('PVO 12/26',pvo),('Sinal EMA9',ema(pvo,9))],'Diferença percentual entre EMA12 e EMA26 do volume.','Acima de zero indica volume recente relativamente maior, sem implicar direção positiva do preço.',levels=[0],units='Variação relativa (%)')
put(76,[('Retorno desde barra0',100*(close/close[0]-1))],'Base fixa no primeiro fechamento; retorno simples do ativo.','Não é resultado de uma estratégia: não existem posições, custos ou regras de negociação nesta curva.',levels=[0],units='Retorno (%)')
pivC=np.full(n,np.nan);pivR=np.full(n,np.nan);pivS=np.full(n,np.nan)
for b in range(24,n,24):
    h=high[b-24:b].max();l=low[b-24:b].min();cc=close[b-1];p=(h+l+cc)/3
    pivC[b:b+24]=p;pivR[b:b+24]=2*p-l;pivS[b:b+24]=2*p-h
put(78,[('P tradicional',pivC),('R1',pivR),('S1',pivS)],'OHLC das 24 barras anteriores; P=(H+L+C)/3; R1=2P-L; S1=2P-H.','As referências só usam o dia já fechado e ficam constantes ao longo do dia seguinte.',overlay=True,units='Preço (u.m.)')
put(79,[('PVI; início 1.000',pvi)],'Atualização pelo retorno apenas quando V atual > V anterior.','A linha reage somente aos candles selecionados por aumento de volume.',units='Índice base 1.000')
vwap=np.cumsum(tp*vol)/np.cumsum(vol)
put(80,[('VWAP de preço típico',vwap)],'Âncora na barra0; soma de preço típico × volume / soma do volume.','É aproximação por candles. O preço médio exato dos negócios usa seu valor negociado e sua quantidade.',overlay=True,units='Preço (u.m.)')
def custom_ema(a,p):return S(a).ewm(alpha=2/p,adjust=False).mean().to_numpy()
pmo=custom_ema(custom_ema(roc(close,1),35)*10,20)
put(81,[('PMO 35/20',pmo),('Sinal EMA10',ema(pmo,10))],'ROC1; filtros exponenciais com alfa 2/35 e 2/20; fator10; sinal EMA10.','O PMO suaviza variações percentuais, diferentemente do MACD que compara médias de preço.',levels=[0])
ppo=100*(ema12-ema26)/ema26
put(82,[('PPO 12/26',ppo),('Sinal EMA9',ema(ppo,9))],'Forma percentual: 100 × (EMA12-EMA26)/EMA26.','A normalização facilita leitura relativa; confira se o script escolhido usa a versão percentual ou absoluta.',levels=[0],units='Distância relativa (%)')
pvt=np.cumsum(vol*np.nan_to_num(roc(close,1))/100)
put(84,[('PVT; início zero',pvt)],'Soma de volume × retorno fracionário de cada barra.','Ao contrário do OBV, o tamanho da variação percentual participa da contribuição de volume.',units='Volume ponderado')
extended_x=x.copy();extended_price=close.copy()
special=sum(w*sma(roc(extended_price,p),q) for p,q,w in [(10,10,1),(15,10,2),(20,10,3),(30,15,4),(40,50,1),(65,65,2),(75,75,3),(100,100,4),(195,130,1),(265,130,2),(390,130,3),(530,195,4)])
put(85,[('Special K',special),('Sinal SMA100 + SMA100',sma(sma(special,100),100))],'Soma ponderada dos 12 ROCs suavizados da referência; 1.400 barras sintéticas; exibidas as últimas 400.','O histórico longo fornece aquecimento para componentes que chegam a ROC530 e SMA195. O exemplo usa outra série, sem equivalência ao BTC real.',levels=[0])
def rci(p):
    return S(close).rolling(p).apply(lambda z:100*np.corrcoef(pd.Series(z).rank().to_numpy(),np.arange(p))[0,1],raw=True).to_numpy()
put(86,[('RCI 14',rci(14))],'Correlação de Spearman entre ordem dos preços e ordem temporal em 14 barras; escala ×100.','Sequências mais ordenadas se aproximam de ±100, mesmo quando a variação de preço é pequena.',levels=[-80,0,80],units='Correlação por postos ×100')
put(87,[('ROC 10',roc(close,10))],'100 × (C/C de dez barras atrás - 1).','A curva mede retorno no horizonte fixo, sem revelar se o caminho foi suave ou irregular.',levels=[0],units='Retorno (%)')
put(88,[(f'RCI {p}',rci(p)) for p in [9,26,52]],'Três correlações por postos; períodos 9/26/52.','A faixa compara a organização dos movimentos em três janelas da mesma série.',levels=[-80,0,80],units='Correlação por postos ×100')
put(89,[('RSI 14',rsi)],'Ganhos e perdas suavizados por Wilder; período14.','Estar acima de70 ou abaixo de30 não impõe reversão. Observe quanto tempo os extremos podem persistir.',levels=[30,50,70],units='Escala 0-100')
num=(close-op);den=high-low
def sym4(a):return (a+2*shift(a,1)+2*shift(a,2)+shift(a,3))/6
vigor=sma(sym4(num),10)/sma(sym4(den),10);vigorsig=sym4(vigor)
put(90,[('Relative Vigor 10',vigor),('Sinal simétrico4',vigorsig)],'Ponderação simétrica 1-2-2-1 de C-O e H-L, seguida de SMA10 e razão; sinal simétrico4.','O fechamento frente à abertura é ponderado pela amplitude. A escala não é de volatilidade anualizada.',levels=[0],units='Razão')
sd10=S(close).rolling(10).std(ddof=0).to_numpy();us=np.where(dm>=0,sd10,0);ds=np.where(dm<0,sd10,0)
volrel=100*rma(us,14)/(rma(us,14)+rma(ds,14))
put(91,[('RVI: desvio10, Wilder14',volrel)],'Desvio-padrão10 separado pela direção C-C anterior; suavização Wilder14; escala0-100.','Esta figura usa a variante de fechamento do Relative Volatility Index. Não é o Vigor da ficha90; outras versões usam H/L.',levels=[50],units='Escala 0-100')
rv=np.full(n,np.nan)
for j in range(24,n):
    past=vol[np.arange(j%24,j,24)][-5:]
    if len(past):rv[j]=vol[j]/past.mean()
put(92,[('Volume relativo no mesmo horário',rv)],'Volume de cada hora / média da mesma hora em até cinco dias anteriores; modo não acumulado.','As comparações respeitam a posição horária dentro do dia; não comparam simplesmente com a barra anterior.',levels=[1],units='Razão')
put(99,[('Stoch RSI %K',sma(100*(rsi-roll(rsi,14,'min'))/(roll(rsi,14,'max')-roll(rsi,14,'min')),3))],'RSI14; janela estocástica14; %K SMA3; escala0-100.','O fechamento no topo da sua própria faixa de RSI pode produzir leitura alta mesmo com RSI moderado.',levels=[20,80],units='Escala 0-100')
specs[99]['series'].append(('%D SMA3',sma(specs[99]['series'][0][1],3)))
def parabolic():
    z=np.zeros(n);bull=True;ep=high[0];af=.02;z[0]=low[0]
    for j in range(1,n):
        q=z[j-1]+af*(ep-z[j-1])
        if bull:
            q=min(q,low[j-1],low[max(0,j-2)])
            if low[j]<q:bull=False;q=ep;ep=low[j];af=.02
            elif high[j]>ep:ep=high[j];af=min(.2,af+.02)
        else:
            q=max(q,high[j-1],high[max(0,j-2)])
            if high[j]>q:bull=True;q=ep;ep=high[j];af=.02
            elif low[j]<ep:ep=low[j];af=min(.2,af+.02)
        z[j]=q
    return z
put(100,[('Parabolic SAR',parabolic())],'Fator de aceleração inicial/passo0,02; máximo0,20; inicialização comprada na primeira barra.','A troca de lado indica reversão do estado do cálculo. A semente inicial e as regras de limite influenciam o início.',overlay=True,units='Preço (u.m.)')
put(102,[('SMA 20',sma(close,20))],'Média aritmética dos últimos20 fechamentos.','Cada fechamento tem peso igual; a saída de uma barra antiga também altera a média.',overlay=True,units='Preço (u.m.)')
erg=ema(ema(dm,5),20)/ema(ema(abs(dm),5),20);ergsig=ema(erg,5)
put(103,[('SMI Ergodic 5/20',erg),('Sinal EMA5',ergsig)],'Dupla EMA5/20 de variação / dupla EMA5/20 de variação absoluta; escala em razão.','É da família True Strength, não a distância ao centro da amplitude usada no Stochastic Momentum Index.',levels=[0],units='Razão')
put(104,[('SMI Ergodic - sinal',erg-ergsig)],'Mesmo SMI Ergodic5/20 e sinal5 da ficha103; histograma da diferença.','O histograma mede afastamento entre indicador e sinal, não o nível absoluto do impulso.',levels=[0],bar=True,units='Diferença de razões')
put(105,[('SMMA 20 (Wilder)',rma(close,20))],'Semente por SMA20; atualização (19×média anterior + C)/20.','A suavização é lenta e o histórico de inicialização pode influenciar a comparação de valores.',overlay=True,units='Preço (u.m.)')
hr=roll(high,10,'max');lr=roll(low,10,'min');smi=200*ema(ema(close-(hr+lr)/2,3),3)/ema(ema(hr-lr,3),3)
put(106,[('Stochastic Momentum Index 10/3',smi),('Sinal EMA3',ema(smi,3))],'Amplitude10; dupla EMA3 para distância ao centro e amplitude; razão ×200; sinal3.','O sinal da curva localiza o fechamento em relação ao centro, após suavização. Não é SMI Ergodic.',levels=[-40,0,40],units='Escala aproximada -100 a 100')
def supertrend(period=10,factor=3):
    ar=rma(tr,period);upper=hl2+factor*ar;lower=hl2-factor*ar;line=np.full(n,np.nan);state=np.ones(n)
    for j in range(period-1,n):
        if j==period-1:line[j]=upper[j];state[j]=-1;continue
        if np.isfinite(upper[j-1]):upper[j]=min(upper[j],upper[j-1]) if close[j-1]<=upper[j-1] else upper[j]
        if np.isfinite(lower[j-1]):lower[j]=max(lower[j],lower[j-1]) if close[j-1]>=lower[j-1] else lower[j]
        if state[j-1]==-1:state[j]=1 if close[j]>upper[j] else -1
        else:state[j]=-1 if close[j]<lower[j] else 1
        line[j]=lower[j] if state[j]==1 else upper[j]
    return line,state
st,ststate=supertrend()
put(107,[('Supertrend10 ×3',st)],'ATR10 de Wilder; multiplicador3; continuidade das bandas e estado recursivo.','A linha muda de lado conforme as regras de preço e banda. A figura não executa operações.',overlay=True,units='Preço (u.m.)')
twap=np.zeros(n);ohlc4=(op+high+low+close)/4
for b in range(0,n,24):twap[b:b+24]=np.cumsum(ohlc4[b:b+24])/np.arange(1,len(ohlc4[b:b+24])+1)
put(109,[('TWAP por dia simulado',twap)],'Fonte OHLC4; média acumulada por barras de1hora; reinício a cada24barras.','Amostras igualmente espaçadas têm peso temporal igual; o volume não altera o resultado.',overlay=True,units='Preço (u.m.)')
trendstrength=S(close).rolling(20).corr(S(x)).to_numpy()
put(111,[('Trend Strength Index20',trendstrength)],'Pearson entre fechamento e índice da barra em20observações.','Alta regular tende a+1; queda regular, a-1; não é o TSI por dupla suavização.',levels=[-1,0,1],units='Correlação (-1 a 1)')
put(112,[('TEMA20',3*e1-3*e2+e3)],'3 EMA1 - 3 EMA2 + EMA3; todas com período20.','A combinação de médias é sobreposta ao preço e difere da variação percentual TRIX da ficha69.',overlay=True,units='Preço (u.m.)')
tsi=100*ema(ema(dm,25),13)/ema(ema(abs(dm),25),13)
put(113,[('True Strength Index25/13',tsi),('Sinal EMA7',ema(tsi,7))],'Dupla EMA25/13 de variação e variação absoluta; razão ×100; sinal7.','A curva normaliza impulso pelo movimento absoluto suavizado; não calcula correlação com o tempo.',levels=[0])
dd=100*(close/roll(close,14,'max')-1);ulcer=np.sqrt(roll(dd**2,14))
put(114,[('Ulcer Index14',ulcer)],'Recuos percentuais de máximos móveis14; raiz da média de14 recuos ao quadrado.','Recuos maiores e persistentes elevam o índice. É risco de queda do preço, não da curva de uma estratégia.',units='Índice (%)')
prev=np.r_[close[0],close[:-1]];bp=close-np.minimum(low,prev);true=np.maximum(high,prev)-np.minimum(low,prev)
uo=100*sum(w*roll(bp,p,'sum')/roll(true,p,'sum') for p,w in [(7,4),(14,2),(28,1)])/7
put(115,[('Ultimate Oscillator7/14/28',uo)],'Pressão C-min(L,C anterior); True Range; três razões ponderadas4/2/1.','A combinação de três horizontes ajuda a comparar impulso com menor dependência de uma única janela.',levels=[30,70],units='Escala 0-100')
put(116,[('Volume em intrabarras de alta',buy),('Volume em intrabarras de baixa',-sell)],'Duas somas intrabar hipotéticas. Neste exemplo, os volumes são alocados por uma proporção sintética independente da direção do candle principal.','As barras negativas servem para separar visualmente a parcela de baixa. Não são negócios negativos nem medição real de agressão.',kind='Esquema com volumes intrabar hipotéticos',units='Volume por lado',bar=True)
visible=np.full(n,np.nan);visible[80:180]=close[80:180].mean()
put(117,[('Média da área visível80-179',visible)],'Janela visual fixa hipotética entre barras80 e179; fonte fechamento.','A média vale só para o trecho destacado. Mudar a área visível mudaria o cálculo.',overlay=True,units='Preço (u.m.)')
def vstop():
    ar=rma(tr,20)*2;out=np.full(n,np.nan);state=True;mx=mn=close[19];out[19]=close[19]-ar[19]
    for j in range(20,n):
        mx=max(mx,close[j]);mn=min(mn,close[j]);q=max(out[j-1],mx-ar[j]) if state else min(out[j-1],mn+ar[j]);new=close[j]>=q
        if new!=state:mx=mn=close[j];q=mx-ar[j] if new else mn+ar[j]
        out[j]=q;state=new
    return out
put(118,[('Volatility Stop20 ×2',vstop())],'ATR20 ×2; extremo de fechamento desde a mudança de estado; referência móvel com troca de lado.','O nível segue o sentido vigente; a lógica de estado o distingue de uma simples banda estática.',overlay=True,units='Preço (u.m.)')
put(119,[('Volume por candle',vol),('SMA20 do volume',sma(vol,20))],'Volume-base sintético; média simples20; cores pela direção C-O.','O volume conta quantidade negociada. A cor acompanha o candle e não identifica todos os negócios como compradores ou vendedores.',units='Volume (unidades)',bar=True)
put(120,[('Delta final por agressor hipotético',delta)],'Compras agressoras hipotéticas menos vendas agressoras hipotéticas em cada barra.','A barra mostra o saldo do intervalo. Não reconstrói a trajetória intrabar e pode diferir do método padrão do TradingView.',levels=[0],bar=True,units='Saldo de volume')
vip=roll(abs(high-shift(low,1)),14,'sum')/roll(tr,14,'sum');vim=roll(abs(low-shift(high,1)),14,'sum')/roll(tr,14,'sum')
put(121,[('VI+14',vip),('VI-14',vim)],'Somas14 dos deslocamentos H-L anterior e L-H anterior; normalização pelo True Range.','Cruzamentos mostram predomínio relativo entre dois movimentos normalizados.',levels=[1],units='Razão')
avwap=np.full(n,np.nan)
for b in range(0,n,72):avwap[b:b+72]=np.cumsum(tp[b:b+72]*vol[b:b+72])/np.cumsum(vol[b:b+72])
put(122,[('VWAP: âncoras automáticas por período',avwap)],'Reinício determinístico a cada72barras (três dias); fonte preço típico.','A opção de período ilustra a ancoragem automática. Não usa seleção por extremos móveis nem eventos externos.',overlay=True,units='Preço (u.m.)')
put(123,[('WMA20',wma(close,20))],'Pesos lineares1a20; o maior peso corresponde ao fechamento mais recente.','O peso é temporal e não depende do volume negociado.',overlay=True,units='Preço (u.m.)')
put(124,[('Mandíbula: SMMA13, deslocada8',shift(rma(hl2,13),8)),('Dentes: SMMA8, deslocada5',shift(rma(hl2,8),5)),('Lábios: SMMA5, deslocada3',shift(rma(hl2,5),3))],'FonteHL2; médias suavizadas13/8/5 e deslocamentos positivos8/5/3.','Separação e ordem ajudam a descrever tendência; os deslocamentos apenas reposicionam cálculos passados.',overlay=True,units='Preço (u.m.)')
put(127,[('+DI14',pdi),('-DI14',mdi),('ADX14',adx)],'DMI14; ATR e suavizações de Wilder; ADX14.','Compare +DI/-DI para direção e ADX para intensidade. Cruzamento com intensidade baixa pode ser ruído.',levels=[20],units='Índice DMI/ADX')

