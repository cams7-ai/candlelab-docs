# Relatório das 23 estratégias do TradingView — BTC/USDT com candles reais

Edição histórica para César Antônio de Magalhães · 24 de novembro de 2026.

Conversão ampliada do `relatorio_23_estrategias_tradingview.pdf`, organizada conforme o tutorial `tutorial_estrategias_cripto_candles.md`. O PDF original usava preços simulados. **Esta edição recalcula os indicadores e as operações sobre dados históricos reais da Binance**; os gráficos novos não são capturas do TradingView. O [PDF original](fontes/relatorio_23_estrategias_tradingview.pdf) é preservado como referência, com seus cenários fictícios claramente separados desta edição.

## Leitura e alcance

Os candles são reais; **as execuções e os custos são simulados**. Cada exemplo positivo é selecionado após analisar os resultados, não uma previsão. O relatório não é um ranking de estratégias. Os cálculos completos, as operações perdedoras e os parâmetros permanecem nos anexos, evitando sobrecarregar o texto principal.

Foram carregados **81.149 candles**, de **2017-08-17T04:00:00Z** até **2026-11-24T15:59:59.999000Z**, com 111 arquivos mensais conferidos por SHA-256 e complemento da API. Somente candles fechados foram usados. A coleta terminou em **2026-11-24T16:25:04.366473+00:00**. Há **29 lacunas** registradas; não foram criados candles para preenchê-las. Confira os períodos exatos e a origem em [origem dos dados](data/origem_dados.json).

**Exemplos atualizados em 11/12/2026:** cada ficha foi recalculada exclusivamente com o respectivo arquivo `data/*-klines-warmup-240.json`, em uma sessão independente de **10.000 USDT**, sem BTC inicial. A revisão atual da ficha 23 usa **1.000 USDT**, conforme o processamento indicado. Os indicadores são inicializados no primeiro candle do arquivo; os **240 primeiros candles são reservados ao aquecimento**, sem execuções. A negociação começa no candle de índice local 240 (índices começam em zero). Os parâmetros, custos e regras do motor local foram mantidos. **Exceções — fichas 01 e 06 revisadas em 13/12/2026:** os exemplos Bar up/down e Greedy usam os dados, parâmetros e políticas das sessões indicadas nas fichas, reproduzidos com `CANDLELAB_ENGINE@4` e `REPORT_MARKET_RISK@1`. Consulte os scripts de reprodução de [Bar up/down](scripts/atualizar_bar_up_down_sessao.py) e [Greedy](scripts/atualizar_greedy_sessao.py). **Fichas 02, 03, 04 e 10 revisadas em 13/12/2026:** Bollinger, Bollinger directed, Channel breakout e Momentum usam `CANDLELAB_ENGINE@3` e `NEXT_BAR_STOP_ALL_IN_KEEP_OPEN@1`, com todo o caixa disponível e slippage zero, conforme as sessões indicadas. Consulte os scripts [Bollinger](scripts/atualizar_bollinger_sessao.py), [Bollinger directed](scripts/atualizar_bollinger_directed_sessao.py), [Channel breakout](scripts/atualizar_channel_breakout_sessao.py) e [Momentum](scripts/atualizar_momentum_sessao.py). A ficha 03 usa o backtest indicado como referência principal; a análise de indicadores da mesma sessão é uma conferência complementar. **Ficha 05 revisada em 13/12/2026:** Consecutive up/down usa `CANDLELAB_ENGINE@1` e `NEXT_OPEN_ALL_IN_KEEP_OPEN@1`, com todo o caixa disponível, slippage zero e posição aberta marcada ao último fechamento. Consulte o [script de reprodução](scripts/atualizar_consecutive_sessao.py). **Ficha 07 revisada em 13/12/2026:** Inside bar usa `CANDLELAB_ENGINE@1` e `NEXT_OPEN_ALL_IN_KEEP_OPEN@1`, com todo o caixa disponível, slippage zero e marcações do padrão derivadas do OHLC. Consulte o [script Inside bar](scripts/atualizar_inside_bar_sessao.py). **Ficha 08 revisada em 13/12/2026:** Keltner usa multiplicador 0,5, os parâmetros dos processamentos indicados e execução `NEXT_OPEN_ALL_IN_KEEP_OPEN@1`. Consulte o [script Keltner](scripts/atualizar_keltner_sessao.py). **Ficha 09 revisada em 13/12/2026:** MACD usa períodos 12/26/9, inicialização `first_close` e execução `NEXT_OPEN_ALL_IN_KEEP_OPEN@1`, com todo o caixa disponível e slippage zero. A segunda compra permanece aberta, marcada ao último fechamento. Consulte o [script MACD](scripts/atualizar_macd_sessao.py). **Ficha 10 revisada em 13/12/2026:** Momentum usa período 24 e tick de 0,01 USDT, conforme os dois processamentos indicados na ficha. **Ficha 11 revisada em 14/12/2026:** Moving average crossover usa SMA9 e três barras de confirmação, com `CANDLELAB_ENGINE@1`, `NEXT_OPEN_ALL_IN_KEEP_OPEN@1`, todo o caixa disponível e slippage zero. A terceira compra permanece aberta. Consulte o [script Moving average](scripts/atualizar_moving_average_sessao.py). **Ficha 12 revisada em 14/12/2026:** Outside bar usa `CANDLELAB_ENGINE@1` e `NEXT_OPEN_ALL_IN_KEEP_OPEN@1`, com todo o caixa disponível, slippage zero e padrão estrito derivado do OHLC. Consulte o [script Outside bar](scripts/atualizar_outside_bar_sessao.py). **Ficha 13 revisada em 14/12/2026:** Parabolic SAR usa aceleração inicial 0,02, incremento 0,02 e máximo 0,20, com `CANDLELAB_ENGINE@1`, `NEXT_OPEN_ALL_IN_KEEP_OPEN@1`, todo o caixa disponível e slippage zero. Consulte o [script Parabolic SAR](scripts/atualizar_parabolic_sar_sessao.py). **Ficha 14 revisada em 14/12/2026:** Pivot extension usa quatro barras à esquerda e sete à direita, com `CANDLELAB_ENGINE@1`, `NEXT_OPEN_ALL_IN_KEEP_OPEN@1`, todo o caixa disponível e slippage zero. Consulte o [script Pivot extension](scripts/atualizar_pivot_extension_sessao.py). **Ficha 15 revisada em 14/12/2026:** Pivot reversal usa pivôs 4/2 e tick de 0,01 USDT, com `CANDLELAB_ENGINE@3`, `NEXT_BAR_STOP_ALL_IN_KEEP_OPEN@1`, todo o caixa disponível e slippage zero. A segunda compra permanece aberta. Consulte o [script Pivot reversal](scripts/atualizar_pivot_reversal_sessao.py). **Ficha 16 revisada em 14/12/2026:** Price channel usa `TV_CHANNEL_BREAKOUT@1`, Donchian20 e tick zero, com `CANDLELAB_ENGINE@3`, `NEXT_BAR_STOP_ALL_IN_KEEP_OPEN@1`, todo o caixa disponível e slippage zero. Consulte o [script Price channel](scripts/atualizar_price_channel_sessao.py). **Ficha 17 revisada em 14/12/2026:** ADX breakout usa DMI14, limite ADX 25 e caixa HH20/LL20 após 20 barras de consolidação, com `CANDLELAB_ENGINE@1`, `NEXT_OPEN_ALL_IN_KEEP_OPEN@1`, todo o caixa disponível e slippage zero. Consulte o [script ADX breakout](scripts/atualizar_adx_breakout_sessao.py). **Ficha 18 revisada em 14/12/2026:** RSI usa período 14 de Wilder e níveis 30/70, com `CANDLELAB_ENGINE@1`, `NEXT_OPEN_ALL_IN_KEEP_OPEN@1`, todo o caixa disponível e slippage zero. Consulte o [script RSI](scripts/atualizar_rsi_sessao.py). **Ficha 19 revisada em 14/12/2026:** Stochastic slow usa período 14, suavizações 3/3 e níveis 20/80, com `CANDLELAB_ENGINE@1`, `NEXT_OPEN_ALL_IN_KEEP_OPEN@1`, todo o caixa disponível e slippage zero. Consulte o [script Stochastic slow](scripts/atualizar_stochastic_slow_sessao.py). **Ficha 20 revisada em 14/12/2026:** Supertrend usa ATR10 de Wilder e multiplicador 3, com `CANDLELAB_ENGINE@1`, `NEXT_OPEN_ALL_IN_KEEP_OPEN@1`, todo o caixa disponível e slippage zero. Consulte o [script Supertrend](scripts/atualizar_supertrend_sessao.py). **Ficha 21 revisada em 14/12/2026:** Technical ratings usa a versão @2, grupo `all` e `confirmed_cloud`, com `CANDLELAB_ENGINE@4` e `REPORT_MARKET_RISK@1`, alocação de 95%, slippage de 0,05% por lado e proteção ATR14. Consulte o [script Technical ratings](scripts/atualizar_technical_ratings_sessao.py). **Ficha 22 revisada em 15/12/2026:** Two moving averages crossover usa SMA9 e SMA18, com `CANDLELAB_ENGINE@1`, `NEXT_OPEN_ALL_IN_KEEP_OPEN@1`, todo o caixa disponível e slippage zero. Consulte o [script Two moving averages](scripts/atualizar_two_ma_sessao.py).

O cálculo avança do passado para o futuro e seleciona a **última saída natural lucrativa dentro da própria janela**, quando existente. Não há busca por outra janela nem alteração dos limites dos arquivos para obter lucro. Encerramentos no fim da amostra são contábeis, entram no patrimônio final e não contam como vencedores. Cada gráfico mostra todos os candles do arquivo e destaca o aquecimento. O resultado da operação selecionada e o retorno total da sessão são apresentados separadamente; não se somam retornos de sessões independentes como se fossem uma carteira única.

O **teste contínuo do histórico completo** e a **busca trimestral da edição de 24/11/2026** permanecem nos anexos históricos. O teste contínuo preserva as perdas acumuladas desde 2017, sem reposição de caixa; seus resultados continuam apresentados separadamente em cada ficha. As operações e séries dos exemplos atuais usam apenas sua janela de importação e podem diferir das sessões trimestrais anteriores, inclusive pelo caixa disponível e pela inicialização dos indicadores. Consulte o [resumo dos exemplos recalculados](calculos/resumo_exemplos_warmup_240.json) e o [script de reprodução](scripts/atualizar_exemplos_warmup.py).

**Ficha 23 revisada em 15/12/2026:** Volatility expansion-close usa SMA(TR,5), multiplicador 0,75 e capital inicial de 1.000 USDT, com `CANDLELAB_ENGINE@3`, `NEXT_BAR_STOP_ALL_IN_KEEP_OPEN@1`, todo o caixa disponível e slippage zero. A média do True Range coincide com a análise `TRUE_RANGE_MEAN@1`. Consulte o [script Volatility expansion-close](scripts/atualizar_volatility_expansion_sessao.py).

## Parâmetros comuns

| Parâmetro | Valor utilizado |
|---|---|
| Mercado / par / intervalo | Binance Spot / BTCUSDT / 1h |
| Capital independente por estratégia | 10.000 USDT; exemplo 23 atual: 1.000 USDT |
| Alocação normal | 95% do caixa disponível por entrada; nos exemplos 02, 03, 04, 05, 07, 08, 09, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 22 e 23 atuais: todo o caixa disponível, incluindo a taxa de compra |
| Alocação Greedy | Até 10% do caixa inicial por adição, limitada ao caixa disponível |
| Taxa assumida | 0,10% na compra e 0,10% na venda, em USDT |
| Spread e slippage adversos combinados | 0,05% sobre cada preço de referência, por lado; nos exemplos 02, 03, 04, 05, 07, 08, 09, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 22 e 23 atuais: zero |
| Tick / passo de quantidade assumidos | 0,01 USDT / 0,00001 BTC; nos exemplos 01 a 23 atuais: passo de 0,000001 BTC; no 06: tick de 1 USDT |
| Mínimo de operação assumido | 5 USDT; não aplicado pelos motores dos exemplos 02, 03, 04, 05, 07, 08, 09, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 22 e 23 atuais |
| Aquecimento | 240 candles de cada trecho sem lacunas; sem execuções nesse trecho |
| Direção / alavancagem | Somente comprado / nenhuma |
| Otimização de parâmetros | Nenhuma; parâmetros fixos antes da busca |
| Fechamento forçado final | Apenas contabilidade; não participa da escolha do exemplo lucrativo. Exemplos 01 a 23: `keep_open`, sem liquidação forçada |

Taxas, spread, slippage e filtros são **hipóteses explícitas**, não uma reconstrução dos custos da sua conta ou dos filtros históricos da Binance. Não foram usados livro de ofertas, fila, latência ou impostos. USDT não é convertido para reais. Veja os [parâmetros em JSON](calculos/parametros_comuns.json).

## Regras de execução

Sinais confirmados no fechamento enviam ordens para a abertura seguinte. Stops só podem atuar após a criação do nível; gaps atravessando um stop são preenchidos no preço de abertura mais desfavorável, acrescido do custo de execução. Não há compra e venda por reversão na mesma barra. As séries de máximas/mínimas conhecidas até o fechamento anterior orientam os gatilhos de rompimento.

Se stop e alvo de uma posição existente forem alcançados no mesmo candle, vence o stop. Se dois gatilhos opostos forem alcançados quando o robô está sem posição, a compra é ignorada; se já estiver comprado, só a saída é considerada. Um stop novo pode ser aplicado adversamente no candle de entrada; seu alvo favorável só vale a partir da próxima barra. Essa convenção é conservadora, mas não revela a trajetória real intrabar. A gestão trailing só é atualizada para a barra posterior. Não existe certeza de preenchimento baseada apenas em OHLCV.

Os horários das operações identificam o candle; apenas operações a mercado na abertura e a liquidação predeterminada no fechamento têm ponto de referência temporal definido. Uma lacuna cancela a continuidade: a posição é liquidada no primeiro preço disponível depois dela e 240 novas barras são exigidas antes de negociar. Indicadores são reinicializados em cada trecho contínuo.

## Como usar os arquivos

Abra este Markdown mantendo a pasta `images` ao lado. Para importar os exemplos atuais no CandleLab, use os arquivos **`data/NN-…-klines-warmup-240.json`** e configure **240 barras de aquecimento**. São arrays puros no formato de 12 campos de `/api/v3/klines`, com timestamps em **milissegundos**. Os arquivos `data/NN-…-klines.json` preservam os recortes da edição histórica sem as 240 barras adicionais. Os arquivos públicos Spot de 2025 em diante usam microssegundos; a conversão está registrada e os arquivos ZIP originais estão preservados.

Cada ficha informa o intervalo de aquecimento, o período de negociação e o intervalo completo do arquivo utilizado no recálculo. Todos esses limites são **horários de abertura dos candles em UTC**, inclusive o último candle; o fechamento ocorre ao final da respectiva hora. Os JSONs `data/NN-…-warmup-240-exemplo.json` contêm as séries desenhadas e índices locais alinhados ao arquivo de entrada; os cálculos completos da sessão estão em `calculos/NN-…-warmup-240-completo.json.gz`. Consulte também a [relação dos arquivos com aquecimento](candles_com_aquecimento_240.md).

Os arquivos `.json.gz` e `.csv.gz` são anexos completos compactados com gzip. O script [descompactar anexos](scripts/descompactar_anexos.py) cria versões legíveis sem sobrescrever os compactados. [Metodologia e fórmulas](metodologia_calculos.md) explica a organização e a reprodução.

Para análise por IA, use o JSON e os dados numéricos correspondentes; o link para uma imagem não significa que o modelo tenha lido seus pixels. Preços dos candles e preços simulados de execução são campos diferentes.

## Códigos das estratégias cadastradas no CandleLab

**Cadastro conferido em 02/12/2026**, no código local da aplicação 0.4.0. O cadastro se refere aos contratos da aplicação; os exemplos foram recalculados em 11/12/2026 conforme a seção de alcance. O teste contínuo e os anexos trimestrais preservam os resultados históricos da edição de 24/11/2026.

O índice e o início de cada ficha informam o identificador versionado do executor cadastrado, como `TV_MACD@1`. Esse é o valor de `id` retornado por `GET /api/v1/strategies`, usado como `strategy_id` na aplicação. O número da ficha (`01` a `23`) identifica sua posição no relatório; o sufixo `@1` ou `@2` identifica a versão do contrato da estratégia, não o período dos indicadores nem a versão da aplicação.

A conferência atualizada em **09/12/2026** cruzou o [mapa de cobertura](../docs/cobertura_v0.4.0.json) com o código local: as 23 fichas apontam para **21 executores canônicos distintos**, com Technical Ratings @1 resolvido por alias histórico. O catálogo inteiro contém **56 estratégias/componentes canônicos e oito aliases**. Os 24 contratos históricos associados às fichas continuam aceitos; os demais registros atendem outros recursos da aplicação. A conferência não consulta uma implantação remota.

A ficha **21 — Technical Ratings** possui um registro canônico e um alias histórico: `TV_TECHNICAL_RATINGS@1` usa as 15 médias da edição local; `TV_TECHNICAL_RATINGS@2` reúne 15 médias e 11 osciladores, com seleção de grupo. As versões têm contratos próprios; seus resultados não devem ser tratados como intercambiáveis.

Os códigos de estratégia identificam executores de negociação. Os [códigos dos indicadores](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indice), como `MACD@3`, identificam cálculos utilizados por esses executores. Ao reproduzir um exemplo, confira também os parâmetros, aquecimento, custos e regras de execução: selecionar o código por si só não garante os mesmos resultados. Consulte a [entrega consolidada](../docs/entrega_consolidada_v0.4.0.md) e o [fechamento 0.4.0](../docs/fechamento_pendencias_v0.4.0.md) para os contratos e limites implementados.

**Compatibilidade atualizada em 09/12/2026:** os contratos antigos das estratégias permanecem aceitos; os dois nomes equivalentes foram retirados do catálogo e convertidos em aliases. Seus componentes reutilizam os registros canônicos ou aliases necessários à reprodução histórica. A API contém 126 registros canônicos e 16 aliases fora do catálogo; consulte a [tabela de compatibilidade](../docs/refatoracao_v0.4.0.md#indicadores-unificados-e-compatibilidade). Veja também a [unificação das estratégias](../docs/refatoracao_v0.4.0.md#estratégias-unificadas-e-compatibilidade). Essa conferência de compatibilidade não recalculou operações; os exemplos atuais foram recalculados separadamente em 11/12/2026 com as janelas de aquecimento e as mesmas regras do motor local.

<a id="indice"></a>
## Índice dos exemplos

Os valores abaixo pertencem exclusivamente às operações selecionadas nas janelas com aquecimento, após custos. O retorno total de cada sessão está na respectiva ficha. “Não encontrado” indica ausência de saída natural lucrativa naquele arquivo. Os exemplos 01 a 22 partem de 10.000 USDT; o exemplo 23 parte de 1.000 USDT.

| Nº | Estratégia | Código cadastrado no CandleLab | Candle da saída mais recente (UTC) | Lucro líquido do exemplo (USDT) |
|---|---|---|---|---|
| 01 | [Bar up/down strategy](#estrategia-01) | `TV_BAR_UP_DOWN@1` | 2026-11-22 13:00 | +137.5878 |
| 02 | [Bollinger Bands strategy](#estrategia-02) | `TV_BOLLINGER_STOP@1` | 2026-11-04 18:00 | +492.9539 |
| 03 | [Bollinger Bands strategy directed — complemento da 02](#estrategia-03) | `TV_BOLLINGER_STOP@1` (ver configuração na ficha) | 2026-11-04 18:00 | +492.9539 |
| 04 | [Channel breakout strategy](#estrategia-04) | `TV_CHANNEL_BREAKOUT@1` | 2026-11-23 02:00 | +168.5223 |
| 05 | [Consecutive up/down strategy](#estrategia-05) | `TV_CONSECUTIVE_UP_DOWN@1` | 2026-11-23 12:00 | +31.2129 |
| 06 | [Greedy strategy](#estrategia-06) | `TV_GREEDY@1` | 2025-11-10 01:00 | +363.9434 |
| 07 | [Inside bar strategy](#estrategia-07) | `TV_INSIDE_BAR@1` | 2026-11-22 11:00 | +441.8968 |
| 08 | [Keltner channels strategy](#estrategia-08) | `TV_KELTNER@1` | 2026-10-22 02:00 | +131.1937 |
| 09 | [MACD strategy](#estrategia-09) | `TV_MACD@1` | 2026-11-22 04:00 | +248.3981 |
| 10 | [Momentum strategy](#estrategia-10) | `TV_MOMENTUM_STOP@1` | 2026-11-24 00:00 | +237.5497 |
| 11 | [Moving average crossover](#estrategia-11) | `TV_MA_CONFIRMATION@1` | 2026-11-22 03:00 | +272.3237 |
| 12 | [Outside bar strategy](#estrategia-12) | `TV_OUTSIDE_BAR@1` | 2026-11-23 12:00 | +63.4340 |
| 13 | [Parabolic SAR strategy](#estrategia-13) | `TV_PARABOLIC_SAR@1` | 2026-11-23 18:00 | +70.0170 |
| 14 | [Pivot extension strategy](#estrategia-14) | `TV_PIVOT_EXTENSION@1` | 2026-11-23 11:00 | +71.1755 |
| 15 | [Pivot reversal strategy](#estrategia-15) | `TV_PIVOT_REVERSAL@1` | 2026-11-22 02:00 | +203.8568 |
| 16 | [Price channel strategy](#estrategia-16) | `TV_CHANNEL_BREAKOUT@1` (ver configuração na ficha) | 2026-11-24 02:00 | +177.5578 |
| 17 | [Rob Booker — ADX breakout](#estrategia-17) | `TV_ADX_BREAKOUT@1` | 2026-09-27 23:00 | +858.5236 |
| 18 | [RSI strategy](#estrategia-18) | `TV_RSI@1` | 2026-09-30 14:00 | +181.8486 |
| 19 | [Stochastic slow strategy](#estrategia-19) | `TV_STOCHASTIC_SLOW@1` | 2026-11-22 13:00 | +263.7604 |
| 20 | [Supertrend strategy](#estrategia-20) | `TV_SUPERTREND@1` | 2026-11-24 02:00 | +357.2992 |
| 21 | [Technical ratings strategy](#estrategia-21) | `TV_TECHNICAL_RATINGS@2` (exemplo com grupo MAs: alias `TV_TECHNICAL_RATINGS@1`) | 2026-11-23 15:00 | +222.1727 |
| 22 | [Two moving averages crossover](#estrategia-22) | `TV_TWO_MA_CROSS@1` | 2026-11-24 00:00 | +67.2837 |
| 23 | [Volatility expansion-close strategy](#estrategia-23) | `TV_VOLATILITY_EXPANSION@1` | 2026-11-23 14:00 | +23.3789 |

<a id="estrategia-01"></a>
## 01 — Bar up/down strategy

**Código cadastrado no CandleLab:** `TV_BAR_UP_DOWN@1`.

**Categoria:** Direção do candle e abertura · **Dados:** BTC/USDT Spot, 1h, Binance real.

### Ideia e regras de referência

Combina a cor do candle com a posição da abertura diante do fechamento anterior. Não é apenas comprar qualquer candle verde.

- **Compra:** C>O e O>C anterior: solicita compra.
- **Short na referência:** C<O e O<C anterior: solicita venda a descoberto.
- **Saída e gestão na referência:** Sinal oposto pode inverter a posição. O script também configura limite de perda intradiária; o exemplo documental usa 1%.

Na simulação Spot deste pacote, short significa **vender o BTC já comprado e aguardar**. Não há empréstimo nem posição vendida. A documentação de referência acima pode descrever inversões long/short que esta adaptação não executa.

### Parâmetros usados

| Parâmetro | Valor utilizado |
|---|---|
| warmup_bars | `240` |
| slippage_bps | `5` |
| min_notional | `5` |
| end_policy | `keep_open` |
| allocation_pct | `95` |
| daily_loss_pct | `1` |
| Taxa por lado | `0.001` |
| Fuso do limite diário | `UTC` |
| Passo de quantidade (BTC; política do motor) | `0.000001` |

**Cálculo do exemplo:** C>O e O>C anterior; venda no caso simétrico.

**Execução e adaptações:** ordens a mercado na abertura posterior ao sinal. Alocação de 95% do caixa disponível; limite intradiário de 1% do pico diário UTC, verificado nos fechamentos e liquidado na abertura seguinte, com bloqueio de novas compras pelo restante do dia. Taxa de 0,10% e slippage adverso de 0,05% por lado; passo de quantidade de 0,000001 BTC. Política final `keep_open`; não houve posição aberta no fim desta janela.

### Exemplo gráfico com dados reais

**Intervalos do exemplo — BTC/USDT, candles de 1h (UTC):**

| Trecho | Início (UTC) | Fim (UTC) | Candles |
|---|---|---|---:|
| Aquecimento | 2026-11-11 13:00 | 2026-11-21 12:00 | 240 |
| Período de negociação | 2026-11-21 13:00 | 2026-11-23 09:00 | 45 |
| Intervalo completo, incluindo aquecimento | 2026-11-11 13:00 | 2026-11-23 09:00 | 285 |

Intervalos, parâmetros e execuções reproduzidos em **13/12/2026** conforme o [processamento da sessão Bar up/down](http://localhost:5173/#/sessions/304cc42452d74faabd4b544794f068e2?run=0fad8a3446ef402181e08ae209e1de04) (`0fad8a3446ef402181e08ae209e1de04`). O resumo e os 26 eventos do recálculo coincidem com o [snapshot da sessão](fontes/01-bar-up-down-sessao.json). Os 285 candles e seus intervalos coincidem com o arquivo já publicado; o recálculo usa o motor e o passo de quantidade da sessão.

[Importar candles do exemplo com 240 barras de aquecimento — JSON Binance](data/01-bar-up-down-strategy-klines-warmup-240.json).

![Bar up/down strategy — candles reais BTC/USDT 1h e execução simulada](images/01-bar-up-down-strategy-warmup-240.png)

**Exemplo lucrativo recalculado na janela com aquecimento:** compra no candle de **2026-11-22T09:00:00Z**, por **59829.94 USDT/BTC**; venda no candle de **2026-11-22T13:00:00Z**, por **60821.86 USDT/BTC**. Resultado líquido: **+137.5878 USDT (+1.45% sobre o custo da posição)**. Motivo da saída: `SIGNAL_EXIT`. É a última saída natural lucrativa deste arquivo. Os timestamps identificam os candles; horários intrabar não são inferidos. O percentual é da operação, não do capital inicial.

**Resultado da sessão deste arquivo:** 3 operações encerradas naturalmente, das quais 1 com lucro e 2 com perda. Patrimônio final: **10011.2063 USDT**; retorno líquido da sessão: **+0.11%**; drawdown máximo por fechamentos: **-1.36%**. Liquidação contábil no fim da amostra: **não**. Ocorrências de ambiguidade: **0**. O patrimônio e o retorno incluem eventuais liquidações contábeis.

### Resultado do teste contínuo do histórico completo

O teste contínuo (sem reposição de caixa, distinto da sessão do exemplo com aquecimento) teve **2533 operações encerradas naturalmente**, sendo **597 lucrativas** e **1936 com perda**. Retorno líquido da carteira no período completo, incluindo liquidações contábeis: **-99.95%**; drawdown máximo por fechamentos: **-99.95%**. Os valores não são comparáveis a um teste com empréstimo/short. Houve **0 ocorrências registradas de ambiguidade**. Uma operação selecionada positiva pode coexistir com retorno total negativo.

**Limitação do método:** Pequenas diferenças de abertura podem ser raras em séries contínuas. O limite diário não garante execução sem slippage. O teste contínuo acima preserva o motor histórico e o passo de quantidade de 0,00001 BTC; não foi recalculado com a política da sessão atual.

### Arquivos para conferir

- [Candles do exemplo com 240 barras de aquecimento — JSON Binance de 12 campos](data/01-bar-up-down-strategy-klines-warmup-240.json)
- [Exemplo recalculado e séries desenhadas — JSON](data/01-bar-up-down-strategy-warmup-240-exemplo.json)
- [Cálculos completos da sessão com aquecimento — JSON compactado](calculos/01-bar-up-down-strategy-warmup-240-completo.json.gz)
- [Parâmetros e política do exemplo atual — JSON](calculos/01-bar-up-down-strategy-warmup-240-parametros.json)
- [Parâmetros do teste contínuo histórico — JSON](calculos/01-bar-up-down-strategy-parametros.json)
- [Busca trimestral da edição histórica — JSON](calculos/01-bar-up-down-strategy-busca.json)
- [Cálculos da sessão trimestral histórica](calculos/busca-trimestral/01-bar-up-down-strategy/2026Q4-completo.json.gz)
- [Teste contínuo histórico: cálculos, sinais, ordens, operações e patrimônio — JSON compactado](calculos/01-bar-up-down-strategy-completo.json.gz)
- [Operações do teste contínuo histórico — CSV](calculos/01-bar-up-down-strategy-operacoes.csv)
- [Patrimônio do teste contínuo histórico por candle — CSV compactado](calculos/01-bar-up-down-strategy-patrimonio.csv.gz)
- [Fonte oficial da estratégia](https://www.tradingview.com/support/solutions/43000599823-barupdn-strategy/)

[Voltar ao índice](#indice)

<a id="estrategia-02"></a>
## 02 — Bollinger Bands strategy

**Código cadastrado no CandleLab:** `TV_BOLLINGER_STOP@1`.

**Categoria:** Retorno à faixa de Bollinger · **Dados:** BTC/USDT Spot, 1h, Binance real.

**Conteúdo comum às fichas 02 e 03:** esta ficha reúne regras, parâmetros, intervalos, resultados, gráfico e cálculos do exemplo atual de Bollinger. A [ficha 03](#estrategia-03) apresenta as diferenças de direção na referência e a compatibilidade do contrato, além dos processamentos e anexos próprios. A equivalência foi conferida nos dados, parâmetros, políticas de execução e resultados das duas sessões.

### Ideia e regras de referência

Procura recuperação após um excesso em relação às bandas. A média central e a dispersão definem a faixa de referência.

- **Compra:** No exemplo, o fechamento cruza de baixo para cima a banda inferior.
- **Short na referência:** No exemplo, o fechamento cruza de cima para baixo a banda superior.
- **Saída e gestão na referência:** O sinal oposto é usado como referência de reversão. Não se presume saída automática na média central.

Na simulação Spot deste pacote, short significa **vender o BTC já comprado e aguardar**. Não há empréstimo nem posição vendida. A documentação de referência acima pode descrever inversões long/short que esta adaptação não executa.

### Parâmetros usados

| Parâmetro | Valor utilizado |
|---|---|
| warmup_bars | `240` |
| period | `20` |
| deviations | `2` |
| Desvio padrão | Populacional (`ddof=0`) |
| Alocação | Todo o caixa disponível, incluindo a taxa de compra |
| Taxa por lado | `0.001` |
| Slippage por lado | `0` |
| Política final | `keep_open` |
| Passo de quantidade (BTC; política do motor) | `0.000001` |

**Cálculo do exemplo:** SMA20 ± 2 desvios populacionais; retorno pela banda inferior/superior.

**Execução e adaptações:** ordens stop nas bandas calculadas no fechamento do sinal, válidas somente no candle seguinte. Na compra, executa ao maior valor entre abertura e gatilho; na venda, ao menor valor entre abertura e gatilho, se o stop for alcançado. Usa todo o caixa disponível, reservando a taxa de compra; taxa de 0,10% por lado, slippage zero e passo de quantidade de 0,000001 BTC. Política final `keep_open`; sem posição aberta no fim da janela.

### Exemplo gráfico com dados reais

**Intervalos do exemplo — BTC/USDT, candles de 1h (UTC):**

| Trecho | Início (UTC) | Fim (UTC) | Candles |
|---|---|---|---:|
| Aquecimento | 2026-10-24 08:00 | 2026-11-03 07:00 | 240 |
| Período de negociação | 2026-11-03 08:00 | 2026-11-05 14:00 | 55 |
| Intervalo completo, incluindo aquecimento | 2026-10-24 08:00 | 2026-11-05 14:00 | 295 |

Intervalos, parâmetros e execuções reproduzidos em **13/12/2026** conforme o [processamento da sessão Bollinger](http://localhost:5173/#/sessions/39cb616fb49e4c35b960182b62343333?run=08ce398bde5d45c29415a77d82b2c31f) (`08ce398bde5d45c29415a77d82b2c31f`). O resumo e os 4 eventos do recálculo coincidem com o [snapshot da sessão](fontes/02-bollinger-bands-sessao.json). Os 295 candles e seus intervalos coincidem com o arquivo já publicado; o recálculo usa as ordens stop, a alocação e os custos da sessão.

[Importar candles do exemplo com 240 barras de aquecimento — JSON Binance](data/02-bollinger-bands-strategy-klines-warmup-240.json).

![Bollinger Bands strategy — candles reais BTC/USDT 1h e execução simulada](images/02-bollinger-bands-strategy-warmup-240.png)

**Exemplo lucrativo recalculado na janela com aquecimento:** compra no candle de **2026-11-04T04:00:00Z**, por **76496.05 USDT/BTC**; venda no candle de **2026-11-04T18:00:00Z**, por **80427.65 USDT/BTC**. Resultado líquido: **+492.9539 USDT (+4.93% sobre o custo da posição)**. Motivo da saída: `TV_02_STOP_SELL`. É a última saída natural lucrativa deste arquivo. Os timestamps identificam os candles; horários intrabar não são inferidos. O percentual é da operação, não do capital inicial.

**Resultado da sessão deste arquivo:** 1 operação encerrada naturalmente, com lucro e nenhuma perda. Patrimônio final: **10492.9539 USDT**; retorno líquido da sessão: **+4.93%**; drawdown máximo por fechamentos: **-0.40%**. Liquidação contábil no fim da amostra: **não**. Ocorrências de ambiguidade: **0**. O patrimônio e o retorno incluem eventuais liquidações contábeis.

### Resultado do teste contínuo do histórico completo

O teste contínuo (sem reposição de caixa, distinto da sessão do exemplo com aquecimento) teve **862 operações encerradas naturalmente**, sendo **521 lucrativas** e **341 com perda**. Retorno líquido da carteira no período completo, incluindo liquidações contábeis: **-86.45%**; drawdown máximo por fechamentos: **-91.49%**. Os valores não são comparáveis a um teste com empréstimo/short. Houve **0 ocorrências registradas de ambiguidade**. Uma operação selecionada positiva pode coexistir com retorno total negativo.

**Limitação do método:** Tocar uma banda não garante reversão. O teste contínuo acima preserva a alocação histórica de 95%, o slippage de 0,05% por lado e o passo de 0,00001 BTC; não foi recalculado com a política da sessão atual.

### Arquivos para conferir

- [Candles do exemplo com 240 barras de aquecimento — JSON Binance de 12 campos](data/02-bollinger-bands-strategy-klines-warmup-240.json)
- [Exemplo recalculado e séries desenhadas — JSON](data/02-bollinger-bands-strategy-warmup-240-exemplo.json)
- [Cálculos completos da sessão com aquecimento — JSON compactado](calculos/02-bollinger-bands-strategy-warmup-240-completo.json.gz)
- [Parâmetros e política do exemplo atual — JSON](calculos/02-bollinger-bands-strategy-warmup-240-parametros.json)
- [Parâmetros do teste contínuo histórico — JSON](calculos/02-bollinger-bands-strategy-parametros.json)
- [Busca trimestral da edição histórica — JSON](calculos/02-bollinger-bands-strategy-busca.json)
- [Cálculos da sessão trimestral histórica](calculos/busca-trimestral/02-bollinger-bands-strategy/2026Q4-completo.json.gz)
- [Teste contínuo histórico: cálculos, sinais, ordens, operações e patrimônio — JSON compactado](calculos/02-bollinger-bands-strategy-completo.json.gz)
- [Operações do teste contínuo histórico — CSV](calculos/02-bollinger-bands-strategy-operacoes.csv)
- [Patrimônio do teste contínuo histórico por candle — CSV compactado](calculos/02-bollinger-bands-strategy-patrimonio.csv.gz)
- [Fonte oficial da estratégia](https://www.tradingview.com/support/solutions/43000589104-bollinger-bands-strategy/)

[Voltar ao índice](#indice)

<a id="estrategia-03"></a>
## 03 — Bollinger Bands strategy directed

**Complemento da [ficha 02 — Bollinger Bands strategy](#estrategia-02).** As regras de cálculo, parâmetros, intervalos, resultados e gráfico do exemplo atual estão centralizados na ficha 02. As duas sessões usam os mesmos candles, executor, parâmetros e políticas e produzem as mesmas operações e resultados. Essa equivalência vale para as configurações conferidas; mudanças nos dados, parâmetros ou execução exigem nova comparação. Os resultados das duas sessões não devem ser somados como se fossem uma carteira única.

### Direção e compatibilidade

Na referência, a variante directed acrescenta um seletor de direção:

- `direction=1`: permite somente posições compradas.
- `direction=-1`: permite somente posições vendidas.
- `direction=0`: permite ambos os lados.

Uma entrada contrária proibida pode encerrar a posição existente sem abrir a direção bloqueada. Por exemplo, um sinal vendedor poderia encerrar uma compra, mas não abrir um short quando `direction=1`. Essa restrição pode alterar os resultados em um ambiente que permita posições compradas e vendidas.

**Código para novas configurações no CandleLab:** `TV_BOLLINGER_STOP@1`. O executor canônico opera somente comprado Spot, não recebe `direction` e emite rótulos `TV_02_STOP_*`. Por isso, a restrição de direção não acrescenta operações nem modifica o resultado do exemplo atual em relação à ficha 02.

**Alias histórico:** `TV_BOLLINGER_DIRECTED_STOP@1` mantém `direction=1`, seu schema e seus rótulos próprios. Os valores `0` e `-1` acima descrevem a referência; não são configurações disponíveis nesse alias local.

### Processamentos e anexos próprios

O [backtest da ficha 03](http://localhost:5173/#/sessions/0d1764d55ba84402b2de066570d652a0?run=40c24b11f5cf4e2c8a0aa3cc49b27cee) é a referência das suas operações. A [análise de Bollinger e SMA20](http://localhost:5173/#/sessions/0d1764d55ba84402b2de066570d652a0?run=2a14711f947b45ed836af5c3c8bebe84) confere os indicadores, sem ordens ou resultado financeiro; a SMA20 independente coincide com a média central de Bollinger. A sessão da ficha 03 continua rastreável pelos anexos abaixo, com o conteúdo comum centralizado na ficha 02.

- [Snapshot do backtest](fontes/03-bollinger-directed-sessao.json) e [parâmetros e política](calculos/03-bollinger-bands-strategy-directed-warmup-240-parametros.json).
- [Candles da sessão](data/03-bollinger-bands-strategy-directed-klines-warmup-240.json), [cálculos completos](calculos/03-bollinger-bands-strategy-directed-warmup-240-completo.json.gz) e [exemplo e séries em JSON](data/03-bollinger-bands-strategy-directed-warmup-240-exemplo.json).
- [Snapshot da análise](fontes/03-bollinger-directed-analise.json) e [bandas e SMA20 reproduzidas](calculos/03-bollinger-bands-strategy-directed-warmup-240-analise.json.gz).

Os anexos históricos da ficha 03 foram preservados com seus parâmetros de execução originais:

- [Parâmetros históricos](calculos/03-bollinger-bands-strategy-directed-parametros.json), [busca trimestral](calculos/03-bollinger-bands-strategy-directed-busca.json) e [sessão trimestral histórica](calculos/busca-trimestral/03-bollinger-bands-strategy-directed/2026Q4-completo.json.gz).
- [Teste contínuo histórico](calculos/03-bollinger-bands-strategy-directed-completo.json.gz), [operações](calculos/03-bollinger-bands-strategy-directed-operacoes.csv) e [patrimônio](calculos/03-bollinger-bands-strategy-directed-patrimonio.csv.gz).

[Fonte oficial da estratégia directed](https://www.tradingview.com/support/solutions/43000599826-bollinger-bands-strategy-directed/).

[Voltar ao índice](#indice)

<a id="estrategia-04"></a>
## 04 — Channel breakout strategy

**Código cadastrado no CandleLab:** `TV_CHANNEL_BREAKOUT@1`.

**Categoria:** Rompimento de canal · **Dados:** BTC/USDT Spot, 1h, Binance real.

### Ideia e regras de referência

Mantém ordens stop de entrada além da maior máxima e da menor mínima da janela. Busca continuação após rompimento.

- **Compra:** Stop comprador na maior máxima da janela mais um tick.
- **Short na referência:** Stop vendedor na menor mínima da janela menos um tick.
- **Saída e gestão na referência:** Um disparo contrário pode inverter a posição. O script básico não define take-profit nem stop-loss separado.

Na simulação Spot deste pacote, short significa **vender o BTC já comprado e aguardar**. Não há empréstimo nem posição vendida. A documentação de referência acima pode descrever inversões long/short que esta adaptação não executa.

### Parâmetros usados

| Parâmetro | Valor utilizado |
|---|---|
| warmup_bars | `240` |
| tick | `0.01` |
| lookback | `5` |
| Indicador de referência | `DONCHIAN@3`, período `5`, janela `including_current` |
| Alocação | Todo o caixa disponível, incluindo a taxa de compra |
| Taxa por lado | `0.001` |
| Slippage por lado | `0` |
| Política final | `keep_open` |
| Passo de quantidade (BTC; política do motor) | `0.000001` |

**Cálculo do exemplo:** Canal5; stop HH5+0,01 / LL5−0,01.

**Execução e adaptações:** canal Donchian de cinco candles, incluindo o candle do sinal. No fechamento, arma stop comprador em HH5+0,01 ou stop vendedor em LL5−0,01, válido somente na barra seguinte; o candle que executa a ordem não entra no cálculo desse gatilho. Na compra, executa ao maior valor entre abertura e stop; na venda, ao menor, se o nível for alcançado. Usa todo o caixa disponível, reservando a taxa de compra; taxa de 0,10% por lado, slippage zero e passo de 0,000001 BTC. Sem execuções nas 240 barras de aquecimento; a primeira ordem pode ser armada no fechamento da última delas. Política final `keep_open`, sem posição aberta no fim. A ordem criada no último fechamento é cancelada por `NO_FUTURE_BAR`; não representa uma execução.

### Exemplo gráfico com dados reais

**Intervalos do exemplo — BTC/USDT, candles de 1h (UTC):**

| Trecho | Início (UTC) | Fim (UTC) | Candles |
|---|---|---|---:|
| Aquecimento | 2026-11-11 12:00 | 2026-11-21 11:00 | 240 |
| Período de negociação | 2026-11-21 12:00 | 2026-11-23 22:00 | 59 |
| Intervalo completo, incluindo aquecimento | 2026-11-11 12:00 | 2026-11-23 22:00 | 299 |

Intervalos, parâmetros e resultados reproduzidos em **13/12/2026** conforme o [backtest indicado](http://localhost:5173/#/sessions/9c3613b6767d4e7cb6969ef813b3eaa3?run=06f31728c5ae43d5b0a678e6484d0c1d) (`06f31728c5ae43d5b0a678e6484d0c1d`). Os 299 candles, o resumo, os 120 eventos e as séries de patrimônio e indicadores coincidem com o processamento. A [análise de indicadores](http://localhost:5173/#/sessions/9c3613b6767d4e7cb6969ef813b3eaa3?run=156791b0365d43f59c691a4ecfe36305) (`156791b0365d43f59c691a4ecfe36305`) usa `DONCHIAN@3`, com cinco períodos e janela `including_current`; seus limites superior e inferior coincidem exatamente com o canal da estratégia nas 299 observações. Os intervalos já publicados permanecem corretos.

[Importar candles do exemplo com 240 barras de aquecimento — JSON Binance](data/04-channel-breakout-strategy-klines-warmup-240.json).

![Channel breakout strategy — candles reais BTC/USDT 1h e execução simulada](images/04-channel-breakout-strategy-warmup-240.png)

**Exemplo lucrativo recalculado na janela com aquecimento:** compra no candle de **2026-11-22T08:00:00Z**, por **59668.03 USDT/BTC**; venda no candle de **2026-11-23T02:00:00Z**, por **60773.55 USDT/BTC**. Resultado líquido: **+168.5223 USDT (+1.65% sobre o custo da posição)**. Motivo da saída: `TV_04_STOP_SELL`. É a última saída natural lucrativa deste arquivo. Os timestamps identificam os candles; horários intrabar não são inferidos. O percentual é da operação, não do capital inicial.

**Resultado da sessão deste arquivo:** 4 operações encerradas naturalmente, das quais 2 com lucro e 2 com perda. Patrimônio final: **10176.6575 USDT**; retorno líquido da sessão: **+1.77%**; drawdown máximo por fechamentos: **-4.14%**. Liquidação contábil no fim da amostra: **não**. Ocorrências de ambiguidade: **0**. O patrimônio e o retorno incluem eventuais liquidações contábeis.

### Resultado do teste contínuo do histórico completo

O teste contínuo (sem reposição de caixa, distinto da sessão do exemplo com aquecimento) teve **3503 operações encerradas naturalmente**, sendo **916 lucrativas** e **2587 com perda**. Retorno líquido da carteira no período completo, incluindo liquidações contábeis: **-99.95%**; drawdown máximo por fechamentos: **-99.97%**. Os valores não são comparáveis a um teste com empréstimo/short. Houve **549 ocorrências registradas de ambiguidade**. Uma operação selecionada positiva pode coexistir com retorno total negativo.

**Limitação do método:** Stop de entrada abre exposição; não é proteção de uma posição existente. Toque dos dois lados na mesma barra exige dados intrabar ou hipótese de execução explícita. O teste contínuo acima preserva a alocação histórica de 95%, o slippage de 0,05% por lado e o passo de 0,00001 BTC; não foi recalculado com a política da sessão atual.

### Arquivos para conferir

- [Snapshot da análise de indicadores — JSON](fontes/04-channel-breakout-analise.json)
- [Análise reproduzida: canal Donchian5 — JSON compactado](calculos/04-channel-breakout-strategy-warmup-240-analise.json.gz)
- [Snapshot do backtest da sessão — JSON](fontes/04-channel-breakout-sessao.json)
- [Candles do exemplo com 240 barras de aquecimento — JSON Binance de 12 campos](data/04-channel-breakout-strategy-klines-warmup-240.json)
- [Exemplo recalculado e séries desenhadas — JSON](data/04-channel-breakout-strategy-warmup-240-exemplo.json)
- [Cálculos completos da sessão com aquecimento — JSON compactado](calculos/04-channel-breakout-strategy-warmup-240-completo.json.gz)
- [Parâmetros e política do exemplo atual — JSON](calculos/04-channel-breakout-strategy-warmup-240-parametros.json)
- [Parâmetros do teste contínuo histórico — JSON](calculos/04-channel-breakout-strategy-parametros.json)
- [Busca trimestral da edição histórica — JSON](calculos/04-channel-breakout-strategy-busca.json)
- [Cálculos da sessão trimestral histórica](calculos/busca-trimestral/04-channel-breakout-strategy/2026Q4-completo.json.gz)
- [Teste contínuo histórico: cálculos, sinais, ordens, operações e patrimônio — JSON compactado](calculos/04-channel-breakout-strategy-completo.json.gz)
- [Operações do teste contínuo histórico — CSV](calculos/04-channel-breakout-strategy-operacoes.csv)
- [Patrimônio do teste contínuo histórico por candle — CSV compactado](calculos/04-channel-breakout-strategy-patrimonio.csv.gz)
- [Fonte oficial da estratégia](https://www.tradingview.com/support/solutions/43000599828-channel-breakout-strategy/)

[Voltar ao índice](#indice)

<a id="estrategia-05"></a>
## 05 — Consecutive up/down strategy

**Código cadastrado no CandleLab:** `TV_CONSECUTIVE_UP_DOWN@1`.

**Categoria:** Persistência dos fechamentos · **Dados:** BTC/USDT Spot, 1h, Binance real.

### Ideia e regras de referência

Conta quantos fechamentos consecutivos superam ou ficam abaixo do fechamento anterior. A referência é C anterior, e não a cor C-O.

- **Compra:** Depois de pelo menos X altas consecutivas de fechamento.
- **Short na referência:** Depois de pelo menos Y baixas consecutivas de fechamento.
- **Saída e gestão na referência:** O sinal contrário pode inverter a posição. Não existe alvo fixo implícito no método básico.

Na simulação Spot deste pacote, short significa **vender o BTC já comprado e aguardar**. Não há empréstimo nem posição vendida. A documentação de referência acima pode descrever inversões long/short que esta adaptação não executa.

### Parâmetros usados

| Parâmetro | Valor utilizado |
|---|---|
| warmup_bars | `240` |
| count | `3` |
| Alocação | Todo o caixa disponível, reservando a taxa de compra |
| Taxa por lado | `0.001` |
| Slippage por lado | `0` |
| Política final | `keep_open` |
| Passo de quantidade (BTC; política do motor) | `0.000001` |

**Cálculo do exemplo:** Três altas ou três baixas consecutivas dos fechamentos.

**Execução e adaptações:** três deslocamentos consecutivos dos fechamentos geram o sinal; um empate interrompe a sequência. Ordens a mercado na abertura seguinte, usando todo o caixa disponível e reservando a taxa de compra. Taxa de 0,10% por lado, slippage zero e passo de 0,000001 BTC. Política final `keep_open`: a terceira compra permanece aberta e é avaliada pelo último fechamento. O sinal vendedor do último candle não é executado por falta de abertura seguinte (`NO_FUTURE_OPEN`).

### Exemplo gráfico com dados reais

**Intervalos do exemplo — BTC/USDT, candles de 1h (UTC):**

| Trecho | Início (UTC) | Fim (UTC) | Candles |
|---|---|---|---:|
| Aquecimento | 2026-11-12 03:00 | 2026-11-22 02:00 | 240 |
| Período de negociação | 2026-11-22 03:00 | 2026-11-24 08:00 | 54 |
| Intervalo completo, incluindo aquecimento | 2026-11-12 03:00 | 2026-11-24 08:00 | 294 |

Intervalos, parâmetros e execuções reproduzidos em **13/12/2026** conforme o [processamento da sessão Consecutive up/down](http://localhost:5173/#/sessions/c4d8912a655947dab50b1fd2d560a26b?run=d5f5aaa20ea84c40ae6e1ba41c91a22e) (`d5f5aaa20ea84c40ae6e1ba41c91a22e`). O resumo e os 32 eventos do recálculo coincidem com o [snapshot da sessão](fontes/05-consecutive-up-down-sessao.json). Os 294 candles e seus intervalos coincidem com o arquivo já publicado; o recálculo usa o motor, a alocação, os custos e a política de posição aberta da sessão.

[Importar candles do exemplo com 240 barras de aquecimento — JSON Binance](data/05-consecutive-up-down-strategy-klines-warmup-240.json).

![Consecutive up/down strategy — candles reais BTC/USDT 1h e execução simulada](images/05-consecutive-up-down-strategy-warmup-240.png)

**Exemplo lucrativo recalculado na janela com aquecimento:** compra no candle de **2026-11-22T23:00:00Z**, por **61115.09 USDT/BTC**; venda no candle de **2026-11-23T12:00:00Z**, por **61426.01 USDT/BTC**. Resultado líquido: **+31.2129 USDT (+0.31% sobre o custo da posição)**. Motivo da saída: `TV_05_SELL`. É a última saída natural lucrativa deste arquivo. Os timestamps identificam os candles; horários intrabar não são inferidos. O percentual é da operação, não do capital inicial.

**Resultado da sessão deste arquivo:** 2 operações encerradas naturalmente, das quais 2 com lucro e 0 com perda. Patrimônio final: **10094.3471 USDT**; retorno líquido da sessão: **+0.94%**; drawdown máximo por fechamentos: **-1.85%**. Liquidação contábil no fim da amostra: **não**. Ocorrências de ambiguidade: **0**. O patrimônio inclui **0.04495249 USDT de caixa** e **0.167534 BTC** avaliados em **10094.3021 USDT** no último fechamento. Lucro realizado das duas operações encerradas: **+167.6213 USDT**; resultado não realizado da posição aberta: **-73.2742 USDT**. A posição aberta foi comprada no candle de **2026-11-24T06:00:00Z**; não há venda simulada nem taxa de venda final. O último sinal vendedor foi cancelado por `NO_FUTURE_OPEN`.

### Resultado do teste contínuo do histórico completo

O teste contínuo (sem reposição de caixa, distinto da sessão do exemplo com aquecimento) teve **2460 operações encerradas naturalmente**, sendo **757 lucrativas** e **1703 com perda**. Retorno líquido da carteira no período completo, incluindo liquidações contábeis: **-99.37%**; drawdown máximo por fechamentos: **-99.74%**. Os valores não são comparáveis a um teste com empréstimo/short. Houve **0 ocorrências registradas de ambiguidade**. Uma operação selecionada positiva pode coexistir com retorno total negativo.

**Limitação do método:** Sequências longas podem terminar logo após a entrada. Com X=Y=3, três deslocamentos consecutivos são necessários; um empate interrompe a sequência. O teste contínuo acima preserva a alocação histórica de 95%, o slippage de 0,05% por lado, o passo de 0,00001 BTC e suas liquidações contábeis; não foi recalculado com a política da sessão atual.

### Arquivos para conferir

- [Candles do exemplo com 240 barras de aquecimento — JSON Binance de 12 campos](data/05-consecutive-up-down-strategy-klines-warmup-240.json)
- [Exemplo recalculado e séries desenhadas — JSON](data/05-consecutive-up-down-strategy-warmup-240-exemplo.json)
- [Cálculos completos da sessão com aquecimento — JSON compactado](calculos/05-consecutive-up-down-strategy-warmup-240-completo.json.gz)
- [Parâmetros e política do exemplo atual — JSON](calculos/05-consecutive-up-down-strategy-warmup-240-parametros.json)
- [Parâmetros do teste contínuo histórico — JSON](calculos/05-consecutive-up-down-strategy-parametros.json)
- [Busca trimestral da edição histórica — JSON](calculos/05-consecutive-up-down-strategy-busca.json)
- [Cálculos da sessão trimestral histórica](calculos/busca-trimestral/05-consecutive-up-down-strategy/2026Q4-completo.json.gz)
- [Teste contínuo histórico: cálculos, sinais, ordens, operações e patrimônio — JSON compactado](calculos/05-consecutive-up-down-strategy-completo.json.gz)
- [Operações do teste contínuo histórico — CSV](calculos/05-consecutive-up-down-strategy-operacoes.csv)
- [Patrimônio do teste contínuo histórico por candle — CSV compactado](calculos/05-consecutive-up-down-strategy-patrimonio.csv.gz)
- [Fonte oficial da estratégia](https://www.tradingview.com/support/solutions/43000599836-consecutive-up-down-strategy/)

[Voltar ao índice](#indice)

<a id="estrategia-06"></a>
## 06 — Greedy strategy

**Código cadastrado no CandleLab:** `TV_GREEDY@1`.

**Categoria:** Gap e aumento de exposição · **Dados:** BTC/USDT Spot, 1h, Binance real.

### Ideia e regras de referência

Abre a partir de um gap além da amplitude anterior e permite novas entradas a favor do lado já aberto quando a cor do candle concorda.

- **Compra:** Abertura acima da máxima anterior; com posição comprada, candles verdes permitem adições.
- **Short na referência:** Abertura abaixo da mínima anterior; com posição vendida, candles vermelhos permitem adições.
- **Saída e gestão na referência:** Usa take-profit e stop-loss em ticks relativos ao preço médio, além de limite de ordens preenchidas por dia. Gap contrário pode mudar o lado.

Na simulação Spot deste pacote, short significa **vender o BTC já comprado e aguardar**. Não há empréstimo nem posição vendida. A documentação de referência acima pode descrever inversões long/short que esta adaptação não executa.

### Parâmetros usados

| Parâmetro | Valor utilizado |
|---|---|
| warmup_bars | `240` |
| slippage_bps | `5` |
| min_notional | `5` |
| end_policy | `keep_open` |
| entry_budget_pct | `10` |
| max_entries | `100` |
| max_daily_fills | `5` |
| tick | `1` |
| stop_ticks | `2000` |
| target_ticks | `4000` |
| Taxa por lado | `0.001` |
| Passo de quantidade (BTC; política do motor) | `0.000001` |
| Saídas protetivas após o limite diário | Permitidas |

**Cálculo do exemplo:** Gap O>H anterior para compra; gap O<L anterior para saída. Adições em candles verdes.

**Execução e adaptações:** alvo de 4000 ticks (4000 USDT/BTC) e stop de 2000 ticks (2000 USDT/BTC), relativos ao preço médio das compras sem taxas. Até 100 entradas por posição; limite diário de 5 preenchimentos bloqueia novas compras, mantendo saídas permitidas. Cada compra usa até 10% do caixa inicial, limitada ao caixa disponível. Taxa de 0,10% e slippage de 0,05% por lado; passo de quantidade de 0.000001 BTC. Política final `keep_open`; posição final de 0 BTC.

### Exemplo gráfico com dados reais

**Intervalos do exemplo — BTC/USDT, candles de 1h (UTC):**

| Trecho | Início (UTC) | Fim (UTC) | Candles |
|---|---|---|---:|
| Aquecimento | 2025-10-28 16:00 | 2025-11-07 15:00 | 240 |
| Período de negociação | 2025-11-07 16:00 | 2025-11-10 15:00 | 72 |
| Intervalo completo, incluindo aquecimento | 2025-10-28 16:00 | 2025-11-10 15:00 | 312 |

Intervalos, parâmetros e execuções reproduzidos em **13/12/2026** conforme o [processamento da sessão Greedy](http://localhost:5173/#/sessions/2e1a1263170c4ddc8dccf1fbf0bf6a47?run=a4083a44acdb4813bb26e273ae7cc228) (`a4083a44acdb4813bb26e273ae7cc228`). O resumo e os 100 eventos do recálculo coincidem com o [snapshot da sessão](fontes/06-greedy-sessao.json). As séries de patrimônio, preço médio, proteções e contagens coincidem nas 312 observações.

[Importar candles do exemplo com 240 barras de aquecimento — JSON Binance](data/06-greedy-strategy-klines-warmup-240.json).

![Greedy strategy — candles reais BTC/USDT 1h e execução simulada](images/06-greedy-strategy-warmup-240.png)

**Exemplo lucrativo reproduzido com os parâmetros da sessão:** posição formada por **10 compras**, da primeira no candle de **2025-11-07T21:00:00Z**, a **103834.97 USDT/BTC**, até a última no candle de **2025-11-09T05:00:00Z**. Preço médio das compras, sem taxas: **102588.05 USDT/BTC**; quantidade acumulada: **0.097374 BTC**; custo total com taxas de compra: **9999.3985 USDT**. Venda de toda a posição no candle de **2025-11-10T01:00:00Z**, a **106534.76 USDT/BTC**, por `TAKE_PROFIT`. Resultado líquido: **+363.9434 USDT (+3.64% sobre o custo da posição)**. É a última saída natural lucrativa deste arquivo. O horário identifica o candle da venda; o instante intrabar é desconhecido. O gráfico marca todas as compras e a venda.

**Resultado da sessão deste arquivo:** 1 operação encerrada naturalmente, com lucro e nenhuma perda. Patrimônio final: **10363.9434 USDT**; retorno líquido da sessão: **+3.64%**; drawdown máximo por fechamentos: **-1.01%**. Liquidação contábil no fim da amostra: **não**. Ocorrências de ambiguidade: **0**. O patrimônio e o retorno incluem eventuais liquidações contábeis.

### Resultado do teste contínuo do histórico completo

O teste contínuo (sem reposição de caixa, distinto da sessão do exemplo com aquecimento) teve **54 operações encerradas naturalmente**, sendo **0 lucrativas** e **54 com perda**. Retorno líquido da carteira no período completo, incluindo liquidações contábeis: **-1.62%**; drawdown máximo por fechamentos: **-1.62%**. Os valores não são comparáveis a um teste com empréstimo/short. Houve **54 ocorrências registradas de ambiguidade**. Uma operação selecionada positiva pode coexistir com retorno total negativo.

**Limitação do método:** a pirâmide aumenta exposição e muda o preço médio. As distâncias do alvo e do stop são medidas em ticks, não em percentuais. O teste contínuo acima preserva a configuração histórica (TP/SL de 10 ticks de 0,01 USDT e passo de 0,00001 BTC); não foi recalculado com os parâmetros da sessão atual.

### Arquivos para conferir

- [Candles do exemplo com 240 barras de aquecimento — JSON Binance de 12 campos](data/06-greedy-strategy-klines-warmup-240.json)
- [Exemplo recalculado e séries desenhadas — JSON](data/06-greedy-strategy-warmup-240-exemplo.json)
- [Cálculos completos da sessão com aquecimento — JSON compactado](calculos/06-greedy-strategy-warmup-240-completo.json.gz)
- [Parâmetros e política do exemplo atual — JSON](calculos/06-greedy-strategy-warmup-240-parametros.json)
- [Parâmetros do teste contínuo histórico — JSON](calculos/06-greedy-strategy-parametros.json)
- [Busca trimestral da edição histórica — JSON](calculos/06-greedy-strategy-busca.json)

Na edição histórica, não houve sessão trimestral com vencedor; as sessões examinadas constam no JSON da busca.
- [Teste contínuo histórico: cálculos, sinais, ordens, operações e patrimônio — JSON compactado](calculos/06-greedy-strategy-completo.json.gz)
- [Operações do teste contínuo histórico — CSV](calculos/06-greedy-strategy-operacoes.csv)
- [Patrimônio do teste contínuo histórico por candle — CSV compactado](calculos/06-greedy-strategy-patrimonio.csv.gz)
- [Fonte oficial da estratégia](https://www.tradingview.com/support/solutions/43000599876-greedy-strategy/)

[Voltar ao índice](#indice)

<a id="estrategia-07"></a>
## 07 — Inside bar strategy

**Código cadastrado no CandleLab:** `TV_INSIDE_BAR@1`.

**Categoria:** Candle dentro da amplitude anterior · **Dados:** BTC/USDT Spot, 1h, Binance real.

### Ideia e regras de referência

No código nativo consultado, identifica H<H anterior e L>L anterior. A direção é dada pela cor do próprio candle interno.

- **Compra:** Inside bar com C>O solicita compra.
- **Short na referência:** Inside bar com C<O solicita short.
- **Saída e gestão na referência:** O código simples reage ao padrão oposto; não exige rompimento posterior da barra-mãe nem fornece alvo fixo.

Na simulação Spot deste pacote, short significa **vender o BTC já comprado e aguardar**. Não há empréstimo nem posição vendida. A documentação de referência acima pode descrever inversões long/short que esta adaptação não executa.

### Parâmetros usados

| Parâmetro | Valor utilizado |
|---|---|
| warmup_bars | `240` |
| Regra fixa do executor | H<H anterior e L>L anterior; compra verde, venda vermelha; doji sem sinal |
| Alocação | Todo o caixa disponível, reservando a taxa de compra |
| Taxa por lado | `0.001` |
| Slippage por lado | `0` |
| Política final | `keep_open` |
| Passo de quantidade (BTC; política do motor) | `0.000001` |

**Cálculo do exemplo:** Inside estrito H<H anterior e L>L anterior; direção pela cor.

**Execução e adaptações:** identifica o inside bar no fechamento e executa a ordem a mercado na abertura seguinte. Não exige rompimento da barra-mãe. Usa todo o caixa disponível, reservando a taxa de compra; taxa de 0,10% por lado, slippage zero e passo de 0,000001 BTC. Política final `keep_open`; não houve posição aberta no fim da janela. O último sinal vendedor foi cancelado por falta de abertura seguinte (`NO_FUTURE_OPEN`), sem execução.

### Exemplo gráfico com dados reais

**Intervalos do exemplo — BTC/USDT, candles de 1h (UTC):**

| Trecho | Início (UTC) | Fim (UTC) | Candles |
|---|---|---|---:|
| Aquecimento | 2026-11-10 14:00 | 2026-11-20 13:00 | 240 |
| Período de negociação | 2026-11-20 14:00 | 2026-11-23 07:00 | 66 |
| Intervalo completo, incluindo aquecimento | 2026-11-10 14:00 | 2026-11-23 07:00 | 306 |

Intervalos, parâmetros e execuções reproduzidos em **13/12/2026** conforme o [processamento da sessão Inside bar](http://localhost:5173/#/sessions/ede412dbbac04a50bbf317e1849109f7?run=c5c60248f13740cbbbe4a5b2f8c930fa) (`c5c60248f13740cbbbe4a5b2f8c930fa`). O resumo e os 32 eventos do recálculo coincidem com o [snapshot da sessão](fontes/07-inside-bar-sessao.json). Os 306 candles e seus intervalos coincidem com o arquivo já publicado; o recálculo usa a execução a mercado, a alocação, os custos e o passo de quantidade da sessão.

[Importar candles do exemplo com 240 barras de aquecimento — JSON Binance](data/07-inside-bar-strategy-klines-warmup-240.json).

![Inside bar strategy — candles reais BTC/USDT 1h e execução simulada](images/07-inside-bar-strategy-warmup-240.png)

**Exemplo lucrativo recalculado na janela com aquecimento:** compra no candle de **2026-11-21T10:00:00Z**, por **58029.59 USDT/BTC**; venda no candle de **2026-11-22T11:00:00Z**, por **60876.22 USDT/BTC**. Resultado líquido: **+441.8968 USDT (+4.70% sobre o custo da posição)**. Motivo da saída: `TV_07_SELL`. É a última saída natural lucrativa deste arquivo. Os timestamps identificam os candles; horários intrabar não são inferidos. O percentual é da operação, não do capital inicial.

**Resultado da sessão deste arquivo:** 3 operações encerradas naturalmente, das quais 1 com lucro e 2 com perda. Patrimônio final: **9780.5325 USDT**; retorno líquido da sessão: **-2.19%**; drawdown máximo por fechamentos: **-6.15%**. Liquidação contábil no fim da amostra: **não**. Ocorrências de ambiguidade: **0**. O patrimônio e o retorno incluem eventuais liquidações contábeis.

### Resultado do teste contínuo do histórico completo

O teste contínuo (sem reposição de caixa, distinto da sessão do exemplo com aquecimento) teve **3524 operações encerradas naturalmente**, sendo **1246 lucrativas** e **2278 com perda**. Retorno líquido da carteira no período completo, incluindo liquidações contábeis: **-99.94%**; drawdown máximo por fechamentos: **-99.97%**. Os valores não são comparáveis a um teste com empréstimo/short. Houve **0 ocorrências registradas de ambiguidade**. Uma operação selecionada positiva pode coexistir com retorno total negativo.

**Limitação do método:** O artigo descreve outras formas de negociar inside bars, mas elas não devem ser confundidas com esse script. O teste contínuo acima preserva a alocação histórica de 95%, o slippage de 0,05% por lado e o passo de 0,00001 BTC; não foi recalculado com a política da sessão atual.

### Arquivos para conferir

- [Candles do exemplo com 240 barras de aquecimento — JSON Binance de 12 campos](data/07-inside-bar-strategy-klines-warmup-240.json)
- [Exemplo recalculado e séries desenhadas — JSON](data/07-inside-bar-strategy-warmup-240-exemplo.json)
- [Cálculos completos da sessão com aquecimento — JSON compactado](calculos/07-inside-bar-strategy-warmup-240-completo.json.gz)
- [Parâmetros e política do exemplo atual — JSON](calculos/07-inside-bar-strategy-warmup-240-parametros.json)
- [Parâmetros do teste contínuo histórico — JSON](calculos/07-inside-bar-strategy-parametros.json)
- [Busca trimestral da edição histórica — JSON](calculos/07-inside-bar-strategy-busca.json)
- [Cálculos da sessão trimestral histórica](calculos/busca-trimestral/07-inside-bar-strategy/2026Q4-completo.json.gz)
- [Teste contínuo histórico: cálculos, sinais, ordens, operações e patrimônio — JSON compactado](calculos/07-inside-bar-strategy-completo.json.gz)
- [Operações do teste contínuo histórico — CSV](calculos/07-inside-bar-strategy-operacoes.csv)
- [Patrimônio do teste contínuo histórico por candle — CSV compactado](calculos/07-inside-bar-strategy-patrimonio.csv.gz)
- [Fonte oficial da estratégia](https://www.tradingview.com/support/solutions/43000591665-inside-bar-strategy/)

[Voltar ao índice](#indice)

<a id="estrategia-08"></a>
## 08 — Keltner channels strategy

**Código cadastrado no CandleLab:** `TV_KELTNER@1`.

**Categoria:** Rompimento de canal de volatilidade · **Dados:** BTC/USDT Spot, 1h, Binance real.

### Ideia e regras de referência

Negocia cruzamentos das bordas do canal de Keltner. A linha central pode ser SMA ou EMA e a largura pode usar diferentes medidas de amplitude.

- **Compra:** Fechamento cruzando acima da banda superior.
- **Short na referência:** Fechamento cruzando abaixo da banda inferior.
- **Saída e gestão na referência:** O sinal oposto pode inverter a posição. Usar a média central como saída seria uma regra adicional.

Na simulação Spot deste pacote, short significa **vender o BTC já comprado e aguardar**. Não há empréstimo nem posição vendida. A documentação de referência acima pode descrever inversões long/short que esta adaptação não executa.

### Parâmetros usados

| Parâmetro | Valor utilizado |
|---|---|
| warmup_bars | `240` |
| period | `20` |
| atr_period | `10` |
| multiplier | `0.5` |
| Indicador de referência | `KELTNER@1`, EMA20 e ATR10 Wilder |
| Alocação | Todo o caixa disponível, incluindo a taxa de compra |
| Taxa por lado | `0.001` |
| Slippage por lado | `0` |
| Política final | `keep_open` |
| Passo de quantidade (BTC; política do motor) | `0.000001` |

**Cálculo do exemplo:** EMA20 ± 0,5 ATR10 Wilder; cruzamento para fora do canal.

**Execução e adaptações:** compra quando o fechamento cruza acima da banda superior e vende o BTC comprado quando cruza abaixo da inferior. Os sinais usam as bandas do fechamento correspondente, e as ordens executam a mercado na abertura seguinte. Usa todo o caixa disponível, reservando a taxa de compra; taxa de 0,10% por lado, slippage zero e passo de 0,000001 BTC. Política final `keep_open`; a posição já estava zerada no fim da janela, sem liquidação forçada.

### Exemplo gráfico com dados reais

**Intervalos do exemplo — BTC/USDT, candles de 1h (UTC):**

| Trecho | Início (UTC) | Fim (UTC) | Candles |
|---|---|---|---:|
| Aquecimento | 2026-10-08 04:00 | 2026-10-18 03:00 | 240 |
| Período de negociação | 2026-10-18 04:00 | 2026-10-22 23:00 | 116 |
| Intervalo completo, incluindo aquecimento | 2026-10-08 04:00 | 2026-10-22 23:00 | 356 |

Intervalos, parâmetros e resultados reproduzidos em **13/12/2026** conforme o [backtest indicado](http://localhost:5173/#/sessions/33111480144a4f5e9828ca41108bb7f4?run=32fc11a8cbd44cc088dd59cb840440b1) (`32fc11a8cbd44cc088dd59cb840440b1`). Os 356 candles, o resumo, os 26 eventos e as séries de patrimônio e indicadores coincidem com o processamento. A [análise de indicadores](http://localhost:5173/#/sessions/33111480144a4f5e9828ca41108bb7f4?run=55d2bf6972e34b239fd13d7ef7058b11) (`55d2bf6972e34b239fd13d7ef7058b11`) usa `KELTNER@1`, com EMA20, ATR10 e multiplicador 0,5. Cada processamento foi reproduzido exatamente com suas séries nativas. Na comparação entre os dois, o ATR coincide e a diferença máxima observada nas bandas/média é de aproximadamente **1.6048E-26 USDT**, por diferenças de precisão decimal; a tolerância absoluta de conferência é `1e-24 USDT`. As séries originais de ambos foram preservadas. Os intervalos já publicados permanecem corretos.

[Importar candles do exemplo com 240 barras de aquecimento — JSON Binance](data/08-keltner-channels-strategy-klines-warmup-240.json).

![Keltner channels strategy — candles reais BTC/USDT 1h e execução simulada](images/08-keltner-channels-strategy-warmup-240.png)

**Exemplo lucrativo recalculado na janela com aquecimento:** compra no candle de **2026-10-20T14:00:00Z**, por **82149.20 USDT/BTC**; venda no candle de **2026-10-22T02:00:00Z**, por **83403.66 USDT/BTC**. Resultado líquido: **+131.1937 USDT (+1.32% sobre o custo da posição)**. Motivo da saída: `TV_08_SELL`. É a última saída natural lucrativa deste arquivo. Os timestamps identificam os candles; horários intrabar não são inferidos. O percentual é da operação, não do capital inicial.

**Resultado da sessão deste arquivo:** 3 operações encerradas naturalmente, das quais 2 com lucro e 1 com perda. Patrimônio final: **10038.6320 USDT**; retorno líquido da sessão: **+0.39%**; drawdown máximo por fechamentos: **-1.80%**. Liquidação contábil no fim da amostra: **não**. Ocorrências de ambiguidade: **0**. O patrimônio e o retorno incluem eventuais liquidações contábeis.

### Resultado do teste contínuo do histórico completo

O teste contínuo (sem reposição de caixa, distinto da sessão do exemplo com aquecimento) teve **627 operações encerradas naturalmente**, sendo **208 lucrativas** e **419 com perda**. Retorno líquido da carteira no período completo, incluindo liquidações contábeis: **+103.10%**; drawdown máximo por fechamentos: **-70.06%**. Os valores não são comparáveis a um teste com empréstimo/short. Houve **0 ocorrências registradas de ambiguidade**. Uma operação selecionada positiva pode coexistir com retorno total negativo.

**Limitação do método:** Escolher ATR, True Range ou H-L muda o canal. O teste contínuo acima preserva o multiplicador histórico de 1,5, a alocação de 95%, o slippage de 0,05% por lado e o passo de 0,00001 BTC; não foi recalculado com a configuração da sessão atual.

### Arquivos para conferir

- [Snapshot da análise de indicadores — JSON](fontes/08-keltner-analise.json)
- [Análise reproduzida: Keltner e ATR — JSON compactado](calculos/08-keltner-channels-strategy-warmup-240-analise.json.gz)
- [Snapshot do backtest da sessão — JSON](fontes/08-keltner-sessao.json)
- [Candles do exemplo com 240 barras de aquecimento — JSON Binance de 12 campos](data/08-keltner-channels-strategy-klines-warmup-240.json)
- [Exemplo recalculado e séries desenhadas — JSON](data/08-keltner-channels-strategy-warmup-240-exemplo.json)
- [Cálculos completos da sessão com aquecimento — JSON compactado](calculos/08-keltner-channels-strategy-warmup-240-completo.json.gz)
- [Parâmetros e política do exemplo atual — JSON](calculos/08-keltner-channels-strategy-warmup-240-parametros.json)
- [Parâmetros do teste contínuo histórico — JSON](calculos/08-keltner-channels-strategy-parametros.json)
- [Busca trimestral da edição histórica — JSON](calculos/08-keltner-channels-strategy-busca.json)
- [Cálculos da sessão trimestral histórica](calculos/busca-trimestral/08-keltner-channels-strategy/2026Q4-completo.json.gz)
- [Teste contínuo histórico: cálculos, sinais, ordens, operações e patrimônio — JSON compactado](calculos/08-keltner-channels-strategy-completo.json.gz)
- [Operações do teste contínuo histórico — CSV](calculos/08-keltner-channels-strategy-operacoes.csv)
- [Patrimônio do teste contínuo histórico por candle — CSV compactado](calculos/08-keltner-channels-strategy-patrimonio.csv.gz)
- [Fonte oficial da estratégia](https://www.tradingview.com/support/solutions/43000644929-keltner-channels-strategy/)

[Voltar ao índice](#indice)

<a id="estrategia-09"></a>
## 09 — MACD strategy

**Código cadastrado no CandleLab:** `TV_MACD@1`.

**Categoria:** Cruzamento de impulso suavizado · **Dados:** BTC/USDT Spot, 1h, Binance real.

### Ideia e regras de referência

Usa a mudança de sinal do histograma MACD, equivalente ao cruzamento entre linha MACD e sinal. Não exige que a própria linha MACD cruze zero.

- **Compra:** Histograma passa de negativo para positivo.
- **Short na referência:** Histograma passa de positivo para negativo.
- **Saída e gestão na referência:** O evento contrário pode encerrar e inverter a posição.

Na simulação Spot deste pacote, short significa **vender o BTC já comprado e aguardar**. Não há empréstimo nem posição vendida. A documentação de referência acima pode descrever inversões long/short que esta adaptação não executa.

### Parâmetros usados

| Parâmetro | Valor utilizado |
|---|---|
| warmup_bars | `240` |
| fast | `12` |
| slow | `26` |
| signal | `9` |
| Indicador de referência | `MACD@3`, inicialização `first_close` |
| Alocação | Todo o caixa disponível, incluindo a taxa de compra |
| Taxa por lado | `0.001` |
| Slippage por lado | `0` |
| Política final | `keep_open` |
| Passo de quantidade (BTC; política do motor) | `0.000001` |

**Cálculo do exemplo:** MACD12/26 com sinal EMA9 e inicialização no primeiro fechamento; histograma cruza zero.

**Execução e adaptações:** confirma o cruzamento do histograma no fechamento e executa a mercado na abertura seguinte. Usa todo o caixa disponível, reservando a taxa de compra; taxa de 0,10% por lado, slippage zero e passo de 0,000001 BTC. Política final `keep_open`: a segunda compra permanece aberta e é avaliada pelo último fechamento; não há venda forçada nem taxa de venda final.

### Exemplo gráfico com dados reais

**Intervalos do exemplo — BTC/USDT, candles de 1h (UTC):**

| Trecho | Início (UTC) | Fim (UTC) | Candles |
|---|---|---|---:|
| Aquecimento | 2026-11-10 13:00 | 2026-11-20 12:00 | 240 |
| Período de negociação | 2026-11-20 13:00 | 2026-11-23 00:00 | 60 |
| Intervalo completo, incluindo aquecimento | 2026-11-10 13:00 | 2026-11-23 00:00 | 300 |

Intervalos, parâmetros e resultados reproduzidos em **13/12/2026** conforme o [backtest indicado](http://localhost:5173/#/sessions/c65af0eb62674fa08d448252a8a9b3d0?run=ecde2f6f0d8c46e4af7b8fb235751ff7) (`ecde2f6f0d8c46e4af7b8fb235751ff7`). Os 300 candles, o resumo, os 8 eventos e as séries de patrimônio e indicadores coincidem com o processamento. A [análise de indicadores](http://localhost:5173/#/sessions/c65af0eb62674fa08d448252a8a9b3d0?run=c461913161f04abdb40bf808949b89f8) (`c461913161f04abdb40bf808949b89f8`) usa `MACD@3`, com períodos 12/26/9 e inicialização `first_close`. Cada processamento foi reproduzido exatamente com suas séries nativas. A maior diferença observada entre suas séries é de aproximadamente **3.7560E-25 USDT**, por diferenças de precisão decimal; a tolerância absoluta de conferência é `1e-24 USDT`. As séries originais de ambos foram preservadas. Os intervalos já publicados permanecem corretos.

[Importar candles do exemplo com 240 barras de aquecimento — JSON Binance](data/09-macd-strategy-klines-warmup-240.json).

![MACD strategy — candles reais BTC/USDT 1h e execução simulada](images/09-macd-strategy-warmup-240.png)

**Exemplo lucrativo recalculado na janela com aquecimento:** compra no candle de **2026-11-21T09:00:00Z**, por **57805.51 USDT/BTC**; venda no candle de **2026-11-22T04:00:00Z**, por **59359.99 USDT/BTC**. Resultado líquido: **+248.3981 USDT (+2.48% sobre o custo da posição)**. Motivo da saída: `TV_09_SELL`. É a última saída natural lucrativa deste arquivo. Os timestamps identificam os candles; horários intrabar não são inferidos. O percentual é da operação, não do capital inicial.

**Resultado da sessão deste arquivo:** 1 operação encerrada naturalmente, com lucro e nenhuma perda. Patrimônio final: **10276.4087 USDT**; retorno líquido da sessão: **+2.76%**; drawdown máximo por fechamentos: **-2.79%**. Liquidação contábil no fim da amostra: **não**. Ocorrências de ambiguidade: **0**. O patrimônio inclui **0.06088005 USDT de caixa** e **0.167500 BTC** avaliados em **10276.3478 USDT** no último fechamento. Lucro realizado: **+248.3981 USDT**; resultado não realizado da posição aberta: **+28.0105 USDT**. A posição aberta foi comprada no candle de **2026-11-22T10:00:00Z** e não conta como operação encerrada nem como vencedora selecionada.

### Resultado do teste contínuo do histórico completo

O teste contínuo (sem reposição de caixa, distinto da sessão do exemplo com aquecimento) teve **2845 operações encerradas naturalmente**, sendo **863 lucrativas** e **1982 com perda**. Retorno líquido da carteira no período completo, incluindo liquidações contábeis: **-99.81%**; drawdown máximo por fechamentos: **-99.89%**. Os valores não são comparáveis a um teste com empréstimo/short. Houve **0 ocorrências registradas de ambiguidade**. Uma operação selecionada positiva pode coexistir com retorno total negativo.

**Limitação do método:** O padrão 12/26/9 mede barras do intervalo escolhido, não necessariamente dias. Lateralizações podem gerar várias inversões e custos elevados. O teste contínuo acima preserva a alocação histórica de 95%, o slippage de 0,05% por lado, o passo de 0,00001 BTC e suas liquidações contábeis; não foi recalculado com a política da sessão atual.

### Arquivos para conferir

- [Snapshot da análise de indicadores — JSON](fontes/09-macd-analise.json)
- [Análise reproduzida: MACD, sinal e histograma — JSON compactado](calculos/09-macd-strategy-warmup-240-analise.json.gz)
- [Snapshot do backtest da sessão — JSON](fontes/09-macd-sessao.json)
- [Candles do exemplo com 240 barras de aquecimento — JSON Binance de 12 campos](data/09-macd-strategy-klines-warmup-240.json)
- [Exemplo recalculado e séries desenhadas — JSON](data/09-macd-strategy-warmup-240-exemplo.json)
- [Cálculos completos da sessão com aquecimento — JSON compactado](calculos/09-macd-strategy-warmup-240-completo.json.gz)
- [Parâmetros e política do exemplo atual — JSON](calculos/09-macd-strategy-warmup-240-parametros.json)
- [Parâmetros do teste contínuo histórico — JSON](calculos/09-macd-strategy-parametros.json)
- [Busca trimestral da edição histórica — JSON](calculos/09-macd-strategy-busca.json)
- [Cálculos da sessão trimestral histórica](calculos/busca-trimestral/09-macd-strategy/2026Q4-completo.json.gz)
- [Teste contínuo histórico: cálculos, sinais, ordens, operações e patrimônio — JSON compactado](calculos/09-macd-strategy-completo.json.gz)
- [Operações do teste contínuo histórico — CSV](calculos/09-macd-strategy-operacoes.csv)
- [Patrimônio do teste contínuo histórico por candle — CSV compactado](calculos/09-macd-strategy-patrimonio.csv.gz)
- [Fonte oficial da estratégia](https://www.tradingview.com/support/solutions/43000644943-macd-strategy/)

[Voltar ao índice](#indice)

<a id="estrategia-10"></a>
## 10 — Momentum strategy

**Código cadastrado no CandleLab:** `TV_MOMENTUM_STOP@1`.

**Categoria:** Impulso e sua aceleração · **Dados:** BTC/USDT Spot, 1h, Binance real.

### Ideia e regras de referência

Considera M=C-C de N barras atrás e a variação desse momentum. Exige concordância entre sinal e aceleração.

- **Compra:** M>0 e M-M anterior>0: arma stop de entrada em H+um tick.
- **Short na referência:** M<0 e M-M anterior<0: arma stop de entrada em L-um tick.
- **Saída e gestão na referência:** Cancela a ordem pendente se a condição deixa de valer; isso não significa fechar uma posição já existente. O gráfico deste exemplo mostra os stops e as execuções do processamento.

Na simulação Spot deste pacote, short significa **vender o BTC já comprado e aguardar**. Não há empréstimo nem posição vendida. A documentação de referência acima pode descrever inversões long/short que esta adaptação não executa.

### Parâmetros usados

| Parâmetro | Valor utilizado |
|---|---|
| warmup_bars | `240` |
| tick | `0.01` |
| period | `24` |
| Indicador de referência | `MOMENTUM@1`, período `24` |
| Alocação | Todo o caixa disponível, incluindo a taxa de compra |
| Taxa por lado | `0.001` |
| Slippage por lado | `0` |
| Política final | `keep_open` |
| Passo de quantidade (BTC; política do motor) | `0.000001` |

**Cálculo do exemplo:** Mₜ=Cₜ−Cₜ₋₂₄ e Aₜ=Mₜ−Mₜ₋₁. Compra exige Mₜ>0 e Aₜ>0; venda exige Mₜ<0 e Aₜ<0.

**Execução e adaptações:** calcula momentum de 24 períodos e sua aceleração no fechamento. Quando a condição vale, arma stop comprador em H+0,01 ou vendedor em L−0,01, válido somente na barra seguinte; os níveis vêm do candle do sinal. Na compra, executa ao maior valor entre abertura e stop; na venda, ao menor, se o nível for alcançado. Uma ordem não tocada expira; uma nova ordem depende da condição no próximo fechamento. Usa todo o caixa disponível, reservando a taxa de compra; taxa de 0,10% por lado, slippage zero e passo de 0,000001 BTC. Sem execuções nas 240 barras de aquecimento. Política final `keep_open`, sem posição aberta no fim. As duas execuções ocorreram intrabar, com horário desconhecido (`INTRABAR_UNKNOWN`); o timestamp identifica o candle e não o instante do negócio. A última tentativa de compra não executou (`STOP_NOT_TOUCHED`).

### Exemplo gráfico com dados reais

**Intervalos do exemplo — BTC/USDT, candles de 1h (UTC):**

| Trecho | Início (UTC) | Fim (UTC) | Candles |
|---|---|---|---:|
| Aquecimento | 2026-11-12 03:00 | 2026-11-22 02:00 | 240 |
| Período de negociação | 2026-11-22 03:00 | 2026-11-24 15:00 | 61 |
| Intervalo completo, incluindo aquecimento | 2026-11-12 03:00 | 2026-11-24 15:00 | 301 |

Intervalos, parâmetros e resultados reproduzidos em **13/12/2026** conforme o [backtest indicado](http://localhost:5173/#/sessions/05748fad5c08450cad11217f27d3624b?run=8af0e447956c4aa1b8ce32f458a07148) (`8af0e447956c4aa1b8ce32f458a07148`). Os 301 candles, o resumo, os 6 eventos e as séries de patrimônio e indicadores coincidem com o processamento. A [análise de indicadores](http://localhost:5173/#/sessions/05748fad5c08450cad11217f27d3624b?run=07f36411109243639aafbb87053c1e4b) (`07f36411109243639aafbb87053c1e4b`) usa `MOMENTUM@1`, com período 24; o momentum e sua aceleração coincidem exatamente com as séries da estratégia nas 301 observações. Os intervalos já publicados permanecem corretos.

[Importar candles do exemplo com 240 barras de aquecimento — JSON Binance](data/10-momentum-strategy-klines-warmup-240.json).

![Momentum strategy — candles reais BTC/USDT 1h e execução simulada](images/10-momentum-strategy-warmup-240.png)

**Exemplo lucrativo recalculado na janela com aquecimento:** compra no candle de **2026-11-22T04:00:00Z**, por **59606.30 USDT/BTC**; venda no candle de **2026-11-24T00:00:00Z**, por **61144.42 USDT/BTC**. Resultado líquido: **+237.5497 USDT (+2.38% sobre o custo da posição)**. Motivo da saída: `TV_10_STOP_SELL`. É a última saída natural lucrativa deste arquivo. Os timestamps identificam os candles; horários intrabar não são inferidos. O percentual é da operação, não do capital inicial.

**Resultado da sessão deste arquivo:** 1 operação encerrada naturalmente, com lucro e nenhuma perda. Patrimônio final: **10237.5497 USDT**; retorno líquido da sessão: **+2.38%**; drawdown máximo por fechamentos: **-4.32%**. Liquidação contábil no fim da amostra: **não**. Ocorrências de ambiguidade: **0**. O saldo final está integralmente em caixa; não houve liquidação forçada.

### Resultado do teste contínuo do histórico completo

O teste contínuo (sem reposição de caixa, distinto da sessão do exemplo com aquecimento) teve **3221 operações encerradas naturalmente**, sendo **755 lucrativas** e **2466 com perda**. Retorno líquido da carteira no período completo, incluindo liquidações contábeis: **-99.93%**; drawdown máximo por fechamentos: **-99.96%**. Os valores não são comparáveis a um teste com empréstimo/short. Houve **0 ocorrências registradas de ambiguidade**. Uma operação selecionada positiva pode coexistir com retorno total negativo.

**Limitação do método:** Momentum positivo isolado não basta. Os parâmetros e a mecânica de ordens precisam ser conferidos ao reproduzir o built-in. O teste contínuo acima preserva o momentum de 12 períodos, a alocação histórica de 95%, o slippage de 0,05% por lado e o passo de 0,00001 BTC; não foi recalculado com a política da sessão atual.

### Arquivos para conferir

- [Snapshot da análise de indicadores — JSON](fontes/10-momentum-analise.json)
- [Análise reproduzida: momentum e aceleração — JSON compactado](calculos/10-momentum-strategy-warmup-240-analise.json.gz)
- [Snapshot do backtest da sessão — JSON](fontes/10-momentum-sessao.json)
- [Candles do exemplo com 240 barras de aquecimento — JSON Binance de 12 campos](data/10-momentum-strategy-klines-warmup-240.json)
- [Exemplo recalculado e séries desenhadas — JSON](data/10-momentum-strategy-warmup-240-exemplo.json)
- [Cálculos completos da sessão com aquecimento — JSON compactado](calculos/10-momentum-strategy-warmup-240-completo.json.gz)
- [Parâmetros e política do exemplo atual — JSON](calculos/10-momentum-strategy-warmup-240-parametros.json)
- [Parâmetros do teste contínuo histórico — JSON](calculos/10-momentum-strategy-parametros.json)
- [Busca trimestral da edição histórica — JSON](calculos/10-momentum-strategy-busca.json)
- [Cálculos da sessão trimestral histórica](calculos/busca-trimestral/10-momentum-strategy/2026Q4-completo.json.gz)
- [Teste contínuo histórico: cálculos, sinais, ordens, operações e patrimônio — JSON compactado](calculos/10-momentum-strategy-completo.json.gz)
- [Operações do teste contínuo histórico — CSV](calculos/10-momentum-strategy-operacoes.csv)
- [Patrimônio do teste contínuo histórico por candle — CSV compactado](calculos/10-momentum-strategy-patrimonio.csv.gz)
- [Fonte oficial da estratégia](https://www.tradingview.com/support/solutions/43000599883-momentum-strategy/)

[Voltar ao índice](#indice)

<a id="estrategia-11"></a>
## 11 — Moving average crossover

**Código cadastrado no CandleLab:** `TV_MA_CONFIRMATION@1`.

**Categoria:** Preço versus uma média · **Dados:** BTC/USDT Spot, 1h, Binance real.

### Ideia e regras de referência

Apesar do nome, esta estratégia compara o preço com uma única média. O artigo correspondente é MovingAvg Cross.

- **Compra:** Fechamento permanece acima da média pelo número configurado de barras de confirmação.
- **Short na referência:** Fechamento permanece abaixo da média pelo mesmo critério de confirmação.
- **Saída e gestão na referência:** O lado confirmado contrário pode inverter a posição.

Na simulação Spot deste pacote, short significa **vender o BTC já comprado e aguardar**. Não há empréstimo nem posição vendida. A documentação de referência acima pode descrever inversões long/short que esta adaptação não executa.

### Parâmetros usados

| Parâmetro | Valor utilizado |
|---|---|
| warmup_bars | `240` |
| period | `9` |
| confirmations | `3` |
| Indicador de referência | `SMA@1`, período `9` |
| Alocação | Todo o caixa disponível, incluindo a taxa de compra |
| Taxa por lado | `0.001` |
| Slippage por lado | `0` |
| Política final | `keep_open` |
| Passo de quantidade (BTC; política do motor) | `0.000001` |

**Cálculo do exemplo:** SMA9 e contadores de fechamentos consecutivos acima ou abaixo da média; confirmação a partir de três barras. Igualdade com a SMA ou média indisponível zera ambos os contadores.

**Execução e adaptações:** confirma três ou mais fechamentos consecutivos acima da SMA9 para comprar ou abaixo dela para vender e executa a mercado na abertura seguinte. Usa todo o caixa disponível, reservando a taxa de compra; taxa de 0,10% por lado, slippage zero e passo de 0,000001 BTC. Política final `keep_open`: a terceira compra permanece aberta e é avaliada pelo último fechamento; não há venda forçada nem taxa de venda final.

### Exemplo gráfico com dados reais

**Intervalos do exemplo — BTC/USDT, candles de 1h (UTC):**

| Trecho | Início (UTC) | Fim (UTC) | Candles |
|---|---|---|---:|
| Aquecimento | 2026-11-10 13:00 | 2026-11-20 12:00 | 240 |
| Período de negociação | 2026-11-20 13:00 | 2026-11-22 23:00 | 59 |
| Intervalo completo, incluindo aquecimento | 2026-11-10 13:00 | 2026-11-22 23:00 | 299 |

Intervalos, parâmetros e resultados reproduzidos em **14/12/2026** conforme o [backtest indicado](http://localhost:5173/#/sessions/b19953964b2d4edcb8945cc82f46fd00?run=06fe9b7f712746838354188452a4d972) (`06fe9b7f712746838354188452a4d972`). Os 299 candles, o resumo, os 80 eventos e as séries de patrimônio e indicadores coincidem com o processamento. A [análise de indicadores](http://localhost:5173/#/sessions/b19953964b2d4edcb8945cc82f46fd00?run=8f8bc3d2e6094d88886ad86cefa6489c) (`8f8bc3d2e6094d88886ad86cefa6489c`) usa `SMA@1`, com período 9; a média coincide exatamente com a série da estratégia nas 299 observações, incluindo os valores indisponíveis no início. Os contadores de confirmação são derivados da comparação entre cada fechamento e sua SMA9, sem pertencer à análise independente. Os intervalos já publicados permanecem corretos.

[Importar candles do exemplo com 240 barras de aquecimento — JSON Binance](data/11-moving-average-crossover-klines-warmup-240.json).

![Moving average crossover — candles reais BTC/USDT 1h e execução simulada](images/11-moving-average-crossover-warmup-240.png)

**Exemplo lucrativo recalculado na janela com aquecimento:** compra no candle de **2026-11-21T09:00:00Z**, por **57805.51 USDT/BTC**; venda no candle de **2026-11-22T03:00:00Z**, por **59498.57 USDT/BTC**. Resultado líquido: **+272.3237 USDT (+2.72% sobre o custo da posição)**. Motivo da saída: `TV_11_SELL`. É a última saída natural lucrativa deste arquivo. Os timestamps identificam os candles; horários intrabar não são inferidos. O percentual é da operação, não do capital inicial.

**Resultado da sessão deste arquivo:** 2 operações encerradas naturalmente, das quais 1 com lucro e 1 com perda. Patrimônio final: **10244.2374 USDT**; retorno líquido da sessão: **+2.44%**; drawdown máximo por fechamentos: **-2.27%**. Liquidação contábil no fim da amostra: **não**. Ocorrências de ambiguidade: **0**. O patrimônio inclui **0.01913468 USDT de caixa** e **0.167195 BTC** avaliados em **10244.2182 USDT** no último fechamento. Lucro realizado: **+228.3747 USDT**; resultado não realizado da posição aberta: **+15.8626 USDT**. A posição aberta foi comprada no candle de **2026-11-22T23:00:00Z** e não conta como operação encerrada nem como vencedora selecionada.

### Resultado do teste contínuo do histórico completo

O teste contínuo (sem reposição de caixa, distinto da sessão do exemplo com aquecimento) teve **3104 operações encerradas naturalmente**, sendo **848 lucrativas** e **2256 com perda**. Retorno líquido da carteira no período completo, incluindo liquidações contábeis: **-99.95%**; drawdown máximo por fechamentos: **-99.97%**. Os valores não são comparáveis a um teste com empréstimo/short. Houve **0 ocorrências registradas de ambiguidade**. Uma operação selecionada positiva pode coexistir com retorno total negativo.

**Limitação do método:** Não confundir com Two moving averages crossover. O teste contínuo acima preserva a alocação histórica de 95%, o slippage de 0,05% por lado, o passo de 0,00001 BTC e suas liquidações contábeis; não foi recalculado com a política da sessão atual.

### Arquivos para conferir

- [Snapshot da análise de indicadores — JSON](fontes/11-moving-average-analise.json)
- [Análise reproduzida: SMA9 — JSON compactado](calculos/11-moving-average-crossover-warmup-240-analise.json.gz)
- [Snapshot do backtest da sessão — JSON](fontes/11-moving-average-sessao.json)
- [Candles do exemplo com 240 barras de aquecimento — JSON Binance de 12 campos](data/11-moving-average-crossover-klines-warmup-240.json)
- [Exemplo recalculado e séries desenhadas — JSON](data/11-moving-average-crossover-warmup-240-exemplo.json)
- [Cálculos completos da sessão com aquecimento — JSON compactado](calculos/11-moving-average-crossover-warmup-240-completo.json.gz)
- [Parâmetros e política do exemplo atual — JSON](calculos/11-moving-average-crossover-warmup-240-parametros.json)
- [Parâmetros do teste contínuo histórico — JSON](calculos/11-moving-average-crossover-parametros.json)
- [Busca trimestral da edição histórica — JSON](calculos/11-moving-average-crossover-busca.json)
- [Cálculos da sessão trimestral histórica](calculos/busca-trimestral/11-moving-average-crossover/2026Q4-completo.json.gz)
- [Teste contínuo histórico: cálculos, sinais, ordens, operações e patrimônio — JSON compactado](calculos/11-moving-average-crossover-completo.json.gz)
- [Operações do teste contínuo histórico — CSV](calculos/11-moving-average-crossover-operacoes.csv)
- [Patrimônio do teste contínuo histórico por candle — CSV compactado](calculos/11-moving-average-crossover-patrimonio.csv.gz)
- [Fonte oficial da estratégia](https://www.tradingview.com/support/solutions/43000599885-movingavg-cross/)

[Voltar ao índice](#indice)

<a id="estrategia-12"></a>
## 12 — Outside bar strategy

**Código cadastrado no CandleLab:** `TV_OUTSIDE_BAR@1`.

**Categoria:** Expansão da amplitude do candle · **Dados:** BTC/USDT Spot, 1h, Binance real.

### Ideia e regras de referência

Identifica uma barra que engloba estritamente a anterior: H>H anterior e L<L anterior. A cor do candle determina a direção.

- **Compra:** Outside bar com C>O solicita compra.
- **Short na referência:** Outside bar com C<O solicita short.
- **Saída e gestão na referência:** O sinal contrário pode inverter a posição. O método não fornece por si só um stop ou alvo fixo.

Na simulação Spot deste pacote, short significa **vender o BTC já comprado e aguardar**. Não há empréstimo nem posição vendida. A documentação de referência acima pode descrever inversões long/short que esta adaptação não executa.

### Parâmetros usados

| Parâmetro | Valor utilizado |
|---|---|
| warmup_bars | `240` |
| Regra fixa do executor | H>H anterior e L<L anterior; compra verde, venda vermelha; doji sem sinal |
| Alocação | Todo o caixa disponível, reservando a taxa de compra |
| Taxa por lado | `0.001` |
| Slippage por lado | `0` |
| Política final | `keep_open` |
| Passo de quantidade (BTC; política do motor) | `0.000001` |

**Cálculo do exemplo:** Outside estrito H>H anterior e L<L anterior; direção pela cor.

**Execução e adaptações:** identifica o outside bar no fechamento e executa a ordem a mercado na abertura seguinte. Usa o englobamento estrito de máxima e mínima, sem exigir rompimento posterior. Usa todo o caixa disponível, reservando a taxa de compra; taxa de 0,10% por lado, slippage zero e passo de 0,000001 BTC. Política final `keep_open`; não houve posição aberta no fim da janela. O último sinal vendedor foi ignorado porque a posição já estava zerada (`NO_POSITION`).

### Exemplo gráfico com dados reais

**Intervalos do exemplo — BTC/USDT, candles de 1h (UTC):**

| Trecho | Início (UTC) | Fim (UTC) | Candles |
|---|---|---|---:|
| Aquecimento | 2026-11-12 01:00 | 2026-11-22 00:00 | 240 |
| Período de negociação | 2026-11-22 01:00 | 2026-11-24 08:00 | 56 |
| Intervalo completo, incluindo aquecimento | 2026-11-12 01:00 | 2026-11-24 08:00 | 296 |

Intervalos, parâmetros e execuções reproduzidos em **14/12/2026** conforme o [processamento da sessão Outside bar](http://localhost:5173/#/sessions/711db5b6d48240e1941103a02b96bd2f?run=ee0d79cd06554c89ad23aef9e9533edd) (`ee0d79cd06554c89ad23aef9e9533edd`). O resumo e os 10 eventos do recálculo coincidem com o [snapshot da sessão](fontes/12-outside-bar-sessao.json). Os 296 candles e seus intervalos coincidem com o arquivo já publicado; o recálculo usa a execução a mercado, a alocação, os custos e o passo de quantidade da sessão.

[Importar candles do exemplo com 240 barras de aquecimento — JSON Binance](data/12-outside-bar-strategy-klines-warmup-240.json).

![Outside bar strategy — candles reais BTC/USDT 1h e execução simulada](images/12-outside-bar-strategy-warmup-240.png)

**Exemplo lucrativo recalculado na janela com aquecimento:** compra no candle de **2026-11-22T21:00:00Z**, por **60916.86 USDT/BTC**; venda no candle de **2026-11-23T12:00:00Z**, por **61426.01 USDT/BTC**. Resultado líquido: **+63.4340 USDT (+0.63% sobre o custo da posição)**. Motivo da saída: `TV_12_SELL`. É a última saída natural lucrativa deste arquivo. Os timestamps identificam os candles; horários intrabar não são inferidos. O percentual é da operação, não do capital inicial.

**Resultado da sessão deste arquivo:** 1 operação encerrada naturalmente, com lucro e nenhuma perda. Patrimônio final: **10063.4340 USDT**; retorno líquido da sessão: **+0.63%**; drawdown máximo por fechamentos: **-1.20%**. Liquidação contábil no fim da amostra: **não**. Ocorrências de ambiguidade: **0**. O saldo final está integralmente em caixa; não houve liquidação forçada.

### Resultado do teste contínuo do histórico completo

O teste contínuo (sem reposição de caixa, distinto da sessão do exemplo com aquecimento) teve **1842 operações encerradas naturalmente**, sendo **642 lucrativas** e **1200 com perda**. Retorno líquido da carteira no período completo, incluindo liquidações contábeis: **-99.39%**; drawdown máximo por fechamentos: **-99.73%**. Os valores não são comparáveis a um teste com empréstimo/short. Houve **0 ocorrências registradas de ambiguidade**. Uma operação selecionada positiva pode coexistir com retorno total negativo.

**Limitação do método:** Candle amplo pode refletir disputa e volatilidade, sem continuação garantida. Considerar somente o corpo, como em um engolfo, é outro padrão. O teste contínuo acima preserva a alocação histórica de 95%, o slippage de 0,05% por lado e o passo de 0,00001 BTC; não foi recalculado com a política da sessão atual.

### Arquivos para conferir

- [Snapshot do backtest da sessão — JSON](fontes/12-outside-bar-sessao.json)
- [Candles do exemplo com 240 barras de aquecimento — JSON Binance de 12 campos](data/12-outside-bar-strategy-klines-warmup-240.json)
- [Exemplo recalculado e séries desenhadas — JSON](data/12-outside-bar-strategy-warmup-240-exemplo.json)
- [Cálculos completos da sessão com aquecimento — JSON compactado](calculos/12-outside-bar-strategy-warmup-240-completo.json.gz)
- [Parâmetros e política do exemplo atual — JSON](calculos/12-outside-bar-strategy-warmup-240-parametros.json)
- [Parâmetros do teste contínuo histórico — JSON](calculos/12-outside-bar-strategy-parametros.json)
- [Busca trimestral da edição histórica — JSON](calculos/12-outside-bar-strategy-busca.json)
- [Cálculos da sessão trimestral histórica](calculos/busca-trimestral/12-outside-bar-strategy/2026Q4-completo.json.gz)
- [Teste contínuo histórico: cálculos, sinais, ordens, operações e patrimônio — JSON compactado](calculos/12-outside-bar-strategy-completo.json.gz)
- [Operações do teste contínuo histórico — CSV](calculos/12-outside-bar-strategy-operacoes.csv)
- [Patrimônio do teste contínuo histórico por candle — CSV compactado](calculos/12-outside-bar-strategy-patrimonio.csv.gz)
- [Fonte oficial da estratégia](https://www.tradingview.com/support/solutions/43000599887-outside-bar-strategy/)

[Voltar ao índice](#indice)

<a id="estrategia-13"></a>
## 13 — Parabolic SAR strategy

**Código cadastrado no CandleLab:** `TV_PARABOLIC_SAR@1`.

**Categoria:** Mudança de estado do SAR · **Dados:** BTC/USDT Spot, 1h, Binance real.

### Ideia e regras de referência

Usa a passagem dos pontos do Parabolic SAR de um lado do preço para o outro. O fator de aceleração ajusta a evolução dos pontos.

- **Compra:** SAR muda de acima para abaixo do preço.
- **Short na referência:** SAR muda de abaixo para acima do preço.
- **Saída e gestão na referência:** O sinal contrário gera a mudança de lado da estratégia.

Na simulação Spot deste pacote, short significa **vender o BTC já comprado e aguardar**. Não há empréstimo nem posição vendida. A documentação de referência acima pode descrever inversões long/short que esta adaptação não executa.

### Parâmetros usados

| Parâmetro | Valor utilizado |
|---|---|
| warmup_bars | `240` |
| start | `0.02` |
| increment | `0.02` |
| maximum | `0.2` |
| Indicador de referência | `PARABOLIC_SAR@1`, estado inicial de alta (+1) |
| Alocação | Todo o caixa disponível, incluindo a taxa de compra |
| Taxa por lado | `0.001` |
| Slippage por lado | `0` |
| Política final | `keep_open` |
| Passo de quantidade (BTC; política do motor) | `0.000001` |

**Cálculo do exemplo:** Parabolic SAR com aceleração inicial 0,02, incremento 0,02 e máximo 0,20; estado inicial de alta, SAR inicial na mínima e extremo inicial na máxima do primeiro candle.

**Execução e adaptações:** confirma no fechamento a mudança de lado do preço contra o SAR: compra quando Cₜ>SARₜ e Cₜ₋₁≤SARₜ₋₁; vende quando Cₜ<SARₜ e Cₜ₋₁≥SARₜ₋₁. Executa a mercado na abertura seguinte, sem usar o ponto SAR como preço de execução ou stop intrabar. Usa todo o caixa disponível, reservando a taxa de compra; taxa de 0,10% por lado, slippage zero e passo de 0,000001 BTC. Política final `keep_open`, sem posição aberta no fim e sem venda forçada.

### Exemplo gráfico com dados reais

**Intervalos do exemplo — BTC/USDT, candles de 1h (UTC):**

| Trecho | Início (UTC) | Fim (UTC) | Candles |
|---|---|---|---:|
| Aquecimento | 2026-11-11 14:00 | 2026-11-21 13:00 | 240 |
| Período de negociação | 2026-11-21 14:00 | 2026-11-24 14:00 | 73 |
| Intervalo completo, incluindo aquecimento | 2026-11-11 14:00 | 2026-11-24 14:00 | 313 |

Intervalos, parâmetros e resultados reproduzidos em **14/12/2026** conforme o [backtest indicado](http://localhost:5173/#/sessions/8e773035b69448e487f18382bca17d00?run=75b11932cd41458f8918b687b780f933) (`75b11932cd41458f8918b687b780f933`). Os 313 candles, o resumo, os 6 eventos e as séries de patrimônio e indicadores coincidem com o processamento. A [análise de indicadores](http://localhost:5173/#/sessions/8e773035b69448e487f18382bca17d00?run=fd8f909b34f149009adb562aebe6b02b) (`fd8f909b34f149009adb562aebe6b02b`) usa `PARABOLIC_SAR@1`, com aceleração inicial 0,02, incremento 0,02 e máximo 0,20; o SAR coincide exatamente com a série da estratégia nas 313 observações. O estado de alta (+1) ou baixa (−1) exportado pela análise é uma informação complementar do indicador, preservada no anexo; não representa uma ordem. Os intervalos já publicados permanecem corretos.

[Importar candles do exemplo com 240 barras de aquecimento — JSON Binance](data/13-parabolic-sar-strategy-klines-warmup-240.json).

![Parabolic SAR strategy — candles reais BTC/USDT 1h e execução simulada](images/13-parabolic-sar-strategy-warmup-240.png)

**Exemplo lucrativo recalculado na janela com aquecimento:** compra no candle de **2026-11-22T10:00:00Z**, por **61122.98 USDT/BTC**; venda no candle de **2026-11-23T18:00:00Z**, por **61674.17 USDT/BTC**. Resultado líquido: **+70.0170 USDT (+0.70% sobre o custo da posição)**. Motivo da saída: `TV_13_SELL`. É a última saída natural lucrativa deste arquivo. Os timestamps identificam os candles; horários intrabar não são inferidos. O percentual é da operação, não do capital inicial.

**Resultado da sessão deste arquivo:** 1 operação encerrada naturalmente, com lucro e nenhuma perda. Patrimônio final: **10070.0170 USDT**; retorno líquido da sessão: **+0.70%**; drawdown máximo por fechamentos: **-3.49%**. Liquidação contábil no fim da amostra: **não**. Ocorrências de ambiguidade: **0**. O saldo final está integralmente em caixa; não houve liquidação forçada.

### Resultado do teste contínuo do histórico completo

O teste contínuo (sem reposição de caixa, distinto da sessão do exemplo com aquecimento) teve **2646 operações encerradas naturalmente**, sendo **848 lucrativas** e **1798 com perda**. Retorno líquido da carteira no período completo, incluindo liquidações contábeis: **-99.95%**; drawdown máximo por fechamentos: **-99.97%**. Os valores não são comparáveis a um teste com empréstimo/short. Houve **0 ocorrências registradas de ambiguidade**. Uma operação selecionada positiva pode coexistir com retorno total negativo.

**Limitação do método:** Mercado lateral pode produzir muitas reversões. Os pontos são referência do modelo e não asseguram negociação exatamente nesses valores. O teste contínuo acima preserva a alocação histórica de 95%, o slippage de 0,05% por lado, o passo de 0,00001 BTC e suas liquidações contábeis; não foi recalculado com a política da sessão atual.

### Arquivos para conferir

- [Snapshot da análise de indicadores — JSON](fontes/13-parabolic-sar-analise.json)
- [Análise reproduzida: SAR e estado — JSON compactado](calculos/13-parabolic-sar-strategy-warmup-240-analise.json.gz)
- [Snapshot do backtest da sessão — JSON](fontes/13-parabolic-sar-sessao.json)
- [Candles do exemplo com 240 barras de aquecimento — JSON Binance de 12 campos](data/13-parabolic-sar-strategy-klines-warmup-240.json)
- [Exemplo recalculado e séries desenhadas — JSON](data/13-parabolic-sar-strategy-warmup-240-exemplo.json)
- [Cálculos completos da sessão com aquecimento — JSON compactado](calculos/13-parabolic-sar-strategy-warmup-240-completo.json.gz)
- [Parâmetros e política do exemplo atual — JSON](calculos/13-parabolic-sar-strategy-warmup-240-parametros.json)
- [Parâmetros do teste contínuo histórico — JSON](calculos/13-parabolic-sar-strategy-parametros.json)
- [Busca trimestral da edição histórica — JSON](calculos/13-parabolic-sar-strategy-busca.json)
- [Cálculos da sessão trimestral histórica](calculos/busca-trimestral/13-parabolic-sar-strategy/2026Q4-completo.json.gz)
- [Teste contínuo histórico: cálculos, sinais, ordens, operações e patrimônio — JSON compactado](calculos/13-parabolic-sar-strategy-completo.json.gz)
- [Operações do teste contínuo histórico — CSV](calculos/13-parabolic-sar-strategy-operacoes.csv)
- [Patrimônio do teste contínuo histórico por candle — CSV compactado](calculos/13-parabolic-sar-strategy-patrimonio.csv.gz)
- [Fonte oficial da estratégia](https://www.tradingview.com/support/solutions/43000645065-parabolic-sar-strategy/)

[Voltar ao índice](#indice)

<a id="estrategia-14"></a>
## 14 — Pivot extension strategy

**Código cadastrado no CandleLab:** `TV_PIVOT_EXTENSION@1`.

**Categoria:** Reação à confirmação do pivô · **Dados:** BTC/USDT Spot, 1h, Binance real.

### Ideia e regras de referência

Procura extremos locais usando barras à esquerda e à direita. Após a confirmação, opera contra o extremo identificado.

- **Compra:** Confirmação de um fundo local.
- **Short na referência:** Confirmação de um topo local.
- **Saída e gestão na referência:** Um pivô contrário confirmado pode inverter a posição.

Na simulação Spot deste pacote, short significa **vender o BTC já comprado e aguardar**. Não há empréstimo nem posição vendida. A documentação de referência acima pode descrever inversões long/short que esta adaptação não executa.

### Parâmetros usados

| Parâmetro | Valor utilizado |
|---|---|
| warmup_bars | `240` |
| left | `4` |
| right | `7` |
| Indicador de referência | `PIVOTS@1`, esquerda `4`, direita `7` |
| Alocação | Todo o caixa disponível, incluindo a taxa de compra |
| Taxa por lado | `0.001` |
| Slippage por lado | `0` |
| Política final | `keep_open` |
| Passo de quantidade (BTC; política do motor) | `0.000001` |

**Cálculo do exemplo:** pivôs com quatro barras à esquerda e sete à direita, em janela de 12 candles; fundo confirmado compra, topo confirmado vende. O extremo é confirmado somente sete barras depois; empates com o máximo ou mínimo da janela são aceitos pelo indicador.

**Execução e adaptações:** identifica o pivô no fechamento da confirmação e executa a mercado na abertura seguinte, nunca no extremo passado nem ao preço desse extremo. Se topo e fundo confirmarem juntos, compra quando em caixa ou vende quando comprado. Usa todo o caixa disponível, reservando a taxa de compra; taxa de 0,10% por lado, slippage zero e passo de 0,000001 BTC. Política final `keep_open`, sem posição aberta no fim e sem venda forçada.

### Exemplo gráfico com dados reais

**Intervalos do exemplo — BTC/USDT, candles de 1h (UTC):**

| Trecho | Início (UTC) | Fim (UTC) | Candles |
|---|---|---|---:|
| Aquecimento | 2026-11-12 09:00 | 2026-11-22 08:00 | 240 |
| Período de negociação | 2026-11-22 09:00 | 2026-11-24 02:00 | 42 |
| Intervalo completo, incluindo aquecimento | 2026-11-12 09:00 | 2026-11-24 02:00 | 282 |

Intervalos, parâmetros e resultados reproduzidos em **14/12/2026** conforme o [backtest indicado](http://localhost:5173/#/sessions/e12fbb1e3ce247e590aabc50fd46e47d?run=3b0d47fc9b614e0b80671e88a559b880) (`3b0d47fc9b614e0b80671e88a559b880`). Os 282 candles, o resumo, os 12 eventos e as séries de patrimônio e indicadores coincidem com o processamento. A [análise de indicadores](http://localhost:5173/#/sessions/e12fbb1e3ce247e590aabc50fd46e47d?run=c4bc7734e9854d4297465a388abd7cce) (`c4bc7734e9854d4297465a388abd7cce`) usa `PIVOTS@1`, com quatro barras à esquerda e sete à direita; topos e fundos coincidem exatamente com as séries da estratégia nas 282 observações. O campo complementar `pivot_time_ms` identifica a abertura do candle de origem do extremo; o registro da série e as marcações do gráfico ficam no candle da confirmação, sete barras depois. As ordens só executam na abertura seguinte à confirmação. Os intervalos já publicados permanecem corretos.

[Importar candles do exemplo com 240 barras de aquecimento — JSON Binance](data/14-pivot-extension-strategy-klines-warmup-240.json).

![Pivot extension strategy — candles reais BTC/USDT 1h e execução simulada](images/14-pivot-extension-strategy-warmup-240.png)

**Exemplo lucrativo recalculado na janela com aquecimento:** compra no candle de **2026-11-23T02:00:00Z**, por **60873.21 USDT/BTC**; venda no candle de **2026-11-23T11:00:00Z**, por **61430.91 USDT/BTC**. Resultado líquido: **+71.1755 USDT (+0.71% sobre o custo da posição)**. Motivo da saída: `TV_14_SELL`. É a última saída natural lucrativa deste arquivo. Os timestamps identificam os candles; horários intrabar não são inferidos. O percentual é da operação, não do capital inicial.

**Resultado da sessão deste arquivo:** 2 operações encerradas naturalmente, das quais 1 com lucro e 1 com perda. Patrimônio final: **10032.3072 USDT**; retorno líquido da sessão: **+0.32%**; drawdown máximo por fechamentos: **-1.46%**. Liquidação contábil no fim da amostra: **não**. Ocorrências de ambiguidade: **0**. O saldo final está integralmente em caixa; não houve liquidação forçada.

### Resultado do teste contínuo do histórico completo

O teste contínuo (sem reposição de caixa, distinto da sessão do exemplo com aquecimento) teve **3445 operações encerradas naturalmente**, sendo **1179 lucrativas** e **2266 com perda**. Retorno líquido da carteira no período completo, incluindo liquidações contábeis: **-99.95%**; drawdown máximo por fechamentos: **-99.97%**. Os valores não são comparáveis a um teste com empréstimo/short. Houve **0 ocorrências registradas de ambiguidade**. Uma operação selecionada positiva pode coexistir com retorno total negativo.

**Limitação do método:** A detecção atrasa pelo número de barras à direita. O pivô é marcado na confirmação e a ordem executa na abertura seguinte; operar como se o pivô fosse conhecido antes cria viés. O teste contínuo acima preserva quatro barras à esquerda e duas à direita, a alocação histórica de 95%, o slippage de 0,05% por lado, o passo de 0,00001 BTC e suas liquidações contábeis; não foi recalculado com a política da sessão atual.

### Arquivos para conferir

- [Snapshot da análise de indicadores — JSON](fontes/14-pivot-extension-analise.json)
- [Análise reproduzida: pivôs e horário de origem — JSON compactado](calculos/14-pivot-extension-strategy-warmup-240-analise.json.gz)
- [Snapshot do backtest da sessão — JSON](fontes/14-pivot-extension-sessao.json)
- [Candles do exemplo com 240 barras de aquecimento — JSON Binance de 12 campos](data/14-pivot-extension-strategy-klines-warmup-240.json)
- [Exemplo recalculado e séries desenhadas — JSON](data/14-pivot-extension-strategy-warmup-240-exemplo.json)
- [Cálculos completos da sessão com aquecimento — JSON compactado](calculos/14-pivot-extension-strategy-warmup-240-completo.json.gz)
- [Parâmetros e política do exemplo atual — JSON](calculos/14-pivot-extension-strategy-warmup-240-parametros.json)
- [Parâmetros do teste contínuo histórico — JSON](calculos/14-pivot-extension-strategy-parametros.json)
- [Busca trimestral da edição histórica — JSON](calculos/14-pivot-extension-strategy-busca.json)
- [Cálculos da sessão trimestral histórica](calculos/busca-trimestral/14-pivot-extension-strategy/2026Q4-completo.json.gz)
- [Teste contínuo histórico: cálculos, sinais, ordens, operações e patrimônio — JSON compactado](calculos/14-pivot-extension-strategy-completo.json.gz)
- [Operações do teste contínuo histórico — CSV](calculos/14-pivot-extension-strategy-operacoes.csv)
- [Patrimônio do teste contínuo histórico por candle — CSV compactado](calculos/14-pivot-extension-strategy-patrimonio.csv.gz)
- [Fonte oficial da estratégia](https://www.tradingview.com/support/solutions/43000599888-pivot-extension-strategy/)

[Voltar ao índice](#indice)

<a id="estrategia-15"></a>
## 15 — Pivot reversal strategy

**Código cadastrado no CandleLab:** `TV_PIVOT_REVERSAL@1`.

**Categoria:** Rompimento de pivô confirmado · **Dados:** BTC/USDT Spot, 1h, Binance real.

### Ideia e regras de referência

No código nativo consultado, guarda o último topo e fundo confirmados e arma entradas stop além desses níveis. Não é simplesmente vender todo topo confirmado.

- **Compra:** Stop acima do topo confirmado mais um tick.
- **Short na referência:** Stop abaixo do fundo confirmado menos um tick.
- **Saída e gestão na referência:** O rompimento contrário pode mudar o lado. Há controle de ativação dos níveis; a figura simplifica as ordens pendentes.

Na simulação Spot deste pacote, short significa **vender o BTC já comprado e aguardar**. Não há empréstimo nem posição vendida. A documentação de referência acima pode descrever inversões long/short que esta adaptação não executa.

### Parâmetros usados

| Parâmetro | Valor utilizado |
|---|---|
| warmup_bars | `240` |
| tick | `0.01` |
| left | `4` |
| right | `2` |
| Indicador de referência | `PIVOTS@1`, esquerda `4`, direita `2` |
| Alocação | Todo o caixa disponível, incluindo a taxa de compra |
| Taxa por lado | `0.001` |
| Slippage por lado | `0` |
| Política final | `keep_open` |
| Passo de quantidade (BTC; política do motor) | `0.000001` |

**Cálculo do exemplo:** pivôs com quatro barras à esquerda e duas à direita, em janela de sete candles; topo confirmado atualiza o stop comprador em topo+0,01, e fundo confirmado atualiza o stop vendedor em fundo−0,01. Empates com o máximo ou mínimo da janela são aceitos.

**Execução e adaptações:** confirma o pivô no fechamento, sem antecipar o sinal ao extremo passado. O nível persiste até novo pivô, mas cada ordem só vale na barra seguinte e é renovada no fechamento enquanto elegível. Cada pivô/lado permite uma ativação; um toque no nível vendedor também o consome quando em caixa. Na compra, usa o maior valor entre abertura e stop; na venda, o menor, se o gatilho for alcançado. As três execuções desta sessão foram intrabar, com horário desconhecido (`INTRABAR_UNKNOWN`). Usa todo o caixa disponível, reservando a taxa de compra; taxa de 0,10% por lado, slippage zero e passo de 0,000001 BTC. Política final `keep_open`: a segunda compra permanece aberta, avaliada pelo último fechamento, sem taxa de venda final. O último stop vendedor é cancelado por `NO_FUTURE_BAR`, sem execução.

### Exemplo gráfico com dados reais

**Intervalos do exemplo — BTC/USDT, candles de 1h (UTC):**

| Trecho | Início (UTC) | Fim (UTC) | Candles |
|---|---|---|---:|
| Aquecimento | 2026-11-10 16:00 | 2026-11-20 15:00 | 240 |
| Período de negociação | 2026-11-20 16:00 | 2026-11-22 22:00 | 55 |
| Intervalo completo, incluindo aquecimento | 2026-11-10 16:00 | 2026-11-22 22:00 | 295 |

Intervalos, parâmetros e resultados reproduzidos em **14/12/2026** conforme o [backtest indicado](http://localhost:5173/#/sessions/106415e8a5eb4bf78fe02bd50b793c85?run=a846cd441cfc4306bc22206a91aa13dd) (`a846cd441cfc4306bc22206a91aa13dd`). Os 295 candles, o resumo, os 112 eventos e as séries de patrimônio e indicadores coincidem com o processamento. A [análise de indicadores](http://localhost:5173/#/sessions/106415e8a5eb4bf78fe02bd50b793c85?run=9337a3e23ff3453e969a7f94e4cfb06b) (`9337a3e23ff3453e969a7f94e4cfb06b`) usa `PIVOTS@1`, com quatro barras à esquerda e duas à direita; topos e fundos coincidem exatamente com as séries da estratégia nas 295 observações. O campo complementar `pivot_time_ms` identifica o candle de origem, duas barras antes do registro da confirmação. Os stops persistentes e o controle de ativação pertencem à estratégia, sem fazer parte da análise independente. Os intervalos já publicados permanecem corretos.

[Importar candles do exemplo com 240 barras de aquecimento — JSON Binance](data/15-pivot-reversal-strategy-klines-warmup-240.json).

![Pivot reversal strategy — candles reais BTC/USDT 1h e execução simulada](images/15-pivot-reversal-strategy-warmup-240.png)

**Exemplo lucrativo recalculado na janela com aquecimento:** compra no candle de **2026-11-21T12:00:00Z**, por **58672.06 USDT/BTC**; venda no candle de **2026-11-22T02:00:00Z**, por **59987.99 USDT/BTC**. Resultado líquido: **+203.8568 USDT (+2.04% sobre o custo da posição)**. Motivo da saída: `TV_15_STOP_SELL`. É a última saída natural lucrativa deste arquivo. Os timestamps identificam os candles; horários intrabar não são inferidos. O percentual é da operação, não do capital inicial.

**Resultado da sessão deste arquivo:** 1 operação encerrada naturalmente, com lucro e nenhuma perda. Patrimônio final: **10285.7338 USDT**; retorno líquido da sessão: **+2.86%**; drawdown máximo por fechamentos: **-1.04%**. Liquidação contábil no fim da amostra: **não**. Ocorrências de ambiguidade: **0**. O patrimônio inclui **0.00476749 USDT de caixa** e **0.168301 BTC** avaliados em **10285.7291 USDT** no último fechamento. Lucro realizado: **+203.8568 USDT**; resultado não realizado da posição aberta: **+81.8771 USDT**. A posição aberta foi comprada no candle de **2026-11-22T09:00:00Z** e não conta como operação encerrada nem como vencedora selecionada.

### Resultado do teste contínuo do histórico completo

O teste contínuo (sem reposição de caixa, distinto da sessão do exemplo com aquecimento) teve **1868 operações encerradas naturalmente**, sendo **582 lucrativas** e **1286 com perda**. Retorno líquido da carteira no período completo, incluindo liquidações contábeis: **+14.32%**; drawdown máximo por fechamentos: **-88.18%**. Os valores não são comparáveis a um teste com empréstimo/short. Houve **134 ocorrências registradas de ambiguidade**. Uma operação selecionada positiva pode coexistir com retorno total negativo.

**Limitação do método:** O artigo geral discute rejeições em pivôs, mas o código consultado arma rompimentos de extremos locais. O teste contínuo acima preserva quatro barras à esquerda e duas à direita, a alocação histórica de 95%, o slippage de 0,05% por lado, o passo de 0,00001 BTC e suas liquidações contábeis; não foi recalculado com a política da sessão atual.

### Arquivos para conferir

- [Snapshot da análise de indicadores — JSON](fontes/15-pivot-reversal-analise.json)
- [Análise reproduzida: pivôs e horário de origem — JSON compactado](calculos/15-pivot-reversal-strategy-warmup-240-analise.json.gz)
- [Snapshot do backtest da sessão — JSON](fontes/15-pivot-reversal-sessao.json)
- [Candles do exemplo com 240 barras de aquecimento — JSON Binance de 12 campos](data/15-pivot-reversal-strategy-klines-warmup-240.json)
- [Exemplo recalculado e séries desenhadas — JSON](data/15-pivot-reversal-strategy-warmup-240-exemplo.json)
- [Cálculos completos da sessão com aquecimento — JSON compactado](calculos/15-pivot-reversal-strategy-warmup-240-completo.json.gz)
- [Parâmetros e política do exemplo atual — JSON](calculos/15-pivot-reversal-strategy-warmup-240-parametros.json)
- [Parâmetros do teste contínuo histórico — JSON](calculos/15-pivot-reversal-strategy-parametros.json)
- [Busca trimestral da edição histórica — JSON](calculos/15-pivot-reversal-strategy-busca.json)
- [Cálculos da sessão trimestral histórica](calculos/busca-trimestral/15-pivot-reversal-strategy/2026Q4-completo.json.gz)
- [Teste contínuo histórico: cálculos, sinais, ordens, operações e patrimônio — JSON compactado](calculos/15-pivot-reversal-strategy-completo.json.gz)
- [Operações do teste contínuo histórico — CSV](calculos/15-pivot-reversal-strategy-operacoes.csv)
- [Patrimônio do teste contínuo histórico por candle — CSV compactado](calculos/15-pivot-reversal-strategy-patrimonio.csv.gz)
- [Fonte oficial da estratégia](https://www.tradingview.com/support/solutions/43000594526-pivot-reversal-strategy/)

[Voltar ao índice](#indice)

<a id="estrategia-16"></a>
## 16 — Price channel strategy

**Código para novas configurações no CandleLab:** `TV_CHANNEL_BREAKOUT@1`.

**Compatibilidade:** O alias histórico `TV_PRICE_CHANNEL@1` permanece aceito. Para criar a configuração equivalente no canônico, use `lookback=20`, `tick="0"` e `warmup_bars=240`. Os defaults do canônico são janela 5 e tick 0,01; escolher apenas seu ID não reproduz os parâmetros do exemplo.

**Categoria:** Entrada nos extremos do canal · **Dados:** BTC/USDT Spot, 1h, Binance real.

### Ideia e regras de referência

O código consultado coloca ordens stop na maior máxima e menor mínima da janela. Difere do Channel breakout, que acrescenta um tick além das bordas.

- **Compra:** Stop comprador no próprio extremo superior.
- **Short na referência:** Stop vendedor no próprio extremo inferior.
- **Saída e gestão na referência:** As ordens são atualizadas com o canal e o lado oposto pode inverter a posição.

Na simulação Spot deste pacote, short significa **vender o BTC já comprado e aguardar**. Não há empréstimo nem posição vendida. A documentação de referência acima pode descrever inversões long/short que esta adaptação não executa.

### Parâmetros usados

| Parâmetro | Valor utilizado |
|---|---|
| warmup_bars | `240` |
| tick | `0` |
| lookback | `20` |
| Indicador de referência | `DONCHIAN@3`, período `20`, janela `including_current` |
| Alocação | Todo o caixa disponível, incluindo a taxa de compra |
| Taxa por lado | `0.001` |
| Slippage por lado | `0` |
| Política final | `keep_open` |
| Passo de quantidade (BTC; política do motor) | `0.000001` |

**Cálculo do exemplo:** Donchian20, incluindo o candle do sinal: HH20 e LL20 calculados no fechamento; stops nesses níveis, sem tick adicional, válidos somente na barra seguinte.

**Execução e adaptações:** canal Donchian de 20 candles, incluindo o candle do sinal. No fechamento, arma stop comprador em HH20 ou vendedor em LL20, sem tick adicional, válido somente na barra seguinte; o candle que executa a ordem não entra no cálculo desse gatilho. Na compra, executa ao maior valor entre abertura e stop; na venda, ao menor, se o nível for alcançado (alcance inclusivo, H≥stop ou L≤stop). Usa todo o caixa disponível, reservando a taxa de compra; taxa de 0,10% por lado, slippage zero e passo de 0,000001 BTC. Sem execuções nas 240 barras de aquecimento; a primeira ordem pode ser armada no fechamento da última delas. As duas execuções desta sessão foram intrabar, com horário desconhecido (`INTRABAR_UNKNOWN`). Política final `keep_open`, sem posição aberta no fim. A ordem criada no último fechamento é cancelada por `NO_FUTURE_BAR`, sem execução.

### Exemplo gráfico com dados reais

**Intervalos do exemplo — BTC/USDT, candles de 1h (UTC):**

| Trecho | Início (UTC) | Fim (UTC) | Candles |
|---|---|---|---:|
| Aquecimento | 2026-11-10 17:00 | 2026-11-20 16:00 | 240 |
| Período de negociação | 2026-11-20 17:00 | 2026-11-24 15:00 | 95 |
| Intervalo completo, incluindo aquecimento | 2026-11-10 17:00 | 2026-11-24 15:00 | 335 |

Intervalos, parâmetros e resultados reproduzidos em **14/12/2026** conforme o [backtest indicado](http://localhost:5173/#/sessions/c7c5caa60b2a41cfbea5c730fa50b193?run=a485e04644c14446b25430da339578f2) (`a485e04644c14446b25430da339578f2`). Os 335 candles, o resumo, os 192 eventos e as séries de patrimônio e indicadores coincidem com o processamento. A [análise de indicadores](http://localhost:5173/#/sessions/c7c5caa60b2a41cfbea5c730fa50b193?run=9221ec73978d484ea25fa0d5ae1fd2ef) (`9221ec73978d484ea25fa0d5ae1fd2ef`) usa `DONCHIAN@3`, com 20 períodos e janela `including_current`; seus limites superior e inferior coincidem exatamente com o canal da estratégia nas 335 observações. O backtest usa o executor canônico `TV_CHANNEL_BREAKOUT@1` com `lookback=20` e `tick=0`; o motivo de saída `TV_04_STOP_SELL` pertence a esse executor compartilhado. Os intervalos já publicados permanecem corretos.

[Importar candles do exemplo com 240 barras de aquecimento — JSON Binance](data/16-price-channel-strategy-klines-warmup-240.json).

![Price channel strategy — candles reais BTC/USDT 1h e execução simulada](images/16-price-channel-strategy-warmup-240.png)

**Exemplo lucrativo recalculado na janela com aquecimento:** compra no candle de **2026-11-21T13:00:00Z**, por **59584.02 USDT/BTC**; venda no candle de **2026-11-24T02:00:00Z**, por **60763.39 USDT/BTC**. Resultado líquido: **+177.5578 USDT (+1.78% sobre o custo da posição)**. Motivo da saída: `TV_04_STOP_SELL`. É a última saída natural lucrativa deste arquivo. Os timestamps identificam os candles; horários intrabar não são inferidos. O percentual é da operação, não do capital inicial.

**Resultado da sessão deste arquivo:** 1 operação encerrada naturalmente, com lucro e nenhuma perda. Patrimônio final: **10177.5578 USDT**; retorno líquido da sessão: **+1.78%**; drawdown máximo por fechamentos: **-4.92%**. Liquidação contábil no fim da amostra: **não**. Ocorrências de ambiguidade: **0**. O saldo final está integralmente em caixa; não houve liquidação forçada.

### Resultado do teste contínuo do histórico completo

O teste contínuo (sem reposição de caixa, distinto da sessão do exemplo com aquecimento) teve **1193 operações encerradas naturalmente**, sendo **392 lucrativas** e **801 com perda**. Retorno líquido da carteira no período completo, incluindo liquidações contábeis: **+106.16%**; drawdown máximo por fechamentos: **-81.43%**. Os valores não são comparáveis a um teste com empréstimo/short. Houve **42 ocorrências registradas de ambiguidade**. Uma operação selecionada positiva pode coexistir com retorno total negativo.

**Limitação do método:** Não implemente como igualdade exata entre máxima atual e borda anterior: o preço pode ultrapassar a ordem. O teste contínuo acima preserva a alocação histórica de 95%, o slippage de 0,05% por lado e o passo de 0,00001 BTC; não foi recalculado com a política da sessão atual.

### Arquivos para conferir

- [Snapshot da análise de indicadores — JSON](fontes/16-price-channel-analise.json)
- [Análise reproduzida: canal Donchian20 — JSON compactado](calculos/16-price-channel-strategy-warmup-240-analise.json.gz)
- [Snapshot do backtest da sessão — JSON](fontes/16-price-channel-sessao.json)
- [Candles do exemplo com 240 barras de aquecimento — JSON Binance de 12 campos](data/16-price-channel-strategy-klines-warmup-240.json)
- [Exemplo recalculado e séries desenhadas — JSON](data/16-price-channel-strategy-warmup-240-exemplo.json)
- [Cálculos completos da sessão com aquecimento — JSON compactado](calculos/16-price-channel-strategy-warmup-240-completo.json.gz)
- [Parâmetros e política do exemplo atual — JSON](calculos/16-price-channel-strategy-warmup-240-parametros.json)
- [Parâmetros do teste contínuo histórico — JSON](calculos/16-price-channel-strategy-parametros.json)
- [Busca trimestral da edição histórica — JSON](calculos/16-price-channel-strategy-busca.json)
- [Cálculos da sessão trimestral histórica](calculos/busca-trimestral/16-price-channel-strategy/2026Q4-completo.json.gz)
- [Teste contínuo histórico: cálculos, sinais, ordens, operações e patrimônio — JSON compactado](calculos/16-price-channel-strategy-completo.json.gz)
- [Operações do teste contínuo histórico — CSV](calculos/16-price-channel-strategy-operacoes.csv)
- [Patrimônio do teste contínuo histórico por candle — CSV compactado](calculos/16-price-channel-strategy-patrimonio.csv.gz)
- [Fonte oficial da estratégia](https://www.tradingview.com/support/solutions/43000601862-price-channel-strategy/)

[Voltar ao índice](#indice)

<a id="estrategia-17"></a>
## 17 — Rob Booker — ADX breakout

**Código cadastrado no CandleLab:** `TV_ADX_BREAKOUT@1`.

**Relação com os indicadores:** a ficha [016 — ADX](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-016) e a ficha [127 — DMI](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-127) compartilham `DMI@1`. Esta estratégia usa ADX para identificar consolidação e os limites da caixa para decidir rompimentos; não usa cruzamento de +DI/−DI como sinal. A referência ao DMI descreve a base de cálculo do ADX, não um segundo indicador independente a adicionar.

**Categoria:** Consolidação seguida de rompimento · **Dados:** BTC/USDT Spot, 1h, Binance real.

### Ideia e regras de referência

Combina identificação de pouca direção pelo ADX com rompimento de uma faixa de preço. ADX mede força, sem determinar sozinho o lado.

- **Compra:** No exemplo adaptado, rompe para cima uma faixa formada durante ADX baixo.
- **Short na referência:** No exemplo adaptado, rompe para baixo a mesma faixa.
- **Saída e gestão na referência:** O exemplo mostra invalidação na borda oposta. Stops, alvos e janela são escolhas explicitadas na figura, sem afirmar equivalência integral ao script.

Na simulação Spot deste pacote, short significa **vender o BTC já comprado e aguardar**. Não há empréstimo nem posição vendida. A documentação de referência acima pode descrever inversões long/short que esta adaptação não executa.

### Parâmetros usados

| Parâmetro | Valor utilizado |
|---|---|
| warmup_bars | `240` |
| period | `14` |
| consolidation_bars | `20` |
| lookback | `20` |
| adx_limit | `25` |
| Indicador de referência | `DMI@1` (14) e `DONCHIAN@3` (20, `including_current`) |
| Alocação | Todo o caixa disponível, incluindo a taxa de compra |
| Taxa por lado | `0.001` |
| Slippage por lado | `0` |
| Política final | `keep_open` |
| Passo de quantidade (BTC; política do motor) | `0.000001` |

**Cálculo do exemplo:** ADX14 de Wilder e canal HH20/LL20 incluindo o candle atual. Após 20 barras consecutivas com ADX<25, guarda ou atualiza a caixa no fechamento, disponível a partir da barra seguinte; fora dessa condição, conserva as últimas bordas.

**Execução e adaptações:** adaptação por caixa de consolidação, sem afirmar réplica nativa Rob Booker. O sinal usa a caixa conhecida antes do candle: compra com Cₜ>caixa_superiorₜ e Cₜ₋₁≤caixa_superiorₜ₋₁; vende com Cₜ<caixa_inferiorₜ e Cₜ₋₁≥caixa_inferiorₜ₋₁. Confirma no fechamento e executa a mercado na abertura seguinte; ADX cruzar 25 ou +DI cruzar −DI não gera ordem isoladamente. Uma caixa atualizada no fechamento não altera retroativamente o sinal desse candle. Usa todo o caixa disponível, reservando a taxa de compra; taxa de 0,10% por lado, slippage zero e passo de 0,000001 BTC. Política final `keep_open`, sem posição aberta no fim e sem venda forçada.

### Exemplo gráfico com dados reais

**Intervalos do exemplo — BTC/USDT, candles de 1h (UTC):**

| Trecho | Início (UTC) | Fim (UTC) | Candles |
|---|---|---|---:|
| Aquecimento | 2026-09-07 08:00 | 2026-09-17 07:00 | 240 |
| Período de negociação | 2026-09-17 08:00 | 2026-09-28 19:00 | 276 |
| Intervalo completo, incluindo aquecimento | 2026-09-07 08:00 | 2026-09-28 19:00 | 516 |

Intervalos, parâmetros e resultados reproduzidos em **14/12/2026** conforme o [backtest indicado](http://localhost:5173/#/sessions/8d5828bbb464470f91024d5d0457e7f5?run=1c59e0a7927f42368a9cc98793d0660c) (`1c59e0a7927f42368a9cc98793d0660c`). Os 516 candles, o resumo, os 20 eventos e as séries de patrimônio e indicadores coincidem com o processamento. A [análise de indicadores](http://localhost:5173/#/sessions/8d5828bbb464470f91024d5d0457e7f5?run=073b2bda96ba4232a6cb5dcf3a3eff0d) (`073b2bda96ba4232a6cb5dcf3a3eff0d`) usa `DONCHIAN@3` de 20 períodos, com janela `including_current`, e `DMI@1` de 14 períodos: ADX no nó `indicador_2` e +DI/−DI no nó `indicador_3`. As cinco séries coincidem exatamente nas 516 observações. As bordas da caixa são estado da estratégia, derivado da consolidação e distinto do canal móvel da análise. Os intervalos já publicados permanecem corretos.

[Importar candles do exemplo com 240 barras de aquecimento — JSON Binance](data/17-rob-booker-adx-breakout-klines-warmup-240.json).

![Rob Booker — ADX breakout — candles reais BTC/USDT 1h e execução simulada](images/17-rob-booker-adx-breakout-warmup-240.png)

**Exemplo lucrativo recalculado na janela com aquecimento:** compra no candle de **2026-09-18T04:00:00Z**, por **77383.47 USDT/BTC**; venda no candle de **2026-09-27T23:00:00Z**, por **84195.27 USDT/BTC**. Resultado líquido: **+858.5236 USDT (+8.59% sobre o custo da posição)**. Motivo da saída: `TV_17_SELL`. É a última saída natural lucrativa deste arquivo. Os timestamps identificam os candles; horários intrabar não são inferidos. O percentual é da operação, não do capital inicial.

**Resultado da sessão deste arquivo:** 1 operação encerrada naturalmente, com lucro e nenhuma perda. Patrimônio final: **10858.5236 USDT**; retorno líquido da sessão: **+8.59%**; drawdown máximo por fechamentos: **-4.48%**. Liquidação contábil no fim da amostra: **não**. Ocorrências de ambiguidade: **0**. O saldo final está integralmente em caixa; não houve liquidação forçada.

### Resultado do teste contínuo do histórico completo

O teste contínuo (sem reposição de caixa, distinto da sessão do exemplo com aquecimento) teve **404 operações encerradas naturalmente**, sendo **121 lucrativas** e **283 com perda**. Retorno líquido da carteira no período completo, incluindo liquidações contábeis: **+501.34%**; drawdown máximo por fechamentos: **-62.88%**. Os valores não são comparáveis a um teste com empréstimo/short. Houve **0 ocorrências registradas de ambiguidade**. Uma operação selecionada positiva pode coexistir com retorno total negativo.

**Limitação do método:** Não comprar apenas porque ADX cruza 25. A documentação explica força de tendência, mas não especifica todas as ordens; o gráfico é uma adaptação didática identificada. O teste contínuo acima preserva suas regras de formação da caixa, a alocação histórica de 95%, o slippage de 0,05% por lado, o passo de 0,00001 BTC e suas liquidações contábeis; não foi recalculado com a política da sessão atual.

### Arquivos para conferir

- [Snapshot da análise de indicadores — JSON](fontes/17-adx-breakout-analise.json)
- [Análise reproduzida: Donchian, ADX e DIs — JSON compactado](calculos/17-rob-booker-adx-breakout-warmup-240-analise.json.gz)
- [Snapshot do backtest da sessão — JSON](fontes/17-adx-breakout-sessao.json)
- [Candles do exemplo com 240 barras de aquecimento — JSON Binance de 12 campos](data/17-rob-booker-adx-breakout-klines-warmup-240.json)
- [Exemplo recalculado e séries desenhadas — JSON](data/17-rob-booker-adx-breakout-warmup-240-exemplo.json)
- [Cálculos completos da sessão com aquecimento — JSON compactado](calculos/17-rob-booker-adx-breakout-warmup-240-completo.json.gz)
- [Parâmetros e política do exemplo atual — JSON](calculos/17-rob-booker-adx-breakout-warmup-240-parametros.json)
- [Parâmetros do teste contínuo histórico — JSON](calculos/17-rob-booker-adx-breakout-parametros.json)
- [Busca trimestral da edição histórica — JSON](calculos/17-rob-booker-adx-breakout-busca.json)
- [Cálculos da sessão trimestral histórica](calculos/busca-trimestral/17-rob-booker-adx-breakout/2026Q3-completo.json.gz)
- [Teste contínuo histórico: cálculos, sinais, ordens, operações e patrimônio — JSON compactado](calculos/17-rob-booker-adx-breakout-completo.json.gz)
- [Operações do teste contínuo histórico — CSV](calculos/17-rob-booker-adx-breakout-operacoes.csv)
- [Patrimônio do teste contínuo histórico por candle — CSV compactado](calculos/17-rob-booker-adx-breakout-patrimonio.csv.gz)
- [Fonte oficial da estratégia](https://www.tradingview.com/support/solutions/43000591333-rob-booker-adx-breakout/)

[Voltar ao índice](#indice)

<a id="estrategia-18"></a>
## 18 — RSI strategy

**Código cadastrado no CandleLab:** `TV_RSI@1`.

**Categoria:** Saída de uma região extrema · **Dados:** BTC/USDT Spot, 1h, Binance real.

### Ideia e regras de referência

Espera o RSI sair de uma região extrema, em vez de operar apenas porque o valor ficou sobrecomprado ou sobrevendido.

- **Compra:** RSI cruza para cima o nível de sobrevenda.
- **Short na referência:** RSI cruza para baixo o nível de sobrecompra.
- **Saída e gestão na referência:** O sinal oposto pode inverter a posição. Não há alvo de preço fixo implícito.

Na simulação Spot deste pacote, short significa **vender o BTC já comprado e aguardar**. Não há empréstimo nem posição vendida. A documentação de referência acima pode descrever inversões long/short que esta adaptação não executa.

### Parâmetros usados

| Parâmetro | Valor utilizado |
|---|---|
| warmup_bars | `240` |
| period | `14` |
| oversold | `30` |
| overbought | `70` |
| Indicador de referência | `RSI@1`, período `14`, suavização de Wilder |
| Alocação | Todo o caixa disponível, incluindo a taxa de compra |
| Taxa por lado | `0.001` |
| Slippage por lado | `0` |
| Política final | `keep_open` |
| Passo de quantidade (BTC; política do motor) | `0.000001` |

**Cálculo do exemplo:** RSI14 de Wilder; compra com RSIₜ>30 e RSIₜ₋₁≤30, e vende com RSIₜ<70 e RSIₜ₋₁≥70. O valor atual exatamente no nível não dispara o sinal; permanecer na região extrema também não basta.

**Execução e adaptações:** confirma a saída da região extrema no fechamento e executa a mercado na abertura seguinte. Usa todo o caixa disponível, reservando a taxa de compra; taxa de 0,10% por lado, slippage zero e passo de 0,000001 BTC. Política final `keep_open`, sem posição aberta no fim e sem venda forçada.

### Exemplo gráfico com dados reais

**Intervalos do exemplo — BTC/USDT, candles de 1h (UTC):**

| Trecho | Início (UTC) | Fim (UTC) | Candles |
|---|---|---|---:|
| Aquecimento | 2026-09-17 15:00 | 2026-09-27 14:00 | 240 |
| Período de negociação | 2026-09-27 15:00 | 2026-10-01 10:00 | 92 |
| Intervalo completo, incluindo aquecimento | 2026-09-17 15:00 | 2026-10-01 10:00 | 332 |

Intervalos, parâmetros e resultados reproduzidos em **14/12/2026** conforme o [backtest indicado](http://localhost:5173/#/sessions/90de76a655e3401297ba2d4af94d3333?run=17c45d2abff94995baae53f9945911a0) (`17c45d2abff94995baae53f9945911a0`). Os 332 candles, o resumo, os 4 eventos e as séries de patrimônio e indicadores coincidem com o processamento. A [análise de indicadores](http://localhost:5173/#/sessions/90de76a655e3401297ba2d4af94d3333?run=35080e39c5c04fa5ac09cf750de3e7fa) (`35080e39c5c04fa5ac09cf750de3e7fa`) usa `RSI@1`, com período 14; seus valores coincidem exatamente com o RSI da estratégia nas 332 observações, incluindo os valores indisponíveis no início. A análise calcula o indicador sem ordens ou resultado financeiro. Os intervalos já publicados permanecem corretos.

[Importar candles do exemplo com 240 barras de aquecimento — JSON Binance](data/18-rsi-strategy-klines-warmup-240.json).

![RSI strategy — candles reais BTC/USDT 1h e execução simulada](images/18-rsi-strategy-warmup-240.png)

**Exemplo lucrativo recalculado na janela com aquecimento:** compra no candle de **2026-09-28T11:00:00Z**, por **82960.01 USDT/BTC**; venda no candle de **2026-09-30T14:00:00Z**, por **84637.74 USDT/BTC**. Resultado líquido: **+181.8486 USDT (+1.82% sobre o custo da posição)**. Motivo da saída: `TV_18_SELL`. É a última saída natural lucrativa deste arquivo. Os timestamps identificam os candles; horários intrabar não são inferidos. O percentual é da operação, não do capital inicial.

**Resultado da sessão deste arquivo:** 1 operação encerrada naturalmente, com lucro e nenhuma perda. Patrimônio final: **10181.8486 USDT**; retorno líquido da sessão: **+1.82%**; drawdown máximo por fechamentos: **-1.56%**. Liquidação contábil no fim da amostra: **não**. Ocorrências de ambiguidade: **0**. O saldo final está integralmente em caixa; não houve liquidação forçada.

### Resultado do teste contínuo do histórico completo

O teste contínuo (sem reposição de caixa, distinto da sessão do exemplo com aquecimento) teve **272 operações encerradas naturalmente**, sendo **174 lucrativas** e **98 com perda**. Retorno líquido da carteira no período completo, incluindo liquidações contábeis: **-53.08%**; drawdown máximo por fechamentos: **-76.61%**. Os valores não são comparáveis a um teste com empréstimo/short. Houve **0 ocorrências registradas de ambiguidade**. Uma operação selecionada positiva pode coexistir com retorno total negativo.

**Limitação do método:** No exemplo RSI14 e níveis30/70. Permanecer abaixo de30 não gera compras sucessivas por si só; é necessário o cruzamento de retorno. O teste contínuo acima preserva a alocação histórica de 95%, o slippage de 0,05% por lado, o passo de 0,00001 BTC e suas liquidações contábeis; não foi recalculado com a política da sessão atual.

### Arquivos para conferir

- [Snapshot da análise de indicadores — JSON](fontes/18-rsi-analise.json)
- [Análise reproduzida: RSI14 — JSON compactado](calculos/18-rsi-strategy-warmup-240-analise.json.gz)
- [Snapshot do backtest da sessão — JSON](fontes/18-rsi-sessao.json)
- [Candles do exemplo com 240 barras de aquecimento — JSON Binance de 12 campos](data/18-rsi-strategy-klines-warmup-240.json)
- [Exemplo recalculado e séries desenhadas — JSON](data/18-rsi-strategy-warmup-240-exemplo.json)
- [Cálculos completos da sessão com aquecimento — JSON compactado](calculos/18-rsi-strategy-warmup-240-completo.json.gz)
- [Parâmetros e política do exemplo atual — JSON](calculos/18-rsi-strategy-warmup-240-parametros.json)
- [Parâmetros do teste contínuo histórico — JSON](calculos/18-rsi-strategy-parametros.json)
- [Busca trimestral da edição histórica — JSON](calculos/18-rsi-strategy-busca.json)
- [Cálculos da sessão trimestral histórica](calculos/busca-trimestral/18-rsi-strategy/2026Q3-completo.json.gz)
- [Teste contínuo histórico: cálculos, sinais, ordens, operações e patrimônio — JSON compactado](calculos/18-rsi-strategy-completo.json.gz)
- [Operações do teste contínuo histórico — CSV](calculos/18-rsi-strategy-operacoes.csv)
- [Patrimônio do teste contínuo histórico por candle — CSV compactado](calculos/18-rsi-strategy-patrimonio.csv.gz)
- [Fonte oficial da estratégia](https://www.tradingview.com/support/solutions/43000645066-rsi-strategy/)

[Voltar ao índice](#indice)

<a id="estrategia-19"></a>
## 19 — Stochastic slow strategy

**Código cadastrado no CandleLab:** `TV_STOCHASTIC_SLOW@1`.

**Categoria:** Cruzamento do Estocástico em extremos · **Dados:** BTC/USDT Spot, 1h, Binance real.

### Ideia e regras de referência

Usa %K e %D suavizados e exige cruzamento dentro da região extrema. O código nativo consultado combina as duas condições.

- **Compra:** %K cruza acima de %D e %K<20.
- **Short na referência:** %K cruza abaixo de %D e %K>80.
- **Saída e gestão na referência:** O evento contrário pode inverter a posição.

Na simulação Spot deste pacote, short significa **vender o BTC já comprado e aguardar**. Não há empréstimo nem posição vendida. A documentação de referência acima pode descrever inversões long/short que esta adaptação não executa.

### Parâmetros usados

| Parâmetro | Valor utilizado |
|---|---|
| warmup_bars | `240` |
| period | `14` |
| smooth_k | `3` |
| smooth_d | `3` |
| oversold | `20` |
| overbought | `80` |
| Indicador de referência | `STOCHASTIC@1`, período `14`, `smooth_k=3`, `smooth_d=3` |
| Alocação | Todo o caixa disponível, incluindo a taxa de compra |
| Taxa por lado | `0.001` |
| Slippage por lado | `0` |
| Política final | `keep_open` |
| Passo de quantidade (BTC; política do motor) | `0.000001` |

**Cálculo do exemplo:** Estocástico14 com SMA3 do K bruto para %K lento e SMA3 de %K para %D. Compra com Kₜ>Dₜ, Kₜ₋₁≤Dₜ₋₁ e Kₜ<20; vende com Kₜ<Dₜ, Kₜ₋₁≥Dₜ₋₁ e Kₜ>80. O filtro de região extrema é estrito no %K atual.

**Execução e adaptações:** confirma o cruzamento K/D dentro da região extrema no fechamento e executa a mercado na abertura seguinte. Usa todo o caixa disponível, reservando a taxa de compra; taxa de 0,10% por lado, slippage zero e passo de 0,000001 BTC. Política final `keep_open`, sem posição aberta no fim e sem venda forçada.

### Exemplo gráfico com dados reais

**Intervalos do exemplo — BTC/USDT, candles de 1h (UTC):**

| Trecho | Início (UTC) | Fim (UTC) | Candles |
|---|---|---|---:|
| Aquecimento | 2026-11-11 12:00 | 2026-11-21 11:00 | 240 |
| Período de negociação | 2026-11-21 12:00 | 2026-11-23 09:00 | 46 |
| Intervalo completo, incluindo aquecimento | 2026-11-11 12:00 | 2026-11-23 09:00 | 286 |

Intervalos, parâmetros e resultados reproduzidos em **14/12/2026** conforme o [backtest indicado](http://localhost:5173/#/sessions/ec3640086b1940bf9d0da88cca287da2?run=de86aeed30cb4a5ebf68f121a369c5a5) (`de86aeed30cb4a5ebf68f121a369c5a5`). Os 286 candles, o resumo, os 8 eventos e as séries de patrimônio e indicadores coincidem com o processamento. A [análise de indicadores](http://localhost:5173/#/sessions/ec3640086b1940bf9d0da88cca287da2?run=f6dd4e71b472479b8eaf0469c3cc7ee8) (`f6dd4e71b472479b8eaf0469c3cc7ee8`) usa `STOCHASTIC@1`, com período 14 e suavizações 3/3; %K e %D coincidem exatamente com as séries da estratégia nas 286 observações, incluindo os valores indisponíveis iniciais. O K bruto exportado pela análise é complementar, preservado no anexo; os gatilhos da estratégia usam %K e %D suavizados. A análise permanece sem ordens ou resultado financeiro. Os intervalos já publicados permanecem corretos.

[Importar candles do exemplo com 240 barras de aquecimento — JSON Binance](data/19-stochastic-slow-strategy-klines-warmup-240.json).

![Stochastic slow strategy — candles reais BTC/USDT 1h e execução simulada](images/19-stochastic-slow-strategy-warmup-240.png)

**Exemplo lucrativo recalculado na janela com aquecimento:** compra no candle de **2026-11-22T08:00:00Z**, por **59170.03 USDT/BTC**; venda no candle de **2026-11-22T13:00:00Z**, por **60852.29 USDT/BTC**. Resultado líquido: **+263.7604 USDT (+2.64% sobre o custo da posição)**. Motivo da saída: `TV_19_SELL`. É a última saída natural lucrativa deste arquivo. Os timestamps identificam os candles; horários intrabar não são inferidos. O percentual é da operação, não do capital inicial.

**Resultado da sessão deste arquivo:** 1 operação encerrada naturalmente, com lucro e nenhuma perda. Patrimônio final: **10263.7604 USDT**; retorno líquido da sessão: **+2.64%**; drawdown máximo por fechamentos: **-0.54%**. Liquidação contábil no fim da amostra: **não**. Ocorrências de ambiguidade: **0**. O saldo final está integralmente em caixa; não houve liquidação forçada.

### Resultado do teste contínuo do histórico completo

O teste contínuo (sem reposição de caixa, distinto da sessão do exemplo com aquecimento) teve **647 operações encerradas naturalmente**, sendo **377 lucrativas** e **270 com perda**. Retorno líquido da carteira no período completo, incluindo liquidações contábeis: **-78.37%**; drawdown máximo por fechamentos: **-83.33%**. Os valores não são comparáveis a um teste com empréstimo/short. Houve **0 ocorrências registradas de ambiguidade**. Uma operação selecionada positiva pode coexistir com retorno total negativo.

**Limitação do método:** Não basta %K cruzar 20 ou80, nem basta qualquer cruzamento K/D. O teste contínuo acima preserva a alocação histórica de 95%, o slippage de 0,05% por lado, o passo de 0,00001 BTC e suas liquidações contábeis; não foi recalculado com a política da sessão atual.

### Arquivos para conferir

- [Snapshot da análise de indicadores — JSON](fontes/19-stochastic-slow-analise.json)
- [Análise reproduzida: K bruto, %K e %D — JSON compactado](calculos/19-stochastic-slow-strategy-warmup-240-analise.json.gz)
- [Snapshot do backtest da sessão — JSON](fontes/19-stochastic-slow-sessao.json)
- [Candles do exemplo com 240 barras de aquecimento — JSON Binance de 12 campos](data/19-stochastic-slow-strategy-klines-warmup-240.json)
- [Exemplo recalculado e séries desenhadas — JSON](data/19-stochastic-slow-strategy-warmup-240-exemplo.json)
- [Cálculos completos da sessão com aquecimento — JSON compactado](calculos/19-stochastic-slow-strategy-warmup-240-completo.json.gz)
- [Parâmetros e política do exemplo atual — JSON](calculos/19-stochastic-slow-strategy-warmup-240-parametros.json)
- [Parâmetros do teste contínuo histórico — JSON](calculos/19-stochastic-slow-strategy-parametros.json)
- [Busca trimestral da edição histórica — JSON](calculos/19-stochastic-slow-strategy-busca.json)
- [Cálculos da sessão trimestral histórica](calculos/busca-trimestral/19-stochastic-slow-strategy/2026Q4-completo.json.gz)
- [Teste contínuo histórico: cálculos, sinais, ordens, operações e patrimônio — JSON compactado](calculos/19-stochastic-slow-strategy-completo.json.gz)
- [Operações do teste contínuo histórico — CSV](calculos/19-stochastic-slow-strategy-operacoes.csv)
- [Patrimônio do teste contínuo histórico por candle — CSV compactado](calculos/19-stochastic-slow-strategy-patrimonio.csv.gz)
- [Fonte oficial da estratégia](https://www.tradingview.com/support/solutions/43000592285-stochastic-slow-strategy/)

[Voltar ao índice](#indice)

<a id="estrategia-20"></a>
## 20 — Supertrend strategy

**Código cadastrado no CandleLab:** `TV_SUPERTREND@1`.

**Categoria:** Mudança de lado da linha ATR · **Dados:** BTC/USDT Spot, 1h, Binance real.

### Ideia e regras de referência

Segue mudanças de estado do Supertrend, cuja linha se ajusta à volatilidade e mantém regras de continuidade.

- **Compra:** Linha muda de acima para abaixo do preço.
- **Short na referência:** Linha muda de abaixo para acima do preço.
- **Saída e gestão na referência:** A mudança de estado oposta gera reversão.

Na simulação Spot deste pacote, short significa **vender o BTC já comprado e aguardar**. Não há empréstimo nem posição vendida. A documentação de referência acima pode descrever inversões long/short que esta adaptação não executa.

### Parâmetros usados

| Parâmetro | Valor utilizado |
|---|---|
| warmup_bars | `240` |
| period | `10` |
| multiplier | `3` |
| Indicador de referência | `SUPERTREND@1`, ATR10 Wilder e multiplicador `3` |
| Alocação | Todo o caixa disponível, incluindo a taxa de compra |
| Taxa por lado | `0.001` |
| Slippage por lado | `0` |
| Política final | `keep_open` |
| Passo de quantidade (BTC; política do motor) | `0.000001` |

**Cálculo do exemplo:** Supertrend com ATR10 de Wilder e multiplicador 3, com continuidade das bandas. Na convenção do CandleLab, alta é +1 e baixa é −1; compra na transição −1→+1 e vende em +1→−1. O primeiro estado disponível é de baixa, sem sinal de compra por inicialização.

**Execução e adaptações:** confirma a troca de estado no fechamento e executa a mercado na abertura seguinte. A linha corresponde à banda inferior no estado de alta e à superior no estado de baixa; ela não é preço de execução nem stop intrabar. Usa todo o caixa disponível, reservando a taxa de compra; taxa de 0,10% por lado, slippage zero e passo de 0,000001 BTC. Política final `keep_open`, sem posição aberta no fim e sem venda forçada.

### Exemplo gráfico com dados reais

**Intervalos do exemplo — BTC/USDT, candles de 1h (UTC):**

| Trecho | Início (UTC) | Fim (UTC) | Candles |
|---|---|---|---:|
| Aquecimento | 2026-11-10 17:00 | 2026-11-20 16:00 | 240 |
| Período de negociação | 2026-11-20 17:00 | 2026-11-24 15:00 | 95 |
| Intervalo completo, incluindo aquecimento | 2026-11-10 17:00 | 2026-11-24 15:00 | 335 |

Intervalos, parâmetros e resultados reproduzidos em **14/12/2026** conforme o [backtest indicado](http://localhost:5173/#/sessions/3b7a65c099d749818f9321223fd6c54f?run=d99b5a1a2cf9469d891551efbe99cc8b) (`d99b5a1a2cf9469d891551efbe99cc8b`). Os 335 candles, o resumo, os 4 eventos e as séries de patrimônio e indicadores coincidem com o processamento. A [análise de indicadores](http://localhost:5173/#/sessions/3b7a65c099d749818f9321223fd6c54f?run=834f6f647e6243a7bd3eec44a12b7457) (`834f6f647e6243a7bd3eec44a12b7457`) usa `SUPERTREND@1`, com ATR de 10 períodos e multiplicador 3; linha, estado e ATR coincidem exatamente com as séries da estratégia nas 335 observações, incluindo os valores indisponíveis iniciais. As bandas superior e inferior exportadas pela análise são complementares e permanecem no anexo. A análise não recebe ordens ou resultado financeiro. Os intervalos já publicados permanecem corretos.

[Importar candles do exemplo com 240 barras de aquecimento — JSON Binance](data/20-supertrend-strategy-klines-warmup-240.json).

![Supertrend strategy — candles reais BTC/USDT 1h e execução simulada](images/20-supertrend-strategy-warmup-240.png)

**Exemplo lucrativo recalculado na janela com aquecimento:** compra no candle de **2026-11-21T13:00:00Z**, por **58865.52 USDT/BTC**; venda no candle de **2026-11-24T02:00:00Z**, por **61090.84 USDT/BTC**. Resultado líquido: **+357.2992 USDT (+3.57% sobre o custo da posição)**. Motivo da saída: `TV_20_SELL`. É a última saída natural lucrativa deste arquivo. Os timestamps identificam os candles; horários intrabar não são inferidos. O percentual é da operação, não do capital inicial.

**Resultado da sessão deste arquivo:** 1 operação encerrada naturalmente, com lucro e nenhuma perda. Patrimônio final: **10357.2992 USDT**; retorno líquido da sessão: **+3.57%**; drawdown máximo por fechamentos: **-4.40%**. Liquidação contábil no fim da amostra: **não**. Ocorrências de ambiguidade: **0**. O saldo final está integralmente em caixa; não houve liquidação forçada.

### Resultado do teste contínuo do histórico completo

O teste contínuo (sem reposição de caixa, distinto da sessão do exemplo com aquecimento) teve **764 operações encerradas naturalmente**, sendo **251 lucrativas** e **513 com perda**. Retorno líquido da carteira no período completo, incluindo liquidações contábeis: **+49.01%**; drawdown máximo por fechamentos: **-85.79%**. Os valores não são comparáveis a um teste com empréstimo/short. Houve **0 ocorrências registradas de ambiguidade**. Uma operação selecionada positiva pode coexistir com retorno total negativo.

**Limitação do método:** Não equivale a simplesmente desenhar preço±ATR. O teste contínuo acima preserva suas regras históricas de bandas, a alocação de 95%, o slippage de 0,05% por lado, o passo de 0,00001 BTC e suas liquidações contábeis; não foi recalculado com a política da sessão atual.

### Arquivos para conferir

- [Snapshot da análise de indicadores — JSON](fontes/20-supertrend-analise.json)
- [Análise reproduzida: linha, estado, bandas e ATR — JSON compactado](calculos/20-supertrend-strategy-warmup-240-analise.json.gz)
- [Snapshot do backtest da sessão — JSON](fontes/20-supertrend-sessao.json)
- [Candles do exemplo com 240 barras de aquecimento — JSON Binance de 12 campos](data/20-supertrend-strategy-klines-warmup-240.json)
- [Exemplo recalculado e séries desenhadas — JSON](data/20-supertrend-strategy-warmup-240-exemplo.json)
- [Cálculos completos da sessão com aquecimento — JSON compactado](calculos/20-supertrend-strategy-warmup-240-completo.json.gz)
- [Parâmetros e política do exemplo atual — JSON](calculos/20-supertrend-strategy-warmup-240-parametros.json)
- [Parâmetros do teste contínuo histórico — JSON](calculos/20-supertrend-strategy-parametros.json)
- [Busca trimestral da edição histórica — JSON](calculos/20-supertrend-strategy-busca.json)
- [Cálculos da sessão trimestral histórica](calculos/busca-trimestral/20-supertrend-strategy/2026Q4-completo.json.gz)
- [Teste contínuo histórico: cálculos, sinais, ordens, operações e patrimônio — JSON compactado](calculos/20-supertrend-strategy-completo.json.gz)
- [Operações do teste contínuo histórico — CSV](calculos/20-supertrend-strategy-operacoes.csv)
- [Patrimônio do teste contínuo histórico por candle — CSV compactado](calculos/20-supertrend-strategy-patrimonio.csv.gz)
- [Fonte oficial da estratégia](https://www.tradingview.com/support/solutions/43000645068-supertrend-strategy/)

[Voltar ao índice](#indice)

<a id="estrategia-21"></a>
## 21 — Technical ratings strategy

**Código cadastrado no CandleLab:** `TV_TECHNICAL_RATINGS@2`; o ID `TV_TECHNICAL_RATINGS@1` permanece como alias de compatibilidade.

O alias `TV_TECHNICAL_RATINGS@1` fixa o grupo de 15 médias da edição local; `TV_TECHNICAL_RATINGS@2` acrescenta 11 osciladores e permite selecionar o grupo. O exemplo atual usa `TV_TECHNICAL_RATINGS@2`, com `group="all"` e `ma_rules="confirmed_cloud"`; o teste contínuo e a busca trimestral históricos mantêm a política @1. Selecionar apenas `group="mas"` no canônico @2 não reproduz as regras históricas de nuvem; preserve o alias ao reexecutar os anexos históricos.

| Versão da estratégia | Indicador de rating | Indicador auxiliar |
|---|---|---|
| `TV_TECHNICAL_RATINGS@1` | Alias `TECHNICAL_RATINGS_MA@1` → `TECHNICAL_RATINGS@3`, com `group="mas"`, `ma_rules="unshifted_cloud"` e política MAs-only; saída `rating`. | `ATR@2`, com `period` igual ao `atr_period` da execução. |
| `TV_TECHNICAL_RATINGS@2` | `TECHNICAL_RATINGS@3`, com `ma_rules="confirmed_cloud"`, `group` igual ao registrado na execução (`all` no exemplo atual) e saída `rating`. | `ATR@2`, com `period` igual ao `atr_period` da execução. |

`TECHNICAL_RATINGS_MTF@1` não participa de nenhuma das duas versões; é uma tabela de análise por múltiplos intervalos. A [ficha 108 do relatório de indicadores](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-108) lista variantes do catálogo, não dependências simultâneas. O teste contínuo e a busca trimestral históricos correspondem à edição local de 15 componentes de médias; os parâmetros, gráfico e resultados do exemplo atual seguem a versão @2, grupo `all`. ATR da entrada e linhas de stop dependem da gestão da posição e não são saídas do indicador de rating.

**Categoria:** Pontuação técnica e gestão ATR · **Dados:** BTC/USDT Spot, 1h, Binance real.

### Ideia e regras de referência

Usa a classificação composta Technical Ratings. O grupo de avaliação pode ser médias, osciladores ou combinação.

- **Compra:** Classificação Strong Buy, correspondente a pontuação acima de0,5.
- **Short na referência:** Classificação Strong Sell, correspondente a pontuação abaixo de-0,5.
- **Saída e gestão na referência:** A referência documentada usa stop3×ATR14 e trailing ativado após ganho5×ATR14, a distância2×ATR14 do melhor avanço.

Na simulação Spot deste pacote, short significa **vender o BTC já comprado e aguardar**. Não há empréstimo nem posição vendida. A documentação de referência acima pode descrever inversões long/short que esta adaptação não executa.

### Parâmetros usados

| Parâmetro | Valor utilizado |
|---|---|
| warmup_bars | `240` |
| slippage_bps | `5` |
| min_notional | `5` |
| end_policy | `keep_open` |
| allocation_pct | `95` |
| buy_threshold | `0.5` |
| sell_threshold | `-0.5` |
| atr_period | `14` |
| stop_atr | `3` |
| trail_activation_atr | `5` |
| trail_distance_atr | `2` |
| group | `all` |
| Indicador de referência | `TECHNICAL_RATINGS@3`, `all`, `confirmed_cloud`; `ATR@2` (14) |
| Alocação | 95% do caixa disponível, incluindo a taxa de compra |
| Taxa por lado | `0.001` |
| Slippage por lado | `0.0005` |
| Política final | `keep_open` |
| Passo de quantidade (BTC; política do motor) | `0.000001` |

**Cálculo do exemplo:** Technical Ratings @2, grupo `all`: 15 componentes de médias e 11 de osciladores. O rating é a média entre o rating do grupo de médias e o do grupo de osciladores, com pesos iguais entre os dois grupos; usa `ma_rules=confirmed_cloud`. Compra com rating>0,5 e solicita saída com rating<−0,5, sem exigir cruzamento.

**Execução e adaptações:** sinais de rating confirmados no fechamento, com execução a mercado na abertura seguinte. Aloca 95% do caixa, reservando a taxa de compra; taxa de 0,10% e slippage adverso de 0,05% por lado, mínimo de 5 USDT e passo de 0,000001 BTC. O ATR14 do candle do sinal de compra fica congelado na posição. O stop inicial é preço executado de entrada−3ATR; o trailing ativa quando a máxima desde a entrada alcança entrada+5ATR e acompanha o pico a distância de 2ATR, sem recuar. A proteção efetiva é o maior entre o stop inicial e o trailing; as atualizações no fechamento valem a partir da próxima barra. As séries de stop do gráfico são as calculadas no fechamento, e o marcador do gap mostra o stop vigente na saída. Nesta sessão, o gap atravessou a proteção: a venda ocorreu na abertura menos slippage, abaixo do stop, por `PROTECTIVE_STOP_GAP`. Política final `keep_open`, sem posição aberta no fim e sem venda forçada.

### Exemplo gráfico com dados reais

**Intervalos do exemplo — BTC/USDT, candles de 1h (UTC):**

| Trecho | Início (UTC) | Fim (UTC) | Candles |
|---|---|---|---:|
| Aquecimento | 2026-11-11 21:00 | 2026-11-21 20:00 | 240 |
| Período de negociação | 2026-11-21 21:00 | 2026-11-24 11:00 | 63 |
| Intervalo completo, incluindo aquecimento | 2026-11-11 21:00 | 2026-11-24 11:00 | 303 |

Intervalos, parâmetros e resultados reproduzidos em **14/12/2026** conforme o [backtest indicado](http://localhost:5173/#/sessions/1f0a30a3b7174ac5a1dac03c9b77f03f?run=0426174c471743609878ee9c1af942c7) (`0426174c471743609878ee9c1af942c7`). Os 303 candles, o resumo, os 24 eventos e as séries de patrimônio e indicadores coincidem com o processamento. A [análise de indicadores](http://localhost:5173/#/sessions/1f0a30a3b7174ac5a1dac03c9b77f03f?run=8ffa39b389b54af892fd94f8ff567fc4) (`8ffa39b389b54af892fd94f8ff567fc4`) usa `TECHNICAL_RATINGS@3` com `group=all`, `ma_rules=confirmed_cloud` e saída `rating`, além de `ATR@2` de 14 períodos. Rating e ATR coincidem exatamente nas 303 observações, incluindo os valores indisponíveis iniciais. ATR congelado da entrada, stop efetivo e trailing são estado da posição, preservado no backtest; não são saídas da análise independente, que permanece sem ordens ou resultado financeiro. Os intervalos já publicados permanecem corretos.

[Importar candles do exemplo com 240 barras de aquecimento — JSON Binance](data/21-technical-ratings-strategy-klines-warmup-240.json).

![Technical ratings strategy — candles reais BTC/USDT 1h e execução simulada](images/21-technical-ratings-strategy-warmup-240.png)

**Exemplo lucrativo recalculado na janela com aquecimento:** compra no candle de **2026-11-23T00:00:00Z**, por **61301.725545 USDT/BTC**; venda no candle de **2026-11-23T15:00:00Z**, por **62860.963795 USDT/BTC**. Resultado líquido: **+222.1727 USDT (+2.34% sobre o custo da posição)**. Motivo da saída: `PROTECTIVE_STOP_GAP`. É a última saída natural lucrativa deste arquivo. As duas execuções ocorreram nas aberturas desses candles (`OPEN`); os preços incluem slippage. O percentual é da operação, não do capital inicial.

**Resultado da sessão deste arquivo:** 1 operação encerrada naturalmente, com lucro e nenhuma perda. Patrimônio final: **10222.1727 USDT**; retorno líquido da sessão: **+2.22%**; drawdown máximo por fechamentos: **-1.55%**. Liquidação contábil no fim da amostra: **não**. Ocorrências de ambiguidade: **0**. O saldo final está integralmente em caixa; não houve liquidação forçada.

### Resultado do teste contínuo do histórico completo

O teste contínuo (sem reposição de caixa, distinto da sessão do exemplo com aquecimento) teve **1838 operações encerradas naturalmente**, sendo **509 lucrativas** e **1329 com perda**. Retorno líquido da carteira no período completo, incluindo liquidações contábeis: **-85.57%**; drawdown máximo por fechamentos: **-95.26%**. Os valores não são comparáveis a um teste com empréstimo/short. Houve **14 ocorrências registradas de ambiguidade**. Uma operação selecionada positiva pode coexistir com retorno total negativo.

**Limitação do método:** O exemplo atual combina 15 componentes de médias e 11 osciladores; somente os anexos históricos mantêm o grupo MAs da versão @1. Consenso técnico não é probabilidade de lucro, e a implementação independente pode diferir da plataforma. O teste contínuo acima preserva a versão histórica @1, com 15 médias e nuvem sem deslocamento, alocação de 95%, o slippage de 0,05% por lado, o passo de 0,00001 BTC e suas liquidações contábeis; não foi recalculado com a política da sessão atual.

### Arquivos para conferir

- [Snapshot da análise de indicadores — JSON](fontes/21-technical-ratings-analise.json)
- [Análise reproduzida: rating all e ATR14 — JSON compactado](calculos/21-technical-ratings-strategy-warmup-240-analise.json.gz)
- [Snapshot do backtest da sessão — JSON](fontes/21-technical-ratings-sessao.json)
- [Candles do exemplo com 240 barras de aquecimento — JSON Binance de 12 campos](data/21-technical-ratings-strategy-klines-warmup-240.json)
- [Exemplo recalculado e séries desenhadas — JSON](data/21-technical-ratings-strategy-warmup-240-exemplo.json)
- [Cálculos completos da sessão com aquecimento — JSON compactado](calculos/21-technical-ratings-strategy-warmup-240-completo.json.gz)
- [Parâmetros e política do exemplo atual — JSON](calculos/21-technical-ratings-strategy-warmup-240-parametros.json)
- [Parâmetros do teste contínuo histórico — JSON](calculos/21-technical-ratings-strategy-parametros.json)
- [Busca trimestral da edição histórica — JSON](calculos/21-technical-ratings-strategy-busca.json)
- [Cálculos da sessão trimestral histórica](calculos/busca-trimestral/21-technical-ratings-strategy/2026Q4-completo.json.gz)
- [Teste contínuo histórico: cálculos, sinais, ordens, operações e patrimônio — JSON compactado](calculos/21-technical-ratings-strategy-completo.json.gz)
- [Operações do teste contínuo histórico — CSV](calculos/21-technical-ratings-strategy-operacoes.csv)
- [Patrimônio do teste contínuo histórico por candle — CSV compactado](calculos/21-technical-ratings-strategy-patrimonio.csv.gz)
- [Fonte oficial da estratégia](https://www.tradingview.com/support/solutions/43000628415-technical-ratings-strategy/)

[Voltar ao índice](#indice)

<a id="estrategia-22"></a>
## 22 — Two moving averages crossover

**Código cadastrado no CandleLab:** `TV_TWO_MA_CROSS@1`.

**Categoria:** Cruzamento entre duas médias · **Dados:** BTC/USDT Spot, 1h, Binance real.

### Ideia e regras de referência

Compara uma média rápida com uma lenta. O artigo correspondente é MovingAvg2Line Cross, com períodos ajustáveis.

- **Compra:** Média rápida cruza acima da lenta.
- **Short na referência:** Média rápida cruza abaixo da lenta.
- **Saída e gestão na referência:** O cruzamento oposto pode inverter a posição.

Na simulação Spot deste pacote, short significa **vender o BTC já comprado e aguardar**. Não há empréstimo nem posição vendida. A documentação de referência acima pode descrever inversões long/short que esta adaptação não executa.

### Parâmetros usados

| Parâmetro | Valor utilizado |
|---|---|
| warmup_bars | `240` |
| short_window | `9` |
| long_window | `18` |
| Indicador de referência | `MA_CROSS@1`, `fast=9`, `slow=18` |
| Alocação | Todo o caixa disponível, incluindo a taxa de compra |
| Taxa por lado | `0.001` |
| Slippage por lado | `0` |
| Política final | `keep_open` |
| Passo de quantidade (BTC; política do motor) | `0.000001` |

**Cálculo do exemplo:** SMA9 e SMA18 dos fechamentos. Compra quando a rápida atual supera a lenta e a rápida anterior era menor ou igual à lenta anterior; vende no cruzamento inverso. Igualdade entre as médias no candle atual não dispara sinal.

**Execução e adaptações:** confirma o cruzamento no fechamento e executa a mercado na abertura seguinte. Usa todo o caixa disponível, reservando a taxa de compra; taxa de 0,10% por lado, slippage zero e passo de 0,000001 BTC. Política final `keep_open`, sem posição aberta no fim e sem venda forçada.

### Exemplo gráfico com dados reais

**Intervalos do exemplo — BTC/USDT, candles de 1h (UTC):**

| Trecho | Início (UTC) | Fim (UTC) | Candles |
|---|---|---|---:|
| Aquecimento | 2026-11-11 18:00 | 2026-11-21 17:00 | 240 |
| Período de negociação | 2026-11-21 18:00 | 2026-11-24 15:00 | 70 |
| Intervalo completo, incluindo aquecimento | 2026-11-11 18:00 | 2026-11-24 15:00 | 310 |

Intervalos, parâmetros e resultados reproduzidos em **15/12/2026** conforme o [backtest indicado](http://localhost:5173/#/sessions/8ce32bb6be9641349bef6e1478dcbbf8?run=5ff9af8bbbc2499b96336c6c3df0d0e9) (`5ff9af8bbbc2499b96336c6c3df0d0e9`). Os 310 candles, o resumo, os 6 eventos e as séries de patrimônio e indicadores coincidem com o processamento. A [análise de indicadores](http://localhost:5173/#/sessions/8ce32bb6be9641349bef6e1478dcbbf8?run=104119ed40cb41a4a2864811ef014922) (`104119ed40cb41a4a2864811ef014922`) usa `MA_CROSS@1`, com períodos 9 e 18; as duas médias coincidem exatamente com as séries da estratégia nas 310 observações, incluindo os valores indisponíveis iniciais. A saída complementar `crossing` identifica +1 no cruzamento de alta, −1 no de baixa e 0 quando não há cruzamento; permanece indisponível até ambas as médias estarem prontas. Ela não representa execução durante o aquecimento. A análise permanece sem ordens ou resultado financeiro. Os intervalos já publicados permanecem corretos.

[Importar candles do exemplo com 240 barras de aquecimento — JSON Binance](data/22-two-moving-averages-crossover-klines-warmup-240.json).

![Two moving averages crossover — candles reais BTC/USDT 1h e execução simulada](images/22-two-moving-averages-crossover-warmup-240.png)

**Exemplo lucrativo recalculado na janela com aquecimento:** compra no candle de **2026-11-22T14:00:00Z**, por **60739.82 USDT/BTC**; venda no candle de **2026-11-24T00:00:00Z**, por **61270.92 USDT/BTC**. Resultado líquido: **+67.2837 USDT (+0.67% sobre o custo da posição)**. Motivo da saída: `TV_22_SELL`. É a última saída natural lucrativa deste arquivo. Os timestamps identificam os candles; horários intrabar não são inferidos. O percentual é da operação, não do capital inicial.

**Resultado da sessão deste arquivo:** 1 operação encerrada naturalmente, com lucro e nenhuma perda. Patrimônio final: **10067.2837 USDT**; retorno líquido da sessão: **+0.67%**; drawdown máximo por fechamentos: **-4.12%**. Liquidação contábil no fim da amostra: **não**. Ocorrências de ambiguidade: **0**. O saldo final está integralmente em caixa; não houve liquidação forçada.

### Resultado do teste contínuo do histórico completo

O teste contínuo (sem reposição de caixa, distinto da sessão do exemplo com aquecimento) teve **2394 operações encerradas naturalmente**, sendo **716 lucrativas** e **1678 com perda**. Retorno líquido da carteira no período completo, incluindo liquidações contábeis: **-97.48%**; drawdown máximo por fechamentos: **-98.96%**. Os valores não são comparáveis a um teste com empréstimo/short. Houve **0 ocorrências registradas de ambiguidade**. Uma operação selecionada positiva pode coexistir com retorno total negativo.

**Limitação do método:** Os períodos documentados de referência são 9 e 18. O teste contínuo acima preserva a alocação histórica de 95%, o slippage de 0,05% por lado, o passo de 0,00001 BTC e suas liquidações contábeis; não foi recalculado com a política da sessão atual.

### Arquivos para conferir

- [Snapshot da análise de indicadores — JSON](fontes/22-two-ma-analise.json)
- [Análise reproduzida: médias e cruzamentos — JSON compactado](calculos/22-two-moving-averages-crossover-warmup-240-analise.json.gz)
- [Snapshot do backtest da sessão — JSON](fontes/22-two-ma-sessao.json)
- [Candles do exemplo com 240 barras de aquecimento — JSON Binance de 12 campos](data/22-two-moving-averages-crossover-klines-warmup-240.json)
- [Exemplo recalculado e séries desenhadas — JSON](data/22-two-moving-averages-crossover-warmup-240-exemplo.json)
- [Cálculos completos da sessão com aquecimento — JSON compactado](calculos/22-two-moving-averages-crossover-warmup-240-completo.json.gz)
- [Parâmetros e política do exemplo atual — JSON](calculos/22-two-moving-averages-crossover-warmup-240-parametros.json)
- [Parâmetros do teste contínuo histórico — JSON](calculos/22-two-moving-averages-crossover-parametros.json)
- [Busca trimestral da edição histórica — JSON](calculos/22-two-moving-averages-crossover-busca.json)
- [Cálculos da sessão trimestral histórica](calculos/busca-trimestral/22-two-moving-averages-crossover/2026Q4-completo.json.gz)
- [Teste contínuo histórico: cálculos, sinais, ordens, operações e patrimônio — JSON compactado](calculos/22-two-moving-averages-crossover-completo.json.gz)
- [Operações do teste contínuo histórico — CSV](calculos/22-two-moving-averages-crossover-operacoes.csv)
- [Patrimônio do teste contínuo histórico por candle — CSV compactado](calculos/22-two-moving-averages-crossover-patrimonio.csv.gz)
- [Fonte oficial da estratégia](https://www.tradingview.com/support/solutions/43000599886-movingavg2line-cross/)

[Voltar ao índice](#indice)

<a id="estrategia-23"></a>
## 23 — Volatility expansion-close strategy

**Código cadastrado no CandleLab:** `TV_VOLATILITY_EXPANSION@1`.

**Categoria:** Expansão além de faixa do fechamento · **Dados:** BTC/USDT Spot, 1h, Binance real.

### Ideia e regras de referência

Constrói referências a partir do fechamento e de uma média do True Range multiplicada por um fator. Procura deslocamentos além dessa amplitude.

- **Compra:** Preço alcança a referência superior definida na barra anterior.
- **Short na referência:** Preço alcança a referência inferior definida na barra anterior.
- **Saída e gestão na referência:** Um evento contrário pode inverter a posição. Não há take-profit fixo implícito.

Na simulação Spot deste pacote, short significa **vender o BTC já comprado e aguardar**. Não há empréstimo nem posição vendida. A documentação de referência acima pode descrever inversões long/short que esta adaptação não executa.

### Parâmetros usados

| Parâmetro | Valor utilizado |
|---|---|
| warmup_bars | `240` |
| period | `5` |
| multiplier | `0.75` |
| Indicador de referência | `TRUE_RANGE_MEAN@1`, período `5` |
| Capital inicial | `1000 USDT` |
| Alocação | Todo o caixa disponível, incluindo a taxa de compra |
| Taxa por lado | `0.001` |
| Slippage por lado | `0` |
| Política final | `keep_open` |
| Passo de quantidade (BTC; política do motor) | `0.000001` |

**Cálculo do exemplo:** TR₀=H₀−L₀; depois, TRₜ=max(Hₜ−Lₜ, |Hₜ−Cₜ₋₁|, |Lₜ−Cₜ₋₁|). Médiaₜ=SMA(TR,5); superiorₜ=Cₜ+0,75×Médiaₜ e inferiorₜ=Cₜ−0,75×Médiaₜ. A média só fica disponível após cinco barras; não usa suavização de Wilder.

**Execução e adaptações:** calcula a média simples de cinco True Ranges no fechamento e arma stops em C±0,75×SMA(TR,5), válidos somente para a barra seguinte. Em caixa, arma compra na banda superior; com BTC, venda na inferior. Compra ao maior valor entre abertura e stop quando a máxima alcança o gatilho; vende ao menor entre abertura e stop quando a mínima alcança o gatilho. Se as duas bandas forem tocadas na mesma barra enquanto está em caixa, ignora a compra por ambiguidade; houve uma ocorrência (`AMBIGUOUS_STOP_BAR`). Uma ordem não tocada expira. Usa todo o caixa disponível, reservando a taxa de compra; taxa de 0,10% por lado, slippage zero e passo de 0,000001 BTC. Sem execuções nas 240 barras de aquecimento. Política final `keep_open`, sem posição aberta no fim. Os timestamps identificam o candle, sem inferir o instante de execuções intrabar. O último sinal foi cancelado por falta de barra seguinte (`NO_FUTURE_BAR`).

### Exemplo gráfico com dados reais

**Intervalos do exemplo — BTC/USDT, candles de 1h (UTC):**

| Trecho | Início (UTC) | Fim (UTC) | Candles |
|---|---|---|---:|
| Aquecimento | 2026-11-12 17:00 | 2026-11-22 16:00 | 240 |
| Período de negociação | 2026-11-22 17:00 | 2026-11-24 10:00 | 42 |
| Intervalo completo, incluindo aquecimento | 2026-11-12 17:00 | 2026-11-24 10:00 | 282 |

Intervalos, parâmetros e resultados reproduzidos em **15/12/2026** conforme o [backtest indicado](http://localhost:5173/#/sessions/68728fe287f04518b523d48aa720735c?run=79c09cd48de046c390e6b9328fe0ab8a) (`79c09cd48de046c390e6b9328fe0ab8a`). Os 282 candles, o resumo, os 86 eventos e as séries de patrimônio e indicadores coincidem com o processamento. A [análise de indicadores](http://localhost:5173/#/sessions/68728fe287f04518b523d48aa720735c?run=5520e517d07a4ec2895dcdce0eebf112) (`5520e517d07a4ec2895dcdce0eebf112`) usa `TRUE_RANGE_MEAN@1`, com período 5; a média do True Range coincide exatamente nas 282 observações. As bandas de expansão são calculadas pela estratégia a partir dessa média. Os intervalos já publicados permanecem corretos. O capital inicial desta sessão é **1.000 USDT**.

[Importar candles do exemplo com 240 barras de aquecimento — JSON Binance](data/23-volatility-expansion-close-strategy-klines-warmup-240.json).

![Volatility expansion-close strategy — candles reais BTC/USDT 1h e execução simulada](images/23-volatility-expansion-close-strategy-warmup-240.png)

**Exemplo lucrativo recalculado na janela com aquecimento:** compra no candle de **2026-11-23T13:00:00Z**, por **61624.23 USDT/BTC**; venda no candle de **2026-11-23T14:00:00Z**, por **63189.88 USDT/BTC**. Resultado líquido: **+23.3789 USDT (+2.34% sobre o custo da posição)**. Motivo da saída: `TV_23_STOP_SELL`. É a última saída natural lucrativa deste arquivo. Os timestamps identificam os candles; horários intrabar não são inferidos. O percentual é da operação, não do capital inicial.

**Resultado da sessão deste arquivo:** 3 operações encerradas naturalmente, das quais 2 com lucro e 1 com perda. Patrimônio final: **1008.2308 USDT**; retorno líquido da sessão: **+0.82%**; drawdown máximo por fechamentos: **-2.67%**. Liquidação contábil no fim da amostra: **não**. Ocorrências de ambiguidade: **1**. O saldo final está integralmente em caixa; não houve liquidação forçada.

### Resultado do teste contínuo do histórico completo

O teste contínuo (sem reposição de caixa, distinto da sessão do exemplo com aquecimento) teve **2694 operações encerradas naturalmente**, sendo **703 lucrativas** e **1991 com perda**. Retorno líquido da carteira no período completo, incluindo liquidações contábeis: **-99.95%**; drawdown máximo por fechamentos: **-99.95%**. Os valores não são comparáveis a um teste com empréstimo/short. Houve **1391 ocorrências registradas de ambiguidade**. Uma operação selecionada positiva pode coexistir com retorno total negativo.

**Limitação do método:** A figura usa média simples do True Range, período 5 e fator 0,75. As referências são gatilhos de compra e de saída da posição Spot. O teste contínuo acima preserva o capital inicial de 10.000 USDT, a alocação histórica de 95%, o slippage de 0,05% por lado e o passo de 0,00001 BTC; não foi recalculado com a política da sessão atual de 1.000 USDT.

### Arquivos para conferir

- [Snapshot da análise de indicadores — JSON](fontes/23-volatility-expansion-analise.json)
- [Análise reproduzida: média do True Range — JSON compactado](calculos/23-volatility-expansion-close-strategy-warmup-240-analise.json.gz)
- [Snapshot do backtest da sessão — JSON](fontes/23-volatility-expansion-sessao.json)
- [Candles do exemplo com 240 barras de aquecimento — JSON Binance de 12 campos](data/23-volatility-expansion-close-strategy-klines-warmup-240.json)
- [Exemplo recalculado e séries desenhadas — JSON](data/23-volatility-expansion-close-strategy-warmup-240-exemplo.json)
- [Cálculos completos da sessão com aquecimento — JSON compactado](calculos/23-volatility-expansion-close-strategy-warmup-240-completo.json.gz)
- [Parâmetros e política do exemplo atual — JSON](calculos/23-volatility-expansion-close-strategy-warmup-240-parametros.json)
- [Parâmetros do teste contínuo histórico — JSON](calculos/23-volatility-expansion-close-strategy-parametros.json)
- [Busca trimestral da edição histórica — JSON](calculos/23-volatility-expansion-close-strategy-busca.json)
- [Cálculos da sessão trimestral histórica](calculos/busca-trimestral/23-volatility-expansion-close-strategy/2026Q4-completo.json.gz)
- [Teste contínuo histórico: cálculos, sinais, ordens, operações e patrimônio — JSON compactado](calculos/23-volatility-expansion-close-strategy-completo.json.gz)
- [Operações do teste contínuo histórico — CSV](calculos/23-volatility-expansion-close-strategy-operacoes.csv)
- [Patrimônio do teste contínuo histórico por candle — CSV compactado](calculos/23-volatility-expansion-close-strategy-patrimonio.csv.gz)
- [Fonte oficial da estratégia](https://www.tradingview.com/support/solutions/43000599890-volty-expan-close-strategy/)

[Voltar ao índice](#indice)

## Fontes e validação

- [Arquivos públicos da Binance](https://github.com/binance/binance-public-data)
- [Ordens e emulação de estratégias do TradingView](https://www.tradingview.com/pine-script-docs/concepts/strategies/)
- [Technical Ratings — grupo de médias](https://www.tradingview.com/support/solutions/43000614331-technical-ratings/)

Os links oficiais de cada estratégia estão nas respectivas fichas. Este pacote é uma implementação independente e didática; não houve certificação de igualdade numérica com os scripts atuais do TradingView. ADX Breakout é uma adaptação explícita; SAR usa mudança de lado ao fechamento. As regras de Spot e de execução também diferem do emulador nativo.
