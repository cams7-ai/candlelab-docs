# Metodologia e cálculos detalhados — Markdown + LaTeX

Este anexo explica os arquivos numéricos. Os gráficos são exemplos escolhidos retrospectivamente; as operações não foram filtradas antes da contabilização.

As expressões matemáticas usam LaTeX: `$...$` para fórmulas em linha e blocos cercados por três crases com o identificador `math` para equações destacadas. No GitHub, abra a aba **Preview** do arquivo para visualizar as fórmulas. Outros leitores Markdown precisam oferecer suporte a matemática. As fórmulas abaixo descrevem a implementação local em [gerar_relatorio.py](scripts/gerar_relatorio.py); não implicam igualdade numérica com os indicadores nativos do TradingView. Esta revisão documental não recalcula os resultados dos anexos.

## Organização

| Arquivo | Conteúdo |
|---|---|
| `data/BTCUSDT-1h-historico-klines.json.gz` | Todos os candles efetivamente obtidos, no formato Binance de 12 campos; preços e volumes preservados como strings, tempos convertidos para milissegundos |
| `data/origem_dados.json` | Período, lacunas, URLs, horários de coleta e SHA-256 dos arquivos de origem |
| `calculos/indicadores_completos.json.gz` | Todas as séries intermediárias: variações, TR, ATR, RSI, bandas, médias, pivôs confirmados, SAR, Supertrend e votos dos 15 componentes do rating de médias |
| `calculos/NN-…-parametros.json` | Parâmetros específicos e referência aos comuns |
| `calculos/NN-…-completo.json.gz` | Sinais, níveis de ordens, eventos de execução/cancelamento, todas as operações, patrimônio por candle e ambiguidades |
| `calculos/NN-…-operacoes.csv` | Operações ganhadoras e perdedoras; saídas forçadas identificadas |
| `calculos/NN-…-patrimonio.csv.gz` | Caixa, BTC, patrimônio, trailing e estado de aquecimento por candle |
| `data/NN-…-exemplo.json` | Operação escolhida, janela, parâmetros e séries exatas usadas no gráfico |
| `data/NN-…-klines.json` | Candles do exemplo; array puro importável como klines Binance |

Os índices são inteiros começando em zero, compartilhados entre as séries e o histórico completo. Nos exemplos, `global_bar_indices` traduz o índice local para o global. Campos ausentes no aquecimento são `null`, nunca zero inventado. Em `equity`, a ordem das colunas está em `equity_columns`. As listas `buy_condition_indices` e `sell_condition_indices` contêm condições calculadas no fechamento; não significam ordens preenchidas. Stops registrados no índice $t$ são níveis calculados no fechamento $t$, válidos a partir de $t+1$. Níveis não acionados expiram e podem ser renovados; no pivô, a ativação é controlada por nível. Uma saída Spot por sinal de short usa a quantidade já comprada.

O log registra ordens relevantes para a posição, inclusive rejeições/expirações/entradas ignoradas. Um sinal de venda sem BTC não produz uma venda a descoberto; sua condição continua preservada nos índices. Durante o aquecimento não se criam ordens. Uma compra Greedy adicional pode vir da regra dinâmica de candle verde com posição aberta; ela fica no log mesmo que não conste nos índices estáticos de gaps.

## Notação e convenções

Para cada trecho sem lacunas, o índice local começa em $t=0$. Os indicadores são reinicializados em cada trecho; os índices dos anexos completos permanecem globais. Não se preenchem lacunas com preços artificiais.

| Símbolo | Significado e unidade |
|---|---|
| $O_t,H_t,L_t,C_t$ | Abertura, máxima, mínima e fechamento do candle $t$, em USDT/BTC |
| $V_t$ | Volume do candle, em BTC |
| $x_t$ | Observação de uma série genérica |
| $p$ | Período inteiro positivo, em candles |
| $B_t,Q_t,K_t$ | Caixa em USDT, quantidade em BTC e custo acumulado da posição em USDT |
| $E_t$ | Patrimônio marcado ao fechamento, em USDT |
| $f,s$ | Taxa por lado e slippage adverso por lado, em fração decimal |
| $\delta_P,\delta_Q$ | Tick de preço e passo de quantidade assumidos |
| $\mathbf{1}[A]$ | Indicador lógico: vale $1$ quando a condição $A$ é verdadeira e $0$ caso contrário |

As janelas incluem o candle atual, salvo indicação explícita. Para extremos móveis:

```math
HH_{p,t}=\max_{0\leq i<p}H_{t-i},
\qquad
LL_{p,t}=\min_{0\leq i<p}L_{t-i}.
```

Uma janela que exige $p$ observações só produz valor quando todas estão disponíveis. Valores indefinidos são exportados como `null`. Divisões por zero também produzem ausência de valor, exceto nos casos especiais do RSI descritos abaixo. Nenhuma regra usa barra futura; um pivô só fica disponível após sua confirmação.

## Fórmulas e inicialização

### Médias móveis

A média simples exige $p$ valores válidos:

```math
\operatorname{SMA}_{p,t}(x)=\frac{1}{p}\sum_{i=0}^{p-1}x_{t-i}.
```

A média exponencial usa a primeira observação válida como semente. Se $t_0$ é seu índice:

```math
\alpha_p=\frac{2}{p+1},\qquad
\operatorname{EMA}_{p,t_0}(x)=x_{t_0},
```

```math
\operatorname{EMA}_{p,t}(x)
=\alpha_p x_t+(1-\alpha_p)\operatorname{EMA}_{p,t-1}(x),
\qquad t>t_0.
```

Essa inicialização não usa uma SMA como semente. A suavização de Wilder, ou RMA, usa a primeira janela completa de $p$ observações válidas, terminada em $t_\star$:

```math
\operatorname{RMA}_{p,t_\star}(x)
=\frac{1}{p}\sum_{i=0}^{p-1}x_{t_\star-i},
```

```math
\operatorname{RMA}_{p,t}(x)
=\frac{(p-1)\operatorname{RMA}_{p,t-1}(x)+x_t}{p},
\qquad t>t_\star.
```

Na implementação, uma observação indefinida após a semente propaga a ausência na recorrência da RMA; não há reinicialização automática dentro do mesmo trecho.

A média ponderada atribui peso $p$ ao valor mais recente e peso $1$ ao mais antigo:

```math
\operatorname{WMA}_{p,t}(x)
=\frac{\sum_{i=0}^{p-1}(p-i)x_{t-i}}{p(p+1)/2}.
```

A Hull de período $9$ e a média ponderada por volume de período $20$ são:

```math
y_t=2\operatorname{WMA}_{4,t}(C)-\operatorname{WMA}_{9,t}(C),
\qquad
\operatorname{HMA}_{9,t}=\operatorname{WMA}_{3,t}(y),
```

```math
\operatorname{VWMA}_{20,t}
=\frac{\operatorname{SMA}_{20,t}(CV)}{\operatorname{SMA}_{20,t}(V)}
=\frac{\sum_{i=0}^{19}C_{t-i}V_{t-i}}{\sum_{i=0}^{19}V_{t-i}}.
```

Na HMA, a metade do período é arredondada para baixo: $\lfloor9/2\rfloor=4$, e o período externo é $\sqrt{9}=3$. A VWMA fica indefinida se o volume total da janela for zero.

### True Range, ATR e bandas de volatilidade

```math
TR_t=
\begin{cases}
H_t-L_t, & t=0,\\
\max\left(H_t-L_t,\lvert H_t-C_{t-1}\rvert,\lvert L_t-C_{t-1}\rvert\right), & t>0,
\end{cases}
```

```math
\operatorname{ATR}_{p,t}=\operatorname{RMA}_{p,t}(TR),
\qquad p\in\{10,14\}.
```

As bandas de Bollinger usam desvio-padrão populacional (`ddof=0`):

```math
\mu_t=\operatorname{SMA}_{20,t}(C),\qquad
\sigma_t=\sqrt{\frac{1}{20}\sum_{i=0}^{19}(C_{t-i}-\mu_t)^2},
```

```math
BB_t^{+}=\mu_t+2\sigma_t,\qquad BB_t^{-}=\mu_t-2\sigma_t.
```

O canal de Keltner desta edição usa EMA e ATR de Wilder:

```math
KC_t^{\pm}=\operatorname{EMA}_{20,t}(C)\pm1{,}5\operatorname{ATR}_{10,t}.
```

A estratégia Volatility Expansion Close usa a média simples do True Range, distinta do ATR de Wilder:

```math
v_t=0{,}75\operatorname{SMA}_{5,t}(TR),\qquad
VE_t^{+}=C_t+v_t,\qquad VE_t^{-}=C_t-v_t.
```

### RSI, MACD, momentum e estocástico

Para $t>0$, definem-se a variação, o ganho e a perda suavizados:

```math
\Delta C_t=C_t-C_{t-1},\qquad
G_t=\operatorname{RMA}_{14,t}\!\left(\max(\Delta C,0)\right),\qquad
D_t=\operatorname{RMA}_{14,t}\!\left(\max(-\Delta C,0)\right).
```

A variação em $t=0$ é indefinida; a semente usa as primeiras $14$ variações válidas.

```math
RSI_{14,t}=
\begin{cases}
50, & G_t=0\ \text{e}\ D_t=0,\\
100, & G_t>0\ \text{e}\ D_t=0,\\
100-\dfrac{100}{1+G_t/D_t}, & D_t>0.
\end{cases}
```

Se as médias ainda não forem válidas, o RSI permanece indefinido.

```math
MACD_t=\operatorname{EMA}_{12,t}(C)-\operatorname{EMA}_{26,t}(C),
```

```math
\operatorname{Sinal}_t=\operatorname{EMA}_{9,t}(MACD),\qquad
\operatorname{Hist}_t=MACD_t-\operatorname{Sinal}_t.
```

O momentum de $12$ barras e sua aceleração de uma barra são diferenças de preços, não retornos percentuais:

```math
M_t=C_t-C_{t-12},\qquad A_t=M_t-M_{t-1}.
```

No estocástico:

```math
R_t^{\mathrm{est}}=100\frac{C_t-LL_{14,t}}{HH_{14,t}-LL_{14,t}},\qquad
\%K_t=\operatorname{SMA}_{3,t}(R^{\mathrm{est}}),\qquad
\%D_t=\operatorname{SMA}_{3,t}(\%K).
```

Amplitude nula, $HH_{14,t}=LL_{14,t}$, produz ausência de valor, que afeta as janelas seguintes de suavização.

### DMI, ADX e caixa da adaptação ADX Breakout

Para $t>0$:

```math
u_t=H_t-H_{t-1},\qquad d_t=L_{t-1}-L_t,
```

```math
DM_t^{+}=\begin{cases}u_t,&u_t>d_t\ \text{e}\ u_t>0,\\0,&\text{caso contrário},\end{cases}
\qquad
DM_t^{-}=\begin{cases}d_t,&d_t>u_t\ \text{e}\ d_t>0,\\0,&\text{caso contrário}.\end{cases}
```

No primeiro candle do trecho, $DM_0^{+}=DM_0^{-}=0$. Empates entre os deslocamentos geram zero nos dois lados.

```math
DI_t^{\pm}=100\frac{\operatorname{RMA}_{14,t}(DM^{\pm})}{\operatorname{ATR}_{14,t}},
```

```math
DX_t=100\frac{\lvert DI_t^{+}-DI_t^{-}\rvert}{DI_t^{+}+DI_t^{-}},\qquad
ADX_{14,t}=\operatorname{RMA}_{14,t}(DX).
```

Na adaptação local, seja $n_t$ a contagem consecutiva de barras com $ADX_{14,t}<25$; um valor indefinido também zera essa contagem. A caixa usada para comparar o fechamento atual foi definida até a barra anterior:

```math
n_t=\begin{cases}n_{t-1}+1,&ADX_{14,t}<25,\\0,&\text{caso contrário},\end{cases}
```

```math
(U_{t+1}^{\mathrm{ADX}},L_{t+1}^{\mathrm{ADX}})=
\begin{cases}
(HH_{20,t},LL_{20,t}),&n_t\geq20,\\
(U_t^{\mathrm{ADX}},L_t^{\mathrm{ADX}}),&n_t<20.
\end{cases}
```

A caixa começa indefinida e permanece congelada quando a condição deixa de ser atendida. Esta regra é uma adaptação explícita, sem reivindicação de equivalência ao indicador nativo.

### Pivôs confirmados e contagens de fechamentos

Um pivô de máxima na barra $j$ só é conhecido em $t=j+2$:

```math
PH_{j+2}=\begin{cases}H_j,&H_j=\max_{j-4\leq i\leq j+2}H_i,\\\text{indefinido},&\text{caso contrário},\end{cases}
```

```math
PL_{j+2}=\begin{cases}L_j,&L_j=\min_{j-4\leq i\leq j+2}L_i,\\\text{indefinido},&\text{caso contrário}.\end{cases}
```

São necessárias sete barras, com $j\geq4$. Empates são aceitos. O preço é guardado na barra de confirmação, nunca retroativamente. Se $\widehat{PH}_t$ e $\widehat{PL}_t$ são os últimos pivôs confirmados disponíveis:

```math
P_t^{\mathrm{compra}}=\widehat{PH}_t+\delta_P,\qquad
P_t^{\mathrm{venda}}=\widehat{PL}_t-\delta_P.
```

A estratégia por níveis controla a ativação por nível; não cria uma nova entrada a cada barra apenas por repetir o mesmo nível.

As contagens de fechamentos consecutivos sobem ou zeram a cada barra:

```math
N_t^{+}=\begin{cases}N_{t-1}^{+}+1,&C_t>C_{t-1},\\0,&\text{caso contrário},\end{cases}
\qquad
N_t^{-}=\begin{cases}N_{t-1}^{-}+1,&C_t<C_{t-1},\\0,&\text{caso contrário}.\end{cases}
```

A semente é $N_0^{+}=N_0^{-}=0$; fechamentos iguais zeram ambas.

### Parabolic SAR

A implementação começa comprada, com $SAR_0=L_0$, extremo $EP_0=H_0$ e aceleração $a_0=0{,}02$. O candidato recursivo é:

```math
\widetilde{SAR}_t=SAR_{t-1}+a_{t-1}(EP_{t-1}-SAR_{t-1}).
```

No estado comprado, restringe-se o candidato pelas mínimas anteriores; no vendido, pelas máximas:

```math
q_t=\begin{cases}
\min(\widetilde{SAR}_t,L_{t-1},L_{\max(0,t-2)}),&\text{estado anterior comprado},\\
\max(\widetilde{SAR}_t,H_{t-1},H_{\max(0,t-2)}),&\text{estado anterior vendido}.
\end{cases}
```

Há reversão para vendido se $L_t<q_t$ no estado comprado, e para comprado se $H_t>q_t$ no estado vendido. Na reversão, $SAR_t=EP_{t-1}$, a aceleração volta a $0{,}02$ e o novo extremo é $L_t$ ou $H_t$, conforme o novo estado. Sem reversão, $SAR_t=q_t$; um novo extremo favorável atualiza $EP_t$ e:

```math
a_t=\min(0{,}20,a_{t-1}+0{,}02).
```

Sem novo extremo, conservam-se extremo e aceleração. Os sinais da estratégia usam cruzamentos de fechamento contra SAR; não são preenchimentos retroativos no ponto intrabar de reversão.

### Supertrend

As bandas básicas são:

```math
HL2_t=\frac{H_t+L_t}{2},\qquad
U_t^{0}=HL2_t+3\operatorname{ATR}_{10,t},\qquad
L_t^{0}=HL2_t-3\operatorname{ATR}_{10,t}.
```

Na primeira ATR válida, $t_\star=9$, inicializam-se $U_{t_\star}^{\mathrm{ST}}=U_{t_\star}^{0}$, $L_{t_\star}^{\mathrm{ST}}=L_{t_\star}^{0}$ e estado vendedor $z_{t_\star}=-1$. Depois:

```math
U_t^{\mathrm{ST}}=\begin{cases}\min(U_t^{0},U_{t-1}^{\mathrm{ST}}),&C_{t-1}\leq U_{t-1}^{\mathrm{ST}},\\U_t^{0},&C_{t-1}>U_{t-1}^{\mathrm{ST}},\end{cases}
```

```math
L_t^{\mathrm{ST}}=\begin{cases}\max(L_t^{0},L_{t-1}^{\mathrm{ST}}),&C_{t-1}\geq L_{t-1}^{\mathrm{ST}},\\L_t^{0},&C_{t-1}<L_{t-1}^{\mathrm{ST}}.\end{cases}
```

As bandas finais $U^{\mathrm{ST}}$ e $L^{\mathrm{ST}}$ são distintas das máximas e mínimas dos candles.

```math
z_t=\begin{cases}
+1,&z_{t-1}=-1\ \text{e}\ C_t>U_t^{\mathrm{ST}},\\
-1,&z_{t-1}=+1\ \text{e}\ C_t<L_t^{\mathrm{ST}},\\
z_{t-1},&\text{caso contrário},
\end{cases}
\qquad
ST_t=\begin{cases}L_t^{\mathrm{ST}},&z_t=+1,\\U_t^{\mathrm{ST}},&z_t=-1.\end{cases}
```

A mudança de estado usa o fechamento e a banda final da própria barra.

### Technical Ratings: grupo de médias

O grupo desta edição contém $15$ componentes: SMA e EMA nos períodos $10$, $20$, $30$, $50$, $100$ e $200$, mais HMA9, VWMA20 e Ichimoku. Para cada uma das $14$ médias $m_{k,t}$:

```math
v_{k,t}=\begin{cases}+1,&C_t>m_{k,t},\\-1,&C_t<m_{k,t},\\0,&C_t=m_{k,t}.\end{cases}
```

Uma média indisponível gera voto indefinido. As linhas Ichimoku são calculadas sem deslocamento gráfico:

```math
T_t=\frac{HH_{9,t}+LL_{9,t}}{2},\qquad
B_t^{\mathrm{I}}=\frac{HH_{26,t}+LL_{26,t}}{2},
```

```math
S_{A,t}=\frac{T_t+B_t^{\mathrm{I}}}{2},\qquad
S_{B,t}=\frac{HH_{52,t}+LL_{52,t}}{2}.
```

O voto Ichimoku e a pontuação final são:

```math
v_{\mathrm{I},t}=\begin{cases}
+1,&C_t>T_t>B_t^{\mathrm{I}}>S_{A,t}>S_{B,t},\\
-1,&C_t<T_t<B_t^{\mathrm{I}}<S_{A,t}<S_{B,t},\\
0,&\text{caso contrário, com linhas válidas},
\end{cases}
```

```math
R_t^{\mathrm{MAs}}=\frac{1}{15}\left(\sum_{k=1}^{14}v_{k,t}+v_{\mathrm{I},t}\right).
```

O rating exige os $15$ votos válidos; não se calcula a média apenas dos disponíveis. O grupo permitido é “MAs”, sem osciladores. O [artigo oficial citado no estudo](https://www.tradingview.com/support/solutions/43000614331-technical-ratings/) contextualiza os grupos e limiares; as fórmulas acima especificam a edição local e sua inicialização.

## Condições das 23 estratégias

Cruzamentos são estritos no candle atual e incluem igualdade no anterior:

```math
\operatorname{crossUp}_t(a,b)=(a_t>b_t)\land(a_{t-1}\leq b_{t-1}),
```

```math
\operatorname{crossDown}_t(a,b)=(a_t<b_t)\land(a_{t-1}\geq b_{t-1}).
```

Permanecer acima ou abaixo não constitui um novo cruzamento. Na tabela, $\uparrow(a,b)$ e $\downarrow(a,b)$ abreviam essas duas funções. Todos os valores são do fechamento $t$, salvo o índice indicado. “Venda” significa saída da posição Spot existente; não abre short.

| ID | Condição de compra | Condição de venda ou nível de saída |
|---|---|---|
| 01 | $C_t>O_t\land O_t>C_{t-1}$ | $C_t<O_t\land O_t<C_{t-1}$; há também limite diário |
| 02–03 | $\uparrow(C,BB^{-})$ habilita stop em $BB_t^{-}$ | $\downarrow(C,BB^{+})$ habilita stop em $BB_t^{+}$ |
| 04 | Stop em $HH_{5,t}+\delta_P$ | Stop em $LL_{5,t}-\delta_P$ |
| 05 | $N_t^{+}\geq3$ | $N_t^{-}\geq3$ |
| 06 | $O_t>H_{t-1}$; com posição, também $C_t>O_t$ | $O_t<L_{t-1}$; proteção de TP/SL detalhada adiante |
| 07 | $H_t<H_{t-1}\land L_t>L_{t-1}\land C_t>O_t$ | Mesma condição de candle interno, com $C_t<O_t$ |
| 08 | $\uparrow(C,KC^{+})$ | $\downarrow(C,KC^{-})$ |
| 09 | $\uparrow(\operatorname{Hist},0)$ | $\downarrow(\operatorname{Hist},0)$ |
| 10 | $M_t>0\land A_t>0$, stop em $H_t+\delta_P$ | $M_t<0\land A_t<0$, stop em $L_t-\delta_P$ |
| 11 | $C_{t-i}>\operatorname{SMA}_{9,t-i}(C)$ para $i\in\{0,1,2\}$ | $C_{t-i}<\operatorname{SMA}_{9,t-i}(C)$ nos mesmos três candles |
| 12 | $H_t>H_{t-1}\land L_t<L_{t-1}\land C_t>O_t$ | Mesma condição de candle externo, com $C_t<O_t$ |
| 13 | $\uparrow(C,SAR)$ | $\downarrow(C,SAR)$ |
| 14 | Pivô de mínima confirmado em $t$ | Pivô de máxima confirmado em $t$ |
| 15 | Stop em $\widehat{PH}_t+\delta_P$ | Stop em $\widehat{PL}_t-\delta_P$ |
| 16 | Stop em $HH_{20,t}$ | Stop em $LL_{20,t}$ |
| 17 | $\uparrow(C,U^{\mathrm{ADX}})$ | $\downarrow(C,L^{\mathrm{ADX}})$ |
| 18 | $\uparrow(RSI_{14},30)$ | $\downarrow(RSI_{14},70)$ |
| 19 | $\uparrow(\%K,\%D)\land\%K_t<20$ | $\downarrow(\%K,\%D)\land\%K_t>80$ |
| 20 | $z_{t-1}=-1\land z_t=+1$ | $z_{t-1}=+1\land z_t=-1$ |
| 21 | $R_t^{\mathrm{MAs}}>0{,}5$ | $R_t^{\mathrm{MAs}}<-0{,}5$; há proteção por ATR |
| 22 | $\uparrow(\operatorname{SMA}_9,\operatorname{SMA}_{18})$ | $\downarrow(\operatorname{SMA}_9,\operatorname{SMA}_{18})$ |
| 23 | Stop em $VE_t^{+}$ | Stop em $VE_t^{-}$ |

As estratégias 02 e 03 compartilham essas regras na adaptação Spot local. Sinais verdadeiros não garantem preenchimento: aplicam-se posição existente, aquecimento, saldo, limites e ambiguidades. Não há pirâmide, exceto no Greedy (06).

### Execução temporal e preços de referência

Uma condição no fechamento $t$ só pode originar execução a partir de $t+1$. Ordens a mercado usam a próxima abertura como referência:

```math
P_{\mathrm{ref},t+1}^{\mathrm{mercado}}=O_{t+1}.
```

Para stop de compra em $b_t$ e stop de venda em $a_t$:

```math
H_{t+1}\geq b_t\ \Longrightarrow\ P_{\mathrm{ref}}^{\mathrm{compra}}=\max(O_{t+1},b_t),
```

```math
L_{t+1}\leq a_t\ \Longrightarrow\ P_{\mathrm{ref}}^{\mathrm{venda}}=\min(O_{t+1},a_t).
```

Essas expressões contemplam gaps de abertura; o preço efetivo ainda recebe o slippage. Níveis não acionados expiram e podem ser renovados, conforme a estratégia. Se os dois gatilhos opostos forem atingidos no mesmo candle, sem posição a compra é ignorada; com posição, considera-se apenas a saída.

Nas proteções, um gap abaixo do stop tem prioridade. Fora desse caso, uma saída a mercado já agendada precede a proteção intrabar. Se stop e alvo forem atingidos no mesmo candle sem saída anterior, prevalece o stop. Um novo stop pode ser aplicado adversamente na barra de entrada; um novo alvo favorável só vale a partir da próxima barra. Não há reentrada na barra em que uma posição foi encerrada. Essas são convenções do motor, não uma reconstrução da trajetória intrabar.

## Contabilidade

### Parâmetros e unidades

As hipóteses de custo são constantes e configuráveis no início de `scripts/gerar_relatorio.py`. Não representam a tabela de tarifas histórica nem sua conta Binance.

```math
f=0{,}001=0{,}10\%,\qquad s=0{,}0005=0{,}05\%,
```

```math
\delta_P=0{,}01\ \mathrm{USDT/BTC},\qquad
\delta_Q=0{,}00001\ \mathrm{BTC},\qquad
N_{\min}=5\ \mathrm{USDT}.
```

O caixa inicial é $B_0^{\mathrm{inicial}}=10\,000\ \mathrm{USDT}$. Quantidades são arredondadas para baixo pelo passo; preços efetivos e lançamentos usam `float64`, sem arredondamento contábil por lançamento. O tick serve para os níveis explicitados, não para arredondar todos os preços de execução.

### Compra, quantidade e acumulação de custo

Para uma compra, sejam $B^{-},Q^{-},K^{-}$ os saldos imediatamente anteriores ao preenchimento. O preço efetivo e o orçamento são:

```math
P_b=P_{\mathrm{ref},b}(1+s),\qquad
\mathcal{B}=\begin{cases}
0{,}95B^{-},&\text{compra normal},\\
\min(B^{-},0{,}10B_0^{\mathrm{inicial}}),&\text{Greedy}.
\end{cases}
```

A quantidade incorpora a reserva para a taxa antes de arredondar:

```math
q_b=\delta_Q\left\lfloor\frac{\mathcal{B}}{P_b(1+f)\delta_Q}\right\rfloor.
```

A ordem é rejeitada se $q_bP_b<N_{\min}$. Quando aceita:

```math
N_b=q_bP_b,\qquad F_b=fN_b,
```

```math
B^{+}=B^{-}-N_b-F_b,\qquad
Q^{+}=Q^{-}+q_b,\qquad
K^{+}=K^{-}+N_b+F_b.
```

O custo $K$ inclui todas as compras da posição e suas taxas. No Greedy, adições acumulam quantidade e custo até a saída integral; não são operações encerradas independentes.

### Venda, lucro e retorno da operação

A venda liquida toda a quantidade existente, $q_s=Q^{-}$:

```math
P_s=P_{\mathrm{ref},s}(1-s),\qquad
N_s=q_sP_s,\qquad F_s=fN_s,
```

```math
\operatorname{Receita}_{\mathrm{liq}}=N_s-F_s=q_sP_s(1-f),
```

```math
\Pi=\operatorname{Receita}_{\mathrm{liq}}-K^{-},\qquad
r_{\mathrm{op}}=100\frac{\Pi}{K^{-}}.
```

Após a saída:

```math
B^{+}=B^{-}+\operatorname{Receita}_{\mathrm{liq}},\qquad Q^{+}=0,\qquad K^{+}=0.
```

O campo `pnl_net_usdt` contém $\Pi$, em USDT, e `return_on_cost_pct` contém $r_{\mathrm{op}}$, em porcentagem.

### Custo de slippage e ponto de equilíbrio

O custo adverso implícito no preço é acumulado por preenchimento:

```math
S_{\mathrm{total}}=
\sum_{\mathrm{compras}}q_b(P_b-P_{\mathrm{ref},b})
+\sum_{\mathrm{vendas}}q_s(P_{\mathrm{ref},s}-P_s).
```

Esse total corresponde a `slippage_vs_reference_usdt`. Não deve ser subtraído novamente do lucro: já está incorporado aos preços. As taxas também já entram no custo e na receita líquida.

Como complemento analítico, numa operação com uma única compra e venda da mesma quantidade, sem adições:

```math
1+\frac{r_{\mathrm{op}}}{100}
=\frac{P_{\mathrm{ref},s}}{P_{\mathrm{ref},b}}
\frac{(1-s)(1-f)}{(1+s)(1+f)}.
```

Logo, o retorno bruto mínimo entre os preços de referência para cobrir esses custos é:

```math
r_{\mathrm{equil\acute{i}brio}}
=100\left[\frac{(1+s)(1+f)}{(1-s)(1-f)}-1\right]
\approx0{,}30045\%.
```

A expressão deriva das hipóteses fixas desta edição; não é uma nova métrica gravada nos anexos. O arredondamento da quantidade altera o capital aplicado, mas cancela nessa razão para a mesma quantidade comprada e vendida.

### Patrimônio, retorno da carteira e drawdown

Ao final de cada candle:

```math
E_t=B_t+Q_tC_t,\qquad
P_t^{\mathrm{pico}}=\max_{0\leq j\leq t}E_j,
```

```math
DD_t=100\left(\frac{E_t}{P_t^{\mathrm{pico}}}-1\right),\qquad
DD_{\max}^{\mathrm{arquivo}}=\min_t DD_t\leq0.
```

O campo `max_drawdown_pct` usa sinal negativo. Se for desejável expressar a magnitude positiva da perda máxima, ela é $-DD_{\max}^{\mathrm{arquivo}}$. A medição usa apenas fechamentos; quedas intrabar podem ter sido maiores.

O retorno líquido da carteira em todo o período é:

```math
R_{\mathrm{carteira}}=100\left(\frac{E_T}{B_0^{\mathrm{inicial}}}-1\right).
```

Não se somam os retornos percentuais das operações para obter esse retorno: os montantes aplicados variam e parte do caixa fica disponível. O patrimônio com posição aberta não desconta uma taxa hipotética de liquidação a cada candle. No final da amostra, a saída forçada usa $C_T$ como referência, inclui custos e substitui o patrimônio final por caixa efetivo.

Com todas as posições encerradas e sem depósitos ou retiradas, a identidade de reconciliação é:

```math
E_T=B_0^{\mathrm{inicial}}+\sum_{i\in\mathcal{T}_{\mathrm{todas}}}\Pi_i.
```

A soma inclui saídas naturais e forçadas. Eventuais diferenças residuais devem ser avaliadas com tolerância de ponto flutuante.

### Proteções do Technical Ratings

Se a entrada ocorre após o sinal de índice $j$, congela-se $A_\star=ATR_{14,j}$. Sejam $P_e$ o preço efetivo da primeira entrada e $M_t^{\mathrm{pos}}$ a maior máxima observada desde ela, incluindo $P_e$ na semente:

```math
S_{\mathrm{inicial}}=P_e-3A_\star,\qquad
M_t^{\mathrm{pos}}=\max(M_{t-1}^{\mathrm{pos}},H_t).
```

O trailing é ativado quando $M_t^{\mathrm{pos}}\geq P_e+5A_\star$. Seu nível calculado no fechamento $t$ só vale a partir de $t+1$:

```math
T_{t+1}=\max(T_t,M_t^{\mathrm{pos}}-2A_\star),\qquad
S_{t+1}=\max(S_{\mathrm{inicial}},T_{t+1}).
```

Na primeira ativação, usa-se apenas $M_t^{\mathrm{pos}}-2A_\star$, pois não há trailing anterior. Antes dela, vale somente o stop inicial. Não se recalcula a distância com ATR futuro. A convenção de ATR fixo e a execução de proteção são hipóteses desta implementação.

### Proteções e limites do Greedy

Com taxas constantes, o preço médio efetivo das compras, sem taxas, é:

```math
\overline{P}=\frac{K}{(1+f)Q}.
```

O alvo e o stop de referência são:

```math
TP=\overline{P}+10\delta_P,\qquad
SL=\overline{P}-10\delta_P,\qquad
10\delta_P=0{,}10\ \mathrm{USDT/BTC}.
```

São $10$ ticks, não $10\%$. Adições alteram o preço médio e, portanto, os níveis. Em BTC caro, custos podem exceder o alvo e impedir qualquer vencedor líquido. Não se aumenta o alvo depois de ver o resultado.

O contador diário considera preenchimentos de compras e vendas. Novas entradas exigem menos de $5$ preenchimentos já registrados no dia UTC; adições exigem também menos de $100$ entradas acumuladas na posição. Saídas protetivas são permitidas após o limite diário para preservar a gestão do BTC existente; isso é uma adaptação explícita.

### Limite diário da Bar up/down

No início do dia UTC $d$, inicializa-se o pico com o patrimônio à abertura. Depois de cada fechamento:

```math
P_{d,t}=\max(P_{d,t-1},E_t),\qquad
E_t\leq0{,}99P_{d,t}\ \Longrightarrow\ \text{bloqueio de novas compras no dia}.
```

Se houver BTC quando a condição é verificada, agenda-se saída para a próxima abertura. O pico e o bloqueio são reinicializados no novo dia UTC. Isso não garante perda máxima de $1\%$: gaps, custos e movimentos intrabar podem excedê-la. Após uma lacuna, a posição pode ser encerrada no primeiro preço disponível.

### Contagens e seleção de operações lucrativas

Seja $\mathcal{T}_{\mathrm{nat}}$ o conjunto de operações encerradas sem saída forçada:

```math
N_{\mathrm{nat}}=\#\mathcal{T}_{\mathrm{nat}},\qquad
N_{\mathrm{ganho}}=\sum_{i\in\mathcal{T}_{\mathrm{nat}}}\mathbf{1}[\Pi_i>10^{-8}],\qquad
N_{\mathrm{perda}}=\sum_{i\in\mathcal{T}_{\mathrm{nat}}}\mathbf{1}[\Pi_i<0].
```

O limiar de $10^{-8}$ USDT reproduz a tolerância do código para selecionar vencedores. Assim, $N_{\mathrm{ganho}}+N_{\mathrm{perda}}$ pode ser menor que $N_{\mathrm{nat}}$, por operações sem lucro nem perda ou com lucro positivo dentro da tolerância. Retorno e drawdown da carteira incluem os efeitos das saídas forçadas, mesmo quando essas operações não entram nessas contagens naturais.

## Cálculos numéricos dos exemplos do relatório

Esta seção desenvolve os mesmos exemplos de [relatorio_23_estrategias_tradingview.md](relatorio_23_estrategias_tradingview.md), sem substituir os resultados do teste contínuo. Há **22 operações selecionadas** e **uma estratégia sem exemplo lucrativo**, a Greedy. Os exemplos vêm de sessões trimestrais independentes; o caixa antes de uma entrada pode diferir de $10\,000$ USDT porque a sessão já realizou outras operações.

Os dados são lidos de `data/NN-…-exemplo.json`, da sessão indicada em `selected_trade.source_calculation_file`, dos candles e de `calculos/indicadores_completos.json.gz`. Os índices apresentados abaixo são **globais**; nos arquivos das sessões, deve-se subtrair `global_bar_offset`. As séries dos indicadores são as do histórico completo, também usadas pelas sessões trimestrais; não são reinicializadas artificialmente na data de cada operação.

Valores substituídos nas equações são exibidos com até oito casas decimais e vírgula decimal. Os resultados monetários finais usam quatro casas, como o índice do relatório. Os cálculos de conferência usam os valores completos dos JSONs, sem arredondamentos intermediários; por isso, expressões com parcelas arredondadas usam $\approx$. Preços estão em USDT/BTC, quantidades em BTC e caixa, custos, taxas e lucros em USDT. Não se deve tentar reproduzir o resultado exato usando somente os preços com duas casas exibidos no relatório principal.

Em cada operação, $j_b$ e $j_s$ identificam os candles dos sinais de compra e venda, e $e$ e $x$ os candles de execução. As comparações de cruzamento mostram primeiro o candle anterior e depois o candle do sinal. Na estratégia 21, a saída é protetiva e não há $j_s$ associado a sinal oposto.

| ID | Exemplo desenvolvido | Sessão | Lucro líquido (USDT) | Retorno sobre o custo |
|---|---|---|---|---|
| 01 | [Bar up/down strategy](#exemplo-numerico-01) | 2026Q4 | $115{,}1647$ | $1{,}4548\%$ |
| 02 | [Bollinger Bands strategy](#exemplo-numerico-02) | 2026Q4 | $436{,}6710$ | $4{,}8247\%$ |
| 03 | [Bollinger Bands strategy directed](#exemplo-numerico-03) | 2026Q4 | $436{,}6710$ | $4{,}8247\%$ |
| 04 | [Channel breakout strategy](#exemplo-numerico-04) | 2026Q4 | $118{,}2246$ | $1{,}5477\%$ |
| 05 | [Consecutive up/down strategy](#exemplo-numerico-05) | 2026Q4 | $14{,}7115$ | $0{,}2077\%$ |
| 06 | [Greedy strategy](#exemplo-numerico-06) | — | — | — |
| 07 | [Inside bar strategy](#exemplo-numerico-07) | 2026Q4 | $312{,}7482$ | $4{,}5912\%$ |
| 08 | [Keltner channels strategy](#exemplo-numerico-08) | 2026Q4 | $59{,}9013$ | $0{,}6729\%$ |
| 09 | [MACD strategy](#exemplo-numerico-09) | 2026Q4 | $155{,}9209$ | $2{,}3815\%$ |
| 10 | [Momentum strategy](#exemplo-numerico-10) | 2026Q4 | $1{,}9349$ | $0{,}0278\%$ |
| 11 | [Moving average crossover](#exemplo-numerico-11) | 2026Q4 | $196{,}6016$ | $2{,}6206\%$ |
| 12 | [Outside bar strategy](#exemplo-numerico-12) | 2026Q4 | $42{,}4076$ | $0{,}5338\%$ |
| 13 | [Parabolic SAR strategy](#exemplo-numerico-13) | 2026Q4 | $45{,}3458$ | $0{,}5995\%$ |
| 14 | [Pivot extension strategy](#exemplo-numerico-14) | 2026Q4 | $24{,}7895$ | $0{,}4256\%$ |
| 15 | [Pivot reversal strategy](#exemplo-numerico-15) | 2026Q4 | $156{,}6261$ | $1{,}9366\%$ |
| 16 | [Price channel strategy](#exemplo-numerico-16) | 2026Q4 | $128{,}0225$ | $1{,}6739\%$ |
| 17 | [Rob Booker — ADX breakout](#exemplo-numerico-17) | 2026Q3 | $829{,}1941$ | $8{,}4767\%$ |
| 18 | [RSI strategy](#exemplo-numerico-18) | 2026Q3 | $194{,}0100$ | $1{,}7167\%$ |
| 19 | [Stochastic slow strategy](#exemplo-numerico-19) | 2026Q4 | $201{,}4036$ | $2{,}5350\%$ |
| 20 | [Supertrend strategy](#exemplo-numerico-20) | 2026Q4 | $270{,}0933$ | $3{,}4695\%$ |
| 21 | [Technical ratings strategy](#exemplo-numerico-21) | 2026Q4 | $193{,}7523$ | $2{,}3698\%$ |
| 22 | [Two moving averages crossover](#exemplo-numerico-22) | 2026Q4 | $39{,}2674$ | $0{,}5722\%$ |
| 23 | [Volatility expansion-close strategy](#exemplo-numerico-23) | 2026Q4 | $140{,}8886$ | $2{,}2335\%$ |

<a id="exemplo-numerico-01"></a>

### 01 — Bar up/down strategy

Referência: [exemplo no relatório](relatorio_23_estrategias_tradingview.md#estrategia-01) e [dados do exemplo](data/01-bar-up-down-strategy-exemplo.json).

Sessão **2026Q4**; [cálculo integral da sessão](calculos/busca-trimestral/01-bar-up-down-strategy/2026Q4-completo.json.gz). Compra no candle **2026-11-22T09:00:00Z**; venda no candle **2026-11-22T13:00:00Z**. Motivo da saída: `sinal_oposto`.

```math
j_b=81093,\quad e=81094,\quad j_s=81097,\quad x=81098,\quad \operatorname{offset}=79597.
```

**Sinal e indicador da compra.**

```math
C_{81093}=59800{,}04>O_{81093}=59170{,}03>C_{81092}=59170{,}02
```

**Sinal e indicador da venda.**

```math
C_{81097}=60852{,}29<O_{81097}=61062{,}73<C_{81096}=61062{,}74
```

**Preços de referência e efetivos.**

```math
P_{\mathrm{ref},b}=O_{81094}=59800{,}04.
```

```math
P_{\mathrm{ref},s}=O_{81098}=60852{,}29.
```

```math
P_b=59800{,}04\times1{,}0005\approx 59829{,}94002,\qquad P_s=60852{,}29\times0{,}9995\approx 60821{,}863855.
```

**Quantidade, taxas e resultado líquido.** O caixa é o saldo imediatamente anterior à compra nesta sessão.

```math
B^-=8333{,}07725133,\qquad \mathcal{B}=0{,}95\times 8333{,}07725133\approx 7916{,}42338877.
```

```math
q=0{,}00001\left\lfloor\frac{7916{,}42338877}{59829{,}94002\times1{,}001\times0{,}00001}\right\rfloor=0{,}13218\ \mathrm{BTC}.
```

```math
F_b=0{,}13218\times 59829{,}94002\times0{,}001\approx 7{,}90832147,\quad K=0{,}13218\times 59829{,}94002\times1{,}001\approx 7916{,}22979332.
```

```math
F_s=0{,}13218\times 60821{,}863855\times0{,}001\approx 8{,}03943396,\quad \operatorname{Receita}_{\mathrm{liq}}=0{,}13218\times 60821{,}863855\times0{,}999\approx 8031{,}39453039.
```

```math
\Pi=8031{,}39453039-7916{,}22979332\approx 115{,}1647\ \mathrm{USDT},\qquad r_{\mathrm{op}}=100\frac{115{,}16473707}{7916{,}22979332}\approx 1{,}4548\%.
```

<a id="exemplo-numerico-02"></a>

### 02 — Bollinger Bands strategy

Referência: [exemplo no relatório](relatorio_23_estrategias_tradingview.md#estrategia-02) e [dados do exemplo](data/02-bollinger-bands-strategy-exemplo.json).

Sessão **2026Q4**; [cálculo integral da sessão](calculos/busca-trimestral/02-bollinger-bands-strategy/2026Q4-completo.json.gz). Compra no candle **2026-11-04T04:00:00Z**; venda no candle **2026-11-04T18:00:00Z**. Motivo da saída: `sinal_oposto`.

```math
j_b=80656,\quad e=80657,\quad j_s=80670,\quad x=80671,\quad \operatorname{offset}=79597.
```

**Sinal e indicador da compra.**

```math
BB_{80656}^{-}=77323{,}848-2\times 459{,}99569654\approx 76403{,}85660693
```

```math
76170{,}85\leq 76470{,}41732274,\qquad 76496{,}04>76403{,}85660693
```

**Sinal e indicador da venda.**

```math
BB_{80670}^{+}=78240{,}955+2\times 1169{,}81419746\approx 80580{,}58339492
```

```math
80538{,}01\geq 80230{,}51217061,\qquad 80427{,}66<80580{,}58339492
```

**Preços de referência e efetivos.**

```math
H_{80657}=77595{,}64\geq 76403{,}85660693,\quad P_{\mathrm{ref},b}=\max(76496{,}05,76403{,}85660693)=76496{,}05.
```

```math
L_{80671}=80303{,}03\leq 80580{,}58339492,\quad P_{\mathrm{ref},s}=\min(80427{,}65,80580{,}58339492)=80427{,}65.
```

```math
P_b=76496{,}05\times1{,}0005\approx 76534{,}298025,\qquad P_s=80427{,}65\times0{,}9995\approx 80387{,}436175.
```

**Quantidade, taxas e resultado líquido.** O caixa é o saldo imediatamente anterior à compra nesta sessão.

```math
B^-=9527{,}82863523,\qquad \mathcal{B}=0{,}95\times 9527{,}82863523\approx 9051{,}43720346.
```

```math
q=0{,}00001\left\lfloor\frac{9051{,}43720346}{76534{,}298025\times1{,}001\times0{,}00001}\right\rfloor=0{,}11814\ \mathrm{BTC}.
```

```math
F_b=0{,}11814\times 76534{,}298025\times0{,}001\approx 9{,}04176197,\quad K=0{,}11814\times 76534{,}298025\times1{,}001\approx 9050{,}80373064.
```

```math
F_s=0{,}11814\times 80387{,}436175\times0{,}001\approx 9{,}49697171,\quad \operatorname{Receita}_{\mathrm{liq}}=0{,}11814\times 80387{,}436175\times0{,}999\approx 9487{,}474738.
```

```math
\Pi=9487{,}474738-9050{,}80373064\approx 436{,}6710\ \mathrm{USDT},\qquad r_{\mathrm{op}}=100\frac{436{,}67100736}{9050{,}80373064}\approx 4{,}8247\%.
```

<a id="exemplo-numerico-03"></a>

### 03 — Bollinger Bands strategy directed

Referência: [exemplo no relatório](relatorio_23_estrategias_tradingview.md#estrategia-03) e [dados do exemplo](data/03-bollinger-bands-strategy-directed-exemplo.json).

Sessão **2026Q4**; [cálculo integral da sessão](calculos/busca-trimestral/03-bollinger-bands-strategy-directed/2026Q4-completo.json.gz). Compra no candle **2026-11-04T04:00:00Z**; venda no candle **2026-11-04T18:00:00Z**. Motivo da saída: `sinal_oposto`.

```math
j_b=80656,\quad e=80657,\quad j_s=80670,\quad x=80671,\quad \operatorname{offset}=79597.
```

**Sinal e indicador da compra.**

```math
BB_{80656}^{-}=77323{,}848-2\times 459{,}99569654\approx 76403{,}85660693
```

```math
76170{,}85\leq 76470{,}41732274,\qquad 76496{,}04>76403{,}85660693
```

**Sinal e indicador da venda.**

```math
BB_{80670}^{+}=78240{,}955+2\times 1169{,}81419746\approx 80580{,}58339492
```

```math
80538{,}01\geq 80230{,}51217061,\qquad 80427{,}66<80580{,}58339492
```

**Preços de referência e efetivos.**

```math
H_{80657}=77595{,}64\geq 76403{,}85660693,\quad P_{\mathrm{ref},b}=\max(76496{,}05,76403{,}85660693)=76496{,}05.
```

```math
L_{80671}=80303{,}03\leq 80580{,}58339492,\quad P_{\mathrm{ref},s}=\min(80427{,}65,80580{,}58339492)=80427{,}65.
```

```math
P_b=76496{,}05\times1{,}0005\approx 76534{,}298025,\qquad P_s=80427{,}65\times0{,}9995\approx 80387{,}436175.
```

**Quantidade, taxas e resultado líquido.** O caixa é o saldo imediatamente anterior à compra nesta sessão.

```math
B^-=9527{,}82863523,\qquad \mathcal{B}=0{,}95\times 9527{,}82863523\approx 9051{,}43720346.
```

```math
q=0{,}00001\left\lfloor\frac{9051{,}43720346}{76534{,}298025\times1{,}001\times0{,}00001}\right\rfloor=0{,}11814\ \mathrm{BTC}.
```

```math
F_b=0{,}11814\times 76534{,}298025\times0{,}001\approx 9{,}04176197,\quad K=0{,}11814\times 76534{,}298025\times1{,}001\approx 9050{,}80373064.
```

```math
F_s=0{,}11814\times 80387{,}436175\times0{,}001\approx 9{,}49697171,\quad \operatorname{Receita}_{\mathrm{liq}}=0{,}11814\times 80387{,}436175\times0{,}999\approx 9487{,}474738.
```

```math
\Pi=9487{,}474738-9050{,}80373064\approx 436{,}6710\ \mathrm{USDT},\qquad r_{\mathrm{op}}=100\frac{436{,}67100736}{9050{,}80373064}\approx 4{,}8247\%.
```

<a id="exemplo-numerico-04"></a>

### 04 — Channel breakout strategy

Referência: [exemplo no relatório](relatorio_23_estrategias_tradingview.md#estrategia-04) e [dados do exemplo](data/04-channel-breakout-strategy-exemplo.json).

Sessão **2026Q4**; [cálculo integral da sessão](calculos/busca-trimestral/04-channel-breakout-strategy/2026Q4-completo.json.gz). Compra no candle **2026-11-22T08:00:00Z**; venda no candle **2026-11-23T02:00:00Z**. Motivo da saída: `sinal_oposto`.

```math
j_b=81092,\quad e=81093,\quad j_s=81110,\quad x=81111,\quad \operatorname{offset}=79597.
```

**Sinal e indicador da compra.**

```math
\max_{81088\leq i\leq 81092}H_i=59668{,}02,\qquad P_{\mathrm{stop},81092}=59668{,}02+0{,}01=59668{,}03
```

**Sinal e indicador da venda.**

```math
\min_{81106\leq i\leq 81110}L_i=60773{,}56,\qquad P_{\mathrm{stop},81110}=60773{,}56-0{,}01=60773{,}55
```

**Preços de referência e efetivos.**

```math
H_{81093}=60410\geq 59668{,}03,\quad P_{\mathrm{ref},b}=\max(59170{,}03,59668{,}03)=59668{,}03.
```

```math
L_{81111}=60386\leq 60773{,}55,\quad P_{\mathrm{ref},s}=\min(60873{,}21,60773{,}55)=60773{,}55.
```

```math
P_b=59668{,}03\times1{,}0005\approx 59697{,}864015,\qquad P_s=60773{,}55\times0{,}9995\approx 60743{,}163225.
```

**Quantidade, taxas e resultado líquido.** O caixa é o saldo imediatamente anterior à compra nesta sessão.

```math
B^-=8040{,}86144668,\qquad \mathcal{B}=0{,}95\times 8040{,}86144668\approx 7638{,}81837435.
```

```math
q=0{,}00001\left\lfloor\frac{7638{,}81837435}{59697{,}864015\times1{,}001\times0{,}00001}\right\rfloor=0{,}12783\ \mathrm{BTC}.
```

```math
F_b=0{,}12783\times 59697{,}864015\times0{,}001\approx 7{,}63117796,\quad K=0{,}12783\times 59697{,}864015\times1{,}001\approx 7638{,}80913499.
```

```math
F_s=0{,}12783\times 60743{,}163225\times0{,}001\approx 7{,}76479856,\quad \operatorname{Receita}_{\mathrm{liq}}=0{,}12783\times 60743{,}163225\times0{,}999\approx 7757{,}0337565.
```

```math
\Pi=7757{,}0337565-7638{,}80913499\approx 118{,}2246\ \mathrm{USDT},\qquad r_{\mathrm{op}}=100\frac{118{,}2246215}{7638{,}80913499}\approx 1{,}5477\%.
```

<a id="exemplo-numerico-05"></a>

### 05 — Consecutive up/down strategy

Referência: [exemplo no relatório](relatorio_23_estrategias_tradingview.md#estrategia-05) e [dados do exemplo](data/05-consecutive-up-down-strategy-exemplo.json).

Sessão **2026Q4**; [cálculo integral da sessão](calculos/busca-trimestral/05-consecutive-up-down-strategy/2026Q4-completo.json.gz). Compra no candle **2026-11-22T23:00:00Z**; venda no candle **2026-11-23T12:00:00Z**. Motivo da saída: `sinal_oposto`.

```math
j_b=81107,\quad e=81108,\quad j_s=81120,\quad x=81121,\quad \operatorname{offset}=79597.
```

**Sinal e indicador da compra.**

```math
N_{81107}^{+}=3\geq3
```

Fechamentos do candle mais antigo ao mais recente: $60737{,}12$, $60916{,}85$, $60953{,}87$, $61115{,}08$.

**Sinal e indicador da venda.**

```math
N_{81120}^{-}=3\geq3
```

Fechamentos do candle mais antigo ao mais recente: $61518{,}13$, $61442{,}16$, $61430{,}91$, $61426{,}01$.

**Preços de referência e efetivos.**

```math
P_{\mathrm{ref},b}=O_{81108}=61115{,}09.
```

```math
P_{\mathrm{ref},s}=O_{81121}=61426{,}01.
```

```math
P_b=61115{,}09\times1{,}0005\approx 61145{,}647545,\qquad P_s=61426{,}01\times0{,}9995\approx 61395{,}296995.
```

**Quantidade, taxas e resultado líquido.** O caixa é o saldo imediatamente anterior à compra nesta sessão.

```math
B^-=7457{,}24205839,\qquad \mathcal{B}=0{,}95\times 7457{,}24205839\approx 7084{,}37995547.
```

```math
q=0{,}00001\left\lfloor\frac{7084{,}37995547}{61145{,}647545\times1{,}001\times0{,}00001}\right\rfloor=0{,}11574\ \mathrm{BTC}.
```

```math
F_b=0{,}11574\times 61145{,}647545\times0{,}001\approx 7{,}07699725,\quad K=0{,}11574\times 61145{,}647545\times1{,}001\approx 7084{,}07424411.
```

```math
F_s=0{,}11574\times 61395{,}296995\times0{,}001\approx 7{,}10589167,\quad \operatorname{Receita}_{\mathrm{liq}}=0{,}11574\times 61395{,}296995\times0{,}999\approx 7098{,}78578253.
```

```math
\Pi=7098{,}78578253-7084{,}07424411\approx 14{,}7115\ \mathrm{USDT},\qquad r_{\mathrm{op}}=100\frac{14{,}71153842}{7084{,}07424411}\approx 0{,}2077\%.
```

<a id="exemplo-numerico-06"></a>

### 06 — Greedy strategy

Referência: [exemplo no relatório](relatorio_23_estrategias_tradingview.md#estrategia-06) e [dados do exemplo](data/06-greedy-strategy-exemplo.json).

O arquivo contém `selected_trade: null`: não existe uma operação lucrativa selecionada para desenvolver. A busca registrou **38 sessões**, **54 operações naturais** e **0 vencedoras**. Essa soma descreve sessões independentes, não uma carteira contínua.

```math
N_{\mathrm{ganho}}=\sum_{q=1}^{38}N_{\mathrm{ganho},q}=0.
```

Os níveis preservam a regra original:

```math
TP=\overline{P}+10\times0{,}01=\overline{P}+0{,}10,\qquad SL=\overline{P}-0{,}10.
```

Não se atribuem preço de entrada, quantidade ou lucro a esse gráfico sem operação selecionada. A lista completa está na [busca trimestral da Greedy](calculos/06-greedy-strategy-busca.json).

<a id="exemplo-numerico-07"></a>

### 07 — Inside bar strategy

Referência: [exemplo no relatório](relatorio_23_estrategias_tradingview.md#estrategia-07) e [dados do exemplo](data/07-inside-bar-strategy-exemplo.json).

Sessão **2026Q4**; [cálculo integral da sessão](calculos/busca-trimestral/07-inside-bar-strategy/2026Q4-completo.json.gz). Compra no candle **2026-11-21T10:00:00Z**; venda no candle **2026-11-22T11:00:00Z**. Motivo da saída: `sinal_oposto`.

```math
j_b=81070,\quad e=81071,\quad j_s=81095,\quad x=81096,\quad \operatorname{offset}=79597.
```

**Sinal e indicador da compra.**

```math
H_{81070}=58128{,}01<58142=H_{81069},\quad L_{81070}=57769{,}25>57381{,}45=L_{81069}
```

```math
C_{81070}=58029{,}6>57805{,}51=O_{81070}
```

**Sinal e indicador da venda.**

```math
H_{81095}=61279{,}9<61365{,}24=H_{81094},\quad L_{81095}=60702{,}15>59659{,}13=L_{81094}
```

```math
C_{81095}=60876{,}22<61122{,}98=O_{81095}
```

**Preços de referência e efetivos.**

```math
P_{\mathrm{ref},b}=O_{81071}=58029{,}59.
```

```math
P_{\mathrm{ref},s}=O_{81096}=60876{,}22.
```

```math
P_b=58029{,}59\times1{,}0005\approx 58058{,}604795,\qquad P_s=60876{,}22\times0{,}9995\approx 60845{,}78189.
```

**Quantidade, taxas e resultado líquido.** O caixa é o saldo imediatamente anterior à compra nesta sessão.

```math
B^-=7170{,}96514626,\qquad \mathcal{B}=0{,}95\times 7170{,}96514626\approx 6812{,}41688895.
```

```math
q=0{,}00001\left\lfloor\frac{6812{,}41688895}{58058{,}604795\times1{,}001\times0{,}00001}\right\rfloor=0{,}11721\ \mathrm{BTC}.
```

```math
F_b=0{,}11721\times 58058{,}604795\times0{,}001\approx 6{,}80504907,\quad K=0{,}11721\times 58058{,}604795\times1{,}001\approx 6811{,}85411709.
```

```math
F_s=0{,}11721\times 60845{,}78189\times0{,}001\approx 7{,}1317341,\quad \operatorname{Receita}_{\mathrm{liq}}=0{,}11721\times 60845{,}78189\times0{,}999\approx 7124{,}60236123.
```

```math
\Pi=7124{,}60236123-6811{,}85411709\approx 312{,}7482\ \mathrm{USDT},\qquad r_{\mathrm{op}}=100\frac{312{,}74824414}{6811{,}85411709}\approx 4{,}5912\%.
```

<a id="exemplo-numerico-08"></a>

### 08 — Keltner channels strategy

Referência: [exemplo no relatório](relatorio_23_estrategias_tradingview.md#estrategia-08) e [dados do exemplo](data/08-keltner-channels-strategy-exemplo.json).

Sessão **2026Q4**; [cálculo integral da sessão](calculos/busca-trimestral/08-keltner-channels-strategy/2026Q4-completo.json.gz). Compra no candle **2026-10-19T00:00:00Z**; venda no candle **2026-10-22T03:00:00Z**. Motivo da saída: `sinal_oposto`.

```math
j_b=80268,\quad e=80269,\quad j_s=80343,\quad x=80344,\quad \operatorname{offset}=79597.
```

**Sinal e indicador da compra.**

```math
KC_{80268}^{+}=81496{,}01205581+1{,}5\times 343{,}1195827\approx 82010{,}69142986
```

```math
81763{,}76\leq 81914{,}73613811,\qquad 82116>82010{,}69142986
```

**Sinal e indicador da venda.**

```math
KC_{80343}^{-}=83847{,}40645234-1{,}5\times 477{,}11084617\approx 83131{,}74018308
```

```math
83403{,}66\geq 83266{,}6537037,\qquad 82916{,}91<83131{,}74018308
```

**Preços de referência e efetivos.**

```math
P_{\mathrm{ref},b}=O_{80269}=82116.
```

```math
P_{\mathrm{ref},s}=O_{80344}=82916{,}91.
```

```math
P_b=82116\times1{,}0005\approx 82157{,}058,\qquad P_s=82916{,}91\times0{,}9995\approx 82875{,}451545.
```

**Quantidade, taxas e resultado líquido.** O caixa é o saldo imediatamente anterior à compra nesta sessão.

```math
B^-=9370{,}99868308,\qquad \mathcal{B}=0{,}95\times 9370{,}99868308\approx 8902{,}44874893.
```

```math
q=0{,}00001\left\lfloor\frac{8902{,}44874893}{82157{,}058\times1{,}001\times0{,}00001}\right\rfloor=0{,}10825\ \mathrm{BTC}.
```

```math
F_b=0{,}10825\times 82157{,}058\times0{,}001\approx 8{,}89350153,\quad K=0{,}10825\times 82157{,}058\times1{,}001\approx 8902{,}39503003.
```

```math
F_s=0{,}10825\times 82875{,}451545\times0{,}001\approx 8{,}97126763,\quad \operatorname{Receita}_{\mathrm{liq}}=0{,}10825\times 82875{,}451545\times0{,}999\approx 8962{,}29636212.
```

```math
\Pi=8962{,}29636212-8902{,}39503003\approx 59{,}9013\ \mathrm{USDT},\qquad r_{\mathrm{op}}=100\frac{59{,}90133209}{8902{,}39503003}\approx 0{,}6729\%.
```

<a id="exemplo-numerico-09"></a>

### 09 — MACD strategy

Referência: [exemplo no relatório](relatorio_23_estrategias_tradingview.md#estrategia-09) e [dados do exemplo](data/09-macd-strategy-exemplo.json).

Sessão **2026Q4**; [cálculo integral da sessão](calculos/busca-trimestral/09-macd-strategy/2026Q4-completo.json.gz). Compra no candle **2026-11-21T09:00:00Z**; venda no candle **2026-11-22T04:00:00Z**. Motivo da saída: `sinal_oposto`.

```math
j_b=81069,\quad e=81070,\quad j_s=81088,\quad x=81089,\quad \operatorname{offset}=79597.
```

**Sinal e indicador da compra.**

```math
MACD_{81069}=58030{,}93619804-59106{,}36276434\approx -1075{,}4265663
```

```math
\operatorname{Hist}_{81069}=-1075{,}4265663--1090{,}25191094\approx 14{,}82534464
```

```math
-44{,}55097706\leq 0,\qquad 14{,}82534464>0
```

**Sinal e indicador da venda.**

```math
MACD_{81088}=59832{,}31342064-59696{,}04567257\approx 136{,}26774807
```

```math
\operatorname{Hist}_{81088}=136{,}26774807-137{,}78413156\approx -1{,}51638348
```

```math
57{,}09807059\geq 0,\qquad -1{,}51638348<0
```

**Preços de referência e efetivos.**

```math
P_{\mathrm{ref},b}=O_{81070}=57805{,}51.
```

```math
P_{\mathrm{ref},s}=O_{81089}=59359{,}99.
```

```math
P_b=57805{,}51\times1{,}0005\approx 57834{,}412755,\qquad P_s=59359{,}99\times0{,}9995\approx 59330{,}310005.
```

**Quantidade, taxas e resultado líquido.** O caixa é o saldo imediatamente anterior à compra nesta sessão.

```math
B^-=6892{,}03278904,\qquad \mathcal{B}=0{,}95\times 6892{,}03278904\approx 6547{,}43114959.
```

```math
q=0{,}00001\left\lfloor\frac{6547{,}43114959}{57834{,}412755\times1{,}001\times0{,}00001}\right\rfloor=0{,}11309\ \mathrm{BTC}.
```

```math
F_b=0{,}11309\times 57834{,}412755\times0{,}001\approx 6{,}54049374,\quad K=0{,}11309\times 57834{,}412755\times1{,}001\approx 6547{,}0342322.
```

```math
F_s=0{,}11309\times 59330{,}310005\times0{,}001\approx 6{,}70966476,\quad \operatorname{Receita}_{\mathrm{liq}}=0{,}11309\times 59330{,}310005\times0{,}999\approx 6702{,}95509371.
```

```math
\Pi=6702{,}95509371-6547{,}0342322\approx 155{,}9209\ \mathrm{USDT},\qquad r_{\mathrm{op}}=100\frac{155{,}92086151}{6547{,}0342322}\approx 2{,}3815\%.
```

<a id="exemplo-numerico-10"></a>

### 10 — Momentum strategy

Referência: [exemplo no relatório](relatorio_23_estrategias_tradingview.md#estrategia-10) e [dados do exemplo](data/10-momentum-strategy-exemplo.json).

Sessão **2026Q4**; [cálculo integral da sessão](calculos/busca-trimestral/10-momentum-strategy/2026Q4-completo.json.gz). Compra no candle **2026-11-22T23:00:00Z**; venda no candle **2026-11-23T19:00:00Z**. Motivo da saída: `sinal_oposto`.

```math
j_b=81107,\quad e=81108,\quad j_s=81127,\quad x=81128,\quad \operatorname{offset}=79597.
```

**Sinal e indicador da compra.**

```math
M_{81107}=61115{,}08-60876{,}22\approx 238{,}86>0
```

```math
A_{81107}=238{,}86-(-166{,}12)\approx 404{,}98>0
```

```math
P_{\mathrm{stop},81107}=61115{,}09+0{,}01=61115{,}1
```

**Sinal e indicador da venda.**

```math
M_{81127}=61375{,}96-61474\approx -98{,}04<0
```

```math
A_{81127}=-98{,}04-(-11{,}26)\approx -86{,}78<0
```

```math
P_{\mathrm{stop},81127}=61315{,}79-0{,}01=61315{,}78
```

**Preços de referência e efetivos.**

```math
H_{81108}=61407{,}99\geq 61115{,}1,\quad P_{\mathrm{ref},b}=\max(61115{,}09,61115{,}1)=61115{,}1.
```

```math
L_{81128}=60763{,}39\leq 61315{,}78,\quad P_{\mathrm{ref},s}=\min(61375{,}96,61315{,}78)=61315{,}78.
```

```math
P_b=61115{,}1\times1{,}0005\approx 61145{,}65755,\qquad P_s=61315{,}78\times0{,}9995\approx 61285{,}12211.
```

**Quantidade, taxas e resultado líquido.** O caixa é o saldo imediatamente anterior à compra nesta sessão.

```math
B^-=7318{,}68622348,\qquad \mathcal{B}=0{,}95\times 7318{,}68622348\approx 6952{,}7519123.
```

```math
q=0{,}00001\left\lfloor\frac{6952{,}7519123}{61145{,}65755\times1{,}001\times0{,}00001}\right\rfloor=0{,}11359\ \mathrm{BTC}.
```

```math
F_b=0{,}11359\times 61145{,}65755\times0{,}001\approx 6{,}94553524,\quad K=0{,}11359\times 61145{,}65755\times1{,}001\approx 6952{,}48077635.
```

```math
F_s=0{,}11359\times 61285{,}12211\times0{,}001\approx 6{,}96137702,\quad \operatorname{Receita}_{\mathrm{liq}}=0{,}11359\times 61285{,}12211\times0{,}999\approx 6954{,}41564345.
```

```math
\Pi=6954{,}41564345-6952{,}48077635\approx 1{,}9349\ \mathrm{USDT},\qquad r_{\mathrm{op}}=100\frac{1{,}93486711}{6952{,}48077635}\approx 0{,}0278\%.
```

<a id="exemplo-numerico-11"></a>

### 11 — Moving average crossover

Referência: [exemplo no relatório](relatorio_23_estrategias_tradingview.md#estrategia-11) e [dados do exemplo](data/11-moving-average-crossover-exemplo.json).

Sessão **2026Q4**; [cálculo integral da sessão](calculos/busca-trimestral/11-moving-average-crossover/2026Q4-completo.json.gz). Compra no candle **2026-11-21T09:00:00Z**; venda no candle **2026-11-22T03:00:00Z**. Motivo da saída: `sinal_oposto`.

```math
j_b=81069,\quad e=81070,\quad j_s=81087,\quad x=81088,\quad \operatorname{offset}=79597.
```

**Sinal e indicador da compra.**

```math
C_{81067}=58066{,}71>57964{,}41777778=\operatorname{SMA}_{9,81067}
```

```math
C_{81068}=57997>57834{,}02222222=\operatorname{SMA}_{9,81068}
```

```math
C_{81069}=57805{,}52>57706{,}69=\operatorname{SMA}_{9,81069}
```

**Sinal e indicador da venda.**

```math
C_{81085}=60210{,}06<60242{,}64888889=\operatorname{SMA}_{9,81085}
```

```math
C_{81086}=60112{,}92<60248{,}85=\operatorname{SMA}_{9,81086}
```

```math
C_{81087}=59498{,}58<60183{,}91444444=\operatorname{SMA}_{9,81087}
```

**Preços de referência e efetivos.**

```math
P_{\mathrm{ref},b}=O_{81070}=57805{,}51.
```

```math
P_{\mathrm{ref},s}=O_{81088}=59498{,}57.
```

```math
P_b=57805{,}51\times1{,}0005\approx 57834{,}412755,\qquad P_s=59498{,}57\times0{,}9995\approx 59468{,}820715.
```

**Quantidade, taxas e resultado líquido.** O caixa é o saldo imediatamente anterior à compra nesta sessão.

```math
B^-=7897{,}4353451,\qquad \mathcal{B}=0{,}95\times 7897{,}4353451\approx 7502{,}56357785.
```

```math
q=0{,}00001\left\lfloor\frac{7502{,}56357785}{57834{,}412755\times1{,}001\times0{,}00001}\right\rfloor=0{,}12959\ \mathrm{BTC}.
```

```math
F_b=0{,}12959\times 57834{,}412755\times0{,}001\approx 7{,}49476155,\quad K=0{,}12959\times 57834{,}412755\times1{,}001\approx 7502{,}25631047.
```

```math
F_s=0{,}12959\times 59468{,}820715\times0{,}001\approx 7{,}70656448,\quad \operatorname{Receita}_{\mathrm{liq}}=0{,}12959\times 59468{,}820715\times0{,}999\approx 7698{,}85791198.
```

```math
\Pi=7698{,}85791198-7502{,}25631047\approx 196{,}6016\ \mathrm{USDT},\qquad r_{\mathrm{op}}=100\frac{196{,}60160151}{7502{,}25631047}\approx 2{,}6206\%.
```

<a id="exemplo-numerico-12"></a>

### 12 — Outside bar strategy

Referência: [exemplo no relatório](relatorio_23_estrategias_tradingview.md#estrategia-12) e [dados do exemplo](data/12-outside-bar-strategy-exemplo.json).

Sessão **2026Q4**; [cálculo integral da sessão](calculos/busca-trimestral/12-outside-bar-strategy/2026Q4-completo.json.gz). Compra no candle **2026-11-22T21:00:00Z**; venda no candle **2026-11-23T12:00:00Z**. Motivo da saída: `sinal_oposto`.

```math
j_b=81105,\quad e=81106,\quad j_s=81120,\quad x=81121,\quad \operatorname{offset}=79597.
```

**Sinal e indicador da compra.**

```math
H_{81105}=60977{,}78>60787{,}63=H_{81104},\quad L_{81105}=60581{,}04<60625{,}85=L_{81104}
```

```math
C_{81105}=60916{,}85>60737{,}12=O_{81105}
```

**Sinal e indicador da venda.**

```math
H_{81120}=61547{,}44>61496{,}72=H_{81119},\quad L_{81120}=61276{,}83<61292=L_{81119}
```

```math
C_{81120}=61426{,}01<61430{,}91=O_{81120}
```

**Preços de referência e efetivos.**

```math
P_{\mathrm{ref},b}=O_{81106}=60916{,}86.
```

```math
P_{\mathrm{ref},s}=O_{81121}=61426{,}01.
```

```math
P_b=60916{,}86\times1{,}0005\approx 60947{,}31843,\qquad P_s=61426{,}01\times0{,}9995\approx 61395{,}296995.
```

**Quantidade, taxas e resultado líquido.** O caixa é o saldo imediatamente anterior à compra nesta sessão.

```math
B^-=8363{,}62650277,\qquad \mathcal{B}=0{,}95\times 8363{,}62650277\approx 7945{,}44517763.
```

```math
q=0{,}00001\left\lfloor\frac{7945{,}44517763}{60947{,}31843\times1{,}001\times0{,}00001}\right\rfloor=0{,}13023\ \mathrm{BTC}.
```

```math
F_b=0{,}13023\times 60947{,}31843\times0{,}001\approx 7{,}93716928,\quad K=0{,}13023\times 60947{,}31843\times1{,}001\approx 7945{,}10644842.
```

```math
F_s=0{,}13023\times 61395{,}296995\times0{,}001\approx 7{,}99550953,\quad \operatorname{Receita}_{\mathrm{liq}}=0{,}13023\times 61395{,}296995\times0{,}999\approx 7987{,}51401813.
```

```math
\Pi=7987{,}51401813-7945{,}10644842\approx 42{,}4076\ \mathrm{USDT},\qquad r_{\mathrm{op}}=100\frac{42{,}40756971}{7945{,}10644842}\approx 0{,}5338\%.
```

<a id="exemplo-numerico-13"></a>

### 13 — Parabolic SAR strategy

Referência: [exemplo no relatório](relatorio_23_estrategias_tradingview.md#estrategia-13) e [dados do exemplo](data/13-parabolic-sar-strategy-exemplo.json).

Sessão **2026Q4**; [cálculo integral da sessão](calculos/busca-trimestral/13-parabolic-sar-strategy/2026Q4-completo.json.gz). Compra no candle **2026-11-22T10:00:00Z**; venda no candle **2026-11-23T18:00:00Z**. Motivo da saída: `sinal_oposto`.

```math
j_b=81094,\quad e=81095,\quad j_s=81126,\quad x=81127,\quad \operatorname{offset}=79597.
```

**Sinal e indicador da compra.**

```math
59800{,}04\leq 60673{,}87391419,\qquad 61119{,}99>58768{,}51
```

As comparações são entre fechamento e SAR, respectivamente, no candle anterior e no candle do sinal.

**Sinal e indicador da venda.**

```math
62250{,}41\geq 61428{,}154,\qquad 61674{,}18<64603{,}12
```

As comparações são entre fechamento e SAR, respectivamente, no candle anterior e no candle do sinal.

**Preços de referência e efetivos.**

```math
P_{\mathrm{ref},b}=O_{81095}=61122{,}98.
```

```math
P_{\mathrm{ref},s}=O_{81127}=61674{,}17.
```

```math
P_b=61122{,}98\times1{,}0005\approx 61153{,}54149,\qquad P_s=61674{,}17\times0{,}9995\approx 61643{,}332915.
```

**Quantidade, taxas e resultado líquido.** O caixa é o saldo imediatamente anterior à compra nesta sessão.

```math
B^-=7962{,}0269094,\qquad \mathcal{B}=0{,}95\times 7962{,}0269094\approx 7563{,}92556393.
```

```math
q=0{,}00001\left\lfloor\frac{7563{,}92556393}{61153{,}54149\times1{,}001\times0{,}00001}\right\rfloor=0{,}12356\ \mathrm{BTC}.
```

```math
F_b=0{,}12356\times 61153{,}54149\times0{,}001\approx 7{,}55613159,\quad K=0{,}12356\times 61153{,}54149\times1{,}001\approx 7563{,}68771809.
```

```math
F_s=0{,}12356\times 61643{,}332915\times0{,}001\approx 7{,}61665021,\quad \operatorname{Receita}_{\mathrm{liq}}=0{,}12356\times 61643{,}332915\times0{,}999\approx 7609{,}03356476.
```

```math
\Pi=7609{,}03356476-7563{,}68771809\approx 45{,}3458\ \mathrm{USDT},\qquad r_{\mathrm{op}}=100\frac{45{,}34584667}{7563{,}68771809}\approx 0{,}5995\%.
```

<a id="exemplo-numerico-14"></a>

### 14 — Pivot extension strategy

Referência: [exemplo no relatório](relatorio_23_estrategias_tradingview.md#estrategia-14) e [dados do exemplo](data/14-pivot-extension-strategy-exemplo.json).

Sessão **2026Q4**; [cálculo integral da sessão](calculos/busca-trimestral/14-pivot-extension-strategy/2026Q4-completo.json.gz). Compra no candle **2026-11-23T05:00:00Z**; venda no candle **2026-11-23T06:00:00Z**. Motivo da saída: `sinal_oposto`.

```math
j_b=81113,\quad e=81114,\quad j_s=81114,\quad x=81115,\quad \operatorname{offset}=79597.
```

**Sinal e indicador da compra.**

```math
L_{81111}=60386=\min_{81107\leq i\leq 81113}L_i
```

O extremo de índice $81111$ só fica confirmado em $81113=81111+2$.

**Sinal e indicador da venda.**

```math
H_{81112}=61959{,}93=\max_{81108\leq i\leq 81114}H_i
```

O extremo de índice $81112$ só fica confirmado em $81114=81112+2$.

**Preços de referência e efetivos.**

```math
P_{\mathrm{ref},b}=O_{81114}=61240.
```

```math
P_{\mathrm{ref},s}=O_{81115}=61685{,}44.
```

```math
P_b=61240\times1{,}0005\approx 61270{,}62,\qquad P_s=61685{,}44\times0{,}9995\approx 61654{,}59728.
```

**Quantidade, taxas e resultado líquido.** O caixa é o saldo imediatamente anterior à compra nesta sessão.

```math
B^-=6131{,}18720401,\qquad \mathcal{B}=0{,}95\times 6131{,}18720401\approx 5824{,}62784381.
```

```math
q=0{,}00001\left\lfloor\frac{5824{,}62784381}{61270{,}62\times1{,}001\times0{,}00001}\right\rfloor=0{,}09496\ \mathrm{BTC}.
```

```math
F_b=0{,}09496\times 61270{,}62\times0{,}001\approx 5{,}81825808,\quad K=0{,}09496\times 61270{,}62\times1{,}001\approx 5824{,}07633328.
```

```math
F_s=0{,}09496\times 61654{,}59728\times0{,}001\approx 5{,}85472056,\quad \operatorname{Receita}_{\mathrm{liq}}=0{,}09496\times 61654{,}59728\times0{,}999\approx 5848{,}86583715.
```

```math
\Pi=5848{,}86583715-5824{,}07633328\approx 24{,}7895\ \mathrm{USDT},\qquad r_{\mathrm{op}}=100\frac{24{,}78950388}{5824{,}07633328}\approx 0{,}4256\%.
```

<a id="exemplo-numerico-15"></a>

### 15 — Pivot reversal strategy

Referência: [exemplo no relatório](relatorio_23_estrategias_tradingview.md#estrategia-15) e [dados do exemplo](data/15-pivot-reversal-strategy-exemplo.json).

Sessão **2026Q4**; [cálculo integral da sessão](calculos/busca-trimestral/15-pivot-reversal-strategy/2026Q4-completo.json.gz). Compra no candle **2026-11-21T12:00:00Z**; venda no candle **2026-11-22T02:00:00Z**. Motivo da saída: `sinal_oposto`.

```math
j_b=81072,\quad e=81073,\quad j_s=81086,\quad x=81087,\quad \operatorname{offset}=79597.
```

**Sinal e indicador da compra.**

```math
\widehat{PH}_{81072}=58672{,}05,\qquad P_{\mathrm{stop},81072}=58672{,}05+0{,}01=58672{,}06
```

O último pivô usado foi confirmado em $81070$, referente ao extremo de índice $81068$.

**Sinal e indicador da venda.**

```math
\widehat{PL}_{81086}=59988,\qquad P_{\mathrm{stop},81086}=59988-0{,}01=59987{,}99
```

O último pivô usado foi confirmado em $81086$, referente ao extremo de índice $81084$.

**Preços de referência e efetivos.**

```math
H_{81073}=59175\geq 58672{,}06,\quad P_{\mathrm{ref},b}=\max(58206{,}1,58672{,}06)=58672{,}06.
```

```math
L_{81087}=59416\leq 59987{,}99,\quad P_{\mathrm{ref},s}=\min(60112{,}91,59987{,}99)=59987{,}99.
```

```math
P_b=58672{,}06\times1{,}0005\approx 58701{,}39603,\qquad P_s=59987{,}99\times0{,}9995\approx 59957{,}996005.
```

**Quantidade, taxas e resultado líquido.** O caixa é o saldo imediatamente anterior à compra nesta sessão.

```math
B^-=8513{,}80674678,\qquad \mathcal{B}=0{,}95\times 8513{,}80674678\approx 8088{,}11640944.
```

```math
q=0{,}00001\left\lfloor\frac{8088{,}11640944}{58701{,}39603\times1{,}001\times0{,}00001}\right\rfloor=0{,}13764\ \mathrm{BTC}.
```

```math
F_b=0{,}13764\times 58701{,}39603\times0{,}001\approx 8{,}07966015,\quad K=0{,}13764\times 58701{,}39603\times1{,}001\approx 8087{,}73980972.
```

```math
F_s=0{,}13764\times 59957{,}996005\times0{,}001\approx 8{,}25261857,\quad \operatorname{Receita}_{\mathrm{liq}}=0{,}13764\times 59957{,}996005\times0{,}999\approx 8244{,}36595156.
```

```math
\Pi=8244{,}36595156-8087{,}73980972\approx 156{,}6261\ \mathrm{USDT},\qquad r_{\mathrm{op}}=100\frac{156{,}62614184}{8087{,}73980972}\approx 1{,}9366\%.
```

<a id="exemplo-numerico-16"></a>

### 16 — Price channel strategy

Referência: [exemplo no relatório](relatorio_23_estrategias_tradingview.md#estrategia-16) e [dados do exemplo](data/16-price-channel-strategy-exemplo.json).

Sessão **2026Q4**; [cálculo integral da sessão](calculos/busca-trimestral/16-price-channel-strategy/2026Q4-completo.json.gz). Compra no candle **2026-11-21T13:00:00Z**; venda no candle **2026-11-24T02:00:00Z**. Motivo da saída: `sinal_oposto`.

```math
j_b=81073,\quad e=81074,\quad j_s=81134,\quad x=81135,\quad \operatorname{offset}=79597.
```

**Sinal e indicador da compra.**

```math
\max_{81054\leq i\leq 81073}H_i=59584{,}02,\qquad P_{\mathrm{stop},81073}=59584{,}02+0=59584{,}02
```

**Sinal e indicador da venda.**

```math
\min_{81115\leq i\leq 81134}L_i=60763{,}39,\qquad P_{\mathrm{stop},81134}=60763{,}39-0=60763{,}39
```

**Preços de referência e efetivos.**

```math
H_{81074}=60930{,}54\geq 59584{,}02,\quad P_{\mathrm{ref},b}=\max(58865{,}52,59584{,}02)=59584{,}02.
```

```math
L_{81135}=60072{,}95\leq 60763{,}39,\quad P_{\mathrm{ref},s}=\min(61090{,}84,60763{,}39)=60763{,}39.
```

```math
P_b=59584{,}02\times1{,}0005\approx 59613{,}81201,\qquad P_s=60763{,}39\times0{,}9995\approx 60733{,}008305.
```

**Quantidade, taxas e resultado líquido.** O caixa é o saldo imediatamente anterior à compra nesta sessão.

```math
B^-=8050{,}90772364,\qquad \mathcal{B}=0{,}95\times 8050{,}90772364\approx 7648{,}36233746.
```

```math
q=0{,}00001\left\lfloor\frac{7648{,}36233746}{59613{,}81201\times1{,}001\times0{,}00001}\right\rfloor=0{,}12817\ \mathrm{BTC}.
```

```math
F_b=0{,}12817\times 59613{,}81201\times0{,}001\approx 7{,}64070229,\quad K=0{,}12817\times 59613{,}81201\times1{,}001\approx 7648{,}34298761.
```

```math
F_s=0{,}12817\times 60733{,}008305\times0{,}001\approx 7{,}78414967,\quad \operatorname{Receita}_{\mathrm{liq}}=0{,}12817\times 60733{,}008305\times0{,}999\approx 7776{,}36552478.
```

```math
\Pi=7776{,}36552478-7648{,}34298761\approx 128{,}0225\ \mathrm{USDT},\qquad r_{\mathrm{op}}=100\frac{128{,}02253717}{7648{,}34298761}\approx 1{,}6739\%.
```

<a id="exemplo-numerico-17"></a>

### 17 — Rob Booker — ADX breakout

Referência: [exemplo no relatório](relatorio_23_estrategias_tradingview.md#estrategia-17) e [dados do exemplo](data/17-rob-booker-adx-breakout-exemplo.json).

Sessão **2026Q3**; [cálculo integral da sessão](calculos/busca-trimestral/17-rob-booker-adx-breakout/2026Q3-completo.json.gz). Compra no candle **2026-09-18T04:00:00Z**; venda no candle **2026-09-27T23:00:00Z**. Motivo da saída: `sinal_oposto`.

```math
j_b=79528,\quad e=79529,\quad j_s=79763,\quad x=79764,\quad \operatorname{offset}=77389.
```

**Sinal e indicador da compra.**
ADX14 no sinal: $12{,}82899099$. A caixa pode permanecer congelada após sair da condição de ADX baixo.

```math
76988{,}3\leq 77179{,}47,\qquad 77383{,}47>77179{,}47
```

**Sinal e indicador da venda.**
ADX14 no sinal: $12{,}69840639$. A caixa pode permanecer congelada após sair da condição de ADX baixo.

```math
84688{,}07\geq 84281{,}84,\qquad 84195{,}27<84305{,}35
```

**Preços de referência e efetivos.**

```math
P_{\mathrm{ref},b}=O_{79529}=77383{,}47.
```

```math
P_{\mathrm{ref},s}=O_{79764}=84195{,}27.
```

```math
P_b=77383{,}47\times1{,}0005\approx 77422{,}161735,\qquad P_s=84195{,}27\times0{,}9995\approx 84153{,}172365.
```

**Quantidade, taxas e resultado líquido.** O caixa é o saldo imediatamente anterior à compra nesta sessão.

```math
B^-=10297{,}1273485,\qquad \mathcal{B}=0{,}95\times 10297{,}1273485\approx 9782{,}27098108.
```

```math
q=0{,}00001\left\lfloor\frac{9782{,}27098108}{77422{,}161735\times1{,}001\times0{,}00001}\right\rfloor=0{,}12622\ \mathrm{BTC}.
```

```math
F_b=0{,}12622\times 77422{,}161735\times0{,}001\approx 9{,}77222525,\quad K=0{,}12622\times 77422{,}161735\times1{,}001\approx 9781{,}99747945.
```

```math
F_s=0{,}12622\times 84153{,}172365\times0{,}001\approx 10{,}62181342,\quad \operatorname{Receita}_{\mathrm{liq}}=0{,}12622\times 84153{,}172365\times0{,}999\approx 10611{,}19160249.
```

```math
\Pi=10611{,}19160249-9781{,}99747945\approx 829{,}1941\ \mathrm{USDT},\qquad r_{\mathrm{op}}=100\frac{829{,}19412305}{9781{,}99747945}\approx 8{,}4767\%.
```

<a id="exemplo-numerico-18"></a>

### 18 — RSI strategy

Referência: [exemplo no relatório](relatorio_23_estrategias_tradingview.md#estrategia-18) e [dados do exemplo](data/18-rsi-strategy-exemplo.json).

Sessão **2026Q3**; [cálculo integral da sessão](calculos/busca-trimestral/18-rsi-strategy/2026Q3-completo.json.gz). Compra no candle **2026-09-28T11:00:00Z**; venda no candle **2026-09-30T14:00:00Z**. Motivo da saída: `sinal_oposto`.

```math
j_b=79775,\quad e=79776,\quad j_s=79826,\quad x=79827,\quad \operatorname{offset}=77389.
```

**Sinal e indicador da compra.**

```math
RSI_{14,79775}=100-\frac{100}{1+64{,}37746817/127{,}42695173}\approx 33{,}56412131
```

```math
25{,}39629893\leq 30,\qquad 33{,}56412131>30
```

**Sinal e indicador da venda.**

```math
RSI_{14,79826}=100-\frac{100}{1+192{,}19566945/121{,}61341711}\approx 61{,}2460498
```

```math
71{,}93053205\geq 70,\qquad 61{,}2460498<70
```

**Preços de referência e efetivos.**

```math
P_{\mathrm{ref},b}=O_{79776}=82960{,}01.
```

```math
P_{\mathrm{ref},s}=O_{79827}=84637{,}74.
```

```math
P_b=82960{,}01\times1{,}0005\approx 83001{,}490005,\qquad P_s=84637{,}74\times0{,}9995\approx 84595{,}42113.
```

**Quantidade, taxas e resultado líquido.** O caixa é o saldo imediatamente anterior à compra nesta sessão.

```math
B^-=11896{,}21107147,\qquad \mathcal{B}=0{,}95\times 11896{,}21107147\approx 11301{,}4005179.
```

```math
q=0{,}00001\left\lfloor\frac{11301{,}4005179}{83001{,}490005\times1{,}001\times0{,}00001}\right\rfloor=0{,}13602\ \mathrm{BTC}.
```

```math
F_b=0{,}13602\times 83001{,}490005\times0{,}001\approx 11{,}28986267,\quad K=0{,}13602\times 83001{,}490005\times1{,}001\approx 11301{,}15253315.
```

```math
F_s=0{,}13602\times 84595{,}42113\times0{,}001\approx 11{,}50666918,\quad \operatorname{Receita}_{\mathrm{liq}}=0{,}13602\times 84595{,}42113\times0{,}999\approx 11495{,}16251292.
```

```math
\Pi=11495{,}16251292-11301{,}15253315\approx 194{,}0100\ \mathrm{USDT},\qquad r_{\mathrm{op}}=100\frac{194{,}00997977}{11301{,}15253315}\approx 1{,}7167\%.
```

<a id="exemplo-numerico-19"></a>

### 19 — Stochastic slow strategy

Referência: [exemplo no relatório](relatorio_23_estrategias_tradingview.md#estrategia-19) e [dados do exemplo](data/19-stochastic-slow-strategy-exemplo.json).

Sessão **2026Q4**; [cálculo integral da sessão](calculos/busca-trimestral/19-stochastic-slow-strategy/2026Q4-completo.json.gz). Compra no candle **2026-11-22T08:00:00Z**; venda no candle **2026-11-22T13:00:00Z**. Motivo da saída: `sinal_oposto`.

```math
j_b=81092,\quad e=81093,\quad j_s=81097,\quad x=81098,\quad \operatorname{offset}=79597.
```

**Sinal e indicador da compra.**

```math
R_{81092}^{\mathrm{est}}=100\frac{59170{,}02-58768{,}51}{60568{,}01-58768{,}51}\approx 22{,}31230897
```

```math
\%K_{81092}=\frac{8{,}65518199+21{,}75604335+22{,}31230897}{3}\approx 17{,}57451144
```

```math
\%D_{81092}=\frac{11{,}24538142+14{,}38898631+17{,}57451144}{3}\approx 14{,}40295972
```

```math
14{,}38898631\leq 14{,}8542495,\qquad 17{,}57451144>14{,}40295972
```

```math
\%K_{81092}=17{,}57451144<20
```

**Sinal e indicador da venda.**

```math
R_{81097}^{\mathrm{est}}=100\frac{60852{,}29-58768{,}51}{61669{,}99-58768{,}51}\approx 71{,}8178309
```

```math
\%K_{81097}=\frac{81{,}16785342+88{,}35073342+71{,}8178309}{3}\approx 80{,}44547258
```

```math
\%D_{81097}=\frac{76{,}34880935+86{,}69133872+80{,}44547258}{3}\approx 81{,}16187355
```

```math
86{,}69133872\geq 73{,}25681421,\qquad 80{,}44547258<81{,}16187355
```

```math
\%K_{81097}=80{,}44547258>80
```

**Preços de referência e efetivos.**

```math
P_{\mathrm{ref},b}=O_{81093}=59170{,}03.
```

```math
P_{\mathrm{ref},s}=O_{81098}=60852{,}29.
```

```math
P_b=59170{,}03\times1{,}0005\approx 59199{,}615015,\qquad P_s=60852{,}29\times0{,}9995\approx 60821{,}863855.
```

**Quantidade, taxas e resultado líquido.** O caixa é o saldo imediatamente anterior à compra nesta sessão.

```math
B^-=8363{,}22507074,\qquad \mathcal{B}=0{,}95\times 8363{,}22507074\approx 7945{,}0638172.
```

```math
q=0{,}00001\left\lfloor\frac{7945{,}0638172}{59199{,}615015\times1{,}001\times0{,}00001}\right\rfloor=0{,}13407\ \mathrm{BTC}.
```

```math
F_b=0{,}13407\times 59199{,}615015\times0{,}001\approx 7{,}93689239,\quad K=0{,}13407\times 59199{,}615015\times1{,}001\approx 7944{,}82927745.
```

```math
F_s=0{,}13407\times 60821{,}863855\times0{,}001\approx 8{,}15438729,\quad \operatorname{Receita}_{\mathrm{liq}}=0{,}13407\times 60821{,}863855\times0{,}999\approx 8146{,}23289975.
```

```math
\Pi=8146{,}23289975-7944{,}82927745\approx 201{,}4036\ \mathrm{USDT},\qquad r_{\mathrm{op}}=100\frac{201{,}40362231}{7944{,}82927745}\approx 2{,}5350\%.
```

<a id="exemplo-numerico-20"></a>

### 20 — Supertrend strategy

Referência: [exemplo no relatório](relatorio_23_estrategias_tradingview.md#estrategia-20) e [dados do exemplo](data/20-supertrend-strategy-exemplo.json).

Sessão **2026Q4**; [cálculo integral da sessão](calculos/busca-trimestral/20-supertrend-strategy/2026Q4-completo.json.gz). Compra no candle **2026-11-21T13:00:00Z**; venda no candle **2026-11-24T02:00:00Z**. Motivo da saída: `sinal_oposto`.

```math
j_b=81073,\quad e=81074,\quad j_s=81134,\quad x=81135,\quad \operatorname{offset}=79597.
```

**Sinal e indicador da compra.**

```math
HL2_{81073}=\frac{59175+58140}{2}=58657{,}5,\qquad ATR_{10,81073}=915{,}82109296
```

```math
U_{81073}^0=58657{,}5+3\times 915{,}82109296\approx 61404{,}96327887,\quad L_{81073}^0=58657{,}5-3\times 915{,}82109296\approx 55910{,}03672113
```

```math
z_{81072}=-1,\quad z_{81073}=1,\quad ST_{81073}=55910{,}03672113
```

As bandas básicas passam pela continuidade recursiva antes de definir o estado; o valor de ST acima é a banda final ativa.

**Sinal e indicador da venda.**

```math
HL2_{81134}=\frac{61682{,}01+61070{,}59}{2}=61376{,}3,\qquad ATR_{10,81134}=658{,}94333515
```

```math
U_{81134}^0=61376{,}3+3\times 658{,}94333515\approx 63353{,}13000546,\quad L_{81134}^0=61376{,}3-3\times 658{,}94333515\approx 59399{,}46999454
```

```math
z_{81133}=1,\quad z_{81134}=-1,\quad ST_{81134}=63200{,}46111718
```

As bandas básicas passam pela continuidade recursiva antes de definir o estado; o valor de ST acima é a banda final ativa.

**Preços de referência e efetivos.**

```math
P_{\mathrm{ref},b}=O_{81074}=58865{,}52.
```

```math
P_{\mathrm{ref},s}=O_{81135}=61090{,}84.
```

```math
P_b=58865{,}52\times1{,}0005\approx 58894{,}95276,\qquad P_s=61090{,}84\times0{,}9995\approx 61060{,}29458.
```

**Quantidade, taxas e resultado líquido.** O caixa é o saldo imediatamente anterior à compra nesta sessão.

```math
B^-=8195{,}20539311,\qquad \mathcal{B}=0{,}95\times 8195{,}20539311\approx 7785{,}44512346.
```

```math
q=0{,}00001\left\lfloor\frac{7785{,}44512346}{58894{,}95276\times1{,}001\times0{,}00001}\right\rfloor=0{,}13205\ \mathrm{BTC}.
```

```math
F_b=0{,}13205\times 58894{,}95276\times0{,}001\approx 7{,}77707851,\quad K=0{,}13205\times 58894{,}95276\times1{,}001\approx 7784{,}85559047.
```

```math
F_s=0{,}13205\times 61060{,}29458\times0{,}001\approx 8{,}0630119,\quad \operatorname{Receita}_{\mathrm{liq}}=0{,}13205\times 61060{,}29458\times0{,}999\approx 8054{,}94888739.
```

```math
\Pi=8054{,}94888739-7784{,}85559047\approx 270{,}0933\ \mathrm{USDT},\qquad r_{\mathrm{op}}=100\frac{270{,}09329692}{7784{,}85559047}\approx 3{,}4695\%.
```

<a id="exemplo-numerico-21"></a>

### 21 — Technical ratings strategy

Referência: [exemplo no relatório](relatorio_23_estrategias_tradingview.md#estrategia-21) e [dados do exemplo](data/21-technical-ratings-strategy-exemplo.json).

Sessão **2026Q4**; [cálculo integral da sessão](calculos/busca-trimestral/21-technical-ratings-strategy/2026Q4-completo.json.gz). Compra no candle **2026-11-22T17:00:00Z**; venda no candle **2026-11-23T15:00:00Z**. Motivo da saída: `stop_gap`.

```math
j_b=81101,\quad e=81102,\quad j_s=\text{não se aplica},\quad x=81124,\quad \operatorname{offset}=79597.
```

**Sinal e indicador da compra.**

```math
R_{81101}^{\mathrm{MAs}}=\frac{12-2+0\times 1}{15}=0{,}66666667>0{,}5
```

São 12 votos compradores, 2 vendedores e 1 neutros.

**Saída pelo stop com gap.** O ATR14 do sinal de compra fica congelado. A maior máxima considera somente barras até a anterior à saída; a máxima do candle de saída não atualiza retroativamente a proteção.

```math
A_\star=624{,}70252075,\qquad S_{\mathrm{inicial}}=61283{,}096235-3\times 624{,}70252075\approx 59408{,}98867276.
```

```math
P_{\mathrm{ativa}}=61283{,}096235+5\times 624{,}70252075\approx 64406{,}60883874,\qquad M_{81123}^{\mathrm{pos}}=64603{,}12.
```

```math
T_{81124}=64603{,}12-2\times 624{,}70252075\approx 63353{,}7149585,\qquad S_{81124}=\max(59408{,}98867276,63353{,}7149585)=63353{,}7149585.
```

```math
O_{81124}=62892{,}41<63353{,}7149585=S_{81124}\quad\Longrightarrow\quad P_{\mathrm{ref},s}=62892{,}41.
```

**Preços de referência e efetivos.**

```math
P_{\mathrm{ref},b}=O_{81102}=61252{,}47.
```

```math
P_b=61252{,}47\times1{,}0005\approx 61283{,}096235,\qquad P_s=62892{,}41\times0{,}9995\approx 62860{,}963795.
```

**Quantidade, taxas e resultado líquido.** O caixa é o saldo imediatamente anterior à compra nesta sessão.

```math
B^-=8606{,}33727712,\qquad \mathcal{B}=0{,}95\times 8606{,}33727712\approx 8176{,}02041326.
```

```math
q=0{,}00001\left\lfloor\frac{8176{,}02041326}{61283{,}096235\times1{,}001\times0{,}00001}\right\rfloor=0{,}13328\ \mathrm{BTC}.
```

```math
F_b=0{,}13328\times 61283{,}096235\times0{,}001\approx 8{,}16781107,\quad K=0{,}13328\times 61283{,}096235\times1{,}001\approx 8175{,}97887727.
```

```math
F_s=0{,}13328\times 62860{,}963795\times0{,}001\approx 8{,}37810925,\quad \operatorname{Receita}_{\mathrm{liq}}=0{,}13328\times 62860{,}963795\times0{,}999\approx 8369{,}73114534.
```

```math
\Pi=8369{,}73114534-8175{,}97887727\approx 193{,}7523\ \mathrm{USDT},\qquad r_{\mathrm{op}}=100\frac{193{,}75226808}{8175{,}97887727}\approx 2{,}3698\%.
```

<a id="exemplo-numerico-22"></a>

### 22 — Two moving averages crossover

Referência: [exemplo no relatório](relatorio_23_estrategias_tradingview.md#estrategia-22) e [dados do exemplo](data/22-two-moving-averages-crossover-exemplo.json).

Sessão **2026Q4**; [cálculo integral da sessão](calculos/busca-trimestral/22-two-moving-averages-crossover/2026Q4-completo.json.gz). Compra no candle **2026-11-22T14:00:00Z**; venda no candle **2026-11-24T00:00:00Z**. Motivo da saída: `sinal_oposto`.

```math
j_b=81098,\quad e=81099,\quad j_s=81132,\quad x=81133,\quad \operatorname{offset}=79597.
```

**Sinal e indicador da compra.**

```math
\operatorname{SMA}_{9,81098}=\frac{541705{,}39}{9}\approx 60189{,}48777778
```

```math
\operatorname{SMA}_{18,81098}=\frac{1081504{,}93}{18}\approx 60083{,}60722222
```

```math
60030{,}99888889\leq 60062{,}72944444,\qquad 60189{,}48777778>60083{,}60722222
```

**Sinal e indicador da venda.**

```math
\operatorname{SMA}_{9,81132}=\frac{554552{,}33}{9}\approx 61616{,}92555556
```

```math
\operatorname{SMA}_{18,81132}=\frac{1111368{,}02}{18}\approx 61742{,}66777778
```

```math
61797{,}41777778\geq 61765{,}69611111,\qquad 61616{,}92555556<61742{,}66777778
```

**Preços de referência e efetivos.**

```math
P_{\mathrm{ref},b}=O_{81099}=60739{,}82.
```

```math
P_{\mathrm{ref},s}=O_{81133}=61270{,}92.
```

```math
P_b=60739{,}82\times1{,}0005\approx 60770{,}18991,\qquad P_s=61270{,}92\times0{,}9995\approx 61240{,}28454.
```

**Quantidade, taxas e resultado líquido.** O caixa é o saldo imediatamente anterior à compra nesta sessão.

```math
B^-=7224{,}06998544,\qquad \mathcal{B}=0{,}95\times 7224{,}06998544\approx 6862{,}86648617.
```

```math
q=0{,}00001\left\lfloor\frac{6862{,}86648617}{60770{,}18991\times1{,}001\times0{,}00001}\right\rfloor=0{,}11281\ \mathrm{BTC}.
```

```math
F_b=0{,}11281\times 60770{,}18991\times0{,}001\approx 6{,}85548512,\quad K=0{,}11281\times 60770{,}18991\times1{,}001\approx 6862{,}34060887.
```

```math
F_s=0{,}11281\times 61240{,}28454\times0{,}001\approx 6{,}9085165,\quad \operatorname{Receita}_{\mathrm{liq}}=0{,}11281\times 61240{,}28454\times0{,}999\approx 6901{,}60798246.
```

```math
\Pi=6901{,}60798246-6862{,}34060887\approx 39{,}2674\ \mathrm{USDT},\qquad r_{\mathrm{op}}=100\frac{39{,}26737359}{6862{,}34060887}\approx 0{,}5722\%.
```

<a id="exemplo-numerico-23"></a>

### 23 — Volatility expansion-close strategy

Referência: [exemplo no relatório](relatorio_23_estrategias_tradingview.md#estrategia-23) e [dados do exemplo](data/23-volatility-expansion-close-strategy-exemplo.json).

Sessão **2026Q4**; [cálculo integral da sessão](calculos/busca-trimestral/23-volatility-expansion-close-strategy/2026Q4-completo.json.gz). Compra no candle **2026-11-23T13:00:00Z**; venda no candle **2026-11-23T14:00:00Z**. Motivo da saída: `sinal_oposto`.

```math
j_b=81121,\quad e=81122,\quad j_s=81122,\quad x=81123,\quad \operatorname{offset}=79597.
```

**Sinal e indicador da compra.**

```math
v_{81121}=0{,}75\times\frac{1970{,}43}{5}\approx 295{,}5645
```

```math
VE_{81121}^{+}=61328{,}67+295{,}5645\approx 61624{,}2345
```

**Sinal e indicador da venda.**

```math
v_{81122}=0{,}75\times\frac{4340{,}48}{5}\approx 651{,}072
```

```math
VE_{81122}^{-}=63840{,}95-651{,}072\approx 63189{,}878
```

**Preços de referência e efetivos.**

```math
H_{81122}=63898{,}99\geq 61624{,}2345,\quad P_{\mathrm{ref},b}=\max(61326{,}2,61624{,}2345)=61624{,}2345.
```

```math
L_{81123}=62623{,}33\leq 63189{,}878,\quad P_{\mathrm{ref},s}=\min(63840{,}95,63189{,}878)=63189{,}878.
```

```math
P_b=61624{,}2345\times1{,}0005\approx 61655{,}04661725,\qquad P_s=63189{,}878\times0{,}9995\approx 63158{,}283061.
```

**Quantidade, taxas e resultado líquido.** O caixa é o saldo imediatamente anterior à compra nesta sessão.

```math
B^-=6640{,}68288552,\qquad \mathcal{B}=0{,}95\times 6640{,}68288552\approx 6308{,}64874125.
```

```math
q=0{,}00001\left\lfloor\frac{6308{,}64874125}{61655{,}04661725\times1{,}001\times0{,}00001}\right\rfloor=0{,}10221\ \mathrm{BTC}.
```

```math
F_b=0{,}10221\times 61655{,}04661725\times0{,}001\approx 6{,}30176231,\quad K=0{,}10221\times 61655{,}04661725\times1{,}001\approx 6308{,}06407706.
```

```math
F_s=0{,}10221\times 63158{,}283061\times0{,}001\approx 6{,}45540811,\quad \operatorname{Receita}_{\mathrm{liq}}=0{,}10221\times 63158{,}283061\times0{,}999\approx 6448{,}95270355.
```

```math
\Pi=6448{,}95270355-6308{,}06407706\approx 140{,}8886\ \mathrm{USDT},\qquad r_{\mathrm{op}}=100\frac{140{,}88862649}{6308{,}06407706}\approx 2{,}2335\%.
```

## Seleção e limitações

A simulação começa no passado com 10.000 USDT independentes por estratégia e reinveste conforme o caixa. Não há capital novo anual nem reposição a cada trade. Separadamente, a busca de exemplos usa sessões trimestrais independentes, iniciadas com 10.000 USDT e até 240 barras anteriores para aquecimento. Busca do trimestre mais recente para o mais antigo e para no primeiro com uma operação naturalmente encerrada e lucrativa; dentro dele escolhe a saída lucrativa mais recente. O teste contínuo permanece integral e não fornece necessariamente o exemplo escolhido. Liquidações por lacuna e fim da amostra são excluídas dessa seleção, mas permanecem na contabilidade. Cada índice escolhido pode ser conferido em `resumo_resultados.json`, no arquivo `NN-…-busca.json` e no anexo da sessão em `calculos/busca-trimestral/`. Nos anexos trimestrais, some `global_bar_offset` ao índice local para chegar ao índice do histórico completo:

```math
i_{\mathrm{global}}=i_{\mathrm{local}}+\operatorname{global\_bar\_offset}.
```

Períodos sem vencedor também são preservados. Um teste trimestral inicia sem BTC, não transporta posições de outro trimestre e não equivale a continuar uma carteira anterior. O primeiro trimestre disponível pode não ter 240 barras anteriores e usa 240 barras iniciais para aquecimento.

O período exato aparece no relatório e em `data/origem_dados.json`. A lista de lacunas distingue uma falha real de continuidade de um preço inventado. Os arquivos mensais são conferidos pelo SHA-256 publicado. O complemento do último mês é uma resposta da API, sem CHECKSUM publicado equivalente; a integridade local do pacote é registrada no manifesto.

Não há reconstrução de trades individuais, livro de ofertas, latência, ordens parcialmente preenchidas, liquidez disponível, descontos BNB, tarifas históricas da conta, tributação, empréstimos ou funding. Tick, step e mínimo são hipóteses fixas, não filtros históricos verificados. O motor não limita a participação no volume. Esses limites impedem chamar a execução de “resultado real de negociação”, ainda que todos os candles sejam reais.

## Reprodução e validação

Execute os comandos a partir da pasta `relatorio_23_estrategias_tradingview`, com Python 3.11+ e as bibliotecas listadas em `requirements.txt`:

```bash
python3 -m pip install -r requirements.txt
python3 scripts/validar_pacote.py
python3 scripts/testar_motor.py
python3 scripts/gerar_relatorio.py
```

A geração é offline: usa os 111 arquivos ZIP mensais e o complemento de API já preservados em `fontes`. As configurações ficam no código e nos JSONs. Alterar parâmetros e executar novamente cria outro estudo; não confundir com o estudo entregue.

Para abrir os anexos em texto ou em uma planilha:

```bash
python3 scripts/descompactar_anexos.py
```

O arquivo `SHA256SUMS` descreve os bytes dos arquivos relacionados no manifesto. Nesta revisão, atualiza-se somente a entrada deste documento; os hashes dos dados e resultados permanecem preservados. Após alterações intencionais em arquivos relacionados, suas entradas precisam ser atualizadas para que `validar_pacote.py` aceite a nova edição. A descompactação pode criar arquivos adicionais que não constam no manifesto. Conversões de finais de linha entre CRLF e LF também alteram o SHA-256, mesmo sem mudar os valores de um CSV; a conferência exige os bytes da edição correspondente.
