# Metodologia e cálculos detalhados — Markdown + LaTeX

**Contratos da aplicação atualizados em 09/12/2026:** 56 estratégias/componentes canônicos e oito aliases preservam os 64 contratos anteriores. As fichas 03 e 16 usam os executores canônicos de Bollinger Stop e Channel Breakout, com as configurações documentadas no relatório principal; os IDs antigos continuam aceitos. Veja [aliases e reprodução histórica](../docs/refatoracao_v0.4.0.md#estratégias-unificadas-e-compatibilidade). Fórmulas, operações e anexos desta edição não foram recalculados.

**Compatibilidade com a aplicação, atualizada em 08/12/2026:** os anexos desta edição histórica não foram recalculados. A API possui 126 registros canônicos e 16 aliases fora do catálogo. Consulte a [unificação dos indicadores](../docs/refatoracao_v0.4.0.md#indicadores-unificados-e-compatibilidade) para IDs atuais, políticas de reprodução e núcleos compartilhados.

Este anexo explica os arquivos numéricos. Os gráficos são exemplos escolhidos retrospectivamente; as operações não foram filtradas antes da contabilização.

As expressões matemáticas usam LaTeX: `$...$` para fórmulas em linha e blocos cercados por três crases com o identificador `math` para equações destacadas. No GitHub, abra a aba **Preview** do arquivo para visualizar as fórmulas. Outros leitores Markdown precisam oferecer suporte a matemática. As fórmulas abaixo descrevem a implementação local em [gerar_relatorio.py](scripts/gerar_relatorio.py); não implicam igualdade numérica com os indicadores nativos do TradingView. Esta revisão documental não recalcula os resultados dos anexos.

**Revisão do exemplo 01 em 13/12/2026:** os 285 candles (240 de aquecimento e 45 de negociação) coincidem com a [sessão Bar up/down](fontes/01-bar-up-down-sessao.json). O [script específico](scripts/atualizar_bar_up_down_sessao.py) reproduz o motor `CANDLELAB_ENGINE@4` e a política `REPORT_MARKET_RISK@1`, com passo de quantidade de 0,000001 BTC. A operação selecionada e o patrimônio da sessão são recalculados com todas as taxas e execuções; o teste contínuo histórico preserva o passo antigo de 0,00001 BTC.

**Revisão do exemplo 02 em 13/12/2026:** os 295 candles (240 de aquecimento e 55 de negociação) coincidem com a [sessão Bollinger](fontes/02-bollinger-bands-sessao.json). O [script específico](scripts/atualizar_bollinger_sessao.py) reproduz `CANDLELAB_ENGINE@3` e `NEXT_BAR_STOP_ALL_IN_KEEP_OPEN@1`, com alocação de todo o caixa disponível, taxa de 0,10% por lado, slippage zero e passo de 0,000001 BTC. A SMA20 e as bandas de dois desvios populacionais vêm das séries nativas. A ordem usa o gatilho calculado no fechamento anterior e só vale no candle seguinte; o preço de abertura prevalece quando atravessa o stop. No recálculo, a compra e a venda ocorreram nas aberturas dos respectivos candles. O teste contínuo preserva as configurações históricas.

**Revisão do exemplo 03 em 13/12/2026:** o [backtest indicado](fontes/03-bollinger-directed-sessao.json) (`40c24b11f5cf4e2c8a0aa3cc49b27cee`) é a referência principal do exemplo. Ele usa `TV_BOLLINGER_STOP@1`, 240 barras de aquecimento e as mesmas políticas de execução do exemplo 02. A nova reprodução confirmou os 295 candles, os parâmetros, o resumo, os quatro eventos e as séries de patrimônio e indicadores; os intervalos e resultados financeiros permanecem iguais, pois a revisão anterior já usava esse backtest. A [análise complementar](fontes/03-bollinger-directed-analise.json) calcula `BOLLINGER@1` (20 períodos, dois desvios) e `SMA@1` (20 períodos), sem ordens ou resultado financeiro (`NO_ORDERS@1`). O [script directed](scripts/atualizar_bollinger_directed_sessao.py) usa o gerador Bollinger com `--example 3`, reproduz o backtest e confere a igualdade das 295 observações de bandas e médias com a análise complementar. A SMA independente coincide com a média central de Bollinger. A análise permanece no anexo `calculos/03-bollinger-bands-strategy-directed-warmup-240-analise.json.gz`; os anexos históricos permanecem preservados.

**Revisão do exemplo 04 em 13/12/2026:** o [backtest Channel breakout](fontes/04-channel-breakout-sessao.json) usa `TV_CHANNEL_BREAKOUT@1`, 240 barras de aquecimento, `lookback=5` e `tick=0.01`. O [script específico](scripts/atualizar_channel_breakout_sessao.py) reproduz o backtest e a [análise Donchian](fontes/04-channel-breakout-analise.json), conferindo as 299 observações, o resumo, os 120 eventos e a série de patrimônio. `DONCHIAN@3` usa a janela `including_current`: o canal inclui o candle do sinal, mas o gatilho só vale na barra seguinte. Os sinais armam HH5+0,01 ou LL5−0,01; o candle executor não participa desse nível. O gráfico distingue os limites do canal no fechamento e os stops vigentes na barra seguinte. A última ordem é cancelada no fechamento final (`NO_FUTURE_BAR`); seu índice coincide com o do sinal apenas para registrar o cancelamento, sem execução. A política `NEXT_BAR_STOP_ALL_IN_KEEP_OPEN@1` usa todo o caixa disponível, taxa de 0,10% por lado, slippage zero e passo de 0,000001 BTC. A análise permanece sem ordens e sem resultado financeiro. O teste contínuo histórico e seus parâmetros permanecem preservados.

**Apresentação comum das fichas 02 e 03:** regras, parâmetros, intervalos, resultados e gráfico dos exemplos atuais ficam na ficha 02. A ficha 03 apresenta somente direção, compatibilidade e referências próprias. Os arquivos numéricos, gráficos e anexos históricos de cada sessão continuam preservados para auditoria. O [consolidador Bollinger](scripts/consolidar_bollinger.py) compara candles, executor, parâmetros, políticas, capital, taxas, resultados nativos, ordens, operações e patrimônio antes de compartilhar o conteúdo. Se houver divergência, a geração é interrompida com uma indicação para separar as fichas. O manifesto registra `shared_example_content: {"03": "02"}`; a validação resolve os números da ficha 03 na ficha 02 e continua conferindo os anexos de ambas.

**Revisão do exemplo 05 em 13/12/2026:** o [processamento Consecutive up/down](fontes/05-consecutive-up-down-sessao.json) usa `count=3`, 240 barras de aquecimento, `CANDLELAB_ENGINE@1` e `NEXT_OPEN_ALL_IN_KEEP_OPEN@1`. O [script específico](scripts/atualizar_consecutive_sessao.py) confere os 294 candles, o resumo e os 32 eventos; as séries `up_count` e `down_count` contam deslocamentos dos fechamentos, com reinício em caso de empate. As operações executam na abertura seguinte, com todo o caixa disponível, taxa de 0,10% por lado, slippage zero e passo de 0,000001 BTC. Há três compras e duas vendas: a terceira posição permanece aberta. O anexo completo registra `open_position`, custo da posição e valor ao último fechamento; o resumo separa caixa, BTC, lucro realizado e resultado não realizado. O último sinal vendedor é cancelado por `NO_FUTURE_OPEN`, sem execução nem taxa de venda. A validação reconcilia caixa mais BTC marcado ao fechamento com o patrimônio, em vez de exigir BTC zero. Os anexos históricos preservam a configuração e as liquidações da edição original.

**Revisão do exemplo 07 em 13/12/2026:** o [processamento Inside bar](fontes/07-inside-bar-sessao.json) usa `TV_INSIDE_BAR@1` com 240 barras de aquecimento. O [script específico](scripts/atualizar_inside_bar_sessao.py) reproduz o motor `CANDLELAB_ENGINE@1` e confere o resumo, os 32 eventos e o patrimônio dos 306 candles. A regra fixa é H<H anterior e L>L anterior: candle verde compra, vermelho vende e doji não sinaliza. As ordens executam na abertura seguinte, com todo o caixa disponível, taxa de 0,10% por lado, slippage zero e passo de 0,000001 BTC. A política `keep_open` não gerou liquidação final; a posição já estava zerada. O último sinal foi cancelado por `NO_FUTURE_OPEN`. A API exporta observações de indicadores com `values` vazio, pois essa estratégia usa diretamente o OHLC. O JSON completo mantém essas observações nativas e acrescenta `derived_patterns`; o JSON do exemplo as identifica como `pattern_series`. A validação confere o padrão estrito, a cor do candle e a correspondência com as avaliações nativas, separando sinal de execução. Os anexos históricos e seus parâmetros permanecem preservados.

**Revisão do exemplo 08 em 13/12/2026:** o [backtest Keltner](fontes/08-keltner-sessao.json) e a [análise de indicadores](fontes/08-keltner-analise.json) usam EMA20, ATR10 Wilder e multiplicador 0,5. O [script específico](scripts/atualizar_keltner_sessao.py) reproduz os 356 candles e os 26 eventos com `CANDLELAB_ENGINE@1`, todo o caixa disponível, taxa de 0,10% por lado, slippage zero e passo de 0,000001 BTC. Os cruzamentos são confirmados no fechamento e as ordens executam na abertura seguinte. A posição já estava zerada no fim, sem venda forçada. Cada processamento é reproduzido exatamente com suas próprias séries. Entre backtest e análise, o ATR é idêntico; média e bandas apresentam resíduos de precisão decimal de até `1.6048124913485251868e-26 USDT`. A comparação usa aritmética Decimal com 120 dígitos e tolerância absoluta de `1e-24 USDT`, registrada junto às diferenças máximas em `series_comparison`, no anexo de análise. As séries não são arredondadas para forçar igualdade, e a análise não recebe resultados financeiros. O teste contínuo histórico preserva multiplicador 1,5 e seus custos e filtros originais.

**Revisão do exemplo 09 em 13/12/2026:** o [backtest MACD](fontes/09-macd-sessao.json) e a [análise de indicadores](fontes/09-macd-analise.json) usam `MACD@3`, períodos 12/26/9 e inicialização `first_close`. O [script específico](scripts/atualizar_macd_sessao.py) reproduz os 300 candles e os oito eventos com `CANDLELAB_ENGINE@1` e `NEXT_OPEN_ALL_IN_KEEP_OPEN@1`: todo o caixa disponível, taxa de 0,10% por lado, slippage zero e passo de 0,000001 BTC. O histograma cruza zero no fechamento e a ordem executa na abertura seguinte. A segunda compra permanece aberta, com 0,167500 BTC avaliados pelo último fechamento, sem taxa de venda final. O lucro realizado da única operação encerrada é separado do resultado não realizado. Cada processamento é reproduzido exatamente; entre suas séries, a maior diferença é `3.75595177471762430775e-25 USDT`, conferida com Decimal de 120 dígitos e tolerância absoluta de `1e-24 USDT`. O anexo de análise preserva as séries originais, o mapeamento das chaves e as diferenças máximas em `series_comparison`, sem resultado financeiro. O teste contínuo mantém a alocação histórica de 95%, slippage de 0,05% por lado, passo de 0,00001 BTC e liquidações contábeis.

**Revisão do exemplo 10 em 13/12/2026:** o [backtest Momentum](fontes/10-momentum-sessao.json) e a [análise de indicadores](fontes/10-momentum-analise.json) usam `MOMENTUM@1`, com período 24: Mₜ=Cₜ−Cₜ₋₂₄ e Aₜ=Mₜ−Mₜ₋₁. O [script específico](scripts/atualizar_momentum_sessao.py) reproduz os 301 candles, os seis eventos e as séries exatas de patrimônio, momentum e aceleração. As séries dos dois processamentos coincidem nas 301 observações, incluindo os valores indisponíveis no início. O executor `CANDLELAB_ENGINE@3` usa `NEXT_BAR_STOP_ALL_IN_KEEP_OPEN@1`, todo o caixa disponível, taxa de 0,10% por lado, slippage zero e passo de 0,000001 BTC. Com momentum e aceleração positivos, arma H+0,01; com ambos negativos, L−0,01. O stop só vale na barra seguinte e uma ordem não tocada expira. As duas execuções ocorreram intrabar (`INTRABAR_UNKNOWN`); seus timestamps identificam candles, sem inferir o instante do negócio. A última tentativa de compra não tocou o stop (`STOP_NOT_TOUCHED`). A única operação encerrada teve lucro de 237,5497 USDT; o saldo final está integralmente em caixa, sem venda forçada. A análise não recebe resultados financeiros. O teste contínuo preserva período 12, alocação de 95%, slippage de 0,05% por lado e passo de 0,00001 BTC.

**Revisão do exemplo 11 em 14/12/2026:** o [backtest Moving average crossover](fontes/11-moving-average-sessao.json) usa SMA9 e três barras de confirmação. O [script específico](scripts/atualizar_moving_average_sessao.py) reproduz os 299 candles, os 80 eventos e as séries exatas de patrimônio, média e contadores. A [análise independente](fontes/11-moving-average-analise.json) usa `SMA@1` de nove períodos e coincide exatamente com a média do backtest nas 299 observações, inclusive nos valores indisponíveis iniciais; não possui ordens ou resultado financeiro. Os contadores `above_count` e `below_count` pertencem à estratégia: cada fechamento estritamente acima ou abaixo de sua SMA incrementa o contador correspondente e zera o oposto; igualdade ou média indisponível zera ambos. A confirmação ocorre a partir de três barras consecutivas. O executor `CANDLELAB_ENGINE@1` usa `NEXT_OPEN_ALL_IN_KEEP_OPEN@1`, todo o caixa disponível, taxa de 0,10% por lado, slippage zero e passo de 0,000001 BTC. A ordem executa a mercado na abertura seguinte. A terceira compra permanece aberta, avaliada pelo último fechamento sem taxa de venda final; lucro realizado e resultado não realizado são separados. O teste contínuo mantém alocação de 95%, slippage de 0,05% por lado, passo de 0,00001 BTC e liquidações contábeis históricas.

**Revisão do exemplo 12 em 14/12/2026:** o [processamento Outside bar](fontes/12-outside-bar-sessao.json) usa 240 barras de aquecimento, `CANDLELAB_ENGINE@1` e `NEXT_OPEN_ALL_IN_KEEP_OPEN@1`. O [script específico](scripts/atualizar_outside_bar_sessao.py) reproduz os 296 candles, o resumo, os dez eventos e a série de patrimônio. O padrão exige H>H anterior e L<L anterior; a direção vem do corpo (C>O compra, C<O venda, doji sem sinal), com execução a mercado na abertura seguinte. As marcações em `derived_patterns` são derivadas do OHLC, conferidas contra as avaliações do motor e separadas dos indicadores nativos, cujos valores são vazios. O executor usa todo o caixa disponível, taxa de 0,10% por lado, slippage zero e passo de 0,000001 BTC. A única operação encerrada teve lucro de 63,4340 USDT; o saldo final está integralmente em caixa e não há liquidação forçada. O último sinal vendedor foi ignorado porque a posição já estava zerada (`NO_POSITION`). O teste contínuo mantém a alocação histórica de 95%, slippage de 0,05% por lado e passo de 0,00001 BTC.

**Revisão do exemplo 13 em 14/12/2026:** o [backtest Parabolic SAR](fontes/13-parabolic-sar-sessao.json) e a [análise independente](fontes/13-parabolic-sar-analise.json) usam `PARABOLIC_SAR@1`, com aceleração inicial 0,02, incremento 0,02 e máximo 0,20. O [script específico](scripts/atualizar_parabolic_sar_sessao.py) reproduz os 313 candles, o resumo, os seis eventos e as séries exatas de patrimônio e SAR. O indicador inicia em alta (+1), com SAR na mínima e extremo na máxima do primeiro candle. O SAR dos dois processamentos coincide nas 313 observações; a análise também exporta o estado de alta (+1) ou baixa (−1), preservado no anexo sem resultados financeiros. A estratégia confirma cruzamentos do fechamento contra o SAR (fechamento atual acima e anterior abaixo ou igual para comprar; inverso para vender). O estado do indicador não é usado diretamente como ordem. O motor `CANDLELAB_ENGINE@1` executa a mercado na abertura seguinte, com `NEXT_OPEN_ALL_IN_KEEP_OPEN@1`, todo o caixa disponível, taxa de 0,10% por lado, slippage zero e passo de 0,000001 BTC. Os pontos SAR não são preços de execução nem stops intrabar. A única operação encerrada teve lucro de 70,0170 USDT; o saldo final está integralmente em caixa, sem venda forçada. O teste contínuo mantém alocação de 95%, slippage de 0,05% por lado, passo de 0,00001 BTC e liquidações contábeis históricas.

**Revisão do exemplo 14 em 14/12/2026:** o [backtest Pivot extension](fontes/14-pivot-extension-sessao.json) e a [análise independente](fontes/14-pivot-extension-analise.json) usam `PIVOTS@1`, com `left=4` e `right=7`. O [script específico](scripts/atualizar_pivot_extension_sessao.py) reproduz os 282 candles, o resumo, os 12 eventos e as séries exatas de patrimônio, topos e fundos. Um extremo é confirmado apenas após sete candles à direita, na janela de 12 candles; igualdade com o máximo ou mínimo da janela é aceita, inclusive empates. As séries dos dois processamentos coincidem nas 282 observações. O campo complementar `pivot_time_ms` da análise identifica o candle de origem, sete barras antes do registro da confirmação; o gráfico marca a confirmação e não antecipa o sinal ao extremo. Fundo confirmado compra; topo confirmado vende. Se ambos forem confirmados juntos, compra em caixa ou vende quando comprado. O motor `CANDLELAB_ENGINE@1` usa `NEXT_OPEN_ALL_IN_KEEP_OPEN@1`, execução a mercado na abertura seguinte, todo o caixa disponível, taxa de 0,10% por lado, slippage zero e passo de 0,000001 BTC. O preço de execução não é o preço do pivô passado. A sessão encerrou duas operações, uma com lucro e uma com perda; o saldo final está integralmente em caixa, sem venda forçada. A análise não recebe resultados financeiros. O teste contínuo mantém quatro barras à esquerda e duas à direita, alocação de 95%, slippage de 0,05% por lado, passo de 0,00001 BTC e liquidações contábeis históricas.

**Revisão do exemplo 15 em 14/12/2026:** o [backtest Pivot reversal](fontes/15-pivot-reversal-sessao.json) e a [análise independente](fontes/15-pivot-reversal-analise.json) usam `PIVOTS@1`, com `left=4` e `right=2`. O [script específico](scripts/atualizar_pivot_reversal_sessao.py) reproduz os 295 candles, o resumo, os 112 eventos e as séries exatas de patrimônio e indicadores. Topos e fundos coincidem nos dois processamentos; `pivot_time_ms` identifica o extremo duas barras antes da confirmação, sem antecipar ordens. A estratégia mantém os níveis topo+0,01 e fundo−0,01 até novo pivô; as séries `pivot_buy_stop` e `pivot_sell_stop` registram esses níveis memorizados, inclusive quando já consumidos. Somente os sinais elegíveis armam ordens válidas para a barra seguinte. Há uma ativação por pivô e lado; o toque no nível vendedor é consumido também quando em caixa. O gráfico marca os pivôs na confirmação e os stops efetivamente armados na barra de validade. O motor `CANDLELAB_ENGINE@3` usa `NEXT_BAR_STOP_ALL_IN_KEEP_OPEN@1`, todo o caixa disponível, taxa de 0,10% por lado, slippage zero e passo de 0,000001 BTC. O gap executa na abertura quando atravessa o gatilho; um toque posterior executa no stop, com horário intrabar desconhecido nas três execuções desta sessão. A segunda compra permanece aberta, avaliada pelo último fechamento sem taxa de venda final; lucro realizado e resultado não realizado são separados. O último stop vendedor é cancelado por `NO_FUTURE_BAR`, sem execução. A análise permanece sem ordens e sem resultado financeiro. O teste contínuo mantém os parâmetros 4/2, alocação de 95%, slippage de 0,05% por lado, passo de 0,00001 BTC e liquidações contábeis históricas.

**Revisão do exemplo 16 em 14/12/2026:** o [backtest Price channel](fontes/16-price-channel-sessao.json) usa o executor canônico `TV_CHANNEL_BREAKOUT@1`, com `lookback=20`, `tick=0` e 240 barras de aquecimento; o alias histórico `TV_PRICE_CHANNEL@1` continua documentado. O [script específico](scripts/atualizar_price_channel_sessao.py) reproduz os 335 candles, o resumo, os 192 eventos e as séries exatas de patrimônio e canal. A [análise independente](fontes/16-price-channel-analise.json) usa `DONCHIAN@3`, período 20 e janela `including_current`; as bandas coincidem nas 335 observações, incluindo os valores indisponíveis iniciais. O canal inclui o candle do sinal, mas o stop calculado no fechamento só vale na barra seguinte; o candle executor não participa do cálculo desse gatilho. Compra em HH20 e vende em LL20, sem tick adicional, com alcance inclusivo. O gap executa na abertura quando atravessa o stop; um toque posterior executa no gatilho. As duas execuções foram intrabar (`INTRABAR_UNKNOWN`). O motivo `TV_04_STOP_SELL` pertence ao executor compartilhado. O motor `CANDLELAB_ENGINE@3` usa `NEXT_BAR_STOP_ALL_IN_KEEP_OPEN@1`, todo o caixa disponível, taxa de 0,10% por lado, slippage zero e passo de 0,000001 BTC. A única operação encerrada teve lucro de 177,5578 USDT; o saldo final está integralmente em caixa, sem venda forçada. A última ordem é cancelada por `NO_FUTURE_BAR`. A análise permanece sem ordens e resultado financeiro. O teste contínuo mantém seus custos, filtros e regras históricos, sem recálculo com a política atual.

**Revisão do exemplo 17 em 14/12/2026:** o [backtest ADX breakout](fontes/17-adx-breakout-sessao.json) usa DMI14 de Wilder, limite ADX 25, 20 barras consecutivas de consolidação e canal de 20 candles. O [script específico](scripts/atualizar_adx_breakout_sessao.py) reproduz os 516 candles, o resumo, os 20 eventos e as séries exatas de patrimônio e indicadores. A [análise independente](fontes/17-adx-breakout-analise.json) combina `DONCHIAN@3` de período 20 e janela `including_current` com `DMI@1` de período 14: exporta ADX no nó `indicador_2` e +DI/−DI no nó `indicador_3`. Essas cinco séries coincidem exatamente nas 516 observações. As bordas da caixa são estado derivado da estratégia, distinto do canal móvel da análise. O contador incrementa enquanto ADX<25 e zera caso contrário ou com ADX indisponível. Após 20 barras, o fechamento guarda ou atualiza HH20/LL20 para uso a partir da próxima barra; fora dessa condição, mantém a última caixa. O sinal do candle atual usa as bordas conhecidas antes dele e compara o fechamento atual contra a borda atual, e o fechamento anterior contra a borda anteriormente disponível. ADX cruzar o limite ou +DI/−DI se cruzarem não é um gatilho independente. O motor `CANDLELAB_ENGINE@1` usa `NEXT_OPEN_ALL_IN_KEEP_OPEN@1`, execução a mercado na abertura seguinte, todo o caixa disponível, taxa de 0,10% por lado, slippage zero e passo de 0,000001 BTC. A única operação encerrada teve lucro de 858,5236 USDT; o saldo final está integralmente em caixa, sem venda forçada. A análise não recebe ordens ou resultados financeiros. O teste contínuo preserva suas regras históricas de formação da caixa e custos originais, sem recálculo com a política atual.

**Revisão do exemplo 18 em 14/12/2026:** o [backtest RSI](fontes/18-rsi-sessao.json) e a [análise independente](fontes/18-rsi-analise.json) usam `RSI@1`, com período 14 e suavização de Wilder. O [script específico](scripts/atualizar_rsi_sessao.py) reproduz os 332 candles, o resumo, os quatro eventos e as séries exatas de patrimônio e RSI. O indicador coincide nos dois processamentos nas 332 observações, incluindo os valores indisponíveis iniciais. A estratégia compra quando o RSI atual é maior que 30 e o anterior é menor ou igual a 30; vende quando o atual é menor que 70 e o anterior é maior ou igual a 70. O valor atual exatamente no nível não dispara sinal; permanecer na região extrema também não basta. O motor `CANDLELAB_ENGINE@1` usa `NEXT_OPEN_ALL_IN_KEEP_OPEN@1`, confirma o sinal no fechamento e executa a mercado na abertura seguinte, com todo o caixa disponível, taxa de 0,10% por lado, slippage zero e passo de 0,000001 BTC. A única operação encerrada teve lucro de 181,8486 USDT; o saldo final está integralmente em caixa, sem venda forçada. A análise permanece sem ordens e sem resultado financeiro. O teste contínuo conserva a alocação histórica de 95%, o slippage de 0,05% por lado, o passo de 0,00001 BTC e as liquidações contábeis originais.

**Revisão do exemplo 19 em 14/12/2026:** o [backtest Stochastic slow](fontes/19-stochastic-slow-sessao.json) e a [análise independente](fontes/19-stochastic-slow-analise.json) usam `STOCHASTIC@1`, período 14 e suavizações 3/3: SMA3 do K bruto para %K lento e SMA3 de %K para %D. O [script específico](scripts/atualizar_stochastic_slow_sessao.py) reproduz os 286 candles, o resumo, os oito eventos e as séries exatas de patrimônio e indicadores. %K e %D coincidem nas 286 observações, incluindo os valores indisponíveis iniciais. A análise também exporta o K bruto, preservado no anexo; o sinal usa as séries suavizadas. A compra exige K atual>D atual, K anterior≤D anterior e K atual<20; a venda exige K atual<D atual, K anterior≥D anterior e K atual>80. O filtro de região extrema é estrito no %K atual; cruzar apenas 20/80 ou cruzar K/D fora dessas regiões não basta. O motor `CANDLELAB_ENGINE@1` usa `NEXT_OPEN_ALL_IN_KEEP_OPEN@1`, confirma no fechamento e executa a mercado na abertura seguinte, com todo o caixa disponível, taxa de 0,10% por lado, slippage zero e passo de 0,000001 BTC. A única operação encerrada teve lucro de 263,7604 USDT; o saldo final está integralmente em caixa, sem venda forçada. A análise permanece sem ordens e sem resultado financeiro. O teste contínuo preserva alocação de 95%, slippage de 0,05% por lado, passo de 0,00001 BTC e liquidações contábeis históricas.

**Revisão do exemplo 20 em 14/12/2026:** o [backtest Supertrend](fontes/20-supertrend-sessao.json) e a [análise independente](fontes/20-supertrend-analise.json) usam `SUPERTREND@1`, ATR de 10 períodos com suavização de Wilder e multiplicador 3. O [script específico](scripts/atualizar_supertrend_sessao.py) reproduz os 335 candles, o resumo, os quatro eventos e as séries exatas de patrimônio e indicadores. Linha, estado e ATR coincidem nos dois processamentos nas 335 observações, incluindo os valores indisponíveis iniciais. As bandas superior e inferior são preservadas como saídas complementares da análise. Na convenção do CandleLab, o estado é +1 em alta e −1 em baixa; o primeiro estado disponível é de baixa, sem compra por inicialização. A linha seleciona a banda inferior em alta e a superior em baixa, com continuidade das bandas; compra na transição −1→+1 e vende em +1→−1. O motor `CANDLELAB_ENGINE@1` usa `NEXT_OPEN_ALL_IN_KEEP_OPEN@1`, confirma a transição no fechamento e executa a mercado na abertura seguinte, com todo o caixa disponível, taxa de 0,10% por lado, slippage zero e passo de 0,000001 BTC. A linha não é stop intrabar nem preço de execução. A única operação encerrada teve lucro de 357,2992 USDT; o saldo final está integralmente em caixa, sem venda forçada. A análise permanece sem ordens e sem resultado financeiro. O teste contínuo conserva suas regras históricas de bandas, alocação de 95%, slippage de 0,05% por lado, passo de 0,00001 BTC e liquidações contábeis originais.

**Revisão do exemplo 21 em 14/12/2026:** o [backtest Technical ratings](fontes/21-technical-ratings-sessao.json) usa `TV_TECHNICAL_RATINGS@2`, grupo `all` e regras de médias `confirmed_cloud`. O [script específico](scripts/atualizar_technical_ratings_sessao.py) reproduz os 303 candles, o resumo, os 24 eventos e as séries exatas de patrimônio e indicadores. A [análise independente](fontes/21-technical-ratings-analise.json) usa `TECHNICAL_RATINGS@3` com os mesmos parâmetros e saída `rating`, além de `ATR@2` de 14 períodos; ambos coincidem nas 303 observações. O grupo completo combina 15 componentes de médias e 11 osciladores: o rating total é a média entre os ratings dos dois grupos, com pesos iguais entre grupos. Compra com rating>0,5 e solicita venda com rating<−0,5, sem exigir cruzamento. O motor `CANDLELAB_ENGINE@4` e a política `REPORT_MARKET_RISK@1` alocam 95% do caixa, incluindo taxa de compra, com taxa de 0,10% e slippage adverso de 0,05% por lado, mínimo de 5 USDT e passo de 0,000001 BTC. O ATR do candle do sinal de compra fica congelado na posição. Stop inicial: preço executado de entrada−3ATR; trailing ativa em entrada+5ATR, acompanha o pico a 2ATR e não recua. A proteção efetiva é o maior entre ambos; atualizações no fechamento valem para a próxima barra. O gráfico apresenta os níveis calculados no fechamento e marca separadamente o stop vigente na venda. A saída foi um gap abaixo da proteção, executado na abertura menos slippage, por `PROTECTIVE_STOP_GAP`. O lucro realizado foi 222,1727 USDT, sem posição aberta ou venda forçada no fim. ATR congelado, stop e trailing são estado da posição e não saídas da análise. O teste contínuo e a busca trimestral mantêm a versão histórica @1, grupo de 15 médias e nuvem sem deslocamento; somente o exemplo atual foi recalculado com @2/all.

**Revisão do exemplo 22 em 15/12/2026:** o [backtest Two moving averages crossover](fontes/22-two-ma-sessao.json) usa `short_window=9`, `long_window=18` e 240 barras de aquecimento. O [script específico](scripts/atualizar_two_ma_sessao.py) reproduz os 310 candles, o resumo, os seis eventos e as séries exatas de patrimônio e médias. A [análise independente](fontes/22-two-ma-analise.json) usa `MA_CROSS@1`, com `fast=9` e `slow=18`; as duas SMAs coincidem nas 310 observações, incluindo os valores indisponíveis iniciais. A saída `crossing` é +1 no cruzamento de alta, −1 no de baixa e 0 quando não há cruzamento; é indisponível até ambas as médias estarem prontas, e o primeiro par disponível não dispara cruzamento por inicialização. Compra quando a SMA9 atual é maior que a SMA18 e a SMA9 anterior era menor ou igual à SMA18 anterior; vende no caso inverso. Igualdade no candle atual não gera sinal. Cruzamentos durante o aquecimento não autorizam execuções. O motor `CANDLELAB_ENGINE@1` usa `NEXT_OPEN_ALL_IN_KEEP_OPEN@1`, confirma no fechamento e executa a mercado na abertura seguinte, com todo o caixa disponível, taxa de 0,10% por lado, slippage zero e passo de 0,000001 BTC. A única operação encerrada teve lucro de 67,2837 USDT; o saldo final está integralmente em caixa, sem venda forçada. A análise permanece sem ordens e sem resultado financeiro. O teste contínuo mantém a alocação histórica de 95%, o slippage de 0,05% por lado, o passo de 0,00001 BTC e as liquidações contábeis originais.

**Revisão do exemplo 23 em 15/12/2026:** o [backtest](fontes/23-volatility-expansion-sessao.json) usa `TV_VOLATILITY_EXPANSION@1`, `period=5`, `multiplier=0.75` e capital inicial de **1.000 USDT**. O [script específico](scripts/atualizar_volatility_expansion_sessao.py) reproduz os 282 candles, o resumo, os 86 eventos e as séries exatas de patrimônio e indicadores. A [análise independente](fontes/23-volatility-expansion-analise.json) usa `TRUE_RANGE_MEAN@1`, período 5; a média simples do True Range coincide nas 282 observações. O primeiro TR é H−L; os demais usam max(H−L, |H−C anterior|, |L−C anterior|). A média começa na quinta barra e não usa suavização de Wilder. A estratégia calcula C±0,75×SMA(TR,5); essas bandas não são saídas independentes da análise. O motor `CANDLELAB_ENGINE@3` usa `NEXT_BAR_STOP_ALL_IN_KEEP_OPEN@1`, todo o caixa disponível incluindo taxa de compra, taxa de 0,10% por lado, slippage zero e passo de 0,000001 BTC. Cada stop vale somente na barra seguinte: compra ao maior entre abertura e gatilho, venda ao menor, desde que o nível seja alcançado. O gráfico projeta os níveis elegíveis para a barra de execução. Em caixa, tocar ambas as bandas faz a compra ser ignorada; houve uma ambiguidade. As seis execuções têm horário intrabar desconhecido. O sinal final é cancelado por `NO_FUTURE_BAR`. Foram três operações encerradas, duas lucrativas, com resultado realizado de 8,230825464903 USDT e saldo final de 1.008,230825464903 USDT (+0,8230825464903%), integralmente em caixa. O teste contínuo e os anexos trimestrais preservam o capital histórico de 10.000 USDT e suas políticas originais.

Os scripts das fichas 01 a 23 compartilham o [conversor de sessões](scripts/reproduzir_sessao.py), que verifica os candles contra o histórico preservado e exige igualdade do resumo e dos eventos com o snapshot de cada processamento. Os saldos e séries exatos permanecem em `native_result`; o campo interno `evaluation_index` dos sinais não faz parte do contrato HTTP e é desconsiderado apenas na comparação dos eventos com a API; os campos numéricos do relatório são aproximações para apresentação. Os vinte e três scripts preservam as revisões por sessão registradas no manifesto.

**Revisão do exemplo 06 em 13/12/2026:** os anexos `06-greedy-strategy-warmup-240-*` usam 312 candles e os parâmetros da sessão identificada em [fontes/06-greedy-sessao.json](fontes/06-greedy-sessao.json). O [script específico](scripts/atualizar_greedy_sessao.py) executa o motor local `CANDLELAB_ENGINE@4`, exige igualdade do resumo e de todos os eventos com o snapshot da sessão e atualiza ficha, gráfico, resumo e integridade. Execute com as dependências do `candlelab-api` e deste relatório. Os valores monetários exatos do motor permanecem como strings em `native_result`, no JSON completo; os campos normalizados para o relatório e o gráfico usam números decimais aproximados. Os índices são locais ao arquivo de entrada; o preço médio da posição soma todas as compras, sem taxas, e o custo da operação inclui as taxas de compra. A nova conferência aponta diretamente para o run `a4083a44acdb4813bb26e273ae7cc228`; os candles, parâmetros e valores financeiros permanecem iguais. O gerador obtém contagens, resultados, rótulos de saída, parâmetros e limites do gráfico dos dados reproduzidos, em vez de fixar esses valores no código. Os anexos históricos e suas fórmulas abaixo permanecem preservados.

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
HH_{p,t}=\max_{0\leq i\lt p}H_{t-i},
\qquad
LL_{p,t}=\min_{0\leq i\lt p}L_{t-i}.
```

Uma janela que exige $p$ observações só produz valor quando todas estão disponíveis. Valores indefinidos são exportados como `null`. Divisões por zero também produzem ausência de valor, exceto nos casos especiais do RSI descritos abaixo. Nenhuma regra usa barra futura; um pivô só fica disponível após sua confirmação.

## Fórmulas e inicialização

### Médias móveis

A média simples exige $p$ valores válidos:

```math
\mathrm{SMA}_{p,t}(x)=\frac{1}{p}\sum_{i=0}^{p-1}x_{t-i}.
```

A média exponencial usa a primeira observação válida como semente. Se $t_0$ é seu índice:

```math
\alpha_p=\frac{2}{p+1},\qquad
\mathrm{EMA}_{p,t_0}(x)=x_{t_0},
```

```math
\mathrm{EMA}_{p,t}(x)
=\alpha_p x_t+(1-\alpha_p)\mathrm{EMA}_{p,t-1}(x),
\qquad t\gt t_0.
```

Essa inicialização não usa uma SMA como semente. A suavização de Wilder, ou RMA, usa a primeira janela completa de $p$ observações válidas, terminada em $t_\star$:

```math
\mathrm{RMA}_{p,t_\star}(x)
=\frac{1}{p}\sum_{i=0}^{p-1}x_{t_\star-i},
```

```math
\mathrm{RMA}_{p,t}(x)
=\frac{(p-1)\mathrm{RMA}_{p,t-1}(x)+x_t}{p},
\qquad t\gt t_\star.
```

Na implementação, uma observação indefinida após a semente propaga a ausência na recorrência da RMA; não há reinicialização automática dentro do mesmo trecho.

A média ponderada atribui peso $p$ ao valor mais recente e peso $1$ ao mais antigo:

```math
\mathrm{WMA}_{p,t}(x)
=\frac{\sum_{i=0}^{p-1}(p-i)x_{t-i}}{p(p+1)/2}.
```

A Hull de período $9$ e a média ponderada por volume de período $20$ são:

```math
y_t=2\mathrm{WMA}_{4,t}(C)-\mathrm{WMA}_{9,t}(C),
\qquad
\mathrm{HMA}_{9,t}=\mathrm{WMA}_{3,t}(y),
```

```math
\mathrm{VWMA}_{20,t}
=\frac{\mathrm{SMA}_{20,t}(CV)}{\mathrm{SMA}_{20,t}(V)}
=\frac{\sum_{i=0}^{19}C_{t-i}V_{t-i}}{\sum_{i=0}^{19}V_{t-i}}.
```

Na HMA, a metade do período é arredondada para baixo: $\lfloor9/2\rfloor=4$, e o período externo é $\sqrt{9}=3$. A VWMA fica indefinida se o volume total da janela for zero.

### True Range, ATR e bandas de volatilidade

```math
TR_t=
\begin{cases}
H_t-L_t, & t=0,\\
\max\left(H_t-L_t,\lvert H_t-C_{t-1}\rvert,\lvert L_t-C_{t-1}\rvert\right), & t\gt 0,
\end{cases}
```

```math
\mathrm{ATR}_{p,t}=\mathrm{RMA}_{p,t}(TR),
\qquad p\in\{10,14\}.
```

As bandas de Bollinger usam desvio-padrão populacional (`ddof=0`):

```math
\mu_t=\mathrm{SMA}_{20,t}(C),\qquad
\sigma_t=\sqrt{\frac{1}{20}\sum_{i=0}^{19}(C_{t-i}-\mu_t)^2},
```

```math
BB_t^{+}=\mu_t+2\sigma_t,\qquad BB_t^{-}=\mu_t-2\sigma_t.
```

O canal de Keltner desta edição usa EMA e ATR de Wilder:

```math
KC_t^{\pm}=\mathrm{EMA}_{20,t}(C)\pm1{,}5\mathrm{ATR}_{10,t}.
```

A estratégia Volatility Expansion Close usa a média simples do True Range, distinta do ATR de Wilder:

```math
v_t=0{,}75\mathrm{SMA}_{5,t}(TR),\qquad
VE_t^{+}=C_t+v_t,\qquad VE_t^{-}=C_t-v_t.
```

### RSI, MACD, momentum e estocástico

Para $t\gt 0$, definem-se a variação, o ganho e a perda suavizados:

```math
\Delta C_t=C_t-C_{t-1},\qquad
G_t=\mathrm{RMA}_{14,t}\!\left(\max(\Delta C,0)\right),\qquad
D_t=\mathrm{RMA}_{14,t}\!\left(\max(-\Delta C,0)\right).
```

A variação em $t=0$ é indefinida; a semente usa as primeiras $14$ variações válidas.

```math
RSI_{14,t}=
\begin{cases}
50, & G_t=0\ \text{e}\ D_t=0,\\
100, & G_t\gt 0\ \text{e}\ D_t=0,\\
100-\dfrac{100}{1+G_t/D_t}, & D_t\gt 0.
\end{cases}
```

Se as médias ainda não forem válidas, o RSI permanece indefinido.

```math
MACD_t=\mathrm{EMA}_{12,t}(C)-\mathrm{EMA}_{26,t}(C),
```

```math
\mathrm{Sinal}_t=\mathrm{EMA}_{9,t}(MACD),\qquad
\mathrm{Hist}_t=MACD_t-\mathrm{Sinal}_t.
```

O momentum de $12$ barras e sua aceleração de uma barra são diferenças de preços, não retornos percentuais:

```math
M_t=C_t-C_{t-12},\qquad A_t=M_t-M_{t-1}.
```

No estocástico:

```math
R_t^{\mathrm{est}}=100\frac{C_t-LL_{14,t}}{HH_{14,t}-LL_{14,t}},\qquad
\%K_t=\mathrm{SMA}_{3,t}(R^{\mathrm{est}}),\qquad
\%D_t=\mathrm{SMA}_{3,t}(\%K).
```

Amplitude nula, $HH_{14,t}=LL_{14,t}$, produz ausência de valor, que afeta as janelas seguintes de suavização.

### DMI, ADX e caixa da adaptação ADX Breakout

Para $t\gt 0$:

```math
u_t=H_t-H_{t-1},\qquad d_t=L_{t-1}-L_t,
```

```math
DM_t^{+}=\begin{cases}u_t,&u_t\gt d_t\ \text{e}\ u_t\gt 0,\\0,&\text{caso contrário},\end{cases}
\qquad
DM_t^{-}=\begin{cases}d_t,&d_t\gt u_t\ \text{e}\ d_t\gt 0,\\0,&\text{caso contrário}.\end{cases}
```

No primeiro candle do trecho, $DM_0^{+}=DM_0^{-}=0$. Empates entre os deslocamentos geram zero nos dois lados.

```math
DI_t^{\pm}=100\frac{\mathrm{RMA}_{14,t}(DM^{\pm})}{\mathrm{ATR}_{14,t}},
```

```math
DX_t=100\frac{\lvert DI_t^{+}-DI_t^{-}\rvert}{DI_t^{+}+DI_t^{-}},\qquad
ADX_{14,t}=\mathrm{RMA}_{14,t}(DX).
```

Na adaptação local, seja $n_t$ a contagem consecutiva de barras com $ADX_{14,t}\lt 25$; um valor indefinido também zera essa contagem. A caixa usada para comparar o fechamento atual foi definida até a barra anterior:

```math
n_t=\begin{cases}n_{t-1}+1,&ADX_{14,t}\lt 25,\\0,&\text{caso contrário},\end{cases}
```

```math
(U_{t+1}^{\mathrm{ADX}},L_{t+1}^{\mathrm{ADX}})=
\begin{cases}
(HH_{20,t},LL_{20,t}),&n_t\geq20,\\
(U_t^{\mathrm{ADX}},L_t^{\mathrm{ADX}}),&n_t\lt 20.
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
N_t^{+}=\begin{cases}N_{t-1}^{+}+1,&C_t\gt C_{t-1},\\0,&\text{caso contrário},\end{cases}
\qquad
N_t^{-}=\begin{cases}N_{t-1}^{-}+1,&C_t\lt C_{t-1},\\0,&\text{caso contrário}.\end{cases}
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

Há reversão para vendido se $L_t\lt q_t$ no estado comprado, e para comprado se $H_t\gt q_t$ no estado vendido. Na reversão, $SAR_t=EP_{t-1}$, a aceleração volta a $0{,}02$ e o novo extremo é $L_t$ ou $H_t$, conforme o novo estado. Sem reversão, $SAR_t=q_t$; um novo extremo favorável atualiza $EP_t$ e:

```math
a_t=\min(0{,}20,a_{t-1}+0{,}02).
```

Sem novo extremo, conservam-se extremo e aceleração. Os sinais da estratégia usam cruzamentos de fechamento contra SAR; não são preenchimentos retroativos no ponto intrabar de reversão.

### Supertrend

As bandas básicas são:

```math
HL2_t=\frac{H_t+L_t}{2},\qquad
U_t^{0}=HL2_t+3\mathrm{ATR}_{10,t},\qquad
L_t^{0}=HL2_t-3\mathrm{ATR}_{10,t}.
```

Na primeira ATR válida, $t_\star=9$, inicializam-se $U_{t_\star}^{\mathrm{ST}}=U_{t_\star}^{0}$, $L_{t_\star}^{\mathrm{ST}}=L_{t_\star}^{0}$ e estado vendedor $z_{t_\star}=-1$. Depois:

```math
U_t^{\mathrm{ST}}=\begin{cases}\min(U_t^{0},U_{t-1}^{\mathrm{ST}}),&C_{t-1}\leq U_{t-1}^{\mathrm{ST}},\\U_t^{0},&C_{t-1}\gt U_{t-1}^{\mathrm{ST}},\end{cases}
```

```math
L_t^{\mathrm{ST}}=\begin{cases}\max(L_t^{0},L_{t-1}^{\mathrm{ST}}),&C_{t-1}\geq L_{t-1}^{\mathrm{ST}},\\L_t^{0},&C_{t-1}\lt L_{t-1}^{\mathrm{ST}}.\end{cases}
```

As bandas finais $U^{\mathrm{ST}}$ e $L^{\mathrm{ST}}$ são distintas das máximas e mínimas dos candles.

```math
z_t=\begin{cases}
+1,&z_{t-1}=-1\ \text{e}\ C_t\gt U_t^{\mathrm{ST}},\\
-1,&z_{t-1}=+1\ \text{e}\ C_t\lt L_t^{\mathrm{ST}},\\
z_{t-1},&\text{caso contrário},
\end{cases}
\qquad
ST_t=\begin{cases}L_t^{\mathrm{ST}},&z_t=+1,\\U_t^{\mathrm{ST}},&z_t=-1.\end{cases}
```

A mudança de estado usa o fechamento e a banda final da própria barra.

### Technical Ratings: grupo de médias

O grupo desta edição contém $15$ componentes: SMA e EMA nos períodos $10$, $20$, $30$, $50$, $100$ e $200$, mais HMA9, VWMA20 e Ichimoku. Para cada uma das $14$ médias $m_{k,t}$:

```math
v_{k,t}=\begin{cases}+1,&C_t\gt m_{k,t},\\-1,&C_t\lt m_{k,t},\\0,&C_t=m_{k,t}.\end{cases}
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
+1,&C_t\gt T_t\gt B_t^{\mathrm{I}}\gt S_{A,t}\gt S_{B,t},\\
-1,&C_t\lt T_t\lt B_t^{\mathrm{I}}\lt S_{A,t}\lt S_{B,t},\\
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
\mathrm{crossUp}_t(a,b)=(a_t\gt b_t)\land(a_{t-1}\leq b_{t-1}),
```

```math
\mathrm{crossDown}_t(a,b)=(a_t\lt b_t)\land(a_{t-1}\geq b_{t-1}).
```

Permanecer acima ou abaixo não constitui um novo cruzamento. Na tabela, $\uparrow(a,b)$ e $\downarrow(a,b)$ abreviam essas duas funções. Todos os valores são do fechamento $t$, salvo o índice indicado. “Venda” significa saída da posição Spot existente; não abre short.

| ID | Condição de compra | Condição de venda ou nível de saída |
|---|---|---|
| 01 | $C_t\gt O_t\land O_t\gt C_{t-1}$ | $C_t\lt O_t\land O_t\lt C_{t-1}$; há também limite diário |
| 02–03 | $\uparrow(C,BB^{-})$ habilita stop em $BB_t^{-}$ | $\downarrow(C,BB^{+})$ habilita stop em $BB_t^{+}$ |
| 04 | Stop em $HH_{5,t}+\delta_P$ | Stop em $LL_{5,t}-\delta_P$ |
| 05 | $N_t^{+}\geq3$ | $N_t^{-}\geq3$ |
| 06 | $O_t\gt H_{t-1}$; com posição, também $C_t\gt O_t$ | $O_t\lt L_{t-1}$; proteção de TP/SL detalhada adiante |
| 07 | $H_t\lt H_{t-1}\land L_t\gt L_{t-1}\land C_t\gt O_t$ | Mesma condição de candle interno, com $C_t\lt O_t$ |
| 08 | $\uparrow(C,KC^{+})$ | $\downarrow(C,KC^{-})$ |
| 09 | $\uparrow(\mathrm{Hist},0)$ | $\downarrow(\mathrm{Hist},0)$ |
| 10 | $M_t\gt 0\land A_t\gt 0$, stop em $H_t+\delta_P$ | $M_t\lt 0\land A_t\lt 0$, stop em $L_t-\delta_P$ |
| 11 | $C_{t-i}\gt \mathrm{SMA}_{9,t-i}(C)$ para $i\in\{0,1,2\}$ | $C_{t-i}\lt \mathrm{SMA}_{9,t-i}(C)$ nos mesmos três candles |
| 12 | $H_t\gt H_{t-1}\land L_t\lt L_{t-1}\land C_t\gt O_t$ | Mesma condição de candle externo, com $C_t\lt O_t$ |
| 13 | $\uparrow(C,SAR)$ | $\downarrow(C,SAR)$ |
| 14 | Pivô de mínima confirmado em $t$ | Pivô de máxima confirmado em $t$ |
| 15 | Stop em $\widehat{PH}_t+\delta_P$ | Stop em $\widehat{PL}_t-\delta_P$ |
| 16 | Stop em $HH_{20,t}$ | Stop em $LL_{20,t}$ |
| 17 | $\uparrow(C,U^{\mathrm{ADX}})$ | $\downarrow(C,L^{\mathrm{ADX}})$ |
| 18 | $\uparrow(RSI_{14},30)$ | $\downarrow(RSI_{14},70)$ |
| 19 | $\uparrow(\%K,\%D)\land\%K_t\lt 20$ | $\downarrow(\%K,\%D)\land\%K_t\gt 80$ |
| 20 | $z_{t-1}=-1\land z_t=+1$ | $z_{t-1}=+1\land z_t=-1$ |
| 21 | $R_t^{\mathrm{MAs}}\gt 0{,}5$ | $R_t^{\mathrm{MAs}}\lt -0{,}5$; há proteção por ATR |
| 22 | $\uparrow(\mathrm{SMA}_9,\mathrm{SMA}_{18})$ | $\downarrow(\mathrm{SMA}_9,\mathrm{SMA}_{18})$ |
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

A ordem é rejeitada se $q_bP_b\lt N_{\min}$. Quando aceita:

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
\mathrm{Receita}_{\mathrm{liq}}=N_s-F_s=q_sP_s(1-f),
```

```math
\Pi=\mathrm{Receita}_{\mathrm{liq}}-K^{-},\qquad
r_{\mathrm{op}}=100\frac{\Pi}{K^{-}}.
```

Após a saída:

```math
B^{+}=B^{-}+\mathrm{Receita}_{\mathrm{liq}},\qquad Q^{+}=0,\qquad K^{+}=0.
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
N_{\mathrm{ganho}}=\sum_{i\in\mathcal{T}_{\mathrm{nat}}}\mathbf{1}[\Pi_i\gt 10^{-8}],\qquad
N_{\mathrm{perda}}=\sum_{i\in\mathcal{T}_{\mathrm{nat}}}\mathbf{1}[\Pi_i\lt 0].
```

O limiar de $10^{-8}$ USDT reproduz a tolerância do código para selecionar vencedores. Assim, $N_{\mathrm{ganho}}+N_{\mathrm{perda}}$ pode ser menor que $N_{\mathrm{nat}}$, por operações sem lucro nem perda ou com lucro positivo dentro da tolerância. Retorno e drawdown da carteira incluem os efeitos das saídas forçadas, mesmo quando essas operações não entram nessas contagens naturais.

## Cálculos numéricos dos exemplos

Os exemplos estão nas páginas abaixo para respeitar o limite de complexidade matemática por página do GitHub.

- [Exemplos numéricos das estratégias 01 a 12](exemplos_calculos_01_12.md)
- [Exemplos numéricos das estratégias 13 a 23](exemplos_calculos_13_23.md)

## Seleção e limitações

A simulação começa no passado com 10.000 USDT independentes por estratégia e reinveste conforme o caixa. Não há capital novo anual nem reposição a cada trade. Separadamente, a busca de exemplos usa sessões trimestrais independentes, iniciadas com 10.000 USDT e até 240 barras anteriores para aquecimento. Busca do trimestre mais recente para o mais antigo e para no primeiro com uma operação naturalmente encerrada e lucrativa; dentro dele escolhe a saída lucrativa mais recente. O teste contínuo permanece integral e não fornece necessariamente o exemplo escolhido. Liquidações por lacuna e fim da amostra são excluídas dessa seleção, mas permanecem na contabilidade. Cada índice escolhido pode ser conferido em `resumo_resultados.json`, no arquivo `NN-…-busca.json` e no anexo da sessão em `calculos/busca-trimestral/`. Nos anexos trimestrais, some `global_bar_offset` ao índice local para chegar ao índice do histórico completo:

```math
i_{\mathrm{global}}=i_{\mathrm{local}}+\mathrm{global\_bar\_offset}.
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
