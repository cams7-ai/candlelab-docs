# JSONs de candles para tutorial BTC/USDT

Este pacote contém 18 conjuntos sintéticos de candles **idênticos numericamente aos gráficos do tutorial**.

O JSON enviado como exemplo segue o formato Binance Spot `/api/v3/klines` com **12 posições por candle** e intervalo de **1 minuto**. Os arquivos `data/*-binance-klines.json` seguem a mesma disposição de índices, mas são candles **sintéticos de 1 hora**, pois assim foram desenhados os gráficos originais.

| Índice | Campo |
|---|---|
| 0 | Abertura UTC em milissegundos |
| 1 | Abertura (string) |
| 2 | Máxima (string) |
| 3 | Mínima (string) |
| 4 | Fechamento (string) |
| 5 | Volume-base sintético (string) |
| 6 | Fechamento UTC em milissegundos |
| 7 | Volume sintético em USDT (string) |
| 8 | Número simulado de trades (inteiro) |
| 9 | Volume sintético de compra taker em BTC (string) |
| 10 | Volume sintético de compra taker em USDT (string) |
| 11 | Campo ignorado ("0") |

Os índices 7–10 são preenchidos por simulação determinística. Os arquivos **não são payloads autênticos retornados pela Binance**. Os preços, timestamps e volumes-base originais são preservados.

## Hipóteses dos campos auxiliares

- Preço médio estimado: `(open + high + low + close) / 4`, dentro dos limites do candle; não representa um VWAP observado.
- Volume em USDT: volume-base × preço médio estimado.
- Número de trades: volume-base dividido por um tamanho médio simulado entre 0,0001 e 0,0005 BTC, arredondado para inteiro, com mínimo de 1.
- Volume de compra taker em BTC: fração simulada entre 35% e 65% do volume-base.
- Volume de compra taker em USDT: volume taker em BTC já arredondado × preço médio estimado. Assume-se o mesmo preço médio para compras e vendas taker.

As faixas são escolhas didáticas sem calibração com dados reais. Não permitem inferir fluxo de ordens ou liquidez de mercado. Os volumes usam strings com 8 casas decimais; o número de trades é inteiro.

Para reproduzir os valores, execute `python3 tutorial_estrategias_cripto_candles/simular_campos_klines.py` a partir da raiz do repositório. O script usa SHA-256 dos campos originais de cada candle, sem aleatoriedade variável entre execuções. Cada arquivo de metadados registra as fórmulas e suas limitações.

O arquivo `data/<estrategia>-metadados.json` contém os sinais COMPRA/VENDA, a descrição da estratégia, o resumo do processamento e a associação com a imagem. O arquivo original `data/<estrategia>.json` permanece preservado, exceto pelos sinais e resultados dos exemplos 01 a 18, atualizados conforme descrito abaixo.

Não compare os resultados sintéticos com os 301 candles reais fornecidos: são períodos, intervalos e bases de preços diferentes. Caso a intenção seja analisar candles reais, será necessário refazer gráficos e exemplos, com regras de sinal verificáveis e sem garantia de trades lucrativos.

## Exemplo 01 atualizado com processamento do CandleLab

Em 16/12/2026, o exemplo Trend Following foi alinhado ao processamento `4facc055a6bc402090803290d3d7e3e4` da sessão `34c8af5723004bf1ba54318e41e3b960`. Os 66 candles OHLCV e o arquivo `data/trend-following-binance-klines.json` foram conferidos contra a API e permanecem inalterados e sintéticos. As EMAs são **5/6**, a compra é em 12/01/2026 às 18h e a venda em 14/01/2026 às 02h UTC. O retorno de **4,291396991118%** é o retorno do backtest sobre 1.000 USDT, com taxas e arredondamento da quantidade.

`data/trend-following-processamento.json` preserva a exportação da sessão, dataset, processamento, candles, indicadores, eventos e patrimônio. Os sinais de `trend-following.json` e `trend-following-metadados.json` são os preenchimentos dessa execução; `resultado_processamento` contém o resumo exato da API. Este exemplo não utiliza mais entradas/saídas escolhidas manualmente nem o campo `retorno_liquido_hipotetico_percentual`. Os exemplos 02 a 18 também foram atualizados conforme descrito abaixo.

Para reproduzir o gráfico offline, com Matplotlib instalado: `python3 tutorial_estrategias_cripto_candles/gerar_grafico_trend_following.py`.

## Exemplo 02 atualizado com processamento do CandleLab

Em 16/12/2026, o exemplo Momentum foi alinhado ao processamento `29c2e342116047d1ad0820b9b2417ef4` da sessão `4c6ce76eaee34d61b23563ecb046f2ba`. Os 66 candles OHLCV e `data/momentum-binance-klines.json` foram conferidos contra a API e permanecem inalterados e sintéticos. Os indicadores são **ROC(25), EMA(10) e média dos 20 volumes anteriores**. As duas operações em 13/01/2026 UTC compram às 03h e 07h e vendem às 06h e 19h, respectivamente. O retorno líquido total é **2,638603129022%** sobre 1.000 USDT, com taxas e arredondamento da quantidade.

`data/momentum-processamento.json` preserva sessão, dataset, processamento, candles, indicadores, eventos e patrimônio. Os sinais de `momentum.json` e `momentum-metadados.json` são os quatro preenchimentos dessa execução; `resultado_processamento` contém o resumo exato da API. Os antigos campos de preço único de compra/venda e `retorno_liquido_hipotetico_percentual` foram removidos, pois não descrevem as duas operações registradas.

Para reproduzir o gráfico offline, com Matplotlib instalado: `python3 tutorial_estrategias_cripto_candles/gerar_grafico_momentum.py`.

## Exemplo 03 atualizado com processamento do CandleLab

Em 16/12/2026, o exemplo Mean Reversion foi alinhado ao processamento `aa0cfbdf2b8440669c1611b1f302f07f` da sessão `f4ee7ecbb7854271b1a1281c3071a906`. Os 66 candles OHLCV e `data/mean-reversion-binance-klines.json` foram conferidos contra a API e permanecem inalterados e sintéticos. A estratégia é **MEAN_REVERSION@2**, com **Bollinger(32, 0,5), SMA(32) e ADX(10) abaixo de 25**. A compra executa em 13/01/2026 às 16h e a venda às 19h UTC. O retorno líquido é **0,458565731006%** sobre 1.000 USDT, com taxas e arredondamento da quantidade.

`data/mean-reversion-processamento.json` preserva sessão, dataset, processamento, candles, indicadores, eventos e patrimônio. Os sinais de `mean-reversion.json` e `mean-reversion-metadados.json` são os preenchimentos dessa execução; `resultado_processamento` contém o resumo exato da API. O campo `retorno_liquido_hipotetico_percentual` foi substituído pelo resumo do processamento.

Para reproduzir o gráfico offline, com Matplotlib instalado: `python3 tutorial_estrategias_cripto_candles/gerar_grafico_mean_reversion.py`.

## Exemplo 04 atualizado com processamento do CandleLab

Em 16/12/2026, o exemplo Grid Trading foi alinhado ao processamento `96296b6c756349a3b90309d1d1836ce5` da sessão `23731db374f34156a59253d89900d78a`. Os 66 candles OHLCV e `data/grid-trading-binance-klines.json` foram conferidos contra a API e permanecem inalterados e sintéticos. A estratégia é **GRID_TRADING@1**, com **lookback 25, levels 2 e spacing_mode range**. O ATR 14 e o multiplicador 1 constam dos parâmetros, mas não determinam o espaçamento neste modo.

A compra executa na abertura do candle de 13/01/2026 às 02h por 93.430,91 USDT e a venda dentro do candle das 06h por 95.452,635 USDT. A API registra a venda em 06:59:59.999 UTC como convenção do preenchimento limitado por OHLC, sem horário intrabar conhecido. O retorno líquido é **0,979837041843%** sobre 1.000 USDT, com orçamento de 500 USDT por lote, taxas e arredondamento da quantidade.

`data/grid-trading-processamento.json` preserva sessão, dataset, processamento, candles, níveis, todos os eventos e patrimônio. Os sinais de `grid-trading.json` e `grid-trading-metadados.json` são os dois preenchimentos dessa execução; `time_utc` preserva o timestamp do registro e `candle_open_time_utc` identifica a abertura do candle correspondente. `resultado_processamento` contém o resumo exato da API e substitui `retorno_liquido_hipotetico_percentual`. As tentativas sem execução estão preservadas na exportação completa.

Para reproduzir o gráfico offline, com Matplotlib instalado: `python3 tutorial_estrategias_cripto_candles/gerar_grafico_grid_trading.py`.

## Exemplo 05 atualizado com processamento do CandleLab

Em 16/12/2026, o exemplo Breakout foi alinhado ao processamento `84a49c7c7e4a4d5fa0a9830aaecca5fd` da sessão `0db9a4a255d54c61ab3c86864c7d50ab`. Os 66 candles OHLCV e `data/breakout-binance-klines.json` foram conferidos contra a API e permanecem inalterados e sintéticos. A estratégia é **BREAKOUT@1**, com resistência dos **20 candles anteriores**, **ATR(14)**, trailing stop de **2 ATR**, mínimo ATR de **0,1%** e stop percentual de **3%**.

A compra executa em 13/01/2026 às 14h UTC por 96.043,20 USDT. Não houve venda: a posição final de 0,010401 BTC permanece aberta, avaliada no último fechamento de 101.947,68 USDT. O retorno patrimonial é **6,04135511568%** sobre 1.000 USDT, incluindo a taxa de compra e sem descontar uma venda futura. O lucro realizado é zero; o ganho registrado é não realizado.

`data/breakout-processamento.json` preserva sessão, dataset, processamento, candles, indicadores, eventos e patrimônio. Os sinais de `breakout.json` e `breakout-metadados.json` contêm somente o preenchimento de compra; `resultado_processamento` contém o resumo exato da API. Os campos `preco_venda_usdt` e `retorno_liquido_hipotetico_percentual` foram removidos. As taxas configuradas de compra e venda nos metadados refletem a sessão; somente a taxa do preenchimento de compra foi efetivamente cobrada.

Para reproduzir o gráfico offline, com Matplotlib instalado: `python3 tutorial_estrategias_cripto_candles/gerar_grafico_breakout.py`.

## Exemplo 06 atualizado com processamento do CandleLab

Em 16/12/2026, o exemplo Swing Trading foi alinhado ao processamento `592fe9902c7946edb37533c7f7164f5a` da sessão `bfb53781c5704a238989127949db1b70`. Os 66 candles OHLCV e `data/swing-trading-binance-klines.json` foram conferidos contra a API e permanecem inalterados e sintéticos. A estratégia é **SWING_TRADING@1**, com **lookback 14**, **min_reward_risk 0,5** e stop de **3%**. A SMA(20) e a tolerância de 1% da mínima em relação ao suporte são fixas no motor.

A compra executa em 14/01/2026 às 14h UTC por 95.696,70 USDT e a venda às 17h por 96.557,04 USDT. A venda é confirmada quando o fechamento supera o alvo guardado de 96.316,56 USDT, correspondente à resistência do sinal de entrada; um toque intrabar não basta. O retorno líquido é **0,697415246814%** sobre 1.000 USDT, considerando taxas e arredondamento da quantidade.

`data/swing-trading-processamento.json` preserva sessão, dataset, processamento, candles, indicadores, eventos e patrimônio. Os sinais de `swing-trading.json` e `swing-trading-metadados.json` são os preenchimentos dessa execução; `resultado_processamento` contém o resumo exato da API e substitui `retorno_liquido_hipotetico_percentual`.

Para reproduzir o gráfico offline, com Matplotlib instalado: `python3 tutorial_estrategias_cripto_candles/gerar_grafico_swing_trading.py`.

## Exemplo 07 atualizado com processamento do CandleLab

Em 16/12/2026, o exemplo Scalping foi alinhado ao processamento `fe9669a6a72e404d92200589a3fc5706` da sessão `b1aef27d062d427291b6fd2ef7a0a0db`. Os 66 candles OHLCV, `data/scalping-binance-klines.json` e o auxiliar `data/scalping-data-01.json` foram conferidos contra a API e permanecem inalterados e sintéticos. A estratégia é **SCALPING@1**, com VWAP diária UTC, spread máximo **10 bps**, alvo **0,5%**, **max_hold 6** e stop de **3%**.

As três operações compram no ask e vendem no bid das observações de abertura seguintes. A capacidade fixa de 0,01 BTC limita a quantidade de cada compra; o spread sintético de 5 USDT está incluído nos preços. As duas primeiras saídas satisfazem apenas o limite de tempo; a terceira satisfaz alvo e tempo. O retorno líquido total é **0,95932958%** sobre 1.000 USDT, com taxas totais de 5,7497042 USDT.

`data/scalping-processamento.json` preserva sessão, dataset, processamento, a string exata de `parameters.auxiliary_json`, candles, indicadores, eventos e patrimônio. Os sinais de `scalping.json` e `scalping-metadados.json` são os seis preenchimentos; `resultado_processamento` contém o resumo da API. Os antigos campos de preço único de compra/venda e `retorno_liquido_hipotetico_percentual` foram removidos. Os parâmetros escalares e o caminho do auxiliar estão nos JSONs de apoio; o snapshot completo está na exportação.

Para reproduzir o gráfico offline, com Matplotlib instalado: `python3 tutorial_estrategias_cripto_candles/gerar_grafico_scalping.py`.

## Exemplo 08 atualizado com processamento do CandleLab

Em 16/12/2026, o exemplo Arbitragem foi alinhado ao processamento `8fcc8e703366409896e02bae9cc1a247` da sessão `85f47d97757740cda659ed4247432fab`. Os 66 candles OHLCV, `data/arbitragem-binance-klines.json` e o auxiliar `data/arbitragem-data-03.json` foram conferidos contra a API e permanecem inalterados e sintéticos. A estratégia é **ARBITRAGE@1**, com margem mínima de **1 bp**, `transfer_rate=0` e taxa de **0,10%** por perna.

Uma operação atômica A→B compra 0,01 BTC no ask A de 94.914,25 USDT e vende no bid B de 95.244,25 USDT, no mesmo instante de 13/01/2026 às 02h UTC. O lucro líquido é **1,398415 USDT** e o retorno sobre a carteira inicial de 1.000 USDT é **0,1398415%**. O retorno sobre o desembolso da compra é aproximadamente 0,14718738%, com outro denominador. O segundo sinal é descartado às 03h por `NET_EDGE_DISAPPEARED`.

`data/arbitragem-processamento.json` preserva sessão, dataset, processamento, a string exata de `parameters.auxiliary_json`, candles, indicador, eventos e patrimônio. `edge_bps` é margem bruta, sem taxas; a margem líquida de revalidação é derivada das quotes e dos custos. Os sinais de `arbitragem.json` e `arbitragem-metadados.json` são os dois preenchimentos atômicos; `resultado_processamento` substitui `retorno_liquido_hipotetico_percentual`. O snapshot completo está na exportação.

Para reproduzir o gráfico offline, com Matplotlib instalado: `python3 tutorial_estrategias_cripto_candles/gerar_grafico_arbitragem.py`.

## Exemplo 09 atualizado com processamento do CandleLab

Em 17/12/2026, o exemplo DCA foi alinhado ao processamento `5209fcdd9f59419cbb002e306cd34145` da sessão `e4c7f50b923c4cf7834b4effd8bb7c97`, concluído em 16/12/2026. Os 66 candles OHLCV e `data/dca-binance-klines.json` foram conferidos contra a API e permanecem inalterados e sintéticos. A estratégia é **DCA@1**, com **every_candles 24** e **start_index 1**, três parcelas fixas de caixa inicial/3 incluindo taxas, sem arquivo auxiliar, stop ou venda automática.

As compras executam em 12, 13 e 14/01/2026 às 01h UTC, acumulando **0,010466 BTC**. A posição permanece aberta, avaliada no último fechamento de **98.511,36 USDT**. O retorno patrimonial é **3,114265453914%** sobre 1.000 USDT, após taxas de compra e sem taxa de venda futura; o lucro realizado é zero. O preço médio sem taxas de **95.440,31730 USDT/BTC** é derivado das execuções e difere do custo médio com taxas de **95.535,75762 USDT/BTC**.

`data/dca-processamento.json` preserva sessão, dataset, processamento, candles, eventos e patrimônio. Não há séries técnicas: `series_metadata={}` e os 66 pontos de indicadores têm `values={}`. Os sinais de `dca.json` e `dca-metadados.json` contêm apenas as três compras; `resultado_processamento` guarda o resumo da API e `metricas_derivadas` registra as médias e suas fórmulas. Os campos `preco_venda_usdt` e `retorno_liquido_hipotetico_percentual` foram removidos. As taxas configuradas de compra e venda nos metadados refletem a sessão; somente as compras geraram cobrança.

Para reproduzir o gráfico offline, com Matplotlib instalado: `python3 tutorial_estrategias_cripto_candles/gerar_grafico_dca.py`.

## Exemplo 10 atualizado com processamento do CandleLab

Em 17/12/2026, o exemplo Market Making foi alinhado ao processamento `cee28b6590384c65b66651750f2db394` da sessão `a4d8bf2df5134f0b86751276b301c013`. Os 66 candles OHLCV, `data/market-making-binance-klines.json` e o auxiliar `data/market-making-data-02.json` foram conferidos contra a API e permanecem inalterados e sintéticos. A estratégia é **MARKET_MAKING@1**, com stop de **3%**, taxa por preenchimento de **0,10%** e capacidade auxiliar de **0,02 BTC**.

As flags de 13/01/2026 às 00h e 17h UTC confirmam a compra e a venda nos preços cotados no candle anterior: **93.785,09** e **97.107,54 USDT**, respectivamente, quantidade de **0,010652 BTC**. O retorno líquido sobre 1.000 USDT é **3,335734910524%**. Há ainda 63 registros `PASSIVE_ORDER_NOT_FILLED` e 1 `NO_FUTURE_OPEN`; o snapshot não simula fila ou execução passiva real.

`data/market-making-processamento.json` preserva sessão, dataset, processamento, a string exata de `parameters.auxiliary_json`, candles, bid/ask, todos os eventos e patrimônio. O spread de 5 USDT é derivado das quotes, e as flags vêm do auxiliar. Os sinais de `market-making.json` e `market-making-metadados.json` são os dois preenchimentos; `resultado_processamento` substitui `retorno_liquido_hipotetico_percentual`. A variação de preço entre as execuções inclui exposição de inventário; não representa captura isolada do spread.

Para reproduzir o gráfico offline, com Matplotlib instalado: `python3 tutorial_estrategias_cripto_candles/gerar_grafico_market_making.py`.

## Exemplo 11 atualizado com processamento do CandleLab

Em 17/12/2026, o exemplo Pairs Trading foi alinhado ao processamento `db0d25d5fddf460db72ce510f4c2a2f5` da sessão `d1d8fb766efc48caa59ead523127b57b`. Os 66 candles BTC de `data/pairs-trading-binance-klines.json` e as observações ETH de `data/pairs-trading-data-01.json` foram conferidos contra a API e permanecem inalterados e sintéticos. A estratégia é **PAIRS_TRADING@1**, com período **20**, entrada abaixo de **-2**, saída na normalização para **z ≥ 0** ou desvio abaixo de **-4**, stop BTC de **3%** e empréstimo ETH de **0,00001 por candle**.

A execução mantém BTC comprado e ETH vendido: um par é encerrado e outro permanece aberto, com **0,005157 BTC** e **0,162972 ETH vendidos**. Os seis preenchimentos são identificados por `asset`; venda de ETH inicia a posição vendida, e compra de ETH a encerra. O retorno patrimonial total é **0,0518916724217%**, incluindo as duas pernas, taxas e empréstimo, com patrimônio final de **1.000,518916724217 USDT**. O valor líquido das posições de **-0,0950319 USDT** desconta a obrigação ETH; não é o valor isolado de BTC.

`data/pairs-trading-processamento.json` preserva sessão, dataset, processamento, auxiliar serializado, candles BTC, z-score, fechamento ETH, posições, eventos e patrimônio. Atenção ao nome `eth_price`: no auxiliar significa abertura ETH, mas na série de indicadores representa o fechamento ETH. Os JSONs de apoio contêm os seis preenchimentos, `resultado_processamento` e `custos_derivados`. Os antigos campos de preço único de compra/venda e `retorno_liquido_hipotetico_percentual` foram removidos. O gráfico representa as duas pernas; o snapshot ETH não contém OHLC completo.

Para reproduzir o gráfico offline, com Matplotlib instalado: `python3 tutorial_estrategias_cripto_candles/gerar_grafico_pairs_trading.py`.

## Exemplo 12 atualizado com processamento do CandleLab

Em 17/12/2026, o exemplo Machine Learning foi alinhado ao processamento `c006fb8f6a9744f68869716b59a3a729` da sessão `e440a5dd93ef443aa4bfe40ad66c1406`. Os 66 candles de `data/machine-learning-binance-klines.json` e as probabilidades de `data/machine-learning-data-01.json` foram conferidos contra a API e permanecem inalterados e sintéticos. A estratégia é **MACHINE_LEARNING@1**, com compra acima de **0,6**, venda abaixo de **0,5** e stop de **3%**.

O modelo declarado é `modelo-sintetico-momentum-5-v1-nao-treinado`; não há comprovação de treino ou calibração. A compra executa em 12/01/2026 às 21h UTC por **95.230,41 USDT** e a venda em 14/01 às 04h por **99.477,58 USDT**, quantidade **0,010490 BTC**. O retorno líquido é **4,25103264849%** sobre 1.000 USDT, com patrimônio final de **1.042,5103264849 USDT** e posição zerada.

`data/machine-learning-processamento.json` preserva sessão, dataset, processamento, auxiliar serializado com `model_id` e `trained_until_ms`, candles, probabilidade, eventos e patrimônio. Os JSONs de apoio contêm os dois preenchimentos e `resultado_processamento`, que substitui `retorno_liquido_hipotetico_percentual`. A probabilidade é externa; o motor aplica os limiares no fechamento e executa na abertura seguinte, sem treinar o modelo nem revalidar a probabilidade do novo candle antes da ordem.

Para reproduzir o gráfico offline, com Matplotlib instalado: `python3 tutorial_estrategias_cripto_candles/gerar_grafico_machine_learning.py`.

## Exemplo 13 atualizado com processamento do CandleLab

Em 17/12/2026, o exemplo Trend Following + ADX + ATR foi alinhado ao processamento `fb9389edfce7483485f5c035fd15e464` da sessão `bfb48c0e54144c7d823435b0cf428efe`. Os 66 candles de `data/ema-adx-atr-binance-klines.json` foram conferidos contra a API e permanecem inalterados e sintéticos. A estratégia é **EMA_ADX_ATR@1**, sem auxiliar, com **EMA 8/21, ADX e ATR 14, ADX acima de 25, trailing de 2 ATR e stop percentual de 3%**.

O processamento encerra **três operações**, uma vencedora e duas perdedoras, com retorno líquido de **1,021571433349%** sobre 1.000 USDT. As três saídas ocorrem por fechamento abaixo da EMA longa (`EMA_ADX_ATR_SELL`); o trailing ATR e o stop percentual não disparam. Nas duas últimas operações, a saída é decidida no primeiro fechamento após a compra, sem stop ATR anterior disponível.

`data/ema-adx-atr-processamento.json` preserva sessão, dataset, processamento, candles, EMAs, ADX, ATR, trailing stop, eventos e patrimônio. O gráfico mantém o aquecimento e separa os segmentos de trailing entre operações, inclusive os dois pontos isolados finais. Os JSONs de apoio contêm os seis preenchimentos, `resultado_processamento` e `operacoes_derivadas`; os antigos campos de preço único e `retorno_liquido_hipotetico_percentual` foram removidos.

Para reproduzir o gráfico offline, com Matplotlib instalado: `python3 tutorial_estrategias_cripto_candles/gerar_grafico_ema_adx_atr.py`.

## Exemplo 14 atualizado com processamento do CandleLab

Em 18/12/2026, o exemplo RSI + Bollinger Bands foi alinhado ao processamento `94160f17f1534967ae3efbafbd36d313` da sessão `fd41d3422c294aaa95fb5cbf7bd77643`. Os 66 candles de `data/rsi-bollinger-binance-klines.json` foram conferidos contra a API e permanecem inalterados e sintéticos. A estratégia é **RSI_BOLLINGER@2**, sem auxiliar, com **Bollinger(30, 1), SMA(30), RSI(14), recuperação 43 e stop de 3%**.

A compra executa em 13/01/2026 às 08h UTC por **94.911,95 USDT** e a venda às 18h por **95.564,70 USDT**, quantidade **0,010525 BTC**. A recuperação do RSI e o retorno do fechamento para dentro das bandas coincidem no candle das 07h. A saída é confirmada no fechamento das 17h, ao superar a média; não espera a banda superior nem usa stop abaixo do fundo. O retorno líquido é **0,486542700875%** sobre 1.000 USDT.

`data/rsi-bollinger-processamento.json` preserva sessão, dataset, processamento, candles, bandas, SMA, RSI, eventos e patrimônio. Os JSONs de apoio contêm os dois preenchimentos e `resultado_processamento`, que substitui `retorno_liquido_hipotetico_percentual`. O gráfico usa as séries da API, com aquecimento original e recuperação no nível 43.

Para reproduzir o gráfico offline, com Matplotlib instalado: `python3 tutorial_estrategias_cripto_candles/gerar_grafico_rsi_bollinger.py`.

## Exemplo 15 atualizado com processamento do CandleLab

Em 18/12/2026, o exemplo Breakout + Volume + ATR foi alinhado ao processamento `a2046d95364840b48b3b06a0a52cb865` da sessão `266cb667a1954cafb629701b3eff30a5`. Os 66 candles de `data/breakout-volume-atr-binance-klines.json` foram conferidos contra a API e permanecem inalterados e sintéticos. A estratégia é **BREAKOUT_VOLUME_ATR@1**, sem auxiliar, com resistência dos **20 candles anteriores**, **ATR(14)**, trailing de **2 ATR**, mínimo ATR de **0,1%**, volume acima da média dos **20 candles anteriores** e stop percentual de **3%**.

A compra executa em 13/01/2026 às 12h UTC por **96.154,22 USDT**, quantidade **0,010389 BTC**. Não houve venda: a posição final permanece aberta, avaliada no último fechamento de **102.014,02 USDT**. O retorno patrimonial é **5,987851600842%** sobre 1.000 USDT, após taxa de compra e sem taxa de venda futura; o ganho é não realizado. O volume do sinal foi **2,20897284 vezes** a média anterior.

`data/breakout-volume-atr-processamento.json` preserva sessão, dataset, processamento, candles, resistência, ATR, média de volume, trailing stop, eventos e patrimônio. Os JSONs de apoio contêm apenas o preenchimento de compra e `resultado_processamento`; os campos `preco_venda_usdt` e `retorno_liquido_hipotetico_percentual` foram removidos. As taxas configuradas de compra e venda refletem a sessão; somente a compra gerou cobrança. O gráfico usa as séries exportadas e identifica a posição aberta, sem venda fictícia.

Para reproduzir o gráfico offline, com Matplotlib instalado: `python3 tutorial_estrategias_cripto_candles/gerar_grafico_breakout_volume_atr.py`.

## Exemplo 16 atualizado com processamento do CandleLab

Em 18/12/2026, o exemplo MACD + EMA + RSI foi alinhado ao processamento `5ec75f16352844c2b79c2bb830da0886` da sessão `190ad54c3b8d4860b3871d5ce92bf5ee`. Os 66 candles de `data/macd-ema-rsi-binance-klines.json` foram conferidos contra a API e permanecem inalterados e sintéticos. A estratégia é **MACD_EMA_RSI@1**, sem auxiliar, com **MACD(12,26,9) fixo, EMA(21), RSI(14), faixa inclusiva 40–70 e stop de 3%**.

O processamento concluiu **sem sinais nem operações**. Após o aquecimento completo, não houve cruzamento altista do MACD; `events=[]`. O caixa e o patrimônio permanecem em **1.000 USDT**, retorno **0%**, taxas zero e posição zerada. A taxa de acerto é nula, por ausência de operações encerradas. A linha de sinal aparece no 34º candle, mas a regra exige seu valor anterior e só fica apta no 35º.

`data/macd-ema-rsi-processamento.json` preserva sessão, dataset, processamento, candles, MACD, linha de sinal, EMA, RSI, eventos vazios e patrimônio. Os JSONs de apoio têm `sinais=[]` e `resultado_processamento`; os campos de preço hipotético de compra/venda e `retorno_liquido_hipotetico_percentual` foram removidos. O gráfico não inventa marcadores de execução e mostra o patrimônio constante. As taxas configuradas de compra e venda refletem a sessão; não houve cobrança.

Para reproduzir o gráfico offline, com Matplotlib instalado: `python3 tutorial_estrategias_cripto_candles/gerar_grafico_macd_ema_rsi.py`.

## Exemplo 17 atualizado com processamento do CandleLab

Em 18/12/2026, o exemplo Grid + ADX + ATR foi alinhado ao processamento `f5f1ae1f668a448a883c7f3a298f04aa` da sessão `59139dd9add0489e93fd2cbcea1413cc`. Os 66 candles de `data/grid-adx-atr-binance-klines.json` foram conferidos contra a API e permanecem inalterados e sintéticos. A estratégia é **GRID_ADX_ATR@1**, com **lookback 24, levels 1, ADX/ATR 5, limite ADX 100, espaçamento 2,5 ATR e stop de 3%**. O limite ADX desta execução permite tendência forte; não demonstra um filtro restrito à lateralização.

A grade se forma em 13/01/2026 às 00h UTC, congelando piso **93.485,51**, centro **95.399,885**, teto **97.314,26 USDT** e espaçamento **1.625,410159306178 USDT**. Há dois ciclos completos: compra/venda nos candles de 13/01 às 01h/06h e de 14/01 às 08h/15h UTC. A segunda compra executa na abertura abaixo do limite; os demais preenchimentos são toques intrabar registrados no fechamento, sem horário exato conhecido. Foram 42 sinais, 4 preenchimentos e 38 descartes (37 `LIMIT_NOT_TOUCHED`, 1 `NO_FUTURE_OPEN`). O patrimônio final é **1.030,602184396037 USDT**, retorno **+3,060218439604%**, taxas **4,030429868300 USDT** e posição zerada.

`data/grid-adx-atr-processamento.json` preserva sessão, dataset, processamento, candles, cinco séries, 84 eventos e patrimônio. Os JSONs de apoio contêm os quatro preenchimentos e o resumo exato; preços e retorno hipotéticos foram removidos. O gráfico usa séries exportadas, com limite de compra e alvos derivados do espaçamento congelado; os registros anteriores à formação da grade permanecem vazios. Não houve desligamento da grade nem stop.

Para reproduzir o gráfico offline, com Matplotlib instalado: `python3 tutorial_estrategias_cripto_candles/gerar_grafico_grid_adx_atr.py`.

## Exemplo 18 atualizado com processamento do CandleLab

Em 19/12/2026, o exemplo Momentum + Ranking de moedas foi alinhado ao processamento `6af67e7093484d3fb6db115cee2234b1` da sessão `204cdf069b9744e39bec21f1846bdfa8`. Os 66 candles de `data/momentum-ranking-binance-klines.json` e as 66 observações de `data/momentum-ranking-data-01.json` foram conferidos contra a API e permanecem inalterados e sintéticos. A estratégia é **MOMENTUM_RANKING@2**, com **ROC 5, EMA 2, média dos 2 volumes anteriores, top_n 3, liquidez mínima 1.000.000 USDT, ROC auxiliar maior que −1% e stop de 3%**. A fonte registrada é **Demonstração — Mockoon Momentum Ranking 18**; o replay permanece fixo quando os parâmetros mudam.

O processamento registrou 12 sinais e 12 preenchimentos, formando seis ciclos completos, quatro com lucro líquido e dois com prejuízo, sem descartes. As execuções ocorrem na abertura seguinte aos sinais, de 12/01/2026 às 17h a 13/01/2026 às 19h UTC. O patrimônio final é **1.005,98648245076 USDT**, retorno **+0,598648245076%**, taxas **12,05268286924 USDT** e posição zerada. Não houve stop; as seis saídas acompanharam enfraquecimento do ROC interno. No universo de dois ativos, top_n 3 não restringiu posição; após o aquecimento, a elegibilidade auxiliar permaneceu satisfeita.

`data/momentum-ranking-processamento.json` preserva sessão, dataset, processamento, auxiliar integral, candles, quatro séries, 24 eventos e patrimônio. Os JSONs de apoio contêm os 12 preenchimentos e o resumo exato; preços únicos e retorno hipotético foram removidos. O gráfico mostra momentum interno, ranking, ROC/liquidez auxiliares e os seis ciclos. O cenário padrão do guia Mockoon continua sendo outra configuração, com EMA 10, volume 20 e min_roc 0.

Para reproduzir o gráfico offline, com Matplotlib instalado: `python3 tutorial_estrategias_cripto_candles/gerar_grafico_momentum_ranking.py`.
