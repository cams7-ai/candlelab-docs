# Exemplos numéricos das estratégias 13 a 23

**Contratos da aplicação atualizados em 09/12/2026:** 56 estratégias/componentes canônicos e oito aliases preservam os 64 contratos anteriores. As fichas 03 e 16 usam os executores canônicos de Bollinger Stop e Channel Breakout, com as configurações documentadas no relatório principal; os IDs antigos continuam aceitos. Veja [aliases e reprodução histórica](../docs/refatoracao_v0.4.0.md#estratégias-unificadas-e-compatibilidade). Fórmulas, operações e anexos desta edição não foram recalculados.

[Voltar à metodologia](metodologia_calculos.md)

<a id="exemplo-numerico-13"></a>

### 13 — Parabolic SAR strategy

Referência: [exemplo no relatório](relatorio_23_estrategias_tradingview.md#estrategia-13) e [dados do exemplo](data/13-parabolic-sar-strategy-exemplo.json).

Sessão **2026Q4**; [cálculo integral da sessão](calculos/busca-trimestral/13-parabolic-sar-strategy/2026Q4-completo.json.gz). Compra no candle **2026-11-22T10:00:00Z**; venda no candle **2026-11-23T18:00:00Z**. Motivo da saída: `sinal_oposto`.

```math
j_b=81094,\quad e=81095,\quad j_s=81126,\quad x=81127,\quad \mathrm{offset}=79597.
```

**Sinal e indicador da compra.**

```math
59800{,}04\leq 60673{,}87391419,\qquad 61119{,}99\gt 58768{,}51
```

As comparações são entre fechamento e SAR, respectivamente, no candle anterior e no candle do sinal.

**Sinal e indicador da venda.**

```math
62250{,}41\geq 61428{,}154,\qquad 61674{,}18\lt 64603{,}12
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
F_s=0{,}12356\times 61643{,}332915\times0{,}001\approx 7{,}61665021,\quad \mathrm{Receita}_{\mathrm{liq}}=0{,}12356\times 61643{,}332915\times0{,}999\approx 7609{,}03356476.
```

```math
\Pi=7609{,}03356476-7563{,}68771809\approx 45{,}3458\ \mathrm{USDT},\qquad r_{\mathrm{op}}=100\frac{45{,}34584667}{7563{,}68771809}\approx 0{,}5995\%.
```

<a id="exemplo-numerico-14"></a>

### 14 — Pivot extension strategy

Referência: [exemplo no relatório](relatorio_23_estrategias_tradingview.md#estrategia-14) e [dados do exemplo](data/14-pivot-extension-strategy-exemplo.json).

Sessão **2026Q4**; [cálculo integral da sessão](calculos/busca-trimestral/14-pivot-extension-strategy/2026Q4-completo.json.gz). Compra no candle **2026-11-23T05:00:00Z**; venda no candle **2026-11-23T06:00:00Z**. Motivo da saída: `sinal_oposto`.

```math
j_b=81113,\quad e=81114,\quad j_s=81114,\quad x=81115,\quad \mathrm{offset}=79597.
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
F_s=0{,}09496\times 61654{,}59728\times0{,}001\approx 5{,}85472056,\quad \mathrm{Receita}_{\mathrm{liq}}=0{,}09496\times 61654{,}59728\times0{,}999\approx 5848{,}86583715.
```

```math
\Pi=5848{,}86583715-5824{,}07633328\approx 24{,}7895\ \mathrm{USDT},\qquad r_{\mathrm{op}}=100\frac{24{,}78950388}{5824{,}07633328}\approx 0{,}4256\%.
```

<a id="exemplo-numerico-15"></a>

### 15 — Pivot reversal strategy

Referência: [exemplo no relatório](relatorio_23_estrategias_tradingview.md#estrategia-15) e [dados do exemplo](data/15-pivot-reversal-strategy-exemplo.json).

Sessão **2026Q4**; [cálculo integral da sessão](calculos/busca-trimestral/15-pivot-reversal-strategy/2026Q4-completo.json.gz). Compra no candle **2026-11-21T12:00:00Z**; venda no candle **2026-11-22T02:00:00Z**. Motivo da saída: `sinal_oposto`.

```math
j_b=81072,\quad e=81073,\quad j_s=81086,\quad x=81087,\quad \mathrm{offset}=79597.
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
F_s=0{,}13764\times 59957{,}996005\times0{,}001\approx 8{,}25261857,\quad \mathrm{Receita}_{\mathrm{liq}}=0{,}13764\times 59957{,}996005\times0{,}999\approx 8244{,}36595156.
```

```math
\Pi=8244{,}36595156-8087{,}73980972\approx 156{,}6261\ \mathrm{USDT},\qquad r_{\mathrm{op}}=100\frac{156{,}62614184}{8087{,}73980972}\approx 1{,}9366\%.
```

<a id="exemplo-numerico-16"></a>

### 16 — Price channel strategy

Referência: [exemplo no relatório](relatorio_23_estrategias_tradingview.md#estrategia-16) e [dados do exemplo](data/16-price-channel-strategy-exemplo.json).

Sessão **2026Q4**; [cálculo integral da sessão](calculos/busca-trimestral/16-price-channel-strategy/2026Q4-completo.json.gz). Compra no candle **2026-11-21T13:00:00Z**; venda no candle **2026-11-24T02:00:00Z**. Motivo da saída: `sinal_oposto`.

```math
j_b=81073,\quad e=81074,\quad j_s=81134,\quad x=81135,\quad \mathrm{offset}=79597.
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
F_s=0{,}12817\times 60733{,}008305\times0{,}001\approx 7{,}78414967,\quad \mathrm{Receita}_{\mathrm{liq}}=0{,}12817\times 60733{,}008305\times0{,}999\approx 7776{,}36552478.
```

```math
\Pi=7776{,}36552478-7648{,}34298761\approx 128{,}0225\ \mathrm{USDT},\qquad r_{\mathrm{op}}=100\frac{128{,}02253717}{7648{,}34298761}\approx 1{,}6739\%.
```

<a id="exemplo-numerico-17"></a>

### 17 — Rob Booker — ADX breakout

Referência: [exemplo no relatório](relatorio_23_estrategias_tradingview.md#estrategia-17) e [dados do exemplo](data/17-rob-booker-adx-breakout-exemplo.json).

Sessão **2026Q3**; [cálculo integral da sessão](calculos/busca-trimestral/17-rob-booker-adx-breakout/2026Q3-completo.json.gz). Compra no candle **2026-09-18T04:00:00Z**; venda no candle **2026-09-27T23:00:00Z**. Motivo da saída: `sinal_oposto`.

```math
j_b=79528,\quad e=79529,\quad j_s=79763,\quad x=79764,\quad \mathrm{offset}=77389.
```

**Sinal e indicador da compra.**
ADX14 no sinal: $12{,}82899099$. A caixa pode permanecer congelada após sair da condição de ADX baixo.

```math
76988{,}3\leq 77179{,}47,\qquad 77383{,}47\gt 77179{,}47
```

**Sinal e indicador da venda.**
ADX14 no sinal: $12{,}69840639$. A caixa pode permanecer congelada após sair da condição de ADX baixo.

```math
84688{,}07\geq 84281{,}84,\qquad 84195{,}27\lt 84305{,}35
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
F_s=0{,}12622\times 84153{,}172365\times0{,}001\approx 10{,}62181342,\quad \mathrm{Receita}_{\mathrm{liq}}=0{,}12622\times 84153{,}172365\times0{,}999\approx 10611{,}19160249.
```

```math
\Pi=10611{,}19160249-9781{,}99747945\approx 829{,}1941\ \mathrm{USDT},\qquad r_{\mathrm{op}}=100\frac{829{,}19412305}{9781{,}99747945}\approx 8{,}4767\%.
```

<a id="exemplo-numerico-18"></a>

### 18 — RSI strategy

Referência: [exemplo no relatório](relatorio_23_estrategias_tradingview.md#estrategia-18) e [dados do exemplo](data/18-rsi-strategy-exemplo.json).

Sessão **2026Q3**; [cálculo integral da sessão](calculos/busca-trimestral/18-rsi-strategy/2026Q3-completo.json.gz). Compra no candle **2026-09-28T11:00:00Z**; venda no candle **2026-09-30T14:00:00Z**. Motivo da saída: `sinal_oposto`.

```math
j_b=79775,\quad e=79776,\quad j_s=79826,\quad x=79827,\quad \mathrm{offset}=77389.
```

**Sinal e indicador da compra.**

```math
RSI_{14,79775}=100-\frac{100}{1+64{,}37746817/127{,}42695173}\approx 33{,}56412131
```

```math
25{,}39629893\leq 30,\qquad 33{,}56412131\gt 30
```

**Sinal e indicador da venda.**

```math
RSI_{14,79826}=100-\frac{100}{1+192{,}19566945/121{,}61341711}\approx 61{,}2460498
```

```math
71{,}93053205\geq 70,\qquad 61{,}2460498\lt 70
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
F_s=0{,}13602\times 84595{,}42113\times0{,}001\approx 11{,}50666918,\quad \mathrm{Receita}_{\mathrm{liq}}=0{,}13602\times 84595{,}42113\times0{,}999\approx 11495{,}16251292.
```

```math
\Pi=11495{,}16251292-11301{,}15253315\approx 194{,}0100\ \mathrm{USDT},\qquad r_{\mathrm{op}}=100\frac{194{,}00997977}{11301{,}15253315}\approx 1{,}7167\%.
```

<a id="exemplo-numerico-19"></a>

### 19 — Stochastic slow strategy

Referência: [exemplo no relatório](relatorio_23_estrategias_tradingview.md#estrategia-19) e [dados do exemplo](data/19-stochastic-slow-strategy-exemplo.json).

Sessão **2026Q4**; [cálculo integral da sessão](calculos/busca-trimestral/19-stochastic-slow-strategy/2026Q4-completo.json.gz). Compra no candle **2026-11-22T08:00:00Z**; venda no candle **2026-11-22T13:00:00Z**. Motivo da saída: `sinal_oposto`.

```math
j_b=81092,\quad e=81093,\quad j_s=81097,\quad x=81098,\quad \mathrm{offset}=79597.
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
14{,}38898631\leq 14{,}8542495,\qquad 17{,}57451144\gt 14{,}40295972
```

```math
\%K_{81092}=17{,}57451144\lt 20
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
86{,}69133872\geq 73{,}25681421,\qquad 80{,}44547258\lt 81{,}16187355
```

```math
\%K_{81097}=80{,}44547258\gt 80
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
F_s=0{,}13407\times 60821{,}863855\times0{,}001\approx 8{,}15438729,\quad \mathrm{Receita}_{\mathrm{liq}}=0{,}13407\times 60821{,}863855\times0{,}999\approx 8146{,}23289975.
```

```math
\Pi=8146{,}23289975-7944{,}82927745\approx 201{,}4036\ \mathrm{USDT},\qquad r_{\mathrm{op}}=100\frac{201{,}40362231}{7944{,}82927745}\approx 2{,}5350\%.
```

<a id="exemplo-numerico-20"></a>

### 20 — Supertrend strategy

Referência: [exemplo no relatório](relatorio_23_estrategias_tradingview.md#estrategia-20) e [dados do exemplo](data/20-supertrend-strategy-exemplo.json).

Sessão **2026Q4**; [cálculo integral da sessão](calculos/busca-trimestral/20-supertrend-strategy/2026Q4-completo.json.gz). Compra no candle **2026-11-21T13:00:00Z**; venda no candle **2026-11-24T02:00:00Z**. Motivo da saída: `sinal_oposto`.

```math
j_b=81073,\quad e=81074,\quad j_s=81134,\quad x=81135,\quad \mathrm{offset}=79597.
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
F_s=0{,}13205\times 61060{,}29458\times0{,}001\approx 8{,}0630119,\quad \mathrm{Receita}_{\mathrm{liq}}=0{,}13205\times 61060{,}29458\times0{,}999\approx 8054{,}94888739.
```

```math
\Pi=8054{,}94888739-7784{,}85559047\approx 270{,}0933\ \mathrm{USDT},\qquad r_{\mathrm{op}}=100\frac{270{,}09329692}{7784{,}85559047}\approx 3{,}4695\%.
```

<a id="exemplo-numerico-21"></a>

### 21 — Technical ratings strategy

Referência: [exemplo no relatório](relatorio_23_estrategias_tradingview.md#estrategia-21) e [dados do exemplo](data/21-technical-ratings-strategy-exemplo.json).

Sessão **2026Q4**; [cálculo integral da sessão](calculos/busca-trimestral/21-technical-ratings-strategy/2026Q4-completo.json.gz). Compra no candle **2026-11-22T17:00:00Z**; venda no candle **2026-11-23T15:00:00Z**. Motivo da saída: `stop_gap`.

```math
j_b=81101,\quad e=81102,\quad j_s=\text{não se aplica},\quad x=81124,\quad \mathrm{offset}=79597.
```

**Sinal e indicador da compra.**

```math
R_{81101}^{\mathrm{MAs}}=\frac{12-2+0\times 1}{15}=0{,}66666667\gt 0{,}5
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
O_{81124}=62892{,}41\lt 63353{,}7149585=S_{81124}\quad\Longrightarrow\quad P_{\mathrm{ref},s}=62892{,}41.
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
F_s=0{,}13328\times 62860{,}963795\times0{,}001\approx 8{,}37810925,\quad \mathrm{Receita}_{\mathrm{liq}}=0{,}13328\times 62860{,}963795\times0{,}999\approx 8369{,}73114534.
```

```math
\Pi=8369{,}73114534-8175{,}97887727\approx 193{,}7523\ \mathrm{USDT},\qquad r_{\mathrm{op}}=100\frac{193{,}75226808}{8175{,}97887727}\approx 2{,}3698\%.
```

<a id="exemplo-numerico-22"></a>

### 22 — Two moving averages crossover

Referência: [exemplo no relatório](relatorio_23_estrategias_tradingview.md#estrategia-22) e [dados do exemplo](data/22-two-moving-averages-crossover-exemplo.json).

Sessão **2026Q4**; [cálculo integral da sessão](calculos/busca-trimestral/22-two-moving-averages-crossover/2026Q4-completo.json.gz). Compra no candle **2026-11-22T14:00:00Z**; venda no candle **2026-11-24T00:00:00Z**. Motivo da saída: `sinal_oposto`.

```math
j_b=81098,\quad e=81099,\quad j_s=81132,\quad x=81133,\quad \mathrm{offset}=79597.
```

**Sinal e indicador da compra.**

```math
\mathrm{SMA}_{9,81098}=\frac{541705{,}39}{9}\approx 60189{,}48777778
```

```math
\mathrm{SMA}_{18,81098}=\frac{1081504{,}93}{18}\approx 60083{,}60722222
```

```math
60030{,}99888889\leq 60062{,}72944444,\qquad 60189{,}48777778\gt 60083{,}60722222
```

**Sinal e indicador da venda.**

```math
\mathrm{SMA}_{9,81132}=\frac{554552{,}33}{9}\approx 61616{,}92555556
```

```math
\mathrm{SMA}_{18,81132}=\frac{1111368{,}02}{18}\approx 61742{,}66777778
```

```math
61797{,}41777778\geq 61765{,}69611111,\qquad 61616{,}92555556\lt 61742{,}66777778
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
F_s=0{,}11281\times 61240{,}28454\times0{,}001\approx 6{,}9085165,\quad \mathrm{Receita}_{\mathrm{liq}}=0{,}11281\times 61240{,}28454\times0{,}999\approx 6901{,}60798246.
```

```math
\Pi=6901{,}60798246-6862{,}34060887\approx 39{,}2674\ \mathrm{USDT},\qquad r_{\mathrm{op}}=100\frac{39{,}26737359}{6862{,}34060887}\approx 0{,}5722\%.
```

<a id="exemplo-numerico-23"></a>

### 23 — Volatility expansion-close strategy

Referência: [exemplo no relatório](relatorio_23_estrategias_tradingview.md#estrategia-23) e [dados do exemplo](data/23-volatility-expansion-close-strategy-exemplo.json).

Sessão **2026Q4**; [cálculo integral da sessão](calculos/busca-trimestral/23-volatility-expansion-close-strategy/2026Q4-completo.json.gz). Compra no candle **2026-11-23T13:00:00Z**; venda no candle **2026-11-23T14:00:00Z**. Motivo da saída: `sinal_oposto`.

```math
j_b=81121,\quad e=81122,\quad j_s=81122,\quad x=81123,\quad \mathrm{offset}=79597.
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
F_s=0{,}10221\times 63158{,}283061\times0{,}001\approx 6{,}45540811,\quad \mathrm{Receita}_{\mathrm{liq}}=0{,}10221\times 63158{,}283061\times0{,}999\approx 6448{,}95270355.
```

```math
\Pi=6448{,}95270355-6308{,}06407706\approx 140{,}8886\ \mathrm{USDT},\qquad r_{\mathrm{op}}=100\frac{140{,}88862649}{6308{,}06407706}\approx 2{,}2335\%.
```


[Voltar à metodologia](metodologia_calculos.md)
