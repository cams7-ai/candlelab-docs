# Relatório dos 127 indicadores do TradingView — edição Markdown com exemplos históricos

Preparado para César Antônio de Magalhães · 24 de novembro de 2026.

Conversão ampliada do [relatorio_127_indicadores_tradingview.pdf](fontes/relatorio_127_indicadores_tradingview.pdf), seguindo a organização do tutorial `tutorial_estrategias_cripto_candles.md` e as decisões dos últimos prompts. As 127 definições, os exemplos aritméticos e os cuidados do texto de origem foram preservados. Cada ficha inclui gráfico novo, parâmetros e arquivos numéricos separados. Os 127 gráficos originais foram extraídos e vinculados para comparação.

## Revisão dos gráficos incompletos

Nesta revisão, as fichas 003/004/035 usam um universo real e explícito de cinco pares; a ficha 063 usa efemérides astronômicas; e a ficha 074 usa OpenInterest real de BTCUSDT em futuros, separado do Spot. Os respectivos JSONs/CSVs e origens foram incluídos. Restou somente a ficha 083 sem valores de consenso de analistas, pois essa entrada não foi obtida e não pode ser deduzida dos candles. O Technical Ratings está configurado na opção MAs, com 15 componentes calculados — uma opção válida do indicador.

## O que é real e o que é uma adaptação

Os novos gráficos utilizam **candles históricos reais BTC/USDT Spot de 1h**, com timestamps UTC. O trecho gráfico comum contém as 240 barras mais recentes disponíveis na coleta: **2026-11-14T16:00:00Z a 2026-11-24T15:59:59.999000Z**. Os cálculos usam **4.000 candles contínuos**, iniciados em **2026-06-11T00:00:00Z**, para aquecimento. O histórico de **81.149 candles**, de agosto 2017 a 24/11/2026, foi preservado para rastreabilidade e sazonalidade; os 127 indicadores não foram recalculados em todas as 81.149 barras, e não existe alegação de backtest desse universo.

Os arquivos de BTC/USDT usados no relatório anterior foram reaproveitados com os respectivos SHA-256 e a mesma data de corte. Os dados de **ETH/USDT de 1h** para correlação e de **BTC/USDT de 1m** para delta/UpDownVolume foram obtidos e preservados como complemento. A origem e os horários de coleta constam em [origemBTC](fontes/origem_btc_historico.json) e [dados complementares](fontes/origem_dados_complementares.json).

A classificação de cada ficha distingue cálculo, aproximação, adaptação, visualização retrospectiva e dados externos ausentes. Um algoritmo matemático implementado sobre cotações reais não é certificação de igualdade com a versão atual do built-in do TradingView. Seleção automática de âncoras, formatos visuais, inicialização e filtros podem diferir.

## Relação com os últimos pedidos sobre lucro

**Indicador não é estratégia.** ATR, volume, correlação, médias, fases da Lua e ferramentas geométricas não definem por si só entrada, saída, quantidade e risco. Portanto, este pacote não inventa operações lucrativas para cada indicador, não transforma um toque numa linha em compra/venda e não atribui retorno a regras que oPDF não definiu.

Os exemplos são recentes e seus valores são reais; não foram escolhidos por lucro. Para procurar a operação lucrativa mais recente de uma estratégia baseada num indicador, é necessário definir regras completas e custos, como no pacote anterior das 23 estratégias. Todos os sinais aqui representam condições de cálculo, não ordens preenchidas. Taxas e slippage não são aplicados a indicadores, porque não há carteira negociada neste documento.

## Convenções e limites

| Item | Convenção |
|---|---|
| Par / mercado / intervalo | BTCUSDT / Binance Spot /1h |
| Fuso e tempos do JSON | UTC; Unix emmilissegundos |
| OHLCV | Abertura, máxima, mínima, fechamento e volume-base BTC |
| Janela de cálculo |4.000 candles contínuos, sem preenchimento artificial de lacunas |
| Janela comum do gráfico | Últimas 240 horas; exceções: WideLine 60 horas e sazonalidade mensal |
| Precisão do JSON | Valores float 64; ausência numérica=`null`, não zero inventado |
| Dados intrabar | Candles reais de 1m; o cálculo por direção estima pressão, não classifica negócios individuais |
| Correlação | Pearson dos retornos de BTC/USDT e ETH/USDT, alinhados peloUTC |
| Amplitude | Universo real fixo BTC/ETH/BNB/SOL/XRP contraUSDT; não é toda a bolsa |
| Fases lunares | Efemérides AstronomyEngine 2.1.19 nas datasUTC dos candles |
| OpenInterest | Dataset separado BTCUSDT USD-M Futures; nunca atribuído aoSpot |
| Deslocamentos gráficos | Ichimoku e Alligator são identificados; não representam preços futuros |
| Pivôs/divergências | Confirmação registrada depois das barras à direita; não antecipada para o extremo |
| Parâmetros | Fixos e informados em cada ficha; sem otimização posterior |
| Carteira / resultado financeiro | Não simulados; indicador isolado não define negociação |

Os exemplos aritméticos do texto original podem usar preços redondos hipotéticos; estão identificados e não pertencem aos novos candles. Os gráficos antigos dentro de `images/originais_pdf` continuam simulados. Dados externos não disponíveis não são preenchidos com universos fictícios, OpenInterest Spot, projeções de analistas ou fases lunares inventadas.

## Cálculos separados e uso no CandleLab

Os parâmetros e os cálculos completos ficam em `calculos/`. Os JSONs curtos em `data/` descrevem cada exemplo, com o índice e o vínculo para os cálculos integrais. O arquivo comum [BTCUSDT-1h-janela-recente-klines.json](data/BTCUSDT-1h-janela-recente-klines.json) é um array puro dos 12 campos da Binance, adequado à importação de candles. Cada JSON de exemplo informa seu deslocamento dentro dessa janela comum.

Arquivos `.json.gz` e `.csv.gz` podem ser abertos por gzip/Python ou pelo script [descompactar anexos](scripts/descompactar_anexos.py). As imagens dependem da pasta `images` ao lado do Markdown; extraia todo oZIP antes de abrir. O arquivo [metodologia_calculos.md](metodologia_calculos.md) explica fórmulas, inicialização, classificação e reprodução.

**Para análise por IA:** a referência a uma imagem não comprova leitura de seus pixels. Use os JSONs e CSV correspondentes para conferir os valores. Os campos`status`, `series`, `events` e`details` distinguem falta de dados, valores do indicador e confirmações temporais.

## Códigos dos indicadores cadastrados no CandleLab

**Cadastro conferido em 08/12/2026**, no código local da aplicação 0.4.0. A data e os dados históricos dos exemplos permanecem os do estudo original.

O índice e as fichas informam os IDs canônicos para novas análises, no formato `CÓDIGO@VERSÃO`. Esse é o campo `id` dos itens de `GET /api/v1/indicators`. O número da ficha identifica sua posição no relatório; o sufixo do código identifica o contrato de cálculo, não seu período nem a versão da aplicação.

O [mapa de cobertura 0.4.0](../docs/cobertura_v0.4.0.json) foi alinhado aos **126 registros canônicos** de [`indicator_catalog()`](../../candlelab-api/candlelab/domain/indicators/runtime.py). Os **16 nomes antigos são aliases de compatibilidade**, fora desse registro. O contrato HTTP `INDICATORS@2` lista os canônicos em `items` e os aliases em um mapa separado; `GET /api/v1/indicators/{indicator_id}` descreve cada contrato ou alias sob demanda.

As **127 fichas** não correspondem a 127 IDs distintos: um cálculo pode atender a várias fichas ou modos. As fichas **021, 066 e 117** continuam sendo visualizações web sem registro de cálculo na API. Os aliases reutilizam os cálculos canônicos, com os parâmetros, políticas e saídas históricos; não são indicadores adicionais a selecionar junto com o destino. O estudo `TECHNICAL_RATINGS_MTF@1` permanece separado de `TECHNICAL_RATINGS@3`, pois agrega intervalos UTC confirmados.

A [tabela dos 16 aliases e as políticas de reprodução](../docs/refatoracao_v0.4.0.md#indicadores-unificados-e-compatibilidade) distingue configuração pública, compatibilidade, normalização no banco e reuso dos núcleos. As diferenças de aquecimento, arredondamento Decimal e primeiro candle permanecem explícitas. A conferência é do código local e não atesta uma implantação remota.

O cadastro não certifica equivalência integral com os indicadores proprietários do TradingView. Permanecem as adaptações e limites descritos no [fechamento 0.4.0](../docs/fechamento_pendencias_v0.4.0.md). Em particular, `ANALYST_PRICE_TARGET@1` aceita importação externa e um mock explicitamente fictício; o estudo original da ficha 083 continua sem consenso real de analistas.

### Carregamento de fontes na aplicação — 10/12/2026

A interface de `OPEN_INTEREST@1` abre em **Carregar fonte → Buscar na Binance Futures**, com símbolo vinculado à sessão, intervalo das observações e início/fim em UTC editáveis dentro do período da sessão. A consulta oficial usa `https://fapi.binance.com/futures/data/openInterestHist`, com paginação automática e disponibilidade nos últimos 30 dias. **Enviar JSON** e a biblioteca persistente continuam disponíveis para históricos preservados. A demonstração usa o seletor **Fonte da consulta**, com a opção **Demonstração — reprodução histórica 074**; ambiente e rota antigos permanecem para testes e compatibilidade. `ANALYST_PRICE_TARGET@1` continua com importação JSON, fonte de demonstração de consenso e exemplo local; a Binance Futures não fornece consenso de analistas. Consulte os guias de [fontes auxiliares](../docs/fontes_auxiliares_indicadores.md), [Open Interest](../docs/open_interest_v0.4.0.md), [Price Target](../docs/analyst_price_target_v0.4.0.md) e a [validação dos fluxos](../docs/validacao_fontes_mockoon_v0.4.0.md). Os estudos históricos abaixo não são recalculados por essa mudança.

### Outros códigos presentes no catálogo da API

Além dos códigos associados às fichas pelo mapa de cobertura, o catálogo contém os 5 registros canônicos abaixo. Eles possuem fontes, saídas ou convenções próprias; não são os aliases removidos do catálogo.

| Código cadastrado | Nome no catálogo da API |
|---|---|
| `CVD@1` | Delta acumulado por agressor Binance |
| `TAKER_VOLUME@1` | Volume agressor comprador/vendedor e delta |
| `TRUE_RANGE_MEAN@1` | Média simples do True Range |
| `VOLATILITY@1` | ATR e ADX Wilder |
| `VOLUME_MEAN@1` | Média de volume anterior |

`CVD@1` usa delta por agressor Binance; a ficha 034 aponta para `CVD_INTRABAR@1`, baseado em intrabarras. A existência de ambos não torna suas fontes ou seus resultados intercambiáveis.

<a id="indice"></a>
## Índice dos 127 indicadores

**Fichas e códigos não têm correspondência um a um.** Os 127 itens preservam a organização do relatório original; um mesmo código do CandleLab pode atender a mais de uma ficha por meio de saídas diferentes. As fichas [016 — ADX](#indicador-016) e [127 — DMI](#indicador-127), por exemplo, usam `DMI@1`: a primeira apresenta `adx`; a segunda apresenta `plus_di`, `minus_di` e `adx`. `atr` é uma saída auxiliar desse código.

### Como interpretar a coluna Família

A coluna **Família** agrupa os indicadores pela dimensão que ajudam a observar ou pela função que exercem na análise. É uma classificação descritiva deste relatório: as categorias podem se sobrepor, e um indicador pode ter usos além da família indicada. A família não informa a fórmula, a qualidade do sinal, a disponibilidade na API nem a fidelidade ao TradingView; os códigos, a coluna **Natureza do exemplo novo** e as fichas detalham esses aspectos.

Os 32 valores distintos usados no índice significam:

| Valor na coluna Família | Significado no relatório | Exemplo no índice |
|---|---|---|
| Amplitude de mercado | Participação de vários ativos em um movimento, agregando altas, baixas ou seus volumes. Aqui, o universo é o conjunto definido de cinco pares, e não todo o mercado. | Advance-decline line (003) |
| Calendário | Eventos definidos por datas, usados como referência temporal. A classificação não implica relação causal com preços. | Moon phases (063) |
| Calendário e desempenho | Resultados históricos agrupados por períodos do calendário para observar sazonalidade. | Sazonalidade (101) |
| Calendário e visualização | Marcação visual de sessões ou faixas de horário sobre o gráfico. | Trading sessions (110) |
| Ciclos | Oscilações do preço em torno de uma referência, procurando destacar movimentos cíclicos pela remoção de parte da tendência. | Detrended price oscillator (036) |
| Derivativos | Informações específicas de contratos derivativos, como a quantidade de contratos em aberto. Open interest não equivale ao volume negociado no período. | Open interest (074) |
| Desempenho | Variação do preço em relação a uma referência, geralmente expressa em percentual. Não representa, por si só, o retorno de uma carteira. | Performance (076) |
| Divergência | Comparação entre extremos do preço e de um oscilador para identificar movimentos que deixam de se confirmar mutuamente. | RSI divergence indicator (098) |
| Estrutura | Organização geométrica do preço: pivôs, extremos, gaps, níveis, linhas e canais que servem de referência. | Auto fib retracement (012) |
| Estrutura e tendência | Limites de preço que também ajudam a acompanhar direção e possíveis rompimentos. | Donchian channels (037) |
| Estrutura e volume | Níveis de preço identificados com apoio da distribuição do volume negociado. | Auto key levels - BETA (013) |
| Fluxo | Estimativa do saldo de pressão compradora e vendedora por meio do delta de volume, por barra ou acumulado. Neste estudo, usa intrabarras e não a classificação individual de negócios. | Cumulative volume delta (034) |
| Indicador composto | Síntese das leituras de vários indicadores em uma classificação agregada. O resultado depende dos componentes e da modalidade escolhida. | Technical ratings (108) |
| Momentum | Intensidade, velocidade ou persistência do movimento do preço, medida por variações ou pela posição relativa em uma janela. Extremos de osciladores não garantem reversão. | Relative strength index (089) |
| Momentum e volatilidade | Posição relativa do preço dentro de bandas cuja largura acompanha a dispersão dos preços. | Bandas de Bollinger %B (020) |
| Médias | Suavização ou agregação dos preços para criar uma referência, com pesos por tempo, recência ou volume, conforme o indicador. | Simple moving average (102) |
| Projeções de analistas | Estimativas externas de preços-alvo, dependentes de uma fonte de analistas. Não são deduzidas apenas dos candles; o consenso real não está disponível neste estudo. | Price target (083) |
| Regime de mercado | Caracterização do comportamento do preço, como predominância de tendência ou de movimentos laterais e entrecortados. | Choppiness index (030) |
| Relação entre séries | Associação estatística entre duas séries. Neste estudo, a correlação usa retornos alinhados de BTC/USDT e ETH/USDT; associação não demonstra causalidade. | Correlation coefficient (033) |
| Reversão | Condições usadas para sinalizar uma possível mudança de direção do preço, sujeitas a confirmação e falsos sinais. | Rob Booker - reversal (096) |
| Risco e drawdown | Magnitude e persistência das quedas em relação a máximas anteriores da janela. Drawdown é o recuo em relação a um pico de referência. | Ulcer index (114) |
| Saídas e risco | Níveis móveis de proteção ou saída, normalmente ajustados por extremos e volatilidade. A execução e o dimensionamento da posição dependem de regras adicionais. | Chandelier exit (028) |
| Saídas e tendência | Linhas que acompanham a direção do movimento e também podem servir de referência para saída ou mudança de posição. | Supertrend (107) |
| Tendência | Direção, força ou persistência do movimento. Nem todo indicador dessa família informa direção: o ADX, por exemplo, mede força. | Average directional index (016) |
| Tendência e estrutura | Direção do movimento combinada com linhas e regiões de referência para suporte e resistência. | Nuvem Ichimoku (072) |
| Tendência e volatilidade | Referência central de preço acompanhada de faixas que descrevem sua dispersão. | Mediana (060) |
| Visualização | Forma de apresentar, sobrepor ou resumir informações no gráfico para facilitar a leitura. Os itens dessa família no índice são visualizações web sem ID de cálculo na API. | Multi-time period charts (066) |
| Volatilidade | Amplitude ou dispersão das oscilações do preço. Mede quanto o preço varia, sem necessariamente indicar a direção. | Amplitude média verdadeira (007) |
| Volatilidade e momentum | Oscilador que compara a volatilidade associada a movimentos de alta e de baixa para avaliar sua predominância relativa. | Relative volatility index (091) |
| Volatilidade e tendência | Faixas em torno de uma média que contextualizam afastamentos do preço e sua direção. No Envelope, a distância percentual é configurada e não mede diretamente a volatilidade realizada. | Envelope (041) |
| Volume | Atividade negociada e medidas derivadas de sua relação com preços ou tempo. O volume total de uma barra, isoladamente, não identifica o lado agressor das negociações. | Volume (119) |
| Volume e momentum | Osciladores que combinam preço e volume para avaliar a intensidade relativa dos movimentos. | Money flow index (062) |

Os rótulos combinados preservam a nomenclatura do índice. A ordem dos termos destaca o enfoque da ficha, sem estabelecer categorias mutuamente exclusivas: **Estrutura e tendência** e **Tendência e estrutura**, por exemplo, compartilham dimensões de análise. O mesmo vale para **Momentum e volatilidade** e **Volatilidade e momentum**, assim como para **Tendência e volatilidade** e **Volatilidade e tendência**; consulte a explicação e a fórmula de cada ficha para distinguir os indicadores.

| Nº | Indicador | Código cadastrado no CandleLab | Família | Natureza do exemplo novo |
|---|---|---|---|---|
| 001 | [24-hour volume](#indicador-001) | `VOLUME_24H@1` | Volume | Cálculo sobre dados reais |
| 002 | [Accumulation/distribution](#indicador-002) | `ADL@1` | Volume | Cálculo sobre dados reais |
| 003 | [Advance-decline line](#indicador-003) | `BREADTH_LINE@1` | Amplitude de mercado | Universo real definido: 5 pares Binance Spot |
| 004 | [Advance-decline ratio](#indicador-004) | `BREADTH_RATIO@1` | Amplitude de mercado | Universo real definido: 5 pares Binance Spot |
| 005 | [Advance-decline ratio (bars)](#indicador-005) | `ADVANCE_DECLINE_BARS@1` | Momentum | Cálculo sobre dados reais |
| 006 | [Amplitude média diária](#indicador-006) | `DAILY_ADR@1` | Volatilidade | Cálculo sobre dados reais |
| 007 | [Amplitude média verdadeira](#indicador-007) | `ATR@2` | Volatilidade | Cálculo sobre dados reais |
| 008 | [Arnaud Legoux moving average](#indicador-008) | `ALMA@1` | Médias | Cálculo sobre dados reais |
| 009 | [Aroon](#indicador-009) | `AROON@1` | Tendência | Cálculo sobre dados reais |
| 010 | [Aroon oscillator](#indicador-010) | `AROON@1` | Tendência | Cálculo sobre dados reais |
| 011 | [Auto fib extension](#indicador-011) | `PIVOT_FIB_EXTENSION@1` | Estrutura | Adaptação explícita sobre dados reais |
| 012 | [Auto fib retracement](#indicador-012) | `PIVOT_FIB_RETRACEMENT@1` | Estrutura | Adaptação explícita sobre dados reais |
| 013 | [Auto key levels - BETA](#indicador-013) | `PRIOR_DAY_VOLUME_PROFILE@1` | Estrutura e volume | Aproximação sobre dados reais |
| 014 | [Auto pitchfork](#indicador-014) | `PIVOT_PITCHFORK@1` | Estrutura | Adaptação explícita sobre dados reais |
| 015 | [Auto trendlines - BETA](#indicador-015) | `PIVOT_TRENDLINE@1` | Estrutura | Adaptação explícita sobre dados reais |
| 016 | [Average directional index](#indicador-016) | `DMI@1` | Tendência | Cálculo sobre dados reais |
| 017 | [Awesome oscillator](#indicador-017) | `AWESOME_OSCILLATOR@1` | Momentum | Cálculo sobre dados reais |
| 018 | [Balance of power](#indicador-018) | `BALANCE_OF_POWER@1` | Momentum | Cálculo sobre dados reais |
| 019 | [Bandas de Bollinger](#indicador-019) | `BOLLINGER@1` | Volatilidade | Cálculo sobre dados reais |
| 020 | [Bandas de Bollinger %B](#indicador-020) | `BOLLINGER_METRICS@1` | Momentum e volatilidade | Cálculo sobre dados reais |
| 021 | [Barras de Bollinger](#indicador-021) | Sem ID na API — visualização web | Visualização | Cálculo sobre dados reais |
| 022 | [BBTrend](#indicador-022) | `BBTREND@1` | Tendência | Cálculo sobre dados reais |
| 023 | [CCI Woodies](#indicador-023) | `WOODIES_CCI@1` | Momentum | Aproximação sobre dados reais |
| 024 | [Chaikin money flow](#indicador-024) | `CMF@1` | Volume | Cálculo sobre dados reais |
| 025 | [Chaikin oscillator](#indicador-025) | `CHAIKIN_OSCILLATOR@1` | Volume | Cálculo sobre dados reais |
| 026 | [Chande Kroll stop](#indicador-026) | `CHANDE_KROLL@1` | Saídas e risco | Aproximação sobre dados reais |
| 027 | [Chande momentum oscillator](#indicador-027) | `CMO@1` | Momentum | Cálculo sobre dados reais |
| 028 | [Chandelier exit](#indicador-028) | `CHANDELIER_EXIT@1` | Saídas e risco | Aproximação sobre dados reais |
| 029 | [Chop zone](#indicador-029) | `CHOP_ZONE@1` | Regime de mercado | Adaptação explícita sobre dados reais |
| 030 | [Choppiness index](#indicador-030) | `CHOPPINESS@1` | Regime de mercado | Cálculo sobre dados reais |
| 031 | [Commodity channel index](#indicador-031) | `CCI@1` | Momentum | Cálculo sobre dados reais |
| 032 | [Coppock curve](#indicador-032) | `COPPOCK@1` | Momentum | Cálculo sobre dados reais |
| 033 | [Correlation coefficient](#indicador-033) | `CORRELATION@2` | Relação entre séries | Cálculo sobre dados reais |
| 034 | [Cumulative volume delta](#indicador-034) | `CVD_INTRABAR@1` | Fluxo | Cálculo sobre dados reais |
| 035 | [Cumulative volume index](#indicador-035) | `BREADTH_CVI@1` | Amplitude de mercado | Universo real definido: 5 pares Binance Spot |
| 036 | [Detrended price oscillator](#indicador-036) | `DPO@1` | Ciclos | Cálculo sobre dados reais |
| 037 | [Donchian channels](#indicador-037) | `DONCHIAN@3` | Estrutura e tendência | Cálculo sobre dados reais |
| 038 | [Double exponential moving average](#indicador-038) | `DEMA@1` | Médias | Cálculo sobre dados reais |
| 039 | [Ease of movement](#indicador-039) | `EASE_OF_MOVEMENT@1` | Volume | Cálculo sobre dados reais |
| 040 | [Elder's force index](#indicador-040) | `ELDER_FORCE@1` | Volume | Cálculo sobre dados reais |
| 041 | [Envelope](#indicador-041) | `ENVELOPE@1` | Volatilidade e tendência | Cálculo sobre dados reais |
| 042 | [Estocástico](#indicador-042) | `STOCHASTIC@1` | Momentum | Cálculo sobre dados reais |
| 043 | [Exponential moving average](#indicador-043) | `EMA@3` | Médias | Cálculo sobre dados reais |
| 044 | [Fisher transform](#indicador-044) | `FISHER@1` | Momentum | Cálculo sobre dados reais |
| 045 | [Força Altista Baixista](#indicador-045) | `BULL_BEAR_POWER@1` | Momentum | Cálculo sobre dados reais |
| 046 | [Gaps](#indicador-046) | `RANGE_GAPS@1` | Estrutura | Cálculo sobre dados reais |
| 047 | [Historical volatility](#indicador-047) | `HISTORICAL_VOLATILITY@1` | Volatilidade | Cálculo sobre dados reais |
| 048 | [Hull moving average](#indicador-048) | `HMA@1` | Médias | Cálculo sobre dados reais |
| 049 | [IFR de Connors](#indicador-049) | `CONNORS_RSI@1` | Momentum | Cálculo sobre dados reais |
| 050 | [Intervalo percentual de Williams](#indicador-050) | `WILLIAMS_R@1` | Momentum | Cálculo sobre dados reais |
| 051 | [Kaufman's adaptive moving average](#indicador-051) | `KAMA@1` | Médias | Cálculo sobre dados reais |
| 052 | [Keltner channels](#indicador-052) | `KELTNER@1` | Volatilidade | Cálculo sobre dados reais |
| 053 | [Klinger oscillator](#indicador-053) | `KLINGER@1` | Volume | Adaptação explícita sobre dados reais |
| 054 | [Know sure thing](#indicador-054) | `KST@1` | Momentum | Cálculo sobre dados reais |
| 055 | [Largura da Banda de Bollinger](#indicador-055) | `BOLLINGER_METRICS@1` | Volatilidade | Cálculo sobre dados reais |
| 056 | [Least squares moving average](#indicador-056) | `LSMA@1` | Médias | Cálculo sobre dados reais |
| 057 | [Linear regression channel](#indicador-057) | `ROLLING_REGRESSION_CHANNEL@1` | Estrutura | Visualização retrospectiva sobre dados reais |
| 058 | [Mass index](#indicador-058) | `MASS_INDEX@1` | Volatilidade | Cálculo sobre dados reais |
| 059 | [McGinley dynamic](#indicador-059) | `MCGINLEY@1` | Médias | Cálculo sobre dados reais |
| 060 | [Mediana](#indicador-060) | `MEDIAN_BANDS@1` | Tendência e volatilidade | Cálculo sobre dados reais |
| 061 | [Momentum](#indicador-061) | `MOMENTUM@1` | Momentum | Cálculo sobre dados reais |
| 062 | [Money flow index](#indicador-062) | `MFI@1` | Volume e momentum | Cálculo sobre dados reais |
| 063 | [Moon phases](#indicador-063) | `MOON_PHASES@1` | Calendário | Calendário lunar calculado pelas datas UTC reais |
| 064 | [Moving average crossover](#indicador-064) | `MA_CROSS@1` | Tendência | Cálculo sobre dados reais |
| 065 | [Moving average ribbon](#indicador-065) | `MA_RIBBON@2` | Médias | Cálculo sobre dados reais |
| 066 | [Multi-time period charts](#indicador-066) | Sem ID na API — visualização web | Visualização | Visualização retrospectiva sobre dados reais |
| 067 | [Média móvel convergente e divergente](#indicador-067) | `MACD@3` | Momentum | Cálculo sobre dados reais |
| 068 | [Média móvel ponderada por volume](#indicador-068) | `VWMA@1` | Médias | Cálculo sobre dados reais |
| 069 | [Média Móvel Tripla (TRIX)](#indicador-069) | `TRIX@1` | Momentum | Cálculo sobre dados reais |
| 070 | [Negative volume index](#indicador-070) | `NVI@1` | Volume | Cálculo sobre dados reais |
| 071 | [Net volume](#indicador-071) | `NET_VOLUME@1` | Volume | Cálculo sobre dados reais |
| 072 | [Nuvem Ichimoku](#indicador-072) | `ICHIMOKU@1` | Tendência e estrutura | Cálculo sobre dados reais |
| 073 | [On-balance volume](#indicador-073) | `OBV@1` | Volume | Cálculo sobre dados reais |
| 074 | [Open interest](#indicador-074) | `OPEN_INTEREST@1` | Derivativos | Exemplo real de futuros · separado do mercado Spot |
| 075 | [Percentage volume oscillator](#indicador-075) | `PVO@1` | Volume | Cálculo sobre dados reais |
| 076 | [Performance](#indicador-076) | `PERFORMANCE@1` | Desempenho | Cálculo sobre dados reais |
| 077 | [Pivot points high low](#indicador-077) | `PIVOTS@1` | Estrutura | Adaptação explícita sobre dados reais |
| 078 | [Pivot points standard](#indicador-078) | `PIVOTS_STANDARD@2` | Estrutura | Cálculo sobre dados reais |
| 079 | [Positive volume index](#indicador-079) | `PVI@1` | Volume | Cálculo sobre dados reais |
| 080 | [Preço médio ponderado por volume](#indicador-080) | `ANCHORED_VWAP@3` | Médias | Cálculo sobre dados reais |
| 081 | [Price momentum oscillator](#indicador-081) | `PMO@1` | Momentum | Cálculo sobre dados reais |
| 082 | [Price oscillator](#indicador-082) | `PPO@1` | Momentum | Cálculo sobre dados reais |
| 083 | [Price target](#indicador-083) | `ANALYST_PRICE_TARGET@1` | Projeções de analistas | Consenso de analistas não disponível neste estudo |
| 084 | [Price-volume trend](#indicador-084) | `PVT@1` | Volume | Cálculo sobre dados reais |
| 085 | [Pring's special K](#indicador-085) | `SPECIAL_K@1` | Momentum | Cálculo sobre dados reais |
| 086 | [Rank correlation index](#indicador-086) | `RCI@1` | Momentum | Cálculo sobre dados reais |
| 087 | [Rate of change](#indicador-087) | `ROC@1` | Momentum | Cálculo sobre dados reais |
| 088 | [RCI ribbon](#indicador-088) | `RCI_RIBBON@1` | Momentum | Cálculo sobre dados reais |
| 089 | [Relative strength index](#indicador-089) | `RSI@1` | Momentum | Cálculo sobre dados reais |
| 090 | [Relative vigor index](#indicador-090) | `RELATIVE_VIGOR@1` | Momentum | Cálculo sobre dados reais |
| 091 | [Relative volatility index](#indicador-091) | `RELATIVE_VOLATILITY@1` | Volatilidade e momentum | Cálculo sobre dados reais |
| 092 | [Relative volume at time](#indicador-092) | `RELATIVE_VOLUME_TIME@1` | Volume | Cálculo sobre dados reais |
| 093 | [Rob Booker - intraday pivot points](#indicador-093) | `UTC_BLOCK_PIVOT@1` | Estrutura | Adaptação explícita sobre dados reais |
| 094 | [Rob Booker - Knoxville divergence](#indicador-094) | `KNOXVILLE_DIVERGENCE@1` | Divergência | Adaptação explícita sobre dados reais |
| 095 | [Rob Booker - missed pivot points](#indicador-095) | `MISSED_PIVOT@1` | Estrutura | Adaptação explícita sobre dados reais |
| 096 | [Rob Booker - reversal](#indicador-096) | `ROB_BOOKER_REVERSAL@1` | Reversão | Adaptação explícita sobre dados reais |
| 097 | [Rob Booker - Ziv ghost pivots](#indicador-097) | `DEVELOPING_PIVOT@1` | Estrutura | Cálculo sobre dados reais |
| 098 | [RSI divergence indicator](#indicador-098) | `RSI_DIVERGENCE@1` | Divergência | Adaptação explícita sobre dados reais |
| 099 | [RSI Estocástico](#indicador-099) | `STOCH_RSI@1` | Momentum | Cálculo sobre dados reais |
| 100 | [SAR Parabólico](#indicador-100) | `PARABOLIC_SAR@1` | Saídas e tendência | Cálculo sobre dados reais |
| 101 | [Sazonalidade](#indicador-101) | `SEASONALITY_MONTH@1`, `SEASONALITY_CALENDAR@1` | Calendário e desempenho | Cálculo sobre dados reais |
| 102 | [Simple moving average](#indicador-102) | `SMA@1` | Médias | Cálculo sobre dados reais |
| 103 | [SMI ergodic indicator](#indicador-103) | `SMI_ERGODIC@1` | Momentum | Cálculo sobre dados reais |
| 104 | [SMI ergodic oscillator](#indicador-104) | `SMI_ERGODIC@1` | Momentum | Cálculo sobre dados reais |
| 105 | [Smoothed moving average](#indicador-105) | `SMMA@1` | Médias | Cálculo sobre dados reais |
| 106 | [Stochastic momentum index](#indicador-106) | `STOCHASTIC_MOMENTUM@1` | Momentum | Cálculo sobre dados reais |
| 107 | [Supertrend](#indicador-107) | `SUPERTREND@1` | Saídas e tendência | Cálculo sobre dados reais |
| 108 | [Technical ratings](#indicador-108) | `TECHNICAL_RATINGS@3`, `TECHNICAL_RATINGS_MTF@1` (ver ficha; exemplo histórico via alias) | Indicador composto | Technical Ratings · opção Médias (15 componentes) |
| 109 | [Time-weighted average price](#indicador-109) | `TWAP@2` | Médias | Cálculo sobre dados reais |
| 110 | [Trading sessions](#indicador-110) | `UTC_SESSIONS@1` | Calendário e visualização | Recorte horário ilustrativo sobre preços reais |
| 111 | [Trend strength index](#indicador-111) | `TREND_STRENGTH@1` | Tendência | Cálculo sobre dados reais |
| 112 | [Triple exponential moving average](#indicador-112) | `TEMA@1` | Médias | Cálculo sobre dados reais |
| 113 | [True strength index](#indicador-113) | `TRUE_STRENGTH@1` | Momentum | Cálculo sobre dados reais |
| 114 | [Ulcer index](#indicador-114) | `ULCER_INDEX@1` | Risco e drawdown | Cálculo sobre dados reais |
| 115 | [Ultimate oscillator](#indicador-115) | `ULTIMATE_OSCILLATOR@1` | Momentum | Cálculo sobre dados reais |
| 116 | [Up/down volume](#indicador-116) | `UP_DOWN_INTRABAR@1` | Volume | Cálculo sobre dados reais |
| 117 | [Visible average price](#indicador-117) | Sem ID na API — visualização web | Visualização | Visualização retrospectiva sobre dados reais |
| 118 | [Volatility stop](#indicador-118) | `VOLATILITY_STOP@1` | Saídas e risco | Adaptação explícita sobre dados reais |
| 119 | [Volume](#indicador-119) | `VOLUME@1` | Volume | Cálculo sobre dados reais |
| 120 | [Volume delta](#indicador-120) | `VOLUME_DELTA_INTRABAR@1` | Fluxo | Cálculo sobre dados reais |
| 121 | [Vortex indicator](#indicador-121) | `VORTEX@1` | Tendência | Cálculo sobre dados reais |
| 122 | [VWAP auto-anchored](#indicador-122) | `ANCHORED_VWAP@3` | Médias | Cálculo sobre dados reais |
| 123 | [Weighted moving average](#indicador-123) | `WMA@1` | Médias | Cálculo sobre dados reais |
| 124 | [Williams alligator](#indicador-124) | `WILLIAMS_ALLIGATOR@1` | Tendência | Cálculo sobre dados reais |
| 125 | [Williams fractal](#indicador-125) | `WILLIAMS_FRACTAL@1` | Estrutura | Adaptação explícita sobre dados reais |
| 126 | [Zigzag](#indicador-126) | `ZIGZAG_CONFIRMED@1` | Estrutura | Visualização retrospectiva sobre dados reais |
| 127 | [Índice de movimento direcional](#indicador-127) | `DMI@1` | Tendência | Cálculo sobre dados reais |

<a id="indicador-001"></a>
## 001 — 24-hour volume

**Código cadastrado no CandleLab:** `VOLUME_24H@1`.

**Família:** Volume · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

Soma o volume negociado nas últimas 24 horas corridas e o expressa em moeda. Pode usar candles menores e converter volume-base pelo preço escolhido.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Se as últimas 24 horas somam 20 mil BTC, a conversão para USDT depende dos preços usados em cada parcela.

**Cuidados:** Volume alto mostra atividade, sem dizer se o próximo movimento será de alta. A conversão por preço pode diferir do volume financeiro exato da Binance.

**Dados necessários:** OHLCV intradiário; câmbio se houver conversão.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Soma do quote asset volume Binance (campo 7) de 24 candles horários fechados. |
| Níveis de referência | [] |
| Tipo de exemplo | Cálculo sobre dados reais |
| rolling_hours | 24 |
| field_index | 7 |
| currency | USDT |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![24-hour volume — Cálculo sobre dados reais](images/001-24-hour-volume.png)

**Como ler:** Usa o valor negociado real em USDT, sem aproximar por preço típico×volume.

**Valores do exemplo:** Volume financeiro 24h exato em USDT: **1.32313e+09** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/001-24-hour-volume-exemplo.json)
- [Parâmetros exatos — JSON](calculos/001-24-hour-volume-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/001-24-hour-volume-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/001-24-hour-volume-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_001.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000668584-24-hour-volume/)
- [Vídeo no YouTube — 24-hour volume](https://www.youtube.com/watch?v=aetFVJadyE8)

A ficha corresponde à **página 5 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-002"></a>
## 002 — Accumulation/distribution

**Código cadastrado no CandleLab:** `ADL@1`.

**Família:** Volume · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

A ADL acumula volume ponderado pela posição do fechamento dentro da máxima e mínima: multiplicador = (2C-H-L)/(H-L). Fechar perto da máxima gera contribuição positiva.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Um candle com H=110, L=100, C=108 e V=1.000 acrescenta 600 à ADL.

**Cuidados:** Não mede compras líquidas reais e pode subir mesmo após um gap de baixa. Trate H=L explicitamente.

**Dados necessários:** OHLCV.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Multiplicador (2C-H-L)/(H-L), aplicado ao volume e acumulado desde a primeira barra. |
| Níveis de referência | [] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Accumulation/distribution — Cálculo sobre dados reais](images/002-accumulation-distribution.png)

**Como ler:** Compare o rumo da ADL ao preço. A linha pode discordar dele porque considera a posição do fechamento no candle.

**Valores do exemplo:** ADL: **30,025.7** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/002-accumulation-distribution-exemplo.json)
- [Parâmetros exatos — JSON](calculos/002-accumulation-distribution-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/002-accumulation-distribution-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/002-accumulation-distribution-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_002.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000501770-accumulation-distribution-adl/)
- [Vídeo no YouTube — Accumulation/distribution](https://www.youtube.com/watch?v=xLqbUsgkDtQ)

A ficha corresponde à **página 6 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-003"></a>
## 003 — Advance-decline line

**Código cadastrado no CandleLab:** `BREADTH_LINE@1`.

**Uso atual das fontes (08/12/2026):** A aplicação exibe as fontes do universo abertas, com um cartão por ativo, seletor de dataset e **Carregar fonte**. É possível buscar candles ou enviar JSON pelo modal; observações manuais ficam nas configurações avançadas. Todas as fontes do universo devem ser vinculadas para usar datasets. Consulte o [guia de fontes](../docs/fontes_auxiliares_indicadores.md).

**Família:** Amplitude de mercado · **Natureza do exemplo novo:** Universo real definido: 5 pares Binance Spot.

### O que é e como interpretar

Acumula a diferença entre a quantidade de ativos que subiram e a quantidade que caíram em um universo definido. Avalia a participação coletiva em uma tendência.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Com 70 ativos em alta e 30 em baixa, acrescenta 40 à linha.

**Cuidados:** Não pode ser reconstruída só com BTCUSDT. A composição do universo e ativos deslistados afetam o histórico.

**Dados necessários:** Vários ativos ou séries de amplitude.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Universo fixo BTC/ETH/BNB/SOL/XRP contra USDT; soma cumulativa de ativos em alta menos em baixa, por fechamento horário. |
| Níveis de referência | [] |
| Tipo de exemplo | Universo real definido: 5 pares Binance Spot |
| universe | ["BTCUSDT", "ETHUSDT", "BNBUSDT", "SOLUSDT", "XRPUSDT"] |
| universe_size | 5 |
| interval | 1h |
| market | Binance Spot |
| classification | C atual comparado a C anterior por ativo |
| unchanged | excluído de A/D; registrado separadamente |
| initial_bar | linha inicia zero; comparação inicial ausente |
| complete_market_index | false |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Advance-decline line — Universo real definido: 5 pares Binance Spot](images/003-advance-decline-line.png)

**Como ler:** Amplitude calculada com preços reais de cinco pares; não representa toda a Binance nem um índice de ações.

**Valores do exemplo:** Linha A/D: 5 pares Spot: **-65** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/003-advance-decline-line-exemplo.json)
- [Parâmetros exatos — JSON](calculos/003-advance-decline-line-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/003-advance-decline-line-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/003-advance-decline-line-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_003.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000589092-advance-decline-line/)
- [Vídeo no YouTube — Advance-decline line](https://www.youtube.com/watch?v=3QNRrRFlCZw)

A ficha corresponde à **página 7 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-004"></a>
## 004 — Advance-decline ratio

**Código cadastrado no CandleLab:** `BREADTH_RATIO@1`.

**Uso atual das fontes (08/12/2026):** O formulário usa o mesmo fluxo de fontes da Linha A/D: uma fonte por ativo do universo, com seleção, busca de candles e envio de JSON. O denominador zero permanece um resultado ausente do cálculo, sem indicar falta de candles. Consulte o [guia de fontes](../docs/fontes_auxiliares_indicadores.md).

**Família:** Amplitude de mercado · **Natureza do exemplo novo:** Universo real definido: 5 pares Binance Spot.

### O que é e como interpretar

Divide o número de ativos em alta pelo número de ativos em baixa. Acima de 1 indica mais participantes avançando no universo observado.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Sessenta ativos em alta e vinte em baixa produzem razão 3.

**Cuidados:** Não confundir com a versão Bars. É preciso definir universo, referência de fechamento e tratamento de denominador zero.

**Dados necessários:** Vários ativos ou séries de amplitude.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Mesmo universo real de cinco pares; número em alta dividido pelo número em baixa; fechamento contra hora anterior. |
| Níveis de referência | [1] |
| Tipo de exemplo | Universo real definido: 5 pares Binance Spot |
| universe | ["BTCUSDT", "ETHUSDT", "BNBUSDT", "SOLUSDT", "XRPUSDT"] |
| universe_size | 5 |
| interval | 1h |
| market | Binance Spot |
| classification | C atual comparado a C anterior por ativo |
| unchanged | excluído de A/D; registrado separadamente |
| initial_bar | linha inicia zero; comparação inicial ausente |
| complete_market_index | false |
| zero_declines | null; razão indefinida |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Advance-decline ratio — Universo real definido: 5 pares Binance Spot](images/004-advance-decline-ratio.png)

**Como ler:** Se nenhum ativo caiu, o denominador é zero: a razão fica ausente nessa hora. Isso é indefinição matemática, não falta do conjunto de dados.

**Valores do exemplo:** Razão A/D: 5 pares Spot: **0** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/004-advance-decline-ratio-exemplo.json)
- [Parâmetros exatos — JSON](calculos/004-advance-decline-ratio-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/004-advance-decline-ratio-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/004-advance-decline-ratio-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_004.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000589093-advance-decline-ratio/)

A ficha corresponde à **página 8 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-005"></a>
## 005 — Advance-decline ratio (bars)

**Código cadastrado no CandleLab:** `ADVANCE_DECLINE_BARS@1`.

**Família:** Momentum · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

Conta barras de alta e baixa do próprio símbolo dentro de uma janela e divide a primeira contagem pela segunda. Resume a predominância de candles positivos.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Em nove candles, seis de alta e três de baixa resultam em razão 2.

**Cuidados:** Não considera o tamanho de cada movimento: seis pequenas altas podem ser anuladas por uma grande queda. Confira a regra de classificação da implementação.

**Dados necessários:** OHLC.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Janela 20; alta se C>O e baixa se C<O; dojis excluídos. |
| Níveis de referência | [1] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Advance-decline ratio (bars) — Cálculo sobre dados reais](images/005-advance-decline-ratio-bars.png)

**Como ler:** O tamanho do corpo não entra na contagem: predominância numérica de altas não equivale a retorno positivo.

**Valores do exemplo:** Razão de candles de alta / baixa: **0.818182** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/005-advance-decline-ratio-bars-exemplo.json)
- [Parâmetros exatos — JSON](calculos/005-advance-decline-ratio-bars-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/005-advance-decline-ratio-bars-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/005-advance-decline-ratio-bars-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_005.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000644914-advance-decline-ratio-bars/)

A ficha corresponde à **página 9 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-006"></a>
## 006 — Amplitude média diária

**Código cadastrado no CandleLab:** `DAILY_ADR@1`.

**Família:** Volatilidade · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

O ADR mede a média das amplitudes diárias H-L de vários dias. Ajuda a dimensionar o deslocamento diário típico e comparar o dia atual com o histórico.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Amplitudes diárias de 100, 120 e 80 dão ADR de 100 unidades.

**Cuidados:** Diferentemente do ATR, não incorpora gaps usando o fechamento anterior. Não indica direção nem limite máximo do dia.

**Dados necessários:** OHLC diário.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Média das amplitudes H−L de 5 dias UTC anteriores completos; valor constante no dia atual. |
| Níveis de referência | [] |
| Tipo de exemplo | Cálculo sobre dados reais |
| completed_prior_days | 5 |
| timezone | UTC |
| include_current_day | false |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Amplitude média diária — Cálculo sobre dados reais](images/006-amplitude-media-diaria.png)

**Como ler:** Não usa a máxima/mínima futura do próprio dia.

**Valores do exemplo:** ADR5: somente dias UTC anteriores completos: **4,099.66** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/006-amplitude-media-diaria-exemplo.json)
- [Parâmetros exatos — JSON](calculos/006-amplitude-media-diaria-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/006-amplitude-media-diaria-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/006-amplitude-media-diaria-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_006.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000695003-average-daily-range-adr-indicator/)

A ficha corresponde à **página 10 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-007"></a>
## 007 — Amplitude média verdadeira

**Código cadastrado no CandleLab:** `ATR@2`.

**Família:** Volatilidade · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

O ATR suaviza o True Range: maior entre H-L, valor absoluto de H-C anterior e de L-C anterior. Mede o tamanho típico dos movimentos, incluindo gaps.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** ATR=500 USDT e multiplicador 2 correspondem a uma distância ilustrativa de 1.000 USDT.

**Cuidados:** Não diz se o preço vai subir ou cair. Período, suavização e unidade precisam ser iguais ao comparar plataformas.

**Dados necessários:** OHLC.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | True Range suavizado por Wilder em 14 barras. |
| Níveis de referência | [] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Amplitude média verdadeira — Cálculo sobre dados reais](images/007-amplitude-media-verdadeira.png)

**Como ler:** ATR maior significa maior amplitude típica; a direção do preço é observada no painel superior.

**Valores do exemplo:** ATR 14: **662.3** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/007-amplitude-media-verdadeira-exemplo.json)
- [Parâmetros exatos — JSON](calculos/007-amplitude-media-verdadeira-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/007-amplitude-media-verdadeira-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/007-amplitude-media-verdadeira-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_007.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000501823-average-true-range-atr/)

A ficha corresponde à **página 11 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-008"></a>
## 008 — Arnaud Legoux moving average

**Código cadastrado no CandleLab:** `ALMA@1`.

**Família:** Médias · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

A ALMA calcula uma média com pesos gaussianos. O deslocamento e a dispersão dos pesos controlam o equilíbrio entre suavidade e resposta às mudanças.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** ALMA de 20 barras inclinada para cima sugere aumento do preço suavizado nesse horizonte.

**Cuidados:** Ajustes muito responsivos ampliam sinais falsos. Não elimina atraso e não equivale a uma EMA de mesmo período.

**Dados necessários:** Preço.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Janela 20; offset 0,85; sigma 6; pesos gaussianos. |
| Níveis de referência | [] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Arnaud Legoux moving average — Cálculo sobre dados reais](images/008-arnaud-legoux-moving-average.png)

**Como ler:** Observe como o peso maior nas posições recentes acompanha mudanças do preço sem repetir cada oscilação.

**Valores do exemplo:** ALMA 20: **60,189.5** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/008-arnaud-legoux-moving-average-exemplo.json)
- [Parâmetros exatos — JSON](calculos/008-arnaud-legoux-moving-average-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/008-arnaud-legoux-moving-average-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/008-arnaud-legoux-moving-average-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_008.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000594683-arnaud-legoux-moving-average/)

A ficha corresponde à **página 12 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-009"></a>
## 009 — Aroon

**Código cadastrado no CandleLab:** `AROON@1`.

**Família:** Tendência · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

Aroon Up e Down medem quão recentes são a máxima e a mínima de uma janela, normalmente em escala 0-100. Extremos recentes aumentam a linha correspondente.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Uma máxima recém-formada coloca Aroon Up perto de 100; uma mínima antiga reduz Aroon Down.

**Cuidados:** Mede tempo desde extremos, não o tamanho do movimento. Em lateralizações as linhas podem alternar sem tendência útil.

**Dados necessários:** OHLC.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | 25 intervalos entre extremos; janela de 26 barras; empate favorece o extremo mais recente. |
| Níveis de referência | [30, 70] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Aroon — Cálculo sobre dados reais](images/009-aroon.png)

**Como ler:** Up perto de 100 significa máxima recente; Down perto de 100 significa mínima recente.

**Valores do exemplo:** Aroon Up 25: **0** (barra 2026-11-24T15:00:00Z)

Aroon Down 25: **80** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/009-aroon-exemplo.json)
- [Parâmetros exatos — JSON](calculos/009-aroon-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/009-aroon-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/009-aroon-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_009.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000501801-aroon-indicator/)

A ficha corresponde à **página 13 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-010"></a>
## 010 — Aroon oscillator

**Código cadastrado no CandleLab:** `AROON@1`.

**Família:** Tendência · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

Subtrai Aroon Down de Aroon Up e resume o balanço temporal dos extremos em uma linha entre -100 e 100.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Up=90 e Down=20 geram oscilador 70, favorecendo a leitura de altas recentes.

**Cuidados:** Cruzar zero não confirma rompimento nem rentabilidade. Oscilações curtas podem refletir somente a janela escolhida.

**Dados necessários:** OHLC.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Mesmas linhas Aroon 25; diferença em pontos. |
| Níveis de referência | [0] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Aroon oscillator — Cálculo sobre dados reais](images/010-aroon-oscillator.png)

**Como ler:** O sinal da linha resume qual extremo é mais recente. Zero não é garantia de mudança de tendência.

**Valores do exemplo:** Aroon Up - Down: **-80** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/010-aroon-oscillator-exemplo.json)
- [Parâmetros exatos — JSON](calculos/010-aroon-oscillator-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/010-aroon-oscillator-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/010-aroon-oscillator-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_010.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000773004-aroon-oscillator/)

A ficha corresponde à **página 14 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-011"></a>
## 011 — Auto fib extension

**Código cadastrado no CandleLab:** `PIVOT_FIB_EXTENSION@1`.

**Família:** Estrutura · **Natureza do exemplo novo:** Adaptação explícita sobre dados reais.

### O que é e como interpretar

Seleciona automaticamente pivôs e projeta extensões proporcionais de Fibonacci a partir de um movimento e sua correção. Mostra regiões geométricas de referência.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Um impulso de 100 a 120 e correção a 110 permite projetar 110+1,618×20=142,36.

**Cuidados:** A seleção de pivôs pode mudar. As projeções são hipóteses geométricas, sem probabilidade de acerto embutida.

**Dados necessários:** OHLC; pivôs confirmados.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Pivôs 3/3 reais; três âncoras confirmadas; C+r×(B−A), r=1/1,272/1,618; níveis só após confirmação de C. |
| Níveis de referência | [] |
| Tipo de exemplo | Adaptação explícita sobre dados reais |
| pivot_left | 3 |
| pivot_right | 3 |
| anchor_selection | last confirmed alternating pivots |
| equivalence_to_builtin | false |
| ratios | [1, 1.272, 1.618] |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Auto fib extension — Adaptação explícita sobre dados reais](images/011-auto-fib-extension.png)

**Como ler:** Adaptação geométrica independente; não replica a seleção automática do TradingView.

**Valores do exemplo:** Extensão 1: **60,309.5** (barra 2026-11-24T15:00:00Z)

Extensão 1.272: **60,559.3** (barra 2026-11-24T15:00:00Z)

Extensão 1.618: **60,877.2** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/011-auto-fib-extension-exemplo.json)
- [Parâmetros exatos — JSON](calculos/011-auto-fib-extension-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/011-auto-fib-extension-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/011-auto-fib-extension-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_011.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000612397-auto-fib-extension/)

A ficha corresponde à **página 15 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-012"></a>
## 012 — Auto fib retracement

**Código cadastrado no CandleLab:** `PIVOT_FIB_RETRACEMENT@1`.

**Família:** Estrutura · **Natureza do exemplo novo:** Adaptação explícita sobre dados reais.

### O que é e como interpretar

Identifica um movimento e marca retrações como 38,2%, 50% e 61,8%. Os níveis ajudam a descrever correções dentro do trecho selecionado.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Na alta de 100 a 120, retração de 50% fica em 110; de 61,8%, em 107,64.

**Cuidados:** O nível de 50% é convencional, não razão de Fibonacci. Novos extremos podem alterar as âncoras e redesenhar níveis.

**Dados necessários:** OHLC; pivôs confirmados.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Último movimento entre dois pivôs 3/3 reais; retrações 38,2/50/61,8%; só após confirmar o extremo final. |
| Níveis de referência | [] |
| Tipo de exemplo | Adaptação explícita sobre dados reais |
| pivot_left | 3 |
| pivot_right | 3 |
| anchor_selection | last confirmed alternating pivots |
| equivalence_to_builtin | false |
| ratios | [0.382, 0.5, 0.618] |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Auto fib retracement — Adaptação explícita sobre dados reais](images/012-auto-fib-retracement.png)

**Como ler:** Âncoras mudam os níveis; não há probabilidade de acerto embutida.

**Valores do exemplo:** Retração 0.382: **60,266.1** (barra 2026-11-24T15:00:00Z)

Retração 0.5: **60,536.4** (barra 2026-11-24T15:00:00Z)

Retração 0.618: **60,806.8** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/012-auto-fib-retracement-exemplo.json)
- [Parâmetros exatos — JSON](calculos/012-auto-fib-retracement-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/012-auto-fib-retracement-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/012-auto-fib-retracement-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_012.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000585089-auto-fib-retracement/)

A ficha corresponde à **página 16 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-013"></a>
## 013 — Auto key levels - BETA

**Código cadastrado no CandleLab:** `PRIOR_DAY_VOLUME_PROFILE@1`.

**Uso atual das fontes (08/12/2026):** O seletor permite carregar uma fonte auxiliar de 1m do mesmo ativo, com cobertura dos dias UTC anteriores exigidos pelo cálculo. A seleção de fonte não altera a aproximação histórica descrita nesta ficha. Consulte o [guia de fontes](../docs/fontes_auxiliares_indicadores.md).

**Família:** Estrutura e volume · **Natureza do exemplo novo:** Aproximação sobre dados reais.

### O que é e como interpretar

Traça níveis OHLC e níveis de perfil de volume, como POC, VAH e VAL, em períodos diários, semanais ou mensais. POC é o nível de maior volume do perfil.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** O preço pode se aproximar do POC anterior, uma referência de concentração histórica de negócios.

**Cuidados:** A reprodução fiel usa dados de menor intervalo e o mesmo algoritmo de perfil. Um candle diário isolado não revela volume por preço.

**Dados necessários:** OHLCV intradiário de menor intervalo.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | DiaUTC anterior;24 faixas; volume de cada candle real de 1m alocado ao preço típico; área de 70% expandida contiguamente a partir do POC. |
| Níveis de referência | [] |
| Tipo de exemplo | Aproximação sobre dados reais |
| bins | 24 |
| value_area_fraction | 0.7 |
| source_interval | 1m |
| price_allocation | HLC3 |
| period | previous complete UTC day |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Auto key levels - BETA — Aproximação sobre dados reais](images/013-auto-key-levels-beta.png)

**Como ler:** Aproximação por candles de 1m, não distribuição dos negócios por preço nem réplica exata do AutoKeyLevels.

**Valores do exemplo:** POC aprox.: **61,352.4** (barra 2026-11-24T15:00:00Z)

VAL aprox.: **60,386** (barra 2026-11-24T15:00:00Z)

VAH aprox.: **63,021.7** (barra 2026-11-24T15:00:00Z)

High dia anterior: **64,603.1** (barra 2026-11-24T15:00:00Z)

Low dia anterior: **60,386** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/013-auto-key-levels-beta-exemplo.json)
- [Parâmetros exatos — JSON](calculos/013-auto-key-levels-beta-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/013-auto-key-levels-beta-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/013-auto-key-levels-beta-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_013.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000783958-auto-key-levels/)

A ficha corresponde à **página 17 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-014"></a>
## 014 — Auto pitchfork

**Código cadastrado no CandleLab:** `PIVOT_PITCHFORK@1`.

**Família:** Estrutura · **Natureza do exemplo novo:** Adaptação explícita sobre dados reais.

### O que é e como interpretar

Escolhe três pivôs e constrói um garfo de Andrews: linha mediana e paralelas que organizam geometricamente o movimento.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Preço caminhando entre a mediana e a paralela superior descreve um canal ascendente no trecho escolhido.

**Cuidados:** Os pivôs automáticos podem ser substituídos. Um canal ajustado ao passado não garante suporte ou resistência futura.

**Dados necessários:** OHLC; pivôs confirmados.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Garfo de Andrews por três pivôs 3/3 reais; medianaA→ponto médioBC; paralelas por B e C; desenho após confirmação de C. |
| Níveis de referência | [] |
| Tipo de exemplo | Adaptação explícita sobre dados reais |
| pivot_left | 3 |
| pivot_right | 3 |
| anchor_selection | last confirmed alternating pivots |
| equivalence_to_builtin | false |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Auto pitchfork — Adaptação explícita sobre dados reais](images/014-auto-pitchfork.png)

**Como ler:** Seleção independente de três âncoras; não reproduz filtros do AutoPitchfork.

**Valores do exemplo:** Mediana: **60,331.1** (barra 2026-11-24T15:00:00Z)

ParalelaB: **61,379.4** (barra 2026-11-24T15:00:00Z)

ParalelaC: **59,282.8** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/014-auto-pitchfork-exemplo.json)
- [Parâmetros exatos — JSON](calculos/014-auto-pitchfork-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/014-auto-pitchfork-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/014-auto-pitchfork-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_014.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000657911-auto-pitchfork/)

A ficha corresponde à **página 18 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-015"></a>
## 015 — Auto trendlines - BETA

**Código cadastrado no CandleLab:** `PIVOT_TRENDLINE@1`.

**Família:** Estrutura · **Natureza do exemplo novo:** Adaptação explícita sobre dados reais.

### O que é e como interpretar

Detecta pivôs e desenha automaticamente linhas de tendência, procurando organizar suportes e resistências inclinados.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Dois fundos ascendentes podem originar uma linha que será acompanhada em um terceiro teste.

**Cuidados:** Confirmação de pivôs exige barras posteriores. Linhas podem desaparecer ou mudar; simulações precisam registrar quando ficaram disponíveis.

**Dados necessários:** OHLC; pivôs confirmados.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Dois últimos fundos 3/3 confirmados; extensão linear após confirmação do segundo. |
| Níveis de referência | [] |
| Tipo de exemplo | Adaptação explícita sobre dados reais |
| left | 3 |
| right | 3 |
| anchor_type | last two confirmed lows |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Auto trendlines - BETA — Adaptação explícita sobre dados reais](images/015-auto-trendlines-beta.png)

**Como ler:** Adaptação independente; o built-in usa outros filtros e pode selecionar outras linhas.

**Valores do exemplo:** Linha por dois fundos confirmados: **59,344.8** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/015-auto-trendlines-beta-exemplo.json)
- [Parâmetros exatos — JSON](calculos/015-auto-trendlines-beta-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/015-auto-trendlines-beta-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/015-auto-trendlines-beta-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_015.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000741165-auto-trendlines/)

A ficha corresponde à **página 19 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-016"></a>
## 016 — Average directional index

**Código cadastrado no CandleLab:** `DMI@1`.

**Uso no CandleLab:** selecione `DMI@1` e mantenha apenas a saída `adx` para reproduzir a apresentação de ADX desta ficha. O código também fornece `plus_di`, `minus_di` e `atr`; essas séries não são necessárias para exibir somente ADX. A ficha [127 — Índice de movimento direcional](#indicador-127) utiliza a mesma implementação para apresentar as linhas direcionais junto com o ADX; não é um segundo cálculo independente.

**Família:** Tendência · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

O ADX suaviza a diferença relativa entre +DI e -DI. Mede intensidade da tendência; valores maiores sugerem movimento mais direcional.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** ADX subindo de 15 para 30 sugere fortalecimento de tendência, que pode ser de alta ou baixa.

**Cuidados:** O ADX sozinho não determina direção. Referências como 20 ou 25 são convenções e dependem do mercado e do intervalo.

**Dados necessários:** OHLC.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Suavização Wilder; DMI 14 e ADX 14. |
| Níveis de referência | [20, 25] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Average directional index — Cálculo sobre dados reais](images/016-average-directional-index.png)

**Como ler:** Leia intensidade, não direção: a linha pode subir durante quedas persistentes.

**Valores do exemplo:** ADX 14: **19.8801** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/016-average-directional-index-exemplo.json)
- [Parâmetros exatos — JSON](calculos/016-average-directional-index-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/016-average-directional-index-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/016-average-directional-index-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_016.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000589099-average-directional-index-adx/)

A ficha corresponde à **página 20 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-017"></a>
## 017 — Awesome oscillator

**Código cadastrado no CandleLab:** `AWESOME_OSCILLATOR@1`.

**Família:** Momentum · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

O AO é a diferença entre médias simples de 5 e 34 períodos do ponto médio (H+L)/2. O histograma mostra aceleração relativa de curto prazo.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** AO passando de negativo para positivo indica que a média curta superou a longa.

**Cuidados:** As cores geralmente refletem a variação entre barras, não ordens executadas. Lateralizações geram múltiplos cruzamentos.

**Dados necessários:** OHLC.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | SMA5 - SMA34 do ponto médio H/L. |
| Níveis de referência | [0] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Awesome oscillator — Cálculo sobre dados reais](images/017-awesome-oscillator.png)

**Como ler:** Barras acima de zero correspondem à média curta maior que a longa.

**Valores do exemplo:** Awesome Oscillator 5/34: **-912.757** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/017-awesome-oscillator-exemplo.json)
- [Parâmetros exatos — JSON](calculos/017-awesome-oscillator-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/017-awesome-oscillator-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/017-awesome-oscillator-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_017.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000501826-awesome-oscillator-ao/)

A ficha corresponde à **página 21 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-018"></a>
## 018 — Balance of power

**Código cadastrado no CandleLab:** `BALANCE_OF_POWER@1`.

**Família:** Momentum · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

O BOP relaciona o corpo do candle à amplitude: (C-O)/(H-L). Procura resumir a posição de fechamento frente à abertura e aos extremos.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** O=100, C=108, H=110 e L=90 produzem BOP=0,4.

**Cuidados:** É uma leitura do candle, não uma medição direta de compradores e vendedores. Amplitudes muito pequenas tornam a leitura instável.

**Dados necessários:** OHLC.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | BOP bruto = (C-O)/(H-L); gráfico suavizado por SMA5. |
| Níveis de referência | [0] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Balance of power — Cálculo sobre dados reais](images/018-balance-of-power.png)

**Como ler:** A posição do corpo dentro da amplitude gera uma leitura de força estimada; não há contagem real de compradores.

**Valores do exemplo:** BOP: **0.0158063** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/018-balance-of-power-exemplo.json)
- [Parâmetros exatos — JSON](calculos/018-balance-of-power-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/018-balance-of-power-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/018-balance-of-power-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_018.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000589100-balance-of-power-bop/)

A ficha corresponde à **página 22 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-019"></a>
## 019 — Bandas de Bollinger

**Código cadastrado no CandleLab:** `BOLLINGER@1`.

**Família:** Volatilidade · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

Usam uma média central e bandas a um múltiplo do desvio-padrão. Uma configuração ilustrativa é SMA de 20 barras e duas vezes o desvio.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Média 100 e desvio 3 dão bandas em 94 e 106. A largura cresce quando a dispersão aumenta.

**Cuidados:** Tocar a banda superior não implica venda: tendências fortes podem seguir junto à banda. Não são intervalos de confiança garantidos.

**Dados necessários:** Preço.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | SMA20 ± 2 desvios-padrão populacionais do fechamento. |
| Níveis de referência | [] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Bandas de Bollinger — Cálculo sobre dados reais](images/019-bandas-de-bollinger.png)

**Como ler:** Compare a expansão das bandas com a dispersão do preço e observe que um toque pode ocorrer em plena tendência.

**Valores do exemplo:** SMA 20: **60,548.5** (barra 2026-11-24T15:00:00Z)

Banda superior: **61,580.2** (barra 2026-11-24T15:00:00Z)

Banda inferior: **59,516.8** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/019-bandas-de-bollinger-exemplo.json)
- [Parâmetros exatos — JSON](calculos/019-bandas-de-bollinger-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/019-bandas-de-bollinger-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/019-bandas-de-bollinger-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_019.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000501840-bollinger-bands-bb/)

A ficha corresponde à **página 23 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-020"></a>
## 020 — Bandas de Bollinger %B

**Código cadastrado no CandleLab:** `BOLLINGER_METRICS@1`.

**Família:** Momentum e volatilidade · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

Normaliza a posição do preço entre as bandas: %B=(C-banda inferior)/(banda superior-banda inferior). A escala usual tem 0 na inferior e 1 na superior.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Bandas 90 e 110 com preço 105 geram %B=0,75.

**Cuidados:** Pode ficar acima de 1 ou abaixo de 0. Alguns gráficos mostram porcentagem; verifique a escala antes de aplicar limiares.

**Dados necessários:** Preço.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Bandas SMA20/2 desvios; escala em razão 0-1. |
| Níveis de referência | [0, 1] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Bandas de Bollinger %B — Cálculo sobre dados reais](images/020-bandas-de-bollinger-b.png)

**Como ler:** 0 fica na banda inferior e 1 na superior; sair dessa faixa significa que o preço ultrapassou uma banda.

**Valores do exemplo:** %B: **0.0992633** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/020-bandas-de-bollinger-b-exemplo.json)
- [Parâmetros exatos — JSON](calculos/020-bandas-de-bollinger-b-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/020-bandas-de-bollinger-b-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/020-bandas-de-bollinger-b-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_020.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000501971-bollinger-bands-b-b/)

A ficha corresponde à **página 24 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-021"></a>
## 021 — Barras de Bollinger

**Cadastro no CandleLab:** visualização na web, sem ID de cálculo no catálogo da API. Implementação: [bollingerBars.ts](../../candlelab-web/src/bollingerBars.ts).

**Família:** Visualização · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

Redesenham o candle mantendo a mesma largura no corpo e nos pavios, diferenciados por cores. Destacam a amplitude completa da negociação.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Um candle com corpo pequeno e pavio longo passa a mostrar esse pavio como um bloco largo.

**Cuidados:** Não são Bandas de Bollinger nem calculam limites estatísticos. Mudam a apresentação dos mesmos dados OHLC.

**Dados necessários:** OHLC.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | OHLC reais; pavios e corpo com largura visual igual; últimas 60 horas. |
| Níveis de referência | [] |
| Tipo de exemplo | Cálculo sobre dados reais |
| wide_wicks | true |
| display_bars | 60 |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Barras de Bollinger — Cálculo sobre dados reais](images/021-barras-de-bollinger.png)

**Como ler:** É uma forma de desenhar candles, sem bandas estatísticas.

**Valores do exemplo:** Exemplo geométrico, visual ou de calendário; consulte as âncoras/eventos e tabelas do JSON.

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/021-barras-de-bollinger-exemplo.json)
- [Parâmetros exatos — JSON](calculos/021-barras-de-bollinger-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/021-barras-de-bollinger-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/021-barras-de-bollinger-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_021.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000742575-bollinger-bars/)

A ficha corresponde à **página 25 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-022"></a>
## 022 — BBTrend

**Código cadastrado no CandleLab:** `BBTREND@1`.

**Família:** Tendência · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

Compara a geometria de duas Bandas de Bollinger, uma curta e outra longa, e normaliza a diferença em relação à média curta. O resultado é um histograma.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Valores positivos indicam viés de alta; negativos, de baixa. A distância de zero descreve intensidade no modelo.

**Cuidados:** Não confundir com largura de banda ou %B. A cor pode indicar fortalecimento ou enfraquecimento dentro do mesmo sinal.

**Dados necessários:** Preço.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Bandas curtas 20 e longas 50, ambas com 2 desvios-padrão. |
| Níveis de referência | [0] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![BBTrend — Cálculo sobre dados reais](images/022-bbtrend.png)

**Como ler:** Positivo e negativo mostram o viés do modelo; a distância de zero descreve sua intensidade.

**Valores do exemplo:** BBTrend 20/50: **-1.63861** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/022-bbtrend-exemplo.json)
- [Parâmetros exatos — JSON](calculos/022-bbtrend-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/022-bbtrend-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/022-bbtrend-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_022.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000726749-bbtrend/)

A ficha corresponde à **página 26 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-023"></a>
## 023 — CCI Woodies

**Código cadastrado no CandleLab:** `WOODIES_CCI@1`.

**Família:** Momentum · **Natureza do exemplo novo:** Aproximação sobre dados reais.

### O que é e como interpretar

Combina CCI principal e um CCI curto, chamado turbo, com cores e regras do método Woodies. Destaca permanência acima ou abaixo da linha zero.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** CCI principal positivo durante várias barras e turbo retomando alta descrevem uma configuração do método.

**Cuidados:** Exige regras completas para cada padrão; uma cor isolada não é estratégia. Parâmetros e contagem de barras variam.

**Dados necessários:** OHLC.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Dois CCIs do preço típico; não são reproduzidas todas as cores e regras dos padrões Woodies. |
| Níveis de referência | [-100, 0, 100] |
| Tipo de exemplo | Aproximação sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![CCI Woodies — Aproximação sobre dados reais](images/023-cci-woodies.png)

**Como ler:** A comparação destaca impulso curto frente ao principal. Um cruzamento isolado não representa o sistema Woodies completo.

**Valores do exemplo:** CCI principal 14: **-93.3469** (barra 2026-11-24T15:00:00Z)

CCI turbo 6: **-61.5388** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/023-cci-woodies-exemplo.json)
- [Parâmetros exatos — JSON](calculos/023-cci-woodies-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/023-cci-woodies-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/023-cci-woodies-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_023.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000594673-woodies-cci/)

A ficha corresponde à **página 27 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-024"></a>
## 024 — Chaikin money flow

**Código cadastrado no CandleLab:** `CMF@1`.

**Família:** Volume · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

O CMF divide a soma do volume ponderado pela posição do fechamento no candle pela soma do volume da janela.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** CMF=0,20 indica predomínio de fechamentos na parte superior da amplitude, ponderado pelo volume.

**Cuidados:** É uma estimativa de pressão. Gaps e candles estreitos podem produzir interpretação diferente da variação efetiva de preço.

**Dados necessários:** OHLCV.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Soma do volume ponderado pelo fechamento na amplitude / soma de volume; janela 20. |
| Níveis de referência | [0] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Chaikin money flow — Cálculo sobre dados reais](images/024-chaikin-money-flow.png)

**Como ler:** Acima de zero prevalece contribuição de fechamentos na metade superior dos candles.

**Valores do exemplo:** CMF 20: **0.0191742** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/024-chaikin-money-flow-exemplo.json)
- [Parâmetros exatos — JSON](calculos/024-chaikin-money-flow-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/024-chaikin-money-flow-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/024-chaikin-money-flow-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_024.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000501974-chaikin-money-flow-cmf/)
- [Vídeo no YouTube — Chaikin money flow](https://www.youtube.com/watch?v=E_kgb_5Shfc)

A ficha corresponde à **página 28 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-025"></a>
## 025 — Chaikin oscillator

**Código cadastrado no CandleLab:** `CHAIKIN_OSCILLATOR@1`.

**Família:** Volume · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

Subtrai uma EMA longa de uma EMA curta da ADL; a configuração clássica usa 3 e 10 períodos. Mede a aceleração do fluxo estimado pela ADL.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Oscilador cruzando acima de zero significa que a EMA curta da ADL superou a longa.

**Cuidados:** Herda limitações da ADL. Não corresponde ao saldo real de ordens agressoras, e não usa apenas o volume bruto.

**Dados necessários:** OHLCV.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | EMA3 da ADL - EMA10 da ADL. |
| Níveis de referência | [0] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Chaikin oscillator — Cálculo sobre dados reais](images/025-chaikin-oscillator.png)

**Como ler:** A linha mede a aceleração da ADL, em vez de somar o volume bruto da bolsa.

**Valores do exemplo:** Chaikin 3/10: **25.4168** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/025-chaikin-oscillator-exemplo.json)
- [Parâmetros exatos — JSON](calculos/025-chaikin-oscillator-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/025-chaikin-oscillator-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/025-chaikin-oscillator-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_025.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000501979-chaikin-oscillator/)

A ficha corresponde à **página 29 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-026"></a>
## 026 — Chande Kroll stop

**Código cadastrado no CandleLab:** `CHANDE_KROLL@1`.

**Família:** Saídas e risco · **Natureza do exemplo novo:** Aproximação sobre dados reais.

### O que é e como interpretar

Produz linhas de stop com extremos recentes e ATR, aplicando uma janela adicional para consolidar os níveis. Adapta a distância à volatilidade.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Com maior ATR, a linha de proteção pode ficar mais distante do preço, dependendo dos extremos da janela.

**Cuidados:** Um stop desenhado não é uma ordem na corretora. Gaps, custos e execução podem causar perda superior à distância indicada.

**Dados necessários:** OHLC.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | ATR10 × 1; extremos de 10 barras; segunda janela de 9 barras. |
| Níveis de referência | [] |
| Tipo de exemplo | Aproximação sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Chande Kroll stop — Aproximação sobre dados reais](images/026-chande-kroll-stop.png)

**Como ler:** São níveis calculados para acompanhamento. As linhas podem cruzar e não representam ordens executadas.

**Valores do exemplo:** Referência comprada: **61,105.9** (barra 2026-11-24T15:00:00Z)

Referência vendida: **59,978.6** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/026-chande-kroll-stop-exemplo.json)
- [Parâmetros exatos — JSON](calculos/026-chande-kroll-stop-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/026-chande-kroll-stop-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/026-chande-kroll-stop-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_026.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000589105-chande-kroll-stop/)

A ficha corresponde à **página 30 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-027"></a>
## 027 — Chande momentum oscillator

**Código cadastrado no CandleLab:** `CMO@1`.

**Família:** Momentum · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

O CMO calcula 100×(soma das altas-soma das baixas)/(soma das altas+soma das baixas). Oscila entre -100 e 100.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Altas somadas de 15 e baixas de 5 produzem CMO=50.

**Cuidados:** Extremos podem persistir em tendências. Divisão por zero e a forma de suavização precisam de tratamento consistente.

**Dados necessários:** Preço.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | 100 × (altas - baixas)/(altas + baixas); janela 14. |
| Níveis de referência | [-50, 0, 50] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Chande momentum oscillator — Cálculo sobre dados reais](images/027-chande-momentum-oscillator.png)

**Como ler:** O resultado resume o saldo entre deslocamentos positivos e negativos, com extremos em ±100.

**Valores do exemplo:** CMO 14: **-28.9884** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/027-chande-momentum-oscillator-exemplo.json)
- [Parâmetros exatos — JSON](calculos/027-chande-momentum-oscillator-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/027-chande-momentum-oscillator-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/027-chande-momentum-oscillator-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_027.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000589109-chande-momentum-oscillator-cmo/)

A ficha corresponde à **página 31 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-028"></a>
## 028 — Chandelier exit

**Código cadastrado no CandleLab:** `CHANDELIER_EXIT@1`.

**Família:** Saídas e risco · **Natureza do exemplo novo:** Aproximação sobre dados reais.

### O que é e como interpretar

Define uma saída móvel a partir de um extremo e uma distância de ATR. Para compras, a referência típica é máxima da janela menos múltiplo do ATR.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Máxima de 110, ATR=2 e fator 3 geram referência em 104.

**Cuidados:** Não confundir nível calculado com execução garantida. Em mercado lateral as trocas de direção podem ser frequentes.

**Dados necessários:** OHLC.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Extremos de 22 e ATR22 × 3; fórmulas brutas dos dois lados, sem estado de posição. |
| Níveis de referência | [] |
| Tipo de exemplo | Aproximação sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Chandelier exit — Aproximação sobre dados reais](images/028-chandelier-exit.png)

**Como ler:** A distância muda com os extremos e a volatilidade. Uma estratégia precisa escolher seu lado e a regra de execução.

**Valores do exemplo:** Saída comprada: HH22 - 3 ATR22: **59,791.3** (barra 2026-11-24T15:00:00Z)

Saída vendida: LL22 + 3 ATR22: **61,369.6** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/028-chandelier-exit-exemplo.json)
- [Parâmetros exatos — JSON](calculos/028-chandelier-exit-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/028-chandelier-exit-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/028-chandelier-exit-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_028.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000773013-chandelier-exit/)

A ficha corresponde à **página 32 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-029"></a>
## 029 — Chop zone

**Código cadastrado no CandleLab:** `CHOP_ZONE@1`.

**Família:** Regime de mercado · **Natureza do exemplo novo:** Adaptação explícita sobre dados reais.

### O que é e como interpretar

Colore uma faixa conforme a inclinação de uma EMA, usando normalização de preço. Serve para visualizar direção e intensidade do movimento suavizado.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Uma sequência de cores de alta mostra persistência da inclinação positiva; cores neutras sugerem pouca direção.

**Cuidados:** Não é o Choppiness Index. A interpretação depende da legenda e de sua implementação; cores não quantificam probabilidade.

**Dados necessários:** OHLC.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Mapa simplificado: ΔEMA34/ATR14; positivo>0,10, negativo<−0,10, neutro entre ambos. |
| Níveis de referência | [] |
| Tipo de exemplo | Adaptação explícita sobre dados reais |
| ema | 34 |
| atr | 14 |
| thresholds | [-0.1, 0.1] |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Chop zone — Adaptação explícita sobre dados reais](images/029-chop-zone.png)

**Como ler:** Adaptação normalizada por volatilidade, sem reproduzir o algoritmo exato do ChopZone.

**Valores do exemplo:** ΔEMA34 / ATR14: **-0.0900508** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/029-chop-zone-exemplo.json)
- [Parâmetros exatos — JSON](calculos/029-chop-zone-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/029-chop-zone-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/029-chop-zone-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_029.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000589111-chop-zone/)

A ficha corresponde à **página 33 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-030"></a>
## 030 — Choppiness index

**Código cadastrado no CandleLab:** `CHOPPINESS@1`.

**Família:** Regime de mercado · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

O CHOP compara a soma do True Range com a amplitude total da janela, em escala logarítmica. Valores altos sugerem trajetória mais lateral e irregular.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** CHOP próximo de 65 sugere maior lateralização que uma leitura de 35, nas mesmas condições.

**Cuidados:** Não indica direção. Níveis como 38,2 e 61,8 são referências usuais, e não fronteiras universais.

**Dados necessários:** OHLC.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | 14 barras; razão logarítmica entre caminho por True Range e amplitude total. |
| Níveis de referência | [38.2, 61.8] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Choppiness index — Cálculo sobre dados reais](images/030-choppiness-index.png)

**Como ler:** Valores mais altos descrevem caminho relativamente mais irregular ou lateral, sem dizer a direção de saída.

**Valores do exemplo:** CHOP 14: **62.4876** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/030-choppiness-index-exemplo.json)
- [Parâmetros exatos — JSON](calculos/030-choppiness-index-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/030-choppiness-index-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/030-choppiness-index-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_030.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000501980-choppiness-index-chop/)

A ficha corresponde à **página 34 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-031"></a>
## 031 — Commodity channel index

**Código cadastrado no CandleLab:** `CCI@1`.

**Família:** Momentum · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

O CCI mede o afastamento do preço típico em relação à sua média, normalizado pelo desvio absoluto médio e pelo fator 0,015.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** CCI acima de 100 sinaliza afastamento positivo relevante no próprio modelo, não ganho de 100%.

**Cuidados:** Não tem limites fixos. Pode continuar extremo durante tendências; a escolha da fonte de preço altera o cálculo.

**Dados necessários:** OHLC.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Preço típico; SMA20; desvio absoluto médio; constante 0,015. |
| Níveis de referência | [-100, 0, 100] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Commodity channel index — Cálculo sobre dados reais](images/031-commodity-channel-index.png)

**Como ler:** O afastamento da linha zero é normalizado pelo desvio médio; o indicador não está limitado a ±100.

**Valores do exemplo:** CCI 20: **-92.9037** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/031-commodity-channel-index-exemplo.json)
- [Parâmetros exatos — JSON](calculos/031-commodity-channel-index-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/031-commodity-channel-index-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/031-commodity-channel-index-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_031.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000502001-commodity-channel-index-cci/)

A ficha corresponde à **página 35 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-032"></a>
## 032 — Coppock curve

**Código cadastrado no CandleLab:** `COPPOCK@1`.

**Família:** Momentum · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

Suaviza uma combinação de taxas de variação, classicamente ROC de 14 e 11 períodos com WMA de 10. Foi concebida para movimentos longos.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** A curva saindo de negativa e ganhando inclinação pode marcar recuperação do momentum de longo prazo.

**Cuidados:** O contexto original é mensal. Usá-la em candles de minutos exige validação própria, sem transferir automaticamente a interpretação histórica.

**Dados necessários:** Preço.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | ROC14 + ROC11, suavizados por WMA10. Barras horárias para ensino, sem equivalência ao uso mensal original. |
| Níveis de referência | [0] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Coppock curve — Cálculo sobre dados reais](images/032-coppock-curve.png)

**Como ler:** A curva organiza impulso suavizado; mudar a unidade temporal muda a hipótese analisada.

**Valores do exemplo:** Coppock 14/11; WMA10: **-2.86634** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/032-coppock-curve-exemplo.json)
- [Parâmetros exatos — JSON](calculos/032-coppock-curve-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/032-coppock-curve-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/032-coppock-curve-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_032.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000589114-coppock-curve/)

A ficha corresponde à **página 36 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-033"></a>
## 033 — Correlation coefficient

**Código para novas análises no CandleLab:** `CORRELATION@2` (modo `returns` para reproduzir este exemplo).

**Uso atual das fontes (08/12/2026):** a fonte do ativo de comparação aparece aberta, com seleção de dataset e **Carregar fonte** para buscar candles ou enviar JSON. Os fechamentos JSON manuais ficam nas configurações avançadas. O processamento exige uma fonte selecionada ou fechamentos manuais; intervalo e horários precisam ser compatíveis com a sessão. Veja o [guia de fontes](../docs/fontes_auxiliares_indicadores.md).

**Compatibilidade:** `RETURN_CORRELATION@1` é um alias de `CORRELATION@2` com `mode="returns"`, fora do catálogo. O mesmo cálculo canônico oferece `mode="prices"`. Dados sincronizados, período e lag continuam necessários; o nome antigo não exige adicionar outro indicador.

**Família:** Relação entre séries · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

Calcula a correlação de Pearson entre duas séries alinhadas, variando de -1 a 1. Mostra associação linear dentro da janela.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Correlação de retornos BTC/ETH em 0,8 indica forte associação positiva naquele recorte.

**Cuidados:** Correlação não implica causalidade nem garante estabilidade. Correlacionar preços pode produzir leitura diferente de correlacionar retornos.

**Dados necessários:** Duas séries sincronizadas.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Pearson dos retornos percentuais de 1h de BTCUSDT e ETHUSDT, janela 30; alinhamento por timestampUTC. |
| Níveis de referência | [0] |
| Tipo de exemplo | Cálculo sobre dados reais |
| comparison_symbol | ETHUSDT |
| window | 30 |
| returns_lag | 1 |
| method | Pearson |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Correlation coefficient — Cálculo sobre dados reais](images/033-correlation-coefficient.png)

**Como ler:** É correlação de retornos, não de preços brutos; ambas as séries são reais.

**Valores do exemplo:** Pearson dos retornos BTC/ETH,30h: **0.955891** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/033-correlation-coefficient-exemplo.json)
- [Parâmetros exatos — JSON](calculos/033-correlation-coefficient-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/033-correlation-coefficient-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/033-correlation-coefficient-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_033.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000502022-correlation-coefficient-cc/)

A ficha corresponde à **página 37 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-034"></a>
## 034 — Cumulative volume delta

**Código cadastrado no CandleLab:** `CVD_INTRABAR@1`.

**Uso atual das fontes (08/12/2026):** O formulário permite selecionar ou carregar candles reais de 1m do mesmo ativo, com a cobertura exigida desde o início do dia UTC. Não se substitui essa fonte por observações de Open Interest ou volume por agressor. Consulte o [guia de fontes](../docs/fontes_auxiliares_indicadores.md).

**Família:** Fluxo · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

Acumula o saldo de volume classificado como comprador e vendedor a partir de uma âncora. No TradingView, o método pode usar intrabarras ou ticks disponíveis.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Deltas de +20, -5 e +10 somam CVD=25 após a âncora.

**Cuidados:** Uma estimativa por direção de intrabarras difere do saldo por agressor. A âncora e a granularidade alteram o resultado.

**Dados necessários:** Intrabarras ou ticks; saldo alternativo nos klines.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Delta por direção dos candles reais de 1m; doji usa C anterior e mantém polaridade em empate; soma diáriaUTC. |
| Níveis de referência | [0] |
| Tipo de exemplo | Cálculo sobre dados reais |
| intrabar | 1m |
| reset | 1D UTC |
| tick_based | false |
| first_direction | positive |
| doji_equal_previous | carry_last_sign |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Cumulative volume delta — Cálculo sobre dados reais](images/034-cumulative-volume-delta.png)

**Como ler:** É estimativa por direção intrabar, não contagem de agressores. CamposOHLC de CVD estão no JSON.

**Valores do exemplo:** CVD intrabar 1m, fechamento: **-1,262.18** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/034-cumulative-volume-delta-exemplo.json)
- [Parâmetros exatos — JSON](calculos/034-cumulative-volume-delta-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/034-cumulative-volume-delta-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/034-cumulative-volume-delta-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_034.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000725058-cumulative-volume-delta/)

A ficha corresponde à **página 38 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-035"></a>
## 035 — Cumulative volume index

**Código cadastrado no CandleLab:** `BREADTH_CVI@1`.

**Uso atual das fontes (08/12/2026):** O formulário permite carregar ou reutilizar uma fonte de candles por ativo do universo. Os candles devem fornecer os fechamentos e volumes cotados exigidos pelo CVI, com intervalo e cobertura compatíveis com a sessão. Consulte o [guia de fontes](../docs/fontes_auxiliares_indicadores.md).

**Família:** Amplitude de mercado · **Natureza do exemplo novo:** Universo real definido: 5 pares Binance Spot.

### O que é e como interpretar

O CVI acumula o volume dos ativos em alta menos o volume dos ativos em baixa de um universo. Combina amplitude de mercado e participação por volume.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Volume dos ativos em alta de 10 milhões e dos em baixa de 7 milhões acrescenta 3 milhões.

**Cuidados:** Não é OBV nem CVD de BTCUSDT. Exige um universo de ativos e política estável para ponderação e volume.

**Dados necessários:** Volumes de vários ativos.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Mesmo universo de cinco pares; acumula volume financeiro em USDT dos ativos em alta menos dos ativos em baixa. |
| Níveis de referência | [] |
| Tipo de exemplo | Universo real definido: 5 pares Binance Spot |
| universe | ["BTCUSDT", "ETHUSDT", "BNBUSDT", "SOLUSDT", "XRPUSDT"] |
| universe_size | 5 |
| interval | 1h |
| market | Binance Spot |
| classification | C atual comparado a C anterior por ativo |
| unchanged | excluído de A/D; registrado separadamente |
| initial_bar | linha inicia zero; comparação inicial ausente |
| complete_market_index | false |
| volume_field | 7 |
| volume_currency | USDT |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Cumulative volume index — Universo real definido: 5 pares Binance Spot](images/035-cumulative-volume-index.png)

**Como ler:** Todos os volumes são quote asset volume em USDT; não soma BTC, ETH e outras unidades-base como se fossem iguais. Não é CVD de BTC.

**Valores do exemplo:** CVI: volume financeiro de 5 pares: **-9.03847e+09** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/035-cumulative-volume-index-exemplo.json)
- [Parâmetros exatos — JSON](calculos/035-cumulative-volume-index-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/035-cumulative-volume-index-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/035-cumulative-volume-index-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_035.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000589126-cumulative-volume-index-cvi/)

A ficha corresponde à **página 39 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-036"></a>
## 036 — Detrended price oscillator

**Código cadastrado no CandleLab:** `DPO@1`.

**Família:** Ciclos · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

O DPO remove uma média deslocada do preço para evidenciar oscilações em torno da tendência. Ajuda a observar ciclos históricos.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Oscilações positivas e negativas repetidas podem destacar a distância típica entre topos e fundos locais.

**Cuidados:** A versão centrada desloca a visualização no tempo. Não use valores desenhados no passado como se estivessem disponíveis naquela barra.

**Dados necessários:** Preço; atenção ao deslocamento.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Preço de 11 barras atrás menos SMA20 atual; valor exibido na barra de cálculo, sem deslocar o desenho para o passado. |
| Níveis de referência | [0] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Detrended price oscillator — Cálculo sobre dados reais](images/036-detrended-price-oscillator.png)

**Como ler:** Oscilações em torno de zero destacam ciclos do trecho. Evitar centralização facilita preservar o tempo de disponibilidade.

**Valores do exemplo:** DPO 20, sem centralização visual: **-168.846** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/036-detrended-price-oscillator-exemplo.json)
- [Parâmetros exatos — JSON](calculos/036-detrended-price-oscillator-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/036-detrended-price-oscillator-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/036-detrended-price-oscillator-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_036.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000502246-detrended-price-oscillator-dpo/)

A ficha corresponde à **página 40 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-037"></a>
## 037 — Donchian channels

**Código para novas análises no CandleLab:** `DONCHIAN@3`.

**Compatibilidade:** `DONCHIAN@1` é alias com `window="previous_candles"`, configuração deste exemplo. `DONCHIAN@2` é alias com `window="including_current"`, que inclui o candle atual. Ambos apontam para `DONCHIAN@3`, preservando os períodos e as saídas originais.

**Para reproduzir o gráfico e os anexos desta ficha:** use `DONCHIAN@3` com `period=20` e `window="previous_candles"` (opção **Somente candles anteriores**). Calcule com os 4.000 candles da base comum e visualize os últimos 240, de 14/11/2026 16:00 a 24/11/2026 15:00 UTC. O default `including_current` do contrato canônico produz outro canal e não corresponde a este exemplo.

**Família:** Estrutura e tendência · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

A banda superior é a maior máxima da janela, a inferior é a menor mínima e o centro é a média das duas.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Máxima dos últimos 20 candles em 110 e mínima em 90 formam canal com centro 100.

**Cuidados:** Para testar rompimentos, compare com o canal anterior, excluindo o candle do sinal. Incluir a máxima atual pode impedir a condição pretendida.

**Dados necessários:** OHLC.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Canal de 20 barras anteriores; candle atual excluído para ilustrar comparação de rompimentos. |
| Níveis de referência | [] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Donchian channels — Cálculo sobre dados reais](images/037-donchian-channels.png)

**Como ler:** O preço pode ultrapassar o canal anterior. Essa convenção difere do canal que inclui a barra atual.

**Valores do exemplo:** Maior máxima anterior 20: **61,770** (barra 2026-11-24T15:00:00Z)

Menor mínima anterior 20: **59,390.9** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/037-donchian-channels-exemplo.json)
- [Parâmetros exatos — JSON](calculos/037-donchian-channels-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/037-donchian-channels-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/037-donchian-channels-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_037.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000502253-donchian-channels-dc/)

A ficha corresponde à **página 41 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-038"></a>
## 038 — Double exponential moving average

**Código cadastrado no CandleLab:** `DEMA@1`.

**Família:** Médias · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

A DEMA combina duas suavizações: 2×EMA(preço)-EMA(EMA(preço)). Procura reduzir o atraso de uma EMA convencional.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Uma DEMA curta tende a acompanhar uma mudança de inclinação mais rapidamente que uma EMA comparável.

**Cuidados:** Não é apenas aplicar EMA duas vezes. Pode ultrapassar o preço suavizado e produzir mais sinais em ruído.

**Dados necessários:** Preço.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | DEMA = 2 EMA20 - EMA20(EMA20). |
| Níveis de referência | [] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Double exponential moving average — Cálculo sobre dados reais](images/038-double-exponential-moving-average.png)

**Como ler:** A combinação tenta reduzir atraso, podendo mostrar maior resposta ao ruído.

**Valores do exemplo:** DEMA 20: **60,099.3** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/038-double-exponential-moving-average-exemplo.json)
- [Parâmetros exatos — JSON](calculos/038-double-exponential-moving-average-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/038-double-exponential-moving-average-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/038-double-exponential-moving-average-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_038.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000589132-double-exponential-moving-average-ema/)

A ficha corresponde à **página 42 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-039"></a>
## 039 — Ease of movement

**Código cadastrado no CandleLab:** `EASE_OF_MOVEMENT@1`.

**Família:** Volume · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

O EOM relaciona o deslocamento do ponto médio do preço à amplitude e ao volume. Movimentos amplos com pouco volume recebem maior destaque.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Uma alta de preço com amplitude ampla e volume reduzido tende a gerar leitura positiva elevada.

**Cuidados:** O valor depende de escalas e unidades de volume. Não prova ausência de resistência nem mede liquidez do livro de ofertas.

**Dados necessários:** OHLCV.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Deslocamento do ponto médio × amplitude / volume; escala visual ×10.000; SMA14. |
| Níveis de referência | [0] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Ease of movement — Cálculo sobre dados reais](images/039-ease-of-movement.png)

**Como ler:** A alta com amplitude ampla e volume relativamente pequeno recebe maior contribuição positiva.

**Valores do exemplo:** EOM; SMA14: **-432,395** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/039-ease-of-movement-exemplo.json)
- [Parâmetros exatos — JSON](calculos/039-ease-of-movement-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/039-ease-of-movement-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/039-ease-of-movement-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_039.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000502256-ease-of-movement-eom/)

A ficha corresponde à **página 43 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-040"></a>
## 040 — Elder's force index

**Código cadastrado no CandleLab:** `ELDER_FORCE@1`.

**Família:** Volume · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

O EFI combina a variação do fechamento com o volume: (C-C anterior)×V, geralmente suavizado por EMA. Resume intensidade do movimento ponderada por atividade.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Alta de 2 unidades com volume 1.000 gera força bruta +2.000.

**Cuidados:** Um pico pode refletir uma única barra ou evento. Não informa o número de compradores nem a agressão de cada negociação.

**Dados necessários:** Preço e volume.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Variação absoluta do fechamento × volume, suavizada por EMA13. |
| Níveis de referência | [0] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Elder's force index — Cálculo sobre dados reais](images/040-elder-s-force-index.png)

**Como ler:** A linha relaciona deslocamento do preço e quantidade negociada, sem medir a agressão de cada negócio.

**Valores do exemplo:** EFI 13: **-140,659** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/040-elder-s-force-index-exemplo.json)
- [Parâmetros exatos — JSON](calculos/040-elder-s-force-index-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/040-elder-s-force-index-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/040-elder-s-force-index-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_040.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000502259-elder-s-force-index-efi/)

A ficha corresponde à **página 44 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-041"></a>
## 041 — Envelope

**Código cadastrado no CandleLab:** `ENVELOPE@1`.

**Família:** Volatilidade e tendência · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

Desenha limites a uma porcentagem fixa acima e abaixo de uma média. Diferentemente de Bollinger, a largura relativa não vem do desvio-padrão.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Média 100 com envelope de 2% produz linhas em 98 e 102.

**Cuidados:** Percentual fixo pode ser inadequado quando a volatilidade muda. Toques nos limites precisam de contexto de tendência.

**Dados necessários:** Preço.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Envelope fixo de ±2% em torno da SMA20. |
| Níveis de referência | [] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Envelope — Cálculo sobre dados reais](images/041-envelope.png)

**Como ler:** A largura percentual permanece fixa, ao contrário da expansão estatística das Bandas de Bollinger.

**Valores do exemplo:** SMA20 + 2%: **61,759.5** (barra 2026-11-24T15:00:00Z)

SMA20 - 2%: **59,337.5** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/041-envelope-exemplo.json)
- [Parâmetros exatos — JSON](calculos/041-envelope-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/041-envelope-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/041-envelope-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_041.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000502260-envelope-env/)

A ficha corresponde à **página 45 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-042"></a>
## 042 — Estocástico

**Código cadastrado no CandleLab:** `STOCHASTIC@1`.

**Família:** Momentum · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

O %K localiza o fechamento dentro da amplitude de uma janela: 100×(C-menor mínima)/(maior máxima-menor mínima). %D suaviza o %K.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Máxima 110, mínima 90 e fechamento 106 geram %K bruto=80.

**Cuidados:** Acima de 80 não significa queda imediata. Suavizações de %K e %D alteram os cruzamentos.

**Dados necessários:** OHLC.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Amplitude 14; %K suavizado por SMA3; %D=SMA3 de %K. |
| Níveis de referência | [20, 80] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Estocástico — Cálculo sobre dados reais](images/042-estocastico.png)

**Como ler:** As linhas mostram a posição suavizada do fechamento na amplitude, sem impor reversão ao tocar 20 ou 80.

**Valores do exemplo:** %K (14,3): **30.7143** (barra 2026-11-24T15:00:00Z)

%D 3: **36.9996** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/042-estocastico-exemplo.json)
- [Parâmetros exatos — JSON](calculos/042-estocastico-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/042-estocastico-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/042-estocastico-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_042.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000502332-stochastic-stoch/)

A ficha corresponde à **página 46 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-043"></a>
## 043 — Exponential moving average

**Código para novas análises no CandleLab:** `EMA@3`.

**Compatibilidade:** `EMA@2` é alias de `EMA@3` com `initialization="first_close"`, como neste exemplo. `EMA@1` fixa `initialization="sma_seed"`. As diferenças de semente e do contexto Decimal de construção permanecem preservadas.

**Família:** Médias · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

A EMA dá peso maior aos preços recentes. Usa atualização recursiva com alfa=2/(N+1), na forma convencional.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Com EMA anterior 100, preço 110 e alfa 0,2, a nova média fica em 102.

**Cuidados:** A inicialização e o aquecimento afetam o começo da série. Uma EMA ainda acompanha dados passados e tem atraso.

**Dados necessários:** Preço.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Alfa=2/21; inicialização no primeiro fechamento. |
| Níveis de referência | [] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Exponential moving average — Cálculo sobre dados reais](images/043-exponential-moving-average.png)

**Como ler:** O preço recente recebe maior peso, mas a linha ainda depende de dados passados.

**Valores do exemplo:** EMA 20: **60,518.8** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/043-exponential-moving-average-exemplo.json)
- [Parâmetros exatos — JSON](calculos/043-exponential-moving-average-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/043-exponential-moving-average-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/043-exponential-moving-average-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_043.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000592270-exponential-moving-average/)

A ficha corresponde à **página 47 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-044"></a>
## 044 — Fisher transform

**Código cadastrado no CandleLab:** `FISHER@1`.

**Família:** Momentum · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

Normaliza o preço em uma janela e aplica uma transformação logarítmica para destacar extremos e mudanças de direção.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Um pico positivo seguido de queda da linha pode indicar perda de impulso no modelo.

**Cuidados:** Não transforma o mercado em distribuição perfeitamente normal nem oferece probabilidade de reversão. Há clipping e suavização na implementação.

**Dados necessários:** OHLC.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Normalização H/L em 10 barras; filtro recursivo 0,33/0,67; clipping ±0,999; transformação logarítmica. |
| Níveis de referência | [0] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Fisher transform — Cálculo sobre dados reais](images/044-fisher-transform.png)

**Como ler:** Picos são realçados pela transformação; não são probabilidades estatísticas de reversão.

**Valores do exemplo:** Fisher 10: **-0.0890877** (barra 2026-11-24T15:00:00Z)

Sinal: Fisher anterior: **-0.204751** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/044-fisher-transform-exemplo.json)
- [Parâmetros exatos — JSON](calculos/044-fisher-transform-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/044-fisher-transform-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/044-fisher-transform-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_044.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000589141-fisher-transform/)

A ficha corresponde à **página 48 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-045"></a>
## 045 — Força Altista Baixista

**Código cadastrado no CandleLab:** `BULL_BEAR_POWER@1`.

**Família:** Momentum · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

Bull Power compara a máxima com uma EMA; Bear Power compara a mínima com a mesma EMA. A apresentação combinada resume essas distâncias.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** EMA=100, H=105 e L=98 dão Bull Power=5 e Bear Power=-2.

**Cuidados:** Os nomes descrevem distância de preço, não volume comprador e vendedor. Confira se o script mostra as duas séries ou sua combinação.

**Dados necessários:** OHLC.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Dois componentes exibidos separadamente para facilitar a leitura. |
| Níveis de referência | [0] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Força Altista Baixista — Cálculo sobre dados reais](images/045-forca-altista-baixista.png)

**Como ler:** Distâncias positivas e negativas descrevem os extremos em relação à EMA, não o saldo real de ordens.

**Valores do exemplo:** Bull Power: H - EMA13: **201.757** (barra 2026-11-24T15:00:00Z)

Bear Power: L - EMA13: **-722.703** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/045-forca-altista-baixista-exemplo.json)
- [Parâmetros exatos — JSON](calculos/045-forca-altista-baixista-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/045-forca-altista-baixista-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/045-forca-altista-baixista-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_045.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000717955-bull-bear-power/)

A ficha corresponde à **página 49 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-046"></a>
## 046 — Gaps

**Código cadastrado no CandleLab:** `RANGE_GAPS@1`.

**Família:** Estrutura · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

Identifica espaços entre amplitudes de barras consecutivas e os mantém destacados até serem cobertos, conforme as opções do script.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Se a máxima anterior é 100 e a mínima seguinte é 103, existe uma faixa sem sobreposição entre 100 e 103.

**Cuidados:** BTC Spot negocia continuamente, mas saltos ainda podem ocorrer. Lacuna por dados ausentes não deve ser tratada automaticamente como gap negociável.

**Dados necessários:** OHLC íntegro.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Gap de amplitude: L atual>H anterior ou H atual<L anterior; busca nas 4.000 horas reais. |
| Níveis de referência | [] |
| Tipo de exemplo | Cálculo sobre dados reais |
| type | non-overlapping consecutive ranges |
| search_bars | 4000 |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Gaps — Cálculo sobre dados reais](images/046-gaps.png)

**Como ler:** Não confundir falta de sobreposição dos preços com um candle ausente no arquivo.

**Valores do exemplo:** Exemplo geométrico, visual ou de calendário; consulte as âncoras/eventos e tabelas do JSON.

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/046-gaps-exemplo.json)
- [Parâmetros exatos — JSON](calculos/046-gaps-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/046-gaps-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/046-gaps-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_046.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000675999-gaps/)

A ficha corresponde à **página 50 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-047"></a>
## 047 — Historical volatility

**Código cadastrado no CandleLab:** `HISTORICAL_VOLATILITY@1`.

**Família:** Volatilidade · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

Mede a dispersão dos retornos logarítmicos históricos, frequentemente anualizada. Expressa variabilidade passada em termos percentuais.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Desvio diário de 2% resulta em cerca de 38,2% ao multiplicar por raiz de 365, em convenção cripto diária.

**Cuidados:** Não é previsão de volatilidade nem direção. Use fator de anualização compatível com intervalo e mercado.

**Dados necessários:** Preço.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Desvio-padrão de retornos logarítmicos horários em 30 barras; anualização √(365×24). |
| Níveis de referência | [] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Historical volatility — Cálculo sobre dados reais](images/047-historical-volatility.png)

**Como ler:** A curva descreve dispersão histórica. Um intervalo diferente exige outro fator de anualização.

**Valores do exemplo:** Volatilidade histórica anualizada: **90.157** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/047-historical-volatility-exemplo.json)
- [Parâmetros exatos — JSON](calculos/047-historical-volatility-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/047-historical-volatility-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/047-historical-volatility-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_047.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000589145-historical-volatility/)

A ficha corresponde à **página 51 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-048"></a>
## 048 — Hull moving average

**Código cadastrado no CandleLab:** `HMA@1`.

**Família:** Médias · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

A HMA usa médias ponderadas para reduzir atraso: WMA de raiz de N aplicada a 2×WMA(N/2)-WMA(N).

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Uma HMA de 16 usa uma combinação de WMA de 8 e 16, suavizada por WMA de 4.

**Cuidados:** Arredondamentos de períodos precisam ser definidos. Resposta rápida pode aumentar mudanças de inclinação em lateralizações.

**Dados necessários:** Preço.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | WMA4 de (2 WMA10 - WMA20); raiz de 20 arredondada para baixo. |
| Níveis de referência | [] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Hull moving average — Cálculo sobre dados reais](images/048-hull-moving-average.png)

**Como ler:** Uma resposta rápida nas viradas também pode acompanhar oscilações pequenas.

**Valores do exemplo:** HMA 20: **60,032.4** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/048-hull-moving-average-exemplo.json)
- [Parâmetros exatos — JSON](calculos/048-hull-moving-average-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/048-hull-moving-average-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/048-hull-moving-average-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_048.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000589149-hull-moving-average/)

A ficha corresponde à **página 52 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-049"></a>
## 049 — IFR de Connors

**Código cadastrado no CandleLab:** `CONNORS_RSI@1`.

**Família:** Momentum · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

O Connors RSI combina três componentes: RSI do preço, RSI da sequência de altas/baixas e posição percentual de uma variação recente no histórico.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Um preço que caiu por vários candles e teve variação excepcional pode produzir CRSI muito baixo.

**Cuidados:** Não equivale ao RSI simples. O cálculo das sequências e do percent rank deve ser igual ao da plataforma comparada.

**Dados necessários:** Preço.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Média de RSI3 do preço, RSI2 da sequência e rank da variação atual contra 100 anteriores. |
| Níveis de referência | [20, 80] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![IFR de Connors — Cálculo sobre dados reais](images/049-ifr-de-connors.png)

**Como ler:** O resultado combina intensidade, persistência de altas/baixas e excepcionalidade do retorno recente.

**Valores do exemplo:** Connors RSI (3,2,100): **23.3587** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/049-ifr-de-connors-exemplo.json)
- [Parâmetros exatos — JSON](calculos/049-ifr-de-connors-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/049-ifr-de-connors-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/049-ifr-de-connors-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_049.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000502017-connors-rsi-crsi/)

A ficha corresponde à **página 53 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-050"></a>
## 050 — Intervalo percentual de Williams

**Código cadastrado no CandleLab:** `WILLIAMS_R@1`.

**Família:** Momentum · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

O Williams %R localiza o fechamento entre a maior máxima e a menor mínima, em escala de -100 a 0.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Máxima 110, mínima 90 e fechamento 106 resultam em %R=-20.

**Cuidados:** Faixas -20 e -80 são referências usuais. Extremos podem persistir e não identificam ponto de reversão exato.

**Dados necessários:** OHLC.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Maior máxima e menor mínima de 14 barras; escala -100 a 0. |
| Níveis de referência | [-80, -20] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Intervalo percentual de Williams — Cálculo sobre dados reais](images/050-intervalo-percentual-de-williams.png)

**Como ler:** Perto de zero, fechamento perto da máxima; perto de -100, fechamento perto da mínima.

**Valores do exemplo:** Williams %R 14: **-80.872** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/050-intervalo-percentual-de-williams-exemplo.json)
- [Parâmetros exatos — JSON](calculos/050-intervalo-percentual-de-williams-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/050-intervalo-percentual-de-williams-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/050-intervalo-percentual-de-williams-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_050.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000501985-williams-r-r/)

A ficha corresponde à **página 54 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-051"></a>
## 051 — Kaufman's adaptive moving average

**Código cadastrado no CandleLab:** `KAMA@1`.

**Família:** Médias · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

A KAMA adapta a suavização pela razão de eficiência: movimento líquido dividido pela soma dos movimentos absolutos. Responde mais em trajetórias direcionais.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Preço que sobe quase sem recuar tem eficiência maior que outro que termina no mesmo lugar após grandes oscilações.

**Cuidados:** Adaptação não elimina atraso. Período da eficiência e limites rápido/lento mudam bastante a resposta.

**Dados necessários:** Preço.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Eficiência 10; limites de resposta 2/30; constante de suavização elevada ao quadrado. |
| Níveis de referência | [] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Kaufman's adaptive moving average — Cálculo sobre dados reais](images/051-kaufman-s-adaptive-moving-average.png)

**Como ler:** A média muda sua velocidade conforme o caminho se torna mais direto ou mais irregular.

**Valores do exemplo:** KAMA (10,2,30): **60,385.8** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/051-kaufman-s-adaptive-moving-average-exemplo.json)
- [Parâmetros exatos — JSON](calculos/051-kaufman-s-adaptive-moving-average-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/051-kaufman-s-adaptive-moving-average-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/051-kaufman-s-adaptive-moving-average-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_051.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000773012-kaufman-s-adaptive-moving-average-kama/)

A ficha corresponde à **página 55 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-052"></a>
## 052 — Keltner channels

**Código cadastrado no CandleLab:** `KELTNER@1`.

**Família:** Volatilidade · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

Usam uma média central, frequentemente EMA, e bandas afastadas por múltiplos de ATR. Descrevem tendência e amplitude típica.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** EMA=100, ATR=2 e fator 2 produzem canal entre 96 e 104.

**Cuidados:** Diferem de Bollinger, que usa desvio-padrão. Rompimentos podem sinalizar força ou excesso, conforme o regime.

**Dados necessários:** OHLC.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Canal de Keltner ilustrativo: EMA20 e ATR14 × 2. |
| Níveis de referência | [] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Keltner channels — Cálculo sobre dados reais](images/052-keltner-channels.png)

**Como ler:** O canal acompanha a amplitude média verdadeira; seus limites não são baseados em desvio-padrão.

**Valores do exemplo:** EMA20 + 2 ATR14: **61,843.4** (barra 2026-11-24T15:00:00Z)

EMA20 - 2 ATR14: **59,194.2** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/052-keltner-channels-exemplo.json)
- [Parâmetros exatos — JSON](calculos/052-keltner-channels-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/052-keltner-channels-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/052-keltner-channels-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_052.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000502266-keltner-channels-kc/)
- [Vídeo no YouTube — Keltner channels](https://www.youtube.com/watch?v=EFl2yXj4BNU)

A ficha corresponde à **página 56 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-053"></a>
## 053 — Klinger oscillator

**Código cadastrado no CandleLab:** `KLINGER@1`.

**Família:** Volume · **Natureza do exemplo novo:** Adaptação explícita sobre dados reais.

### O que é e como interpretar

Compara médias de uma medida de força de volume que combina direção e amplitude do preço. Busca acompanhar mudanças no fluxo de curto e longo prazo.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** A linha superando sua linha de sinal sugere aceleração da força de volume estimada.

**Cuidados:** A força de volume não é o saldo real de agressão. O algoritmo possui regras cumulativas que precisam ser reproduzidas com cuidado.

**Dados necessários:** OHLCV.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | VF=V×2×(dm/cm−1)×Trend×100; dm=H−L; cm acumula dm no mesmoTrend e reinicia com dm anterior+atual na mudança; EMAs 34/55 e sinal 13. |
| Níveis de referência | [0] |
| Tipo de exemplo | Adaptação explícita sobre dados reais |
| fast_ema | 34 |
| slow_ema | 55 |
| signal_ema | 13 |
| initial_cm | first H-L |
| trend | sign change H+L+C; ties negative |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Klinger oscillator — Adaptação explícita sobre dados reais](images/053-klinger-oscillator.png)

**Como ler:** Fórmula da documentação sobre dados reais; inicialização própria. Não há VolumeForce senoidal.

**Valores do exemplo:** Klinger 34/55: VF real calculada: **8,086.06** (barra 2026-11-24T15:00:00Z)

SinalEMA13: **9,240.96** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/053-klinger-oscillator-exemplo.json)
- [Parâmetros exatos — JSON](calculos/053-klinger-oscillator-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/053-klinger-oscillator-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/053-klinger-oscillator-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_053.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000589157-klinger-oscillator/)

A ficha corresponde à **página 57 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-054"></a>
## 054 — Know sure thing

**Código cadastrado no CandleLab:** `KST@1`.

**Família:** Momentum · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

O KST soma taxas de variação suavizadas de quatro horizontes, com pesos crescentes, e costuma exibir uma linha de sinal.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Vários horizontes de ROC positivos e crescentes podem manter o KST acima de zero e de seu sinal.

**Cuidados:** O nome não implica certeza. É uma combinação de medidas correlacionadas, sujeita a atraso.

**Dados necessários:** Preço.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | ROCs 10/15/20/30; SMAs 10/10/10/15; pesos 1/2/3/4; sinal 9. |
| Níveis de referência | [0] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Know sure thing — Cálculo sobre dados reais](images/054-know-sure-thing.png)

**Como ler:** O resultado combina vários horizontes de impulso, que ainda dependem do mesmo preço.

**Valores do exemplo:** KST: **-20.2616** (barra 2026-11-24T15:00:00Z)

Sinal SMA9: **-16.4159** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/054-know-sure-thing-exemplo.json)
- [Parâmetros exatos — JSON](calculos/054-know-sure-thing-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/054-know-sure-thing-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/054-know-sure-thing-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_054.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000502329-know-sure-thing-kst/)

A ficha corresponde à **página 58 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-055"></a>
## 055 — Largura da Banda de Bollinger

**Código cadastrado no CandleLab:** `BOLLINGER_METRICS@1`.

**Família:** Volatilidade · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

O BBW mede 100×(banda superior-banda inferior)/média central. Quantifica expansão e contração relativas das bandas.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Bandas 106 e 94 com média 100 produzem BBW=12%.

**Cuidados:** Baixa largura sugere compressão, sem antecipar a direção do próximo movimento. Compare com o histórico do próprio ativo.

**Dados necessários:** Preço.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | 100 × (banda superior - inferior)/SMA20; bandas de 2 desvios. |
| Níveis de referência | [] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Largura da Banda de Bollinger — Cálculo sobre dados reais](images/055-largura-da-banda-de-bollinger.png)

**Como ler:** A largura relativa destaca compressões e expansões, sem indicar a direção de um rompimento.

**Valores do exemplo:** BBW 20/2: **3.40791** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/055-largura-da-banda-de-bollinger-exemplo.json)
- [Parâmetros exatos — JSON](calculos/055-largura-da-banda-de-bollinger-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/055-largura-da-banda-de-bollinger-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/055-largura-da-banda-de-bollinger-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_055.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000501972-bollinger-bandwidth-bbw/)

A ficha corresponde à **página 59 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-056"></a>
## 056 — Least squares moving average

**Código cadastrado no CandleLab:** `LSMA@1`.

**Família:** Médias · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

A LSMA ajusta uma regressão linear aos preços da janela e mostra o valor da reta em seu extremo, com deslocamento configurável.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Uma LSMA crescente indica que a reta ajustada termina em valores progressivamente maiores.

**Cuidados:** É sensível a extremos e à janela. Deslocar a linha visualmente não cria informação futura.

**Dados necessários:** Preço.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Regressão linear em 25 barras; valor da reta no extremo direito; offset zero. |
| Níveis de referência | [] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Least squares moving average — Cálculo sobre dados reais](images/056-least-squares-moving-average.png)

**Como ler:** A linha é o término de um ajuste local, e não uma projeção conhecida de preços futuros.

**Valores do exemplo:** LSMA 25: **59,718** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/056-least-squares-moving-average-exemplo.json)
- [Parâmetros exatos — JSON](calculos/056-least-squares-moving-average-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/056-least-squares-moving-average-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/056-least-squares-moving-average-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_056.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000599877-least-squares-moving-average/)

A ficha corresponde à **página 60 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-057"></a>
## 057 — Linear regression channel

**Código cadastrado no CandleLab:** `ROLLING_REGRESSION_CHANNEL@1`.

**Família:** Estrutura · **Natureza do exemplo novo:** Visualização retrospectiva sobre dados reais.

### O que é e como interpretar

Traça uma reta de regressão sobre uma janela e bandas de dispersão ao redor dela. Mostra inclinação e distância do preço à trajetória ajustada.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Preço próximo da borda superior está acima da trajetória média ajustada daquele recorte.

**Cuidados:** O canal pode recalcular todo o trecho quando a janela muda. Não é limite garantido nem canal preditivo validado.

**Dados necessários:** Preço.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | RegressãoOLS das últimas 120 barras; ±2 desvios populacionais dos resíduos; janela fixa. |
| Níveis de referência | [] |
| Tipo de exemplo | Visualização retrospectiva sobre dados reais |
| length | 120 |
| residual_stddev_ddof | 0 |
| multiplier | 2 |
| retrospective | true |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Linear regression channel — Visualização retrospectiva sobre dados reais](images/057-linear-regression-channel.png)

**Como ler:** Ajuste retrospectivo ao fim da janela. Não estava disponível na primeira barra do trecho.

**Valores do exemplo:** Regressão +0σ resíduos: **60,670.8** (barra 2026-11-24T15:00:00Z)

Regressão +2σ resíduos: **63,493.4** (barra 2026-11-24T15:00:00Z)

Regressão +-2σ resíduos: **57,848.2** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/057-linear-regression-channel-exemplo.json)
- [Parâmetros exatos — JSON](calculos/057-linear-regression-channel-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/057-linear-regression-channel-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/057-linear-regression-channel-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_057.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000644936-linear-regression/)

A ficha corresponde à **página 61 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-058"></a>
## 058 — Mass index

**Código cadastrado no CandleLab:** `MASS_INDEX@1`.

**Família:** Volatilidade · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

Soma razões entre uma EMA da amplitude H-L e uma segunda EMA dessa mesma medida. Procura expansões e contrações associadas a possíveis reversões.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** No uso clássico, uma elevação acima de 27 e retorno abaixo de 26,5 forma uma configuração a investigar.

**Cuidados:** Não determina a direção da reversão. Os níveis clássicos dependem dos períodos usados.

**Dados necessários:** OHLC.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Soma 25 de EMA9(H-L)/EMA9(EMA9(H-L)). |
| Níveis de referência | [26.5, 27] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Mass index — Cálculo sobre dados reais](images/058-mass-index.png)

**Como ler:** Expansão seguida de contração da curva pode motivar análise de reversão, sem apontar sua direção.

**Valores do exemplo:** Mass Index (9,25): **24.6024** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/058-mass-index-exemplo.json)
- [Parâmetros exatos — JSON](calculos/058-mass-index-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/058-mass-index-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/058-mass-index-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_058.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000589169-mass-index/)

A ficha corresponde à **página 62 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-059"></a>
## 059 — McGinley dynamic

**Código cadastrado no CandleLab:** `MCGINLEY@1`.

**Família:** Médias · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

É uma média recursiva cuja velocidade muda conforme a relação entre preço e média anterior, buscando acompanhar variações na velocidade do mercado.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Um afastamento do preço altera o denominador da atualização e, portanto, o passo da média.

**Cuidados:** Não é uma média sem atraso. Inicialização e parâmetros são essenciais para reproduzir valores.

**Dados necessários:** Preço.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | MD = MD anterior + (C-MD anterior)/(14 × (C/MD anterior)^4); sem fator adicional k. |
| Níveis de referência | [] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![McGinley dynamic — Cálculo sobre dados reais](images/059-mcginley-dynamic.png)

**Como ler:** A razão entre preço e média altera a velocidade da atualização; outras convenções podem usar fator adicional.

**Valores do exemplo:** McGinley Dynamic N14: **60,599.2** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/059-mcginley-dynamic-exemplo.json)
- [Parâmetros exatos — JSON](calculos/059-mcginley-dynamic-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/059-mcginley-dynamic-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/059-mcginley-dynamic-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_059.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000589175-mcginley-dynamic/)

A ficha corresponde à **página 63 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-060"></a>
## 060 — Mediana

**Código cadastrado no CandleLab:** `MEDIAN_BANDS@1`.

**Família:** Tendência e volatilidade · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

No script do TradingView, calcula a mediana da fonte em uma janela, compara-a com sua EMA e acrescenta bandas de ATR. A nuvem mostra qual linha está acima.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Mediana acima de sua EMA colore uma região de viés positivo; ATR maior alarga o canal.

**Cuidados:** Não confundir o script completo com apenas (H+L)/2. A fonte padrão e os períodos devem ser conferidos.

**Dados necessários:** OHLC.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Mediana 20 da fonte HL2, EMA20 e bandas de ATR14 × 2. |
| Níveis de referência | [] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Mediana — Cálculo sobre dados reais](images/060-mediana.png)

**Como ler:** Compare mediana e EMA para direção; compare as bandas para amplitude. Não é apenas desenhar (H+L)/2.

**Valores do exemplo:** Mediana 20 de HL2: **60,457.5** (barra 2026-11-24T15:00:00Z)

EMA20 da mediana: **60,999.7** (barra 2026-11-24T15:00:00Z)

Mediana + 2 ATR14: **61,782.1** (barra 2026-11-24T15:00:00Z)

Mediana - 2 ATR14: **59,132.9** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/060-mediana-exemplo.json)
- [Parâmetros exatos — JSON](calculos/060-mediana-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/060-mediana-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/060-mediana-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_060.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000644897-median/)

A ficha corresponde à **página 64 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-061"></a>
## 061 — Momentum

**Código cadastrado no CandleLab:** `MOMENTUM@1`.

**Família:** Momentum · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

Mede a diferença absoluta entre o preço atual e o de N barras atrás: C-C de N períodos. Indica deslocamento no horizonte escolhido.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Preço atual 110 e preço de dez barras atrás 100 geram momentum +10.

**Cuidados:** Sua escala depende do preço do ativo. Para comparação percentual entre ativos, ROC costuma ser mais adequado.

**Dados necessários:** Preço.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Fechamento atual menos fechamento de dez barras atrás. |
| Níveis de referência | [0] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Momentum — Cálculo sobre dados reais](images/061-momentum.png)

**Como ler:** A escala representa deslocamento absoluto de preço; não é variação percentual.

**Valores do exemplo:** Momentum 10: **-907.38** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/061-momentum-exemplo.json)
- [Parâmetros exatos — JSON](calculos/061-momentum-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/061-momentum-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/061-momentum-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_061.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000589187-momentum/)

A ficha corresponde à **página 65 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-062"></a>
## 062 — Money flow index

**Código cadastrado no CandleLab:** `MFI@1`.

**Família:** Volume e momentum · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

O MFI combina preço típico e volume, separando fluxos conforme a variação do preço típico. O resultado é um oscilador entre 0 e 100.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** MFI elevado indica predominância de fluxo positivo na janela; 80 e 20 são referências comuns.

**Cuidados:** Não é entrada e saída contábil de dinheiro. Volume atípico ou indisponível compromete a leitura.

**Dados necessários:** OHLCV.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Preço típico × volume; fluxo separado pela direção do preço típico; janela 14. |
| Níveis de referência | [20, 80] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Money flow index — Cálculo sobre dados reais](images/062-money-flow-index.png)

**Como ler:** A escala se assemelha ao RSI, mas o volume participa do cálculo. Não representa depósitos ou saques reais.

**Valores do exemplo:** MFI 14: **27.5387** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/062-money-flow-index-exemplo.json)
- [Parâmetros exatos — JSON](calculos/062-money-flow-index-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/062-money-flow-index-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/062-money-flow-index-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_062.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000502348-money-flow-mfi/)

A ficha corresponde à **página 66 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-063"></a>
## 063 — Moon phases

**Código cadastrado no CandleLab:** `MOON_PHASES@1`.

**Família:** Calendário · **Natureza do exemplo novo:** Calendário lunar calculado pelas datas UTC reais.

### O que é e como interpretar

Marca fases da Lua no eixo temporal do gráfico. É uma sobreposição de calendário, sem cálculo de tendência a partir dos candles.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Uma marca identifica uma lua nova ou cheia e permite observar o preço naquela data.

**Cuidados:** Coincidência visual não demonstra poder preditivo. Qualquer hipótese precisa de teste fora da amostra e controle de múltiplas tentativas.

**Dados necessários:** Calendário astronômico.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Efemérides geocêntricas Astronomy Engine 2.1.19, calculadas no horário UTC real de abertura de cada candle; quatro fases por ângulo eclíptico. |
| Níveis de referência | [] |
| Tipo de exemplo | Calendário lunar calculado pelas datas UTC reais |
| engine | Astronomy Engine |
| version | 2.1.19 |
| location | geocentric |
| time | UTC candle open |
| phase_angle_degrees | {"new": 0, "first_quarter": 90, "full": 180, "last_quarter": 270} |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Moon phases — Calendário lunar calculado pelas datas UTC reais](images/063-moon-phases.png)

**Como ler:** O calendário lunar é calculado pelas datas, não pelo preço. Não há ciclo com origem fictícia nem evidência de efeito sobre a rentabilidade.

**Valores do exemplo:** Superfície lunar iluminada (%): **99.8139** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/063-moon-phases-exemplo.json)
- [Parâmetros exatos — JSON](calculos/063-moon-phases-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/063-moon-phases-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/063-moon-phases-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_063.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000599884-moon-phases/)

A ficha corresponde à **página 67 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-064"></a>
## 064 — Moving average crossover

**Código cadastrado no CandleLab:** `MA_CROSS@1`.

**Família:** Tendência · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

Mostra cruzamentos entre duas médias, uma rápida e outra lenta. Procura identificar mudanças no relacionamento entre tendência curta e longa.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** SMA de 9 ultrapassando SMA de 21 gera um cruzamento de alta após confirmação do candle.

**Cuidados:** O sinal costuma atrasar e pode alternar em mercados laterais. Custos e regras de execução fazem parte da estratégia.

**Dados necessários:** Preço.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Cruzamentos de duas médias simples, 9 e 21. |
| Níveis de referência | [] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Moving average crossover — Cálculo sobre dados reais](images/064-moving-average-crossover.png)

**Como ler:** Os marcadores indicam mudanças de ordem entre as linhas depois de calcular a barra, sem executar operações.

**Valores do exemplo:** SMA 9: **60,172.4** (barra 2026-11-24T15:00:00Z)

SMA 21: **60,582.3** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/064-moving-average-crossover-exemplo.json)
- [Parâmetros exatos — JSON](calculos/064-moving-average-crossover-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/064-moving-average-crossover-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/064-moving-average-crossover-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_064.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000599879-ma-cross/)

A ficha corresponde à **página 68 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-065"></a>
## 065 — Moving average ribbon

**Código para novas análises no CandleLab:** `MA_RIBBON@2`.

**Compatibilidade:** `MA_RIBBON@1` é alias de `MA_RIBBON@2`, com `average_type="sma"` e a política histórica de somar a janela completa. O alias/proveniência preserva essa acumulação; escolher apenas o modo público `sma` não garante os mesmos arredondamentos em toda situação. O catálogo lista somente `MA_RIBBON@2`.

**Família:** Médias · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

Exibe várias médias de períodos diferentes como uma faixa. A ordem e a separação entre elas ajudam a visualizar alinhamento e compressão.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Médias curtas acima das longas e todas ascendentes descrevem alinhamento de alta.

**Cuidados:** As linhas usam a mesma série e não são confirmações independentes. Mais médias não significam mais evidência.

**Dados necessários:** Preço.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Faixa com quatro SMAs: 5, 10, 20 e 40. |
| Níveis de referência | [] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Moving average ribbon — Cálculo sobre dados reais](images/065-moving-average-ribbon.png)

**Como ler:** Alinhamento e espaçamento mostram organização de horizontes diferentes; as linhas não são evidências independentes.

**Valores do exemplo:** SMA 5: **60,217.1** (barra 2026-11-24T15:00:00Z)

SMA 10: **60,202.7** (barra 2026-11-24T15:00:00Z)

SMA 20: **60,548.5** (barra 2026-11-24T15:00:00Z)

SMA 40: **61,107.3** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/065-moving-average-ribbon-exemplo.json)
- [Parâmetros exatos — JSON](calculos/065-moving-average-ribbon-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/065-moving-average-ribbon-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/065-moving-average-ribbon-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_065.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000644913-moving-average-ribbon/)

A ficha corresponde à **página 69 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-066"></a>
## 066 — Multi-time period charts

**Cadastro no CandleLab:** visualização na web, sem ID de cálculo no catálogo da API. Implementação: [periodBoxes.ts](../../candlelab-web/src/periodBoxes.ts).

**Família:** Visualização · **Natureza do exemplo novo:** Visualização retrospectiva sobre dados reais.

### O que é e como interpretar

Desenha caixas com amplitudes de candles de intervalo maior sobre o gráfico atual. Pode usar preços normais ou Heikin Ashi, conforme a opção.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Em candles de 15 minutos, caixas diárias mostram a máxima e mínima de cada dia.

**Cuidados:** O candle maior ainda aberto muda durante a formação. Preços Heikin Ashi são sintéticos e não devem ser usados como execução real.

**Dados necessários:** OHLC de vários intervalos.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | CaixasOHLC de cada diaUTC; dia atual parcial identificado; semHeikinAshi. |
| Níveis de referência | [] |
| Tipo de exemplo | Visualização retrospectiva sobre dados reais |
| period | 1D UTC |
| current_day | partial |
| heikin_ashi | false |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Multi-time period charts — Visualização retrospectiva sobre dados reais](images/066-multi-time-period-charts.png)

**Como ler:** Máxima/mínima de dias fechados só eram definitivas no fechamento; a caixa atual ainda pode mudar.

**Valores do exemplo:** Exemplo geométrico, visual ou de calendário; consulte as âncoras/eventos e tabelas do JSON.

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/066-multi-time-period-charts-exemplo.json)
- [Parâmetros exatos — JSON](calculos/066-multi-time-period-charts-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/066-multi-time-period-charts-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/066-multi-time-period-charts-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_066.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000502591-multi-time-period-charts-indicator/)

A ficha corresponde à **página 70 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-067"></a>
## 067 — Média móvel convergente e divergente

**Código para novas análises no CandleLab:** `MACD@3`.

**Compatibilidade:** `MACD@2` é alias de `MACD@3` com `initialization="first_close"`, como neste exemplo. `MACD@1` fixa `sma_seed`, períodos 12/26/9 e saídas `macd`/`signal`. O canônico também disponibiliza `histogram`; sementes e aquecimento históricos permanecem preservados.

**Família:** Momentum · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

O MACD é a diferença entre EMA rápida e lenta; a linha de sinal suaviza essa diferença. O histograma mostra MACD menos sinal, normalmente com parâmetros 12/26/9.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** MACD acima de zero significa EMA rápida acima da lenta. Cruzar o sinal indica mudança relativa de impulso.

**Cuidados:** Histograma menor não significa necessariamente queda do preço. O MACD não tem limites fixos de sobrecompra ou sobrevenda.

**Dados necessários:** Preço.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | EMA12 - EMA26; EMA9 do MACD; histograma MACD - sinal. |
| Níveis de referência | [0] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Média móvel convergente e divergente — Cálculo sobre dados reais](images/067-media-movel-convergente-e-divergente.png)

**Como ler:** Cruzar zero difere de cruzar a linha de sinal. O histograma mostra a distância entre as duas linhas.

**Valores do exemplo:** MACD 12/26: **-324.291** (barra 2026-11-24T15:00:00Z)

Sinal EMA9: **-278.019** (barra 2026-11-24T15:00:00Z)

HistogramaMACD: **-46.2719** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/067-media-movel-convergente-e-divergente-exemplo.json)
- [Parâmetros exatos — JSON](calculos/067-media-movel-convergente-e-divergente-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/067-media-movel-convergente-e-divergente-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/067-media-movel-convergente-e-divergente-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_067.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000502344-moving-average-convergence-divergence-macd-indicator/)

A ficha corresponde à **página 71 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-068"></a>
## 068 — Média móvel ponderada por volume

**Código cadastrado no CandleLab:** `VWMA@1`.

**Família:** Médias · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

A VWMA divide a soma de preço×volume pela soma do volume em uma janela móvel de N candles. Candles de maior volume pesam mais.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Preços 100 e 110 com volumes 1 e 3 geram VWMA=107,5.

**Cuidados:** Não confundir com VWAP ancorado: a VWMA descarta barras antigas conforme a janela avança.

**Dados necessários:** Preço e volume.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Soma 20 de fechamento × volume / soma 20 de volume. |
| Níveis de referência | [] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Média móvel ponderada por volume — Cálculo sobre dados reais](images/068-media-movel-ponderada-por-volume.png)

**Como ler:** A janela avança com o tempo; candles antigos são descartados, diferentemente de um VWAP ancorado.

**Valores do exemplo:** VWMA 20: **60,412.1** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/068-media-movel-ponderada-por-volume-exemplo.json)
- [Parâmetros exatos — JSON](calculos/068-media-movel-ponderada-por-volume-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/068-media-movel-ponderada-por-volume-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/068-media-movel-ponderada-por-volume-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_068.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000592293-volume-weighted-moving-average-vwma/)

A ficha corresponde à **página 72 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-069"></a>
## 069 — Média Móvel Tripla (TRIX)

**Código cadastrado no CandleLab:** `TRIX@1`.

**Família:** Momentum · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

Apesar do nome traduzido, TRIX é a taxa de variação percentual de uma série suavizada por três EMAs sucessivas. Pode ter linha de sinal.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** TRIX acima de zero indica crescimento da série triplamente suavizada.

**Cuidados:** Não é TEMA e não é uma média de preço diretamente sobreposta ao gráfico. A tripla suavização aumenta o aquecimento necessário.

**Dados necessários:** Preço.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Variação percentual da terceira EMA15; sinal EMA9. |
| Níveis de referência | [0] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Média Móvel Tripla (TRIX) — Cálculo sobre dados reais](images/069-media-movel-tripla-trix.png)

**Como ler:** É variação da série suavizada; a TEMA de preço é outro cálculo e aparece na ficha 112.

**Valores do exemplo:** TRIX 15: **-0.0703796** (barra 2026-11-24T15:00:00Z)

Sinal EMA9: **-0.0473514** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/069-media-movel-tripla-trix-exemplo.json)
- [Parâmetros exatos — JSON](calculos/069-media-movel-tripla-trix-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/069-media-movel-tripla-trix-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/069-media-movel-tripla-trix-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_069.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000502331-trix/)

A ficha corresponde à **página 73 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-070"></a>
## 070 — Negative volume index

**Código cadastrado no CandleLab:** `NVI@1`.

**Família:** Volume · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

O NVI atualiza um índice pela variação percentual do preço somente quando o volume cai em relação à barra anterior.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Índice 1.000 e retorno de +2% em candle de volume menor resultam em NVI=1.020.

**Cuidados:** A interpretação tradicional sobre investidores informados é uma hipótese, não algo observado pelo indicador.

**Dados necessários:** Preço e volume.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Atualização pelo retorno apenas quando V atual < V anterior. |
| Níveis de referência | [] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Negative volume index — Cálculo sobre dados reais](images/070-negative-volume-index.png)

**Como ler:** A linha pode ficar parada se o volume aumenta, mesmo quando o preço muda.

**Valores do exemplo:** NVI; início 1.000: **1,185.96** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/070-negative-volume-index-exemplo.json)
- [Parâmetros exatos — JSON](calculos/070-negative-volume-index-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/070-negative-volume-index-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/070-negative-volume-index-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_070.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000773005-negative-volume-index-nvi/)

A ficha corresponde à **página 74 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-071"></a>
## 071 — Net volume

**Código cadastrado no CandleLab:** `NET_VOLUME@1`.

**Família:** Volume · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

Atribui sinal positivo ou negativo ao volume conforme o preço sobe ou desce entre barras. Resume volume associado à direção do fechamento.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Fechamento maior que o anterior com volume 500 gera contribuição positiva de 500.

**Cuidados:** Não é diferença exata entre compras e vendas agressoras. A regra para fechamento igual deve ser definida.

**Dados necessários:** Preço e volume.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Sinal pela variação C-C anterior; volume com sinal; empates produzem zero. |
| Níveis de referência | [0] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Net volume — Cálculo sobre dados reais](images/071-net-volume.png)

**Como ler:** Uma pequena alta atribui sinal positivo a todo o volume da barra; isso não identifica o agressor de cada negócio.

**Valores do exemplo:** Net Volume: **-1,152.19** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/071-net-volume-exemplo.json)
- [Parâmetros exatos — JSON](calculos/071-net-volume-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/071-net-volume-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/071-net-volume-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_071.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000589192-net-volume/)

A ficha corresponde à **página 75 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-072"></a>
## 072 — Nuvem Ichimoku

**Código cadastrado no CandleLab:** `ICHIMOKU@1`.

**Família:** Tendência e estrutura · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

Combina Tenkan, Kijun, duas linhas que formam a nuvem e uma linha de fechamento deslocada. Usa pontos médios de amplitudes para organizar tendência e referências.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Preço acima da nuvem com Tenkan acima de Kijun é uma leitura tradicional de alinhamento positivo.

**Cuidados:** Linhas projetadas à direita são deslocamentos de cálculos atuais, não preços futuros. Evite vazamento temporal ao implementar.

**Dados necessários:** OHLC.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Ichimoku 9/26/52; nuvem deslocada 26 barras à direita; Chikou 26 à esquerda. |
| Níveis de referência | [] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Nuvem Ichimoku — Cálculo sobre dados reais](images/072-nuvem-ichimoku.png)

**Como ler:** A nuvem projetada é deslocamento de cálculos já conhecidos, sem usar preços futuros. A linha Chikou apenas reposiciona o fechamento. As séries no JSON estão no instante de cálculo; deslocamentos gráficos ficam em campo separado.

**Valores do exemplo:** Tenkan 9: **60,039.2** (barra 2026-11-24T15:00:00Z)

Kijun 26: **61,997** (barra 2026-11-24T15:00:00Z)

SenkouA (valor no cálculo): **61,018.1** (barra 2026-11-24T15:00:00Z)

SenkouB (valor no cálculo): **61,997** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/072-nuvem-ichimoku-exemplo.json)
- [Parâmetros exatos — JSON](calculos/072-nuvem-ichimoku-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/072-nuvem-ichimoku-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/072-nuvem-ichimoku-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_072.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000589152-ichimoku-cloud/)

A ficha corresponde à **página 76 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-073"></a>
## 073 — On-balance volume

**Código cadastrado no CandleLab:** `OBV@1`.

**Família:** Volume · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

O OBV acumula todo o volume quando o fechamento sobe e o subtrai quando cai; mantém o valor em empates na forma usual.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Volume 1.000 em alta e 700 em baixa produzem saldo acumulado +300.

**Cuidados:** Ignora a magnitude da variação: uma alta mínima recebe todo o volume. O nível absoluto depende do ponto inicial.

**Dados necessários:** Preço e volume.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Volume somado em altas de fechamento, subtraído em baixas, zero em empates. |
| Níveis de referência | [] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![On-balance volume — Cálculo sobre dados reais](images/073-on-balance-volume.png)

**Como ler:** Observe a direção da linha, cuja escala absoluta depende do início escolhido.

**Valores do exemplo:** OBV; início zero: **-92,563.5** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/073-on-balance-volume-exemplo.json)
- [Parâmetros exatos — JSON](calculos/073-on-balance-volume-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/073-on-balance-volume-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/073-on-balance-volume-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_073.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000502593-on-balance-volume-obv/)

A ficha corresponde à **página 77 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-074"></a>
## 074 — Open interest

**Código cadastrado no CandleLab:** `OPEN_INTEREST@1`.

**Uso atual das fontes (10/12/2026):** o modal abre em **Buscar na Binance Futures**. Em **Fonte da consulta**, a opção **Binance Futures oficial** consulta o histórico online com retenção dos últimos 30 dias; **Demonstração — reprodução histórica 074** consulta o endpoint de teste configurado na API, usando as observações reais preservadas deste estudo, sem consulta ao provedor em tempo real. O replay exige BTCUSDT/1h e reproduz a última observação disponível de cada hora, mantendo o timestamp original. A comparação verificou 240/240 barras em quantidade e USDT. Biblioteca, JSON e snapshots antigos continuam disponíveis. Uma consulta direta à Binance com `period=1h` não garante os mesmos pontos da agregação original. Consulte o [guia de reprodução histórica](../docs/binance_futures_replay_074.md) e o [guia de fontes](../docs/fontes_auxiliares_indicadores.md).

**Família:** Derivativos · **Natureza do exemplo novo:** Exemplo real de futuros · separado do mercado Spot.

### O que é e como interpretar

Mede contratos de derivativos ainda abertos. Abertura e encerramento de posições alteram o estoque de contratos, diferentemente do volume negociado.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Preço e interesse em aberto subindo mostram aumento de exposição durante a alta, sem revelar quem vencerá.

**Cuidados:** BTCUSDT Spot não possui contratos em aberto próprios. É necessário escolher o contrato de futuros e sua fonte.

**Dados necessários:** Série externa de derivativos.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Binance BTCUSDT perpétuo USD-M; última observação realmente disponível dentro de cada hora; campos sum_open_interest e valor nocional preservados. |
| Níveis de referência | [] |
| Tipo de exemplo | Exemplo real de futuros · separado do mercado Spot |
| market | USD-M Futures |
| instrument | BTCUSDT perpetual |
| aggregation | last observation within each hour |
| forward_fill | false |
| value_currency | USDT |
| quantity_unit | original Binance sum_open_interest units |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Open interest — Exemplo real de futuros · separado do mercado Spot](images/074-open-interest.png)

**Como ler:** Exemplo complementar de futuros, separado do BTCUSDT Spot. Não existe OI do Spot. Lacunas de observação não são preenchidas nem interpoladas.

**Valores do exemplo:** Open Interest: BTCUSDT USD-M Futures: **97,289.2** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/074-open-interest-exemplo.json)
- [Parâmetros exatos — JSON](calculos/074-open-interest-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/074-open-interest-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/074-open-interest-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_074.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000685269-open-interest/)

A ficha corresponde à **página 78 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-075"></a>
## 075 — Percentage volume oscillator

**Código cadastrado no CandleLab:** `PVO@1`.

**Família:** Volume · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

O PVO é 100×(EMA rápida do volume-EMA lenta do volume)/EMA lenta do volume. Destaca atividade recente acima ou abaixo de uma base.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** EMAs de volume de 120 e 100 produzem PVO=20%.

**Cuidados:** Positivo significa volume relativo maior, sem direção de preço implícita. Não mede agressão compradora.

**Dados necessários:** Volume.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Diferença percentual entre EMA12 e EMA26 do volume. |
| Níveis de referência | [0] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Percentage volume oscillator — Cálculo sobre dados reais](images/075-percentage-volume-oscillator.png)

**Como ler:** Acima de zero indica volume recente relativamente maior, sem implicar direção positiva do preço.

**Valores do exemplo:** PVO 12/26: **-0.815459** (barra 2026-11-24T15:00:00Z)

Sinal EMA9: **-5.09748** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/075-percentage-volume-oscillator-exemplo.json)
- [Parâmetros exatos — JSON](calculos/075-percentage-volume-oscillator-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/075-percentage-volume-oscillator-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/075-percentage-volume-oscillator-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_075.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000591350-percentage-volume-oscillator-pvo/)

A ficha corresponde à **página 79 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-076"></a>
## 076 — Performance

**Código cadastrado no CandleLab:** `PERFORMANCE@1`.

**Família:** Desempenho · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

Mostra a variação percentual do preço em relação a referências de períodos escolhidos. Ajuda a comparar retornos em diferentes horizontes.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Preço inicial 100 e atual 112 correspondem a desempenho de +12%.

**Cuidados:** Não representa lucro líquido de uma estratégia e não inclui automaticamente custos, posição ou reinvestimento.

**Dados necessários:** Preço e calendário.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Base fixa no primeiro fechamento; retorno simples do ativo. |
| Níveis de referência | [0] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Performance — Cálculo sobre dados reais](images/076-performance.png)

**Como ler:** Não é resultado de uma estratégia: não existem posições, custos ou regras de negociação nesta curva.

**Valores do exemplo:** Retorno desde barra 0: **-3.38185** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/076-performance-exemplo.json)
- [Parâmetros exatos — JSON](calculos/076-performance-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/076-performance-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/076-performance-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_076.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000736064-performance/)

A ficha corresponde à **página 80 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-077"></a>
## 077 — Pivot points high low

**Código cadastrado no CandleLab:** `PIVOTS@1`.

**Família:** Estrutura · **Natureza do exemplo novo:** Adaptação explícita sobre dados reais.

### O que é e como interpretar

Marca máximas e mínimas locais confirmadas por um número de barras à esquerda e à direita. Localiza pontos de oscilação.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Um topo com duas barras de cada lado só é confirmado após as duas barras posteriores fecharem.

**Cuidados:** A marca pode aparecer sobre o topo passado. No backtest, o sinal pertence à confirmação, não à data visual do pivô.

**Dados necessários:** OHLC; barras posteriores para confirmar.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Pivôs 3/3; empate de extremos aceito; valores alinhados na confirmação. |
| Níveis de referência | [] |
| Tipo de exemplo | Adaptação explícita sobre dados reais |
| left | 3 |
| right | 3 |
| alignment | confirmation |
| equal_extrema_allowed | true |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Pivot points high low — Adaptação explícita sobre dados reais](images/077-pivot-points-high-low.png)

**Como ler:** A marca só existe 3 barras após o extremo; linha pontilhada identifica o atraso.

**Valores do exemplo:** Topo confirmado: **61,682** (barra 2026-11-24T04:00:00Z)

Fundo confirmado: **59,390.9** (barra 2026-11-24T13:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/077-pivot-points-high-low-exemplo.json)
- [Parâmetros exatos — JSON](calculos/077-pivot-points-high-low-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/077-pivot-points-high-low-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/077-pivot-points-high-low-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_077.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000589195-pivot-points-high-low/)

A ficha corresponde à **página 81 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-078"></a>
## 078 — Pivot points standard

**Código para novas análises no CandleLab:** `PIVOTS_STANDARD@2`.

**Compatibilidade:** `PIVOTS_STANDARD@1` é alias de `PIVOTS_STANDARD@2`, com `method="traditional"`, `period="day"` e projeção das saídas `pivot`, `r1` e `s1`. O catálogo contém somente o canônico, que oferece os demais métodos e calendários.

**Família:** Estrutura · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

Calcula um pivô central e suportes/resistências a partir de OHLC do período anterior. Existem métodos Traditional, Fibonacci, Woodie, Classic, DM e Camarilla.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Na fórmula central tradicional, H=110, L=90 e C=100 dão P=(H+L+C)/3=100.

**Cuidados:** Métodos produzem níveis diferentes. Escolha o mesmo período e a mesma definição de sessão para comparar resultados.

**Dados necessários:** OHLC agregado do período anterior.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | H/L/C do dia UTC anterior completo: P=(H+L+C)/3; R1=2P−L; S1=2P−H. |
| Níveis de referência | [] |
| Tipo de exemplo | Cálculo sobre dados reais |
| period | 1D UTC |
| type | traditional |
| resistance_count | 1 |
| support_count | 1 |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Pivot points standard — Cálculo sobre dados reais](images/078-pivot-points-standard.png)

**Como ler:** Níveis disponíveis desde a abertura do dia seguinte.

**Valores do exemplo:** P tradicional: **62,086.7** (barra 2026-11-24T15:00:00Z)

R1: **63,787.4** (barra 2026-11-24T15:00:00Z)

S1: **59,570.2** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/078-pivot-points-standard-exemplo.json)
- [Parâmetros exatos — JSON](calculos/078-pivot-points-standard-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/078-pivot-points-standard-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/078-pivot-points-standard-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_078.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000521824-pivot-points-standard/)

A ficha corresponde à **página 82 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-079"></a>
## 079 — Positive volume index

**Código cadastrado no CandleLab:** `PVI@1`.

**Família:** Volume · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

O PVI atualiza um índice pelo retorno do preço somente quando o volume aumenta em relação ao anterior.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Índice 1.000 e queda de 1% em candle de maior volume resultam em PVI=990.

**Cuidados:** Atividade maior não implica atuação de um tipo específico de investidor. O índice herda o retorno dos candles selecionados.

**Dados necessários:** Preço e volume.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Atualização pelo retorno apenas quando V atual > V anterior. |
| Níveis de referência | [] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Positive volume index — Cálculo sobre dados reais](images/079-positive-volume-index.png)

**Como ler:** A linha reage somente aos candles selecionados por aumento de volume.

**Valores do exemplo:** PVI; início 1.000: **814.68** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/079-positive-volume-index-exemplo.json)
- [Parâmetros exatos — JSON](calculos/079-positive-volume-index-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/079-positive-volume-index-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/079-positive-volume-index-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_079.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000773006-positive-volume-index-pvi/)

A ficha corresponde à **página 83 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-080"></a>
## 080 — Preço médio ponderado por volume

**Código para novas análises no CandleLab:** `ANCHORED_VWAP@3`.

**Compatibilidade:** `ANCHORED_VWAP@1`, `ANCHORED_VWAP@2` e `VWAP@1` são aliases de `ANCHORED_VWAP@3`. O alias @1 desta ficha fixa `anchor="dataset"`, `source="hlc3"`, `anchor_time_ms=0` e somente `value`; também preserva sua validação temporal histórica. O alias `VWAP@1` usa a âncora diária. Consulte a tabela de compatibilidade antes de substituir uma seleção salva.

**Família:** Médias · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

O VWAP soma preço representativo×volume desde uma âncora e divide pelo volume acumulado. Normalmente reinicia por sessão ou outro período.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Negócios a 100 com volume 1 e a 110 com volume 3 dão VWAP exato de 107,5.

**Cuidados:** VWAP calculado com preço típico de candles é uma aproximação do VWAP por negócios. A âncora deve ser explícita.

**Dados necessários:** OHLCV; negócios para valor exato.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Âncora na barra 0; soma de preço típico × volume / soma do volume. |
| Níveis de referência | [] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Preço médio ponderado por volume — Cálculo sobre dados reais](images/080-preco-medio-ponderado-por-volume.png)

**Como ler:** É aproximação por candles. O preço médio exato dos negócios usa seu valor negociado e sua quantidade.

**Valores do exemplo:** VWAP de preço típico: **71,495** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/080-preco-medio-ponderado-por-volume-exemplo.json)
- [Parâmetros exatos — JSON](calculos/080-preco-medio-ponderado-por-volume-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/080-preco-medio-ponderado-por-volume-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/080-preco-medio-ponderado-por-volume-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_080.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000502018-volume-weighted-average-price-vwap/)

A ficha corresponde à **página 84 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-081"></a>
## 081 — Price momentum oscillator

**Código cadastrado no CandleLab:** `PMO@1`.

**Família:** Momentum · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

O PMO suaviza a taxa de variação de um período em duas etapas e pode apresentar sinal por EMA. Busca comparar impulso com menor ruído.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** PMO crescente e acima do sinal descreve aceleração positiva no cálculo.

**Cuidados:** Não equivale ao MACD de preço. A forma específica de suavização e a escala precisam ser preservadas.

**Dados necessários:** Preço.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | ROC1; filtros exponenciais com alfa 2/35 e 2/20; fator 10; sinal EMA10. |
| Níveis de referência | [0] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Price momentum oscillator — Cálculo sobre dados reais](images/081-price-momentum-oscillator.png)

**Como ler:** O PMO suaviza variações percentuais, diferentemente do MACD que compara médias de preço.

**Valores do exemplo:** PMO 35/20: **-0.422157** (barra 2026-11-24T15:00:00Z)

Sinal EMA10: **-0.241872** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/081-price-momentum-oscillator-exemplo.json)
- [Parâmetros exatos — JSON](calculos/081-price-momentum-oscillator-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/081-price-momentum-oscillator-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/081-price-momentum-oscillator-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_081.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000773010-price-momentum-oscillator-pmo/)

A ficha corresponde à **página 85 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-082"></a>
## 082 — Price oscillator

**Código cadastrado no CandleLab:** `PPO@1`.

**Família:** Momentum · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

Na forma percentual PPO, calcula a diferença entre médias rápida e lenta dividida pela lenta, multiplicada por 100. Facilita comparação de distância relativa entre médias.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Média rápida 105 e lenta 100 produzem PPO=5%.

**Cuidados:** Confira se a versão escolhida é percentual ou absoluta. Não confundir com PVO, que aplica a lógica ao volume.

**Dados necessários:** Preço.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Forma percentual: 100 × (EMA12-EMA26)/EMA26. |
| Níveis de referência | [0] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Price oscillator — Cálculo sobre dados reais](images/082-price-oscillator.png)

**Como ler:** A normalização facilita leitura relativa; confira se o script escolhido usa a versão percentual ou absoluta.

**Valores do exemplo:** PPO 12/26: **-0.534903** (barra 2026-11-24T15:00:00Z)

Sinal EMA9: **-0.457606** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/082-price-oscillator-exemplo.json)
- [Parâmetros exatos — JSON](calculos/082-price-oscillator-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/082-price-oscillator-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/082-price-oscillator-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_082.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000502346-percentage-price-oscillator-ppo/)

A ficha corresponde à **página 86 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-083"></a>
## 083 — Price target

**Código cadastrado no CandleLab:** `ANALYST_PRICE_TARGET@1`.

**Uso atual das fontes (08/12/2026):** A aplicação permite importar e reutilizar fontes de consenso pela biblioteca persistente. O [ambiente Mockoon de Price Target](../docs/analyst_price_target_v0.4.0.md) e o botão local de exemplo são explicitamente fictícios, com origem `MOCK_PRICE_TARGET@1`. O estudo histórico desta ficha continua sem consenso real de analistas; o exemplo de teste não preenche essa ausência. Consulte o [guia de fontes](../docs/fontes_auxiliares_indicadores.md).

**Família:** Projeções de analistas · **Natureza do exemplo novo:** Consenso de analistas não disponível neste estudo.

### O que é e como interpretar

Exibe preços-alvo mínimo, médio e máximo de analistas para aproximadamente um ano, quando o provedor disponibiliza esses dados.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Alvo médio 120 frente a preço de referência 100 representa expectativa publicada de +20%.

**Cuidados:** Não é previsão calculada por candles. Pode não existir para BTCUSDT Spot e pode mudar quando analistas atualizam estimativas.

**Dados necessários:** Projeções externas de analistas.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Nenhuma série de consenso de analistas verificada foi obtida para este exemplo BTCUSDT. |
| Níveis de referência | [] |
| Tipo de exemplo | Consenso de analistas não disponível neste estudo |
| source_type | consensus analyst forecasts |
| source_obtained | false |
| estimated_from_candles | false |
| reason | No verified analyst consensus series in this package |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Price target — Consenso de analistas não disponível neste estudo](images/083-price-target.png)

**Como ler:** Price Target depende de previsões externas mínimo/médio/máximo e data de publicação; não pode ser derivado dos candles. Esta ficha permanece sem alvo numérico.

**Valores do exemplo:** Sem valores de analistas: Price Target depende de previsões externas mínimo/médio/máximo e data de publicação; não pode ser derivado dos candles. Esta ficha permanece sem alvo numérico.

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/083-price-target-exemplo.json)
- [Parâmetros exatos — JSON](calculos/083-price-target-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/083-price-target-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/083-price-target-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_083.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000730980-price-target-indicator/)

A ficha corresponde à **página 87 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-084"></a>
## 084 — Price-volume trend

**Código cadastrado no CandleLab:** `PVT@1`.

**Família:** Volume · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

O PVT acumula retorno percentual de cada barra multiplicado pelo volume: PVT anterior + V×(C-C anterior)/C anterior.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Retorno de 2% com volume 1.000 adiciona 20 à série.

**Cuidados:** Não é entrada líquida de capital. Diferentemente do OBV, pondera o volume pelo tamanho relativo da variação.

**Dados necessários:** Preço e volume.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Soma de volume × retorno fracionário de cada barra. |
| Níveis de referência | [] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Price-volume trend — Cálculo sobre dados reais](images/084-price-volume-trend.png)

**Como ler:** Ao contrário do OBV, o tamanho da variação percentual participa da contribuição de volume.

**Valores do exemplo:** PVT; início zero: **-142.068** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/084-price-volume-trend-exemplo.json)
- [Parâmetros exatos — JSON](calculos/084-price-volume-trend-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/084-price-volume-trend-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/084-price-volume-trend-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_084.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000502345-price-volume-trend-pvt/)

A ficha corresponde à **página 88 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-085"></a>
## 085 — Pring's special K

**Código cadastrado no CandleLab:** `SPECIAL_K@1`.

**Família:** Momentum · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

Combina taxas de variação suavizadas de vários horizontes para resumir ciclos de curto, médio e longo prazo em uma única série.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Vários componentes positivos podem sustentar o Special K enquanto oscilações curtas apenas reduzem sua inclinação.

**Cuidados:** É mais complexo que KST e pode exigir bastante histórico. Um cruzamento não é garantia de mudança estrutural.

**Dados necessários:** Preço; histórico extenso.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | 12 ROCs 10/15/20/30/40/65/75/100/195/265/390/530; SMAs 10/10/10/15/50/65/75/100/130/130/130/195; pesos 1/2/3/4 repetidos; sinalSMA100+SMA100. |
| Níveis de referência | [0] |
| Tipo de exemplo | Cálculo sobre dados reais |
| roc_lengths | [10, 15, 20, 30, 40, 65, 75, 100, 195, 265, 390, 530] |
| sma_lengths | [10, 10, 10, 15, 50, 65, 75, 100, 130, 130, 130, 195] |
| weights | [1, 2, 3, 4, 1, 2, 3, 4, 1, 2, 3, 4] |
| signal_smas | [100, 100] |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Pring's special K — Cálculo sobre dados reais](images/085-pring-s-special-k.png)

**Como ler:** Os 4.000 candles reais fornecem aquecimento; mostra o trecho recente da mesma série BTC.

**Valores do exemplo:** SpecialK: **-239.318** (barra 2026-11-24T15:00:00Z)

SinalSMA100+SMA100: **-241.014** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/085-pring-s-special-k-exemplo.json)
- [Parâmetros exatos — JSON](calculos/085-pring-s-special-k-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/085-pring-s-special-k-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/085-pring-s-special-k-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_085.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000773011-pring-s-special-k/)

A ficha corresponde à **página 89 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-086"></a>
## 086 — Rank correlation index

**Código cadastrado no CandleLab:** `RCI@1`.

**Família:** Momentum · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

O RCI compara a ordem dos preços com a ordem do tempo, usando correlação por postos e escala -100 a 100.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Preços estritamente crescentes na janela aproximam o RCI de +100.

**Cuidados:** Não mede variação percentual nem correlação entre dois ativos. Empates de preço exigem política de ranqueamento.

**Dados necessários:** Preço.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Correlação de Spearman entre ordem dos preços e ordem temporal em 14 barras; escala ×100. |
| Níveis de referência | [-80, 0, 80] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Rank correlation index — Cálculo sobre dados reais](images/086-rank-correlation-index.png)

**Como ler:** Sequências mais ordenadas se aproximam de ±100, mesmo quando a variação de preço é pequena.

**Valores do exemplo:** RCI 14: **-20.4396** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/086-rank-correlation-index-exemplo.json)
- [Parâmetros exatos — JSON](calculos/086-rank-correlation-index-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/086-rank-correlation-index-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/086-rank-correlation-index-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_086.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000765570-rank-correlation-index-rci/)

A ficha corresponde à **página 90 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-087"></a>
## 087 — Rate of change

**Código cadastrado no CandleLab:** `ROC@1`.

**Família:** Momentum · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

O ROC mede 100×(C/C de N períodos-1). Expressa a variação percentual dentro de um horizonte fixo.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Preço de 100 para 110 em dez barras gera ROC(10)=10%.

**Cuidados:** Não mede a regularidade do caminho. Um salto único e uma alta gradual podem terminar com o mesmo ROC.

**Dados necessários:** Preço.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | 100 × (C/C de dez barras atrás - 1). |
| Níveis de referência | [0] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Rate of change — Cálculo sobre dados reais](images/087-rate-of-change.png)

**Como ler:** A curva mede retorno no horizonte fixo, sem revelar se o caminho foi suave ou irregular.

**Valores do exemplo:** ROC 10: **-1.49661** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/087-rate-of-change-exemplo.json)
- [Parâmetros exatos — JSON](calculos/087-rate-of-change-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/087-rate-of-change-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/087-rate-of-change-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_087.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000502343-rate-of-change-roc/)

A ficha corresponde à **página 91 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-088"></a>
## 088 — RCI ribbon

**Código cadastrado no CandleLab:** `RCI_RIBBON@1`.

**Família:** Momentum · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

Exibe três RCIs de janelas diferentes para comparar alinhamento de curto, médio e longo prazo.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** RCI curto voltando para cima enquanto os longos permanecem positivos pode sugerir retomada no modelo.

**Cuidados:** Os três cálculos vêm do mesmo preço. Divergências entre horizontes precisam de regras e não garantem reversão.

**Dados necessários:** Preço.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Três correlações por postos; períodos 9/26/52. |
| Níveis de referência | [-80, 0, 80] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![RCI ribbon — Cálculo sobre dados reais](images/088-rci-ribbon.png)

**Como ler:** A faixa compara a organização dos movimentos em três janelas da mesma série.

**Valores do exemplo:** RCI 9: **-10** (barra 2026-11-24T15:00:00Z)

RCI 26: **-85.8462** (barra 2026-11-24T15:00:00Z)

RCI 52: **-37.4285** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/088-rci-ribbon-exemplo.json)
- [Parâmetros exatos — JSON](calculos/088-rci-ribbon-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/088-rci-ribbon-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/088-rci-ribbon-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_088.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000765571-rci-ribbon/)

A ficha corresponde à **página 92 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-089"></a>
## 089 — Relative strength index

**Código cadastrado no CandleLab:** `RSI@1`.

**Família:** Momentum · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

O RSI compara médias suavizadas de ganhos e perdas e converte a relação para escala 0-100. O período 14 é uma convenção popular.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Ganho médio 2 e perda média 1 produzem RS=2 e RSI≈66,7.

**Cuidados:** RSI acima de 70 pode persistir em alta forte. Sobrecompra e sobrevenda descrevem o cálculo, sem impor venda ou compra.

**Dados necessários:** Preço.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Ganhos e perdas suavizados por Wilder; período 14. |
| Níveis de referência | [30, 50, 70] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Relative strength index — Cálculo sobre dados reais](images/089-relative-strength-index.png)

**Como ler:** Estar acima de 70 ou abaixo de 30 não impõe reversão. Observe quanto tempo os extremos podem persistir.

**Valores do exemplo:** RSI 14: **39.1325** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/089-relative-strength-index-exemplo.json)
- [Parâmetros exatos — JSON](calculos/089-relative-strength-index-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/089-relative-strength-index-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/089-relative-strength-index-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_089.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000502338-relative-strength-index-rsi/)

A ficha corresponde à **página 93 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-090"></a>
## 090 — Relative vigor index

**Código cadastrado no CandleLab:** `RELATIVE_VIGOR@1`.

**Família:** Momentum · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

O RVI relaciona fechamento menos abertura à amplitude máxima-mínima, usando suavizações e uma linha de sinal. Busca captar a tendência de fechar na direção do movimento.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Fechamentos repetidamente acima da abertura tendem a favorecer valores positivos.

**Cuidados:** Não confundir com Relative Volatility Index, que compartilha a sigla RVI. Confira a ponderação das barras na implementação.

**Dados necessários:** OHLC.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Ponderação simétrica 1-2-2-1 de C-O e H-L, seguida de SMA10 e razão; sinal simétrico 4. |
| Níveis de referência | [0] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Relative vigor index — Cálculo sobre dados reais](images/090-relative-vigor-index.png)

**Como ler:** O fechamento frente à abertura é ponderado pela amplitude. A escala não é de volatilidade anualizada.

**Valores do exemplo:** Relative Vigor 10: **-0.0304445** (barra 2026-11-24T15:00:00Z)

Sinal simétrico 4: **-0.0583343** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/090-relative-vigor-index-exemplo.json)
- [Parâmetros exatos — JSON](calculos/090-relative-vigor-index-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/090-relative-vigor-index-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/090-relative-vigor-index-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_090.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000591593-relative-vigor-index/)

A ficha corresponde à **página 94 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-091"></a>
## 091 — Relative volatility index

**Código cadastrado no CandleLab:** `RELATIVE_VOLATILITY@1`.

**Família:** Volatilidade e momentum · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

Aplica uma lógica semelhante ao RSI a medidas de desvio-padrão, separadas segundo a direção do preço. Oscila normalmente entre 0 e 100.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Leitura acima de 50 sugere maior contribuição de volatilidade associada a movimentos positivos.

**Cuidados:** Não é a volatilidade histórica anualizada e não é o Relative Vigor Index. A sigla compartilhada exige cuidado.

**Dados necessários:** Preço.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Desvio-padrão 10 separado pela direção C-C anterior; suavização Wilder 14; escala 0-100. |
| Níveis de referência | [50] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Relative volatility index — Cálculo sobre dados reais](images/091-relative-volatility-index.png)

**Como ler:** Esta figura usa a variante de fechamento do Relative Volatility Index. Não é o Vigor da ficha 90; outras versões usam H/L.

**Valores do exemplo:** RVI: desvio 10, Wilder 14: **39.0602** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/091-relative-volatility-index-exemplo.json)
- [Parâmetros exatos — JSON](calculos/091-relative-volatility-index-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/091-relative-volatility-index-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/091-relative-volatility-index-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_091.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000594684-relative-volatility-index/)

A ficha corresponde à **página 95 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-092"></a>
## 092 — Relative volume at time

**Código cadastrado no CandleLab:** `RELATIVE_VOLUME_TIME@1`.

**Família:** Volume · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

Compara o volume atual com a média histórica observada na mesma posição temporal de períodos anteriores, em modo regular ou acumulado.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Volume de 200 às 10h frente à média de 100 nesse horário dá razão 2.

**Cuidados:** O horário, a âncora e o candle ainda aberto afetam a comparação. Em cripto, dias da semana podem ter padrões distintos.

**Dados necessários:** OHLCV com timestamps e histórico comparável.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Volume de cada hora / média da mesma hora em até cinco dias anteriores; modo não acumulado. |
| Níveis de referência | [1] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Relative volume at time — Cálculo sobre dados reais](images/092-relative-volume-at-time.png)

**Como ler:** As comparações respeitam a posição horária dentro do dia; não comparam simplesmente com a barra anterior.

**Valores do exemplo:** Volume relativo no mesmo horário: **0.512966** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/092-relative-volume-at-time-exemplo.json)
- [Parâmetros exatos — JSON](calculos/092-relative-volume-at-time-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/092-relative-volume-at-time-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/092-relative-volume-at-time-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_092.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000705489-relative-volume-at-time/)

A ficha corresponde à **página 96 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-093"></a>
## 093 — Rob Booker - intraday pivot points

**Código cadastrado no CandleLab:** `UTC_BLOCK_PIVOT@1`.

**Família:** Estrutura · **Natureza do exemplo novo:** Adaptação explícita sobre dados reais.

### O que é e como interpretar

Marca pivôs intradiários em períodos como 1, 4 ou 8 horas. No método de Booker, pivôs não tocados são observados como possíveis alvos.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Um pivô de quatro horas sem interseção por candles pode permanecer como referência horizontal.

**Cuidados:** Não há obrigação de retorno ao pivô. A regra de toque e os limites temporais do período precisam ser explícitos.

**Dados necessários:** OHLC intradiário.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Pivô(H+L+C)/3 do blocoUTC anterior de 8h; ausência de toque conhecida só ao fechar todo o bloco seguinte. |
| Níveis de referência | [] |
| Tipo de exemplo | Adaptação explícita sobre dados reais |
| block_hours | 8 |
| missed_confirmation | end of next complete block |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Rob Booker - intraday pivot points — Adaptação explícita sobre dados reais](images/093-rob-booker-intraday-pivot-points.png)

**Como ler:** Adaptação: o nível não tocado não cria obrigação de retorno nem estava confirmado no início da observação.

**Valores do exemplo:** Pivô do bloco anterior: **60,524.4** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/093-rob-booker-intraday-pivot-points-exemplo.json)
- [Parâmetros exatos — JSON](calculos/093-rob-booker-intraday-pivot-points-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/093-rob-booker-intraday-pivot-points-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/093-rob-booker-intraday-pivot-points-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_093.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000594546-rob-booker-intraday-pivot-points/)

A ficha corresponde à **página 97 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-094"></a>
## 094 — Rob Booker - Knoxville divergence

**Código cadastrado no CandleLab:** `KNOXVILLE_DIVERGENCE@1`.

**Família:** Divergência · **Natureza do exemplo novo:** Adaptação explícita sobre dados reais.

### O que é e como interpretar

Combina divergência entre preço e momentum com uma condição extrema de RSI para destacar possíveis reversões.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Preço fazendo máxima maior enquanto momentum cai e RSI está sobrecomprado pode gerar sinal de baixa.

**Cuidados:** Divergências podem persistir. Identificação de extremos e confirmação devem ser consideradas antes de usar no backtest.

**Dados necessários:** Preço; confirmação conforme o script.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Pivôs 5/5 do preço; distância 5–60 barras; divergência regular pela comparação do oscilador nos mesmos extremos. FiltroRSI21 extremo 30/70 entre os pivôs. |
| Níveis de referência | [] |
| Tipo de exemplo | Adaptação explícita sobre dados reais |
| left | 5 |
| right | 5 |
| min_pivot_distance | 5 |
| max_pivot_distance | 60 |
| oscillator | Momentum 20 |
| rsi_filter | [21, 30, 70] |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Rob Booker - Knoxville divergence — Adaptação explícita sobre dados reais](images/094-rob-booker-knoxville-divergence.png)

**Como ler:** Detector independente, não reprodução certificada do Knoxville/RSIDivergence. Marcas só na confirmação.

**Valores do exemplo:** Momentum 20: **-1,536.16** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/094-rob-booker-knoxville-divergence-exemplo.json)
- [Parâmetros exatos — JSON](calculos/094-rob-booker-knoxville-divergence-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/094-rob-booker-knoxville-divergence-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/094-rob-booker-knoxville-divergence-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_094.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000591336-rob-booker-knoxville-divergence/)

A ficha corresponde à **página 98 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-095"></a>
## 095 — Rob Booker - missed pivot points

**Código cadastrado no CandleLab:** `MISSED_PIVOT@1`.

**Família:** Estrutura · **Natureza do exemplo novo:** Adaptação explícita sobre dados reais.

### O que é e como interpretar

Destaca pivôs de períodos anteriores que o preço não alcançou. Procura regiões de referência para eventuais correções e alvos.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Vários pivôs não tocados próximos entre si formam uma faixa de interesse no gráfico.

**Cuidados:** Não são dívidas do mercado: o preço pode nunca retornar. A leitura depende dos períodos e do critério de toque.

**Dados necessários:** OHLC agregado.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Pivô(H+L+C)/3 do blocoUTC anterior de 24h; ausência de toque conhecida só ao fechar todo o bloco seguinte. |
| Níveis de referência | [] |
| Tipo de exemplo | Adaptação explícita sobre dados reais |
| block_hours | 24 |
| missed_confirmation | end of next complete block |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Rob Booker - missed pivot points — Adaptação explícita sobre dados reais](images/095-rob-booker-missed-pivot-points.png)

**Como ler:** Adaptação: o nível não tocado não cria obrigação de retorno nem estava confirmado no início da observação.

**Valores do exemplo:** Exemplo geométrico, visual ou de calendário; consulte as âncoras/eventos e tabelas do JSON.

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/095-rob-booker-missed-pivot-points-exemplo.json)
- [Parâmetros exatos — JSON](calculos/095-rob-booker-missed-pivot-points-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/095-rob-booker-missed-pivot-points-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/095-rob-booker-missed-pivot-points-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_095.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000594678-rob-booker-missed-pivot-points/)

A ficha corresponde à **página 99 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-096"></a>
## 096 — Rob Booker - reversal

**Código cadastrado no CandleLab:** `ROB_BOOKER_REVERSAL@1`.

**Família:** Reversão · **Natureza do exemplo novo:** Adaptação explícita sobre dados reais.

### O que é e como interpretar

Combina MACD e Estocástico: marca condição quando MACD cruza zero enquanto %K ainda está além do nível extremo correspondente.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** MACD cruza acima de zero com %K abaixo da sobrevenda e pode formar a marca verde, conforme parâmetros.

**Cuidados:** As duas condições podem ocorrer raramente. Não substitua a regra por um cruzamento MACD/sinal, que é outro evento.

**Dados necessários:** OHLC.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | MACD12/26 cruza zero junto com K(14,3)<20 para condição de alta; caso simétrico com K>80 para baixa. |
| Níveis de referência | [] |
| Tipo de exemplo | Adaptação explícita sobre dados reais |
| macd_fast | 12 |
| macd_slow | 26 |
| stochastic_length | 14 |
| k_smoothing | 3 |
| levels | [20, 80] |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Rob Booker - reversal — Adaptação explícita sobre dados reais](images/096-rob-booker-reversal.png)

**Como ler:** Conjunção lógica em dados reais; pode não haver sinal no trecho. Não utiliza cruzamento MACD/sinal.

**Valores do exemplo:** MACD12/26: **-324.291** (barra 2026-11-24T15:00:00Z)

EstocásticoK14,3: **30.7143** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/096-rob-booker-reversal-exemplo.json)
- [Parâmetros exatos — JSON](calculos/096-rob-booker-reversal-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/096-rob-booker-reversal-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/096-rob-booker-reversal-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_096.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000599840-rob-booker-reversal/)

A ficha corresponde à **página 100 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-097"></a>
## 097 — Rob Booker - Ziv ghost pivots

**Código cadastrado no CandleLab:** `DEVELOPING_PIVOT@1`.

**Família:** Estrutura · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

Projeta onde ficaria o pivô de um período futuro se os dados correntes fossem usados para encerrá-lo agora. É um nível provisório e dinâmico.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Durante a semana, a projeção do pivô da próxima semana muda à medida que H, L e C correntes mudam.

**Cuidados:** Não conhece os preços futuros. O nível muda antes do fechamento e não deve ser tratado como alvo garantido.

**Dados necessários:** OHLC agregado do período em formação.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | P=(máxima do dia até agora+mínima do dia até agora+C atual)/3. |
| Níveis de referência | [] |
| Tipo de exemplo | Cálculo sobre dados reais |
| period | 1D UTC |
| lookahead | false |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Rob Booker - Ziv ghost pivots — Cálculo sobre dados reais](images/097-rob-booker-ziv-ghost-pivots.png)

**Como ler:** A projeção muda ao longo do dia e não é o pivô de um dia futuro já conhecido.

**Valores do exemplo:** Pivô do próximo dia: projeção em formação: **60,264.8** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/097-rob-booker-ziv-ghost-pivots-exemplo.json)
- [Parâmetros exatos — JSON](calculos/097-rob-booker-ziv-ghost-pivots-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/097-rob-booker-ziv-ghost-pivots-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/097-rob-booker-ziv-ghost-pivots-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_097.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000594679-rob-booker-ziv-ghost-pivots/)

A ficha corresponde à **página 101 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-098"></a>
## 098 — RSI divergence indicator

**Código cadastrado no CandleLab:** `RSI_DIVERGENCE@1`.

**Família:** Divergência · **Natureza do exemplo novo:** Adaptação explícita sobre dados reais.

### O que é e como interpretar

Compara pivôs de preço e RSI para marcar divergências regulares e, conforme opções, ocultas. Avalia desacordo entre movimento e impulso.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Preço faz fundo menor, RSI faz fundo maior: divergência regular de alta.

**Cuidados:** Pivôs exigem barras de confirmação. A marca desenhada no fundo passado não podia ser conhecida no próprio fundo.

**Dados necessários:** OHLC; confirmação de pivôs.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Pivôs 5/5 do preço; distância 5–60 barras; divergência regular pela comparação do oscilador nos mesmos extremos. |
| Níveis de referência | [] |
| Tipo de exemplo | Adaptação explícita sobre dados reais |
| left | 5 |
| right | 5 |
| min_pivot_distance | 5 |
| max_pivot_distance | 60 |
| oscillator | RSI14 |
| rsi_filter | null |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![RSI divergence indicator — Adaptação explícita sobre dados reais](images/098-rsi-divergence-indicator.png)

**Como ler:** Detector independente, não reprodução certificada do Knoxville/RSIDivergence. Marcas só na confirmação.

**Valores do exemplo:** RSI14: **39.1325** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/098-rsi-divergence-indicator-exemplo.json)
- [Parâmetros exatos — JSON](calculos/098-rsi-divergence-indicator-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/098-rsi-divergence-indicator-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/098-rsi-divergence-indicator-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_098.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000589127-rsi-divergence-indicator/)

A ficha corresponde à **página 102 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-099"></a>
## 099 — RSI Estocástico

**Código cadastrado no CandleLab:** `STOCH_RSI@1`.

**Família:** Momentum · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

Aplica a fórmula do Estocástico aos valores do RSI: (RSI-mínimo RSI)/(máximo RSI-mínimo RSI), com linhas suavizadas.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** RSI atual próximo do maior RSI da janela faz o Stoch RSI se aproximar de 1, ou 100 na escala percentual.

**Cuidados:** É indicador de um indicador e pode ser muito sensível. Não confundir escala 0-1 com 0-100.

**Dados necessários:** Preço.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | RSI14; janela estocástica 14; %K SMA3; escala 0-100. |
| Níveis de referência | [20, 80] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![RSI Estocástico — Cálculo sobre dados reais](images/099-rsi-estocastico.png)

**Como ler:** O fechamento no topo da sua própria faixa de RSI pode produzir leitura alta mesmo com RSI moderado.

**Valores do exemplo:** Stoch RSI %K: **60.2487** (barra 2026-11-24T15:00:00Z)

%D SMA3: **66.2849** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/099-rsi-estocastico-exemplo.json)
- [Parâmetros exatos — JSON](calculos/099-rsi-estocastico-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/099-rsi-estocastico-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/099-rsi-estocastico-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_099.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000502333-stochastic-rsi-stoch-rsi/)

A ficha corresponde à **página 103 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-100"></a>
## 100 — SAR Parabólico

**Código cadastrado no CandleLab:** `PARABOLIC_SAR@1`.

**Família:** Saídas e tendência · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

O Parabolic SAR move pontos de referência usando extremos e fator de aceleração. Os pontos trocam de lado quando a regra de reversão é atingida.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Pontos abaixo do preço acompanham uma fase de alta no modelo; acima acompanham uma fase de baixa.

**Cuidados:** Mercados laterais podem produzir muitas trocas. Ordens de stop ainda dependem de execução, gaps e custos.

**Dados necessários:** OHLC.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Fator de aceleração inicial/passo 0,02; máximo 0,20; inicialização comprada na primeira barra. |
| Níveis de referência | [] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![SAR Parabólico — Cálculo sobre dados reais](images/100-sar-parabolico.png)

**Como ler:** A troca de lado indica reversão do estado do cálculo. A semente inicial e as regras de limite influenciam o início.

**Valores do exemplo:** Parabolic SAR: **60,708.7** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/100-sar-parabolico-exemplo.json)
- [Parâmetros exatos — JSON](calculos/100-sar-parabolico-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/100-sar-parabolico-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/100-sar-parabolico-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_100.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000502597-parabolic-sar-sar/)
- [Vídeo no YouTube — SAR Parabólico](https://www.youtube.com/watch?v=4cRWlrdarjU)

A ficha corresponde à **página 104 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-101"></a>
## 101 — Sazonalidade

**Código cadastrado no CandleLab:** `SEASONALITY_MONTH@1`, `SEASONALITY_CALENDAR@1`.

**Família:** Calendário e desempenho · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

Agrupa o comportamento histórico por posições no calendário, buscando padrões recorrentes em meses ou outros períodos configurados.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** A média dos retornos de novembro em vários anos pode ser comparada com a média dos demais meses.

**Cuidados:** Poucos anos, mudanças de regime e seleção de datas geram padrões enganosos. O passado agregado não é previsão.

**Dados necessários:** Preço com calendário; vários anos preferencialmente.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Retorno mensal(C fim/O início−1)×100; somente mesesUTC completos e sem lacunas do histórico 2017–2026; média e desvio amostral por mês. |
| Níveis de referência | [] |
| Tipo de exemplo | Cálculo sobre dados reais |
| return | close/open-1 |
| complete_months_only | true |
| exclude_missing_hours | true |
| stddev_ddof | 1 |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Sazonalidade — Cálculo sobre dados reais](images/101-sazonalidade.png)

**Como ler:** Não inclui o mês atual nem agosto 2017 parcial. Tamanhos de amostra por mês são informados; sazonalidade não é previsão.

**Valores do exemplo:** Exemplo geométrico, visual ou de calendário; consulte as âncoras/eventos e tabelas do JSON.

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/101-sazonalidade-exemplo.json)
- [Parâmetros exatos — JSON](calculos/101-sazonalidade-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/101-sazonalidade-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/101-sazonalidade-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_101.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000723025-seasonality/)

A ficha corresponde à **página 105 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-102"></a>
## 102 — Simple moving average

**Código cadastrado no CandleLab:** `SMA@1`.

**Família:** Médias · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

A SMA é a média aritmética dos últimos N valores da fonte escolhida. Suaviza flutuações e ajuda a descrever tendência.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Fechamentos 100, 102 e 104 produzem SMA(3)=102.

**Cuidados:** Cada barra tem o mesmo peso. A retirada de uma barra antiga pode mudar a média mesmo com pouco movimento atual.

**Dados necessários:** Preço.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Média aritmética dos últimos 20 fechamentos. |
| Níveis de referência | [] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Simple moving average — Cálculo sobre dados reais](images/102-simple-moving-average.png)

**Como ler:** Cada fechamento tem peso igual; a saída de uma barra antiga também altera a média.

**Valores do exemplo:** SMA 20: **60,548.5** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/102-simple-moving-average-exemplo.json)
- [Parâmetros exatos — JSON](calculos/102-simple-moving-average-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/102-simple-moving-average-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/102-simple-moving-average-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_102.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000696841-simple-moving-average/)

A ficha corresponde à **página 106 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-103"></a>
## 103 — SMI ergodic indicator

**Código cadastrado no CandleLab:** `SMI_ERGODIC@1`.

**Família:** Momentum · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

Divide variações de preço suavizadas duas vezes por variações absolutas também suavizadas e acrescenta uma linha de sinal. Pertence à família do True Strength Index.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Valor positivo acima do sinal descreve impulso líquido positivo em relação à oscilação total suavizada.

**Cuidados:** Não é o Stochastic Momentum Index baseado no centro da amplitude. Escala e parâmetros diferem entre implementações.

**Dados necessários:** Preço.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Dupla EMA5/20 de variação / dupla EMA5/20 de variação absoluta; escala em razão. |
| Níveis de referência | [0] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![SMI ergodic indicator — Cálculo sobre dados reais](images/103-smi-ergodic-indicator.png)

**Como ler:** É da família True Strength, não a distância ao centro da amplitude usada no Stochastic Momentum Index.

**Valores do exemplo:** SMI Ergodic 5/20: **-0.187686** (barra 2026-11-24T15:00:00Z)

Sinal EMA5: **-0.195287** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/103-smi-ergodic-indicator-exemplo.json)
- [Parâmetros exatos — JSON](calculos/103-smi-ergodic-indicator-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/103-smi-ergodic-indicator-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/103-smi-ergodic-indicator-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_103.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000594669-smi-ergodic-indicator/)

A ficha corresponde à **página 107 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-104"></a>
## 104 — SMI ergodic oscillator

**Código cadastrado no CandleLab:** `SMI_ERGODIC@1`.

**Família:** Momentum · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

Mostra a diferença entre o SMI Ergodic e sua linha de sinal, geralmente como histograma. Destaca aceleração relativa do impulso.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Histograma acima de zero indica SMI Ergodic acima de sua EMA de sinal.

**Cuidados:** Barras positivas diminuindo mostram perda de aceleração, sem necessariamente indicar queda do preço.

**Dados necessários:** Preço.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Mesmo SMI Ergodic 5/20 e sinal 5 da ficha 103; histograma da diferença. |
| Níveis de referência | [0] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![SMI ergodic oscillator — Cálculo sobre dados reais](images/104-smi-ergodic-oscillator.png)

**Como ler:** O histograma mede afastamento entre indicador e sinal, não o nível absoluto do impulso.

**Valores do exemplo:** SMI Ergodic - sinal: **0.00760082** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/104-smi-ergodic-oscillator-exemplo.json)
- [Parâmetros exatos — JSON](calculos/104-smi-ergodic-oscillator-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/104-smi-ergodic-oscillator-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/104-smi-ergodic-oscillator-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_104.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000594671-smi-ergodic-oscillator/)

A ficha corresponde à **página 108 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-105"></a>
## 105 — Smoothed moving average

**Código cadastrado no CandleLab:** `SMMA@1`.

**Família:** Médias · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

A SMMA usa suavização recursiva lenta, usualmente com peso 1/N para o preço atual após inicialização por média simples.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Com N=10, média anterior 100 e preço 110, a atualização usual produz 101.

**Cuidados:** É mais lenta que EMA de mesmo período convencional. A semente inicial afeta o começo do histórico.

**Dados necessários:** Preço.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Semente por SMA20; atualização (19×média anterior + C)/20. |
| Níveis de referência | [] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Smoothed moving average — Cálculo sobre dados reais](images/105-smoothed-moving-average.png)

**Como ler:** A suavização é lenta e o histórico de inicialização pode influenciar a comparação de valores.

**Valores do exemplo:** SMMA 20 (Wilder): **60,731.9** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/105-smoothed-moving-average-exemplo.json)
- [Parâmetros exatos — JSON](calculos/105-smoothed-moving-average-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/105-smoothed-moving-average-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/105-smoothed-moving-average-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_105.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000591343-smoothed-moving-average/)

A ficha corresponde à **página 109 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-106"></a>
## 106 — Stochastic momentum index

**Código cadastrado no CandleLab:** `STOCHASTIC_MOMENTUM@1`.

**Família:** Momentum · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

O SMI mede a distância do fechamento ao centro da amplitude recente e a normaliza pela amplitude, com dupla suavização. Pode exibir sua EMA como sinal.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Fechamento acima do centro da janela favorece SMI positivo; níveis ±40 são referências comuns.

**Cuidados:** Não é SMI Ergodic. A suavização reduz ruído e também atrasa mudanças; extremos não garantem reversão.

**Dados necessários:** OHLC.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Amplitude 10; dupla EMA3 para distância ao centro e amplitude; razão ×200; sinal 3. |
| Níveis de referência | [-40, 0, 40] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Stochastic momentum index — Cálculo sobre dados reais](images/106-stochastic-momentum-index.png)

**Como ler:** O sinal da curva localiza o fechamento em relação ao centro, após suavização. Não é SMI Ergodic.

**Valores do exemplo:** Stochastic Momentum Index 10/3: **0.471312** (barra 2026-11-24T15:00:00Z)

Sinal EMA3: **-0.889839** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/106-stochastic-momentum-index-exemplo.json)
- [Parâmetros exatos — JSON](calculos/106-stochastic-momentum-index-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/106-stochastic-momentum-index-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/106-stochastic-momentum-index-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_106.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000707882-stochastic-momentum-index-smi/)

A ficha corresponde à **página 110 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-107"></a>
## 107 — Supertrend

**Código cadastrado no CandleLab:** `SUPERTREND@1`.

**Família:** Saídas e tendência · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

Constrói bandas a partir de preço médio e ATR e mantém uma linha de tendência segundo regras de continuidade e troca de lado.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Preço fechando acima da linha de resistência do modelo pode mudar o estado para alta.

**Cuidados:** Regras recursivas importam: apenas desenhar preço ±ATR não reproduz Supertrend. Lateralizações podem causar várias trocas.

**Dados necessários:** OHLC.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | ATR10 de Wilder; multiplicador 3; continuidade das bandas e estado recursivo. |
| Níveis de referência | [] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Supertrend — Cálculo sobre dados reais](images/107-supertrend.png)

**Como ler:** A linha muda de lado conforme as regras de preço e banda. A figura não executa operações.

**Valores do exemplo:** Supertrend 10 ×3: **61,500.3** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/107-supertrend-exemplo.json)
- [Parâmetros exatos — JSON](calculos/107-supertrend-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/107-supertrend-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/107-supertrend-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_107.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000634738-supertrend/)

A ficha corresponde à **página 111 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-108"></a>
## 108 — Technical ratings

**Código para novas análises no CandleLab:** `TECHNICAL_RATINGS@3`. O estudo por múltiplos timeframes permanece separado em `TECHNICAL_RATINGS_MTF@1`.

**Compatibilidade:** `TECHNICAL_RATINGS_MA@1` é alias de `TECHNICAL_RATINGS@3`, com `group="mas"`, `ma_rules="unshifted_cloud"`, cálculo somente das médias e projeção das saídas históricas. `TECHNICAL_RATINGS@2` também é alias, com `ma_rules="confirmed_cloud"`. Os nomes antigos permanecem aceitos para seleções salvas e não são registros adicionais do catálogo.

**Família:** Indicador composto · **Natureza do exemplo novo:** Technical Ratings · opção Médias (15 componentes).

### O que é e como interpretar

Combina classificações de 26 componentes, entre médias e osciladores, em pontuações normalizadas de -1 a 1. Exibe categorias de venda a compra forte.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Pontuação geral acima de 0,5 corresponde à categoria Strong Buy na documentação consultada.

**Cuidados:** É concordância de regras técnicas, não probabilidade de lucro. Muitos componentes são correlacionados e podem mudar intrabar.

**Dados necessários:** OHLCV; vários intervalos se habilitados.

### Variantes disponíveis no CandleLab

O catálogo possui dois estudos relacionados à ficha 108. A edição histórica de médias é acessível por um alias, não por um terceiro registro de cálculo.

| Seleção | Finalidade | Utilização nas estratégias |
|---|---|---|
| `TECHNICAL_RATINGS@3` com `group="mas"`, `ma_rules="unshifted_cloud"` | Configuração do grupo histórico de 15 médias; o alias `TECHNICAL_RATINGS_MA@1` preserva cálculo e saídas MAs-only. | `TV_TECHNICAL_RATINGS@1` mantém o alias histórico. |
| `TECHNICAL_RATINGS@3` com `ma_rules="confirmed_cloud"` | 15 médias e 11 osciladores; `group` seleciona `all`, `mas` ou `oscillators`. O antigo `TECHNICAL_RATINGS@2` é alias desse modo. | `TV_TECHNICAL_RATINGS@2` usa o canônico, com o grupo registrado na execução. |
| `TECHNICAL_RATINGS_MTF@1` | Estudo separado por intervalos UTC confirmados; seleção por `timeframes_json`. | Não participa de nenhuma das duas estratégias acima. |

**Contrato do exemplo histórico:** alias `TECHNICAL_RATINGS_MA@1`. As figuras e os anexos mostram apenas os 15 votos de médias. Os modos completo e MTF não foram acrescentados aos anexos. A escolha isolada de `group="mas"`, sem observar `ma_rules` e a política do contrato histórico, não garante equivalência numérica.

**Para comparar indicadores com uma execução da estratégia:** use apenas a saída `rating` da variante correspondente e acrescente `ATR@2` com `period` igual ao `atr_period` registrado na execução (14 nos processamentos comparados). O ATR pertence à gestão de risco, não aos votos do rating. Limiares de compra/venda, ATR congelado na entrada e stops dependem da estratégia; a análise independente não os reproduz somente pela seleção dos indicadores.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | GrupoMAs:12 SMA/EMA(10/20/30/50/100/200), HMA9, VWMA20, Ichimoku 9/26/52; média dos 15 votos−1/0/+1; limiares±0,1/±0,5. |
| Níveis de referência | [-0.5, -0.1, 0.1, 0.5] |
| Tipo de exemplo | Technical Ratings · opção Médias (15 componentes) |
| rating_group | MAs |
| constituents | 15 |
| sma_ema_lengths | [10, 20, 30, 50, 100, 200] |
| hma | 9 |
| vwma | 20 |
| ichimoku | [9, 26, 52] |
| ichimoku_spans | computed without graphical displacement |
| all_rating_calculated | false |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Technical ratings — Technical Ratings · opção Médias (15 componentes)](images/108-technical-ratings.png)

**Como ler:** Opção MAs selecionada: 15 componentes de médias calculados com preços reais. A opção All inclui também os osciladores e não foi selecionada neste estudo.

**Valores do exemplo:** TechnicalRating: grupoMAs 15: **-0.933333** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/108-technical-ratings-exemplo.json)
- [Parâmetros exatos — JSON](calculos/108-technical-ratings-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/108-technical-ratings-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/108-technical-ratings-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_108.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000614331-technical-ratings/)

A ficha corresponde à **página 112 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-109"></a>
## 109 — Time-weighted average price

**Código para novas análises no CandleLab:** `TWAP@2`.

**Compatibilidade:** `DAILY_TWAP@1` é alias de `TWAP@2`, com `anchor="day"`, `source="ohlc4"`, `anchor_time_ms=0`, somente `value` e pesos unitários por candle. O contrato público canônico pondera pela duração; a configuração nominal day/ohlc4 não substitui a política histórica de acumulação. O alias/proveniência preserva a reprodução anterior.

**Família:** Médias · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

O TWAP calcula uma média de preço com peso temporal uniforme dentro de um período ancorado. Em barras de duração igual, aproxima uma média dos preços amostrados.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Três intervalos iguais a 100, 110 e 120 geram referência temporal média de 110.

**Cuidados:** O indicador visual não executa uma ordem TWAP. Fonte, intervalo e reinício definem o resultado.

**Dados necessários:** Preço, timestamps e âncora.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Média acumulada de OHLC4 por candles igualmente espaçados; reinício à 00:00UTC. |
| Níveis de referência | [] |
| Tipo de exemplo | Cálculo sobre dados reais |
| source | OHLC4 |
| reset | 00:00 UTC |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Time-weighted average price — Cálculo sobre dados reais](images/109-time-weighted-average-price.png)

**Como ler:** Não usa volume nem o fechamento futuro do dia.

**Valores do exemplo:** TWAP diárioUTC OHLC4: **60,398.6** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/109-time-weighted-average-price-exemplo.json)
- [Parâmetros exatos — JSON](calculos/109-time-weighted-average-price-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/109-time-weighted-average-price-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/109-time-weighted-average-price-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_109.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000692939-time-weighted-average-price/)

A ficha corresponde à **página 113 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-110"></a>
## 110 — Trading sessions

**Código cadastrado no CandleLab:** `UTC_SESSIONS@1`.

**Família:** Calendário e visualização · **Natureza do exemplo novo:** Recorte horário ilustrativo sobre preços reais.

### O que é e como interpretar

Destaca sessões configuradas no gráfico, podendo mostrar faixas e estatísticas do período. Ajuda a comparar atividade em diferentes horários.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Marcar janelas de Londres e Nova York permite observar sobreposição de atividade.

**Cuidados:** BTC Spot funciona 24/7; essas faixas são recortes de análise. Fuso e horário de verão precisam ser tratados.

**Dados necessários:** OHLC e calendário de sessões.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Recortes analíticos UTC07–15 e 13–21, sobrepostos sobre preços reais; não são horários oficiais de bolsas. |
| Níveis de referência | [] |
| Tipo de exemplo | Recorte horário ilustrativo sobre preços reais |
| timezone | UTC |
| sessions | [[7, 15], [13, 21]] |
| official_exchange_sessions | false |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Trading sessions — Recorte horário ilustrativo sobre preços reais](images/110-trading-sessions.png)

**Como ler:** BTC Spot negocia 24h; não simula abertura/fechamento de uma bolsa nem calendário de feriados.

**Valores do exemplo:** Exemplo geométrico, visual ou de calendário; consulte as âncoras/eventos e tabelas do JSON.

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/110-trading-sessions-exemplo.json)
- [Parâmetros exatos — JSON](calculos/110-trading-sessions-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/110-trading-sessions-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/110-trading-sessions-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_110.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000729030-trading-sessions/)

A ficha corresponde à **página 114 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-111"></a>
## 111 — Trend strength index

**Código cadastrado no CandleLab:** `TREND_STRENGTH@1`.

**Família:** Tendência · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

Calcula a correlação de Pearson entre fechamento e índice temporal das barras. Oscila entre -1 e 1 e mede regularidade direcional.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Alta quase linear tende a +1; queda regular, a -1; ausência de relação linear, a zero.

**Cuidados:** Não confundir com True Strength Index, também abreviado TSI. Não mede magnitude percentual do retorno.

**Dados necessários:** Preço.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Pearson entre fechamento e índice da barra em 20observações. |
| Níveis de referência | [-1, 0, 1] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Trend strength index — Cálculo sobre dados reais](images/111-trend-strength-index.png)

**Como ler:** Alta regular tende a+1; queda regular, a-1; não é o TSI por dupla suavização.

**Valores do exemplo:** Trend Strength Index 20: **-0.803098** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/111-trend-strength-index-exemplo.json)
- [Parâmetros exatos — JSON](calculos/111-trend-strength-index-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/111-trend-strength-index-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/111-trend-strength-index-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_111.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000730926-trend-strength-index/)

A ficha corresponde à **página 115 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-112"></a>
## 112 — Triple exponential moving average

**Código cadastrado no CandleLab:** `TEMA@1`.

**Família:** Médias · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

A TEMA combina três EMAs: 3×EMA1-3×EMA2+EMA3. Busca reduzir atraso mantendo suavização.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Após mudança de direção, pode reagir mais rápido que a EMA convencional de mesmo período.

**Cuidados:** Não é TRIX nem apenas a terceira EMA. A combinação pode amplificar oscilações ou apresentar ultrapassagens.

**Dados necessários:** Preço.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | 3 EMA1 - 3 EMA2 + EMA3; todas com período 20. |
| Níveis de referência | [] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Triple exponential moving average — Cálculo sobre dados reais](images/112-triple-exponential-moving-average.png)

**Como ler:** A combinação de médias é sobreposta ao preço e difere da variação percentual TRIX da ficha 69.

**Valores do exemplo:** TEMA20: **59,839.6** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/112-triple-exponential-moving-average-exemplo.json)
- [Parâmetros exatos — JSON](calculos/112-triple-exponential-moving-average-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/112-triple-exponential-moving-average-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/112-triple-exponential-moving-average-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_112.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000591346-triple-ema/)

A ficha corresponde à **página 116 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-113"></a>
## 113 — True strength index

**Código cadastrado no CandleLab:** `TRUE_STRENGTH@1`.

**Família:** Momentum · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

O TSI normaliza a dupla EMA da variação do preço pela dupla EMA do valor absoluto dessa variação, geralmente multiplicando por 100.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Mais variações positivas persistentes tendem a levar o TSI para cima e acima de zero.

**Cuidados:** É diferente do Trend Strength Index baseado em correlação. A dupla suavização exige histórico de aquecimento.

**Dados necessários:** Preço.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Dupla EMA25/13 de variação e variação absoluta; razão ×100; sinal 7. |
| Níveis de referência | [0] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![True strength index — Cálculo sobre dados reais](images/113-true-strength-index.png)

**Como ler:** A curva normaliza impulso pelo movimento absoluto suavizado; não calcula correlação com o tempo.

**Valores do exemplo:** True Strength Index 25/13: **-15.9858** (barra 2026-11-24T15:00:00Z)

Sinal EMA7: **-14.6966** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/113-true-strength-index-exemplo.json)
- [Parâmetros exatos — JSON](calculos/113-true-strength-index-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/113-true-strength-index-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/113-true-strength-index-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_113.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000592290-true-strength-index/)

A ficha corresponde à **página 117 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-114"></a>
## 114 — Ulcer index

**Código cadastrado no CandleLab:** `ULCER_INDEX@1`.

**Família:** Risco e drawdown · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

Calcula a raiz da média dos quadrados dos recuos percentuais em relação aos máximos de referência da janela. Enfatiza profundidade e persistência das quedas.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Recuos de 0%, -5% e -10% dão leitura quadrática de aproximadamente 6,45%, nessa janela ilustrativa.

**Cuidados:** Não é volatilidade simétrica: altas não são penalizadas como quedas. A janela define quais máximos são referência.

**Dados necessários:** Preço.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Recuos percentuais de máximos móveis 14; raiz da média de 14 recuos ao quadrado. |
| Níveis de referência | [] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Ulcer index — Cálculo sobre dados reais](images/114-ulcer-index.png)

**Como ler:** Recuos maiores e persistentes elevam o índice. É risco de queda do preço, não da curva de uma estratégia.

**Valores do exemplo:** Ulcer Index 14: **2.76052** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/114-ulcer-index-exemplo.json)
- [Parâmetros exatos — JSON](calculos/114-ulcer-index-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/114-ulcer-index-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/114-ulcer-index-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_114.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000773115-ulcer-index/)

A ficha corresponde à **página 118 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-115"></a>
## 115 — Ultimate oscillator

**Código cadastrado no CandleLab:** `ULTIMATE_OSCILLATOR@1`.

**Família:** Momentum · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

Combina pressão de compra relativa ao True Range em três janelas, tipicamente 7, 14 e 28, com pesos 4, 2 e 1. Oscila em escala 0-100.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** As três janelas positivas em conjunto podem sustentar o oscilador acima da região central.

**Cuidados:** A combinação reduz dependência de um único horizonte, sem eliminar sinais falsos. Divergências exigem confirmação.

**Dados necessários:** OHLC.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Pressão C-min(L,C anterior); True Range; três razões ponderadas 4/2/1. |
| Níveis de referência | [30, 70] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Ultimate oscillator — Cálculo sobre dados reais](images/115-ultimate-oscillator.png)

**Como ler:** A combinação de três horizontes ajuda a comparar impulso com menor dependência de uma única janela.

**Valores do exemplo:** Ultimate Oscillator 7/14/28: **51.3797** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/115-ultimate-oscillator-exemplo.json)
- [Parâmetros exatos — JSON](calculos/115-ultimate-oscillator-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/115-ultimate-oscillator-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/115-ultimate-oscillator-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_115.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000502328-ultimate-oscillator-uo/)

A ficha corresponde à **página 119 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-116"></a>
## 116 — Up/down volume

**Código cadastrado no CandleLab:** `UP_DOWN_INTRABAR@1`.

**Uso atual das fontes (08/12/2026):** O formulário permite selecionar ou carregar uma fonte auxiliar de candles reais de 1m do mesmo ativo e com a cobertura e agregação exigidas pela sessão. Consulte o [guia de fontes](../docs/fontes_auxiliares_indicadores.md).

**Família:** Volume · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

Separa volume de alta e baixa usando candles de intervalo menor dentro de cada barra principal. Permite observar a composição intrabar.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Em uma hora, intrabarras podem somar 600 de volume positivo e 400 negativo.

**Cuidados:** A classificação por direção de candle não é necessariamente agressão real. O total do candle principal não permite reconstruir a separação exata.

**Dados necessários:** OHLCV de intervalo inferior.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Soma dos volumes de 1m conforme C>O ou C<O; doji compara C com C anterior e empate é alta. |
| Níveis de referência | [] |
| Tipo de exemplo | Cálculo sobre dados reais |
| intrabar | 1m |
| equal_open_close_and_previous | up |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Up/down volume — Cálculo sobre dados reais](images/116-up-down-volume.png)

**Como ler:** Divisão por direção dos candles de 1m; não deve ser chamada de agressão real.

**Valores do exemplo:** UpVolume 1m: **544.548** (barra 2026-11-24T15:00:00Z)

DownVolume 1m (visual negativo): **-607.647** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/116-up-down-volume-exemplo.json)
- [Parâmetros exatos — JSON](calculos/116-up-down-volume-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/116-up-down-volume-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/116-up-down-volume-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_116.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000672561-up-down-volume/)

A ficha corresponde à **página 120 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-117"></a>
## 117 — Visible average price

**Cadastro no CandleLab:** visualização na web, sem ID de cálculo no catálogo da API. Implementação: [visibleAverage.ts](../../candlelab-web/src/visibleAverage.ts).

**Família:** Visualização · **Natureza do exemplo novo:** Visualização retrospectiva sobre dados reais.

### O que é e como interpretar

Calcula a média da fonte de preço apenas nas barras visíveis na tela. Mover ou ampliar o gráfico altera a amostra e recalcula a linha.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Mostrar só uma fase de alta pode elevar a média em comparação com uma janela visual mais longa.

**Cuidados:** É dependente da interface. Para backtest, substitua a área visível por uma regra temporal fixa e documentada.

**Dados necessários:** Preço e limites da área visível.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Média aritmética dos 240 fechamentos da janela gráfica fixa; cálculo retrospectivo. |
| Níveis de referência | [] |
| Tipo de exemplo | Visualização retrospectiva sobre dados reais |
| visible_bars | 240 |
| source | close |
| retrospective | true |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Visible average price — Visualização retrospectiva sobre dados reais](images/117-visible-average-price.png)

**Como ler:** Mudar a área visível muda a média; não é um indicador causal disponível na primeira barra da janela.

**Valores do exemplo:** Média de C na janela visível: **62,469.5** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/117-visible-average-price-exemplo.json)
- [Parâmetros exatos — JSON](calculos/117-visible-average-price-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/117-visible-average-price-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/117-visible-average-price-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_117.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000678766-visible-average-price/)

A ficha corresponde à **página 121 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-118"></a>
## 118 — Volatility stop

**Código cadastrado no CandleLab:** `VOLATILITY_STOP@1`.

**Família:** Saídas e risco · **Natureza do exemplo novo:** Adaptação explícita sobre dados reais.

### O que é e como interpretar

Mantém uma referência móvel de proteção baseada em ATR e no sentido vigente do movimento. Ajusta a distância à volatilidade.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** ATR maior pode afastar a proteção; continuidade de alta pode elevar a linha de acompanhamento.

**Cuidados:** As regras de continuidade diferem de outros stops com ATR. Não basta usar uma distância estática nem presumir execução no nível.

**Dados necessários:** OHLC.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | ATR20 ×2; extremo de fechamento desde a mudança de estado; referência móvel com troca de lado. |
| Níveis de referência | [] |
| Tipo de exemplo | Adaptação explícita sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Volatility stop — Adaptação explícita sobre dados reais](images/118-volatility-stop.png)

**Como ler:** O nível segue o sentido vigente; a lógica de estado o distingue de uma simples banda estática.

**Valores do exemplo:** Volatility Stop 20 ×2: **61,037.8** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/118-volatility-stop-exemplo.json)
- [Parâmetros exatos — JSON](calculos/118-volatility-stop-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/118-volatility-stop-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/118-volatility-stop-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_118.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000594676-volatility-stop/)

A ficha corresponde à **página 122 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-119"></a>
## 119 — Volume

**Código cadastrado no CandleLab:** `VOLUME@1`.

**Família:** Volume · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

Mostra a quantidade negociada em cada candle, eventualmente acompanhada de média. Em BTCUSDT, volume-base normalmente é expresso em BTC.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Uma barra com 500 BTC significa essa quantidade negociada durante o intervalo.

**Cuidados:** Cada negócio tem comprador e vendedor. Barra verde não significa que todo o volume foi de compras agressoras.

**Dados necessários:** Volume por candle.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Volume-base real Binance em BTC; SMA20; cor do histograma conformeC−O. |
| Níveis de referência | [] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Volume — Cálculo sobre dados reais](images/119-volume.png)

**Como ler:** O volume conta quantidade negociada. A cor acompanha o candle e não identifica todos os negócios como compradores ou vendedores.

**Valores do exemplo:** Volume por candle: **1,152.19** (barra 2026-11-24T15:00:00Z)

SMA20 do volume: **865.998** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/119-volume-exemplo.json)
- [Parâmetros exatos — JSON](calculos/119-volume-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/119-volume-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/119-volume-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_119.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000591617-volume/)

A ficha corresponde à **página 123 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-120"></a>
## 120 — Volume delta

**Código cadastrado no CandleLab:** `VOLUME_DELTA_INTRABAR@1`.

**Uso atual das fontes (08/12/2026):** O formulário permite selecionar ou carregar candles reais de 1m do mesmo ativo. A fonte precisa cobrir os blocos completos da agregação e os horários da sessão. Consulte o [guia de fontes](../docs/fontes_auxiliares_indicadores.md).

**Família:** Fluxo · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

Mostra o saldo de volume comprador e vendedor por barra, com máxima e mínima intrabar quando disponíveis. O TradingView pode estimar por intrabarras ou usar modo de ticks.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Compra agressora de 60 BTC e venda agressora de 40 BTC resultam em delta +20 BTC.

**Cuidados:** Saldo por agressor e estimativa por direção são métodos diferentes. Um kline final não recupera toda a trajetória intrabar do delta.

**Dados necessários:** Intrabarras, ticks ou campos taker dos klines.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Delta por polaridade dos candles reais de 1m; abertura do candle de Delta=0; H/L do caminho acumulado intrahora. |
| Níveis de referência | [0] |
| Tipo de exemplo | Cálculo sobre dados reais |
| intrabar | 1m |
| tick_based | false |
| open | 0 |
| doji_equal_previous | carry_last_sign |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Volume delta — Cálculo sobre dados reais](images/120-volume-delta.png)

**Como ler:** A barra final é o saldo; oJSON preserva abertura, máxima, mínima e fechamento do Delta estimado.

**Valores do exemplo:** Delta 1m, fechamento: **-63.0989** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/120-volume-delta-exemplo.json)
- [Parâmetros exatos — JSON](calculos/120-volume-delta-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/120-volume-delta-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/120-volume-delta-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_120.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000725057-volume-delta/)

A ficha corresponde à **página 124 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-121"></a>
## 121 — Vortex indicator

**Código cadastrado no CandleLab:** `VORTEX@1`.

**Família:** Tendência · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

Compara deslocamentos entre máxima atual e mínima anterior, e mínima atual e máxima anterior, normalizados pelo True Range. Exibe VI+ e VI-.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** VI+ cruzando acima de VI- é uma leitura de ganho relativo de direção positiva.

**Cuidados:** Pode alternar frequentemente em lateralização. Magnitude e cruzamentos dependem da janela e da volatilidade.

**Dados necessários:** OHLC.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Somas 14 dos deslocamentos H-L anterior e L-H anterior; normalização pelo True Range. |
| Níveis de referência | [1] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Vortex indicator — Cálculo sobre dados reais](images/121-vortex-indicator.png)

**Como ler:** Cruzamentos mostram predomínio relativo entre dois movimentos normalizados.

**Valores do exemplo:** VI+14: **0.837578** (barra 2026-11-24T15:00:00Z)

VI-14: **1.12762** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/121-vortex-indicator-exemplo.json)
- [Parâmetros exatos — JSON](calculos/121-vortex-indicator-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/121-vortex-indicator-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/121-vortex-indicator-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_121.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000591352-vortex-indicator/)

A ficha corresponde à **página 125 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-122"></a>
## 122 — VWAP auto-anchored

**Código para novas análises no CandleLab:** `ANCHORED_VWAP@3`.

**Compatibilidade:** `VWAP_PERIODIC@1` é alias de `ANCHORED_VWAP@3`; `days` é convertido para `period_days` e a âncora é `dataset_period`. No exemplo, `period_days=3`, `source="hlc3"`, `anchor_time_ms=0` e saída `value`. O reinício continua relativo ao primeiro candle do dataset, sem alinhamento automático ao calendário.

**Família:** Médias · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

Calcula VWAP escolhendo automaticamente a âncora por regras de período ou evento, conforme as opções do script.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** A âncora pode reiniciar em um novo período ou ser definida por um extremo recente configurado.

**Cuidados:** Quando a âncora depende de extremo móvel, ela pode mudar. Documente a regra e diferencie recálculo visual de informação disponível na época.

**Dados necessários:** OHLCV; eventos externos quando selecionados.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Reinício determinístico a cada 72barras (três dias); fonte preço típico. |
| Níveis de referência | [] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![VWAP auto-anchored — Cálculo sobre dados reais](images/122-vwap-auto-anchored.png)

**Como ler:** A opção de período ilustra a ancoragem automática. Não usa seleção por extremos móveis nem eventos externos.

**Valores do exemplo:** VWAP: âncoras automáticas por período: **61,513.2** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/122-vwap-auto-anchored-exemplo.json)
- [Parâmetros exatos — JSON](calculos/122-vwap-auto-anchored-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/122-vwap-auto-anchored-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/122-vwap-auto-anchored-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_122.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000652199-vwap-auto-anchored/)

A ficha corresponde à **página 126 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-123"></a>
## 123 — Weighted moving average

**Código cadastrado no CandleLab:** `WMA@1`.

**Família:** Médias · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

A WMA atribui pesos lineares maiores aos dados recentes e normaliza pela soma dos pesos.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Preços 100, 102 e 104, com pesos 1, 2 e 3, geram WMA≈102,67.

**Cuidados:** Não é ponderada por volume. Responde mais rápido que SMA equivalente, podendo acompanhar mais ruído.

**Dados necessários:** Preço.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Pesos lineares 1a 20; o maior peso corresponde ao fechamento mais recente. |
| Níveis de referência | [] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Weighted moving average — Cálculo sobre dados reais](images/123-weighted-moving-average.png)

**Como ler:** O peso é temporal e não depende do volume negociado.

**Valores do exemplo:** WMA20: **60,321** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/123-weighted-moving-average-exemplo.json)
- [Parâmetros exatos — JSON](calculos/123-weighted-moving-average-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/123-weighted-moving-average-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/123-weighted-moving-average-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_123.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000594680-weighted-moving-average/)

A ficha corresponde à **página 127 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-124"></a>
## 124 — Williams alligator

**Código cadastrado no CandleLab:** `WILLIAMS_ALLIGATOR@1`.

**Família:** Tendência · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

Combina três médias suavizadas e deslocadas, conhecidas como mandíbula, dentes e lábios. A separação entre elas descreve alinhamento de tendência.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Linhas separadas e ordenadas para cima sugerem uma fase direcional; entrelaçadas sugerem indefinição.

**Cuidados:** Deslocamentos são gráficos, não previsões. No backtest, respeite o momento em que cada valor foi calculado.

**Dados necessários:** OHLC; fonte de preço médio usual.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | FonteHL2; médias suavizadas 13/8/5 e deslocamentos positivos 8/5/3. |
| Níveis de referência | [] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Williams alligator — Cálculo sobre dados reais](images/124-williams-alligator.png)

**Como ler:** Separação e ordem ajudam a descrever tendência; os deslocamentos apenas reposicionam cálculos passados.

**Valores do exemplo:** Mandíbula: SMMA13, deslocada 8: **61,057.6** (barra 2026-11-24T15:00:00Z)

Dentes: SMMA8, deslocada 5: **60,611.8** (barra 2026-11-24T15:00:00Z)

Lábios: SMMA5, deslocada 3: **60,301.6** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/124-williams-alligator-exemplo.json)
- [Parâmetros exatos — JSON](calculos/124-williams-alligator-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/124-williams-alligator-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/124-williams-alligator-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_124.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000592305-williams-alligator/)

A ficha corresponde à **página 128 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-125"></a>
## 125 — Williams fractal

**Código cadastrado no CandleLab:** `WILLIAMS_FRACTAL@1`.

**Família:** Estrutura · **Natureza do exemplo novo:** Adaptação explícita sobre dados reais.

### O que é e como interpretar

Marca um extremo local, classicamente um topo ou fundo central com duas barras de cada lado. É uma forma padronizada de pivô.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Um fundo só fica confirmado quando fecham as duas barras posteriores que preservam o padrão.

**Cuidados:** O marcador aparece na barra central passada. Usá-lo antes da confirmação gera vazamento de informação futura.

**Dados necessários:** OHLC; confirmação posterior.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Pivôs 2/2; empate de extremos aceito; valores alinhados na confirmação. |
| Níveis de referência | [] |
| Tipo de exemplo | Adaptação explícita sobre dados reais |
| left | 2 |
| right | 2 |
| alignment | confirmation |
| equal_extrema_allowed | true |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Williams fractal — Adaptação explícita sobre dados reais](images/125-williams-fractal.png)

**Como ler:** A marca só existe 2 barras após o extremo; linha pontilhada identifica o atraso.

**Valores do exemplo:** Topo confirmado: **60,768.6** (barra 2026-11-24T07:00:00Z)

Fundo confirmado: **59,390.9** (barra 2026-11-24T12:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/125-williams-fractal-exemplo.json)
- [Parâmetros exatos — JSON](calculos/125-williams-fractal-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/125-williams-fractal-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/125-williams-fractal-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_125.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000591663-williams-fractal-indicator/)
- [Vídeo no YouTube — Williams fractal](https://www.youtube.com/watch?v=loIqJEZpVR4)

A ficha corresponde à **página 129 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-126"></a>
## 126 — Zigzag

**Código cadastrado no CandleLab:** `ZIGZAG_CONFIRMED@1`.

**Família:** Estrutura · **Natureza do exemplo novo:** Visualização retrospectiva sobre dados reais.

### O que é e como interpretar

Conecta pivôs alternados que atendem a critérios de desvio e profundidade, filtrando oscilações menores. Ajuda a descrever a estrutura dos movimentos.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** Um filtro de desvio percentual pode ignorar pequenas correções e conectar somente oscilações maiores.

**Cuidados:** A última perna é provisória e pode mudar. Um desenho limpo no passado não significa sinais disponíveis em tempo real.

**Dados necessários:** OHLC; pivôs e desvio configurados.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | Pivôs 3/3 alternados; reversão mínima 2%; substitui pelo extremo mais forte do mesmo lado. |
| Níveis de referência | [] |
| Tipo de exemplo | Visualização retrospectiva sobre dados reais |
| left | 3 |
| right | 3 |
| minimum_reversal_pct | 2 |
| repainting | true |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Zigzag — Visualização retrospectiva sobre dados reais](images/126-zigzag.png)

**Como ler:** Zigzag simplificado e retrospectivo: última perna pode ser revisada. Eventos de confirmação estão separados.

**Valores do exemplo:** Exemplo geométrico, visual ou de calendário; consulte as âncoras/eventos e tabelas do JSON.

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/126-zigzag-exemplo.json)
- [Parâmetros exatos — JSON](calculos/126-zigzag-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/126-zigzag-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/126-zigzag-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_126.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000591664-zigzag-indicator/)

A ficha corresponde à **página 130 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

<a id="indicador-127"></a>
## 127 — Índice de movimento direcional

**Código cadastrado no CandleLab:** `DMI@1`.

**Uso no CandleLab:** selecione `DMI@1` e mantenha as saídas `plus_di` (+DI), `minus_di` (−DI) e `adx` para reproduzir a apresentação de DMI desta ficha. A saída `atr` é auxiliar e pode ser omitida dessa apresentação. A ficha [016 — Average directional index](#indicador-016) usa somente `adx` do mesmo código. Com os mesmos candles, parâmetros e inicialização, a série ADX é a mesma nas duas apresentações.

**Família:** Tendência · **Natureza do exemplo novo:** Cálculo sobre dados reais.

### O que é e como interpretar

O DMI apresenta +DI, -DI e normalmente ADX. As linhas direcionais derivam dos movimentos de máximas e mínimas normalizados pelo True Range.

**Exemplo aritmético do texto original (didático; não é uma cotação histórica):** +DI acima de -DI com ADX crescente descreve predomínio positivo e tendência ganhando intensidade.

**Cuidados:** Cruzamentos com ADX baixo podem ser ruído. DMI informa direção relativa; ADX informa intensidade.

**Dados necessários:** OHLC.

### Parâmetros usados no exemplo histórico

| Parâmetro | Valor usado |
|---|---|
| Configuração utilizada | DMI14; ATR e suavizações de Wilder; ADX14. |
| Níveis de referência | [20] |
| Tipo de exemplo | Cálculo sobre dados reais |

Os parâmetros gerais, incluindo período de cálculo e janela gráfica, estão em [parâmetros comuns](calculos/parametros_comuns.json). Barras de aquecimento permanecem nos anexos. A comparação numérica com oTradingView depende da versão, da inicialização e das opções efetivamente usadas.

### Exemplo gráfico

![Índice de movimento direcional — Cálculo sobre dados reais](images/127-indice-de-movimento-direcional.png)

**Como ler:** Compare +DI/-DI para direção e ADX para intensidade. Cruzamento com intensidade baixa pode ser ruído.

**Valores do exemplo:** +DI14: **17.1207** (barra 2026-11-24T15:00:00Z)

-DI14: **27.6629** (barra 2026-11-24T15:00:00Z)

ADX14: **19.8801** (barra 2026-11-24T15:00:00Z)

Não são operações executadas ou uma demonstração de lucro. Condições, cruzamentos e confirmações são eventos de cálculo. Os casos retrospectivos e de dados ausentes estão identificados.

### Arquivos do indicador

- [Valores e metadados da janela gráfica — JSON](data/127-indice-de-movimento-direcional-exemplo.json)
- [Parâmetros exatos — JSON](calculos/127-indice-de-movimento-direcional-parametros.json)
- [Cálculos completos, séries, eventos e âncoras — JSON compactado](calculos/127-indice-de-movimento-direcional-completo.json.gz)
- [Séries numéricas completas — CSV compactado](calculos/127-indice-de-movimento-direcional-series.csv.gz)
- [Candles reais da janela comum — JSON Binance 12 campos](data/BTCUSDT-1h-janela-recente-klines.json)
- [Gráfico original extraído do PDF, com dados simulados](images/originais_pdf/indicador_127.png)
- [Documentação oficial](https://www.tradingview.com/support/solutions/43000502250-directional-movement-dmi/)

A ficha corresponde à **página 131 do PDF original**. O gráfico original é preservado para conferência da conversão; não deve ser confundido com a nova figura histórica.

[Voltar ao índice](#indice)

## Fontes gerais

- [Dados complementares da revisão](fontes/origem_revisao.json)
- [Astronomy Engine — efemérides](https://github.com/cosinekitty/astronomy)
- [BinancePublicData](https://github.com/binance/binance-public-data)
- [Catálogo oficial de indicadores](https://www.tradingview.com/support/folders/43000587405-built-in-indicators/)

Os artigos específicos estão vinculados nas 127 fichas. A classificação e as adaptações desta edição são independentes do TradingView.
