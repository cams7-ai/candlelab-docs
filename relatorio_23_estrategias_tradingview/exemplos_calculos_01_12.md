# Exemplos numéricos das estratégias 01 a 12

**Contratos da aplicação atualizados em 09/12/2026:** 56 estratégias/componentes canônicos e oito aliases preservam os 64 contratos anteriores. As fichas 03 e 16 usam os executores canônicos de Bollinger Stop e Channel Breakout, com as configurações documentadas no relatório principal; os IDs antigos continuam aceitos. Veja [aliases e reprodução histórica](../docs/refatoracao_v0.4.0.md#estratégias-unificadas-e-compatibilidade). Fórmulas, operações e anexos desta edição não foram recalculados.

[Voltar à metodologia](metodologia_calculos.md)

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
j_b=81093,\quad e=81094,\quad j_s=81097,\quad x=81098,\quad \mathrm{offset}=79597.
```

**Sinal e indicador da compra.**

```math
C_{81093}=59800{,}04\gt O_{81093}=59170{,}03\gt C_{81092}=59170{,}02
```

**Sinal e indicador da venda.**

```math
C_{81097}=60852{,}29\lt O_{81097}=61062{,}73\lt C_{81096}=61062{,}74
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
F_s=0{,}13218\times 60821{,}863855\times0{,}001\approx 8{,}03943396,\quad \mathrm{Receita}_{\mathrm{liq}}=0{,}13218\times 60821{,}863855\times0{,}999\approx 8031{,}39453039.
```

```math
\Pi=8031{,}39453039-7916{,}22979332\approx 115{,}1647\ \mathrm{USDT},\qquad r_{\mathrm{op}}=100\frac{115{,}16473707}{7916{,}22979332}\approx 1{,}4548\%.
```

<a id="exemplo-numerico-02"></a>

### 02 — Bollinger Bands strategy

Referência: [exemplo no relatório](relatorio_23_estrategias_tradingview.md#estrategia-02) e [dados do exemplo](data/02-bollinger-bands-strategy-exemplo.json).

Sessão **2026Q4**; [cálculo integral da sessão](calculos/busca-trimestral/02-bollinger-bands-strategy/2026Q4-completo.json.gz). Compra no candle **2026-11-04T04:00:00Z**; venda no candle **2026-11-04T18:00:00Z**. Motivo da saída: `sinal_oposto`.

```math
j_b=80656,\quad e=80657,\quad j_s=80670,\quad x=80671,\quad \mathrm{offset}=79597.
```

**Sinal e indicador da compra.**

```math
BB_{80656}^{-}=77323{,}848-2\times 459{,}99569654\approx 76403{,}85660693
```

```math
76170{,}85\leq 76470{,}41732274,\qquad 76496{,}04\gt 76403{,}85660693
```

**Sinal e indicador da venda.**

```math
BB_{80670}^{+}=78240{,}955+2\times 1169{,}81419746\approx 80580{,}58339492
```

```math
80538{,}01\geq 80230{,}51217061,\qquad 80427{,}66\lt 80580{,}58339492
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
F_s=0{,}11814\times 80387{,}436175\times0{,}001\approx 9{,}49697171,\quad \mathrm{Receita}_{\mathrm{liq}}=0{,}11814\times 80387{,}436175\times0{,}999\approx 9487{,}474738.
```

```math
\Pi=9487{,}474738-9050{,}80373064\approx 436{,}6710\ \mathrm{USDT},\qquad r_{\mathrm{op}}=100\frac{436{,}67100736}{9050{,}80373064}\approx 4{,}8247\%.
```

<a id="exemplo-numerico-03"></a>

### 03 — Bollinger Bands strategy directed

Referência: [exemplo no relatório](relatorio_23_estrategias_tradingview.md#estrategia-03) e [dados do exemplo](data/03-bollinger-bands-strategy-directed-exemplo.json).

Sessão **2026Q4**; [cálculo integral da sessão](calculos/busca-trimestral/03-bollinger-bands-strategy-directed/2026Q4-completo.json.gz). Compra no candle **2026-11-04T04:00:00Z**; venda no candle **2026-11-04T18:00:00Z**. Motivo da saída: `sinal_oposto`.

```math
j_b=80656,\quad e=80657,\quad j_s=80670,\quad x=80671,\quad \mathrm{offset}=79597.
```

**Sinal e indicador da compra.**

```math
BB_{80656}^{-}=77323{,}848-2\times 459{,}99569654\approx 76403{,}85660693
```

```math
76170{,}85\leq 76470{,}41732274,\qquad 76496{,}04\gt 76403{,}85660693
```

**Sinal e indicador da venda.**

```math
BB_{80670}^{+}=78240{,}955+2\times 1169{,}81419746\approx 80580{,}58339492
```

```math
80538{,}01\geq 80230{,}51217061,\qquad 80427{,}66\lt 80580{,}58339492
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
F_s=0{,}11814\times 80387{,}436175\times0{,}001\approx 9{,}49697171,\quad \mathrm{Receita}_{\mathrm{liq}}=0{,}11814\times 80387{,}436175\times0{,}999\approx 9487{,}474738.
```

```math
\Pi=9487{,}474738-9050{,}80373064\approx 436{,}6710\ \mathrm{USDT},\qquad r_{\mathrm{op}}=100\frac{436{,}67100736}{9050{,}80373064}\approx 4{,}8247\%.
```

<a id="exemplo-numerico-04"></a>

### 04 — Channel breakout strategy

Referência: [exemplo no relatório](relatorio_23_estrategias_tradingview.md#estrategia-04) e [dados do exemplo](data/04-channel-breakout-strategy-exemplo.json).

Sessão **2026Q4**; [cálculo integral da sessão](calculos/busca-trimestral/04-channel-breakout-strategy/2026Q4-completo.json.gz). Compra no candle **2026-11-22T08:00:00Z**; venda no candle **2026-11-23T02:00:00Z**. Motivo da saída: `sinal_oposto`.

```math
j_b=81092,\quad e=81093,\quad j_s=81110,\quad x=81111,\quad \mathrm{offset}=79597.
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
F_s=0{,}12783\times 60743{,}163225\times0{,}001\approx 7{,}76479856,\quad \mathrm{Receita}_{\mathrm{liq}}=0{,}12783\times 60743{,}163225\times0{,}999\approx 7757{,}0337565.
```

```math
\Pi=7757{,}0337565-7638{,}80913499\approx 118{,}2246\ \mathrm{USDT},\qquad r_{\mathrm{op}}=100\frac{118{,}2246215}{7638{,}80913499}\approx 1{,}5477\%.
```

<a id="exemplo-numerico-05"></a>

### 05 — Consecutive up/down strategy

Referência: [exemplo no relatório](relatorio_23_estrategias_tradingview.md#estrategia-05) e [dados do exemplo](data/05-consecutive-up-down-strategy-exemplo.json).

Sessão **2026Q4**; [cálculo integral da sessão](calculos/busca-trimestral/05-consecutive-up-down-strategy/2026Q4-completo.json.gz). Compra no candle **2026-11-22T23:00:00Z**; venda no candle **2026-11-23T12:00:00Z**. Motivo da saída: `sinal_oposto`.

```math
j_b=81107,\quad e=81108,\quad j_s=81120,\quad x=81121,\quad \mathrm{offset}=79597.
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
F_s=0{,}11574\times 61395{,}296995\times0{,}001\approx 7{,}10589167,\quad \mathrm{Receita}_{\mathrm{liq}}=0{,}11574\times 61395{,}296995\times0{,}999\approx 7098{,}78578253.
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
j_b=81070,\quad e=81071,\quad j_s=81095,\quad x=81096,\quad \mathrm{offset}=79597.
```

**Sinal e indicador da compra.**

```math
H_{81070}=58128{,}01\lt 58142=H_{81069},\quad L_{81070}=57769{,}25\gt 57381{,}45=L_{81069}
```

```math
C_{81070}=58029{,}6\gt 57805{,}51=O_{81070}
```

**Sinal e indicador da venda.**

```math
H_{81095}=61279{,}9\lt 61365{,}24=H_{81094},\quad L_{81095}=60702{,}15\gt 59659{,}13=L_{81094}
```

```math
C_{81095}=60876{,}22\lt 61122{,}98=O_{81095}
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
F_s=0{,}11721\times 60845{,}78189\times0{,}001\approx 7{,}1317341,\quad \mathrm{Receita}_{\mathrm{liq}}=0{,}11721\times 60845{,}78189\times0{,}999\approx 7124{,}60236123.
```

```math
\Pi=7124{,}60236123-6811{,}85411709\approx 312{,}7482\ \mathrm{USDT},\qquad r_{\mathrm{op}}=100\frac{312{,}74824414}{6811{,}85411709}\approx 4{,}5912\%.
```

<a id="exemplo-numerico-08"></a>

### 08 — Keltner channels strategy

Referência: [exemplo no relatório](relatorio_23_estrategias_tradingview.md#estrategia-08) e [dados do exemplo](data/08-keltner-channels-strategy-exemplo.json).

Sessão **2026Q4**; [cálculo integral da sessão](calculos/busca-trimestral/08-keltner-channels-strategy/2026Q4-completo.json.gz). Compra no candle **2026-10-19T00:00:00Z**; venda no candle **2026-10-22T03:00:00Z**. Motivo da saída: `sinal_oposto`.

```math
j_b=80268,\quad e=80269,\quad j_s=80343,\quad x=80344,\quad \mathrm{offset}=79597.
```

**Sinal e indicador da compra.**

```math
KC_{80268}^{+}=81496{,}01205581+1{,}5\times 343{,}1195827\approx 82010{,}69142986
```

```math
81763{,}76\leq 81914{,}73613811,\qquad 82116\gt 82010{,}69142986
```

**Sinal e indicador da venda.**

```math
KC_{80343}^{-}=83847{,}40645234-1{,}5\times 477{,}11084617\approx 83131{,}74018308
```

```math
83403{,}66\geq 83266{,}6537037,\qquad 82916{,}91\lt 83131{,}74018308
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
F_s=0{,}10825\times 82875{,}451545\times0{,}001\approx 8{,}97126763,\quad \mathrm{Receita}_{\mathrm{liq}}=0{,}10825\times 82875{,}451545\times0{,}999\approx 8962{,}29636212.
```

```math
\Pi=8962{,}29636212-8902{,}39503003\approx 59{,}9013\ \mathrm{USDT},\qquad r_{\mathrm{op}}=100\frac{59{,}90133209}{8902{,}39503003}\approx 0{,}6729\%.
```

<a id="exemplo-numerico-09"></a>

### 09 — MACD strategy

Referência: [exemplo no relatório](relatorio_23_estrategias_tradingview.md#estrategia-09) e [dados do exemplo](data/09-macd-strategy-exemplo.json).

Sessão **2026Q4**; [cálculo integral da sessão](calculos/busca-trimestral/09-macd-strategy/2026Q4-completo.json.gz). Compra no candle **2026-11-21T09:00:00Z**; venda no candle **2026-11-22T04:00:00Z**. Motivo da saída: `sinal_oposto`.

```math
j_b=81069,\quad e=81070,\quad j_s=81088,\quad x=81089,\quad \mathrm{offset}=79597.
```

**Sinal e indicador da compra.**

```math
MACD_{81069}=58030{,}93619804-59106{,}36276434\approx -1075{,}4265663
```

```math
\mathrm{Hist}_{81069}=-1075{,}4265663--1090{,}25191094\approx 14{,}82534464
```

```math
-44{,}55097706\leq 0,\qquad 14{,}82534464\gt 0
```

**Sinal e indicador da venda.**

```math
MACD_{81088}=59832{,}31342064-59696{,}04567257\approx 136{,}26774807
```

```math
\mathrm{Hist}_{81088}=136{,}26774807-137{,}78413156\approx -1{,}51638348
```

```math
57{,}09807059\geq 0,\qquad -1{,}51638348\lt 0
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
F_s=0{,}11309\times 59330{,}310005\times0{,}001\approx 6{,}70966476,\quad \mathrm{Receita}_{\mathrm{liq}}=0{,}11309\times 59330{,}310005\times0{,}999\approx 6702{,}95509371.
```

```math
\Pi=6702{,}95509371-6547{,}0342322\approx 155{,}9209\ \mathrm{USDT},\qquad r_{\mathrm{op}}=100\frac{155{,}92086151}{6547{,}0342322}\approx 2{,}3815\%.
```

<a id="exemplo-numerico-10"></a>

### 10 — Momentum strategy

Referência: [exemplo no relatório](relatorio_23_estrategias_tradingview.md#estrategia-10) e [dados do exemplo](data/10-momentum-strategy-exemplo.json).

Sessão **2026Q4**; [cálculo integral da sessão](calculos/busca-trimestral/10-momentum-strategy/2026Q4-completo.json.gz). Compra no candle **2026-11-22T23:00:00Z**; venda no candle **2026-11-23T19:00:00Z**. Motivo da saída: `sinal_oposto`.

```math
j_b=81107,\quad e=81108,\quad j_s=81127,\quad x=81128,\quad \mathrm{offset}=79597.
```

**Sinal e indicador da compra.**

```math
M_{81107}=61115{,}08-60876{,}22\approx 238{,}86\gt 0
```

```math
A_{81107}=238{,}86-(-166{,}12)\approx 404{,}98\gt 0
```

```math
P_{\mathrm{stop},81107}=61115{,}09+0{,}01=61115{,}1
```

**Sinal e indicador da venda.**

```math
M_{81127}=61375{,}96-61474\approx -98{,}04\lt 0
```

```math
A_{81127}=-98{,}04-(-11{,}26)\approx -86{,}78\lt 0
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
F_s=0{,}11359\times 61285{,}12211\times0{,}001\approx 6{,}96137702,\quad \mathrm{Receita}_{\mathrm{liq}}=0{,}11359\times 61285{,}12211\times0{,}999\approx 6954{,}41564345.
```

```math
\Pi=6954{,}41564345-6952{,}48077635\approx 1{,}9349\ \mathrm{USDT},\qquad r_{\mathrm{op}}=100\frac{1{,}93486711}{6952{,}48077635}\approx 0{,}0278\%.
```

<a id="exemplo-numerico-11"></a>

### 11 — Moving average crossover

Referência: [exemplo no relatório](relatorio_23_estrategias_tradingview.md#estrategia-11) e [dados do exemplo](data/11-moving-average-crossover-exemplo.json).

Sessão **2026Q4**; [cálculo integral da sessão](calculos/busca-trimestral/11-moving-average-crossover/2026Q4-completo.json.gz). Compra no candle **2026-11-21T09:00:00Z**; venda no candle **2026-11-22T03:00:00Z**. Motivo da saída: `sinal_oposto`.

```math
j_b=81069,\quad e=81070,\quad j_s=81087,\quad x=81088,\quad \mathrm{offset}=79597.
```

**Sinal e indicador da compra.**

```math
C_{81067}=58066{,}71\gt 57964{,}41777778=\mathrm{SMA}_{9,81067}
```

```math
C_{81068}=57997\gt 57834{,}02222222=\mathrm{SMA}_{9,81068}
```

```math
C_{81069}=57805{,}52\gt 57706{,}69=\mathrm{SMA}_{9,81069}
```

**Sinal e indicador da venda.**

```math
C_{81085}=60210{,}06\lt 60242{,}64888889=\mathrm{SMA}_{9,81085}
```

```math
C_{81086}=60112{,}92\lt 60248{,}85=\mathrm{SMA}_{9,81086}
```

```math
C_{81087}=59498{,}58\lt 60183{,}91444444=\mathrm{SMA}_{9,81087}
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
F_s=0{,}12959\times 59468{,}820715\times0{,}001\approx 7{,}70656448,\quad \mathrm{Receita}_{\mathrm{liq}}=0{,}12959\times 59468{,}820715\times0{,}999\approx 7698{,}85791198.
```

```math
\Pi=7698{,}85791198-7502{,}25631047\approx 196{,}6016\ \mathrm{USDT},\qquad r_{\mathrm{op}}=100\frac{196{,}60160151}{7502{,}25631047}\approx 2{,}6206\%.
```

<a id="exemplo-numerico-12"></a>

### 12 — Outside bar strategy

Referência: [exemplo no relatório](relatorio_23_estrategias_tradingview.md#estrategia-12) e [dados do exemplo](data/12-outside-bar-strategy-exemplo.json).

Sessão **2026Q4**; [cálculo integral da sessão](calculos/busca-trimestral/12-outside-bar-strategy/2026Q4-completo.json.gz). Compra no candle **2026-11-22T21:00:00Z**; venda no candle **2026-11-23T12:00:00Z**. Motivo da saída: `sinal_oposto`.

```math
j_b=81105,\quad e=81106,\quad j_s=81120,\quad x=81121,\quad \mathrm{offset}=79597.
```

**Sinal e indicador da compra.**

```math
H_{81105}=60977{,}78\gt 60787{,}63=H_{81104},\quad L_{81105}=60581{,}04\lt 60625{,}85=L_{81104}
```

```math
C_{81105}=60916{,}85\gt 60737{,}12=O_{81105}
```

**Sinal e indicador da venda.**

```math
H_{81120}=61547{,}44\gt 61496{,}72=H_{81119},\quad L_{81120}=61276{,}83\lt 61292=L_{81119}
```

```math
C_{81120}=61426{,}01\lt 61430{,}91=O_{81120}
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
F_s=0{,}13023\times 61395{,}296995\times0{,}001\approx 7{,}99550953,\quad \mathrm{Receita}_{\mathrm{liq}}=0{,}13023\times 61395{,}296995\times0{,}999\approx 7987{,}51401813.
```

```math
\Pi=7987{,}51401813-7945{,}10644842\approx 42{,}4076\ \mathrm{USDT},\qquad r_{\mathrm{op}}=100\frac{42{,}40756971}{7945{,}10644842}\approx 0{,}5338\%.
```


[Voltar à metodologia](metodologia_calculos.md)
