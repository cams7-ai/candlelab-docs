# Metodologia, dados e cálculos separados — Markdown + LaTeX

**Compatibilidade com a aplicação, atualizada em 08/12/2026:** os anexos desta edição histórica não foram recalculados. A API possui 126 registros canônicos e 16 aliases fora do catálogo. Consulte a [unificação dos indicadores](../docs/refatoracao_v0.4.0.md#indicadores-unificados-e-compatibilidade) para IDs atuais, políticas de reprodução e núcleos compartilhados.

As fórmulas usam LaTeX: `$...$` em linha e blocos cercados por três crases com o identificador `math`. No GitHub, abra a aba **Preview** do arquivo para visualizar as fórmulas. Outros leitores Markdown precisam oferecer suporte a matemática. Esta revisão amplia a documentação matemática da edição histórica; não regenera gráficos nem altera as séries numéricas.

## Escopo da conversão

As 127 fichas seguem o PDF original de 134 páginas: a ficha $i$ corresponde à página $i+4$. Definições, exemplos aritméticos e cuidados foram preservados. As figuras novas usam dados reais sempre que os dados necessários estão disponíveis. Os gráficos antigos, simulados, foram extraídos e preservados separadamente.

Este é um relatório de indicadores, não um novo conjunto de 127 estratégias. Sem regras de entrada, saída, dimensionamento e risco, não existe resultado financeiro atribuível ao indicador isolado. Por isso, não foram procurados “lucros” de ATR, fases lunares ou volume, nem aplicadas taxas a séries que não representam operações.

## Dados e períodos

| Conjunto | Uso |
|---|---|
| BTCUSDT Spot 1h, 81.149 candles de 2017-08-17 a 2026-11-24 | Origem preservada e sazonalidade |
| Últimos 4.000 candles contínuos de BTCUSDT 1h, desde 2026-06-11 | Janela efetiva dos cálculos dos indicadores |
| Últimos 240 candles, 2026-11-14 16:00 a 2026-11-24 15:59:59.999 UTC | Janela gráfica comum |
| Últimos 60 candles | Visualização de barras largas na ficha 021 |
| ETHUSDT Spot 1h, alinhado às mesmas 4.000 horas | Correlação de retornos BTC/ETH |
| BTCUSDT Spot 1m, 16.800 candles | Delta, CVD, Up/Down Volume e aproximação de perfil |

Os 111 ZIPs mensais do histórico BTC foram conferidos pelos SHA-256 publicados pela Binance. Os arquivos complementares mensais ETH e diários BTC 1m também foram conferidos. As respostas da API do mês/dia mais recente foram preservadas em JSON; não possuem um CHECKSUM publicado equivalente. O manifesto local permite conferir os bytes da edição entregue.

Timestamps do arquivo público Spot de 2025 em diante são originalmente em microssegundos. Os JSONs de klines deste pacote usam milissegundos, com os campos de preço/volume preservados como strings. Não foram fabricados candles para preencher lacunas. A janela recente de 4.000 horas não tem lacunas. O restante do histórico mantém as lacunas declaradas na origem.

## Organização dos arquivos numéricos

| Arquivo | Conteúdo |
|---|---|
| `data/BTCUSDT-1h-historico-klines.json.gz` | Histórico completo preservado, array Binance de 12 campos |
| `data/BTCUSDT-1h-calculo.json.gz` | As 4.000 barras efetivamente usadas nos cálculos |
| `data/BTCUSDT-1h-janela-recente-klines.json` | As 240 barras comuns, importáveis no CandleLab |
| `data/ETHUSDT-1h-comparacao.json.gz` | Segunda série real usada na correlação |
| `data/BTCUSDT-1m-intrabarras.json.gz` | Intrabarras reais com os 12 campos originais |
| `data/NNN-…-exemplo.json` | Valores exatos desenhados, parâmetros, eventos e vínculos |
| `calculos/NNN-…-parametros.json` | Configuração utilizada e parâmetros específicos |
| `calculos/NNN-…-completo.json.gz` | Todas as séries nas 4.000 barras, eventos e detalhes, incluindo âncoras e classificações |
| `calculos/NNN-…-series.csv.gz` | Séries completas em formato de tabela |
| `calculos/intermediarios_completos.json.gz` e `.csv.gz` | Séries intermediárias da base, como TR, ATR, ganhos/perdas, médias e força de volume |
| `calculos/intrabarras_classificadas.csv.gz` | Classificação de cada minuto para Up/Down e Delta, com as duas regras de doji distintas |
| `calculos/catalogo_indicadores.json` | Relação dos 127 itens, status e arquivos |

Índices começam em zero. Nos anexos completos, o índice corresponde a `BTCUSDT-1h-calculo.json.gz`. No exemplo, `global_indices_in_calculation` informa o vínculo com esse índice. `klines_local_start_index` informa onde começa a janela particular no JSON comum de 240 candles. Ausência no aquecimento é `null`, não zero. JSONs são gerados com `allow_nan=False`; não há `NaN`/`Infinity` inválidos.

Os nomes `buy`, `sell`, `delta` e `cvd` na base intermediária identificam cálculos auxiliares a partir do campo Binance *taker buy base asset volume*: $buy_t=b_t$, $sell_t=V_t-b_t$, $delta_t=2b_t-V_t$ e $cvd_t=\sum_{j=0}^{t}delta_j$, onde $b_t$ é o campo de índice $9$. Esses auxiliares não são os valores finais do CVD por direção de intrabarras das fichas 034/120. Para reproduzir o gráfico, use as séries do anexo específico da ficha.

## Notação, unidades e disponibilidade

O código dos cálculos está em [calculos_base.py](scripts/calculos_base.py). As configurações finais são aplicadas em [gerar_pacote.py](scripts/gerar_pacote.py) e [revisao_dados.py](scripts/revisao_dados.py), que substituem algumas definições e descrições preliminares da base. As fórmulas deste documento descrevem essa configuração final, não uma implementação certificada dos indicadores nativos.

| Símbolo | Significado |
|---|---|
| $t$ | Índice da barra nas $4\,000$ horas de cálculo, de $0$ a $3\,999$ |
| $O_t,H_t,L_t,C_t$ | Abertura, máxima, mínima e fechamento, em USDT por unidade-base |
| $V_t,W_t$ | Volume-base (BTC no par BTCUSDT) e volume financeiro em USDT; campos Binance de índices $5$ e $7$ |
| $p$ | Período inteiro positivo, em barras, salvo indicação de dias ou meses |
| $x_t$ | Observação de uma série genérica |
| $\mathbf{1}[A]$ | $1$ quando $A$ é verdadeira e $0$ caso contrário |
| $\mathrm{sgn}(x)$ | $+1$, $0$ ou $-1$, conforme o sinal de $x$ |

As fontes de preço e os extremos móveis são:

```math
TP_t=\frac{H_t+L_t+C_t}{3},\qquad HL2_t=\frac{H_t+L_t}{2},\qquad OHLC4_t=\frac{O_t+H_t+L_t+C_t}{4},
```

```math
HH_{p,t}=\max_{0\leq i\lt p}H_{t-i},\qquad LL_{p,t}=\min_{0\leq i\lt p}L_{t-i}.
```

As janelas incluem a barra atual, salvo indicação explícita. Um cálculo com janela completa só fica disponível quando todas as observações exigidas existem. Para os exemplos comuns:

```math
t_{\text{cálculo}}=t_{\mathrm{local\ do\ exemplo}}+
\mathrm{global\_indices\_in\_calculation}[0].
```

A fórmula acima vale para a janela consecutiva exportada; o mapeamento explícito em `global_indices_in_calculation` é a referência definitiva. A janela comum começa em $4\,000-240=3\,760$. A ficha 021 usa apenas as últimas $60$ barras.

Para converter um timestamp público originalmente em microssegundos para milissegundos:

```math
T_{\mathrm{ms}}=\left\lfloor\frac{T_{\mu\mathrm{s}}}{1\,000}\right\rfloor.
```

Valores não finitos são serializados como `null`, não como zero. Uma divisão por zero não gera sinal de negociação. Quando a implementação possui tratamento especial — RSI, Fisher, Klinger ou eficiência da KAMA, por exemplo — ele é indicado na respectiva fórmula. O código não reinicializa automaticamente uma RMA quando uma ausência surge depois de sua semente.

## Fórmulas e inicialização comuns

### SMA, EMA, Wilder/RMA, WMA e HMA — 043, 048, 102, 105 e 123

```math
\mathrm{SMA}_{p,t}(x)=\frac{1}{p}\sum_{i=0}^{p-1}x_{t-i}.
```

A EMA usa a primeira observação válida, de índice $t_0$, como semente, sem ajuste retrospectivo de pesos (`adjust=False`):

```math
\alpha_p=\frac{2}{p+1},\qquad EMA_{p,t_0}(x)=x_{t_0},\qquad
EMA_{p,t}(x)=\alpha_px_t+(1-\alpha_p)EMA_{p,t-1}(x).
```

A RMA usa a primeira janela completa de $p$ valores válidos, terminada em $t_\star$:

```math
RMA_{p,t_\star}(x)=SMA_{p,t_\star}(x),\qquad
RMA_{p,t}(x)=\frac{(p-1)RMA_{p,t-1}(x)+x_t}{p}.
```

A WMA dá peso maior ao valor mais recente; a HMA arredonda metade e raiz do período para baixo:

```math
WMA_{p,t}(x)=\frac{\sum_{i=0}^{p-1}(p-i)x_{t-i}}{p(p+1)/2},
```

```math
y_t=2WMA_{\lfloor p/2\rfloor,t}(C)-WMA_{p,t}(C),\qquad
HMA_{p,t}=WMA_{\lfloor\sqrt p\rfloor,t}(y).
```

Essas definições atendem diretamente às fichas **043, 048, 102, 105 e 123**: EMA20, HMA20, SMA20, RMA20 e WMA20. Na HMA20, os períodos internos são $10$ e $20$, e o externo é $4$; na HMA9 do rating, são $4$, $9$ e $3$.

### True Range, ATR e dispersão — 007

```math
TR_t=\begin{cases}
H_t-L_t,&t=0,\\
\max(H_t-L_t,\lvert H_t-C_{t-1}\rvert,\lvert L_t-C_{t-1}\rvert),&t\gt 0,
\end{cases}
\qquad ATR_{p,t}=RMA_{p,t}(TR).
```

A ficha **007** usa $p=14$. Para uma fonte $x$, a dispersão populacional é:

```math
\bar x_{p,t}=SMA_{p,t}(x),\qquad
\sigma_{p,t}(x)=\sqrt{\frac{1}{p}\sum_{i=0}^{p-1}(x_{t-i}-\bar x_{p,t})^2}.
```

Essa convenção usa `ddof=0`. Na sazonalidade, o desvio amostral usa divisor $N-1$, como definido adiante.

### Variações, retornos, RSI e cruzamentos — 089

```math
\Delta C_t=C_t-C_{t-1},\qquad
ROC_{p,t}=100\left(\frac{C_t}{C_{t-p}}-1\right),\qquad
\ell_t=\ln\left(\frac{C_t}{C_{t-1}}\right).
```

Na base, algumas séries cumulativas e osciladores usam $\Delta C_0=0$; o RSI usa variação inicial ausente. Seus ganhos e perdas são:

```math
G_{p,t}=RMA_{p,t}(\max(\Delta C,0)),\qquad
D_{p,t}=RMA_{p,t}(\max(-\Delta C,0)),
```

```math
RSI_{p,t}=\begin{cases}
50,&G_{p,t}=D_{p,t}=0,\\
100,&G_{p,t}\gt 0\ \text{e}\ D_{p,t}=0,\\
100-\dfrac{100}{1+G_{p,t}/D_{p,t}},&D_{p,t}\gt 0.
\end{cases}
```

Antes das sementes válidas, o RSI fica ausente. A ficha **089** usa $p=14$; a função auxiliar de RSI também atende Connors e Knoxville.

```math
\mathrm{crossUp}_t(a,b)=(a_t\gt b_t)\land(a_{t-1}\leq b_{t-1}),
```

```math
\mathrm{crossDown}_t(a,b)=(a_t\lt b_t)\land(a_{t-1}\geq b_{t-1}).
```

Uma permanência acima ou abaixo não é um novo cruzamento. As médias cumulativas, ADL, OBV, PVT e VWAP dependem da âncora declarada. As $3\,760$ barras anteriores à janela gráfica reduzem efeitos de inicialização, sem comprovar igualdade bit a bit com outra plataforma.

## Médias e referências de preço

### ALMA, DEMA, TEMA, ribbons e VWMA — 008, 038, 064, 065, 068 e 112

A ALMA20 usa posições $i=0,\ldots,19$ do valor mais antigo ao mais recente, offset $0{,}85$ e sigma de configuração $6$:

```math
m=0{,}85(20-1),\qquad s=\frac{20}{6},\qquad
w_i=\exp\left(-\frac{(i-m)^2}{2s^2}\right),\qquad
ALMA_t=\frac{\sum_{i=0}^{19}w_iC_{t-19+i}}{\sum_{i=0}^{19}w_i}.
```

Definindo $E^{(1)}=EMA_{20}(C)$, $E^{(2)}=EMA_{20}(E^{(1)})$ e $E^{(3)}=EMA_{20}(E^{(2)})$:

```math
DEMA_{20,t}=2E_t^{(1)}-E_t^{(2)},\qquad
TEMA_{20,t}=3E_t^{(1)}-3E_t^{(2)}+E_t^{(3)}.
```

A ficha 064 marca cruzamentos entre SMA9 e SMA21. A ribbon 065 reúne SMA5, SMA10, SMA20 e SMA40. A VWMA20 é:

```math
VWMA_{20,t}=\frac{\sum_{i=0}^{19}C_{t-i}V_{t-i}}{\sum_{i=0}^{19}V_{t-i}}.
```

### KAMA, McGinley e mediana — 051, 059 e 060

A KAMA usa eficiência de $10$ barras e limites de suavização $2$ e $30$:

```math
ER_t=\frac{\lvert C_t-C_{t-10}\rvert}{\sum_{i=0}^{9}\lvert\Delta C_{t-i}\rvert},\qquad
SC_t=\left[ER_t\left(\frac{2}{3}-\frac{2}{31}\right)+\frac{2}{31}\right]^2,
```

```math
KAMA_{10}=C_{10},\qquad KAMA_t=KAMA_{t-1}+SC_t(C_t-KAMA_{t-1}),\quad t\geq11.
```

Se o denominador da eficiência for zero, não se inventa uma eficiência; a ausência pode propagar na recorrência. Na McGinley, a semente é o primeiro fechamento e não há fator adicional $k$:

```math
MD_0=C_0,\qquad
MD_t=MD_{t-1}+\frac{C_t-MD_{t-1}}{14(C_t/MD_{t-1})^4}.
```

A ficha 060 usa $M_t=\mathrm{mediana}(HL2_{t-19},\ldots,HL2_t)$, sua EMA20 e as bandas $M_t\pm2ATR_{14,t}$. Para $20$ observações, a mediana é a média dos dois valores centrais ordenados.

### Regressão móvel, canal fixo e média visível — 056, 057 e 117

Para $p$ preços $y_i=C_{t-p+1+i}$ e abscissas $i=0,\ldots,p-1$:

```math
\widehat\beta=\frac{\sum_i(i-\bar i)(y_i-\bar y)}{\sum_i(i-\bar i)^2},\qquad
\widehat\alpha=\bar y-\widehat\beta\bar i,\qquad
LSMA_{p,t}=\widehat\alpha+\widehat\beta(p-1).
```

A LSMA usa $p=25$. O canal 057 ajusta uma única regressão às últimas $120$ barras e calcula resíduos $e_i=y_i-(\widehat\alpha+\widehat\beta i)$:

```math
\sigma_e=\sqrt{\frac{1}{120}\sum_i(e_i-\bar e)^2},\qquad
\mathrm{Canal}_i^{\pm}=\widehat\alpha+\widehat\beta i\pm2\sigma_e.
```

Esse canal é retrospectivo. A média visível 117 também usa a janela inteira escolhida ao final:

```math
\overline C_{\text{visível}}=\frac{1}{240}\sum_{t=3760}^{3999}C_t.
```

Ela não estava disponível na primeira barra da área desenhada.

### Ichimoku e Alligator — 072 e 124

```math
T_t=\frac{HH_{9,t}+LL_{9,t}}{2},\quad
K_t=\frac{HH_{26,t}+LL_{26,t}}{2},\quad
S_{A,t}=\frac{T_t+K_t}{2},\quad
S_{B,t}=\frac{HH_{52,t}+LL_{52,t}}{2}.
```

Os spans são desenhados $26$ barras à direita; Chikou desenha $C_t$ em $t-26$. Os JSONs mantêm spans no instante do cálculo e declaram os deslocamentos separadamente. No Alligator, os valores exibidos no índice $t$ são:

```math
J_t=RMA_{13,t-8}(HL2),\qquad
D_t^{\mathrm{Alligator}}=RMA_{8,t-5}(HL2),\qquad
L_t^{\mathrm{Alligator}}=RMA_{5,t-3}(HL2).
```

Deslocamentos gráficos reposicionam cálculos conhecidos, sem gerar previsões.

## Bandas, amplitude e volatilidade

### Bollinger, %B, BBTrend, largura, envelope e Keltner — 019, 020, 022, 041, 052 e 055

Para as bandas de período $p$, sejam $M_{p,t}=SMA_{p,t}(C)$ e $B_{p,t}^{\pm}=M_{p,t}\pm2\sigma_{p,t}(C)$. A edição usa $p=20$ como configuração principal:

```math
\%B_t=\frac{C_t-B_{20,t}^{-}}{B_{20,t}^{+}-B_{20,t}^{-}},\qquad
BBW_t=100\frac{B_{20,t}^{+}-B_{20,t}^{-}}{M_{20,t}},
```

```math
BBTrend_t=100\frac{\lvert B_{20,t}^{-}-B_{50,t}^{-}\rvert-
\lvert B_{20,t}^{+}-B_{50,t}^{+}\rvert}{M_{20,t}}.
```

A escala de %B é uma razão: $0$ e $1$ correspondem às bandas inferior e superior. O envelope usa $SMA_{20,t}(C)(1\pm0{,}02)$. O Keltner **deste pacote de indicadores** usa:

```math
KC_t^{\pm}=EMA_{20,t}(C)\pm2ATR_{14,t}.
```

Essa configuração difere de EMA20 com ATR10×1,5 do pacote das 23 estratégias; os dois estudos mantêm seus parâmetros próprios.

### Canal de Donchian anterior — 037

A janela exclui o candle atual, usando as vinte barras anteriores:

```math
DC_t^{+}=\max_{1\leq i\leq20}H_{t-i}=HH_{20,t-1},\qquad
DC_t^{-}=\min_{1\leq i\leq20}L_{t-i}=LL_{20,t-1}.
```

Essa escolha permite comparar o preço atual com um canal já conhecido; difere da versão que inclui a própria barra atual.

### ADR diário e volatilidade histórica — 006 e 047

Se $d$ é o dia UTC atual, e $d_1,\ldots,d_5$ são os cinco dias UTC anteriores completos mais recentes disponíveis:

```math
H_d=\max_{t\in d}H_t,\quad L_d=\min_{t\in d}L_t,\qquad
ADR_d=\frac{1}{5}\sum_{k=1}^{5}(H_{d_k}-L_{d_k}).
```

Um dia completo tem $24$ barras, começando à meia-noite UTC. O ADR não inclui a amplitude futura do dia atual. A volatilidade histórica usa $30$ retornos logarítmicos horários e ano de $365\times24$ horas:

```math
HV_t=100\sqrt{365\times24}\;\sigma_{30,t}(\ell).
```

O fator anualiza a dispersão observada; não calcula retorno anual nem previsão de volatilidade.

### CHOP, Chop Zone, Mass Index e Ulcer — 029, 030, 058 e 114

```math
CHOP_t=100\frac{\log_{10}\left(\dfrac{\sum_{i=0}^{13}TR_{t-i}}{HH_{14,t}-LL_{14,t}}\right)}{\log_{10}(14)},
```

```math
Z_t^{\mathrm{Chop}}=\frac{EMA_{34,t}(C)-EMA_{34,t-1}(C)}{ATR_{14,t}}.
```

A adaptação Chop Zone classifica positivo acima de $0{,}10$, negativo abaixo de $-0{,}10$ e neutro entre os limiares.

```math
Mass_t=\sum_{i=0}^{24}\frac{EMA_{9,t-i}(H-L)}{EMA_{9,t-i}(EMA_9(H-L))}.
```

No Ulcer, o primeiro nível usa máximos móveis de **fechamentos**, não máximas intrabar:

```math
d_t=100\left(\frac{C_t}{\max_{0\leq i\lt 14}C_{t-i}}-1\right),\qquad
Ulcer_t=\sqrt{\frac{1}{14}\sum_{i=0}^{13}d_{t-i}^{2}}.
```

Essa sequência de duas janelas difere de calcular todos os recuos contra uma única máxima da janela final. Não é drawdown de uma carteira de estratégia.

## Osciladores de preço e direção

### Aroon, DMI e ADX — 009, 010, 016 e 127

**Mapeamento no CandleLab:** as fichas [016 — ADX](relatorio_127_indicadores_tradingview.md#indicador-016) e [127 — DMI](relatorio_127_indicadores_tradingview.md#indicador-127) compartilham `DMI@1`. Para a ficha 016, exiba apenas `adx`; para a ficha 127, exiba `plus_di`, `minus_di` e `adx`. O código também disponibiliza `atr` como saída auxiliar. Essa seleção altera as séries apresentadas, não a fórmula do ADX. Os 127 itens são fichas do documento de origem, não necessariamente 127 códigos distintos. As fórmulas e os valores dos exemplos históricos permanecem os mesmos.

Se $a_H$ e $a_L$ são as idades, em barras, da máxima e mínima mais recentes dentro das últimas $26$ observações, com $0\leq a_H,a_L\leq25$:

```math
Aroon_t^{+}=100\frac{25-a_H}{25},\qquad
Aroon_t^{-}=100\frac{25-a_L}{25},\qquad
AroonOsc_t=Aroon_t^{+}-Aroon_t^{-}.
```

Empates favorecem o extremo mais recente. No DMI:

```math
u_t=H_t-H_{t-1},\qquad d_t=L_{t-1}-L_t,
```

```math
DM_t^{+}=\begin{cases}u_t,&u_t\gt d_t\ \text{e}\ u_t\gt 0,\\0,&\text{caso contrário},\end{cases}
\quad
DM_t^{-}=\begin{cases}d_t,&d_t\gt u_t\ \text{e}\ d_t\gt 0,\\0,&\text{caso contrário},\end{cases}
```

```math
DI_t^{\pm}=100\frac{RMA_{14,t}(DM^{\pm})}{ATR_{14,t}},\qquad
DX_t=100\frac{\lvert DI_t^{+}-DI_t^{-}\rvert}{DI_t^{+}+DI_t^{-}},\qquad
ADX_t=RMA_{14,t}(DX).
```

Os dois DM começam em zero. Direção é representada por DI; ADX mede intensidade. Denominadores nulos deixam o resultado indefinido.

### Awesome, BOP, CCI, CMO, DPO e Elder — 017, 018, 023, 027, 031, 036 e 045

```math
AO_t=SMA_{5,t}(HL2)-SMA_{34,t}(HL2),\qquad
BOP_t=SMA_{5,t}\left(\frac{C-O}{H-L}\right).
```

Para CCI, usa-se o desvio absoluto médio da mesma janela em relação à média dessa janela:

```math
\mu_{p,t}=SMA_{p,t}(TP),\qquad
MAD_{p,t}=\frac{1}{p}\sum_{i=0}^{p-1}\lvert TP_{t-i}-\mu_{p,t}\rvert,\qquad
CCI_{p,t}=\frac{TP_t-\mu_{p,t}}{0{,}015MAD_{p,t}}.
```

A ficha 031 usa $p=20$; Woodies usa CCI14 principal e CCI6 turbo, sem implementar todos os padrões do sistema.

```math
G_t^{\Sigma}=\sum_{i=0}^{13}\max(\Delta C_{t-i},0),\qquad
D_t^{\Sigma}=\sum_{i=0}^{13}\max(-\Delta C_{t-i},0),\qquad
CMO_t=100\frac{G_t^{\Sigma}-D_t^{\Sigma}}{G_t^{\Sigma}+D_t^{\Sigma}},
```

```math
DPO_t=C_{t-11}-SMA_{20,t}(C),\qquad
Bull_t=H_t-EMA_{13,t}(C),\quad Bear_t=L_t-EMA_{13,t}(C).
```

O DPO é exibido na barra de cálculo, sem centralização no passado.

### MACD, PPO, PVO, momentum, ROC, Coppock e TRIX — 032, 061, 067, 069, 075, 082 e 087

```math
MACD_t=EMA_{12,t}(C)-EMA_{26,t}(C),\qquad
S_t^{\mathrm{MACD}}=EMA_{9,t}(MACD),\qquad Hist_t=MACD_t-S_t^{\mathrm{MACD}},
```

```math
PPO_t=100\frac{EMA_{12,t}(C)-EMA_{26,t}(C)}{EMA_{26,t}(C)},\qquad
PVO_t=100\frac{EMA_{12,t}(V)-EMA_{26,t}(V)}{EMA_{26,t}(V)}.
```

PPO e PVO usam sinal EMA9 da respectiva série. Momentum10 é $C_t-C_{t-10}$, enquanto ROC10 é percentual. Coppock usa barras horárias nesta edição:

```math
Coppock_t=WMA_{10,t}(ROC_{14}+ROC_{11}).
```

Se $T_t=EMA_{15,t}(EMA_{15}(EMA_{15}(C)))$:

```math
TRIX_t=100\left(\frac{T_t}{T_{t-1}}-1\right),\qquad S_t^{\mathrm{TRIX}}=EMA_{9,t}(TRIX).
```

### Estocástico, Williams, Stoch RSI e Connors — 042, 049, 050 e 099

```math
K_t^{0}=100\frac{C_t-LL_{14,t}}{HH_{14,t}-LL_{14,t}},\qquad
\%K_t=SMA_{3,t}(K^0),\qquad \%D_t=SMA_{3,t}(\%K),
```

```math
\%R_t=-100\frac{HH_{14,t}-C_t}{HH_{14,t}-LL_{14,t}}.
```

O RSI estocástico normaliza o RSI14 por seus próprios extremos de $14$ barras:

```math
SR_t^{0}=100\frac{RSI_{14,t}-\min_{0\leq i\lt 14}RSI_{14,t-i}}{\max_{0\leq i\lt 14}RSI_{14,t-i}-\min_{0\leq i\lt 14}RSI_{14,t-i}},\quad
SR_t^K=SMA_{3,t}(SR^0),\quad SR_t^D=SMA_{3,t}(SR^K).
```

A sequência assinada de Connors começa em $q_0=0$:

```math
q_t=\begin{cases}\max(q_{t-1},0)+1,&\Delta C_t\gt 0,\\\min(q_{t-1},0)-1,&\Delta C_t\lt 0,\\0,&\Delta C_t=0.\end{cases}
```

O percent rank compara o retorno atual com os $100$ anteriores, contando apenas valores estritamente menores:

```math
PR_t=\frac{100}{100}\sum_{i=1}^{100}\mathbf{1}[ROC_{1,t-i}\lt ROC_{1,t}],\qquad
CRSI_t=\frac{RSI_{3,t}(C)+RSI_{2,t}(q)+PR_t}{3}.
```

### Fisher, KST, PMO e Special K — 044, 054, 081 e 085

O Fisher normaliza HL2 em $10$ barras:

```math
z_t=2\left(\frac{HL2_t-\min_{0\leq i\lt 10}HL2_{t-i}}{\max_{0\leq i\lt 10}HL2_{t-i}-\min_{0\leq i\lt 10}HL2_{t-i}}-\frac12\right).
```

Na recorrência, $z_t$ indefinido é substituído por zero, com $v_0=F_0=0$:

```math
v_t=\mathrm{clip}(0{,}33z_t+0{,}67v_{t-1},-0{,}999,0{,}999),\qquad
F_t=\frac12\ln\left(\frac{1+v_t}{1-v_t}\right)+\frac12F_{t-1}.
```

O sinal é $F_{t-1}$. A operação clip limita o argumento aos extremos indicados.

```math
KST_t=\sum_{k=1}^{4}w_kSMA_{q_k,t}(ROC_{p_k}),\qquad
S_t^{\mathrm{KST}}=SMA_{9,t}(KST).
```

| Componente | $p_k$ do ROC | $q_k$ da SMA | Peso $w_k$ |
|---|---|---|---|
| 1 | 10 | 10 | 1 |
| 2 | 15 | 10 | 2 |
| 3 | 20 | 10 | 3 |
| 4 | 30 | 15 | 4 |

No PMO, $E_p^\star$ representa uma EMA com $\alpha=2/p$, diferente de $2/(p+1)$:

```math
PMO_t=E_{20,t}^{\star}\left(10E_{35}^{\star}(ROC_1)\right),\qquad
S_t^{\mathrm{PMO}}=EMA_{10,t}(PMO).
```

O Special K soma $12$ componentes:

```math
SK_t=\sum_{k=1}^{12}w_kSMA_{q_k,t}(ROC_{p_k}),\qquad
S_t^{\mathrm{SK}}=SMA_{100,t}(SMA_{100}(SK)).
```

| Componente | $p_k$ | $q_k$ | $w_k$ |
|---|---|---|---|
| 1–4 | 10, 15, 20, 30 | 10, 10, 10, 15 | 1, 2, 3, 4 |
| 5–8 | 40, 65, 75, 100 | 50, 65, 75, 100 | 1, 2, 3, 4 |
| 9–12 | 195, 265, 390, 530 | 130, 130, 130, 195 | 1, 2, 3, 4 |

Todos os componentes usam a mesma série real de $4\,000$ candles.

### Vigor, volatilidade relativa, SMI e True Strength — 090, 091, 103, 104, 106 e 113

Defina o filtro simétrico:

```math
\mathcal S_t(x)=\frac{x_t+2x_{t-1}+2x_{t-2}+x_{t-3}}{6}.
```

O Relative Vigor usa:

```math
Vigor_t=\frac{SMA_{10,t}(\mathcal S(C-O))}{SMA_{10,t}(\mathcal S(H-L))},\qquad
S_t^{\mathrm{Vigor}}=\mathcal S_t(Vigor).
```

No Relative Volatility, seja $s_t=\sigma_{10,t}(C)$, $u_t=s_t\mathbf{1}[\Delta C_t\geq0]$ e $d_t=s_t\mathbf{1}[\Delta C_t\lt 0]$:

```math
RVI_t=100\frac{RMA_{14,t}(u)}{RMA_{14,t}(u)+RMA_{14,t}(d)}.
```

A atribuição por direção é feita por seleção condicional no código; a componente não selecionada vale zero, inclusive durante o aquecimento da dispersão. Defina $\mathcal E_{a,b}(x)=EMA_b(EMA_a(x))$:

```math
Erg_t=\frac{\mathcal E_{5,20,t}(\Delta C)}{\mathcal E_{5,20,t}(\lvert\Delta C\rvert)},\quad
S_t^{\mathrm{Erg}}=EMA_{5,t}(Erg),\quad
Osc_t^{\mathrm{Erg}}=Erg_t-S_t^{\mathrm{Erg}},
```

```math
TSI_t=100\frac{\mathcal E_{25,13,t}(\Delta C)}{\mathcal E_{25,13,t}(\lvert\Delta C\rvert)},\qquad
S_t^{\mathrm{TSI}}=EMA_{7,t}(TSI).
```

O Stochastic Momentum Index é outro cálculo, baseado no centro da amplitude de $10$ barras:

```math
SMI_t=200\frac{\mathcal E_{3,3,t}(C-(HH_{10}+LL_{10})/2)}{\mathcal E_{3,3,t}(HH_{10}-LL_{10})},\qquad
S_t^{\mathrm{SMI}}=EMA_{3,t}(SMI).
```

### Ultimate e Vortex — 115 e 121

Com $C_{-1}=C_0$ apenas para inicializar a primeira barra:

```math
BP_t=C_t-\min(L_t,C_{t-1}),\qquad
TR_t^{\mathrm U}=\max(H_t,C_{t-1})-\min(L_t,C_{t-1}),\qquad
A_{p,t}=\frac{\sum_{i=0}^{p-1}BP_{t-i}}{\sum_{i=0}^{p-1}TR_{t-i}^{\mathrm U}},
```

```math
UO_t=\frac{100}{7}(4A_{7,t}+2A_{14,t}+A_{28,t}),
```

```math
VI_t^{+}=\frac{\sum_{i=0}^{13}\lvert H_{t-i}-L_{t-i-1}\rvert}{\sum_{i=0}^{13}TR_{t-i}},\qquad
VI_t^{-}=\frac{\sum_{i=0}^{13}\lvert L_{t-i}-H_{t-i-1}\rvert}{\sum_{i=0}^{13}TR_{t-i}}.
```

O Vortex requer preços anteriores reais para seus deslocamentos; não usa a convenção inicial do Ultimate.

## Volume, acumulações e dados intrabar

### Volume financeiro, ADL, razão de candles e Chaikin — 001, 002, 005, 024 e 025

```math
Volume24h_t=\sum_{i=0}^{23}W_{t-i},\qquad
MFM_t=\frac{2C_t-H_t-L_t}{H_t-L_t},\qquad MFV_t=MFM_tV_t,
```

```math
ADL_t=\sum_{j=0}^{t}MFV_j,\qquad
CMF_t=\frac{\sum_{i=0}^{19}MFV_{t-i}}{\sum_{i=0}^{19}V_{t-i}},\qquad
Chaikin_t=EMA_{3,t}(ADL)-EMA_{10,t}(ADL).
```

O volume financeiro usa o campo real em USDT, não $TP\times V$. A ADL tem âncora na primeira barra calculada; uma contribuição indefinida pode propagar na soma cumulativa. A razão de candles da ficha 005 é:

```math
R_t^{\mathrm{barras}}=\frac{\sum_{i=0}^{19}\mathbf{1}[C_{t-i}\gt O_{t-i}]}{\sum_{i=0}^{19}\mathbf{1}[C_{t-i}\lt O_{t-i}]}.
```

Dojis são excluídos das duas contagens. Não é a razão de ativos em alta/baixa de um universo.

### EOM, Force Index, MFI e Klinger — 039, 040, 053 e 062

```math
EOM_t^0=10\,000\frac{(HL2_t-HL2_{t-1})(H_t-L_t)}{V_t},\qquad
EOM_t=SMA_{14,t}(EOM^0),\qquad EFI_t=EMA_{13,t}(\Delta C\,V).
```

Para MFI, seja $F_t=TP_tV_t$, $F_t^+=F_t\mathbf{1}[TP_t\gt TP_{t-1}]$ e $F_t^-=F_t\mathbf{1}[TP_t\lt TP_{t-1}]$:

```math
MFI_t=100-\frac{100}{1+\dfrac{\sum_{i=0}^{13}F_{t-i}^+}{\sum_{i=0}^{13}F_{t-i}^-}}.
```

A primeira comparação de TP é ausente e ambas as contribuições iniciais valem zero. Uma soma negativa nula com positiva maior que zero resulta em $100$; ambas nulas deixam MFI indefinido.

No Klinger, a direção $T_t$ é $+1$ se $H_t+L_t+C_t$ superar o valor anterior e $-1$ caso contrário; empates e a semente inicial são negativos. Seja $dm_t=H_t-L_t$:

```math
cm_0=dm_0,\qquad cm_t=\begin{cases}cm_{t-1}+dm_t,&T_t=T_{t-1},\\dm_{t-1}+dm_t,&T_t\ne T_{t-1},\end{cases}
```

```math
VF_t=2V_t\left(\frac{dm_t}{cm_t}-1\right)T_t\times100,\qquad
KO_t=EMA_{34,t}(VF)-EMA_{55,t}(VF),\qquad S_t^{\mathrm{KO}}=EMA_{13,t}(KO).
```

Se $cm_t=0$, o código usa $dm_t/cm_t=1$ nessa expressão, produzindo $VF_t=0$. Não há força senoidal ou série independente inventada.

### OBV, Net Volume, PVT, NVI/PVI e volume comum — 070, 071, 073, 079, 084 e 119

Com $\Delta C_0=0$:

```math
NV_t=\mathrm{sgn}(\Delta C_t)V_t,\qquad
OBV_t=\sum_{j=0}^{t}NV_j,\qquad
PVT_t=\sum_{j=1}^{t}V_j\left(\frac{C_j}{C_{j-1}}-1\right).
```

OBV e PVT começam em zero. NVI e PVI começam em $1\,000$:

```math
NVI_t=NVI_{t-1}\begin{cases}C_t/C_{t-1},&V_t\lt V_{t-1},\\1,&\text{caso contrário},\end{cases}
```

```math
PVI_t=PVI_{t-1}\begin{cases}C_t/C_{t-1},&V_t\gt V_{t-1},\\1,&\text{caso contrário}.\end{cases}
```

A ficha 119 mostra $V_t$ e $SMA_{20,t}(V)$, com cor por $C_t-O_t$. A cor não identifica o agressor dos negócios.

### VWAP e ancoragem automática — 080 e 122

Para uma âncora $a$:

```math
VWAP_t^{(a)}=\frac{\sum_{j=a}^{t}TP_jV_j}{\sum_{j=a}^{t}V_j}.
```

Na ficha 080, $a=0$. Na 122, a âncora reinicia deterministicamente a cada $72$ barras:

```math
a(t)=72\left\lfloor\frac{t}{72}\right\rfloor.
```

São aproximações por preço típico de candles. O VWAP exato dos negócios exigiria valores financeiros e quantidades desses negócios; não se atribui essa exatidão ao produto $TP\times V$.

### Volume relativo no horário — 092

A implementação compara cada índice $t$ com os índices anteriores separados por $24$ barras, usando no máximo cinco observações:

```math
\mathcal H_t=\{t-24k:k\in\{1,\ldots,5\},\ t-24k\geq0\},\qquad
RV_t=\frac{V_t}{\dfrac{1}{\#\mathcal H_t}\sum_{j\in\mathcal H_t}V_j},\quad t\geq24.
```

Como a janela é contínua e horária, isso compara a mesma hora UTC. Antes de $t=24$, o valor fica ausente. Usa até cinco dias anteriores, sem exigir cinco quando ainda não existem.

### Delta, CVD e Up/Down Volume — 034, 116 e 120

Para cada minuto $m$, sejam $o_m,c_m,v_m$ sua abertura, fechamento e volume. A polaridade do delta é recursiva, com semente positiva:

```math
\epsilon_m=\begin{cases}
+1,&c_m\gt o_m,\\
-1,&c_m\lt o_m,\\
+1,&c_m=o_m\ \text{e}\ c_m\gt c_{m-1},\\
-1,&c_m=o_m\ \text{e}\ c_m\lt c_{m-1},\\
\epsilon_{m-1},&c_m=o_m=c_{m-1}.
\end{cases}
```

No primeiro doji sem fechamento anterior, mantém-se a semente. Essa classificação continua entre horas e dias; apenas o acumulador do CVD reinicia diariamente. Para Up/Down, a regra é diferente:

```math
\eta_m=\begin{cases}
+1,&c_m\gt o_m\ \text{ou}\ (c_m=o_m\ \text{e}\ c_m\geq c_{m-1}),\\
-1,&\text{caso contrário}.
\end{cases}
```

Um primeiro doji sem fechamento anterior é classificado como alta. Para os $60$ minutos da hora $t$:

```math
Up_t=\sum_{m\in t}v_m\mathbf{1}[\eta_m=+1],\qquad
Down_t=\sum_{m\in t}v_m\mathbf{1}[\eta_m=-1],\qquad Up_t+Down_t=V_t.
```

O gráfico desenha Down com sinal negativo apenas para separar as barras. Defina o percurso do delta, na ordem temporal dos minutos, por:

```math
D_{t,0}=0,\qquad D_{t,k}=\sum_{m=1}^{k}\epsilon_m v_m,\quad k=1,\ldots,60.
```

Os OHLC do delta horário são:

```math
O_t^\Delta=0,\quad H_t^\Delta=\max_{0\leq k\leq60}D_{t,k},\quad
L_t^\Delta=\min_{0\leq k\leq60}D_{t,k},\quad C_t^\Delta=D_{t,60}.
```

Se $A_t$ é o CVD acumulado antes da hora, reiniciado em zero no primeiro bloco disponível de cada dia UTC:

```math
(O_t^{CVD},H_t^{CVD},L_t^{CVD},C_t^{CVD})
=(A_t,A_t+H_t^\Delta,A_t+L_t^\Delta,A_t+C_t^\Delta).
```

Na hora seguinte do mesmo dia, $A_{t+1}=C_t^{CVD}$. O cálculo exige $60$ minutos consecutivos e confere o volume contra o candle horário com tolerância absoluta de $10^{-4}$ BTC. Horas sem cobertura ficam ausentes. A divisão Up/Down e o delta podem discordar por causa das duas regras de doji; em geral não se deve substituir $C_t^\Delta$ por $Up_t-Down_t$. Nenhum desses cálculos identifica agressores por negócio.

## Dados externos, estatísticas e agregações temporais

### Amplitude de cinco pares — 003, 004 e 035

Para o universo $\mathcal U=\{BTCUSDT,ETHUSDT,BNBUSDT,SOLUSDT,XRPUSDT\}$, sejam $C_{a,t}$ o fechamento e $W_{a,t}$ o volume financeiro em USDT de cada par:

```math
A_t=\sum_{a\in\mathcal U}\mathbf{1}[C_{a,t}\gt C_{a,t-1}],\qquad
D_t=\sum_{a\in\mathcal U}\mathbf{1}[C_{a,t}\lt C_{a,t-1}],
```

```math
AD_t^{\mathrm{linha}}=\sum_{j=1}^{t}(A_j-D_j),\qquad
AD_t^{\text{razão}}=\frac{A_t}{D_t},
```

```math
CVI_t=\sum_{j=1}^{t}\left(
\sum_{a\in\mathcal U}W_{a,j}\mathbf{1}[C_{a,j}\gt C_{a,j-1}]
-\sum_{a\in\mathcal U}W_{a,j}\mathbf{1}[C_{a,j}\lt C_{a,j-1}]
\right).
```

A primeira comparação é ausente; as linhas cumulativas começam em zero. Ativos estáveis não entram em alta nem baixa. Se $D_t=0$, a razão fica ausente. Não se somam volumes-base de moedas distintas.

### Correlação, RCI, Trend Strength e performance — 033, 076, 086, 088 e 111

Para duas séries alinhadas numa janela de $p$ valores, a correlação de Pearson é:

```math
\rho_p(x,y)=\frac{\sum_i(x_i-\bar x)(y_i-\bar y)}
{\sqrt{\sum_i(x_i-\bar x)^2\sum_i(y_i-\bar y)^2}}.
```

A ficha 033 usa $p=30$ e retornos percentuais horários de BTC e ETH. Variância nula torna a correlação indefinida. RCI é Pearson entre postos dos preços e ordem temporal, com postos médios nos empates:

```math
RCI_{p,t}=100\rho_p\left(\mathrm{rank}(C_{t-p+1:t}),\ (0,\ldots,p-1)\right).
```

A ficha 086 usa $p=14$ e a ribbon 088 usa $9$, $26$ e $52$. A fórmula simplificada de Spearman baseada em diferenças de postos sem correção não deve substituir esta definição quando houver empates.

```math
TrendStrength_t=\rho_{20}(C,\text{índice temporal}),\qquad
Performance_t=100\left(\frac{C_t}{C_0}-1\right).
```

Trend Strength não é o TSI de dupla suavização. Performance é a variação do ativo desde a âncora, sem posições ou custos de uma estratégia.

### Sazonalidade — 101

Para cada mês UTC completo e sem horas ausentes:

```math
r_{y,m}=100\left(\frac{C_{\text{última hora},y,m}}{O_{\mathrm{primeira\ hora},y,m}}-1\right).
```

Se $N_m$ é a quantidade de meses válidos de mesmo número no calendário:

```math
\bar r_m=\frac{1}{N_m}\sum_y r_{y,m},\qquad
s_m=\sqrt{\frac{1}{N_m-1}\sum_y(r_{y,m}-\bar r_m)^2},\quad N_m\gt 1.
```

Exigem-se $24\times\mathrm{diasNoMes}(y,m)$ barras consecutivas e início à meia-noite do primeiro dia. Mês atual, agosto de 2017 parcial e meses com lacunas são excluídos. Com uma só observação, o desvio amostral é ausente. As contagens e amostras são preservadas; a média não é uma previsão.

### Lua, Open Interest e Price Target — 063, 074 e 083

A fração iluminada $f_t$ e o ângulo eclíptico de fase vêm de efemérides geocêntricas Astronomy Engine 2.1.19, no horário UTC da abertura real do candle:

```math
I_t=100f_t,\qquad
\theta_{\mathrm{nova}}=0^\circ,\quad\theta_{\mathrm{crescente}}=90^\circ,\quad
\theta_{\mathrm{cheia}}=180^\circ,\quad\theta_{\mathrm{minguante}}=270^\circ.
```

O percentual iluminado é o fornecido pela biblioteca, não uma onda periódica estimada a partir dos candles. O ângulo de fase não deve ser confundido com o ângulo de iluminação.

Para Open Interest, seja $\mathcal O_t$ o conjunto de observações de futuros realmente obtidas dentro da hora $t$:

```math
u_t^\star=\max_{u\in\mathcal O_t}u,\qquad
OI_t=OI(u_t^\star).
```

Se não houver observação na hora, $OI_t$ fica ausente; não se faz interpolação nem preenchimento para a frente. O dado pertence ao BTCUSDT perpétuo USD-M, com quantidade na unidade original de `sum_open_interest` e valor nocional USDT separado. Não se calcula OI Spot a partir de candles.

Price Target depende de consenso externo de analistas, com publicação e horizonte. A fonte não está disponível nesta edição: não há alvo numérico calculado e não se substitui esse consenso por uma fórmula de preço.

### TWAP, pivôs diários e projeção — 078, 097 e 109

Se $\mathcal D_t$ contém as barras do dia UTC atual já observadas até $t$:

```math
TWAP_t=\frac{1}{\#\mathcal D_t}\sum_{j\in\mathcal D_t}OHLC4_j.
```

Para o dia anterior completo, com máxima $H_{d-1}$, mínima $L_{d-1}$ e fechamento $C_{d-1}$:

```math
P_d=\frac{H_{d-1}+L_{d-1}+C_{d-1}}{3},\qquad
R1_d=2P_d-L_{d-1},\qquad S1_d=2P_d-H_{d-1}.
```

A projeção em formação usa somente dados do dia atual já conhecidos:

```math
\widetilde P_t=\frac{\max_{j\in\mathcal D_t}H_j+\min_{j\in\mathcal D_t}L_j+C_t}{3}.
```

Ela pode mudar durante o dia e não é o pivô definitivo de um dia futuro.

## Pivôs, geometria e eventos

### Pivôs, fractais, gaps e apresentações OHLC — 021, 046, 066, 077, 110 e 125

Um pivô de máxima no índice $j$, com $a$ barras à esquerda e $b$ à direita, só fica disponível em $j+b$:

```math
H_j=\max_{j-a\leq i\leq j+b}H_i\quad\Longrightarrow\quad
PH_{j+b}=H_j.
```

Para a mínima, substituem-se máxima e $H$ por mínima e $L$. Empates são aceitos. A ficha 077 usa $a=b=3$; a 125 usa $a=b=2$. Os arquivos separam `pivot_index` e `confirmation_index`.

```math
Gap_t^{\mathrm{alta}}:\ L_t\gt H_{t-1},\qquad
Gap_t^{\mathrm{baixa}}:\ H_t\lt L_{t-1}.
```

As zonas são $[H_{t-1},L_t]$ e $[H_t,L_{t-1}]$, respectivamente. Isso é falta de sobreposição de preços, não falta de dados.

A ficha 021 é uma representação de OHLC reais com pavios largos, não outra fórmula de Bollinger. A ficha 066 agrega dias UTC: primeira abertura, máxima das máximas, mínima das mínimas e último fechamento; o dia corrente é parcial. A ficha 110 marca recortes horários UTC $[07{:}00,15{:}00)$ e $[13{:}00,21{:}00)$, sem calendário oficial de bolsas.

### Fibonacci, pitchfork e trendline — 011, 012, 014 e 015

Sejam $A=(i_A,P_A)$, $B=(i_B,P_B)$ e $C=(i_C,P_C)$ as últimas três âncoras alternadas de pivôs 3/3 confirmados, selecionadas para o exemplo:

```math
Ext_r=P_C+r(P_B-P_A),\quad r\in\{1,1{,}272,1{,}618\},
```

```math
Ret_r=P_C-r(P_C-P_B),\quad r\in\{0{,}382,0{,}5,0{,}618\}.
```

No pitchfork, o ponto médio de BC e a inclinação comum são:

```math
M=\left(\frac{i_B+i_C}{2},\frac{P_B+P_C}{2}\right),\qquad
\beta=\frac{M_y-P_A}{M_x-i_A},\qquad
L_t^{(Q)}=P_Q+\beta(t-i_Q),\quad Q\in\{A,B,C\}.
```

As três linhas e os níveis de Fibonacci começam após confirmar C. A trendline usa os dois últimos fundos confirmados $A,B$:

```math
L_t=P_A+\frac{P_B-P_A}{i_B-i_A}(t-i_A),
```

com desenho a partir da confirmação de B. Seleção de âncoras e filtros são independentes dos built-ins; não se usam os níveis antes de sua disponibilidade.

### Perfil aproximado e área de valor — 013

No dia UTC anterior completo, cada candle de um minuto atribui todo seu volume ao seu preço típico. Com $24$ faixas uniformes de bordas $e_0,\ldots,e_{24}$:

```math
e_k=L_d+\frac{k}{24}(H_d-L_d),\qquad
v_k=\sum_{m\in d}v_m\mathbf{1}[TP_m\in\mathcal B_k].
```

As faixas são fechadas à esquerda e abertas à direita, exceto a última, que inclui o extremo superior. O POC usa a primeira faixa de maior volume em caso de empate:

```math
k^\star=\mathrm*{arg\,max}_k v_k,\qquad
POC=\frac{e_{k^\star}+e_{k^\star+1}}{2}.
```

A área começa no POC e expande uma faixa contígua por vez, escolhendo o lado de maior volume adjacente; empate favorece a esquerda. Para limites finais $a,b$:

```math
\sum_{k=a}^{b}v_k\geq0{,}70\sum_{k=0}^{23}v_k,\qquad VAL=e_a,\qquad VAH=e_{b+1}.
```

São referências aproximadas baseadas em candles, não distribuição dos negócios por preço.

### Pivôs não tocados, divergências e reversal — 093, 094, 095, 096 e 098

As fichas 093 e 095 usam blocos UTC de $8$ e $24$ horas, respectivamente. Calculam $P=($H+L+C$)/3$ do bloco anterior completo e só confirmam ausência de toque ao fim do bloco seguinte completo:

```math
\nexists\,t\ \text{no bloco observado tal que}\ L_t\leq P\leq H_t.
```

A ficha 093 também desenha o pivô do bloco anterior. Nas divergências, $q\lt j$ são dois pivôs consecutivos do mesmo tipo, com $5\leq j-q\leq60$, ambos detectados por janelas 5/5:

```math
\mathrm{Bearish}:\ H_j\gt H_q\ \land\ Osc_j\lt Osc_q,\qquad
\mathrm{Bullish}:\ L_j\lt L_q\ \land\ Osc_j\gt Osc_q.
```

A ficha 098 usa RSI14. A Knoxville 094 usa Momentum20 e exige adicionalmente $\max_{q\leq i\leq j}RSI_{21,i}\geq70$ na divergência de baixa ou $\min_{q\leq i\leq j}RSI_{21,i}\leq30$ na de alta. O evento só fica disponível em $j+5$.

Na adaptação Reversal 096:

```math
Alta_t=\mathrm{crossUp}_t(MACD,0)\land\%K_t\lt 20,\qquad
Baixa_t=\mathrm{crossDown}_t(MACD,0)\land\%K_t\gt 80.
```

Usa MACD12/26 e estocástico 14/3, sem cruzamento MACD/sinal e sem obrigação de ocorrer evento na janela.

### Zigzag — 126

O detector parte de pivôs 3/3 confirmados. Um pivô do mesmo lado substitui o anterior apenas se for mais extremo. Um pivô oposto é aceito quando:

```math
\left\lvert\frac{P_{\mathrm{novo}}}{P_{\text{último}}}-1\right\rvert\geq0{,}02.
```

A linha une os extremos selecionados e é retrospectiva; sua última perna pode mudar. A confirmação dos extremos permanece registrada separadamente.

## Referências móveis de proteção e rating

### Chande Kroll e Chandelier — 026 e 028

```math
CK_t^{\mathrm{long}}=\max_{0\leq i\lt 9}(HH_{10,t-i}-ATR_{10,t-i}),\qquad
CK_t^{\mathrm{short}}=\min_{0\leq i\lt 9}(LL_{10,t-i}+ATR_{10,t-i}),
```

```math
Chandelier_t^{\mathrm{long}}=HH_{22,t}-3ATR_{22,t},\qquad
Chandelier_t^{\mathrm{short}}=LL_{22,t}+3ATR_{22,t}.
```

São níveis brutos de acompanhamento. Não incorporam posição, tamanho de ordem ou preenchimento.

### Parabolic SAR — 100

A semente é comprada: $SAR_0=L_0$, $EP_0=H_0$ e $a_0=0{,}02$. O candidato é:

```math
\widetilde{SAR}_t=SAR_{t-1}+a_{t-1}(EP_{t-1}-SAR_{t-1}).
```

Se o estado anterior é comprado, limita-se o candidato pelo mínimo de $L_{t-1}$ e $L_{\max(0,t-2)}$; se vendido, pelo máximo de $H_{t-1}$ e $H_{\max(0,t-2)}$. Seja $q_t$ o candidato limitado. Há reversão se $L_t\lt q_t$ no comprado ou $H_t\gt q_t$ no vendido. Na reversão, $SAR_t=EP_{t-1}$, redefine-se EP para o extremo atual do novo lado e $a_t=0{,}02$.

Sem reversão, $SAR_t=q_t$. Um novo extremo favorável atualiza EP e $a_t=\min(0{,}20,a_{t-1}+0{,}02)$; sem novo extremo, ambos se mantêm.

### Supertrend — 107

As bandas básicas usam $ATR10$ e multiplicador $3$:

```math
U_t^0=HL2_t+3ATR_{10,t},\qquad L_t^0=HL2_t-3ATR_{10,t}.
```

Na primeira ATR válida, $t=9$, as bandas finais recebem as básicas e o estado é vendedor, $z_9=-1$. Depois:

```math
U_t=\begin{cases}\min(U_t^0,U_{t-1}),&C_{t-1}\leq U_{t-1},\\U_t^0,&C_{t-1}\gt U_{t-1},\end{cases}
```

```math
D_t=\begin{cases}\max(L_t^0,D_{t-1}),&C_{t-1}\geq D_{t-1},\\L_t^0,&C_{t-1}\lt D_{t-1},\end{cases}
```

```math
z_t=\begin{cases}+1,&z_{t-1}=-1\ \text{e}\ C_t\gt U_t,\\-1,&z_{t-1}=+1\ \text{e}\ C_t\lt D_t,\\z_{t-1},&\text{caso contrário},\end{cases}
\qquad ST_t=\begin{cases}D_t,&z_t=+1,\\U_t,&z_t=-1.\end{cases}
```

Aqui $D_t$ é a banda inferior final, distinta da mínima do candle. A linha fica ausente antes da primeira ATR válida; o estado auxiliar interno anterior a ela não constitui sinal utilizável.

### Volatility Stop — 118

Usa-se $a_t=2ATR_{20,t}$. Em $t=19$, o estado começa comprado, os extremos de fechamento são $M_{19}=m_{19}=C_{19}$ e $S_{19}=C_{19}-a_{19}$. Atualizam-se $M_t=\max(M_{t-1},C_t)$ e $m_t=\min(m_{t-1},C_t)$:

```math
q_t=\begin{cases}\max(S_{t-1},M_t-a_t),&\text{estado anterior comprado},\\\min(S_{t-1},m_t+a_t),&\text{estado anterior vendido}.\end{cases}
```

O novo estado é comprado se $C_t\geq q_t$. Se não mudar, $S_t=q_t$; se mudar, reinicializam-se os dois extremos em $C_t$ e o stop fica $C_t-a_t$ no comprado ou $C_t+a_t$ no vendido. É uma recorrência de estado, não uma simples banda.

### Technical Ratings, opção MAs — 108

**Escopo do exemplo histórico:** as fórmulas e os anexos correspondem a `TECHNICAL_RATINGS_MA@1`, agora alias de `TECHNICAL_RATINGS@3` com `group="mas"`, `ma_rules="unshifted_cloud"`, política MAs-only e saídas originais. `TV_TECHNICAL_RATINGS@1` mantém esse alias. A estratégia `TV_TECHNICAL_RATINGS@2` usa `TECHNICAL_RATINGS@3` com `ma_rules="confirmed_cloud"` e o grupo da execução; o antigo `TECHNICAL_RATINGS@2` é alias desse modo. `TECHNICAL_RATINGS_MTF@1` continua como estudo separado. Consulte a [ficha 108](relatorio_127_indicadores_tradingview.md#indicador-108). Escolher apenas `group="mas"` não substitui a escolha das regras de médias e da política histórica. Nenhum anexo foi recalculado.

Para cada média $m_{k,t}$, o voto é $v_{k,t}=\mathrm{sgn}(C_t-m_{k,t})$. São $14$ médias: SMA/EMA nos períodos $10$, $20$, $30$, $50$, $100$ e $200$, HMA9 e VWMA20. O voto Ichimoku usa linhas calculadas sem deslocamento:

```math
v_{I,t}=\begin{cases}+1,&C_t\gt T_t\gt K_t\gt S_{A,t}\gt S_{B,t},\\-1,&C_t\lt T_t\lt K_t\lt S_{A,t}\lt S_{B,t},\\0,&\text{caso contrário, com linhas válidas},\end{cases}
```

```math
Rating_t^{\mathrm{MAs}}=\frac{\sum_{k=1}^{14}v_{k,t}+v_{I,t}}{15}.
```

O resultado exige os $15$ votos válidos; não se divide apenas pela quantidade disponível. A ficha marca os limiares $-0{,}5$, $-0{,}1$, $0{,}1$ e $0{,}5$. Não há grupo de $11$ osciladores nem rating All de $26$ componentes neste estudo.

## Cálculos numéricos dos exemplos

Os exemplos estão nas páginas abaixo para respeitar o limite de complexidade matemática por página do GitHub.

- [Exemplos numéricos das 127 fichas](exemplos_calculos.md)

## Ajustes desta edição histórica

**Volume de 24h:** usa a soma do quote asset volume em USDT (campo 7), em vez da aproximação por $TP\times V$ usada no PDF.

**ADR, pivôs diários e TWAP:** são agregados por dia UTC real. ADR usa apenas cinco dias anteriores completos. Pivôs tradicionais usam o dia anterior fechado. A projeção do pivô do dia seguinte usa somente máxima/mínima/fechamento observados até a barra atual. TWAP reinicia à meia-noite UTC.

**Correlação:** Pearson de retornos percentuais de uma hora de BTC e ETH, janela de 30 observações, alinhamento por timestamp. Não é correlação entre níveis brutos.

**Klinger:** a força de volume é calculada pela fórmula documentada, com direção por $H+L+C$ e acumulação de amplitude. As EMAs 34/55 e o sinal EMA13 usam essa força real. A implementação tem semente própria; não usa uma onda senoidal para criar sinais.

**Special K:** usa os mesmos 4.000 candles reais, com os períodos, suavizações e pesos listados na ficha. Não existe uma série artificial independente.

**Delta e CVD:** usam direção dos candles de 1m, não dados de negócios individuais. Doji é comparado ao fechamento anterior e, em igualdade, mantém a polaridade anterior; a semente da classificação é positiva. Delta tem abertura zero a cada hora; máximas e mínimas vêm do percurso acumulado dentro da hora. CVD reinicia diariamente às 00:00 UTC. São preservados os OHLC calculados, além do fechamento desenhado. Esse método estima pressão e não deve ser confundido com modo tick/agressor.

**Up/Down Volume:** também usa 1m, mas em doji com igualdade ao fechamento anterior considera alta, conforme a regra documentada desse indicador. As duas classificações de doji são mantidas separadas. A soma Up+Down é conferida contra o volume horário real.

**Technical Ratings:** escolhe o grupo suportado “MAs”, com 15 componentes: SMA/EMA de $10/20/30/50/100/200$, HMA9, VWMA20 e Ichimoku9/26/52. Votos $-1/0/+1$ são preservados em `details.component_votes`. O grupo de 11 osciladores e a pontuação All não foram calculados. Não se atribui o nome All à média parcial.

**Sazonalidade:** usa retornos de meses UTC completos e sem horas ausentes. Agosto de 2017 parcial, o mês atual e meses com lacunas são excluídos. As amostras e as contagens por mês ficam no JSON; não foi inserido um padrão sazonal artificial.

## Adaptações e retrospectividade

Fibonacci, pitchfork e trendlines usam pivôs reais, com seleção independente identificada. Os níveis começam após a confirmação da última âncora. Não replicam necessariamente a seleção e os filtros automáticos do TradingView.

Auto Key Levels usa um perfil aproximado do dia UTC anterior, construído com preços típicos de candles reais de 1m em 24 faixas, expansão contígua da área de 70% a partir do POC. Isso ainda não é distribuição real dos negócios por preço nem equivalência ao algoritmo nativo.

Chop Zone mostra uma adaptação de inclinação de EMA34 normalizada por ATR14, com limiares $\pm0{,}10$. Woodies mostra os componentes CCI, sem reproduzir todos os padrões. Stops brutos de Chande/Chandelier não representam uma ordem executada. SAR e Volatility Stop têm inicialização e estado próprios, descritos no código.

Pivôs e fractais têm preço do extremo e índice de confirmação separados. Divergências usam um detector independente de pivôs 5/5 e distância entre extremos de 5 a 60 barras; Knoxville acrescenta filtro RSI21 e Momentum20. Nenhum marcador antecipa conhecimento do extremo. Pode não haver sinal na janela recente.

Regressão em janela fixa, média da área visível, caixas diárias concluídas e Zigzag são visuais retrospectivos. A última perna do Zigzag pode mudar. As sessões horárias são recortes analíticos UTC, não calendário oficial de bolsas. Uma linha deslocada de Ichimoku/Alligator reposiciona um cálculo, não prevê um preço futuro.

## Complementos reais da revisão 2

As fichas 003, 004 e 035 agora usam o universo fixo BTCUSDT, ETHUSDT, BNBUSDT, SOLUSDT e XRPUSDT Spot, alinhado às mesmas 4.000 horas. É um estudo de amplitude desse conjunto, não de toda a Binance. A direção compara fechamento com o anterior de cada ativo. A primeira barra não possui comparação no conjunto e inicia as linhas cumulativas em zero.

Advance-decline line acumula contagem em alta menos contagem em baixa. A razão A/D divide essas contagens; se a contagem de baixas for zero, o valor é `null` por indefinição matemática, não substituído por uma razão arbitrária. CVI acumula volume financeiro USDT dos pares em alta menos o dos pares em baixa. Não soma volumes-base de moedas diferentes. As matrizes de preço e volume e as contagens foram preservadas em `calculos/amplitude-universo-5-pares.json`.

A ficha 063 usa efemérides geocêntricas calculadas por Astronomy Engine 2.1.19 nas datas UTC reais de abertura dos candles. Iluminação e ângulo da fase, além dos eventos de Lua nova, crescente, cheia e minguante, estão em `data/fases-lunares-efemerides.json`. Isso substitui o ciclo idealizado e não demonstra relação com preço ou lucro. A reprodução usa a biblioteca indicada em `requirements.txt`, sem depender de um calendário inventado.

A ficha 074 agora contém Open Interest real de BTCUSDT perpétuo USD-M, **como exemplo complementar de derivativos**. O painel superior continua mostrando BTCUSDT Spot somente como contexto. As métricas diárias e a API histórica de OI pertencem a futuros, nunca ao Spot. Para cada hora, usa-se a última observação realmente disponível dentro dela; o timestamp exato e o valor nocional USDT permanecem no JSON. Não há interpolação nem preenchimento para a frente. A quantidade mantém a unidade original do campo `sum_open_interest` da Binance.

As origens adicionais e seus SHA-256 estão em `fontes/origem_revisao.json`. Os ZIPs dos arquivos de origem, os JSONs dos três pares adicionais e o conjunto de métricas de futuros foram incluídos. Os auxiliares `adv`, `dec`, `av`, `dv` e `oi` na base intermediária passam a representar esses dados reais complementares.

Technical Ratings usa a opção **MAs**, uma das configurações documentadas do indicador, com 15 componentes efetivamente calculados. O nome da figura foi ajustado para refletir essa seleção; não é apresentado como a opção All de 26 componentes.

## Única fonte ainda indisponível

A ficha 083 (Price Target) depende de previsões de analistas — mínimo, média, máximo, data de publicação e horizonte. Nenhuma série verificada desse consenso foi obtida para o exemplo BTCUSDT. Essa ficha preserva a explicação e o gráfico original, mas não inventa alvos nem os substitui por Fibonacci ou por máximas de candles. O painel vazio foi substituído por um quadro informativo específico.

## Reprodução offline

Execute a partir da pasta `relatorio_127_indicadores_tradingview`, com Python 3.11+ e as dependências em `requirements.txt`:

```bash
python3 -m pip install -r requirements.txt
python3 scripts/validar_pacote.py
python3 scripts/validar_revisao.py
python3 scripts/testar_calculos.py
python3 scripts/gerar_pacote.py
```

A geração não exige consultar APIs: todos os dados necessários estão no pacote. Ela regenera Markdown, gráficos, JSONs e CSVs. O manifesto e `SHA256SUMS` descrevem a edição entregue. Nesta revisão documental, atualiza-se somente o hash deste arquivo em `SHA256SUMS`; os dados e resultados permanecem preservados. Alterações intencionais nos arquivos relacionados exigem atualizar suas entradas. Conversões de finais de linha entre LF e CRLF também mudam o hash, mesmo sem modificar os valores de um CSV.

Os scripts de validação conferem estrutura, links, datas, OHLCV, SHA-256 das origens, cálculos selecionados, vínculo entre figuras e séries e tempos de confirmação. Os testes verificam invariância a barras futuras para cálculos causais. Isso não é certificação de equivalência com o TradingView.
