# Exemplos numéricos das 127 fichas

**Compatibilidade com a aplicação, atualizada em 08/12/2026:** os anexos desta edição histórica não foram recalculados. A API possui 126 registros canônicos e 16 aliases fora do catálogo. Consulte a [unificação dos indicadores](../docs/refatoracao_v0.4.0.md#indicadores-unificados-e-compatibilidade) para IDs atuais, políticas de reprodução e núcleos compartilhados.

[Voltar à metodologia](metodologia_calculos.md)

## Cálculos dos exemplos das 127 fichas do relatório

Esta seção desenvolve os exemplos de [relatorio_127_indicadores_tradingview.md](relatorio_127_indicadores_tradingview.md), mantendo a ordem das 127 fichas. Em cada item, o **exemplo didático original** usa os números hipotéticos do texto; o **exemplo histórico** usa os valores dos anexos reais e a configuração efetivamente aplicada. Os dois podem ter períodos, escalas ou fontes diferentes, explicitados no item correspondente.

Os valores de saída foram confrontados com a seção “Valores do exemplo” de cada ficha e com `data/NNN-…-exemplo.json`. As equações usam intermediários de `calculos/intermediarios_completos.json.gz`, candles, âncoras, eventos e detalhes dos anexos específicos. Os cálculos por UTC, intrabar, geometria ou fontes externas usam os anexos finais, que podem substituir os auxiliares preliminares da base.

Salvo indicação contrária, a substituição numérica é feita em $t=3999$, candle aberto em **2026-11-24T15:00:00Z**. Para séries esparsas, as tabelas preservam o índice e o horário da última observação válida, que podem ser diferentes entre componentes. Eventos ausentes não são fabricados. A ficha 083 mantém a ausência de consenso de analistas; calendário lunar e OI preservam suas fontes externas.

As parcelas são exibidas com até oito casas decimais, com vírgula decimal e parênteses para números negativos. O símbolo $\approx$ contempla o arredondamento de apresentação. Os testes numéricos usam a precisão integral dos anexos. Nas recorrências, o estado anterior vem do cálculo completo, desde a semente; não se reinicializa a série no início da janela visível. Os exemplos não representam negociações ou lucros de uma estratégia.

| Ficha | Desenvolvimento | Séries numéricas com valor na janela |
|---|---|---|
| 001 | [24-hour volume](#calculo-exemplo-001) | 1 |
| 002 | [Accumulation/distribution](#calculo-exemplo-002) | 1 |
| 003 | [Advance-decline line](#calculo-exemplo-003) | 1 |
| 004 | [Advance-decline ratio](#calculo-exemplo-004) | 1 |
| 005 | [Advance-decline ratio (bars)](#calculo-exemplo-005) | 1 |
| 006 | [Amplitude média diária](#calculo-exemplo-006) | 1 |
| 007 | [Amplitude média verdadeira](#calculo-exemplo-007) | 1 |
| 008 | [Arnaud Legoux moving average](#calculo-exemplo-008) | 1 |
| 009 | [Aroon](#calculo-exemplo-009) | 2 |
| 010 | [Aroon oscillator](#calculo-exemplo-010) | 1 |
| 011 | [Auto fib extension](#calculo-exemplo-011) | 3 |
| 012 | [Auto fib retracement](#calculo-exemplo-012) | 3 |
| 013 | [Auto key levels - BETA](#calculo-exemplo-013) | 5 |
| 014 | [Auto pitchfork](#calculo-exemplo-014) | 3 |
| 015 | [Auto trendlines - BETA](#calculo-exemplo-015) | 1 |
| 016 | [Average directional index](#calculo-exemplo-016) | 1 |
| 017 | [Awesome oscillator](#calculo-exemplo-017) | 1 |
| 018 | [Balance of power](#calculo-exemplo-018) | 1 |
| 019 | [Bandas de Bollinger](#calculo-exemplo-019) | 3 |
| 020 | [Bandas de Bollinger %B](#calculo-exemplo-020) | 1 |
| 021 | [Barras de Bollinger](#calculo-exemplo-021) | 0 |
| 022 | [BBTrend](#calculo-exemplo-022) | 1 |
| 023 | [CCI Woodies](#calculo-exemplo-023) | 2 |
| 024 | [Chaikin money flow](#calculo-exemplo-024) | 1 |
| 025 | [Chaikin oscillator](#calculo-exemplo-025) | 1 |
| 026 | [Chande Kroll stop](#calculo-exemplo-026) | 2 |
| 027 | [Chande momentum oscillator](#calculo-exemplo-027) | 1 |
| 028 | [Chandelier exit](#calculo-exemplo-028) | 2 |
| 029 | [Chop zone](#calculo-exemplo-029) | 1 |
| 030 | [Choppiness index](#calculo-exemplo-030) | 1 |
| 031 | [Commodity channel index](#calculo-exemplo-031) | 1 |
| 032 | [Coppock curve](#calculo-exemplo-032) | 1 |
| 033 | [Correlation coefficient](#calculo-exemplo-033) | 1 |
| 034 | [Cumulative volume delta](#calculo-exemplo-034) | 1 |
| 035 | [Cumulative volume index](#calculo-exemplo-035) | 1 |
| 036 | [Detrended price oscillator](#calculo-exemplo-036) | 1 |
| 037 | [Donchian channels](#calculo-exemplo-037) | 2 |
| 038 | [Double exponential moving average](#calculo-exemplo-038) | 1 |
| 039 | [Ease of movement](#calculo-exemplo-039) | 1 |
| 040 | [Elder's force index](#calculo-exemplo-040) | 1 |
| 041 | [Envelope](#calculo-exemplo-041) | 2 |
| 042 | [Estocástico](#calculo-exemplo-042) | 2 |
| 043 | [Exponential moving average](#calculo-exemplo-043) | 1 |
| 044 | [Fisher transform](#calculo-exemplo-044) | 2 |
| 045 | [Força Altista Baixista](#calculo-exemplo-045) | 2 |
| 046 | [Gaps](#calculo-exemplo-046) | 0 |
| 047 | [Historical volatility](#calculo-exemplo-047) | 1 |
| 048 | [Hull moving average](#calculo-exemplo-048) | 1 |
| 049 | [IFR de Connors](#calculo-exemplo-049) | 1 |
| 050 | [Intervalo percentual de Williams](#calculo-exemplo-050) | 1 |
| 051 | [Kaufman's adaptive moving average](#calculo-exemplo-051) | 1 |
| 052 | [Keltner channels](#calculo-exemplo-052) | 2 |
| 053 | [Klinger oscillator](#calculo-exemplo-053) | 2 |
| 054 | [Know sure thing](#calculo-exemplo-054) | 2 |
| 055 | [Largura da Banda de Bollinger](#calculo-exemplo-055) | 1 |
| 056 | [Least squares moving average](#calculo-exemplo-056) | 1 |
| 057 | [Linear regression channel](#calculo-exemplo-057) | 3 |
| 058 | [Mass index](#calculo-exemplo-058) | 1 |
| 059 | [McGinley dynamic](#calculo-exemplo-059) | 1 |
| 060 | [Mediana](#calculo-exemplo-060) | 4 |
| 061 | [Momentum](#calculo-exemplo-061) | 1 |
| 062 | [Money flow index](#calculo-exemplo-062) | 1 |
| 063 | [Moon phases](#calculo-exemplo-063) | 1 |
| 064 | [Moving average crossover](#calculo-exemplo-064) | 2 |
| 065 | [Moving average ribbon](#calculo-exemplo-065) | 4 |
| 066 | [Multi-time period charts](#calculo-exemplo-066) | 0 |
| 067 | [Média móvel convergente e divergente](#calculo-exemplo-067) | 3 |
| 068 | [Média móvel ponderada por volume](#calculo-exemplo-068) | 1 |
| 069 | [Média Móvel Tripla (TRIX)](#calculo-exemplo-069) | 2 |
| 070 | [Negative volume index](#calculo-exemplo-070) | 1 |
| 071 | [Net volume](#calculo-exemplo-071) | 1 |
| 072 | [Nuvem Ichimoku](#calculo-exemplo-072) | 4 |
| 073 | [On-balance volume](#calculo-exemplo-073) | 1 |
| 074 | [Open interest](#calculo-exemplo-074) | 1 |
| 075 | [Percentage volume oscillator](#calculo-exemplo-075) | 2 |
| 076 | [Performance](#calculo-exemplo-076) | 1 |
| 077 | [Pivot points high low](#calculo-exemplo-077) | 2 |
| 078 | [Pivot points standard](#calculo-exemplo-078) | 3 |
| 079 | [Positive volume index](#calculo-exemplo-079) | 1 |
| 080 | [Preço médio ponderado por volume](#calculo-exemplo-080) | 1 |
| 081 | [Price momentum oscillator](#calculo-exemplo-081) | 2 |
| 082 | [Price oscillator](#calculo-exemplo-082) | 2 |
| 083 | [Price target](#calculo-exemplo-083) | 0 |
| 084 | [Price-volume trend](#calculo-exemplo-084) | 1 |
| 085 | [Pring's special K](#calculo-exemplo-085) | 2 |
| 086 | [Rank correlation index](#calculo-exemplo-086) | 1 |
| 087 | [Rate of change](#calculo-exemplo-087) | 1 |
| 088 | [RCI ribbon](#calculo-exemplo-088) | 3 |
| 089 | [Relative strength index](#calculo-exemplo-089) | 1 |
| 090 | [Relative vigor index](#calculo-exemplo-090) | 2 |
| 091 | [Relative volatility index](#calculo-exemplo-091) | 1 |
| 092 | [Relative volume at time](#calculo-exemplo-092) | 1 |
| 093 | [Rob Booker - intraday pivot points](#calculo-exemplo-093) | 1 |
| 094 | [Rob Booker - Knoxville divergence](#calculo-exemplo-094) | 1 |
| 095 | [Rob Booker - missed pivot points](#calculo-exemplo-095) | 0 |
| 096 | [Rob Booker - reversal](#calculo-exemplo-096) | 2 |
| 097 | [Rob Booker - Ziv ghost pivots](#calculo-exemplo-097) | 1 |
| 098 | [RSI divergence indicator](#calculo-exemplo-098) | 1 |
| 099 | [RSI Estocástico](#calculo-exemplo-099) | 2 |
| 100 | [SAR Parabólico](#calculo-exemplo-100) | 1 |
| 101 | [Sazonalidade](#calculo-exemplo-101) | 0 |
| 102 | [Simple moving average](#calculo-exemplo-102) | 1 |
| 103 | [SMI ergodic indicator](#calculo-exemplo-103) | 2 |
| 104 | [SMI ergodic oscillator](#calculo-exemplo-104) | 1 |
| 105 | [Smoothed moving average](#calculo-exemplo-105) | 1 |
| 106 | [Stochastic momentum index](#calculo-exemplo-106) | 2 |
| 107 | [Supertrend](#calculo-exemplo-107) | 1 |
| 108 | [Technical ratings](#calculo-exemplo-108) | 1 |
| 109 | [Time-weighted average price](#calculo-exemplo-109) | 1 |
| 110 | [Trading sessions](#calculo-exemplo-110) | 0 |
| 111 | [Trend strength index](#calculo-exemplo-111) | 1 |
| 112 | [Triple exponential moving average](#calculo-exemplo-112) | 1 |
| 113 | [True strength index](#calculo-exemplo-113) | 2 |
| 114 | [Ulcer index](#calculo-exemplo-114) | 1 |
| 115 | [Ultimate oscillator](#calculo-exemplo-115) | 1 |
| 116 | [Up/down volume](#calculo-exemplo-116) | 2 |
| 117 | [Visible average price](#calculo-exemplo-117) | 1 |
| 118 | [Volatility stop](#calculo-exemplo-118) | 1 |
| 119 | [Volume](#calculo-exemplo-119) | 2 |
| 120 | [Volume delta](#calculo-exemplo-120) | 1 |
| 121 | [Vortex indicator](#calculo-exemplo-121) | 2 |
| 122 | [VWAP auto-anchored](#calculo-exemplo-122) | 1 |
| 123 | [Weighted moving average](#calculo-exemplo-123) | 1 |
| 124 | [Williams alligator](#calculo-exemplo-124) | 3 |
| 125 | [Williams fractal](#calculo-exemplo-125) | 2 |
| 126 | [Zigzag](#calculo-exemplo-126) | 0 |
| 127 | [Índice de movimento direcional](#calculo-exemplo-127) | 3 |

<a id="calculo-exemplo-001"></a>

### 001 — 24-hour volume

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-001), [janela do exemplo](data/001-24-hour-volume-exemplo.json) e [cálculo integral](calculos/001-24-hour-volume-completo.json.gz).

**Exemplo didático do texto original.** Se as últimas 24 horas somam 20 mil BTC, a conversão para USDT depende dos preços usados em cada parcela.

**Desenvolvimento do exemplo histórico.**

```math
Volume24h=\sum_{j=3976}^{3999}W_j\approx 1323131192{,}8914392.
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| Volume financeiro24h exato emUSDT | 3999 | 2026-11-24T15:00:00Z | $1323131192{,}8914392$ |

Unidade declarada no anexo: Volume financeiro (USDT).

<a id="calculo-exemplo-002"></a>

### 002 — Accumulation/distribution

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-002), [janela do exemplo](data/002-accumulation-distribution-exemplo.json) e [cálculo integral](calculos/002-accumulation-distribution-completo.json.gz).

**Exemplo didático do texto original.** Um candle com H=110, L=100, C=108 e V=1.000 acrescenta 600 à ADL.

```math
\frac{2\times108-110-100}{110-100}\times1000=600.
```

**Desenvolvimento do exemplo histórico.**

```math
ADL=30898{,}52319838+\frac{2\times59721{,}61-60534{,}01-59609{,}55}{60534{,}01-59609{,}55}\times1152{,}19416\approx 30025{,}65940977.
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| ADL | 3999 | 2026-11-24T15:00:00Z | $30025{,}65940977$ |

Unidade declarada no anexo: Volume ponderado.

<a id="calculo-exemplo-003"></a>

### 003 — Advance-decline line

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-003), [janela do exemplo](data/003-advance-decline-line-exemplo.json) e [cálculo integral](calculos/003-advance-decline-line-completo.json.gz).

**Exemplo didático do texto original.** Com 70 ativos em alta e 30 em baixa, acrescenta 40 à linha.

```math
70-30=40.
```

**Desenvolvimento do exemplo histórico.**

```math
AD=(-60)+0-5\approx (-65).
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| Linha A/D: 5 pares Spot | 3999 | 2026-11-24T15:00:00Z | $(-65)$ |

Unidade declarada no anexo: Saldo acumulado de ativos.

<a id="calculo-exemplo-004"></a>

### 004 — Advance-decline ratio

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-004), [janela do exemplo](data/004-advance-decline-ratio-exemplo.json) e [cálculo integral](calculos/004-advance-decline-ratio-completo.json.gz).

**Exemplo didático do texto original.** Sessenta ativos em alta e vinte em baixa produzem razão 3.

```math
60/20=3.
```

**Desenvolvimento do exemplo histórico.**

```math
ADratio=0/5\approx 0.
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| Razão A/D: 5 pares Spot | 3999 | 2026-11-24T15:00:00Z | $0$ |

Unidade declarada no anexo: Razão A/D.

<a id="calculo-exemplo-005"></a>

### 005 — Advance-decline ratio (bars)

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-005), [janela do exemplo](data/005-advance-decline-ratio-bars-exemplo.json) e [cálculo integral](calculos/005-advance-decline-ratio-bars-completo.json.gz).

**Exemplo didático do texto original.** Em nove candles, seis de alta e três de baixa resultam em razão 2.

```math
6/3=2.
```

**Desenvolvimento do exemplo histórico.**

```math
R=9/11\approx 0{,}81818182.
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| Razão de candles de alta / baixa | 3999 | 2026-11-24T15:00:00Z | $0{,}81818182$ |

Unidade declarada no anexo: Razão.

<a id="calculo-exemplo-006"></a>

### 006 — Amplitude média diária

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-006), [janela do exemplo](data/006-amplitude-media-diaria-exemplo.json) e [cálculo integral](calculos/006-amplitude-media-diaria-completo.json.gz).

**Exemplo didático do texto original.** Amplitudes diárias de 100, 120 e 80 dão ADR de 100 unidades.

```math
(100+120+80)/3=100.
```

A conta didática usa três dias; o gráfico histórico usa cinco dias completos anteriores.

**Desenvolvimento do exemplo histórico.**

```math
ADR_5=\frac{2652{,}54+4861{,}17+5866+2901{,}48+4217{,}12}{5}\approx 4099{,}662.
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| ADR5: somente dias UTC anteriores completos | 3999 | 2026-11-24T15:00:00Z | $4099{,}662$ |

Unidade declarada no anexo: Amplitude (USDT).

<a id="calculo-exemplo-007"></a>

### 007 — Amplitude média verdadeira

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-007), [janela do exemplo](data/007-amplitude-media-verdadeira-exemplo.json) e [cálculo integral](calculos/007-amplitude-media-verdadeira-completo.json.gz).

**Exemplo didático do texto original.** ATR=500 USDT e multiplicador 2 correspondem a uma distância ilustrativa de 1.000 USDT.

```math
500\times2=1000.
```

**Desenvolvimento do exemplo histórico.**

```math
ATR_{14}=\frac{13\times642{,}1339151+924{,}46}{14}\approx 662{,}30006402.
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| ATR 14 | 3999 | 2026-11-24T15:00:00Z | $662{,}30006402$ |

Unidade declarada no anexo: Amplitude (USDT).

<a id="calculo-exemplo-008"></a>

### 008 — Arnaud Legoux moving average

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-008), [janela do exemplo](data/008-arnaud-legoux-moving-average-exemplo.json) e [cálculo integral](calculos/008-arnaud-legoux-moving-average-completo.json.gz).

**Exemplo didático do texto original.** ALMA de 20 barras inclinada para cima sugere aumento do preço suavizado nesse horizonte.

**Desenvolvimento do exemplo histórico.**

```math
ALMA_{20}=\frac{424185{,}6917309}{7{,}04749777}\approx 60189{,}54610958.
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| ALMA 20 | 3999 | 2026-11-24T15:00:00Z | $60189{,}54610958$ |

Unidade declarada no anexo: Preço (USDT).

<a id="calculo-exemplo-009"></a>

### 009 — Aroon

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-009), [janela do exemplo](data/009-aroon-exemplo.json) e [cálculo integral](calculos/009-aroon-completo.json.gz).

**Exemplo didático do texto original.** Uma máxima recém-formada coloca Aroon Up perto de 100; uma mínima antiga reduz Aroon Down.

**Desenvolvimento do exemplo histórico.**

```math
Aroon^+=100(25-25)/25\approx 0.
```

```math
Aroon^-=100(25-5)/25\approx 80.
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| Aroon Up 25 | 3999 | 2026-11-24T15:00:00Z | $0$ |
| Aroon Down 25 | 3999 | 2026-11-24T15:00:00Z | $80$ |

Unidade declarada no anexo: Recência (0-100).

<a id="calculo-exemplo-010"></a>

### 010 — Aroon oscillator

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-010), [janela do exemplo](data/010-aroon-oscillator-exemplo.json) e [cálculo integral](calculos/010-aroon-oscillator-completo.json.gz).

**Exemplo didático do texto original.** Up=90 e Down=20 geram oscilador 70, favorecendo a leitura de altas recentes.

```math
90-20=70.
```

**Desenvolvimento do exemplo histórico.**

```math
AroonOsc=0-80\approx (-80).
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| Aroon Up - Down | 3999 | 2026-11-24T15:00:00Z | $(-80)$ |

Unidade declarada no anexo: Pontos (-100 a 100).

<a id="calculo-exemplo-011"></a>

### 011 — Auto fib extension

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-011), [janela do exemplo](data/011-auto-fib-extension-exemplo.json) e [cálculo integral](calculos/011-auto-fib-extension-completo.json.gz).

**Exemplo didático do texto original.** Um impulso de 100 a 120 e correção a 110 permite projetar 110+1,618×20=142,36.

```math
110+1{,}618(120-100)=142{,}36.
```

**Desenvolvimento do exemplo histórico.**

Âncoras do gráfico (índice do extremo, confirmação, preço): $3979, 3982, 60763{,}39$; $3985, 3988, 61682{,}01$; $3994, 3997, 59390{,}86$.

```math
L_{1}=59390{,}86+1(61682{,}01-60763{,}39)\approx 60309{,}48.
```

```math
L_{1{,}272}=59390{,}86+1{,}272(61682{,}01-60763{,}39)\approx 60559{,}34464.
```

```math
L_{1{,}618}=59390{,}86+1{,}618(61682{,}01-60763{,}39)\approx 60877{,}18716.
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| Extensão1 | 3999 | 2026-11-24T15:00:00Z | $60309{,}48$ |
| Extensão1.272 | 3999 | 2026-11-24T15:00:00Z | $60559{,}34464$ |
| Extensão1.618 | 3999 | 2026-11-24T15:00:00Z | $60877{,}18716$ |

Unidade declarada no anexo: Índice.

<a id="calculo-exemplo-012"></a>

### 012 — Auto fib retracement

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-012), [janela do exemplo](data/012-auto-fib-retracement-exemplo.json) e [cálculo integral](calculos/012-auto-fib-retracement-completo.json.gz).

**Exemplo didático do texto original.** Na alta de 100 a 120, retração de 50% fica em 110; de 61,8%, em 107,64.

```math
120-0{,}5(120-100)=110,\quad120-0{,}618(120-100)=107{,}64.
```

**Desenvolvimento do exemplo histórico.**

Âncoras do gráfico (índice do extremo, confirmação, preço): $3979, 3982, 60763{,}39$; $3985, 3988, 61682{,}01$; $3994, 3997, 59390{,}86$.

```math
L_{0{,}382}=59390{,}86-0{,}382(59390{,}86-61682{,}01)\approx 60266{,}0793.
```

```math
L_{0{,}5}=59390{,}86-0{,}5(59390{,}86-61682{,}01)\approx 60536{,}435.
```

```math
L_{0{,}618}=59390{,}86-0{,}618(59390{,}86-61682{,}01)\approx 60806{,}7907.
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| Retração0.382 | 3999 | 2026-11-24T15:00:00Z | $60266{,}0793$ |
| Retração0.5 | 3999 | 2026-11-24T15:00:00Z | $60536{,}435$ |
| Retração0.618 | 3999 | 2026-11-24T15:00:00Z | $60806{,}7907$ |

Unidade declarada no anexo: Índice.

<a id="calculo-exemplo-013"></a>

### 013 — Auto key levels - BETA

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-013), [janela do exemplo](data/013-auto-key-levels-beta-exemplo.json) e [cálculo integral](calculos/013-auto-key-levels-beta-completo.json.gz).

**Exemplo didático do texto original.** O preço pode se aproximar do POC anterior, uma referência de concentração histórica de negócios.

**Desenvolvimento do exemplo histórico.**

```math
POC=(61264{,}56666667+61440{,}28)/2\approx 61352{,}42333333.
```

```math
VAL=e_{0}\approx 60386.
```

```math
VAH=e_{15}\approx 63021{,}7.
```

```math
\frac{\sum_{k=0}^{14}v_k}{\sum_{k=0}^{23}v_k}=\frac{19749{,}32007}{27493{,}88421}\approx0{,}71831684\geq0{,}70.
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| POC aprox. | 3999 | 2026-11-24T15:00:00Z | $61352{,}42333333$ |
| VAL aprox. | 3999 | 2026-11-24T15:00:00Z | $60386$ |
| VAH aprox. | 3999 | 2026-11-24T15:00:00Z | $63021{,}7$ |
| High dia anterior | 3999 | 2026-11-24T15:00:00Z | $64603{,}12$ |
| Low dia anterior | 3999 | 2026-11-24T15:00:00Z | $60386$ |

Unidade declarada no anexo: Índice.

<a id="calculo-exemplo-014"></a>

### 014 — Auto pitchfork

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-014), [janela do exemplo](data/014-auto-pitchfork-exemplo.json) e [cálculo integral](calculos/014-auto-pitchfork-completo.json.gz).

**Exemplo didático do texto original.** Preço caminhando entre a mediana e a paralela superior descreve um canal ascendente no trecho escolhido.

**Desenvolvimento do exemplo histórico.**

Âncoras do gráfico (índice do extremo, confirmação, preço): $3979, 3982, 60763{,}39$; $3985, 3988, 61682{,}01$; $3994, 3997, 59390{,}86$.

```math
\beta=\frac{60536{,}435-60763{,}39}{3989{,}5-3979}\approx(-21{,}6147619).
```

```math
L_{1,3999}=60763{,}39+(-21{,}6147619)(3999-3979)\approx 60331{,}0947619.
```

```math
L_{2,3999}=61682{,}01+(-21{,}6147619)(3999-3985)\approx 61379{,}40333333.
```

```math
L_{3,3999}=59390{,}86+(-21{,}6147619)(3999-3994)\approx 59282{,}78619048.
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| Mediana | 3999 | 2026-11-24T15:00:00Z | $60331{,}0947619$ |
| ParalelaB | 3999 | 2026-11-24T15:00:00Z | $61379{,}40333333$ |
| ParalelaC | 3999 | 2026-11-24T15:00:00Z | $59282{,}78619048$ |

Unidade declarada no anexo: Índice.

<a id="calculo-exemplo-015"></a>

### 015 — Auto trendlines - BETA

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-015), [janela do exemplo](data/015-auto-trendlines-beta-exemplo.json) e [cálculo integral](calculos/015-auto-trendlines-beta-completo.json.gz).

**Exemplo didático do texto original.** Dois fundos ascendentes podem originar uma linha que será acompanhada em um terceiro teste.

**Desenvolvimento do exemplo histórico.**

Âncoras do gráfico (índice do extremo, confirmação, preço): $3987, 3990, 59455{,}31$; $3994, 3997, 59390{,}86$.

```math
\beta=\frac{59390{,}86-59455{,}31}{3994-3987}\approx(-9{,}20714286).
```

```math
L_{1,3999}=59455{,}31+(-9{,}20714286)(3999-3987)\approx 59344{,}82428571.
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| Linha por dois fundos confirmados | 3999 | 2026-11-24T15:00:00Z | $59344{,}82428571$ |

Unidade declarada no anexo: Índice.

<a id="calculo-exemplo-016"></a>

### 016 — Average directional index

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-016), [janela do exemplo](data/016-average-directional-index-exemplo.json) e [cálculo integral](calculos/016-average-directional-index-completo.json.gz).

**Exemplo didático do texto original.** ADX subindo de 15 para 30 sugere fortalecimento de tendência, que pode ser de alta ou baixa.

**Desenvolvimento do exemplo histórico.**

```math
DI^+=100\times113{,}390413/662{,}30006402\approx 17{,}1207009.
```

```math
DI^-=100\times183{,}21164032/662{,}30006402\approx 27{,}66293562.
```

```math
ADX=(13\times19{,}59851365+23{,}54037221)/14\approx 19{,}88007498.
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| ADX 14 | 3999 | 2026-11-24T15:00:00Z | $19{,}88007498$ |

Unidade declarada no anexo: Índice ADX.

<a id="calculo-exemplo-017"></a>

### 017 — Awesome oscillator

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-017), [janela do exemplo](data/017-awesome-oscillator-exemplo.json) e [cálculo integral](calculos/017-awesome-oscillator-completo.json.gz).

**Exemplo didático do texto original.** AO passando de negativo para positivo indica que a média curta superou a longa.

**Desenvolvimento do exemplo histórico.**

```math
AO=60192{,}509-61105{,}26588235\approx (-912{,}75688235).
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| Awesome Oscillator 5/34 | 3999 | 2026-11-24T15:00:00Z | $(-912{,}75688235)$ |

Unidade declarada no anexo: Diferença (USDT).

<a id="calculo-exemplo-018"></a>

### 018 — Balance of power

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-018), [janela do exemplo](data/018-balance-of-power-exemplo.json) e [cálculo integral](calculos/018-balance-of-power-completo.json.gz).

**Exemplo didático do texto original.** O=100, C=108, H=110 e L=90 produzem BOP=0,4.

```math
(108-100)/(110-90)=0{,}4.
```

**Desenvolvimento do exemplo histórico.**

```math
BOP=\frac{0{,}68244003+0{,}12726661+(-0{,}55751268)+0{,}60490281+(-0{,}77806503)}{5}\approx 0{,}01580635.
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| BOP | 3999 | 2026-11-24T15:00:00Z | $0{,}01580635$ |

Unidade declarada no anexo: Razão.

<a id="calculo-exemplo-019"></a>

### 019 — Bandas de Bollinger

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-019), [janela do exemplo](data/019-bandas-de-bollinger-exemplo.json) e [cálculo integral](calculos/019-bandas-de-bollinger-completo.json.gz).

**Exemplo didático do texto original.** Média 100 e desvio 3 dão bandas em 94 e 106. A largura cresce quando a dispersão aumenta.

```math
100\pm2\times3\quad\Longrightarrow\quad94\ \text{e}\ 106.
```

**Desenvolvimento do exemplo histórico.**

```math
BB^+=60548{,}5065+2\times515{,}86020107\approx 61580{,}22690214.
```

```math
BB^-=60548{,}5065-2\times515{,}86020107\approx 59516{,}78609786.
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| SMA 20 | 3999 | 2026-11-24T15:00:00Z | $60548{,}5065$ |
| Banda superior | 3999 | 2026-11-24T15:00:00Z | $61580{,}22690214$ |
| Banda inferior | 3999 | 2026-11-24T15:00:00Z | $59516{,}78609786$ |

Unidade declarada no anexo: Preço (USDT).

<a id="calculo-exemplo-020"></a>

### 020 — Bandas de Bollinger %B

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-020), [janela do exemplo](data/020-bandas-de-bollinger-b-exemplo.json) e [cálculo integral](calculos/020-bandas-de-bollinger-b-completo.json.gz).

**Exemplo didático do texto original.** Bandas 90 e 110 com preço 105 geram %B=0,75.

```math
(105-90)/(110-90)=0{,}75.
```

**Desenvolvimento do exemplo histórico.**

```math
\%B=(59721{,}61-59516{,}78609786)/(61580{,}22690214-59516{,}78609786)\approx 0{,}09926328.
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| %B | 3999 | 2026-11-24T15:00:00Z | $0{,}09926328$ |

Unidade declarada no anexo: Razão %B.

<a id="calculo-exemplo-021"></a>

### 021 — Barras de Bollinger

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-021), [janela do exemplo](data/021-barras-de-bollinger-exemplo.json) e [cálculo integral](calculos/021-barras-de-bollinger-completo.json.gz).

**Exemplo didático do texto original.** Um candle com corpo pequeno e pavio longo passa a mostrar esse pavio como um bloco largo.

**Desenvolvimento do exemplo histórico.**

```math
(O,H,L,C)=(60440{,}9,60534{,}01,59609{,}55,59721{,}61),\quad |C-O|=719{,}29,\quad H-L=924{,}46.
```

É o candle de índice $3999$, apresentado com largura visual maior nos pavios. Não existe uma banda estatística adicional a calcular.
Esta ficha não publica uma série escalar na seção “Valores do exemplo”; o desenvolvimento usa os candles, eventos ou detalhes estruturados disponíveis.

<a id="calculo-exemplo-022"></a>

### 022 — BBTrend

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-022), [janela do exemplo](data/022-bbtrend-exemplo.json) e [cálculo integral](calculos/022-bbtrend-completo.json.gz).

**Exemplo didático do texto original.** Valores positivos indicam viés de alta; negativos, de baixa. A distância de zero descreve intensidade no modelo.

**Desenvolvimento do exemplo histórico.**

```math
BBTrend=100\frac{\lvert59516{,}78609786-59551{,}42038888\rvert-\lvert61580{,}22690214-62607{,}01561112\rvert}{60548{,}5065}\approx (-1{,}63861088).
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| BBTrend 20/50 | 3999 | 2026-11-24T15:00:00Z | $(-1{,}63861088)$ |

Unidade declarada no anexo: Índice BBTrend.

<a id="calculo-exemplo-023"></a>

### 023 — CCI Woodies

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-023), [janela do exemplo](data/023-cci-woodies-exemplo.json) e [cálculo integral](calculos/023-cci-woodies-completo.json.gz).

**Exemplo didático do texto original.** CCI principal positivo durante várias barras e turbo retomando alta descrevem uma configuração do método.

**Desenvolvimento do exemplo histórico.**

```math
CCI_{14}=\frac{59955{,}05666667-60249{,}8997619}{0{,}015\times210{,}57170068}\approx (-93{,}34685661).
```

```math
CCI_{6}=\frac{59955{,}05666667-60126{,}23055556}{0{,}015\times185{,}43722222}\approx (-61{,}53884563).
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| CCI principal 14 | 3999 | 2026-11-24T15:00:00Z | $(-93{,}34685661)$ |
| CCI turbo 6 | 3999 | 2026-11-24T15:00:00Z | $(-61{,}53884563)$ |

Unidade declarada no anexo: Índice.

<a id="calculo-exemplo-024"></a>

### 024 — Chaikin money flow

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-024), [janela do exemplo](data/024-chaikin-money-flow-exemplo.json) e [cálculo integral](calculos/024-chaikin-money-flow-completo.json.gz).

**Exemplo didático do texto original.** CMF=0,20 indica predomínio de fechamentos na parte superior da amplitude, ponderado pelo volume.

**Desenvolvimento do exemplo histórico.**

```math
CMF=332{,}09707107/17319{,}95432\approx 0{,}01917425.
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| CMF 20 | 3999 | 2026-11-24T15:00:00Z | $0{,}01917425$ |

Unidade declarada no anexo: Razão CMF.

<a id="calculo-exemplo-025"></a>

### 025 — Chaikin oscillator

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-025), [janela do exemplo](data/025-chaikin-oscillator-exemplo.json) e [cálculo integral](calculos/025-chaikin-oscillator-completo.json.gz).

**Exemplo didático do texto original.** Oscilador cruzando acima de zero significa que a EMA curta da ADL superou a longa.

**Desenvolvimento do exemplo histórico.**

```math
Chaikin=30399{,}27581238-30373{,}85903171\approx 25{,}41678067.
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| Chaikin 3/10 | 3999 | 2026-11-24T15:00:00Z | $25{,}41678067$ |

Unidade declarada no anexo: Diferença de ADL.

<a id="calculo-exemplo-026"></a>

### 026 — Chande Kroll stop

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-026), [janela do exemplo](data/026-chande-kroll-stop-exemplo.json) e [cálculo integral](calculos/026-chande-kroll-stop-completo.json.gz).

**Exemplo didático do texto original.** Com maior ATR, a linha de proteção pode ficar mais distante do preço, dependendo dos extremos da janela.

**Desenvolvimento do exemplo histórico.**

```math
CK_{long}=\max(61085{,}77243477,61096{,}91419129,61105{,}89177217,61094{,}25959495,60497{,}68163545,60160{,}88047191,60137{,}28442472,60130{,}08498225,60020{,}45648402)\approx 61105{,}89177217.
```

```math
CK_{short}=\min(60051{,}54756523,60040{,}40580871,60031{,}42822783,59978{,}61040505,60013{,}17836455,59998{,}53952809,60022{,}13557528,60029{,}33501775,60057{,}93351598)\approx 59978{,}61040505.
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| Referência comprada | 3999 | 2026-11-24T15:00:00Z | $61105{,}89177217$ |
| Referência vendida | 3999 | 2026-11-24T15:00:00Z | $59978{,}61040505$ |

Unidade declarada no anexo: Preço (USDT).

<a id="calculo-exemplo-027"></a>

### 027 — Chande momentum oscillator

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-027), [janela do exemplo](data/027-chande-momentum-oscillator-exemplo.json) e [cálculo integral](calculos/027-chande-momentum-oscillator-completo.json.gz).

**Exemplo didático do texto original.** Altas somadas de 15 e baixas de 5 produzem CMO=50.

```math
100(15-5)/(15+5)=50.
```

**Desenvolvimento do exemplo histórico.**

```math
CMO=100(1677{,}07-3046{,}3)/(1677{,}07+3046{,}3)\approx (-28{,}98841293).
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| CMO 14 | 3999 | 2026-11-24T15:00:00Z | $(-28{,}98841293)$ |

Unidade declarada no anexo: Índice.

<a id="calculo-exemplo-028"></a>

### 028 — Chandelier exit

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-028), [janela do exemplo](data/028-chandelier-exit-exemplo.json) e [cálculo integral](calculos/028-chandelier-exit-completo.json.gz).

**Exemplo didático do texto original.** Máxima de 110, ATR=2 e fator 3 geram referência em 104.

```math
110-3\times2=104.
```

**Desenvolvimento do exemplo histórico.**

```math
CE_{long}=61770{,}01-3\times659{,}56818757\approx 59791{,}30543729.
```

```math
CE_{short}=59390{,}86+3\times659{,}56818757\approx 61369{,}56456271.
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| Saída comprada: HH22 - 3 ATR22 | 3999 | 2026-11-24T15:00:00Z | $59791{,}30543729$ |
| Saída vendida: LL22 + 3 ATR22 | 3999 | 2026-11-24T15:00:00Z | $61369{,}56456271$ |

Unidade declarada no anexo: Preço (USDT).

<a id="calculo-exemplo-029"></a>

### 029 — Chop zone

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-029), [janela do exemplo](data/029-chop-zone-exemplo.json) e [cálculo integral](calculos/029-chop-zone-completo.json.gz).

**Exemplo didático do texto original.** Uma sequência de cores de alta mostra persistência da inclinação positiva; cores neutras sugerem pouca direção.

**Desenvolvimento do exemplo histórico.**

```math
ChopZone=(60705{,}68048343-60765{,}32111879)/662{,}30006402\approx (-0{,}09005078).
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| ΔEMA34 / ATR14 | 3999 | 2026-11-24T15:00:00Z | $(-0{,}09005078)$ |

Unidade declarada no anexo: Inclinação / ATR.

<a id="calculo-exemplo-030"></a>

### 030 — Choppiness index

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-030), [janela do exemplo](data/030-choppiness-index-exemplo.json) e [cálculo integral](calculos/030-choppiness-index-completo.json.gz).

**Exemplo didático do texto original.** CHOP próximo de 65 sugere maior lateralização que uma leitura de 35, nas mesmas condições.

**Desenvolvimento do exemplo histórico.**

```math
CHOP=100\log_{10}(8995{,}35/1729{,}14)/\log_{10}14\approx 62{,}48760054.
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| CHOP 14 | 3999 | 2026-11-24T15:00:00Z | $62{,}48760054$ |

Unidade declarada no anexo: Índice.

<a id="calculo-exemplo-031"></a>

### 031 — Commodity channel index

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-031), [janela do exemplo](data/031-commodity-channel-index-exemplo.json) e [cálculo integral](calculos/031-commodity-channel-index-completo.json.gz).

**Exemplo didático do texto original.** CCI acima de 100 sinaliza afastamento positivo relevante no próprio modelo, não ganho de 100%.

**Desenvolvimento do exemplo histórico.**

```math
CCI_{20}=\frac{59955{,}05666667-60557{,}6405}{0{,}015\times432{,}40765}\approx (-92{,}90366522).
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| CCI 20 | 3999 | 2026-11-24T15:00:00Z | $(-92{,}90366522)$ |

Unidade declarada no anexo: Índice.

<a id="calculo-exemplo-032"></a>

### 032 — Coppock curve

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-032), [janela do exemplo](data/032-coppock-curve-exemplo.json) e [cálculo integral](calculos/032-coppock-curve-completo.json.gz).

**Exemplo didático do texto original.** A curva saindo de negativa e ganhando inclinação pode marcar recuperação do momentum de longo prazo.

**Desenvolvimento do exemplo histórico.**

```math
Coppock=(-157{,}64862188)/55\approx (-2{,}86633858).
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| Coppock 14/11; WMA10 | 3999 | 2026-11-24T15:00:00Z | $(-2{,}86633858)$ |

Unidade declarada no anexo: Índice.

<a id="calculo-exemplo-033"></a>

### 033 — Correlation coefficient

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-033), [janela do exemplo](data/033-correlation-coefficient-exemplo.json) e [cálculo integral](calculos/033-correlation-coefficient-completo.json.gz).

**Exemplo didático do texto original.** Correlação de retornos BTC/ETH em 0,8 indica forte associação positiva naquele recorte.

**Desenvolvimento do exemplo histórico.**

```math
\rho_{30}=31{,}37153327/32{,}81916063\approx 0{,}95589079.
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| Pearson dos retornos BTC/ETH,30h | 3999 | 2026-11-24T15:00:00Z | $0{,}95589079$ |

Unidade declarada no anexo: Correlação (−1 a1).

<a id="calculo-exemplo-034"></a>

### 034 — Cumulative volume delta

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-034), [janela do exemplo](data/034-cumulative-volume-delta-exemplo.json) e [cálculo integral](calculos/034-cumulative-volume-delta-completo.json.gz).

**Exemplo didático do texto original.** Deltas de +20, -5 e +10 somam CVD=25 após a âncora.

```math
20-5+10=25.
```

**Desenvolvimento do exemplo histórico.**

```math
CVD_C=(-1199{,}07746)+(-63{,}09894)\approx (-1262{,}1764).
```

```math
(O,H,L,C)_{3999}=((-1199{,}07746),(-1199{,}07746),(-1414{,}03335),(-1262{,}1764)).
```

O fechamento é a soma das contribuições de um minuto. Máxima e mínima são os extremos do percurso acumulado, incluindo a abertura; não são extremos do preço de BTC.
**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| CVD intrabar1m, fechamento | 3999 | 2026-11-24T15:00:00Z | $(-1262{,}1764)$ |

Unidade declarada no anexo: Delta acumulado (BTC).

<a id="calculo-exemplo-035"></a>

### 035 — Cumulative volume index

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-035), [janela do exemplo](data/035-cumulative-volume-index-exemplo.json) e [cálculo integral](calculos/035-cumulative-volume-index-completo.json.gz).

**Exemplo didático do texto original.** Volume dos ativos em alta de 10 milhões e dos em baixa de 7 milhões acrescenta 3 milhões.

```math
10\,000\,000-7\,000\,000=3\,000\,000.
```

**Desenvolvimento do exemplo histórico.**

```math
CVI=(-8898940557{,}0908165)+0-139530509{,}5408009\approx (-9038471066{,}63161659).
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| CVI: volume financeiro de 5 pares | 3999 | 2026-11-24T15:00:00Z | $(-9038471066{,}63161659)$ |

Unidade declarada no anexo: Saldo acumulado de volume (USDT).

<a id="calculo-exemplo-036"></a>

### 036 — Detrended price oscillator

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-036), [janela do exemplo](data/036-detrended-price-oscillator-exemplo.json) e [cálculo integral](calculos/036-detrended-price-oscillator-completo.json.gz).

**Exemplo didático do texto original.** Oscilações positivas e negativas repetidas podem destacar a distância típica entre topos e fundos locais.

**Desenvolvimento do exemplo histórico.**

```math
DPO=60379{,}66-60548{,}5065\approx (-168{,}8465).
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| DPO 20, sem centralização visual | 3999 | 2026-11-24T15:00:00Z | $(-168{,}8465)$ |

Unidade declarada no anexo: Diferença (USDT).

<a id="calculo-exemplo-037"></a>

### 037 — Donchian channels

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-037), [janela do exemplo](data/037-donchian-channels-exemplo.json) e [cálculo integral](calculos/037-donchian-channels-completo.json.gz).

**Exemplo didático do texto original.** Máxima dos últimos 20 candles em 110 e mínima em 90 formam canal com centro 100.

```math
(110+90)/2=100.
```

**Desenvolvimento do exemplo histórico.**

```math
DC^+=\max_{3979\leq j\leq3998}H_j\approx 61770{,}01.
```

```math
DC^-=\min_{3979\leq j\leq3998}L_j\approx 59390{,}86.
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| Maior máxima anterior 20 | 3999 | 2026-11-24T15:00:00Z | $61770{,}01$ |
| Menor mínima anterior 20 | 3999 | 2026-11-24T15:00:00Z | $59390{,}86$ |

Unidade declarada no anexo: Preço (USDT).

<a id="calculo-exemplo-038"></a>

### 038 — Double exponential moving average

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-038), [janela do exemplo](data/038-double-exponential-moving-average-exemplo.json) e [cálculo integral](calculos/038-double-exponential-moving-average-completo.json.gz).

**Exemplo didático do texto original.** Uma DEMA curta tende a acompanhar uma mudança de inclinação mais rapidamente que uma EMA comparável.

**Desenvolvimento do exemplo histórico.**

```math
DEMA=2\times60518{,}76810567-60938{,}28437371\approx 60099{,}25183762.
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| DEMA 20 | 3999 | 2026-11-24T15:00:00Z | $60099{,}25183762$ |

Unidade declarada no anexo: Preço (USDT).

<a id="calculo-exemplo-039"></a>

### 039 — Ease of movement

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-039), [janela do exemplo](data/039-ease-of-movement-exemplo.json) e [cálculo integral](calculos/039-ease-of-movement-completo.json.gz).

**Exemplo didático do texto original.** Uma alta de preço com amplitude ampla e volume reduzido tende a gerar leitura positiva elevada.

**Desenvolvimento do exemplo histórico.**

```math
EOM_{14}=\frac{(-6053527{,}4754162)}{14}\approx (-432394{,}81967259).
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| EOM; SMA14 | 3999 | 2026-11-24T15:00:00Z | $(-432394{,}81967259)$ |

Unidade declarada no anexo: EOM (escala ×10.000).

<a id="calculo-exemplo-040"></a>

### 040 — Elder's force index

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-040), [janela do exemplo](data/040-elder-s-force-index-exemplo.json) e [cálculo integral](calculos/040-elder-s-force-index-completo.json.gz).

**Exemplo didático do texto original.** Alta de 2 unidades com volume 1.000 gera força bruta +2.000.

```math
2\times1000=2000.
```

**Desenvolvimento do exemplo histórico.**

```math
EFI_{13}=0{,}14285714\times (-827724{,}7626024)+0{,}85714286\times (-26148{,}07351786)\approx (-140659{,}02910136).
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| EFI 13 | 3999 | 2026-11-24T15:00:00Z | $(-140659{,}02910136)$ |

Unidade declarada no anexo: Preço × volume.

<a id="calculo-exemplo-041"></a>

### 041 — Envelope

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-041), [janela do exemplo](data/041-envelope-exemplo.json) e [cálculo integral](calculos/041-envelope-completo.json.gz).

**Exemplo didático do texto original.** Média 100 com envelope de 2% produz linhas em 98 e 102.

```math
100(1\pm0{,}02)\quad\Longrightarrow\quad98\ \text{e}\ 102.
```

**Desenvolvimento do exemplo histórico.**

```math
Env^+=60548{,}5065\times1{,}02\approx 61759{,}47663.
```

```math
Env^-=60548{,}5065\times0{,}98\approx 59337{,}53637.
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| SMA20 + 2% | 3999 | 2026-11-24T15:00:00Z | $61759{,}47663$ |
| SMA20 - 2% | 3999 | 2026-11-24T15:00:00Z | $59337{,}53637$ |

Unidade declarada no anexo: Preço (USDT).

<a id="calculo-exemplo-042"></a>

### 042 — Estocástico

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-042), [janela do exemplo](data/042-estocastico-exemplo.json) e [cálculo integral](calculos/042-estocastico-completo.json.gz).

**Exemplo didático do texto original.** Máxima 110, mínima 90 e fechamento 106 geram %K bruto=80.

```math
100(106-90)/(110-90)=80.
```

**Desenvolvimento do exemplo histórico.**

```math
\%K=\frac{27{,}2238832+45{,}79097833+19{,}12800583}{3}\approx 30{,}71428912.
```

```math
\%D=\frac{110{,}99871688}{3}\approx 36{,}99957229.
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| %K (14,3) | 3999 | 2026-11-24T15:00:00Z | $30{,}71428912$ |
| %D 3 | 3999 | 2026-11-24T15:00:00Z | $36{,}99957229$ |

Unidade declarada no anexo: Escala 0-100.

<a id="calculo-exemplo-043"></a>

### 043 — Exponential moving average

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-043), [janela do exemplo](data/043-exponential-moving-average-exemplo.json) e [cálculo integral](calculos/043-exponential-moving-average-completo.json.gz).

**Exemplo didático do texto original.** Com EMA anterior 100, preço 110 e alfa 0,2, a nova média fica em 102.

```math
0{,}2\times110+0{,}8\times100=102.
```

O alfa didático é 0,2; a EMA20 histórica usa alfa 2/21.

**Desenvolvimento do exemplo histórico.**

```math
EMA_{20}=0{,}0952381\times 59721{,}61+0{,}9047619\times 60602{,}67948521\approx 60518{,}76810567.
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| EMA 20 | 3999 | 2026-11-24T15:00:00Z | $60518{,}76810567$ |

Unidade declarada no anexo: Preço (USDT).

<a id="calculo-exemplo-044"></a>

### 044 — Fisher transform

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-044), [janela do exemplo](data/044-fisher-transform-exemplo.json) e [cálculo integral](calculos/044-fisher-transform-completo.json.gz).

**Exemplo didático do texto original.** Um pico positivo seguido de queda da linha pode indicar perda de impulso no modelo.

**Desenvolvimento do exemplo histórico.**

```math
Fisher=0{,}5\ln\frac{1+0{,}01328714}{1-0{,}01328714}+0{,}5\times(-0{,}20475128)\approx (-0{,}08908772).
```

```math
Sinal=F_{3998}=(-0{,}20475128)\approx (-0{,}20475128).
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| Fisher 10 | 3999 | 2026-11-24T15:00:00Z | $(-0{,}08908772)$ |
| Sinal: Fisher anterior | 3999 | 2026-11-24T15:00:00Z | $(-0{,}20475128)$ |

Unidade declarada no anexo: Índice.

<a id="calculo-exemplo-045"></a>

### 045 — Força Altista Baixista

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-045), [janela do exemplo](data/045-forca-altista-baixista-exemplo.json) e [cálculo integral](calculos/045-forca-altista-baixista-completo.json.gz).

**Exemplo didático do texto original.** EMA=100, H=105 e L=98 dão Bull Power=5 e Bear Power=-2.

```math
105-100=5,\qquad98-100=-2.
```

**Desenvolvimento do exemplo histórico.**

```math
Bull=60534{,}01-60332{,}25329087\approx 201{,}75670913.
```

```math
Bear=59609{,}55-60332{,}25329087\approx (-722{,}70329087).
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| Bull Power: H - EMA13 | 3999 | 2026-11-24T15:00:00Z | $201{,}75670913$ |
| Bear Power: L - EMA13 | 3999 | 2026-11-24T15:00:00Z | $(-722{,}70329087)$ |

Unidade declarada no anexo: Distância (USDT).

<a id="calculo-exemplo-046"></a>

### 046 — Gaps

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-046), [janela do exemplo](data/046-gaps-exemplo.json) e [cálculo integral](calculos/046-gaps-completo.json.gz).

**Exemplo didático do texto original.** Se a máxima anterior é 100 e a mínima seguinte é 103, existe uma faixa sem sobreposição entre 100 e 103.

```math
103\gt 100,\qquad\text{amplitude do gap}=103-100=3.
```

**Desenvolvimento do exemplo histórico.**

```math
N_{gaps}=\sum_{j=1}^{3999}\mathbf1[L_j\gt H_{j-1}\lor H_j\lt L_{j-1}]=1.
```

A janela gráfica contém 0 eventos. A inexistência de evento é preservada, sem criar um gap ilustrativo nos candles reais.
Esta ficha não publica uma série escalar na seção “Valores do exemplo”; o desenvolvimento usa os candles, eventos ou detalhes estruturados disponíveis.

<a id="calculo-exemplo-047"></a>

### 047 — Historical volatility

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-047), [janela do exemplo](data/047-historical-volatility-exemplo.json) e [cálculo integral](calculos/047-historical-volatility-completo.json.gz).

**Exemplo didático do texto original.** Desvio diário de 2% resulta em cerca de 38,2% ao multiplicar por raiz de 365, em convenção cripto diária.

```math
2\%\sqrt{365}\approx38{,}21\%.
```

O exemplo didático usa retornos diários; o histórico usa retornos horários e anualização por raiz de 8.760.

**Desenvolvimento do exemplo histórico.**

```math
HV=100\sqrt{8760}\times0{,}00963269\approx 90{,}15699749.
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| Volatilidade histórica anualizada | 3999 | 2026-11-24T15:00:00Z | $90{,}15699749$ |

Unidade declarada no anexo: Volatilidade (% a.a.).

<a id="calculo-exemplo-048"></a>

### 048 — Hull moving average

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-048), [janela do exemplo](data/048-hull-moving-average-exemplo.json) e [cálculo integral](calculos/048-hull-moving-average-completo.json.gz).

**Exemplo didático do texto original.** Uma HMA de 16 usa uma combinação de WMA de 8 e 16, suavizada por WMA de 4.

```math
\lfloor16/2\rfloor=8,\qquad\lfloor\sqrt{16}\rfloor=4.
```

O exemplo didático usa HMA16; a configuração histórica é HMA20.

**Desenvolvimento do exemplo histórico.**

```math
HMA_{20}=600323{,}9017316/10\approx 60032{,}39017316.
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| HMA 20 | 3999 | 2026-11-24T15:00:00Z | $60032{,}39017316$ |

Unidade declarada no anexo: Preço (USDT).

<a id="calculo-exemplo-049"></a>

### 049 — IFR de Connors

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-049), [janela do exemplo](data/049-ifr-de-connors-exemplo.json) e [cálculo integral](calculos/049-ifr-de-connors-completo.json.gz).

**Exemplo didático do texto original.** Um preço que caiu por vários candles e teve variação excepcional pode produzir CRSI muito baixo.

**Desenvolvimento do exemplo histórico.**

```math
CRSI=(30{,}29301344+34{,}78298737+5)/3\approx 23{,}35866694.
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| Connors RSI (3,2,100) | 3999 | 2026-11-24T15:00:00Z | $23{,}35866694$ |

Unidade declarada no anexo: Escala 0-100.

<a id="calculo-exemplo-050"></a>

### 050 — Intervalo percentual de Williams

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-050), [janela do exemplo](data/050-intervalo-percentual-de-williams-exemplo.json) e [cálculo integral](calculos/050-intervalo-percentual-de-williams-completo.json.gz).

**Exemplo didático do texto original.** Máxima 110, mínima 90 e fechamento 106 resultam em %R=-20.

```math
-100(110-106)/(110-90)=-20.
```

**Desenvolvimento do exemplo histórico.**

```math
\%R=-100(61120-59721{,}61)/(61120-59390{,}86)\approx (-80{,}87199417).
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| Williams %R 14 | 3999 | 2026-11-24T15:00:00Z | $(-80{,}87199417)$ |

Unidade declarada no anexo: Escala -100 a 0.

<a id="calculo-exemplo-051"></a>

### 051 — Kaufman's adaptive moving average

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-051), [janela do exemplo](data/051-kaufman-s-adaptive-moving-average-exemplo.json) e [cálculo integral](calculos/051-kaufman-s-adaptive-moving-average-completo.json.gz).

**Exemplo didático do texto original.** Preço que sobe quase sem recuar tem eficiência maior que outro que termina no mesmo lugar após grandes oscilações.

**Desenvolvimento do exemplo histórico.**

```math
KAMA=60425{,}56643454+0{,}05654226(59721{,}61-60425{,}56643454)\approx 60385{,}76314452.
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| KAMA (10,2,30) | 3999 | 2026-11-24T15:00:00Z | $60385{,}76314452$ |

Unidade declarada no anexo: Preço (USDT).

<a id="calculo-exemplo-052"></a>

### 052 — Keltner channels

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-052), [janela do exemplo](data/052-keltner-channels-exemplo.json) e [cálculo integral](calculos/052-keltner-channels-completo.json.gz).

**Exemplo didático do texto original.** EMA=100, ATR=2 e fator 2 produzem canal entre 96 e 104.

```math
100\pm2\times2\quad\Longrightarrow\quad96\ \text{e}\ 104.
```

**Desenvolvimento do exemplo histórico.**

```math
KC^+=60518{,}76810567+2\times662{,}30006402\approx 61843{,}36823371.
```

```math
KC^-=60518{,}76810567-2\times662{,}30006402\approx 59194{,}16797762.
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| EMA20 + 2 ATR14 | 3999 | 2026-11-24T15:00:00Z | $61843{,}36823371$ |
| EMA20 - 2 ATR14 | 3999 | 2026-11-24T15:00:00Z | $59194{,}16797762$ |

Unidade declarada no anexo: Preço (USDT).

<a id="calculo-exemplo-053"></a>

### 053 — Klinger oscillator

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-053), [janela do exemplo](data/053-klinger-oscillator-exemplo.json) e [cálculo integral](calculos/053-klinger-oscillator-completo.json.gz).

**Exemplo didático do texto original.** A linha superando sua linha de sinal sugere aceleração da força de volume estimada.

**Desenvolvimento do exemplo histórico.**

```math
VF=2\times1152{,}19416(924{,}46/1627{,}73-1)\times(-1)\times100\approx 99562{,}40738982.
```

```math
KO=27770{,}40315427-19684{,}34272672\approx 8086{,}06042755.
```

```math
Sinal=0{,}14285714\times 8086{,}06042755+0{,}85714286\times 9433{,}43922235\approx 9240{,}95653738.
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| Klinger34/55: VF real calculada | 3999 | 2026-11-24T15:00:00Z | $8086{,}06042755$ |
| SinalEMA13 | 3999 | 2026-11-24T15:00:00Z | $9240{,}95653738$ |

Unidade declarada no anexo: Força de volume.

<a id="calculo-exemplo-054"></a>

### 054 — Know sure thing

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-054), [janela do exemplo](data/054-know-sure-thing-exemplo.json) e [cálculo integral](calculos/054-know-sure-thing-completo.json.gz).

**Exemplo didático do texto original.** Vários horizontes de ROC positivos e crescentes podem manter o KST acima de zero e de seu sinal.

**Desenvolvimento do exemplo histórico.**

```math
KST=(-1{,}12957741)+(-4{,}48970954)+(-8{,}81597207)+(-5{,}82634274)\approx (-20{,}26160176).
```

```math
Sinal=\frac{(-147{,}74311579)}{9}\approx (-16{,}41590175).
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| KST | 3999 | 2026-11-24T15:00:00Z | $(-20{,}26160176)$ |
| Sinal SMA9 | 3999 | 2026-11-24T15:00:00Z | $(-16{,}41590175)$ |

Unidade declarada no anexo: Índice.

<a id="calculo-exemplo-055"></a>

### 055 — Largura da Banda de Bollinger

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-055), [janela do exemplo](data/055-largura-da-banda-de-bollinger-exemplo.json) e [cálculo integral](calculos/055-largura-da-banda-de-bollinger-completo.json.gz).

**Exemplo didático do texto original.** Bandas 106 e 94 com média 100 produzem BBW=12%.

```math
100(106-94)/100=12\%.
```

**Desenvolvimento do exemplo histórico.**

```math
BBW=100(61580{,}22690214-59516{,}78609786)/60548{,}5065\approx 3{,}40791363.
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| BBW 20/2 | 3999 | 2026-11-24T15:00:00Z | $3{,}40791363$ |

Unidade declarada no anexo: Largura (%).

<a id="calculo-exemplo-056"></a>

### 056 — Least squares moving average

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-056), [janela do exemplo](data/056-least-squares-moving-average-exemplo.json) e [cálculo integral](calculos/056-least-squares-moving-average-completo.json.gz).

**Exemplo didático do texto original.** Uma LSMA crescente indica que a reta ajustada termina em valores progressivamente maiores.

**Desenvolvimento do exemplo histórico.**

```math
LSMA_{25}=61916{,}13966154+(-91{,}59083846)\times24\approx 59717{,}95953846.
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| LSMA 25 | 3999 | 2026-11-24T15:00:00Z | $59717{,}95953846$ |

Unidade declarada no anexo: Preço (USDT).

<a id="calculo-exemplo-057"></a>

### 057 — Linear regression channel

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-057), [janela do exemplo](data/057-linear-regression-channel-exemplo.json) e [cálculo integral](calculos/057-linear-regression-channel-completo.json.gz).

**Exemplo didático do texto original.** Preço próximo da borda superior está acima da trajetória média ajustada daquele recorte.

**Desenvolvimento do exemplo histórico.**

```math
Reg_{0}=53005{,}25708329+1{,}91686485\times3999+0\times1411{,}29997684\approx 60670{,}79962534.
```

```math
Reg_{2}=53005{,}25708329+1{,}91686485\times3999+2\times1411{,}29997684\approx 63493{,}39957903.
```

```math
Reg_{-2}=53005{,}25708329+1{,}91686485\times3999+-2\times1411{,}29997684\approx 57848{,}19967166.
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| Regressão +0σ resíduos | 3999 | 2026-11-24T15:00:00Z | $60670{,}79962534$ |
| Regressão +2σ resíduos | 3999 | 2026-11-24T15:00:00Z | $63493{,}39957903$ |
| Regressão +-2σ resíduos | 3999 | 2026-11-24T15:00:00Z | $57848{,}19967166$ |

Unidade declarada no anexo: Índice.

<a id="calculo-exemplo-058"></a>

### 058 — Mass index

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-058), [janela do exemplo](data/058-mass-index-exemplo.json) e [cálculo integral](calculos/058-mass-index-completo.json.gz).

**Exemplo didático do texto original.** No uso clássico, uma elevação acima de 27 e retorno abaixo de 26,5 forma uma configuração a investigar.

**Desenvolvimento do exemplo histórico.**

```math
Mass=\sum_{j=3975}^{3999}EMA_{9,j}(H-L)/EMA_{9,j}(EMA_9(H-L))\approx 24{,}60237523.
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| Mass Index (9,25) | 3999 | 2026-11-24T15:00:00Z | $24{,}60237523$ |

Unidade declarada no anexo: Índice.

<a id="calculo-exemplo-059"></a>

### 059 — McGinley dynamic

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-059), [janela do exemplo](data/059-mcginley-dynamic-exemplo.json) e [cálculo integral](calculos/059-mcginley-dynamic-completo.json.gz).

**Exemplo didático do texto original.** Um afastamento do preço altera o denominador da atualização e, portanto, o passo da média.

**Desenvolvimento do exemplo histórico.**

```math
MD=60671{,}45710704+\frac{59721{,}61-60671{,}45710704}{14(59721{,}61/60671{,}45710704)^4}\approx 60599{,}19055385.
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| McGinley Dynamic N14 | 3999 | 2026-11-24T15:00:00Z | $60599{,}19055385$ |

Unidade declarada no anexo: Preço (USDT).

<a id="calculo-exemplo-060"></a>

### 060 — Mediana

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-060), [janela do exemplo](data/060-mediana-exemplo.json) e [cálculo integral](calculos/060-mediana-completo.json.gz).

**Exemplo didático do texto original.** Mediana acima de sua EMA colore uma região de viés positivo; ATR maior alarga o canal.

**Desenvolvimento do exemplo histórico.**

```math
Mediana=(60428{,}415+60486{,}51)/2\approx 60457{,}4625.
```

```math
Med^+=60457{,}4625+2\times662{,}30006402\approx 61782{,}06262804.
```

```math
Med^-=60457{,}4625-2\times662{,}30006402\approx 59132{,}86237196.
```

```math
EMA_{mediana}=0{,}0952381\times 60457{,}4625+0{,}9047619\times 61056{,}75496845\approx 60999{,}67949527.
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| Mediana20 de HL2 | 3999 | 2026-11-24T15:00:00Z | $60457{,}4625$ |
| EMA20 da mediana | 3999 | 2026-11-24T15:00:00Z | $60999{,}67949527$ |
| Mediana + 2 ATR14 | 3999 | 2026-11-24T15:00:00Z | $61782{,}06262804$ |
| Mediana - 2 ATR14 | 3999 | 2026-11-24T15:00:00Z | $59132{,}86237196$ |

Unidade declarada no anexo: Preço (USDT).

<a id="calculo-exemplo-061"></a>

### 061 — Momentum

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-061), [janela do exemplo](data/061-momentum-exemplo.json) e [cálculo integral](calculos/061-momentum-completo.json.gz).

**Exemplo didático do texto original.** Preço atual 110 e preço de dez barras atrás 100 geram momentum +10.

```math
110-100=10.
```

**Desenvolvimento do exemplo histórico.**

```math
Momentum_{10}=59721{,}61-60628{,}99\approx (-907{,}38).
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| Momentum 10 | 3999 | 2026-11-24T15:00:00Z | $(-907{,}38)$ |

Unidade declarada no anexo: Variação (USDT).

<a id="calculo-exemplo-062"></a>

### 062 — Money flow index

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-062), [janela do exemplo](data/062-money-flow-index-exemplo.json) e [cálculo integral](calculos/062-money-flow-index-completo.json.gz).

**Exemplo didático do texto original.** MFI elevado indica predominância de fluxo positivo na janela; 80 e 20 são referências comuns.

**Desenvolvimento do exemplo histórico.**

```math
MFI=100-100/(1+229141828{,}97433129/602930216{,}5400995)\approx 27{,}53870055.
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| MFI 14 | 3999 | 2026-11-24T15:00:00Z | $27{,}53870055$ |

Unidade declarada no anexo: Escala 0-100.

<a id="calculo-exemplo-063"></a>

### 063 — Moon phases

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-063), [janela do exemplo](data/063-moon-phases-exemplo.json) e [cálculo integral](calculos/063-moon-phases-completo.json.gz).

**Exemplo didático do texto original.** Uma marca identifica uma lua nova ou cheia e permite observar o preço naquela data.

**Desenvolvimento do exemplo histórico.**

```math
Iluminacao=100\times0{,}99813854\approx 99{,}81385384.
```

Ângulo eclíptico da fase na abertura: $180{,}05776148^\circ$. Eventos na janela: 2. São efemérides registradas, não uma periodicidade inferida de preços.
**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| Superfície lunar iluminada (%) | 3999 | 2026-11-24T15:00:00Z | $99{,}81385384$ |

Unidade declarada no anexo: Fração iluminada (%).

<a id="calculo-exemplo-064"></a>

### 064 — Moving average crossover

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-064), [janela do exemplo](data/064-moving-average-crossover-exemplo.json) e [cálculo integral](calculos/064-moving-average-crossover-completo.json.gz).

**Exemplo didático do texto original.** SMA de 9 ultrapassando SMA de 21 gera um cruzamento de alta após confirmação do candle.

**Desenvolvimento do exemplo histórico.**

```math
SMA_{9}=\frac{541551{,}18}{9}\approx 60172{,}35333333.
```

```math
SMA_{21}=\frac{1272227{,}9}{21}\approx 60582{,}28095238.
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| SMA 9 | 3999 | 2026-11-24T15:00:00Z | $60172{,}35333333$ |
| SMA 21 | 3999 | 2026-11-24T15:00:00Z | $60582{,}28095238$ |

Unidade declarada no anexo: Preço (USDT).

<a id="calculo-exemplo-065"></a>

### 065 — Moving average ribbon

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-065), [janela do exemplo](data/065-moving-average-ribbon-exemplo.json) e [cálculo integral](calculos/065-moving-average-ribbon-completo.json.gz).

**Exemplo didático do texto original.** Médias curtas acima das longas e todas ascendentes descrevem alinhamento de alta.

**Desenvolvimento do exemplo histórico.**

```math
SMA_{5}=\frac{301085{,}53}{5}\approx 60217{,}106.
```

```math
SMA_{10}=\frac{602027{,}41}{10}\approx 60202{,}741.
```

```math
SMA_{20}=\frac{1210970{,}13}{20}\approx 60548{,}5065.
```

```math
SMA_{40}=\frac{2444293{,}62}{40}\approx 61107{,}3405.
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| SMA 5 | 3999 | 2026-11-24T15:00:00Z | $60217{,}106$ |
| SMA 10 | 3999 | 2026-11-24T15:00:00Z | $60202{,}741$ |
| SMA 20 | 3999 | 2026-11-24T15:00:00Z | $60548{,}5065$ |
| SMA 40 | 3999 | 2026-11-24T15:00:00Z | $61107{,}3405$ |

Unidade declarada no anexo: Preço (USDT).

<a id="calculo-exemplo-066"></a>

### 066 — Multi-time period charts

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-066), [janela do exemplo](data/066-multi-time-period-charts-exemplo.json) e [cálculo integral](calculos/066-multi-time-period-charts-completo.json.gz).

**Exemplo didático do texto original.** Em candles de 15 minutos, caixas diárias mostram a máxima e mínima de cada dia.

A referência didática menciona candles de 15 minutos; o exemplo histórico agrega candles de uma hora em dias UTC.

**Desenvolvimento do exemplo histórico.**

```math
(O,H,L,C)_{dia}=(61270{,}92,61682{,}01,59390{,}86,59721{,}61).
```

O dia atual contém 16 barras observadas e é parcial. A caixa acompanha os dados até $t=3999$.
Esta ficha não publica uma série escalar na seção “Valores do exemplo”; o desenvolvimento usa os candles, eventos ou detalhes estruturados disponíveis.

<a id="calculo-exemplo-067"></a>

### 067 — Média móvel convergente e divergente

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-067), [janela do exemplo](data/067-media-movel-convergente-e-divergente-exemplo.json) e [cálculo integral](calculos/067-media-movel-convergente-e-divergente-completo.json.gz).

**Exemplo didático do texto original.** MACD acima de zero significa EMA rápida acima da lenta. Cruzar o sinal indica mudança relativa de impulso.

**Desenvolvimento do exemplo histórico.**

```math
MACD=60301{,}88707341-60626{,}17832109\approx (-324{,}29124769).
```

```math
Hist=(-324{,}29124769)-(-278{,}0193584)\approx (-46{,}27188929).
```

```math
Sinal=0{,}2\times (-324{,}29124769)+0{,}8\times (-266{,}45138608)\approx (-278{,}0193584).
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| MACD 12/26 | 3999 | 2026-11-24T15:00:00Z | $(-324{,}29124769)$ |
| Sinal EMA9 | 3999 | 2026-11-24T15:00:00Z | $(-278{,}0193584)$ |
| HistogramaMACD | 3999 | 2026-11-24T15:00:00Z | $(-46{,}27188929)$ |

Unidade declarada no anexo: Diferença (USDT).

<a id="calculo-exemplo-068"></a>

### 068 — Média móvel ponderada por volume

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-068), [janela do exemplo](data/068-media-movel-ponderada-por-volume-exemplo.json) e [cálculo integral](calculos/068-media-movel-ponderada-por-volume-completo.json.gz).

**Exemplo didático do texto original.** Preços 100 e 110 com volumes 1 e 3 geram VWMA=107,5.

```math
(100\times1+110\times3)/(1+3)=107{,}5.
```

**Desenvolvimento do exemplo histórico.**

```math
VWMA=1046334166{,}0948745/17319{,}95432\approx 60412{,}06268579.
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| VWMA 20 | 3999 | 2026-11-24T15:00:00Z | $60412{,}06268579$ |

Unidade declarada no anexo: Preço (USDT).

<a id="calculo-exemplo-069"></a>

### 069 — Média Móvel Tripla (TRIX)

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-069), [janela do exemplo](data/069-media-movel-tripla-trix-exemplo.json) e [cálculo integral](calculos/069-media-movel-tripla-trix-completo.json.gz).

**Exemplo didático do texto original.** TRIX acima de zero indica crescimento da série triplamente suavizada.

**Desenvolvimento do exemplo histórico.**

```math
TRIX=100(61092{,}87892485/61135{,}90611729-1)\approx (-0{,}07037958).
```

```math
Sinal=0{,}2\times (-0{,}07037958)+0{,}8\times (-0{,}04159437)\approx (-0{,}04735141).
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| TRIX 15 | 3999 | 2026-11-24T15:00:00Z | $(-0{,}07037958)$ |
| Sinal EMA9 | 3999 | 2026-11-24T15:00:00Z | $(-0{,}04735141)$ |

Unidade declarada no anexo: Variação (%).

<a id="calculo-exemplo-070"></a>

### 070 — Negative volume index

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-070), [janela do exemplo](data/070-negative-volume-index-exemplo.json) e [cálculo integral](calculos/070-negative-volume-index-completo.json.gz).

**Exemplo didático do texto original.** Índice 1.000 e retorno de +2% em candle de volume menor resultam em NVI=1.020.

```math
1000(1+0{,}02)=1020.
```

**Desenvolvimento do exemplo histórico.**

```math
V_{3999}=1152{,}19416,\quad V_{3998}=1083{,}72991.
```

```math
NVI=1185{,}9638276\times1\approx 1185{,}9638276.
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| NVI; início 1.000 | 3999 | 2026-11-24T15:00:00Z | $1185{,}9638276$ |

Unidade declarada no anexo: Índice base 1.000.

<a id="calculo-exemplo-071"></a>

### 071 — Net volume

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-071), [janela do exemplo](data/071-net-volume-exemplo.json) e [cálculo integral](calculos/071-net-volume-completo.json.gz).

**Exemplo didático do texto original.** Fechamento maior que o anterior com volume 500 gera contribuição positiva de 500.

```math
(+1)\times500=500.
```

**Desenvolvimento do exemplo histórico.**

```math
NetVolume=\mathrm{sgn}(59721{,}61-60440)\times1152{,}19416\approx (-1152{,}19416).
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| Net Volume | 3999 | 2026-11-24T15:00:00Z | $(-1152{,}19416)$ |

Unidade declarada no anexo: Volume com sinal.

<a id="calculo-exemplo-072"></a>

### 072 — Nuvem Ichimoku

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-072), [janela do exemplo](data/072-nuvem-ichimoku-exemplo.json) e [cálculo integral](calculos/072-nuvem-ichimoku-completo.json.gz).

**Exemplo didático do texto original.** Preço acima da nuvem com Tenkan acima de Kijun é uma leitura tradicional de alinhamento positivo.

**Desenvolvimento do exemplo histórico.**

```math
Tenkan=(60687{,}53+59390{,}86)/2\approx 60039{,}195.
```

```math
Kijun=(64603{,}12+59390{,}86)/2\approx 61996{,}99.
```

```math
SpanA=(60039{,}195+61996{,}99)/2\approx 61018{,}0925.
```

```math
SpanB=(64603{,}12+59390{,}86)/2\approx 61996{,}99.
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| Tenkan9 | 3999 | 2026-11-24T15:00:00Z | $60039{,}195$ |
| Kijun26 | 3999 | 2026-11-24T15:00:00Z | $61996{,}99$ |
| SenkouA (valor no cálculo) | 3999 | 2026-11-24T15:00:00Z | $61018{,}0925$ |
| SenkouB (valor no cálculo) | 3999 | 2026-11-24T15:00:00Z | $61996{,}99$ |

Unidade declarada no anexo: Preço (USDT).

<a id="calculo-exemplo-073"></a>

### 073 — On-balance volume

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-073), [janela do exemplo](data/073-on-balance-volume-exemplo.json) e [cálculo integral](calculos/073-on-balance-volume-completo.json.gz).

**Exemplo didático do texto original.** Volume 1.000 em alta e 700 em baixa produzem saldo acumulado +300.

```math
1000-700=300.
```

**Desenvolvimento do exemplo histórico.**

```math
OBV=(-91411{,}30421)+\mathrm{sgn}((-718{,}39))\times1152{,}19416\approx (-92563{,}49837).
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| OBV; início zero | 3999 | 2026-11-24T15:00:00Z | $(-92563{,}49837)$ |

Unidade declarada no anexo: Volume acumulado.

<a id="calculo-exemplo-074"></a>

### 074 — Open interest

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-074), [janela do exemplo](data/074-open-interest-exemplo.json) e [cálculo integral](calculos/074-open-interest-completo.json.gz).

**Exemplo didático do texto original.** Preço e interesse em aberto subindo mostram aumento de exposição durante a alta, sem revelar quem vencerá.

**Desenvolvimento do exemplo histórico.**

```math
OI_{3999}=97289{,}23,\qquad Valor_{USDT}=5879891894{,}33000946.
```

Última observação efetiva dentro da hora escolhida: **2026-11-24T15:00:00+00:00**. Quantidade de futuros na unidade original Binance; o valor nocional é campo externo separado, não uma multiplicação pelo preço Spot.
**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| Open Interest: BTCUSDT USD-M Futures | 3999 | 2026-11-24T15:00:00Z | $97289{,}23$ |

Unidade declarada no anexo: OI (unidades Binance).

<a id="calculo-exemplo-075"></a>

### 075 — Percentage volume oscillator

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-075), [janela do exemplo](data/075-percentage-volume-oscillator-exemplo.json) e [cálculo integral](calculos/075-percentage-volume-oscillator-completo.json.gz).

**Exemplo didático do texto original.** EMAs de volume de 120 e 100 produzem PVO=20%.

```math
100(120-100)/100=20\%.
```

**Desenvolvimento do exemplo histórico.**

```math
PVO=100(999{,}26962036-1007{,}48524952)/1007{,}48524952\approx (-0{,}815459).
```

```math
Sinal=0{,}2\times (-0{,}815459)+0{,}8\times (-6{,}16798579)\approx (-5{,}09748044).
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| PVO 12/26 | 3999 | 2026-11-24T15:00:00Z | $(-0{,}815459)$ |
| Sinal EMA9 | 3999 | 2026-11-24T15:00:00Z | $(-5{,}09748044)$ |

Unidade declarada no anexo: Variação relativa (%).

<a id="calculo-exemplo-076"></a>

### 076 — Performance

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-076), [janela do exemplo](data/076-performance-exemplo.json) e [cálculo integral](calculos/076-performance-completo.json.gz).

**Exemplo didático do texto original.** Preço inicial 100 e atual 112 correspondem a desempenho de +12%.

```math
100(112/100-1)=12\%.
```

**Desenvolvimento do exemplo histórico.**

```math
Performance=100(59721{,}61/61812-1)\approx (-3{,}38185142).
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| Retorno desde barra0 | 3999 | 2026-11-24T15:00:00Z | $(-3{,}38185142)$ |

Unidade declarada no anexo: Retorno (%).

<a id="calculo-exemplo-077"></a>

### 077 — Pivot points high low

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-077), [janela do exemplo](data/077-pivot-points-high-low-exemplo.json) e [cálculo integral](calculos/077-pivot-points-high-low-completo.json.gz).

**Exemplo didático do texto original.** Um topo com duas barras de cada lado só é confirmado após as duas barras posteriores fecharem.

O texto didático menciona duas barras à direita; a ficha histórica 077 usa pivôs 3/3.

**Desenvolvimento do exemplo histórico.**

```math
j_{extremo}=3985,\quad j_{confirmacao}=3985+3=3988,\quad P=61682{,}01.
```

```math
j_{extremo}=3994,\quad j_{confirmacao}=3994+3=3997,\quad P=59390{,}86.
```

Topo e fundo da tabela podem pertencer a candles de confirmação diferentes; não são preços simultâneos do último candle.
**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| Topo confirmado | 3988 | 2026-11-24T04:00:00Z | $61682{,}01$ |
| Fundo confirmado | 3997 | 2026-11-24T13:00:00Z | $59390{,}86$ |

Unidade declarada no anexo: Índice.

<a id="calculo-exemplo-078"></a>

### 078 — Pivot points standard

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-078), [janela do exemplo](data/078-pivot-points-standard-exemplo.json) e [cálculo integral](calculos/078-pivot-points-standard-completo.json.gz).

**Exemplo didático do texto original.** Na fórmula central tradicional, H=110, L=90 e C=100 dão P=(H+L+C)/3=100.

```math
(110+90+100)/3=100.
```

**Desenvolvimento do exemplo histórico.**

```math
P=(64603{,}12+60386+61270{,}93)/3\approx 62086{,}68333333.
```

```math
R1=2\times62086{,}68333333-60386\approx 63787{,}36666667.
```

```math
S1=2\times62086{,}68333333-64603{,}12\approx 59570{,}24666667.
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| P tradicional | 3999 | 2026-11-24T15:00:00Z | $62086{,}68333333$ |
| R1 | 3999 | 2026-11-24T15:00:00Z | $63787{,}36666667$ |
| S1 | 3999 | 2026-11-24T15:00:00Z | $59570{,}24666667$ |

Unidade declarada no anexo: Preço (USDT).

<a id="calculo-exemplo-079"></a>

### 079 — Positive volume index

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-079), [janela do exemplo](data/079-positive-volume-index-exemplo.json) e [cálculo integral](calculos/079-positive-volume-index-completo.json.gz).

**Exemplo didático do texto original.** Índice 1.000 e queda de 1% em candle de maior volume resultam em PVI=990.

```math
1000(1-0{,}01)=990.
```

**Desenvolvimento do exemplo histórico.**

```math
V_{3999}=1152{,}19416,\quad V_{3998}=1083{,}72991.
```

```math
PVI=824{,}48017382\times0{,}988114\approx 814{,}68040029.
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| PVI; início 1.000 | 3999 | 2026-11-24T15:00:00Z | $814{,}68040029$ |

Unidade declarada no anexo: Índice base 1.000.

<a id="calculo-exemplo-080"></a>

### 080 — Preço médio ponderado por volume

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-080), [janela do exemplo](data/080-preco-medio-ponderado-por-volume-exemplo.json) e [cálculo integral](calculos/080-preco-medio-ponderado-por-volume-completo.json.gz).

**Exemplo didático do texto original.** Negócios a 100 com volume 1 e a 110 com volume 3 dão VWAP exato de 107,5.

```math
(100\times1+110\times3)/(1+3)=107{,}5.
```

**Desenvolvimento do exemplo histórico.**

```math
VWAP=\frac{\sum_{j=0}^{3999}TP_jV_j}{\sum_{j=0}^{3999}V_j}=\frac{195181675185{,}57855225}{2730002{,}83783}\approx 71495{,}04479663.
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| VWAP de preço típico | 3999 | 2026-11-24T15:00:00Z | $71495{,}04479663$ |

Unidade declarada no anexo: Preço (USDT).

<a id="calculo-exemplo-081"></a>

### 081 — Price momentum oscillator

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-081), [janela do exemplo](data/081-price-momentum-oscillator-exemplo.json) e [cálculo integral](calculos/081-price-momentum-oscillator-completo.json.gz).

**Exemplo didático do texto original.** PMO crescente e acima do sinal descreve aceleração positiva no cálculo.

**Desenvolvimento do exemplo histórico.**

```math
PMO=(2/20)\times10\times(-0{,}09532734)+(1-2/20)\times(-0{,}36314439)\approx (-0{,}42215729).
```

```math
Sinal=0{,}18181818\times (-0{,}42215729)+0{,}81818182\times (-0{,}20180886)\approx (-0{,}24187221).
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| PMO 35/20 | 3999 | 2026-11-24T15:00:00Z | $(-0{,}42215729)$ |
| Sinal EMA10 | 3999 | 2026-11-24T15:00:00Z | $(-0{,}24187221)$ |

Unidade declarada no anexo: Índice.

<a id="calculo-exemplo-082"></a>

### 082 — Price oscillator

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-082), [janela do exemplo](data/082-price-oscillator-exemplo.json) e [cálculo integral](calculos/082-price-oscillator-completo.json.gz).

**Exemplo didático do texto original.** Média rápida 105 e lenta 100 produzem PPO=5%.

```math
100(105-100)/100=5\%.
```

**Desenvolvimento do exemplo histórico.**

```math
PPO=100(60301{,}88707341-60626{,}17832109)/60626{,}17832109\approx (-0{,}534903).
```

```math
Sinal=0{,}2\times (-0{,}534903)+0{,}8\times (-0{,}43828221)\approx (-0{,}45760636).
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| PPO 12/26 | 3999 | 2026-11-24T15:00:00Z | $(-0{,}534903)$ |
| Sinal EMA9 | 3999 | 2026-11-24T15:00:00Z | $(-0{,}45760636)$ |

Unidade declarada no anexo: Distância relativa (%).

<a id="calculo-exemplo-083"></a>

### 083 — Price target

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-083), [janela do exemplo](data/083-price-target-exemplo.json) e [cálculo integral](calculos/083-price-target-completo.json.gz).

**Exemplo didático do texto original.** Alvo médio 120 frente a preço de referência 100 representa expectativa publicada de +20%.

```math
100(120/100-1)=20\%.
```

**Desenvolvimento do exemplo histórico.**

Não há série histórica de consenso de analistas disponível. O exemplo $120$ versus $100$ pertence somente ao texto didático acima; não é alvo obtido para BTCUSDT. Não se cria cálculo histórico ou preço-alvo substituto.
Esta ficha não publica uma série escalar na seção “Valores do exemplo”; o desenvolvimento usa os candles, eventos ou detalhes estruturados disponíveis.

<a id="calculo-exemplo-084"></a>

### 084 — Price-volume trend

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-084), [janela do exemplo](data/084-price-volume-trend-exemplo.json) e [cálculo integral](calculos/084-price-volume-trend-completo.json.gz).

**Exemplo didático do texto original.** Retorno de 2% com volume 1.000 adiciona 20 à série.

```math
0{,}02\times1000=20.
```

**Desenvolvimento do exemplo histórico.**

```math
PVT=(-128{,}37267582)+1152{,}19416(59721{,}61/60440-1)\approx (-142{,}06765865).
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| PVT; início zero | 3999 | 2026-11-24T15:00:00Z | $(-142{,}06765865)$ |

Unidade declarada no anexo: Volume ponderado.

<a id="calculo-exemplo-085"></a>

### 085 — Pring's special K

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-085), [janela do exemplo](data/085-pring-s-special-k-exemplo.json) e [cálculo integral](calculos/085-pring-s-special-k-completo.json.gz).

**Exemplo didático do texto original.** Vários componentes positivos podem sustentar o Special K enquanto oscilações curtas apenas reduzem sua inclinação.

**Desenvolvimento do exemplo histórico.**

```math
SpecialK=(-1{,}12957741)+(-4{,}48970954)+(-8{,}81597207)+(-5{,}82634274)+2{,}42603462+0{,}51653989+(-3{,}1520744)+(-21{,}69171301)+(-11{,}4385446)+(-34{,}79318132)+(-63{,}56365267)+(-87{,}35990569)\approx (-239{,}31809893).
```

```math
Sinal=\frac{(-24101{,}44985799)}{100}\approx (-241{,}01449858).
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| SpecialK | 3999 | 2026-11-24T15:00:00Z | $(-239{,}31809893)$ |
| SinalSMA100+SMA100 | 3999 | 2026-11-24T15:00:00Z | $(-241{,}01449858)$ |

Unidade declarada no anexo: Índice.

<a id="calculo-exemplo-086"></a>

### 086 — Rank correlation index

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-086), [janela do exemplo](data/086-rank-correlation-index-exemplo.json) e [cálculo integral](calculos/086-rank-correlation-index-completo.json.gz).

**Exemplo didático do texto original.** Preços estritamente crescentes na janela aproximam o RCI de +100.

**Desenvolvimento do exemplo histórico.**

```math
RCI_{14}=100\times(-46{,}5)/227{,}5\approx (-20{,}43956044).
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| RCI 14 | 3999 | 2026-11-24T15:00:00Z | $(-20{,}43956044)$ |

Unidade declarada no anexo: Correlação por postos ×100.

<a id="calculo-exemplo-087"></a>

### 087 — Rate of change

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-087), [janela do exemplo](data/087-rate-of-change-exemplo.json) e [cálculo integral](calculos/087-rate-of-change-completo.json.gz).

**Exemplo didático do texto original.** Preço de 100 para 110 em dez barras gera ROC(10)=10%.

```math
100(110/100-1)=10\%.
```

**Desenvolvimento do exemplo histórico.**

```math
ROC_{10}=100(59721{,}61/60628{,}99-1)\approx (-1{,}49661078).
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| ROC 10 | 3999 | 2026-11-24T15:00:00Z | $(-1{,}49661078)$ |

Unidade declarada no anexo: Retorno (%).

<a id="calculo-exemplo-088"></a>

### 088 — RCI ribbon

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-088), [janela do exemplo](data/088-rci-ribbon-exemplo.json) e [cálculo integral](calculos/088-rci-ribbon-completo.json.gz).

**Exemplo didático do texto original.** RCI curto voltando para cima enquanto os longos permanecem positivos pode sugerir retomada no modelo.

**Desenvolvimento do exemplo histórico.**

```math
RCI_{9}=100\times(-6)/60\approx (-10).
```

```math
RCI_{26}=100\times(-1255{,}5)/1462{,}5\approx (-85{,}84615385).
```

```math
RCI_{52}=100\times(-4384)/11713\approx (-37{,}42849825).
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| RCI 9 | 3999 | 2026-11-24T15:00:00Z | $(-10)$ |
| RCI 26 | 3999 | 2026-11-24T15:00:00Z | $(-85{,}84615385)$ |
| RCI 52 | 3999 | 2026-11-24T15:00:00Z | $(-37{,}42849825)$ |

Unidade declarada no anexo: Correlação por postos ×100.

<a id="calculo-exemplo-089"></a>

### 089 — Relative strength index

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-089), [janela do exemplo](data/089-relative-strength-index-exemplo.json) e [cálculo integral](calculos/089-relative-strength-index-completo.json.gz).

**Exemplo didático do texto original.** Ganho médio 2 e perda média 1 produzem RS=2 e RSI≈66,7.

```math
RS=2/1=2,\qquad RSI=100-100/(1+2)\approx66{,}6667.
```

**Desenvolvimento do exemplo histórico.**

```math
RSI_{14}=100-100/(1+127{,}13289719/197{,}74528874)\approx 39{,}13248186.
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| RSI 14 | 3999 | 2026-11-24T15:00:00Z | $39{,}13248186$ |

Unidade declarada no anexo: Escala 0-100.

<a id="calculo-exemplo-090"></a>

### 090 — Relative vigor index

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-090), [janela do exemplo](data/090-relative-vigor-index-exemplo.json) e [cálculo integral](calculos/090-relative-vigor-index-completo.json.gz).

**Exemplo didático do texto original.** Fechamentos repetidamente acima da abertura tendem a favorecer valores positivos.

**Desenvolvimento do exemplo histórico.**

```math
Vigor=(-17{,}08266667)/561{,}10866667\approx (-0{,}03044449).
```

```math
Sinal=((-0{,}03044449)+2\times(-0{,}01298048)+2\times(-0{,}06979561)+(-0{,}15400912))/6\approx (-0{,}0583343).
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| Relative Vigor 10 | 3999 | 2026-11-24T15:00:00Z | $(-0{,}03044449)$ |
| Sinal simétrico4 | 3999 | 2026-11-24T15:00:00Z | $(-0{,}0583343)$ |

Unidade declarada no anexo: Razão.

<a id="calculo-exemplo-091"></a>

### 091 — Relative volatility index

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-091), [janela do exemplo](data/091-relative-volatility-index-exemplo.json) e [cálculo integral](calculos/091-relative-volatility-index-completo.json.gz).

**Exemplo didático do texto original.** Leitura acima de 50 sugere maior contribuição de volatilidade associada a movimentos positivos.

**Desenvolvimento do exemplo histórico.**

```math
RVI=100\times166{,}36368771/(166{,}36368771+259{,}55261791)\approx 39{,}06018284.
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| RVI: desvio10, Wilder14 | 3999 | 2026-11-24T15:00:00Z | $39{,}06018284$ |

Unidade declarada no anexo: Escala 0-100.

<a id="calculo-exemplo-092"></a>

### 092 — Relative volume at time

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-092), [janela do exemplo](data/092-relative-volume-at-time-exemplo.json) e [cálculo integral](calculos/092-relative-volume-at-time-completo.json.gz).

**Exemplo didático do texto original.** Volume de 200 às 10h frente à média de 100 nesse horário dá razão 2.

```math
200/100=2.
```

**Desenvolvimento do exemplo histórico.**

```math
RV=1152{,}19416/(1751{,}89312+457{,}87684+1811{,}40397+5996{,}14161+1213{,}38723)\times5\approx 0{,}51296619.
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| Volume relativo no mesmo horário | 3999 | 2026-11-24T15:00:00Z | $0{,}51296619$ |

Unidade declarada no anexo: Razão.

<a id="calculo-exemplo-093"></a>

### 093 — Rob Booker - intraday pivot points

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-093), [janela do exemplo](data/093-rob-booker-intraday-pivot-points-exemplo.json) e [cálculo integral](calculos/093-rob-booker-intraday-pivot-points-completo.json.gz).

**Exemplo didático do texto original.** Um pivô de quatro horas sem interseção por candles pode permanecer como referência horizontal.

A ilustração original menciona quatro horas; a configuração histórica desta ficha usa blocos UTC de oito horas.

**Desenvolvimento do exemplo histórico.**

```math
P=(60996+57381{,}45+59943{,}7)/3\approx59440{,}38333333,\quad t_{confirmacao}=3935.
```

```math
\sum_{j=3928}^{3935}\mathbf1[L_j\leq 59440{,}38333333\leq H_j]=0.
```

```math
P_{ultimo}=(61682{,}01+59455{,}31+60436{,}01)/3\approx 60524{,}44333333.
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| Pivô do bloco anterior | 3999 | 2026-11-24T15:00:00Z | $60524{,}44333333$ |

Unidade declarada no anexo: Índice.

<a id="calculo-exemplo-094"></a>

### 094 — Rob Booker - Knoxville divergence

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-094), [janela do exemplo](data/094-rob-booker-knoxville-divergence-exemplo.json) e [cálculo integral](calculos/094-rob-booker-knoxville-divergence-completo.json.gz).

**Exemplo didático do texto original.** Preço fazendo máxima maior enquanto momentum cai e RSI está sobrecomprado pode gerar sinal de baixa.

**Desenvolvimento do exemplo histórico.**

```math
Momentum_{20}=59721{,}61-61257{,}77\approx (-1536{,}16).
```

Nenhuma divergência foi confirmada dentro da janela gráfica. A série do oscilador continua disponível; não se desloca um evento antigo para o exemplo recente.
**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| Momentum20 | 3999 | 2026-11-24T15:00:00Z | $(-1536{,}16)$ |

Unidade declarada no anexo: Índice.

<a id="calculo-exemplo-095"></a>

### 095 — Rob Booker - missed pivot points

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-095), [janela do exemplo](data/095-rob-booker-missed-pivot-points-exemplo.json) e [cálculo integral](calculos/095-rob-booker-missed-pivot-points-completo.json.gz).

**Exemplo didático do texto original.** Vários pivôs não tocados próximos entre si formam uma faixa de interesse no gráfico.

**Desenvolvimento do exemplo histórico.**

```math
P=(71514{,}01+67568+68314)/3\approx69132{,}00333333,\quad t_{confirmacao}=3767.
```

```math
\sum_{j=3744}^{3767}\mathbf1[L_j\leq 69132{,}00333333\leq H_j]=0.
```

Esta ficha não publica uma série escalar na seção “Valores do exemplo”; o desenvolvimento usa os candles, eventos ou detalhes estruturados disponíveis.

<a id="calculo-exemplo-096"></a>

### 096 — Rob Booker - reversal

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-096), [janela do exemplo](data/096-rob-booker-reversal-exemplo.json) e [cálculo integral](calculos/096-rob-booker-reversal-completo.json.gz).

**Exemplo didático do texto original.** MACD cruza acima de zero com %K abaixo da sobrevenda e pode formar a marca verde, conforme parâmetros.

**Desenvolvimento do exemplo histórico.**

```math
MACD_{3998}=(-291{,}15179094),\quad MACD_{3999}=(-324{,}29124769),\quad \%K_{3999}=30{,}71428912.
```

Condições de alta e baixa no candle final: $0$ e $0$. Eventos na janela: 0.
**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| MACD12/26 | 3999 | 2026-11-24T15:00:00Z | $(-324{,}29124769)$ |
| EstocásticoK14,3 | 3999 | 2026-11-24T15:00:00Z | $30{,}71428912$ |

Unidade declarada no anexo: Índice.

<a id="calculo-exemplo-097"></a>

### 097 — Rob Booker - Ziv ghost pivots

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-097), [janela do exemplo](data/097-rob-booker-ziv-ghost-pivots-exemplo.json) e [cálculo integral](calculos/097-rob-booker-ziv-ghost-pivots-completo.json.gz).

**Exemplo didático do texto original.** Durante a semana, a projeção do pivô da próxima semana muda à medida que H, L e C correntes mudam.

A descrição original é semanal; o exemplo histórico usa projeção diária UTC.

**Desenvolvimento do exemplo histórico.**

```math
\widetilde P=(61682{,}01+59390{,}86+59721{,}61)/3\approx 60264{,}82666667.
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| Pivô do próximo dia: projeção em formação | 3999 | 2026-11-24T15:00:00Z | $60264{,}82666667$ |

Unidade declarada no anexo: Índice.

<a id="calculo-exemplo-098"></a>

### 098 — RSI divergence indicator

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-098), [janela do exemplo](data/098-rsi-divergence-indicator-exemplo.json) e [cálculo integral](calculos/098-rsi-divergence-indicator-completo.json.gz).

**Exemplo didático do texto original.** Preço faz fundo menor, RSI faz fundo maior: divergência regular de alta.

**Desenvolvimento do exemplo histórico.**

```math
RSI_{14}=100-100/(1+127{,}13289719/197{,}74528874)\approx 39{,}13248186.
```

```math
P_{3963}=61959{,}93\gt 61669{,}99=P_{3948},\quad Osc_{3963}=59{,}00361514\lt 60{,}3914827=Osc_{3948},\quad t_{confirmacao}=3963+5=3968.
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| RSI14 | 3999 | 2026-11-24T15:00:00Z | $39{,}13248186$ |

Unidade declarada no anexo: Índice.

<a id="calculo-exemplo-099"></a>

### 099 — RSI Estocástico

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-099), [janela do exemplo](data/099-rsi-estocastico-exemplo.json) e [cálculo integral](calculos/099-rsi-estocastico-completo.json.gz).

**Exemplo didático do texto original.** RSI atual próximo do maior RSI da janela faz o Stoch RSI se aproximar de 1, ou 100 na escala percentual.

**Desenvolvimento do exemplo histórico.**

```math
StochRSI_K=\frac{41{,}59925493+100+39{,}1468706}{3}\approx 60{,}24870851.
```

```math
StochRSI_D=\frac{64{,}8683201+73{,}73756851+60{,}24870851}{3}\approx 66{,}28486571.
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| Stoch RSI %K | 3999 | 2026-11-24T15:00:00Z | $60{,}24870851$ |
| %D SMA3 | 3999 | 2026-11-24T15:00:00Z | $66{,}28486571$ |

Unidade declarada no anexo: Escala 0-100.

<a id="calculo-exemplo-100"></a>

### 100 — SAR Parabólico

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-100), [janela do exemplo](data/100-sar-parabolico-exemplo.json) e [cálculo integral](calculos/100-sar-parabolico-completo.json.gz).

**Exemplo didático do texto original.** Pontos abaixo do preço acompanham uma fase de alta no modelo; acima acompanham uma fase de baixa.

**Desenvolvimento do exemplo histórico.**

```math
\widetilde{SAR}_{3999}=60855{,}17655522+0{,}1(59390{,}86-60855{,}17655522)\approx60708{,}7448997.
```

```math
SAR_{3999}=60708{,}7448997\approx 60708{,}7448997.
```

O candidato passa pelas restrições das duas barras anteriores e pela regra de reversão; os números acima preservam o estado da recorrência.
**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| Parabolic SAR | 3999 | 2026-11-24T15:00:00Z | $60708{,}7448997$ |

Unidade declarada no anexo: Preço (USDT).

<a id="calculo-exemplo-101"></a>

### 101 — Sazonalidade

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-101), [janela do exemplo](data/101-sazonalidade-exemplo.json) e [cálculo integral](calculos/101-sazonalidade-completo.json.gz).

**Exemplo didático do texto original.** A média dos retornos de novembro em vários anos pode ser comparada com a média dos demais meses.

**Desenvolvimento do exemplo histórico.**

```math
\bar r_{nov}=(52{,}2351849+(-7{,}09504646)+(-16{,}23709051)+8{,}90357849+37{,}15355415+(-17{,}56076951))/6\approx 9{,}56656851.
```

```math
s_{nov}=\sqrt{4261{,}42285741/(6-1)}\approx 29{,}19391326.
```

A ficha é mensal, não uma leitura do último candle. Contagens e estatísticas dos doze meses aparecem no quadro abaixo.

| Mês | Amostras | Média (%) | Desvio amostral (%) |
|---|---|---|---|
| 01 | 8 | $7{,}52681363$ | $19{,}87201484$ |
| 02 | 6 | $5{,}71609932$ | $22{,}39646875$ |
| 03 | 5 | $(-2{,}21456683)$ | $18{,}53705187$ |
| 04 | 7 | $8{,}52283552$ | $19{,}86159745$ |
| 05 | 8 | $(-6{,}04959604)$ | $16{,}76921539$ |
| 06 | 7 | $(-4{,}20043865)$ | $20{,}98108447$ |
| 07 | 8 | $8{,}27960057$ | $10{,}96172168$ |
| 08 | 7 | $(-3{,}15391023)$ | $13{,}46698695$ |
| 09 | 8 | $(-0{,}81922755)$ | $7{,}69210495$ |
| 10 | 9 | $17{,}7317263$ | $19{,}1867881$ |
| 11 | 6 | $9{,}56656851$ | $29{,}19391326$ |
| 12 | 8 | $1{,}2692251$ | $17{,}58876452$ |
Esta ficha não publica uma série escalar na seção “Valores do exemplo”; o desenvolvimento usa os candles, eventos ou detalhes estruturados disponíveis.

<a id="calculo-exemplo-102"></a>

### 102 — Simple moving average

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-102), [janela do exemplo](data/102-simple-moving-average-exemplo.json) e [cálculo integral](calculos/102-simple-moving-average-completo.json.gz).

**Exemplo didático do texto original.** Fechamentos 100, 102 e 104 produzem SMA(3)=102.

```math
(100+102+104)/3=102.
```

**Desenvolvimento do exemplo histórico.**

```math
SMA_{20}=\frac{1210970{,}13}{20}\approx 60548{,}5065.
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| SMA 20 | 3999 | 2026-11-24T15:00:00Z | $60548{,}5065$ |

Unidade declarada no anexo: Preço (USDT).

<a id="calculo-exemplo-103"></a>

### 103 — SMI ergodic indicator

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-103), [janela do exemplo](data/103-smi-ergodic-indicator-exemplo.json) e [cálculo integral](calculos/103-smi-ergodic-indicator-completo.json.gz).

**Exemplo didático do texto original.** Valor positivo acima do sinal descreve impulso líquido positivo em relação à oscilação total suavizada.

**Desenvolvimento do exemplo histórico.**

```math
Ergodic=(-56{,}03513821)/298{,}55814626\approx (-0{,}18768585).
```

```math
Sinal=0{,}33333333\times (-0{,}18768585)+0{,}66666667\times (-0{,}19908708)\approx (-0{,}19528667).
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| SMI Ergodic 5/20 | 3999 | 2026-11-24T15:00:00Z | $(-0{,}18768585)$ |
| Sinal EMA5 | 3999 | 2026-11-24T15:00:00Z | $(-0{,}19528667)$ |

Unidade declarada no anexo: Razão.

<a id="calculo-exemplo-104"></a>

### 104 — SMI ergodic oscillator

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-104), [janela do exemplo](data/104-smi-ergodic-oscillator-exemplo.json) e [cálculo integral](calculos/104-smi-ergodic-oscillator-completo.json.gz).

**Exemplo didático do texto original.** Histograma acima de zero indica SMI Ergodic acima de sua EMA de sinal.

**Desenvolvimento do exemplo histórico.**

```math
ErgodicOsc=(-0{,}18768585)-(-0{,}19528667)\approx 0{,}00760082.
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| SMI Ergodic - sinal | 3999 | 2026-11-24T15:00:00Z | $0{,}00760082$ |

Unidade declarada no anexo: Diferença de razões.

<a id="calculo-exemplo-105"></a>

### 105 — Smoothed moving average

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-105), [janela do exemplo](data/105-smoothed-moving-average-exemplo.json) e [cálculo integral](calculos/105-smoothed-moving-average-completo.json.gz).

**Exemplo didático do texto original.** Com N=10, média anterior 100 e preço 110, a atualização usual produz 101.

```math
(9\times100+110)/10=101.
```

A conta didática usa período 10; o histórico usa RMA20.

**Desenvolvimento do exemplo histórico.**

```math
RMA_{20}=(19\times60785{,}11736078+59721{,}61)/20\approx 60731{,}94199274.
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| SMMA 20 (Wilder) | 3999 | 2026-11-24T15:00:00Z | $60731{,}94199274$ |

Unidade declarada no anexo: Preço (USDT).

<a id="calculo-exemplo-106"></a>

### 106 — Stochastic momentum index

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-106), [janela do exemplo](data/106-stochastic-momentum-index-exemplo.json) e [cálculo integral](calculos/106-stochastic-momentum-index-completo.json.gz).

**Exemplo didático do texto original.** Fechamento acima do centro da janela favorece SMI positivo; níveis ±40 são referências comuns.

**Desenvolvimento do exemplo histórico.**

```math
SMI=200\times3{,}49065227/1481{,}24828827\approx 0{,}47131224.
```

```math
Sinal=0{,}5\times 0{,}47131224+0{,}5\times (-2{,}25099054)\approx (-0{,}88983915).
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| Stochastic Momentum Index 10/3 | 3999 | 2026-11-24T15:00:00Z | $0{,}47131224$ |
| Sinal EMA3 | 3999 | 2026-11-24T15:00:00Z | $(-0{,}88983915)$ |

Unidade declarada no anexo: Escala aproximada -100 a 100.

<a id="calculo-exemplo-107"></a>

### 107 — Supertrend

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-107), [janela do exemplo](data/107-supertrend-exemplo.json) e [cálculo integral](calculos/107-supertrend-completo.json.gz).

**Exemplo didático do texto original.** Preço fechando acima da linha de resistência do modelo pode mudar o estado para alta.

**Desenvolvimento do exemplo histórico.**

```math
U_{3999}=61500{,}33121515,\quad D_{3999}=58639{,}70230432,\quad z_{3999}=-1,\quad C_{3999}=59721{,}61.
```

```math
Supertrend=U_{3999}\approx 61500{,}33121515.
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| Supertrend10 ×3 | 3999 | 2026-11-24T15:00:00Z | $61500{,}33121515$ |

Unidade declarada no anexo: Preço (USDT).

<a id="calculo-exemplo-108"></a>

### 108 — Technical ratings

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-108), [janela do exemplo](data/108-technical-ratings-exemplo.json) e [cálculo integral](calculos/108-technical-ratings-completo.json.gz).

**Exemplo didático do texto original.** Pontuação geral acima de 0,5 corresponde à categoria Strong Buy na documentação consultada.

A referência original à pontuação geral não muda a configuração histórica: somente MAs com 15 votos, sem rating All.

**Desenvolvimento do exemplo histórico.**

```math
Rating_{MAs}=(0-14+0\times1)/15\approx (-0{,}93333333).
```

Votos por componente: SMA10: $-1$, EMA10: $-1$, SMA20: $-1$, EMA20: $-1$, SMA30: $-1$, EMA30: $-1$, SMA50: $-1$, EMA50: $-1$, SMA100: $-1$, EMA100: $-1$, SMA200: $-1$, EMA200: $-1$, HMA9: $-1$, VWMA20: $-1$, Ichimoku9/26/52: $0$.
**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| TechnicalRating: grupoMAs15 | 3999 | 2026-11-24T15:00:00Z | $(-0{,}93333333)$ |

Unidade declarada no anexo: Índice.

<a id="calculo-exemplo-109"></a>

### 109 — Time-weighted average price

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-109), [janela do exemplo](data/109-time-weighted-average-price-exemplo.json) e [cálculo integral](calculos/109-time-weighted-average-price-completo.json.gz).

**Exemplo didático do texto original.** Três intervalos iguais a 100, 110 e 120 geram referência temporal média de 110.

```math
(100+110+120)/3=110.
```

**Desenvolvimento do exemplo histórico.**

```math
TWAP=966378{,}1675/16\approx 60398{,}63546875.
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| TWAP diárioUTC OHLC4 | 3999 | 2026-11-24T15:00:00Z | $60398{,}63546875$ |

Unidade declarada no anexo: Preço (USDT).

<a id="calculo-exemplo-110"></a>

### 110 — Trading sessions

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-110), [janela do exemplo](data/110-trading-sessions-exemplo.json) e [cálculo integral](calculos/110-trading-sessions-completo.json.gz).

**Exemplo didático do texto original.** Marcar janelas de Londres e Nova York permite observar sobreposição de atividade.

**Desenvolvimento do exemplo histórico.**

```math
h_{UTC}=15,\quad\mathbf1[7\leq h\lt 15]=0,\quad\mathbf1[13\leq h\lt 21]=1.
```

O candle final pertence somente ao recorte UTC 13–21. São recortes analíticos, sem calendário oficial de bolsas.
Esta ficha não publica uma série escalar na seção “Valores do exemplo”; o desenvolvimento usa os candles, eventos ou detalhes estruturados disponíveis.

<a id="calculo-exemplo-111"></a>

### 111 — Trend strength index

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-111), [janela do exemplo](data/111-trend-strength-index-exemplo.json) e [cálculo integral](calculos/111-trend-strength-index-completo.json.gz).

**Exemplo didático do texto original.** Alta quase linear tende a +1; queda regular, a -1; ausência de relação linear, a zero.

**Desenvolvimento do exemplo histórico.**

```math
TrendStrength=(-47777{,}825)/59491{,}90058993\approx (-0{,}80309798).
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| Trend Strength Index20 | 3999 | 2026-11-24T15:00:00Z | $(-0{,}80309798)$ |

Unidade declarada no anexo: Correlação (-1 a 1).

<a id="calculo-exemplo-112"></a>

### 112 — Triple exponential moving average

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-112), [janela do exemplo](data/112-triple-exponential-moving-average-exemplo.json) e [cálculo integral](calculos/112-triple-exponential-moving-average-completo.json.gz).

**Exemplo didático do texto original.** Após mudança de direção, pode reagir mais rápido que a EMA convencional de mesmo período.

**Desenvolvimento do exemplo histórico.**

```math
TEMA=3\times60518{,}76810567-3\times60938{,}28437371+61098{,}13485436\approx 59839{,}58605023.
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| TEMA20 | 3999 | 2026-11-24T15:00:00Z | $59839{,}58605023$ |

Unidade declarada no anexo: Preço (USDT).

<a id="calculo-exemplo-113"></a>

### 113 — True strength index

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-113), [janela do exemplo](data/113-true-strength-index-exemplo.json) e [cálculo integral](calculos/113-true-strength-index-completo.json.gz).

**Exemplo didático do texto original.** Mais variações positivas persistentes tendem a levar o TSI para cima e acima de zero.

**Desenvolvimento do exemplo histórico.**

```math
TSI=100\times(-46{,}55634961)/291{,}23590365\approx (-15{,}98578645).
```

```math
Sinal=0{,}25\times (-15{,}98578645)+0{,}75\times (-14{,}26690138)\approx (-14{,}69662265).
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| True Strength Index25/13 | 3999 | 2026-11-24T15:00:00Z | $(-15{,}98578645)$ |
| Sinal EMA7 | 3999 | 2026-11-24T15:00:00Z | $(-14{,}69662265)$ |

Unidade declarada no anexo: Índice.

<a id="calculo-exemplo-114"></a>

### 114 — Ulcer index

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-114), [janela do exemplo](data/114-ulcer-index-exemplo.json) e [cálculo integral](calculos/114-ulcer-index-completo.json.gz).

**Exemplo didático do texto original.** Recuos de 0%, -5% e -10% dão leitura quadrática de aproximadamente 6,45%, nessa janela ilustrativa.

```math
\sqrt{(0^2+(-5)^2+(-10)^2)/3}\approx6{,}4550\%.
```

**Desenvolvimento do exemplo histórico.**

```math
Ulcer=\sqrt{106{,}68654255/14}\approx 2{,}76051939.
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| Ulcer Index14 | 3999 | 2026-11-24T15:00:00Z | $2{,}76051939$ |

Unidade declarada no anexo: Índice (%).

<a id="calculo-exemplo-115"></a>

### 115 — Ultimate oscillator

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-115), [janela do exemplo](data/115-ultimate-oscillator-exemplo.json) e [cálculo integral](calculos/115-ultimate-oscillator-completo.json.gz).

**Exemplo didático do texto original.** As três janelas positivas em conjunto podem sustentar o oscilador acima da região central.

**Desenvolvimento do exemplo histórico.**

```math
UO=100(4\times0{,}53056828+2\times0{,}49177964+0{,}49074937)/7\approx 51{,}37973943.
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| Ultimate Oscillator7/14/28 | 3999 | 2026-11-24T15:00:00Z | $51{,}37973943$ |

Unidade declarada no anexo: Escala 0-100.

<a id="calculo-exemplo-116"></a>

### 116 — Up/down volume

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-116), [janela do exemplo](data/116-up-down-volume-exemplo.json) e [cálculo integral](calculos/116-up-down-volume-completo.json.gz).

**Exemplo didático do texto original.** Em uma hora, intrabarras podem somar 600 de volume positivo e 400 negativo.

```math
600+400=1000.
```

**Desenvolvimento do exemplo histórico.**

```math
Volume=544{,}54761+607{,}64655\approx 1152{,}19416.
```

O segundo componente é exibido como negativo apenas no gráfico; a soma de conservação usa sua magnitude positiva.
**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| UpVolume1m | 3999 | 2026-11-24T15:00:00Z | $544{,}54761$ |
| DownVolume1m (visual negativo) | 3999 | 2026-11-24T15:00:00Z | $(-607{,}64655)$ |

Unidade declarada no anexo: Volume (BTC).

<a id="calculo-exemplo-117"></a>

### 117 — Visible average price

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-117), [janela do exemplo](data/117-visible-average-price-exemplo.json) e [cálculo integral](calculos/117-visible-average-price-completo.json.gz).

**Exemplo didático do texto original.** Mostrar só uma fase de alta pode elevar a média em comparação com uma janela visual mais longa.

**Desenvolvimento do exemplo histórico.**

```math
Media_{visivel}=\frac{14992676{,}98}{240}\approx 62469{,}48741667.
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| Média deC na janela visível | 3999 | 2026-11-24T15:00:00Z | $62469{,}48741667$ |

Unidade declarada no anexo: Preço (USDT).

<a id="calculo-exemplo-118"></a>

### 118 — Volatility stop

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-118), [janela do exemplo](data/118-volatility-stop-exemplo.json) e [cálculo integral](calculos/118-volatility-stop-completo.json.gz).

**Exemplo didático do texto original.** ATR maior pode afastar a proteção; continuidade de alta pode elevar a linha de acompanhamento.

**Desenvolvimento do exemplo histórico.**

```math
ATR_{20}=659{,}87579848,\quad S_{3998}=61037{,}75351916,\quad M=62250{,}41,\quad m=59721{,}61.
```

```math
VStop=\min(61037{,}75351916,61041{,}36159696)\approx 61037{,}75351916.
```

O valor final aplica a recorrência de extremos de fechamento e eventual reinicialização na mudança de estado.
**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| Volatility Stop20 ×2 | 3999 | 2026-11-24T15:00:00Z | $61037{,}75351916$ |

Unidade declarada no anexo: Preço (USDT).

<a id="calculo-exemplo-119"></a>

### 119 — Volume

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-119), [janela do exemplo](data/119-volume-exemplo.json) e [cálculo integral](calculos/119-volume-completo.json.gz).

**Exemplo didático do texto original.** Uma barra com 500 BTC significa essa quantidade negociada durante o intervalo.

```math
V=500\ \mathrm{BTC}.
```

**Desenvolvimento do exemplo histórico.**

```math
Volume=1152{,}19416\approx 1152{,}19416.
```

```math
SMA_{20}(V)=\frac{17319{,}95432}{20}\approx 865{,}997716.
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| Volume por candle | 3999 | 2026-11-24T15:00:00Z | $1152{,}19416$ |
| SMA20 do volume | 3999 | 2026-11-24T15:00:00Z | $865{,}997716$ |

Unidade declarada no anexo: Volume (unidades).

<a id="calculo-exemplo-120"></a>

### 120 — Volume delta

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-120), [janela do exemplo](data/120-volume-delta-exemplo.json) e [cálculo integral](calculos/120-volume-delta-completo.json.gz).

**Exemplo didático do texto original.** Compra agressora de 60 BTC e venda agressora de 40 BTC resultam em delta +20 BTC.

```math
60-40=20\ \mathrm{BTC}.
```

O exemplo didático usa agressão por negócio. O histórico estima delta por direção de candles de um minuto; os métodos não são equivalentes.

**Desenvolvimento do exemplo histórico.**

```math
\Delta_C=544{,}54761-607{,}64655\approx (-63{,}09894).
```

```math
(O,H,L,C)_{3999}=(0,0,(-214{,}95589),(-63{,}09894)).
```

O fechamento é a soma das contribuições de um minuto. Máxima e mínima são os extremos do percurso acumulado, incluindo a abertura; não são extremos do preço de BTC.
**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| Delta1m, fechamento | 3999 | 2026-11-24T15:00:00Z | $(-63{,}09894)$ |

Unidade declarada no anexo: Delta (BTC).

<a id="calculo-exemplo-121"></a>

### 121 — Vortex indicator

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-121), [janela do exemplo](data/121-vortex-indicator-exemplo.json) e [cálculo integral](calculos/121-vortex-indicator-completo.json.gz).

**Exemplo didático do texto original.** VI+ cruzando acima de VI- é uma leitura de ganho relativo de direção positiva.

**Desenvolvimento do exemplo histórico.**

```math
VI^+=7534{,}31/8995{,}35\approx 0{,}8375783.
```

```math
VI^-=10143{,}35/8995{,}35\approx 1{,}12762149.
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| VI+14 | 3999 | 2026-11-24T15:00:00Z | $0{,}8375783$ |
| VI-14 | 3999 | 2026-11-24T15:00:00Z | $1{,}12762149$ |

Unidade declarada no anexo: Razão.

<a id="calculo-exemplo-122"></a>

### 122 — VWAP auto-anchored

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-122), [janela do exemplo](data/122-vwap-auto-anchored-exemplo.json) e [cálculo integral](calculos/122-vwap-auto-anchored-completo.json.gz).

**Exemplo didático do texto original.** A âncora pode reiniciar em um novo período ou ser definida por um extremo recente configurado.

A descrição admite outras âncoras; o exemplo histórico reinicia a cada 72 barras.

**Desenvolvimento do exemplo histórico.**

```math
VWAP=\frac{\sum_{j=3960}^{3999}TP_jV_j}{\sum_{j=3960}^{3999}V_j}=\frac{2631543053{,}66682339}{42780{,}15891}\approx 61513{,}16686792.
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| VWAP: âncoras automáticas por período | 3999 | 2026-11-24T15:00:00Z | $61513{,}16686792$ |

Unidade declarada no anexo: Preço (USDT).

<a id="calculo-exemplo-123"></a>

### 123 — Weighted moving average

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-123), [janela do exemplo](data/123-weighted-moving-average-exemplo.json) e [cálculo integral](calculos/123-weighted-moving-average-completo.json.gz).

**Exemplo didático do texto original.** Preços 100, 102 e 104, com pesos 1, 2 e 3, geram WMA≈102,67.

```math
(1\times100+2\times102+3\times104)/(1+2+3)\approx102{,}6667.
```

**Desenvolvimento do exemplo histórico.**

```math
WMA_{20}=12667408{,}54/210\approx 60320{,}99304762.
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| WMA20 | 3999 | 2026-11-24T15:00:00Z | $60320{,}99304762$ |

Unidade declarada no anexo: Preço (USDT).

<a id="calculo-exemplo-124"></a>

### 124 — Williams alligator

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-124), [janela do exemplo](data/124-williams-alligator-exemplo.json) e [cálculo integral](calculos/124-williams-alligator-completo.json.gz).

**Exemplo didático do texto original.** Linhas separadas e ordenadas para cima sugerem uma fase direcional; entrelaçadas sugerem indefinição.

**Desenvolvimento do exemplo histórico.**

```math
Alligator_{13}=((13-1)\times61110{,}00377539+60428{,}415)/13\approx 61057{,}57386959.
```

```math
Alligator_{8}=((8-1)\times60736{,}77352696+59737{,}08)/8\approx 60611{,}81183609.
```

```math
Alligator_{5}=((5-1)\times60275{,}83452088+60404{,}885)/5\approx 60301{,}6446167.
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| Mandíbula: SMMA13, deslocada8 | 3999 | 2026-11-24T15:00:00Z | $61057{,}57386959$ |
| Dentes: SMMA8, deslocada5 | 3999 | 2026-11-24T15:00:00Z | $60611{,}81183609$ |
| Lábios: SMMA5, deslocada3 | 3999 | 2026-11-24T15:00:00Z | $60301{,}6446167$ |

Unidade declarada no anexo: Preço (USDT).

<a id="calculo-exemplo-125"></a>

### 125 — Williams fractal

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-125), [janela do exemplo](data/125-williams-fractal-exemplo.json) e [cálculo integral](calculos/125-williams-fractal-completo.json.gz).

**Exemplo didático do texto original.** Um fundo só fica confirmado quando fecham as duas barras posteriores que preservam o padrão.

**Desenvolvimento do exemplo histórico.**

```math
j_{extremo}=3989,\quad j_{confirmacao}=3989+2=3991,\quad P=60768{,}56.
```

```math
j_{extremo}=3994,\quad j_{confirmacao}=3994+2=3996,\quad P=59390{,}86.
```

Topo e fundo da tabela podem pertencer a candles de confirmação diferentes; não são preços simultâneos do último candle.
**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| Topo confirmado | 3991 | 2026-11-24T07:00:00Z | $60768{,}56$ |
| Fundo confirmado | 3996 | 2026-11-24T12:00:00Z | $59390{,}86$ |

Unidade declarada no anexo: Índice.

<a id="calculo-exemplo-126"></a>

### 126 — Zigzag

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-126), [janela do exemplo](data/126-zigzag-exemplo.json) e [cálculo integral](calculos/126-zigzag-completo.json.gz).

**Exemplo didático do texto original.** Um filtro de desvio percentual pode ignorar pequenas correções e conectar somente oscilações maiores.

**Desenvolvimento do exemplo histórico.**

```math
\left|59390{,}86/64603{,}12-1\right|\approx0{,}08068124\geq0{,}02.
```

Últimos extremos selecionados: $3974$ e $3994$, confirmados em $3977$ e $3997$. A conexão é retrospectiva e a perna mais recente pode mudar.
Esta ficha não publica uma série escalar na seção “Valores do exemplo”; o desenvolvimento usa os candles, eventos ou detalhes estruturados disponíveis.

<a id="calculo-exemplo-127"></a>

### 127 — Índice de movimento direcional

Fontes: [ficha do relatório](relatorio_127_indicadores_tradingview.md#indicador-127), [janela do exemplo](data/127-indice-de-movimento-direcional-exemplo.json) e [cálculo integral](calculos/127-indice-de-movimento-direcional-completo.json.gz).

**Exemplo didático do texto original.** +DI acima de -DI com ADX crescente descreve predomínio positivo e tendência ganhando intensidade.

**Desenvolvimento do exemplo histórico.**

```math
DI^+=100\times113{,}390413/662{,}30006402\approx 17{,}1207009.
```

```math
DI^-=100\times183{,}21164032/662{,}30006402\approx 27{,}66293562.
```

```math
ADX=(13\times19{,}59851365+23{,}54037221)/14\approx 19{,}88007498.
```

**Valores publicados no exemplo, com maior precisão.** Cada linha usa a última observação válida de sua própria série dentro da janela.

| Série | Índice do cálculo | Abertura UTC do candle | Valor |
|---|---|---|---|
| +DI14 | 3999 | 2026-11-24T15:00:00Z | $17{,}1207009$ |
| -DI14 | 3999 | 2026-11-24T15:00:00Z | $27{,}66293562$ |
| ADX14 | 3999 | 2026-11-24T15:00:00Z | $19{,}88007498$ |

Unidade declarada no anexo: Índice DMI/ADX.


[Voltar à metodologia](metodologia_calculos.md)
