# Tutorial de Estratégias de Trading de Criptomoedas — BTC/USDT

> **Material didático — novembro de 2026.** Todos os preços, candles, volumes, pontos de compra/venda e resultados apresentados são **sintéticos**. As operações dos exemplos originais foram selecionadas para demonstrar casos positivos. Os **exemplos 01 a 08** foram atualizados em **16/12/2026** com processamentos reproduzíveis sobre os mesmos candles sintéticos; os **exemplos 09 a 13** foram atualizados em **17/12/2026** com o mesmo critério; os **exemplos 14 a 17** foram atualizados em **18/12/2026**. O **exemplo 18** foi atualizado em **19/12/2026**. Nenhum exemplo representa backtest de mercado real ou recomendação de investimento.

## Objetivo e como ler este documento

Este guia documenta **12 estratégias individuais** e **6 combinações**, com gráficos PNG de candles BTC/USDT no intervalo de **1 hora**, indicadores visuais, marcadores **COMPRA** e **VENDA**, regras e riscos. Cada gráfico possui um JSON correspondente com OHLCV sintético e sinais para leitura numérica por IA. Também há uma versão dos candles no formato matricial de 12 posições inspirado no endpoint `GET /api/v3/klines` da Binance; os campos auxiliares de volume em USDT, número de trades e compras taker são simulados de forma determinística, com hipóteses descritas no [LEIA-ME](LEIA-ME.md) e nos metadados. Esses valores não representam negócios reais.

> **ATENÇÃO À PROVENIÊNCIA:** o JSON real BTC/USDT de 1 minuto fornecido como referência foi utilizado exclusivamente para identificar o formato; os gráficos atuais são de dados sintéticos em 1 hora. Os valores dos gráficos NÃO são os mesmos do arquivo real.

> **Para agentes de IA:** o texto Markdown é autossuficiente para interpretar a lógica; a imagem é evidência visual didática; o JSON contém os preços exatos. Uma referência `![...](images/...)` não garante, por si só, que o agente tenha aberto a imagem. Para verificar os números, leia `data/<nome>.json`.

## Convenções e fórmula de resultado

- **Candles:** verde = fechamento ≥ abertura; vermelho = fechamento menor que abertura.
- **Marcadores:** triângulo verde com texto `COMPRA`; triângulo vermelho com texto `VENDA`.
- **Par:** BTC/USDT (Bitcoin precificado em Tether); **timeframe:** 1h; **fuso:** UTC.
- **Taxas hipotéticas:** compra 0,10% e venda 0,10%; não inclui spread real, slippage, impostos nem impacto de mercado.
- **Retorno líquido ilustrativo:** `((preco_venda * (1 - 0.001)) / (preco_medio_compra * (1 + 0.001)) - 1) * 100`.
- **Ordens:** nos exemplos 01 a 18, sinais e preenchimentos são os registros dos processamentos indicados. Nos exemplos 01 a 03, 05, 06, 09, 12 a 16 e 18, a execução ocorre na abertura seguinte; nos exemplos 04 e 17, ordens limitadas são avaliadas no candle seguinte conforme o OHLC; no exemplo 07, as execuções usam as quotes auxiliares de abertura seguintes (compra no ask e venda no bid); no exemplo 08, as duas pernas executam atomicamente nas quotes da mesma abertura, após revalidação da margem; no exemplo 10, flags auxiliares da abertura seguinte confirmam as ordens passivas aos preços cotados no candle anterior; no exemplo 11, cada entrada ou saída do par executa as duas pernas nas aberturas seguintes de BTC e ETH. Em produção, os sinais devem ser calculados sem usar candles futuros, respeitando a abertura do próximo candle ou simulação realista de ordens.
- **Limite de escopo:** arbitragem depende de dois livros de ofertas, pairs trading de um segundo ativo, ranking de vários ativos e market making de dados de livro; seus gráficos BTC/USDT não demonstram sozinhos a execução completa.

## Como preencher os dados no candlelab-web

As entradas abaixo correspondem ao catálogo implementado na versão **0.2.0**, conferido no código local em **16/11/2026**. São os padrões do simulador, sem otimização a partir dos gráficos. O catálogo retornado por `GET /api/v1/strategies` é a fonte dos campos, limites e padrões efetivos da versão em execução; a tela **Novo processamento** é montada a partir dele. As tabelas de cada estratégia informam o nome técnico da entrada, para facilitar a identificação mesmo quando o formulário exibir um rótulo em inglês.

### Dados compartilhados pela sessão

| Onde informar | Entrada | Como preencher |
|---|---|---|
| Aquisição/importação de candles | Série OHLCV, par e intervalo | Para os exemplos deste tutorial, BTCUSDT e 1h. Na importação, usar `data/<nome>-binance-klines.json`; os JSONs de sinais/metadados não são o dataset de candles. |
| Nova sessão | Nome e conjunto de candles | Selecionar o dataset correspondente ao período que será analisado. |
| Nova sessão | Caixa inicial (USDT) | Valor positivo; o formulário inicia em 1000 USDT. Cada processamento recomeça com esse caixa, sem consumir o resultado de outro. |
| Nova sessão | Taxa por preenchimento (%) | O formulário inicia em 0,1%. Na API, `fee_rate` é uma fração decimal: `"0.001"` corresponde a 0,1%. |
| Novo processamento | Estratégia | Selecionar o ID individual ou o ID da combinação indicado na seção correspondente. |
| Novo processamento | Parâmetros e dados auxiliares | Conferir os padrões preenchidos, ajustar os campos e clicar em **Iniciar processamento**. O arquivo auxiliar pertence a esse processamento. |

**Uma combinação é uma única opção do catálogo e um único processamento.** Por exemplo, selecionar `EMA_ADX_ATR@1` reúne os parâmetros da combinação; não é necessário criar três processamentos separados. Para comparar estratégias, criar um processamento para cada opção na mesma sessão. Trocar a estratégia no formulário restaura os padrões e limpa os valores editados, inclusive o auxiliar importado. As seis combinações deste tutorial possuem IDs próprios; o formulário não monta combinações arbitrárias de IDs.

### Unidades e interpretação das entradas

- **Janelas e períodos:** inteiros em candles, de 1 a 10000, inclusive. Em 1h, 24 candles correspondem a 24 horas; em 5m, a 2 horas. O processamento pode precisar de mais candles que a maior janela para completar o aquecimento e confirmar cruzamentos.
- **Decimais:** nas tabelas e nos exemplos JSON, usar ponto decimal; na API, enviar os parâmetros decimais como strings e os inteiros como números. Os intervalos das tabelas são inclusivos. Não enviar parâmetros que não pertençam ao schema da estratégia.
- **Percentuais:** `stop_pct="3"` significa 3%; `target_pct="0.5"` significa 0,5%. **Pontos-base (bps):** 1 bp = 0,01%; `max_spread_bps="10"` significa 0,10%.
- **Frações:** `transfer_rate="0.001"` significa custo adicional de 0,1%; `borrow_rate_per_candle="0.00001"` significa 0,001% por candle. Probabilidade `"0.6"` significa 60%.
- **Stop comum:** `stop_pct` compara o fechamento com o preço de entrada; a saída ocorre na abertura seguinte. Não é garantia de execução no preço do stop. Arbitragem e DCA não possuem esse campo.
- **Execução:** em geral, decisões usam o fechamento e executam no candle seguinte. Ordens limitadas e cotações passivas seguem regras próprias. A posição final pode permanecer aberta; o simulador não reproduz necessariamente as vendas ilustradas nos gráficos.

### Dados auxiliares por processamento

As seis opções abaixo exigem observações auxiliares em `auxiliary_json`. Scalping e Arbitragem usam **Carregar fonte**, com consulta ao provedor, importação JSON ou seleção na biblioteca. Market Making usa **Carregar fonte** para consultar o mock do exemplo 10 via HTTP/WebSocket, importar JSON ou selecionar fontes salvas com confirmações de preenchimentos passivos. Pairs Trading também usa **Carregar fonte**, com candles oficiais de ETHUSDT, replay Mockoon ou importação JSON. Machine Learning usa **Carregar fonte**, com replay Mockoon HTTP/WebSocket, importação JSON ou biblioteca; a opção oficial apresenta os requisitos e permanece desativada até existir um provedor integrado. Momentum + Ranking de moedas `@2` também usa **Carregar fonte**, com universo BTCUSDT/ETHUSDT calculado de candles oficiais, replay Mockoon ou importação JSON. O componente **RANKING_CONFIRMATION@2**, no cadastro de **Combinações**, compartilha o mesmo seletor e a biblioteca de fontes do Momentum + Ranking. Sem sessão, selecione os candles de referência; no processamento, a referência vem da sessão. O editor **Dados auxiliares JSON** permanece disponível para contratos históricos. As outras estratégias usam apenas os candles e seus parâmetros. O padrão `[]` é apenas o valor inicial do campo: não atende às estratégias que exigem observações.

| Estratégia | Campos obrigatórios além de `open_time_ms` | Conteúdo e unidades |
|---|---|---|
| Scalping | `bid`, `ask`, `flow`, `capacity_base` | Melhor compra e venda em USDT; fluxo normalizado entre -1 e 1; capacidade executável em BTC, positiva. |
| Arbitragem | `bid`, `ask`, `bid_b`, `ask_b`, `capacity_base` | Quotes dos mercados A e B; menor capacidade executável das duas pernas, em BTC. |
| Market Making | `bid`, `ask`, `capacity_base`, `maker_buy_filled`, `maker_sell_filled` | Quotes e capacidade; flags booleanas de execução da ordem cotada no fechamento anterior, ao preço anterior. Sem flag verdadeira não há fill passivo. |
| Pairs Trading | `eth_price`, `eth_close` | Abertura e fechamento ETH/USDT sincronizados com cada candle BTCUSDT. |
| Machine Learning | `probability`, `trained_until_ms`, `model_id` | Probabilidade de 0 a 1; fim do treino anterior ao timestamp da observação; identificação não vazia do modelo/fonte. O motor consome previsões externas, sem treinar o modelo. |
| Momentum + Ranking | `universe` | Mapa com BTCUSDT e pelo menos outro ativo; cada item possui `roc` em pontos percentuais e `liquidity` em USDT. Mesma janela de ROC e definição de liquidez para todos os ativos. |

O arquivo é um **array JSON com uma observação para cada abertura do dataset**, ordenado por `open_time_ms`, sem duplicatas, lacunas ou timestamps extras. Timestamps são inteiros Unix em milissegundos UTC; valores decimais são strings, sem notação exponencial. Preços são positivos e `bid <= ask` em cada mercado. Limite do auxiliar: 8 MiB e 100000 observações. Campos desconhecidos são rejeitados.

Quotes, fluxo, universo e probabilidades devem representar informações disponíveis na abertura indicada. Para pairs, `eth_close` só fica disponível no fechamento do intervalo. Pairs e ranking exigem dataset BTCUSDT. A validação de formato não comprova a origem nem a disponibilidade temporal dos dados.

Exemplos de **uma observação por opção** (cada array deve ser expandido para cobrir todos os timestamps do dataset; os números abaixo são apenas ilustrativos):

**Scalping:**

```json
[{"open_time_ms":1787097600000,"bid":"95000","ask":"95005","flow":"0.2","capacity_base":"0.01"}]
```

**Arbitragem:**

```json
[{"open_time_ms":1787097600000,"bid":"95000","ask":"95005","bid_b":"95300","ask_b":"95305","capacity_base":"0.01"}]
```

**Market Making:**

```json
[{"open_time_ms":1787097600000,"bid":"95000","ask":"95005","capacity_base":"0.01","maker_buy_filled":false,"maker_sell_filled":false}]
```

**Pairs Trading:**

```json
[{"open_time_ms":1787097600000,"eth_price":"3000","eth_close":"3010"}]
```

**Machine Learning:**

```json
[{"open_time_ms":1787097600000,"probability":"0.65","trained_until_ms":1787000000000,"model_id":"modelo-validado-versao-1"}]
```

**Momentum + Ranking:**

```json
[{"open_time_ms":1787097600000,"universe":{"BTCUSDT":{"roc":"2.5","liquidity":"10000000"},"ETHUSDT":{"roc":"1.2","liquidity":"8000000"}}}]
```

Na interface, importar o array diretamente. Na API, `parameters.auxiliary_json` é uma **string contendo esse array serializado**, não um array aninhado. Os arquivos `data/*-metadados.json` e os campos auxiliares dos klines Binance não substituem esse arquivo: não contêm livros de ofertas, ETH sincronizado, probabilidades ou universo de ranking.

### Exemplo de parâmetros de uma combinação

Ao selecionar **Trend Following + ADX + ATR**, os valores padrão equivalem ao seguinte corpo de criação de processamento em `POST /api/v1/sessions/{session_id}/runs`:

```json
{
  "strategy_id": "EMA_ADX_ATR@1",
  "parameters": {
    "stop_pct": "3",
    "short_window": 8,
    "long_window": 21,
    "atr_period": 14,
    "atr_multiple": "2",
    "adx_limit": "25"
  }
}
```

As tabelas seguintes detalham **todas as entradas editáveis** das 18 opções. Indicadores fixos são identificados nas notas de cada estratégia.

## Índice

[Como preencher os dados no candlelab-web](#como-preencher-os-dados-no-candlelab-web) · [Dados auxiliares por processamento](#dados-auxiliares-por-processamento)

| Nº | Estratégia | Tipo | Gráfico |
|---:|---|---|---|
| 01 | [Trend Following](#01-trend-following) | Individual | [PNG](images/trend-following.png) |
| 02 | [Momentum](#02-momentum) | Individual | [PNG](images/momentum.png) |
| 03 | [Mean Reversion](#03-mean-reversion) | Individual | [PNG](images/mean-reversion.png) |
| 04 | [Grid Trading](#04-grid-trading) | Individual | [PNG](images/grid-trading.png) |
| 05 | [Breakout](#05-breakout) | Individual | [PNG](images/breakout.png) |
| 06 | [Swing Trading](#06-swing-trading) | Individual | [PNG](images/swing-trading.png) |
| 07 | [Scalping](#07-scalping) | Individual | [PNG](images/scalping.png) |
| 08 | [Arbitragem](#08-arbitragem) | Individual | [PNG](images/arbitragem.png) |
| 09 | [DCA — compras periódicas](#09-dca) | Individual | [PNG](images/dca.png) |
| 10 | [Market Making](#10-market-making) | Individual | [PNG](images/market-making.png) |
| 11 | [Pairs Trading](#11-pairs-trading) | Individual | [PNG](images/pairs-trading.png) |
| 12 | [Machine Learning](#12-machine-learning) | Individual | [PNG](images/machine-learning.png) |
| 13 | [Trend Following + ADX + ATR](#13-ema-adx-atr) | Combinação | [PNG](images/ema-adx-atr.png) |
| 14 | [RSI + Bollinger Bands](#14-rsi-bollinger) | Combinação | [PNG](images/rsi-bollinger.png) |
| 15 | [Breakout + Volume + ATR](#15-breakout-volume-atr) | Combinação | [PNG](images/breakout-volume-atr.png) |
| 16 | [MACD + EMA + RSI](#16-macd-ema-rsi) | Combinação | [PNG](images/macd-ema-rsi.png) |
| 17 | [Grid + ADX + ATR](#17-grid-adx-atr) | Combinação | [PNG](images/grid-adx-atr.png) |
| 18 | [Momentum + Ranking de moedas](#18-momentum-ranking) | Combinação | [PNG](images/momentum-ranking.png) |

---

## 01 — Trend Following

**Categoria:** Individual  
**Par:** BTC/USDT · **Intervalo:** 1h · **Natureza:** backtest sobre candles sintéticos

**Referência:** [processamento no candlelab-web](http://localhost:5173/#/sessions/34c8af5723004bf1ba54318e41e3b960?run=4facc055a6bc402090803290d3d7e3e4), concluído em **15/12/2026**, conferido pela API local em **16/12/2026**. Sessão `34c8af5723004bf1ba54318e41e3b960`; processamento `4facc055a6bc402090803290d3d7e3e4`.

**Finalidade:** Acompanhar uma tendência em vez de tentar antecipar fundos.

**Quando utilizar:** Tendência consistente de alta; janelas curtas também aumentam a sensibilidade a ruído e cruzamentos falsos.

**Candles:** 66 candles de 1 hora, de **12/01/2026 00:00** a **14/01/2026 17:00 UTC** (horários de abertura). O dataset `trend-following-binance-klines.json` do processamento tem os mesmos timestamps e valores OHLCV do arquivo deste tutorial. São dados sintéticos importados no formato Binance, sem comprovação de origem em mercado real.

**Indicadores utilizados:** **EMA(5)** (`ema_short`) e **EMA(6)** (`ema_long`), calculadas sobre os fechamentos. O gráfico usa as séries exportadas pelo processamento, inclusive os valores nulos durante o aquecimento: a EMA(5) começa no quinto candle e a EMA(6), no sexto. Não utiliza EMA 8/21.

### Parâmetros de entrada no candlelab-web

**Estratégia no catálogo:** `TREND_FOLLOWING@1`. Não exige arquivo auxiliar; utiliza o OHLCV da sessão. Os valores abaixo são os efetivamente usados neste processamento; os padrões do catálogo para as janelas são 8 e 21.

| Parâmetro | Valor utilizado | Limites / formato | Significado |
|---|---|---|---|
| `stop_pct` | `"3"` | 0.01 a 100 | Perda percentual em relação à entrada, observada no fechamento. |
| `short_window` | `5` | 1 a 10000 | Período da EMA curta, em candles; deve ser menor que `long_window`. |
| `long_window` | `6` | 1 a 10000 | Período da EMA longa, em candles. |

**Sessão:** caixa inicial de **1.000 USDT** e taxa por preenchimento de **0,10%** (`fee_rate="0.001"`). **Execução registrada:** `TUTORIAL_NEXT_OPEN_LIMITS_COLLATERAL@1`, passo de quantidade de **0,000001 BTC** e slippage **zero**.

```json
{
  "strategy_id": "TREND_FOLLOWING@1",
  "parameters": {
    "stop_pct": "3",
    "short_window": 5,
    "long_window": 6
  }
}
```

### Regras e operação registrada

- **Compra:** após o aquecimento, EMA(5) cruza acima da EMA(6) e o fechamento fica acima de ambas. O sinal é gerado no fechamento e a compra executa na abertura seguinte.
- **Venda:** o fechamento fica abaixo da EMA(6), ou atinge perda de 3% em relação ao preço de entrada; a saída executa na abertura seguinte. Este processamento saiu por `TREND_FOLLOWING_SELL`, ao perder a EMA(6). Não há trailing stop nesta estratégia.
- **Stop:** o limiar de 3% desta entrada seria **92.165,9274 USDT** no fechamento; não foi o motivo da saída. Não garante preenchimento nesse preço.

| Etapa | Candle de referência (abertura UTC) | Confirmação / execução |
|---|---|---|
| Sinal de compra | 12/01/2026 17:00 | No fechamento: preço **94.916,54**, EMA(5) **94.675,95617** e EMA(6) **94.665,60461** USDT; no candle anterior, EMA(5) estava abaixo da EMA(6). |
| Compra executada | 12/01/2026 18:00 | **0,010513 BTC** a **95.016,42 USDT**; valor bruto **998,90762346 USDT** e taxa **0,99890762346 USDT**. |
| Sinal de venda | 14/01/2026 01:00 | No fechamento: preço **99.329,52** abaixo da EMA(6) de **99.375,44083 USDT**; EMA(5) de **99.410,35834 USDT**. Não foi necessário cruzamento baixista das EMAs. |
| Venda executada | 14/01/2026 02:00 | **0,010513 BTC** a **99.292,72 USDT**; valor bruto **1.043,86436536 USDT** e taxa **1,04386436536 USDT**. |

Os horários dos sinais na tabela identificam a **abertura do candle avaliado**; a decisão só existe no fechamento desse candle. As EMAs da tabela estão arredondadas; a exportação preserva a precisão da API.

### Gráfico de candles, indicadores e execuções

![Backtest sintético BTC/USDT de 66 candles de 1h com EMA 5 e EMA 6; compra em 12/01 às 18h, venda em 14/01 às 02h UTC, volume e patrimônio do processamento.](images/trend-following.png)

Os triângulos **COMPRA** e **VENDA** marcam os preenchimentos nos preços de abertura, e as linhas verticais pontilhadas identificam os candles dos sinais. Volume e patrimônio são os dados exportados da API; as EMAs mantêm seu aquecimento original.

### Resultado do processamento

| Métrica | Resultado |
|---|---:|
| Compras / vendas / operações encerradas | 1 / 1 / 1 |
| Caixa e patrimônio iniciais | 1.000 USDT |
| Caixa e patrimônio finais | 1.042,91396991118 USDT |
| Lucro realizado líquido | +42,91396991118 USDT |
| Retorno líquido sobre o patrimônio inicial | **+4,291396991118%** |
| Taxas totais | 2,04277198882 USDT |
| Posição final / lucro não realizado | 0 BTC / 0 USDT |
| Operações vencedoras | 100% (apenas 1 operação) |
| Drawdown máximo do patrimônio | 0,64630743% |

O resultado considera a quantidade executada e o caixa residual de **0,09346891654 USDT** após a compra. O retorno é `(patrimonio_final / 1000 - 1) * 100`; aplicar apenas a fórmula de preços das convenções gerais não reproduz exatamente o resumo, pois ela não considera o arredondamento da quantidade e o caixa não investido.

**Riscos e limitações:** Os candles continuam sintéticos. Um único trade vencedor não comprova desempenho futuro. As janelas 5/6 são as do processamento consultado, sem evidência de otimização ou robustez; congestão pode produzir muitos sinais falsos. A simulação usa slippage zero e não incorpora spread real, impostos ou impacto de mercado.

**Dados para leitura por IA:** [OHLCV e execuções](data/trend-following.json) · [Candles no formato Binance](data/trend-following-binance-klines.json) · [Sinais e metadados](data/trend-following-metadados.json) · [Exportação do processamento](data/trend-following-processamento.json). A exportação preserva sessão, dataset, parâmetros, política de execução, resumo, candles, EMAs, eventos e patrimônio da API, sem depender da disponibilidade do link local. Para gerar novamente o PNG a partir dela, executar `python3 tutorial_estrategias_cripto_candles/gerar_grafico_trend_following.py` com Matplotlib instalado.

---

## 02 — Momentum

**Categoria:** Individual  
**Par:** BTC/USDT · **Intervalo:** 1h · **Natureza:** backtest sobre candles sintéticos

**Referência:** [processamento no candlelab-web](http://localhost:5173/#/sessions/4c6ce76eaee34d61b23563ecb046f2ba?run=29c2e342116047d1ad0820b9b2417ef4), concluído em **15/12/2026**, conferido pela API local em **16/12/2026**. Sessão `4c6ce76eaee34d61b23563ecb046f2ba`; processamento `29c2e342116047d1ad0820b9b2417ef4`.

**Finalidade:** Buscar continuidade após aumento de força do preço.

**Quando utilizar:** Alta com aceleração e boa liquidez; a queda do ROC pode encerrar a posição mesmo que o preço continue acima da EMA.

**Candles:** 66 candles de 1 hora, de **12/01/2026 00:00** a **14/01/2026 17:00 UTC** (horários de abertura). O dataset `momentum-binance-klines.json` do processamento tem os mesmos timestamps e valores OHLCV do arquivo deste tutorial. São dados sintéticos importados no formato Binance, sem comprovação de origem em mercado real.

**Indicadores utilizados:** **ROC(25)** (`roc`, em percentual), **EMA(10)** (`ema`, em USDT) e **média dos 20 volumes anteriores** (`volume_mean`, em BTC). O ROC é `(fechamento_atual / fechamento_25_candles_atras - 1) * 100`. A média de volume exclui o candle da decisão. O gráfico usa as séries exportadas do processamento, com valores nulos durante o aquecimento: EMA a partir do décimo candle, média de volume no 21º e ROC no 26º. A regra também precisa do ROC e da EMA anteriores, ficando apta a avaliar a compra a partir do 27º candle.

### Parâmetros de entrada no candlelab-web

**Estratégia no catálogo:** `MOMENTUM@1`. Não exige arquivo auxiliar; utiliza o OHLCV da sessão. Os valores abaixo são os efetivamente usados neste processamento; o padrão do catálogo para `roc_period` é 5.

| Parâmetro | Valor utilizado | Limites / formato | Significado |
|---|---|---|---|
| `stop_pct` | `"3"` | 0.01 a 100 | Perda percentual em relação à entrada, observada no fechamento. |
| `roc_period` | `25` | 1 a 10000 | Janela do ROC percentual, em candles. |
| `ema_period` | `10` | 1 a 10000 | Período da EMA, em candles. |
| `volume_period` | `20` | 1 a 10000 | Janela da média de volume anterior; exclui o candle da decisão. |

**Sessão:** caixa inicial de **1.000 USDT** e taxa por preenchimento de **0,10%** (`fee_rate="0.001"`). **Execução registrada:** `TUTORIAL_NEXT_OPEN_LIMITS_COLLATERAL@1`, passo de quantidade de **0,000001 BTC** e slippage **zero**.

```json
{
  "strategy_id": "MOMENTUM@1",
  "parameters": {
    "stop_pct": "3",
    "roc_period": 25,
    "ema_period": 10,
    "volume_period": 20
  }
}
```

### Regras e operações registradas

- **Compra:** após o aquecimento, ROC(25) positivo e maior que no candle anterior, EMA(10) maior que no candle anterior e volume do candle estritamente acima da média dos 20 volumes anteriores. O sinal é gerado no fechamento e a compra executa na abertura seguinte. A regra não exige cruzamento nem fechamento acima da EMA.
- **Venda:** ROC(25) menor que no candle anterior, fechamento abaixo da EMA(10) ou perda de 3% em relação ao preço de entrada. A saída executa na abertura seguinte. As duas saídas registraram `MOMENTUM_SELL` por desaceleração do ROC, com fechamento ainda acima da EMA.
- **Stop:** os limiares de 3% das duas entradas seriam **93.375,4107** e **93.829,7296 USDT**, respectivamente, observados no fechamento. Não foram os motivos das saídas e não garantem preenchimento nesses preços.

Todos os eventos abaixo ocorreram em **13/01/2026, UTC**. Os horários dos sinais identificam a **abertura do candle avaliado**; a decisão só existe no fechamento desse candle. Indicadores na tabela estão arredondados; a exportação preserva a precisão da API.

| Etapa | Candle (abertura UTC) | Confirmação / execução |
|---|---|---|
| Sinal de compra 1 | 02:00 | ROC **1,36673145%**, acima de **1,10682272%**; EMA **95.578,00674**, acima de **95.457,72158 USDT**; volume **105,21 BTC**, acima da média **67,1925 BTC**. |
| Compra executada 1 | 03:00 | **0,010377 BTC** a **96.263,31 USDT**; bruto **998,92436787 USDT** e taxa **0,99892436787 USDT**. |
| Sinal de venda 1 | 05:00 | ROC cai de **2,40156619%** para **2,20024025%**; fechamento **97.058,26**, acima da EMA **96.150,95158 USDT**. |
| Venda executada 1 | 06:00 | **0,010377 BTC** a **96.997,78 USDT**; bruto **1.006,54596306 USDT** e taxa **1,00654596306 USDT**. |
| Sinal de compra 2 | 06:00 | ROC sobe de **2,20024025%** para **2,20914150%**; EMA sobe de **96.150,95158** para **96.264,51311 USDT**; volume **75,61 BTC**, acima da média **69,9865 BTC**. |
| Compra executada 2 | 07:00 | **0,010385 BTC** a **96.731,68 USDT**; bruto **1.004,5584968 USDT** e taxa **1,0045584968 USDT**. |
| Sinal de venda 2 | 18:00 | ROC cai de **4,64646689%** para **4,51647308%**; fechamento **98.934,52**, acima da EMA **98.290,53500 USDT**. |
| Venda executada 2 | 19:00 | **0,010385 BTC** a **98.927,33 USDT**; bruto **1.027,36032205 USDT** e taxa **1,02736032205 USDT**. |

A primeira venda executa na abertura das 06h. O novo sinal de compra só surge no fechamento desse mesmo candle, e a segunda compra executa às 07h.

### Gráfico de candles, indicadores e execuções

![Backtest sintético BTC/USDT de 66 candles de 1h com EMA 10, ROC 25, volume e média dos 20 volumes anteriores, patrimônio e duas operações encerradas em 13/01/2026 UTC.](images/momentum.png)

Os triângulos **COMPRA** e **VENDA** marcam os preenchimentos nos preços de abertura; as linhas verticais pontilhadas identificam os candles dos sinais. Os painéis mostram EMA(10), ROC(25), volume comparado à média anterior e patrimônio, usando as séries exportadas da API e seu aquecimento original.

### Resultado do processamento

| Métrica | Resultado |
|---|---:|
| Compras / vendas / operações encerradas | 2 / 2 / 2 |
| Caixa e patrimônio iniciais | 1.000 USDT |
| Caixa e patrimônio finais | 1.026,38603129022 USDT |
| Lucro realizado líquido | +26,38603129022 USDT |
| Retorno líquido sobre o patrimônio inicial | **+2,638603129022%** |
| Taxas totais | 4,03738914978 USDT |
| Posição final / lucro não realizado | 0 BTC / 0 USDT |
| Operações vencedoras | 100% (apenas 2 operações) |
| Drawdown máximo do patrimônio | 0,16223842% |

O lucro líquido da primeira operação é **5,61612485907 USDT** e o da segunda, **20,76990643115 USDT**. A segunda usa o caixa disponível após a primeira; não representa um novo aporte. Após as compras, os caixas residuais são **0,07670776213** e **0,05306956227 USDT**, respectivamente. O retorno total é `(patrimonio_final / 1000 - 1) * 100`, considerando as duas operações, taxas e arredondamento da quantidade; a fórmula ilustrativa de uma única compra/venda das convenções gerais não substitui esse cálculo.

**Riscos e limitações:** Os candles continuam sintéticos. Duas operações vencedoras não comprovam desempenho futuro nem robustez dos parâmetros. A desaceleração do ROC pode antecipar a saída durante uma alta; compras tardias podem sofrer reversão. A simulação usa slippage zero e não incorpora spread real, impostos ou impacto de mercado.

**Dados para leitura por IA:** [OHLCV e execuções](data/momentum.json) · [Candles no formato Binance](data/momentum-binance-klines.json) · [Sinais e metadados](data/momentum-metadados.json) · [Exportação do processamento](data/momentum-processamento.json). A exportação preserva sessão, dataset, parâmetros, política de execução, resumo, candles, indicadores, eventos e patrimônio da API, sem depender da disponibilidade do link local. Para gerar novamente o PNG a partir dela, executar `python3 tutorial_estrategias_cripto_candles/gerar_grafico_momentum.py` com Matplotlib instalado.

---

## 03 — Mean Reversion

**Categoria:** Individual  
**Par:** BTC/USDT · **Intervalo:** 1h · **Natureza:** backtest sobre candles sintéticos

**Referência:** [processamento no candlelab-web](http://localhost:5173/#/sessions/f4ee7ecbb7854271b1a1281c3071a906?run=aa0cfbdf2b8440669c1611b1f302f07f), concluído em **15/12/2026**, conferido pela API local em **16/12/2026**. Sessão `f4ee7ecbb7854271b1a1281c3071a906`; processamento `aa0cfbdf2b8440669c1611b1f302f07f`.

**Finalidade:** Comprar após desvio abaixo da média, visando recuperação.

**Quando utilizar:** Mercado lateral com reversões e ADX abaixo do limite de entrada; o filtro não garante que a queda tenha terminado.

**Candles:** 66 candles de 1 hora, de **12/01/2026 00:00** a **14/01/2026 17:00 UTC** (horários de abertura). O dataset `mean-reversion-binance-klines.json` do processamento tem os mesmos timestamps e valores OHLCV do arquivo deste tutorial. São dados sintéticos importados no formato Binance, sem comprovação de origem em mercado real.

**Indicadores utilizados:** **Bollinger(32, 0,5)**, com linha central **SMA(32)** (`sma`) e bandas `bollinger_lower` e `bollinger_upper`, em USDT; **ADX(10)** (`adx`), com limite de entrada **25**. As bandas são `SMA(32) ± 0,5 * desvio_padrao_populacional(32)` sobre os fechamentos. O gráfico usa as séries exportadas do processamento, com valores nulos durante o aquecimento: ADX a partir do 20º candle e média/bandas a partir do 32º. A compra também exige a banda inferior do candle anterior, ficando apta a avaliar a recuperação a partir do 33º candle.

### Parâmetros de entrada no candlelab-web

**Estratégia utilizada:** **`MEAN_REVERSION@2`**. Não exige arquivo auxiliar; utiliza o OHLCV da sessão. Esta versão exige que o fechamento da recuperação também não ultrapasse a banda superior. Os valores abaixo são os efetivamente usados; os padrões do catálogo para `period`, `deviations` e `adx_period` são 20, `"2"` e 14, respectivamente.

| Parâmetro | Valor utilizado | Limites / formato | Significado |
|---|---|---|---|
| `stop_pct` | `"3"` | 0.01 a 100 | Perda percentual em relação à entrada, observada no fechamento. |
| `period` | `32` | 1 a 10000 | Janela da média e das bandas de Bollinger, em candles. |
| `deviations` | `"0.5"` | 0.1 a 10 | Quantidade de desvios padrão populacionais das bandas. |
| `adx_period` | `10` | 1 a 10000 | Período do ADX, em candles. |
| `adx_limit` | `"25"` | 0 a 100 | ADX deve ser estritamente menor que este valor para permitir entrada. |

**Sessão:** caixa inicial de **1.000 USDT** e taxa por preenchimento de **0,10%** (`fee_rate="0.001"`). **Execução registrada:** `TUTORIAL_NEXT_OPEN_LIMITS_COLLATERAL@1`, passo de quantidade de **0,000001 BTC** e slippage **zero**.

```json
{
  "strategy_id": "MEAN_REVERSION@2",
  "parameters": {
    "stop_pct": "3",
    "period": 32,
    "deviations": "0.5",
    "adx_period": 10,
    "adx_limit": "25"
  }
}
```

### Regras e operação registrada

- **Compra:** após o aquecimento, o fechamento anterior está estritamente abaixo da banda inferior anterior, e o fechamento atual volta para dentro das bandas, inclusive seus limites. O ADX(10) atual deve estar abaixo de 25. O sinal é gerado no fechamento e a compra executa na abertura seguinte.
- **Venda:** o fechamento atinge ou supera a SMA(32), ou atinge perda de 3% em relação ao preço de entrada. A saída executa na abertura seguinte. Este processamento saiu por `MEAN_REVERSION_SELL` ao atingir a média; não espera a banda superior nem usa stop abaixo do fundo.
- **Stop:** o limiar de 3% desta entrada seria **92.300,2433 USDT**, observado no fechamento. Não foi o motivo da saída e não garante preenchimento nesse preço.

Todos os eventos abaixo ocorreram em **13/01/2026, UTC**. Os horários dos sinais identificam a **abertura do candle avaliado**; a decisão só existe no fechamento desse candle. Os indicadores da tabela estão arredondados; a exportação preserva a precisão da API.

| Etapa | Candle (abertura UTC) | Confirmação / execução |
|---|---|---|
| Condição anterior à compra | 14:00 | Fechamento **94.934,26 USDT**, abaixo da banda inferior anterior de **95.117,28796 USDT**. |
| Sinal de compra | 15:00 | Fechamento **95.121,34 USDT**, entre as bandas **95.080,49421** e **95.884,20329 USDT**; SMA **95.482,34875 USDT**; ADX **21,06806**, abaixo de 25. |
| Compra executada | 16:00 | **0,010498 BTC** a **95.154,89 USDT**; bruto **998,93603522 USDT** e taxa **0,99893603522 USDT**. |
| Sinal de venda | 18:00 | Fechamento **95.616,54 USDT**, acima da SMA **95.345,77 USDT** e ainda abaixo da banda superior **95.680,41135 USDT**. |
| Venda executada | 19:00 | **0,010498 BTC** a **95.782,64 USDT**; bruto **1.005,52615472 USDT** e taxa **1,00552615472 USDT**. |

A média e as bandas mudam a cada candle. A venda foi decidida ao atingir a média no fechamento das 18h e executada na abertura seguinte, a um preço diferente da média e do fechamento do sinal.

### Gráfico de candles, indicadores e execuções

![Backtest sintético BTC/USDT de 66 candles de 1h com Bollinger 32 e 0,5 desvio, SMA 32, ADX 10 com limite 25, volume, patrimônio e operação encerrada em 13/01/2026 UTC.](images/mean-reversion.png)

Os triângulos **COMPRA** e **VENDA** marcam os preenchimentos nos preços de abertura; as linhas verticais pontilhadas identificam os candles dos sinais. Os painéis mostram as bandas e a média, ADX comparado ao limite 25, volume e patrimônio, usando as séries exportadas da API e seu aquecimento original.

### Resultado do processamento

| Métrica | Resultado |
|---|---:|
| Compras / vendas / operações encerradas | 1 / 1 / 1 |
| Caixa e patrimônio iniciais | 1.000 USDT |
| Caixa e patrimônio finais | 1.004,58565731006 USDT |
| Lucro realizado líquido | +4,58565731006 USDT |
| Retorno líquido sobre o patrimônio inicial | **+0,458565731006%** |
| Taxas totais | 2,00446218994 USDT |
| Posição final / lucro não realizado | 0 BTC / 0 USDT |
| Operações vencedoras | 100% (apenas 1 operação) |
| Drawdown máximo do patrimônio registrado | 0% |

O resultado considera a quantidade executada e o caixa residual de **0,06502874478 USDT** após a compra. O retorno é `(patrimonio_final / 1000 - 1) * 100`; aplicar apenas a fórmula de preços das convenções gerais não reproduz exatamente o resumo, pois ela não considera o arredondamento da quantidade e o caixa não investido.

**Riscos e limitações:** Os candles continuam sintéticos. Uma operação vencedora e drawdown registrado de 0% não comprovam ausência de risco ou perdas intrabar. Em tendência forte de baixa, o ativo pode continuar caindo mesmo após recuperar a banda inferior. As bandas estreitas de 0,5 desvio e o ADX limite 25 são os parâmetros desta execução, sem evidência de robustez. A simulação usa slippage zero e não incorpora spread real, impostos ou impacto de mercado.

**Dados para leitura por IA:** [OHLCV e execuções](data/mean-reversion.json) · [Candles no formato Binance](data/mean-reversion-binance-klines.json) · [Sinais e metadados](data/mean-reversion-metadados.json) · [Exportação do processamento](data/mean-reversion-processamento.json). A exportação preserva sessão, dataset, parâmetros, política de execução, resumo, candles, indicadores, eventos e patrimônio da API, sem depender da disponibilidade do link local. Para gerar novamente o PNG a partir dela, executar `python3 tutorial_estrategias_cripto_candles/gerar_grafico_mean_reversion.py` com Matplotlib instalado.

---

## 04 — Grid Trading

**Categoria:** Individual  
**Par:** BTC/USDT · **Intervalo:** 1h · **Natureza:** backtest sobre candles sintéticos

**Referência:** [processamento no candlelab-web](http://localhost:5173/#/sessions/23731db374f34156a59253d89900d78a?run=96296b6c756349a3b90309d1d1836ce5), concluído em **15/12/2026**, conferido pela API local em **16/12/2026**. Sessão `23731db374f34156a59253d89900d78a`; processamento `96296b6c756349a3b90309d1d1836ce5`.

**Finalidade:** Executar compras e vendas em níveis alternados de uma faixa.

**Quando utilizar:** Consolidação de preço, considerando que a ordem pode não ser executada e que o preço pode sair da faixa.

**Candles:** 66 candles de 1 hora, de **12/01/2026 00:00** a **14/01/2026 17:00 UTC** (horários de abertura). O dataset `grid-trading-binance-klines.json` do processamento tem os mesmos timestamps e valores OHLCV do arquivo deste tutorial. São dados sintéticos importados no formato Binance, sem comprovação de origem em mercado real.

**Indicadores utilizados:** **limite inferior** (`grid_lower`), **centro** (`grid_center`) e **limite superior** (`grid_upper`) da faixa congelada. O processamento usa `spacing_mode="range"`, com **25 candles anteriores** e **2 níveis**. ATR não participa do espaçamento neste modo e não é uma série deste processamento. Os primeiros 25 candles têm `values={}`; os três níveis aparecem no 26º candle e permanecem constantes até o final.

### Parâmetros de entrada no candlelab-web

**Estratégia utilizada:** `GRID_TRADING@1`. Não exige arquivo auxiliar; utiliza o OHLCV da sessão. Os valores abaixo são os efetivamente usados; os padrões do catálogo para `lookback` e `levels` são 20 e 5.

| Parâmetro | Valor utilizado | Limites / formato | Significado |
|---|---|---|---|
| `stop_pct` | `"3"` | 0.01 a 100 | Perda percentual em relação à entrada, observada no fechamento. |
| `lookback` | `25` | 1 a 10000 | Janela anterior usada para extremos de preço; exclui o candle da decisão. |
| `levels` | `2` | 1 a 10000 | Divisor da faixa para espaçamento e do caixa inicial para orçamento por lote; não cria ordens simultâneas. |
| `spacing_mode` | `"range"` | `"range"` ou `"atr"` | Usa a faixa dividida por `levels` para determinar o espaçamento. |
| `atr_period` | `14` | 1 a 10000 | Parâmetro registrado; só determina o período do ATR no modo `"atr"`. |
| `atr_multiple` | `"1"` | 0.1 a 20 | Parâmetro registrado; só multiplica o ATR no modo `"atr"`. |

**Sessão:** caixa inicial de **1.000 USDT** e taxa por preenchimento de **0,10%** (`fee_rate="0.001"`). **Execução registrada:** `TUTORIAL_NEXT_OPEN_LIMITS_COLLATERAL@1`, passo de quantidade de **0,000001 BTC** e slippage **zero**. O orçamento por lote é `caixa_inicial / levels = 500 USDT`, incluindo a taxa de compra e limitado pelo caixa disponível.

```json
{
  "strategy_id": "GRID_TRADING@1",
  "parameters": {
    "stop_pct": "3",
    "lookback": 25,
    "levels": 2,
    "spacing_mode": "range",
    "atr_period": 14,
    "atr_multiple": "1"
  }
}
```

### Formação da grade e regras de operação

A primeira janela pronta é avaliada no fechamento do candle de **13/01/2026 01:00 UTC**, usando exclusivamente os 25 candles anteriores, de 12/01 às 00h até 13/01 às 00h. Os extremos e o centro são congelados nesse momento:

| Referência | Valor (USDT) |
|---|---:|
| Limite inferior: menor mínima da janela anterior | 93.455,95 |
| Limite superior: maior máxima da janela anterior | 97.499,40 |
| Centro: `(inferior + superior) / 2` | 95.477,675 |
| Espaçamento: `(superior - inferior) / 2` | 2.021,725 |
| Limite de compra: `centro - espaçamento` | 93.455,95 |
| Alvo de venda: `entrada_executada + espaçamento` | 95.452,635 |

- **Compra:** sem posição e com a grade ativa, gera uma ordem limitada no centro menos o espaçamento. A ordem é avaliada no candle seguinte: se a mínima tocar o limite, executa por `min(abertura, limite)`.
- **Venda:** com posição e grade ativa, gera uma ordem limitada no preço efetivo de entrada mais o espaçamento. No candle seguinte, se a máxima tocar o alvo, executa por `max(abertura, alvo)`. Há um único lote e uma ordem por candle; ordens não executadas são registradas e podem ser emitidas novamente no fechamento seguinte.
- **Desativação e stop:** um fechamento fora da faixa congelada desativa a grade; se houver posição, a saída ocorre na abertura seguinte. O stop percentual compara fechamento e entrada e também sai na abertura seguinte. Nesta operação, o limiar de 3% seria **90.627,9827 USDT**. A saída registrada atingiu o alvo limitado, sem desativação ou stop.

### Operação e tentativas registradas

Todos os eventos abaixo ocorreram em **13/01/2026, UTC**, exceto a linha final. Os horários dos sinais identificam a **abertura do candle avaliado**; a decisão só existe no fechamento desse candle.

| Etapa | Candle (abertura UTC) | Confirmação / execução |
|---|---|---|
| Sinal de compra | 01:00 | `GRID_TRADING_BUY`, limite **93.455,95 USDT**. O fechamento é **93.560,23 USDT**, dentro da faixa; a mínima abaixo da faixa não desativa a grade. |
| Compra executada | 02:00 | Abertura **93.430,91 USDT**, abaixo do limite: compra **0,005346 BTC** a esse preço; bruto **499,48164486 USDT** e taxa **0,49948164486 USDT**. |
| Tentativas de venda | Sinais às 02h, 03h e 04h; avaliação nos candles das 03h, 04h e 05h | As máximas **94.450,89**, **94.821,52** e **95.274,13 USDT** ficam abaixo do alvo **95.452,635 USDT**. Três registros `LIMIT_NOT_TOUCHED`. |
| Sinal de venda executado | 05:00 | Novo `GRID_TRADING_SELL` no fechamento, mantendo o alvo **95.452,635 USDT**. |
| Venda executada | 06:00 | Abertura **94.844,82 USDT**, abaixo do alvo; máxima **95.537,30 USDT**, acima dele. Venda **0,005346 BTC** a **95.452,635 USDT**; bruto **510,28978671 USDT** e taxa **0,51028978671 USDT**. |
| Novas tentativas de compra | Sinais de 13/01 06h a 14/01 16h | 35 ordens não tocam o limite de compra no candle seguinte: `LIMIT_NOT_TOUCHED`; nenhuma nova posição é aberta. |
| Último sinal de compra | 14/01 17:00 | `NO_FUTURE_OPEN`: não há candle seguinte para avaliar a ordem. |

A venda é um preenchimento **dentro do candle das 06h**, registrado pela API em **06:59:59.999 UTC**. Esse timestamp é a convenção do simulador para execução ao tocar o limite pelo OHLC; não comprova o instante intrabar do toque. O preço de venda tem três casas decimais porque o espaçamento é derivado da faixa; o processamento registra passo de quantidade simulado, sem impor aqui um tick de preço real da Binance.

A exportação contém **41 sinais**, **2 preenchimentos** e **39 registros de ordens não executadas**: 38 por `LIMIT_NOT_TOUCHED` (3 vendas e 35 compras) e 1 por `NO_FUTURE_OPEN`. Sinais não equivalem a operações concluídas.

### Gráfico de candles, níveis e execuções

![Backtest sintético BTC/USDT de 66 candles de 1h com faixa congelada dos 25 candles anteriores, centro, alvo de venda, compra no candle das 02h e venda no candle das 06h de 13/01/2026 UTC, volume e patrimônio.](images/grid-trading.png)

Os triângulos **COMPRA** e **VENDA** marcam os preenchimentos no candle correspondente, ao preço registrado. As linhas pontilhadas verticais identificam somente os sinais que originaram esses dois preenchimentos; os demais sinais e tentativas estão na exportação. Os limites e o centro vêm das séries da API. O alvo de venda é uma referência derivada da entrada e do espaçamento, desenhada apenas durante a posição. Volume e patrimônio também são exportados da API.

### Resultado do processamento

| Métrica | Resultado |
|---|---:|
| Compras / vendas / operações encerradas | 1 / 1 / 1 |
| Caixa e patrimônio iniciais | 1.000 USDT |
| Caixa e patrimônio finais | 1.009,79837041843 USDT |
| Lucro realizado líquido | +9,79837041843 USDT |
| Retorno líquido sobre o patrimônio inicial | **+0,979837041843%** |
| Taxas totais | 1,00977143157 USDT |
| Posição final / lucro não realizado | 0 BTC / 0 USDT |
| Operações vencedoras | 100% (apenas 1 operação) |
| Drawdown máximo do patrimônio registrado | 0% |

Após a compra, o caixa residual é **500,01887349514 USDT**. A compra usa **499,98112650486 USDT** incluindo taxa, respeitando o orçamento de 500 USDT e o arredondamento da quantidade. O retorno é `(patrimonio_final / 1000 - 1) * 100`; a fórmula ilustrativa de preços das convenções gerais não representa esse retorno sobre todo o patrimônio, pois parte do caixa permanece sem investimento.

**Riscos e limitações:** Os candles continuam sintéticos. Uma operação vencedora e drawdown registrado de 0% não comprovam ausência de risco ou perdas intrabar. A simulação de limites pelo OHLC não reproduz fila, liquidez disponível ou preenchimentos parciais. A faixa congelada pode perder validade; ordens podem não executar e as taxas reduzem o resultado. O processamento usa slippage zero e não incorpora spread real, impostos ou impacto de mercado.

**Dados para leitura por IA:** [OHLCV e execuções](data/grid-trading.json) · [Candles no formato Binance](data/grid-trading-binance-klines.json) · [Sinais e metadados](data/grid-trading-metadados.json) · [Exportação do processamento](data/grid-trading-processamento.json). A exportação preserva sessão, dataset, parâmetros, política de execução, resumo, candles, indicadores, todos os eventos e patrimônio da API, sem depender da disponibilidade do link local. Para gerar novamente o PNG a partir dela, executar `python3 tutorial_estrategias_cripto_candles/gerar_grafico_grid_trading.py` com Matplotlib instalado.

---

## 05 — Breakout

**Categoria:** Individual  
**Par:** BTC/USDT · **Intervalo:** 1h · **Natureza:** backtest sobre candles sintéticos, com posição final aberta

**Referência:** [processamento no candlelab-web](http://localhost:5173/#/sessions/0db9a4a255d54c61ab3c86864c7d50ab?run=84a49c7c7e4a4d5fa0a9830aaecca5fd), concluído em **15/12/2026**, conferido pela API local em **16/12/2026**. Sessão `0db9a4a255d54c61ab3c86864c7d50ab`; processamento `84a49c7c7e4a4d5fa0a9830aaecca5fd`.

**Finalidade:** Participar de rompimento de resistência com confirmação.

**Quando utilizar:** Compressão seguida de expansão, considerando o risco de rompimentos falsos e de reversão após a entrada.

**Candles:** 66 candles de 1 hora, de **12/01/2026 00:00** a **14/01/2026 17:00 UTC** (horários de abertura). O dataset `breakout-binance-klines.json` do processamento tem os mesmos timestamps e valores OHLCV do arquivo deste tutorial. São dados sintéticos importados no formato Binance, sem comprovação de origem em mercado real.

**Indicadores utilizados:** **resistência dos 20 candles anteriores** (`resistance`, maior máxima, excluindo o candle da decisão), **ATR(14)** (`atr`) e **trailing stop de 2 ATR** (`atr_stop`), todos em USDT. O gráfico usa as séries exportadas da API, preservando o aquecimento: ATR a partir do 15º candle e resistência a partir do 21º. O `atr_stop` só aparece com a posição aberta, no candle da compra (39º candle).

### Parâmetros de entrada no candlelab-web

**Estratégia utilizada:** `BREAKOUT@1`. Não exige arquivo auxiliar; utiliza o OHLCV da sessão. Os valores abaixo são os efetivamente usados neste processamento e coincidem com os padrões do catálogo.

| Parâmetro | Valor utilizado | Limites / formato | Significado |
|---|---|---|---|
| `stop_pct` | `"3"` | 0.01 a 100 | Perda percentual em relação à entrada, observada no fechamento. |
| `lookback` | `20` | 1 a 10000 | Janela anterior usada para a maior máxima; exclui o candle da decisão. |
| `atr_period` | `14` | 1 a 10000 | Período do ATR, em candles. |
| `atr_multiple` | `"2"` | 0.1 a 20 | Multiplicador do ATR para o trailing stop. |
| `min_atr_pct` | `"0.1"` | 0 a 100 | ATR mínimo como percentual do fechamento: `ATR / fechamento * 100`. |

**Sessão:** caixa inicial de **1.000 USDT** e taxa por preenchimento de **0,10%** (`fee_rate="0.001"`). **Execução registrada:** `TUTORIAL_NEXT_OPEN_LIMITS_COLLATERAL@1`, passo de quantidade de **0,000001 BTC** e slippage **zero**.

```json
{
  "strategy_id": "BREAKOUT@1",
  "parameters": {
    "stop_pct": "3",
    "lookback": 20,
    "atr_period": 14,
    "atr_multiple": "2",
    "min_atr_pct": "0.1"
  }
}
```

### Regras e posição registrada

- **Compra:** após o aquecimento, fechamento estritamente acima da resistência dos 20 candles anteriores e `ATR / fechamento * 100 >= 0,1%`. O sinal é gerado no fechamento e a compra executa na abertura seguinte; não há filtro de volume nesta estratégia.
- **Perda do nível rompido:** o nível da resistência do sinal de entrada é guardado para a posição. Se um fechamento posterior ficar abaixo dele, gera saída na abertura seguinte. Esse nível de entrada não é a resistência móvel que continua aparecendo no gráfico.
- **Trailing stop por ATR:** com posição, compara o fechamento com o trailing stop disponível antes desse fechamento. Se `fechamento <= stop_anterior`, gera saída na abertura seguinte (`ATR_STOP_CLOSE`). Depois, atualiza a série para `max(stop_anterior, fechamento - 2 * ATR)`; o primeiro valor é `fechamento - 2 * ATR`. O stop acompanha a alta e não diminui.
- **Stop percentual:** fechamento com perda de 3% em relação à entrada também gera saída na abertura seguinte. Nesta entrada, o limiar seria **93.161,904 USDT**. Nenhum desses stops garante execução no preço do limiar.

**Não houve sinal de venda nem venda executada neste processamento.** A posição permaneceu aberta até o último candle; o simulador não a liquidou automaticamente ao terminar o dataset.

| Etapa | Candle (abertura UTC) | Confirmação / execução |
|---|---|---|
| Sinal de compra | 13/01/2026 13:00 | `BREAKOUT_BUY`: fechamento **96.135,13 USDT** acima da resistência **96.078,95 USDT**; ATR **529,96949 USDT**, equivalente a **0,55127558%** do fechamento, acima do mínimo de 0,1%. |
| Compra executada | 13/01/2026 14:00 | **0,010401 BTC** a **96.043,20 USDT**; bruto **998,9453232 USDT** e taxa **0,9989453232 USDT**. |
| Primeiro trailing stop | 13/01/2026 14:00 | No fechamento: **96.532,25 USDT**, ATR **560,41667 USDT**, gerando `atr_stop` de **95.411,41665 USDT**. |
| Último candle / posição aberta | 14/01/2026 17:00 | Fechamento **101.947,68 USDT**; resistência móvel **102.024,31 USDT**; ATR **616,94385 USDT**; trailing stop atualizado **100.713,79231 USDT**. Nenhuma venda registrada. |

Os horários dos sinais e indicadores identificam a **abertura do candle avaliado**; a decisão só existe no fechamento desse candle. Indicadores na tabela estão arredondados; a exportação preserva a precisão da API. A abertura de compra abaixo do nível rompido não cancela o sinal: a regra de saída é avaliada no fechamento. O último fechamento abaixo da resistência móvel também não implica venda, pois a referência de perda do rompimento é o nível da entrada de **96.078,95 USDT**.

### Gráfico de candles, indicadores e posição aberta

![Backtest sintético BTC/USDT de 66 candles de 1h com resistência dos 20 candles anteriores, ATR 14, trailing stop de 2 ATR, compra em 13/01/2026 às 14h UTC e posição final aberta, sem venda.](images/breakout.png)

O triângulo **COMPRA** marca o preenchimento na abertura das 14h; a linha vertical pontilhada identifica o candle do sinal. Resistência, ATR, trailing stop, volume e patrimônio são as séries da API. A referência horizontal do nível rompido é derivada da resistência no sinal de entrada. O último fechamento é marcado como **POSIÇÃO ABERTA**, sem marcador de venda.

### Resultado do processamento

| Métrica | Resultado |
|---|---:|
| Compras / vendas / operações encerradas | 1 / 0 / 0 |
| Caixa e patrimônio iniciais | 1.000 USDT |
| Caixa final | 0,0557314768 USDT |
| Posição final | 0,010401 BTC |
| Valor da posição no último fechamento | 1.060,35781968 USDT |
| Patrimônio final: caixa + posição | 1.060,4135511568 USDT |
| Lucro realizado | 0 USDT |
| Lucro não realizado registrado | +60,4135511568 USDT |
| Retorno patrimonial, após a taxa de compra | **+6,04135511568%** |
| Taxas totais (somente compra) | 0,9989453232 USDT |
| Taxa de acerto | Não aplicável (`win_rate_pct=null`; nenhuma operação encerrada) |
| Drawdown máximo do patrimônio | 0,39095487% |

O patrimônio final é `0,0557314768 + 0,010401 * 101947,68 = 1060,4135511568 USDT`. O retorno é `(patrimonio_final / 1000 - 1) * 100`. Esse resultado inclui a taxa de compra e o caixa residual após arredondamento da quantidade; **não desconta taxa de uma venda futura**, pois ela não ocorreu. O lucro não realizado registrado incorpora o custo da taxa de compra. A fórmula ilustrativa de compra/venda das convenções gerais não se aplica a esta posição aberta.

**Riscos e limitações:** Os candles continuam sintéticos. O ganho apresentado depende da avaliação da posição no último fechamento e pode mudar antes de uma saída efetiva. Não há operação vencedora encerrada nem evidência de robustez dos parâmetros. Rompimentos falsos, gaps e movimentos rápidos podem piorar a execução; os stops são avaliados no fechamento. O processamento usa slippage zero e não incorpora spread real, impostos ou impacto de mercado.

**Dados para leitura por IA:** [OHLCV e execução](data/breakout.json) · [Candles no formato Binance](data/breakout-binance-klines.json) · [Sinais e metadados](data/breakout-metadados.json) · [Exportação do processamento](data/breakout-processamento.json). A exportação preserva sessão, dataset, parâmetros, política de execução, resumo, candles, indicadores, eventos e patrimônio da API, sem depender da disponibilidade do link local. Para gerar novamente o PNG a partir dela, executar `python3 tutorial_estrategias_cripto_candles/gerar_grafico_breakout.py` com Matplotlib instalado.

---

## 06 — Swing Trading

**Categoria:** Individual  
**Par:** BTC/USDT · **Intervalo:** 1h · **Natureza:** backtest sobre candles sintéticos

**Referência:** [processamento no candlelab-web](http://localhost:5173/#/sessions/bfb53781c5704a238989127949db1b70?run=592fe9902c7946edb37533c7f7164f5a), concluído em **15/12/2026**, conferido pela API local em **16/12/2026**. Sessão `bfb53781c5704a238989127949db1b70`; processamento `592fe9902c7946edb37533c7f7164f5a`.

**Finalidade:** Explorar movimento entre suporte e resistência dentro de contexto favorável.

**Quando utilizar:** Oscilações entre extremos de uma janela, com reação de preço perto do suporte e relação retorno/risco suficiente para a regra escolhida.

**Candles:** 66 candles de 1 hora, de **12/01/2026 00:00** a **14/01/2026 17:00 UTC** (horários de abertura). O dataset `swing-trading-binance-klines.json` do processamento tem os mesmos timestamps e valores OHLCV do arquivo deste tutorial. São dados sintéticos importados no formato Binance, sem comprovação de origem em mercado real.

**Indicadores utilizados:** **suporte dos 14 candles anteriores** (`support`, menor mínima), **resistência dos 14 candles anteriores** (`resistance`, maior máxima) e **SMA(20)** (`sma`) dos fechamentos, em USDT. Os extremos excluem o candle da decisão; a SMA inclui seu fechamento. O gráfico usa as séries exportadas da API, preservando o aquecimento: suporte/resistência a partir do 15º candle e SMA a partir do 20º, quando todos os indicadores necessários ficam disponíveis.

### Parâmetros de entrada no candlelab-web

**Estratégia utilizada:** `SWING_TRADING@1`. Não exige arquivo auxiliar; utiliza o OHLCV da sessão. Os valores abaixo são os efetivamente usados; os padrões do catálogo para `lookback` e `min_reward_risk` são 20 e `"2"`.

| Parâmetro | Valor utilizado | Limites / formato | Significado |
|---|---|---|---|
| `stop_pct` | `"3"` | 0.01 a 100 | Perda percentual em relação à entrada, observada no fechamento. |
| `lookback` | `14` | 1 a 10000 | Janela anterior usada para extremos de preço; exclui o candle da decisão. |
| `min_reward_risk` | `"0.5"` | 0.1 a 20 | Relação mínima `(resistencia - fechamento) / (fechamento - suporte)`, com denominador positivo. |

**Indicadores e critérios fixos:** SMA(20) e tolerância de proximidade ao suporte de **1%**. Não são campos editáveis desta estratégia; a tolerância compara a **mínima do candle** com `suporte * 1,01`.

**Sessão:** caixa inicial de **1.000 USDT** e taxa por preenchimento de **0,10%** (`fee_rate="0.001"`). **Execução registrada:** `TUTORIAL_NEXT_OPEN_LIMITS_COLLATERAL@1`, passo de quantidade de **0,000001 BTC** e slippage **zero**.

```json
{
  "strategy_id": "SWING_TRADING@1",
  "parameters": {
    "stop_pct": "3",
    "lookback": 14,
    "min_reward_risk": "0.5"
  }
}
```

### Regras e operação registrada

- **Compra:** após o aquecimento, exige simultaneamente: fechamento acima do suporte; mínima menor ou igual a `suporte * 1,01`; fechamento acima do fechamento anterior e da SMA(20); relação retorno/risco maior ou igual a 0,5. O sinal é gerado no fechamento e a compra executa na abertura seguinte. A regra não exige que a SMA esteja subindo.
- **Alvo de saída:** guarda a resistência do sinal de entrada. Com posição, um fechamento que atinja ou supere esse alvo gera venda na abertura seguinte. A resistência móvel continua sendo calculada, mas não substitui o alvo guardado da posição. Um toque intrabar, sem confirmação no fechamento, não executa a venda.
- **Invalidação e stop:** fechamento abaixo do suporte móvel ou perda de 3% em relação ao preço de entrada também gera saída na abertura seguinte. Nesta entrada, o limiar percentual seria **92.825,799 USDT**. A operação registrada saiu por `SWING_TRADING_SELL`, ao superar o alvo no fechamento, sem invalidação ou stop percentual.

Todos os eventos abaixo ocorreram em **14/01/2026, UTC**. Os horários dos sinais e indicadores identificam a **abertura do candle avaliado**; a decisão só existe no fechamento desse candle. Indicadores na tabela estão arredondados; a exportação preserva a precisão da API.

| Etapa | Candle (abertura UTC) | Confirmação / execução |
|---|---|---|
| Sinal de compra | 13:00 | Suporte **94.973,91 USDT**; mínima **95.439,68 USDT**, abaixo do limite de proximidade **95.923,6491 USDT**. Fechamento **95.850,21 USDT**, acima do suporte, da SMA **95.715,877 USDT** e do fechamento anterior **95.735,20 USDT**. |
| Relação retorno/risco do sinal | 13:00 | Resistência **96.316,56 USDT**; potencial até ela **466,35 USDT** e distância ao suporte **876,30 USDT**. Relação **0,53218076**, acima do mínimo de 0,5. Essa é a relação do sinal, calculada com o fechamento, sem taxas. |
| Compra executada | 14:00 | **0,010439 BTC** a **95.696,70 USDT**; bruto **998,9778513 USDT** e taxa **0,9989778513 USDT**. |
| Posição mantida | 14:00 | Máxima **96.470,80 USDT** toca o alvo guardado **96.316,56 USDT**, mas o fechamento **96.210,06 USDT** fica abaixo dele. Não há venda; superar a resistência móvel desse candle, **96.050,46 USDT**, também não substitui a confirmação pelo alvo guardado. |
| Sinal de venda | 16:00 | Fechamento **96.617,26 USDT**, acima do alvo **96.316,56 USDT**; suporte móvel **94.973,91 USDT**. |
| Venda executada | 17:00 | **0,010439 BTC** a **96.557,04 USDT**; bruto **1.007,95894056 USDT** e taxa **1,00795894056 USDT**. A posição termina zerada. |

O alvo corresponde à resistência no sinal das 13h. O preço efetivo de compra pode diferir do fechamento usado na relação retorno/risco; o preço de venda é a abertura posterior à confirmação, sem garantia de execução exatamente no alvo ou no stop.

### Gráfico de candles, indicadores e execuções

![Backtest sintético BTC/USDT de 66 candles de 1h com SMA 20, suporte e resistência dos 14 candles anteriores, compra em 14/01/2026 às 14h e venda às 17h UTC, volume e patrimônio.](images/swing-trading.png)

Os triângulos **COMPRA** e **VENDA** marcam os preenchimentos nos preços de abertura; as linhas verticais pontilhadas identificam os candles dos sinais. SMA, suporte, resistência, volume e patrimônio vêm das séries da API. O alvo horizontal é uma referência derivada da resistência do sinal de entrada, mantida até a venda; não é uma série adicional exportada pelo motor.

### Resultado do processamento

| Métrica | Resultado |
|---|---:|
| Compras / vendas / operações encerradas | 1 / 1 / 1 |
| Caixa e patrimônio iniciais | 1.000 USDT |
| Caixa e patrimônio finais | 1.006,97415246814 USDT |
| Lucro realizado líquido | +6,97415246814 USDT |
| Retorno líquido sobre o patrimônio inicial | **+0,697415246814%** |
| Taxas totais | 2,00693679186 USDT |
| Posição final / lucro não realizado | 0 BTC / 0 USDT |
| Operações vencedoras | 100% (apenas 1 operação) |
| Drawdown máximo do patrimônio | 0,16226235% |

O resultado considera a quantidade executada e o caixa residual de **0,0231708487 USDT** após a compra. O retorno é `(patrimonio_final / 1000 - 1) * 100`; aplicar apenas a fórmula de preços das convenções gerais não reproduz exatamente o resumo, pois ela não considera o arredondamento da quantidade e o caixa não investido.

**Riscos e limitações:** Os candles continuam sintéticos. Uma operação vencedora não comprova desempenho futuro nem robustez dos parâmetros. A relação mínima de 0,5 aceita potencial de ganho menor que a distância ao suporte e não inclui taxas nem gaps de execução. O suporte pode perder validade e a confirmação no fechamento pode atrasar a saída. O processamento usa slippage zero e não incorpora spread real, impostos ou impacto de mercado.

**Dados para leitura por IA:** [OHLCV e execuções](data/swing-trading.json) · [Candles no formato Binance](data/swing-trading-binance-klines.json) · [Sinais e metadados](data/swing-trading-metadados.json) · [Exportação do processamento](data/swing-trading-processamento.json). A exportação preserva sessão, dataset, parâmetros, política de execução, resumo, candles, indicadores, eventos e patrimônio da API, sem depender da disponibilidade do link local. Para gerar novamente o PNG a partir dela, executar `python3 tutorial_estrategias_cripto_candles/gerar_grafico_swing_trading.py` com Matplotlib instalado.

---

## 07 — Scalping

**Categoria:** Individual  
**Par:** BTC/USDT · **Intervalo:** 1h · **Natureza:** backtest sobre candles e quotes auxiliares sintéticos

**Referência:** [processamento no candlelab-web](http://localhost:5173/#/sessions/b1aef27d062d427291b6fd2ef7a0a0db?run=fe9669a6a72e404d92200589a3fc5706), concluído em **16/12/2026**, conferido pela API local na mesma data. Sessão `b1aef27d062d427291b6fd2ef7a0a0db`; processamento `fe9669a6a72e404d92200589a3fc5706`.

**Finalidade:** Explorar pequenos deslocamentos de preço após recuperação da VWAP, com filtro de spread e fluxo.

**Quando utilizar:** A lógica pressupõe quotes e capacidade executável sincronizadas com os candles. Este exemplo de 1h demonstra a regra do simulador; não comprova execução de scalping em alta frequência nem baixa latência.

**Candles:** 66 candles de 1 hora, de **12/01/2026 00:00** a **14/01/2026 17:00 UTC** (horários de abertura). O dataset `scalping-binance-klines.json` tem os mesmos timestamps e valores OHLCV do arquivo deste tutorial. São dados sintéticos importados no formato Binance.

**Fonte auxiliar registrada:** `Demonstração — APIs Binance Spot · BTCUSDT · SPOT_TOP_BOOK_FLOW60S@1`. O array em `parameters.auxiliary_json` é idêntico a [`data/scalping-data-01.json`](data/scalping-data-01.json): 66 observações, uma por abertura, com `bid`, `ask`, `flow` e `capacity_base`. Em todas elas, **ask - bid = 5 USDT**, **flow = 0,2** e **capacity_base = 0,01 BTC**. Esse rótulo de demonstração e esses valores não representam quotes históricas autênticas nem fluxo observado em mercado real.

**Indicadores utilizados:** **VWAP diária UTC** (`vwap`), calculada por `soma(((high + low + close) / 3) * volume_base) / soma(volume_base)` desde o início do dia; **spread** (`spread_bps`) por `(ask / bid - 1) * 10000`; e **fluxo auxiliar** (`flow`). A VWAP inclui o candle da decisão e reinicia em cada dia UTC. Ela aparece desde o primeiro candle; a regra de compra também exige fechamento e VWAP anteriores, podendo ser avaliada a partir do segundo. As séries do gráfico são as exportadas pela API.

### Parâmetros de entrada no candlelab-web

**Estratégia utilizada:** `SCALPING@1`. Exige arquivo auxiliar; OHLCV isolado não basta. Os valores abaixo são os efetivamente usados; o padrão do catálogo para `max_hold` é 3.

| Parâmetro | Valor utilizado | Limites / formato | Significado |
|---|---|---|---|
| `auxiliary_json` | Conteúdo serializado de `scalping-data-01.json` | String JSON; até 8 MiB | Snapshot das 66 observações auxiliares, com cobertura exata do dataset. |
| `stop_pct` | `"3"` | 0.01 a 100 | Perda percentual sobre a entrada, observada no fechamento. |
| `max_spread_bps` | `"10"` | 0 a 1000 | Spread máximo permitido no candle do sinal, em bps. |
| `target_pct` | `"0.5"` | 0.01 a 100 | Alvo percentual sobre o preço efetivo de entrada, observado no fechamento. |
| `max_hold` | `6` | 1 a 10000 | Limite de permanência em candles com posição, contando o candle de entrada. |

**Configuração personalizada:** em **Estratégias → Scalping → Criar configuração personalizada**, use **Fonte de Scalping**, com as mesmas consultas oficial/demonstração, importação JSON e biblioteca de Novo processamento. Os candles da sessão definem a referência quando disponíveis; no cadastro independente, **Carregar fonte** abre diretamente o modal padrão com **Consultar fonte** e **Enviar JSON**, e os candles de referência são escolhidos dentro dele, sem etapa intermediária. O snapshot e o nome da fonte são preservados ao salvar e editar a configuração. São reutilizadas as rotas e variáveis existentes; veja o [fluxo de configuração personalizada](../docs/scalping_mockoon.md#nova-configuração-personalizada).

**Fonte no formulário:** em Novo processamento → `SCALPING@1`, usar **Fonte de Scalping → Carregar fonte → Enviar JSON** e importar [`data/scalping-data-01.json`](data/scalping-data-01.json). A consulta **Demonstração — APIs Binance Spot** usa o servidor de replay REST/WebSocket configurado na API; veja o [guia de configuração](../docs/scalping_mockoon.md). A fonte pode ser reutilizada na biblioteca. Para reproduzir este processamento, usar o snapshot exato e `max_hold=6`; a consulta por si só não garante o mesmo snapshot. Na API, `parameters.auxiliary_json` é uma **string contendo o array serializado**, não um array aninhado. A exportação deste exemplo preserva a string exata usada.

**Sessão:** caixa inicial de **1.000 USDT** e taxa por preenchimento de **0,10%** (`fee_rate="0.001"`). **Políticas registradas:** `AUXILIARY_OPEN_SNAPSHOT@1` e `TUTORIAL_NEXT_OPEN_LIMITS_COLLATERAL@1`; passo de quantidade de **0,000001 BTC** e slippage **zero**. O spread sintético está incorporado aos preços ask/bid de execução.

### Regras e operações registradas

- **Compra:** fechamento anterior menor ou igual à VWAP anterior, fechamento atual acima da VWAP atual, spread atual menor ou igual a 10 bps e fluxo atual estritamente positivo. A decisão usa o fechamento e agenda a compra para a observação auxiliar da abertura seguinte, pelo **ask**. Não há filtro adicional de volume acima de uma média; o volume entra no cálculo da VWAP.
- **Quantidade:** calcula a compra possível pelo caixa, incluindo taxa e arredondamento ao passo, e limita-a à `capacity_base` da observação de execução. Nas três entradas, esse limite fixa a quantidade em **0,01 BTC**, deixando caixa residual.
- **Venda:** gera sinal quando o fechamento atinge `entrada * 1,005` ou a posição completa 6 candles, incluindo o de entrada. A saída usa o **bid** da abertura seguinte. O stop de 3% também é avaliado no fechamento e executa no bid seguinte; não garante o preço do limiar. Capacidade insuficiente para vender o lote inteiro impediria o preenchimento.
- **Virada do dia:** a VWAP reinicia, mas a regra ainda compara o fechamento anterior com a VWAP anterior. O terceiro sinal, em 14/01 às 00h, compara o candle das 23h do dia anterior com a VWAP daquele dia e o candle atual com a nova VWAP.

Os horários dos sinais na tabela identificam a **abertura do candle avaliado**, em UTC; a decisão só existe no fechamento. Indicadores estão arredondados; a exportação preserva a precisão da API.

| Sinal de compra | Confirmação |
|---|---|
| 12/01/2026 02:00 | Fechamento anterior **94.982,02** ≤ VWAP anterior **94.995,64454 USDT**; fechamento atual **95.351,93** > VWAP **95.076,20283 USDT**; spread **0,52621675 bps**, fluxo **0,2**. |
| 12/01/2026 21:00 | Fechamento anterior **95.233,64** ≤ VWAP anterior **95.440,22612 USDT**; fechamento atual **95.503,66** > VWAP **95.444,02573 USDT**; spread **0,52452836 bps**, fluxo **0,2**. |
| 14/01/2026 00:00 | Fechamento anterior **95.699,85** ≤ VWAP anterior **95.924,77876 USDT**; fechamento atual **95.928,13** > nova VWAP **95.918,80 USDT**; spread **0,52160395 bps**, fluxo **0,2**. |

| Operação | Compra executada (ask) | Venda executada (bid) | Quantidade | Taxa de compra / venda (USDT) | Lucro líquido (USDT) |
|---|---|---|---:|---:|---:|
| 1 | 12/01 03:00 · **95.212,48 USDT** | 12/01 09:00 · **95.593,13 USDT** | 0,01 BTC | 0,9521248 / 0,9559313 | +1,8984439 |
| 2 | 12/01 22:00 · **95.578,26 USDT** | 13/01 04:00 · **96.093,54 USDT** | 0,01 BTC | 0,9557826 / 0,9609354 | +3,2360820 |
| 3 | 14/01 01:00 · **95.927,32 USDT** | 14/01 07:00 · **96.565,69 USDT** | 0,01 BTC | 0,9592732 / 0,9656569 | +4,4587699 |

| Sinal de venda | Fechamento e alvo | Condição satisfeita |
|---|---|---|
| 12/01 08:00 | Fechamento **95.580,32 USDT** < alvo **95.688,5424 USDT** | Limite de 6 candles; alvo ainda não atingido. |
| 13/01 03:00 | Fechamento **96.037,66 USDT** < alvo **96.056,1513 USDT** | Limite de 6 candles; alvo ainda não atingido. |
| 14/01 06:00 | Fechamento **96.487,93 USDT** ≥ alvo **96.406,9566 USDT** | Alvo e limite de 6 candles satisfeitos simultaneamente. |

Os três sinais de saída registram `SCALPING_SELL`; nenhum registra `STOP_CLOSE`. Os preços efetivos são os das quotes auxiliares seguintes, podendo diferir da abertura OHLCV, do fechamento do sinal e do alvo. Não são vendas garantidas a 0,5% de ganho.

### Gráfico de candles, indicadores e execuções

![Backtest sintético BTC/USDT de 66 candles de 1h com VWAP diária UTC, spread em bps, fluxo auxiliar, volume, patrimônio e três operações executadas no ask/bid das observações seguintes.](images/scalping.png)

Os triângulos **COMPRA** e **VENDA**, numerados por operação, marcam os preenchimentos nos preços ask/bid registrados. As linhas verticais pontilhadas identificam os candles dos sinais. A VWAP é desenhada por dia, respeitando o reinício UTC. Os painéis de spread, fluxo, volume e patrimônio usam as séries da API; os limites de 10 bps e fluxo zero são referências da regra.

### Resultado do processamento

| Métrica | Resultado |
|---|---:|
| Compras / vendas / operações encerradas | 3 / 3 / 3 |
| Caixa e patrimônio iniciais | 1.000 USDT |
| Caixa e patrimônio finais | 1.009,5932958 USDT |
| Lucro realizado líquido | +9,5932958 USDT |
| Retorno líquido sobre o patrimônio inicial | **+0,95932958%** |
| Taxas totais | 5,7497042 USDT |
| Posição final / lucro não realizado | 0 BTC / 0 USDT |
| Operações vencedoras | 100% (apenas 3 operações) |
| Drawdown máximo do patrimônio | 0,32292037% |

O caixa residual após cada compra é **46,9230752**, **45,1600613** e **44,9020527 USDT**, respectivamente. Cada operação reutiliza o caixa disponível após a anterior, sem novo aporte. O retorno total é `(patrimonio_final / 1000 - 1) * 100`, considerando as três operações, preços ask/bid, taxas e capacidade. O patrimônio durante a posição usa a avaliação pelo fechamento OHLCV; não representa uma liquidação imediata pelo bid. A fórmula ilustrativa de uma única compra/venda das convenções gerais não substitui esse cálculo.

**Riscos e limitações:** Candles e observações auxiliares continuam sintéticos. Três operações vencedoras não comprovam desempenho futuro. Fluxo constante, capacidade fixa e quotes de demonstração não modelam profundidade, latência, fila ou liquidez histórica. O spread sintético está incluído; slippage é zero e não há simulação de impostos ou impacto de mercado. Candles de 1h não demonstram execução de scalping em baixa latência.

**Dados para leitura por IA:** [OHLCV e execuções](data/scalping.json) · [Candles no formato Binance](data/scalping-binance-klines.json) · [Auxiliar exato](data/scalping-data-01.json) · [Sinais e metadados](data/scalping-metadados.json) · [Exportação do processamento](data/scalping-processamento.json). A exportação preserva sessão, dataset, parâmetros, snapshot auxiliar serializado, políticas, resumo, candles, indicadores, eventos e patrimônio da API, sem depender da disponibilidade do link local. Para gerar novamente o PNG a partir dela, executar `python3 tutorial_estrategias_cripto_candles/gerar_grafico_scalping.py` com Matplotlib instalado.

---

## 08 — Arbitragem

**Categoria:** Individual  
**Par:** BTC/USDT · **Intervalo:** 1h · **Natureza:** backtest sobre candles e quotes de demonstração sintéticos

**Referência:** [processamento no candlelab-web](http://localhost:5173/#/sessions/85f47d97757740cda659ed4247432fab?run=8fcc8e703366409896e02bae9cc1a247), concluído em **16/12/2026**, conferido pela API local na mesma data. Sessão `85f47d97757740cda659ed4247432fab`; processamento `8fcc8e703366409896e02bae9cc1a247`.

**Finalidade:** Comprar BTC/USDT em um mercado e vender no outro, capturando uma diferença de quotes que permaneça positiva após custos.

**Quando utilizar:** Oportunidade executável entre mercados, com saldos previamente disponíveis e capacidade nas duas pernas. Neste exemplo, a atomicidade é uma hipótese do simulador.

**Candles:** 66 candles de 1 hora, de **12/01/2026 00:00** a **14/01/2026 17:00 UTC** (horários de abertura). O dataset `arbitragem-binance-klines.json` tem os mesmos timestamps e valores OHLCV do arquivo deste tutorial. São dados sintéticos importados no formato Binance. O OHLCV fornece o contexto e os timestamps; os preços de execução vêm das quotes auxiliares dos dois mercados.

**Fonte auxiliar registrada:** `Demonstração — Arbitragem A/B · BTCUSDT`. O array de `parameters.auxiliary_json` é idêntico a [`data/arbitragem-data-03.json`](data/arbitragem-data-03.json): 66 observações com `bid`, `ask`, `bid_b`, `ask_b` e `capacity_base`, uma por abertura. A capacidade é **0,01 BTC** em toda a série. A oportunidade A→B existe nas observações de **13/01 às 01h e 02h**; as demais não têm margem bruta positiva. Não são quotes históricas autênticas de exchanges.

**Indicador exportado:** **`edge_bps`**, a maior margem **bruta** entre as duas direções: `max(bid_b / ask - 1, bid / ask_b - 1) * 10000`. Esse indicador não desconta taxas nem transferência. Há um valor desde o primeiro candle; o sinal não exige aquecimento de indicadores OHLCV.

### Parâmetros de entrada no candlelab-web

**Estratégia utilizada:** `ARBITRAGE@1`. Exige arquivo auxiliar; não possui `stop_pct`. Os valores abaixo são os efetivamente usados e coincidem com os padrões dos parâmetros escalares do catálogo.

| Parâmetro | Valor utilizado | Limites / formato | Significado |
|---|---|---|---|
| `auxiliary_json` | Conteúdo serializado de `arbitragem-data-03.json` | String JSON; até 8 MiB | Snapshot das 66 observações com quotes dos dois mercados e capacidade. |
| `min_edge_bps` | `"1"` | 0 a 1000 | Mínimo estrito de margem líquida, em bps sobre o ask de compra, revalidado antes da execução; também participa do filtro bruto do sinal. |
| `transfer_rate` | `"0"` | 0 a 0.5 | Custo adicional como fração do valor comprado; não executa transferências reais. |

**Configuração personalizada:** em **Estratégias → Arbitragem → Criar configuração personalizada**, use **Fonte de Arbitragem**, com o mesmo modal **Carregar Arbitragem** e as mesmas opções oficial, demonstração, JSON e biblioteca de Novo processamento. O replay preenche automaticamente símbolo, intervalo e período sem sessão; os candles de referência são escolhidos dentro do modal quando necessário. A fonte e o nome são preservados ao salvar e editar. Veja o [fluxo de configuração personalizada](../docs/arbitragem_mockoon.md#nova-configuração-personalizada).

**Fonte no formulário:** em Novo processamento → `ARBITRAGE@1` → **Fonte de BTCUSDT → Carregar fonte**, usar **Enviar JSON** para importar [`data/arbitragem-data-03.json`](data/arbitragem-data-03.json), ou a consulta **Demonstração — Mockoon Arbitragem 08** com o replay configurado. Veja o [guia de configuração e resultados](../docs/arbitragem_mockoon.md). Os arquivos `01` e `02` mantêm oportunidade em toda a série e não reproduzem este processamento. A opção **Binance + OKX oficiais · Spot** coleta quotes reais, exige cobertura prévia e não recupera livros históricos; ela não substitui o snapshot de demonstração usado aqui. A fonte fica na biblioteca para reutilização. Na API, `parameters.auxiliary_json` é uma **string contendo o array serializado**, não um array aninhado; a exportação preserva a string exata usada.

**Sessão:** caixa inicial de **1.000 USDT** e taxa por preenchimento de **0,10%** (`fee_rate="0.001"`) em cada perna. **Políticas registradas:** `AUXILIARY_OPEN_SNAPSHOT@1` e `TUTORIAL_NEXT_OPEN_LIMITS_COLLATERAL@1`; passo de quantidade de **0,000001 BTC** e slippage **zero**. Transferência adicional: **zero**.

### Regras e operação registrada

- **Sinal:** no fechamento, avalia as quotes da observação daquele candle. Compara as margens brutas A→B e B→A, escolhe a maior e exige que ela supere `min_edge_bps / 10000 + transfer_rate`. O motivo registrado é `ARBITRAGE_BUY`; esse filtro inicial ainda não desconta as duas taxas.
- **Revalidação:** na abertura seguinte, mantém a direção escolhida e recalcula `net = bid_venda * (1 - fee_rate) - ask_compra * (1 + fee_rate + transfer_rate)`. Só executa se `net / ask_compra * 10000 > min_edge_bps`. Caso contrário, registra `NET_EDGE_DISAPPEARED` e não executa nenhuma perna.
- **Quantidade:** usa o menor valor entre a quantidade comprável pelo caixa, incluindo taxa e custo adicional, e `capacity_base`, arredondado ao passo. Nesta operação, a capacidade limita a compra a **0,01 BTC**.
- **Execução:** compra no **ask A** e vende a mesma quantidade no **bid B**, na mesma abertura. As duas pernas compartilham o sinal de origem e são tratadas como atômicas; não há posição carregada entre candles nem sinal separado de venda.

As quotes relevantes são de **13/01/2026, UTC**:

| Observação (abertura) | Bid A | Ask A | Bid B | Ask B | `edge_bps` bruto | Margem líquida A→B, sobre ask A |
|---|---:|---:|---:|---:|---:|---:|
| 01:00 | 94.909,25 | 94.914,25 | 95.244,25 | 95.249,25 | 34,76822500 bps | 14,73345678 bps |
| 02:00 | 94.909,25 | 94.914,25 | 95.244,25 | 95.249,25 | 34,76822500 bps | 14,73345678 bps |
| 03:00 | 95.096,10 | 95.101,10 | 95.096,10 | 95.101,10 | -0,52575627 bps | -20,52523052 bps |

Preços em USDT. A margem líquida da tabela é **derivada das quotes, taxas e parâmetros**, não é a série `edge_bps` exportada. Os valores estão arredondados; a exportação preserva a precisão da API.

| Etapa | Candle / instante UTC | Registro |
|---|---|---|
| Primeiro sinal | Candle de 13/01 01:00, decisão no fechamento | `ARBITRAGE_BUY`, direção A→B; agenda avaliação na abertura seguinte. |
| Compra executada | 13/01 02:00 | **0,01 BTC** a **94.914,25 USDT**, no ask A; bruto **949,1425 USDT** e taxa **0,9491425 USDT**. |
| Venda executada | 13/01 02:00, mesmo instante | **0,01 BTC** a **95.244,25 USDT**, no bid B; bruto **952,4425 USDT** e taxa **0,9524425 USDT**. |
| Segundo sinal | Candle de 13/01 02:00, decisão no fechamento | Novo `ARBITRAGE_BUY` porque as quotes dessa observação ainda mostram a oportunidade. |
| Segundo sinal descartado | 13/01 03:00 | `NET_EDGE_DISAPPEARED`: a margem líquida da abertura seguinte é negativa. Nenhuma nova compra ou venda. |

A exportação contém **2 sinais de compra, 2 preenchimentos e 1 registro sem execução**. Os dois preenchimentos pertencem ao primeiro sinal e formam **uma única operação encerrada**. O segundo sinal não representa uma segunda operação concluída.

### Gráfico de candles, quotes, margem e execução

![Backtest sintético BTC/USDT de 66 candles de 1h, quotes ask A e bid B, margem bruta em bps, margem líquida derivada, volume e patrimônio; compra e venda simultâneas em 13/01/2026 às 02h UTC.](images/arbitragem.png)

Os triângulos **COMPRA A** e **VENDA B** ocupam o **mesmo timestamp**, nos respectivos preços de execução. Não há intervalo de exposição entre esses marcadores. A linha pontilhada identifica o candle do primeiro sinal; o descarte do segundo sinal é indicado às 03h. Candles, `edge_bps`, volume e patrimônio vêm da API; as quotes vêm do snapshot auxiliar e a curva de margem líquida A→B é calculada a partir dele com os custos registrados.

### Resultado do processamento

| Métrica | Resultado |
|---|---:|
| Compras / vendas / operações encerradas | 1 / 1 / 1 |
| Caixa e patrimônio iniciais | 1.000 USDT |
| Caixa e patrimônio finais | 1.001,398415 USDT |
| Lucro bruto das duas pernas | +3,30 USDT |
| Taxas totais | 1,901585 USDT |
| Lucro realizado líquido | +1,398415 USDT |
| Retorno líquido sobre o patrimônio inicial | **+0,1398415%** |
| Posição final / lucro não realizado | 0 BTC / 0 USDT |
| Operações vencedoras | 100% (apenas 1 operação) |
| Drawdown máximo do patrimônio registrado | 0% |

O desembolso de compra, incluindo taxa, é **950,0916425 USDT**, deixando caixa intermediário de **49,9083575 USDT** antes do crédito da venda na mesma operação atômica. O crédito líquido da venda é **951,4900575 USDT**. Assim, `3,30 - 1,901585 = 1,398415 USDT` de lucro, e o retorno sobre a carteira é `(1001,398415 / 1000 - 1) * 100 = 0,1398415%`.

O retorno sobre o valor efetivamente aplicado, incluindo a taxa de compra, é aproximadamente **0,14718738%**. Esse era o denominador da ilustração anterior, arredondada para +0,15%; não é o retorno sobre os 1.000 USDT da sessão. O resumo deste exemplo usa o patrimônio inicial, a quantidade limitada pela capacidade e o caixa não aplicado.

**Riscos e limitações:** Candles e quotes continuam sintéticos. A atomicidade e as contas pré-financiadas eliminam riscos que existem na execução real, como preenchimento de apenas uma perna, latência e mudança de liquidez. `transfer_rate=0` não demonstra transferência gratuita ou imediata entre exchanges. Uma operação vencedora e drawdown registrado de 0% não comprovam ausência de risco ou desempenho futuro. O simulador não envia ordens reais nem incorpora impostos ou impacto de mercado.

**Dados para leitura por IA:** [OHLCV e execuções](data/arbitragem.json) · [Candles no formato Binance](data/arbitragem-binance-klines.json) · [Auxiliar exato](data/arbitragem-data-03.json) · [Sinais e metadados](data/arbitragem-metadados.json) · [Exportação do processamento](data/arbitragem-processamento.json). A exportação preserva sessão, dataset, parâmetros, snapshot auxiliar serializado, políticas, resumo, candles, indicador, eventos e patrimônio da API, sem depender da disponibilidade do link local. Para gerar novamente o PNG a partir dela, executar `python3 tutorial_estrategias_cripto_candles/gerar_grafico_arbitragem.py` com Matplotlib instalado.

---

## 09 — DCA — compras periódicas

**Categoria:** Individual  
**Par:** BTC/USDT · **Intervalo:** 1h · **Natureza:** backtest sobre candles sintéticos, com posição final aberta

**Referência:** [processamento no candlelab-web](http://localhost:5173/#/sessions/e4c7f50b923c4cf7834b4effd8bb7c97?run=5209fcdd9f59419cbb002e306cd34145), concluído em **16/12/2026**, conferido pela API local em **17/12/2026**. Sessão `e4c7f50b923c4cf7834b4effd8bb7c97`; processamento `5209fcdd9f59419cbb002e306cd34145`.

**Finalidade:** Comprar parcelas em momentos predefinidos, sem tentar prever fundos.

**Quando utilizar:** Acumulação periódica, considerando que a posição pode continuar exposta à queda após a última compra. Este exemplo reparte o caixa inicial; não simula novos aportes externos.

**Candles:** 66 candles de 1 hora, de **12/01/2026 00:00** a **14/01/2026 17:00 UTC** (horários de abertura). O dataset `dca-binance-klines.json` tem os mesmos timestamps e valores OHLCV do arquivo deste tutorial. São dados sintéticos importados no formato Binance.

**Indicadores e métricas:** a API retorna **`series_metadata={}`** e **`values={}` nos 66 pontos de indicadores**. A estratégia não depende de indicador técnico nem de aquecimento: decide pela contagem dos candles. O **preço médio ponderado** mostrado no gráfico é **derivado das compras**: `soma(valor_bruto_comprado) / soma(quantidade_btc)`, sem taxas. O custo médio com taxas é calculado separadamente. Essas médias não são séries exportadas pelo motor.

### Parâmetros de entrada no candlelab-web

**Estratégia utilizada:** `DCA@1`. Não exige arquivo auxiliar. Os valores abaixo são os efetivamente usados e coincidem com os padrões do catálogo.

| Parâmetro | Valor utilizado | Limites / formato | Significado |
|---|---|---|---|
| `every_candles` | `24` | 1 a 10000 | Intervalo entre decisões agendadas, em candles; em 1h corresponde a 24 horas. |
| `start_index` | `1` | 1 a 10000 | Contagem inicial a partir de 1: decide no primeiro fechamento e tenta comprar na segunda abertura. |

**Sessão:** caixa inicial de **1.000 USDT** e taxa por preenchimento de **0,10%** (`fee_rate="0.001"`). **Execução registrada:** `TUTORIAL_NEXT_OPEN_LIMITS_COLLATERAL@1`, passo de quantidade de **0,000001 BTC** e slippage **zero**.

```json
{
  "strategy_id": "DCA@1",
  "parameters": {
    "every_candles": 24,
    "start_index": 1
  }
}
```

### Agendamento, orçamento e compras registradas

- **Agendamento:** gera sinal de compra enquanto houver menos de três compras executadas, a contagem for maior ou igual a `start_index` e `(contagem - start_index) % every_candles == 0`. Neste processamento, os sinais ocorrem nas contagens **1, 25 e 49**, nos fechamentos dos candles de abertura às 00h. As compras executam nas aberturas seguintes, às **01h UTC**.
- **Orçamento:** cada ordem dispõe de `min(caixa_disponivel, caixa_inicial / 3)`. A parcela de aproximadamente **333,333333 USDT** inclui a taxa de compra; o passo de quantidade deixa pequenos saldos não aplicados. Os orçamentos são iguais, mas os desembolsos efetivos e as quantidades de BTC diferem.
- **Limite de parcelas:** são **três compras executadas**, limite fixo desta estratégia; não há campo editável de quantidade de parcelas. As compras seguintes somam BTC à posição existente. O caixa vem integralmente dos 1.000 USDT iniciais.
- **Saída:** a estratégia não gera venda, não possui `stop_pct` e não força liquidação no fim do dataset. Não houve sinal de venda nem preenchimento de venda; as três compras permanecem na posição final.

Os horários dos sinais identificam a **abertura do candle avaliado**; a decisão só existe no fechamento. As compras abaixo executam na abertura seguinte, em UTC.

| Compra | Candle do sinal | Execução | Preço (USDT/BTC) | Quantidade (BTC) | Bruto (USDT) | Taxa (USDT) | Desembolso com taxa (USDT) |
|---|---|---|---:|---:|---:|---:|---:|
| 1 | 12/01/2026 00:00 | 12/01/2026 01:00 | **96.447,01** | **0,003452** | 332,93507852 | 0,33293507852 | 333,26801359852 |
| 2 | 13/01/2026 00:00 | 13/01/2026 01:00 | **94.323,03** | **0,003530** | 332,9602959 | 0,3329602959 | 333,2932561959 |
| 3 | 14/01/2026 00:00 | 14/01/2026 01:00 | **95.574,91** | **0,003484** | 332,98298644 | 0,33298298644 | 333,31596942644 |

| Após a compra | BTC acumulado | Caixa residual (USDT) | Preço médio sem taxas (USDT/BTC) | Custo médio com taxas (USDT/BTC) |
|---|---:|---:|---:|---:|
| 1 | 0,003452 | 666,73198640148 | 96.447,01 | 96.543,45701 |
| 2 | 0,006982 | 333,43873020558 | 95.373,15589 | 95.468,52905 |
| 3 | 0,010466 | 0,12276077914 | **95.440,31730** | **95.535,75762** |

As médias da tabela estão arredondadas. O preço médio não é a média aritmética dos três preços: pondera cada execução pela quantidade efetivamente comprada. A segunda compra reduz a média e a terceira a aumenta em relação à segunda; comprar periodicamente não garante redução contínua do custo médio.

### Gráfico de candles, compras e posição acumulada

![Backtest sintético BTC/USDT de 66 candles de 1h com três compras diárias às 01h UTC, preço médio ponderado derivado, quantidade acumulada, volume e patrimônio; posição final aberta, sem venda.](images/dca.png)

Os triângulos **COMPRA 1–3** marcam os preços efetivos de abertura; as linhas verticais pontilhadas identificam os candles dos sinais. A curva de preço médio sem taxas e o painel de BTC acumulado são derivados dos preenchimentos, com mudança a partir de cada compra. Candles, volume e patrimônio vêm da API. O último fechamento é identificado como **POSIÇÃO ABERTA**, sem marcador de venda.

### Resultado do processamento

| Métrica | Resultado |
|---|---:|
| Compras / vendas / operações encerradas | 3 / 0 / 0 |
| Caixa e patrimônio iniciais | 1.000 USDT |
| Total bruto comprado | 998,87836086 USDT |
| Taxas totais (somente compras) | 0,99887836086 USDT |
| Total desembolsado, com taxas | 999,87723922086 USDT |
| Caixa final | 0,12276077914 USDT |
| Posição final | 0,010466 BTC |
| Último fechamento, candle de 14/01/2026 17:00 UTC | 98.511,36 USDT/BTC |
| Valor da posição no último fechamento | 1.031,01989376 USDT |
| Patrimônio final: caixa + posição | 1.031,14265453914 USDT |
| Lucro realizado | 0 USDT |
| Lucro não realizado registrado | +31,14265453914 USDT |
| Retorno patrimonial, após taxas de compra | **+3,114265453914%** |
| Taxa de acerto | Não aplicável (`win_rate_pct=null`; nenhuma operação encerrada) |
| Drawdown máximo do patrimônio | 1,18706180% |

O patrimônio final é `0,12276077914 + 0,010466 * 98511,36 = 1031,14265453914 USDT`. O retorno é `(patrimonio_final / 1000 - 1) * 100`. O lucro não realizado registrado equivale ao valor final da posição menos o custo das compras com taxas. Esse resultado considera o caixa residual e as taxas de compra, mas **não desconta uma venda futura**, pois não houve saída. A fórmula ilustrativa de compra/venda das convenções gerais não se aplica à posição aberta.

**Riscos e limitações:** Os candles continuam sintéticos. A posição final permanece exposta e o ganho avaliado no último fechamento pode desaparecer antes de uma venda efetiva. DCA não elimina o risco de queda e esta implementação não inclui stop nem novos aportes. Três compras em um período curto não comprovam desempenho de acumulação de longo prazo. A simulação usa slippage zero e não incorpora spread real, impostos ou impacto de mercado.

**Dados para leitura por IA:** [OHLCV e compras](data/dca.json) · [Candles no formato Binance](data/dca-binance-klines.json) · [Sinais e metadados](data/dca-metadados.json) · [Exportação do processamento](data/dca-processamento.json). A exportação preserva sessão, dataset, parâmetros, políticas, resumo, candles, pontos de indicadores vazios, eventos e patrimônio da API, sem depender da disponibilidade do link local. As médias derivadas e suas fórmulas estão nos JSONs de apoio. Para gerar novamente o PNG a partir da exportação, executar `python3 tutorial_estrategias_cripto_candles/gerar_grafico_dca.py` com Matplotlib instalado.

---

## 10 — Market Making

**Categoria:** Individual  
**Par:** BTC/USDT · **Intervalo:** 1h · **Natureza:** backtest sobre candles, quotes e confirmações maker sintéticos

**Referência:** [processamento no candlelab-web](http://localhost:5173/#/sessions/a4d8bf2df5134f0b86751276b301c013?run=cee28b6590384c65b66651750f2db394), concluído em **17/12/2026**, conferido pela API local na mesma data. Sessão `a4d8bf2df5134f0b86751276b301c013`; processamento `cee28b6590384c65b66651750f2db394`.

**Finalidade:** Cotar compra passiva no bid e, após adquirir inventário, venda passiva no ask.

**Quando utilizar:** A lógica pressupõe quotes sincronizadas e uma fonte capaz de confirmar o preenchimento da ordem passiva. Neste exemplo, essas confirmações são sintéticas; candles e quotes públicos isolados não comprovam execução maker.

**Candles:** 66 candles de 1 hora, de **12/01/2026 00:00** a **14/01/2026 17:00 UTC** (horários de abertura). O dataset `market-making-binance-klines.json` tem os mesmos timestamps e valores OHLCV do arquivo deste tutorial. São dados sintéticos importados no formato Binance.

**Fonte auxiliar registrada:** `Demonstração — Mockoon Market Making 10`. O array de `parameters.auxiliary_json` é idêntico a [`data/market-making-data-02.json`](data/market-making-data-02.json): 66 observações com `bid`, `ask`, `capacity_base`, `maker_buy_filled` e `maker_sell_filled`, uma por abertura. A capacidade é **0,02 BTC** e **ask - bid = 5 USDT** em toda a série. Apenas duas flags são verdadeiras: compra em **13/01 às 00h** e venda em **13/01 às 17h**; todas as demais são falsas. São dados de demonstração, sem comprovação de execução em mercado real.

**Indicadores exportados:** **`bid` e `ask`**, em USDT/BTC, copiados das observações auxiliares. Há valores desde o primeiro candle e não há aquecimento de indicador técnico. O **spread de 5 USDT** desenhado no gráfico é derivado de `ask - bid`; as confirmações maker vêm do auxiliar e não são séries de indicadores exportadas pelo motor.

### Parâmetros de entrada no candlelab-web

**Estratégia utilizada:** `MARKET_MAKING@1`. Exige arquivo auxiliar; OHLCV isolado não basta. O valor de `stop_pct` coincide com o padrão do catálogo.

| Parâmetro | Valor utilizado | Limites / formato | Significado |
|---|---|---|---|
| `auxiliary_json` | Conteúdo serializado de `market-making-data-02.json` | String JSON; até 8 MiB | Snapshot das 66 quotes, capacidades e confirmações passivas. |
| `stop_pct` | `"3"` | 0.01 a 100 | Perda percentual em relação à entrada, observada no fechamento. |

**Configuração personalizada:** em **Estratégias → Market Making → Criar configuração personalizada**, use **Fonte de Market Making** e o mesmo modal **Carregar Market Making** de Novo processamento, com demonstração HTTP/WebSocket, JSON e biblioteca. O replay preenche símbolo, intervalo e período automaticamente sem sessão. A opção oficial conserva os requisitos e a consulta desativada até existir integração autenticada à conta. O snapshot e o nome da fonte são preservados ao salvar e editar; veja o [fluxo de configuração personalizada](../docs/market_making_mockoon.md#nova-configuração-personalizada).

**Fonte no formulário:** em Novo processamento → `MARKET_MAKING@1` → **Fonte de Market Making → Fonte de BTCUSDT → Carregar fonte → Consultar fonte → Demonstração — Mockoon Market Making 10**. Configure `CANDLELAB_MARKET_MAKING_MOCK_REST_URL` e `CANDLELAB_MARKET_MAKING_MOCK_WS_URL` conforme o [guia do Mockoon](../docs/market_making_mockoon.md). A alternativa **Enviar JSON** importa [`data/market-making-data-02.json`](data/market-making-data-02.json), declarando sua origem sintética. O arquivo `01` mantém todas as flags falsas e não reproduz esta operação.

O replay disponibiliza `GET /api/v3/myTrades`, quotes por abertura e eventos `executionReport` sintéticos. O formulário valida as execuções entre os transportes e salva o snapshot na biblioteca. A reprodução deste processamento requer o snapshot exato usado; ele é enviado em `parameters.auxiliary_json` como **string contendo o array serializado**, preservada na exportação.

**Sessão:** caixa inicial de **1.000 USDT** e taxa por preenchimento de **0,10%** (`fee_rate="0.001"`). **Políticas registradas:** `AUXILIARY_OPEN_SNAPSHOT@1` e `TUTORIAL_NEXT_OPEN_LIMITS_COLLATERAL@1`; passo de quantidade de **0,000001 BTC** e slippage **zero**. A taxa é cobrada também nas execuções maker desta simulação; não há desconto ou rebate maker configurado.

### Regras e operação registrada

- **Cotação de compra:** sem posição, gera no fechamento uma ordem passiva no `bid` da observação daquele candle. A observação da abertura seguinte precisa ter `maker_buy_filled=true` para confirmar o preenchimento, pelo **bid anterior** que originou a ordem.
- **Cotação de venda:** com posição, gera no fechamento uma ordem passiva no `ask` daquele candle. A abertura seguinte precisa ter `maker_sell_filled=true`; a execução usa o **ask anterior**, não o ask atualizado do candle de confirmação.
- **Capacidade e inventário:** mantém um único lote e emite uma ordem por candle, alternando compra e venda conforme a posição. A quantidade comprável usa caixa, taxa e passo, limitada à capacidade da observação de execução. Neste caso, **0,010652 BTC** fica abaixo da capacidade de **0,02 BTC**; o limite não reduz a compra. Capacidade insuficiente para vender o lote inteiro impediria a execução.
- **Ausência de confirmação:** flag falsa gera `PASSIVE_ORDER_NOT_FILLED`; um toque de preço no OHLC não substitui a confirmação. A estratégia pode emitir outra cotação no fechamento seguinte. O último sinal sem candle futuro gera `NO_FUTURE_OPEN`.
- **Stop:** um fechamento com perda de 3% em relação à entrada troca a saída passiva por venda no **bid da abertura seguinte**, sujeita à capacidade. Nesta entrada, o limiar seria **90.971,5373 USDT**; não foi acionado. O stop não garante preenchimento no limiar.

Os horários dos sinais identificam a **abertura do candle avaliado**, em UTC; a ordem só é gerada no fechamento. As flags pertencem à observação da abertura seguinte e confirmam a ordem anterior.

| Etapa | Candle / abertura UTC | Registro |
|---|---|---|
| Tentativas iniciais de compra | Sinais de 12/01 00h a 22h; avaliação nas aberturas de 01h a 23h | **23** confirmações de compra falsas: `PASSIVE_ORDER_NOT_FILLED`. |
| Sinal de compra executado | Candle de 12/01 23:00 | `MARKET_MAKING_BUY`, ordem no bid de **93.785,09 USDT**. |
| Compra executada | 13/01 00:00 | `maker_buy_filled=true`; compra **0,010652 BTC** a **93.785,09 USDT**; bruto **998,99877868 USDT** e taxa **0,99899877868 USDT**. O bid atualizado da confirmação é **93.930,69 USDT**, distinto do preço da ordem. |
| Tentativas de venda | Sinais de 13/01 00h a 15h; avaliação nas aberturas de 01h a 16h | **16** confirmações de venda falsas: `PASSIVE_ORDER_NOT_FILLED`; a posição continua aberta. |
| Sinal de venda executado | Candle de 13/01 16:00 | `MARKET_MAKING_SELL`, ordem no ask de **97.107,54 USDT**. |
| Venda executada | 13/01 17:00 | `maker_sell_filled=true`; vende **0,010652 BTC** a **97.107,54 USDT**; bruto **1.034,38951608 USDT** e taxa **1,03438951608 USDT**. O ask atualizado da confirmação é **96.889,64 USDT**. |
| Tentativas posteriores de compra | Sinais de 13/01 17h a 14/01 16h; avaliação até 14/01 17h | **24** confirmações de compra falsas; nenhuma nova posição é aberta. |
| Último sinal | Candle de 14/01 17:00 | `NO_FUTURE_OPEN`: não há abertura seguinte para confirmar a ordem. |

A exportação contém **66 sinais** (49 de compra e 17 de venda), **2 preenchimentos**, **63 registros `PASSIVE_ORDER_NOT_FILLED`** (47 compras e 16 vendas) e **1 `NO_FUTURE_OPEN`**. Sinais e flags falsas não são operações concluídas. A compra e a venda pertencem a uma única operação encerrada, com exposição de inventário entre as execuções.

### Gráfico de candles, quotes, confirmações e execuções

![Backtest sintético BTC/USDT de 66 candles de 1h com bid e ask auxiliares, spread derivado, duas confirmações maker, compra em 13/01/2026 às 00h e venda às 17h UTC, volume e patrimônio.](images/market-making.png)

Os triângulos **COMPRA** e **VENDA** marcam os preenchimentos nos **preços cotados no candle anterior**. As linhas verticais pontilhadas identificam apenas os dois sinais que originaram os preenchimentos; os demais estão na exportação. Bid, ask, volume e patrimônio vêm da API; o spread é derivado das quotes. O painel de confirmações mostra as duas flags verdadeiras do auxiliar, nas respectivas aberturas de execução.

### Resultado do processamento

| Métrica | Resultado |
|---|---:|
| Compras / vendas / operações encerradas | 1 / 1 / 1 |
| Caixa e patrimônio iniciais | 1.000 USDT |
| Caixa e patrimônio finais | 1.033,35734910524 USDT |
| Quantidade comprada e vendida | 0,010652 BTC |
| Lucro bruto da operação | +35,39073740 USDT |
| Taxas totais | 2,03338829476 USDT |
| Lucro realizado líquido | +33,35734910524 USDT |
| Retorno líquido sobre o patrimônio inicial | **+3,335734910524%** |
| Posição final / lucro não realizado | 0 BTC / 0 USDT |
| Operações vencedoras | 100% (apenas 1 operação) |
| Drawdown máximo do patrimônio | 0,22080758% |

A compra desembolsa **999,99777745868 USDT** incluindo taxa, deixando caixa residual de **0,00222254132 USDT**. A venda credita **1.033,35512656392 USDT** após taxa. O retorno é `(1033,35734910524 / 1000 - 1) * 100`. A quantidade arredondada e o caixa residual fazem parte do resultado; a fórmula ilustrativa de preços das convenções gerais não reproduz exatamente esse resumo.

O ganho de **3.322,45 USDT/BTC** entre compra e venda inclui a variação das quotes durante a posição. O spread de cada observação é apenas **5 USDT**; o resultado não demonstra captura desse spread isoladamente. O patrimônio durante a posição é avaliado pelo fechamento OHLCV, e não por uma liquidação imediata no bid.

**Riscos e limitações:** Candles, quotes e confirmações maker continuam sintéticos. Uma operação vencedora não comprova desempenho futuro. Flags externas confirmam o cenário do replay; não há simulação de fila real ou preenchimentos parciais. A exposição entre compra e venda traz risco de inventário e seleção adversa. O processamento usa slippage zero e não incorpora impostos ou impacto de mercado; dados públicos de bid/ask não comprovam execução de ordens da conta.

**Dados para leitura por IA:** [OHLCV e execuções](data/market-making.json) · [Candles no formato Binance](data/market-making-binance-klines.json) · [Auxiliar exato](data/market-making-data-02.json) · [Sinais e metadados](data/market-making-metadados.json) · [Exportação do processamento](data/market-making-processamento.json). A exportação preserva sessão, dataset, parâmetros, snapshot auxiliar serializado, políticas, resumo, candles, indicadores, todos os eventos e patrimônio da API. Para gerar novamente o PNG offline, executar `python3 tutorial_estrategias_cripto_candles/gerar_grafico_market_making.py` com Matplotlib instalado.

---

## 11 — Pairs Trading

**Categoria:** Individual  
**Ativos:** BTC/USDT comprado e ETH/USDT vendido · **Intervalo:** 1h · **Natureza:** backtest sintético de duas pernas, com um par final aberto

**Referência:** [processamento no candlelab-web](http://localhost:5173/#/sessions/d1d8fb766efc48caa59ead523127b57b?run=db0d25d5fddf460db72ce510f4c2a2f5), concluído em **17/12/2026**, conferido pela API local na mesma data. Sessão `d1d8fb766efc48caa59ead523127b57b`; processamento `db0d25d5fddf460db72ce510f4c2a2f5`.

**Finalidade:** Negociar a convergência da razão BTC/ETH por meio de BTC comprado e ETH vendido, contabilizando ambas as pernas, taxas e empréstimo.

**Quando utilizar:** Relação relativa cuja estabilidade tenha sido avaliada; o z-score sozinho não comprova uma relação estável nem garante convergência.

**Candles BTC:** 66 candles de 1 hora, de **12/01/2026 00:00** a **14/01/2026 17:00 UTC** (horários de abertura). O dataset `pairs-trading-binance-klines.json` tem os mesmos timestamps e valores OHLCV do arquivo deste tutorial. São dados sintéticos importados no formato Binance.

**Fonte ETH registrada:** `Demonstração — Mockoon Pairs Trading 11`. O array de `parameters.auxiliary_json` é idêntico a [`data/pairs-trading-data-01.json`](data/pairs-trading-data-01.json): 66 observações sincronizadas, com `eth_price` como **abertura ETH** e `eth_close` como **fechamento ETH**. O fechamento só é usado ao encerrar o candle. Esses dados também são sintéticos.

**Indicadores exportados:** `zscore`, **z-score populacional de 20 razões entre fechamentos BTC/ETH**; `eth_price`, que **na série de indicadores representa o fechamento ETH**, apesar do mesmo nome usado para a abertura no auxiliar; `btc_position`, quantidade comprada de BTC; e `eth_short_position`, **magnitude positiva da quantidade vendida de ETH**. A exposição de ETH é vendida, embora a série guarde sua quantidade como número positivo.

A razão é `fechamento_BTC / eth_close`; o z-score é `(razao_atual - media_das_20_razoes) / desvio_padrao_populacional_das_20_razoes`, incluindo o candle atual. O primeiro z-score fica disponível no **20º candle**; antes disso, seu valor é nulo. As demais séries já apresentam os preços ETH e as posições, inicialmente zeradas.

### Parâmetros de entrada no candlelab-web

**Estratégia utilizada:** `PAIRS_TRADING@1`. Exige arquivo auxiliar; os parâmetros escalares usados coincidem com os padrões do catálogo.

| Parâmetro | Valor utilizado | Limites / formato | Significado |
|---|---|---|---|
| `auxiliary_json` | Conteúdo serializado de `pairs-trading-data-01.json` | String JSON; até 8 MiB | Aberturas e fechamentos ETH para cada candle BTC. |
| `stop_pct` | `"3"` | 0.01 a 100 | Perda percentual do fechamento BTC em relação à entrada BTC, observada no fechamento. |
| `period` | `20` | 1 a 10000 | Janela do z-score da razão entre fechamentos BTC/ETH. |
| `entry_z` | `"2"` | 0.1 a 10 | Entrada quando o z-score é estritamente menor que -2. |
| `stop_z` | `"4"` | 0.2 a 20 | Saída quando o z-score é estritamente menor que -4. |
| `borrow_rate_per_candle` | `"0.00001"` | 0 a 0.1 | Custo por candle: quantidade ETH vendida × fechamento ETH × esta fração. |

**Configuração personalizada:** em **Estratégias → Pairs Trading → Criar configuração personalizada**, use **Fonte de Pairs Trading** e o mesmo modal **Carregar Pairs Trading** de Novo processamento, com Binance oficial ETHUSDT, Mockoon HTTP/WebSocket, JSON e biblioteca. Ao escolher a demonstração sem sessão, os metadados do replay preenchem símbolo BTCUSDT, intervalo e período; os candles de referência são escolhidos dentro do modal quando necessário. O snapshot e o nome da fonte são preservados ao salvar e editar. A fonte oficial consulta preços reais e não garante os resultados deste replay. Veja o [fluxo de configuração personalizada](../docs/pairs_trading_mockoon.md#nova-configuração-personalizada).

**Fonte no formulário:** usar **Fonte de Pairs Trading → Fonte de BTCUSDT → Carregar fonte → Consultar fonte → Demonstração — Mockoon Pairs Trading 11**, ou **Enviar JSON** com [`data/pairs-trading-data-01.json`](data/pairs-trading-data-01.json), declarando a origem sintética. Configure `CANDLELAB_PAIRS_TRADING_MOCK_REST_URL` e `CANDLELAB_PAIRS_TRADING_MOCK_WS_URL` conforme o [guia de configuração e resultados](../docs/pairs_trading_mockoon.md). A fonte fica na biblioteca; o snapshot é enviado em `parameters.auxiliary_json` como **string contendo o array serializado**, preservada na exportação. A opção **Binance oficial · ETHUSDT** consulta candles ETH reais encerrados, que não substituem o snapshot sintético desta execução.

**Sessão:** caixa inicial de **1.000 USDT** e taxa por preenchimento de **0,10%** (`fee_rate="0.001"`) em BTC e ETH. **Políticas registradas:** `AUXILIARY_OPEN_SNAPSHOT@1` e `TUTORIAL_NEXT_OPEN_LIMITS_COLLATERAL@1`; passo de quantidade simulado de **0,000001** por ativo e slippage **zero**.

### Regras e dimensionamento das duas pernas

- **Entrada:** após o aquecimento, sem par aberto, `zscore < -2` gera `PAIRS_TRADING_BUY`. Na abertura seguinte, compra BTC pelo `open` do candle BTC e vende ETH pelo `eth_price` do auxiliar dessa abertura.
- **Dimensionamento:** o orçamento bruto de BTC é `caixa / (2 * (1 + fee_rate))`, reservando a outra metade para o colateral da venda de ETH. A quantidade BTC é arredondada ao passo; a quantidade ETH vendida é `quantidade_BTC * abertura_BTC / abertura_ETH`, também arredondada. As duas pernas entram com valores nocionais próximos, não com quantidades iguais.
- **Saída relativa:** com par aberto, `zscore >= 0` ou `zscore < -4` gera saída na abertura seguinte, vendendo BTC e recomprando ETH. Nesta execução, o primeiro par encerrou por normalização do z-score para valor positivo.
- **Stop e margem:** o stop de 3% acompanha o fechamento BTC em relação à entrada BTC e, quando acionado, encerra ambas as pernas na abertura seguinte. Os limiares BTC das duas entradas seriam **92.275,6732** e **94.097,5951 USDT**. O motor também verifica insuficiência de margem pelo patrimônio do par. Não houve `STOP_CLOSE` nem `MARGIN_CLOSE` neste processamento.
- **Empréstimo:** a cada candle que permanece com ETH vendido após as execuções de abertura, debita `eth_short_position * eth_close * 0,00001` do caixa. Inclui o candle de entrada; exclui o candle em que as pernas fecham na abertura. O custo é registrado em taxas e reduz o lucro realizado mesmo enquanto o novo par continua aberto.

### Sinais e preenchimentos registrados

Os horários dos sinais identificam a **abertura do candle avaliado**, em UTC; a decisão só existe no fechamento. Os z-scores estão arredondados; a exportação preserva a precisão da API.

| Sinal | Candle (abertura UTC) | Z-score e efeito |
|---|---|---|
| Entrada do par 1 | 12/01/2026 19:00 | **-2,86904093**, abaixo de -2; agenda compra BTC e venda ETH. |
| Encerramento do par 1 | 13/01/2026 06:00 | **+0,11176800**, normalizado acima de zero; agenda venda BTC e recompra ETH. |
| Entrada do par 2 | 14/01/2026 14:00 | **-2,15895695**, abaixo de -2; agenda nova compra BTC e venda ETH. |

| Execução UTC | Par / perna | Operação | Quantidade | Preço (USDT) | Bruto (USDT) | Taxa (USDT) |
|---|---|---|---:|---:|---:|---:|
| 12/01 20:00 | 1 · BTC | Compra | 0,005250 BTC | **95.129,56** | 499,43019 | 0,49943019 |
| 12/01 20:00 | 1 · ETH | Venda a descoberto | 0,164590 ETH | **3.034,38** | 499,4286042 | 0,4994286042 |
| 13/01 07:00 | 1 · BTC | Venda | 0,005250 BTC | **95.083,77** | 499,1897925 | 0,4991897925 |
| 13/01 07:00 | 1 · ETH | Recompra / encerramento da venda | 0,164590 ETH | **3.010,56** | 495,5080704 | 0,4955080704 |
| 14/01 15:00 | 2 · BTC | Compra | 0,005157 BTC | **97.007,83** | 500,26937931 | 0,50026937931 |
| 14/01 15:00 | 2 · ETH | Venda a descoberto | 0,162972 ETH | **3.069,65** | 500,2669998 | 0,5002669998 |

A exportação contém **3 sinais e 6 preenchimentos**: 3 compras e 3 vendas distribuídas entre os ativos. Isso corresponde a **um par encerrado e um par ainda aberto**, não a três operações completas. Os dois preenchimentos de cada entrada ou saída compartilham o mesmo sinal de origem.

O primeiro par perde **1,2390174825 USDT** na perna BTC e ganha **2,9255971254 USDT** na perna ETH, já descontadas as taxas de execução de cada perna. Após **0,054697585717 USDT** de empréstimo ETH em 11 candles, o lucro desse par é **+1,631882057183 USDT**. O resultado positivo vem da combinação das pernas; o preço BTC de saída é inferior ao de entrada.

### Gráfico de candles, ETH, z-score, posições e patrimônio

![Backtest sintético BTC comprado e ETH vendido, com candles BTC de 1h, fechamento ETH, seis preenchimentos identificados por ativo, z-score de 20 razões, posições BTC/ETH, volume e patrimônio; um par encerrado e outro aberto.](images/pairs-trading.png)

O painel BTC usa candles; o painel ETH usa os **fechamentos auxiliares**, pois o snapshot ETH não contém máximas e mínimas para desenhar candles completos. Os marcadores de execução ficam nas aberturas de BTC e ETH registradas nos eventos. O gráfico distingue a venda inicial de ETH da recompra que encerra essa perna. Linhas pontilhadas identificam os três candles dos sinais; z-score, fechamento ETH, quantidades de posição e patrimônio são séries da API. O último ponto é marcado como **PAR 2 ABERTO**, sem venda fictícia de encerramento.

### Resultado do processamento e posição final

| Métrica | Resultado |
|---|---:|
| Compras / vendas (preenchimentos de BTC e ETH) | 3 / 3 |
| Pares encerrados / pares ainda abertos | 1 / 1 |
| Caixa e patrimônio iniciais | 1.000 USDT |
| Caixa final contabilizado | 1.000,613948624217 USDT |
| BTC comprado final (`final_position_qty`) | 0,005157 BTC |
| ETH vendido final (`eth_short_position`) | 0,162972 ETH |
| Último fechamento BTC / ETH | 97.097,02 / 3.073,07 USDT |
| Valor BTC no último fechamento | +500,72933214 USDT |
| Valor da obrigação ETH no último fechamento | -500,82436404 USDT |
| Valor líquido das posições (`final_position_value`) | **-0,0950319 USDT** |
| Patrimônio final: caixa + BTC - obrigação ETH | **1.000,518916724217 USDT** |
| Taxas dos seis preenchimentos | 2,99409303621 USDT |
| Empréstimo ETH total (14 candles com posição vendida) | 0,069715129573 USDT |
| Taxas e custos totais (`total_fees`) | 3,063808165783 USDT |
| Lucro realizado registrado | +1,616864513327 USDT |
| Lucro não realizado registrado | -1,09794778911 USDT |
| Retorno patrimonial total | **+0,0518916724217%** |
| Taxa de acerto dos pares encerrados | 100% (apenas 1 par; exclui o par aberto) |
| Drawdown máximo do patrimônio | 0,31221634% |

O caixa final inclui a receita da venda de ETH e não representa capital livre da obrigação de recompra e do colateral. O valor líquido das posições **não é o valor isolado de BTC**. A reconciliação final é `1000,613948624217 + 500,72933214 - 500,82436404 = 1000,518916724217 USDT`; o retorno é `(patrimonio_final / 1000 - 1) * 100`.

O lucro realizado do resumo é o lucro do primeiro par **1,631882057183**, menos **0,015017543856 USDT** de empréstimo do segundo par, ainda aberto em seus três candles finais. O lucro não realizado incorpora os custos de entrada do par aberto e a avaliação das duas pernas. Assim, `1,616864513327 - 1,09794778911 = 0,518916724217 USDT`, o ganho patrimonial total. Não há taxa de encerramento futuro do segundo par cobrada neste resultado.

**Riscos e limitações:** BTC e ETH são sintéticos. O ganho isolado de uma perna não descreve o resultado do par. A relação estatística pode mudar; a venda a descoberto envolve custo de empréstimo, obrigação de recompra e margem. O par final permanece exposto. Uma operação encerrada vencedora não comprova robustez nem ausência de risco. O motor usa slippage zero e não reproduz disponibilidade real de empréstimo, spread, impacto de mercado, impostos ou execução em contas reais.

**Dados para leitura por IA:** [OHLCV BTC e seis preenchimentos](data/pairs-trading.json) · [Candles BTC no formato Binance](data/pairs-trading-binance-klines.json) · [Auxiliar ETH exato](data/pairs-trading-data-01.json) · [Sinais e metadados](data/pairs-trading-metadados.json) · [Exportação do processamento](data/pairs-trading-processamento.json). A exportação preserva sessão, dataset, parâmetros, snapshot auxiliar serializado, políticas, resumo, candles BTC, indicadores, eventos por ativo e patrimônio. Os custos discriminados derivados estão nos JSONs de apoio. Para gerar novamente o PNG offline, executar `python3 tutorial_estrategias_cripto_candles/gerar_grafico_pairs_trading.py` com Matplotlib instalado.

---

## 12 — Machine Learning

**Categoria:** Individual  
**Par:** BTC/USDT · **Intervalo:** 1h · **Natureza:** backtest sobre candles e probabilidades sintéticos, com modelo declarado não treinado

**Referência:** [processamento no candlelab-web](http://localhost:5173/#/sessions/e440a5dd93ef443aa4bfe40ad66c1406?run=c006fb8f6a9744f68869716b59a3a729), concluído em **17/12/2026**, conferido pela API local na mesma data. Sessão `e440a5dd93ef443aa4bfe40ad66c1406`; processamento `c006fb8f6a9744f68869716b59a3a729`.

**Finalidade:** Consumir probabilidades externas e gerar sinais de compra e venda de BTC/USDT por limiares definidos.

**Quando utilizar:** Em uma aplicação com modelo real, treino, calibração e validação fora da amostra precisam ser avaliados externamente. Este exemplo demonstra o consumo do snapshot e as regras de execução; não comprova desempenho de um modelo treinado.

**Candles:** 66 candles de 1 hora, de **12/01/2026 00:00** a **14/01/2026 17:00 UTC** (horários de abertura). O dataset `machine-learning-binance-klines.json` tem os mesmos timestamps e valores OHLCV do arquivo deste tutorial. São dados sintéticos importados no formato Binance.

**Fonte auxiliar registrada:** `Demonstração — Mockoon Machine Learning 12`. O array de `parameters.auxiliary_json` é idêntico a [`data/machine-learning-data-01.json`](data/machine-learning-data-01.json): 66 observações com `probability`, `trained_until_ms` e `model_id`, uma por abertura. O modelo é identificado como **`modelo-sintetico-momentum-5-v1-nao-treinado`**. As probabilidades variam de **0,4029 a 0,6411** e são dados didáticos, sem comprovação de calibração.

**Indicador exportado:** **`probability`**, a probabilidade externa do snapshot, entre 0 e 1. A série aparece desde o primeiro candle, sem aquecimento de indicador técnico no motor. Os campos de proveniência permanecem no auxiliar: neste replay, `trained_until_ms=1768175999999`, correspondente a **11/01/2026 23:59:59.999 UTC**, anterior a todas as observações. Essa verificação de timestamp é estrutural; não comprova treino efetivo, calibração ou ausência de vazamento temporal.

### Parâmetros de entrada no candlelab-web

**Estratégia utilizada:** `MACHINE_LEARNING@1`. Exige arquivo auxiliar; os parâmetros escalares usados coincidem com os padrões do catálogo.

| Parâmetro | Valor utilizado | Limites / formato | Significado |
|---|---|---|---|
| `auxiliary_json` | Conteúdo serializado de `machine-learning-data-01.json` | String JSON; até 8 MiB | As 66 probabilidades com identificação do modelo e timestamp de treino declarado. |
| `stop_pct` | `"3"` | 0.01 a 100 | Perda percentual em relação à entrada BTC, observada no fechamento. |
| `buy_probability` | `"0.6"` | 0 a 1 | Compra quando a probabilidade externa é estritamente maior que 0,6 (60%). |
| `sell_probability` | `"0.5"` | 0 a 1 | Vende quando a probabilidade externa é estritamente menor que 0,5 (50%). |

**Configuração personalizada:** em **Estratégias → Machine Learning → Criar configuração personalizada**, use **Fonte de Machine Learning** e o mesmo modal **Carregar Machine Learning** de Novo processamento, com Mockoon HTTP/WebSocket, JSON e biblioteca. Sem sessão, os metadados do replay preenchem símbolo, intervalo e período; os candles de referência são escolhidos dentro do modal quando necessário. O snapshot e o nome da fonte são preservados ao salvar e editar. A opção oficial continua informativa e desativada até existir um provedor de previsões integrado. Veja o [fluxo de configuração personalizada](../docs/machine_learning_mockoon.md#nova-configuração-personalizada).

**Fonte no formulário:** **Fonte de Machine Learning → Fonte de BTCUSDT → Carregar fonte → Consultar fonte → Demonstração — Mockoon Machine Learning 12**, ou **Enviar JSON** com [`data/machine-learning-data-01.json`](data/machine-learning-data-01.json). A consulta HTTP/WebSocket preserva o snapshot, salva a fonte na biblioteca e a seleciona sem iniciar o processamento. Configure `CANDLELAB_MACHINE_LEARNING_MOCK_REST_URL` e `CANDLELAB_MACHINE_LEARNING_MOCK_WS_URL` conforme o [guia com comandos e resultados](../docs/machine_learning_mockoon.md). O símbolo do seletor acompanha o dataset. A opção **Provedor oficial de previsões** apresenta os requisitos e permanece desativada até existir um provedor integrado; candles de mercado não substituem previsões.

Na API, `parameters.auxiliary_json` é uma **string contendo o array serializado**, preservada integralmente na exportação deste processamento. Treino, arquitetura e calibração não são parâmetros desta estratégia; o motor consome as observações externas e não treina o modelo.

**Sessão:** caixa inicial de **1.000 USDT** e taxa por preenchimento de **0,10%** (`fee_rate="0.001"`). **Políticas registradas:** `AUXILIARY_OPEN_SNAPSHOT@1` e `TUTORIAL_NEXT_OPEN_LIMITS_COLLATERAL@1`; passo de quantidade de **0,000001 BTC** e slippage **zero**.

### Regras e operação registrada

- **Compra:** sem posição, probabilidade estritamente maior que 0,6 gera sinal no fechamento. A compra executa na abertura do candle BTC seguinte. A regra compara o valor ao limiar; não exige cruzamento entre duas probabilidades nem filtro adicional de volume ou tendência.
- **Venda:** com posição, probabilidade estritamente menor que 0,5 gera saída na abertura seguinte. Os valores iguais a 0,6 ou 0,5 não satisfazem os respectivos limiares estritos. Na faixa intermediária, a regra probabilística mantém o estado da posição, sujeita ao stop.
- **Stop:** fechamento com perda de 3% em relação à entrada também gera saída na abertura seguinte. Nesta compra, o limiar seria **92.373,4977 USDT**. A saída registrada foi `MACHINE_LEARNING_SELL`, por probabilidade abaixo de 0,5; o stop não foi acionado.
- **Momento de execução:** o sinal usa a probabilidade do candle da decisão e agenda a ordem. A probabilidade do candle seguinte não é revalidada antes do preenchimento. O preço executado é a abertura BTC, não um preço previsto pelo modelo ou uma quote auxiliar.

Os horários dos sinais identificam a **abertura do candle avaliado**, em UTC; a decisão só existe no fechamento. A probabilidade é uma fração: **0,6020 = 60,20%**.

| Etapa | Candle / abertura UTC | Registro |
|---|---|---|
| Sinal de compra | 12/01/2026 20:00 | `MACHINE_LEARNING_BUY`, probabilidade **0,6020**, acima de 0,6. No candle anterior era **0,5744**; fechamento do sinal **95.312,75 USDT**. |
| Compra executada | 12/01 21:00 | **0,010490 BTC** a **95.230,41 USDT**; bruto **998,9670009 USDT** e taxa **0,9989670009 USDT**. |
| Sinal de venda | 14/01 03:00 | `MACHINE_LEARNING_SELL`, probabilidade **0,4806**, abaixo de 0,5. No candle anterior era **0,5121**; fechamento do sinal **99.500,90 USDT**. |
| Venda executada | 14/01 04:00 | **0,010490 BTC** a **99.477,58 USDT**; bruto **1.043,5198142 USDT** e taxa **1,0435198142 USDT**. A probabilidade dessa observação é **0,5080**, mas a ordem já foi decidida no fechamento anterior. |

A exportação contém **2 sinais e 2 preenchimentos**, formando **uma operação encerrada**. A posição final é zero.

### Gráfico de candles, probabilidades e execuções

![Backtest sintético BTC/USDT de 66 candles de 1h com probabilidade externa não calibrada, limiares de compra 0,6 e venda 0,5, compra em 12/01/2026 às 21h e venda em 14/01 às 04h UTC, volume e patrimônio.](images/machine-learning.png)

Os triângulos **COMPRA** e **VENDA** marcam os preenchimentos nos preços de abertura; as linhas verticais pontilhadas identificam os candles dos sinais. Probabilidades, candles, volume e patrimônio vêm das séries da API; os limiares horizontais são os parâmetros da regra. O gráfico não apresenta previsões de preço nem comprovação de treino ou calibração.

### Resultado do processamento

| Métrica | Resultado |
|---|---:|
| Compras / vendas / operações encerradas | 1 / 1 / 1 |
| Caixa e patrimônio iniciais | 1.000 USDT |
| Caixa e patrimônio finais | 1.042,5103264849 USDT |
| Quantidade comprada e vendida | 0,010490 BTC |
| Taxas totais | 2,0424868151 USDT |
| Lucro realizado líquido | +42,5103264849 USDT |
| Retorno líquido sobre o patrimônio inicial | **+4,25103264849%** |
| Posição final / lucro não realizado | 0 BTC / 0 USDT |
| Operações vencedoras | 100% (apenas 1 operação) |
| Drawdown máximo do patrimônio | 0,29360526% |

A compra desembolsa **999,9659679009 USDT** incluindo taxa, deixando caixa residual de **0,0340320991 USDT**. A venda credita **1.042,4762943858 USDT** após taxa. O retorno é `(1042,5103264849 / 1000 - 1) * 100`; o resumo considera a quantidade arredondada e o caixa não investido. A fórmula ilustrativa de preços das convenções gerais não reproduz exatamente esse retorno patrimonial.

**Riscos e limitações:** Candles e probabilidades continuam sintéticos, com modelo explicitamente não treinado. Uma operação vencedora não demonstra qualidade preditiva, calibração ou generalização. A validação de `trained_until_ms` não comprova ausência de vazamento de informação. Em uma aplicação com modelo real, sobreajuste e mudança de regime podem comprometer o resultado. O motor usa slippage zero e não incorpora spread real, impostos ou impacto de mercado.

**Dados para leitura por IA:** [OHLCV e execuções](data/machine-learning.json) · [Candles no formato Binance](data/machine-learning-binance-klines.json) · [Auxiliar exato](data/machine-learning-data-01.json) · [Sinais e metadados](data/machine-learning-metadados.json) · [Exportação do processamento](data/machine-learning-processamento.json). A exportação preserva sessão, dataset, parâmetros, snapshot auxiliar serializado com proveniência, políticas, resumo, candles, probabilidades, eventos e patrimônio da API. Para gerar novamente o PNG offline, executar `python3 tutorial_estrategias_cripto_candles/gerar_grafico_machine_learning.py` com Matplotlib instalado.

---

## 13 — Trend Following + ADX + ATR

**Categoria:** Combinação  
**Par:** BTC/USDT · **Intervalo:** 1h · **Natureza:** backtest sobre candles sintéticos

**Referência:** [processamento no candlelab-web](http://localhost:5173/#/sessions/bfb48c0e54144c7d823435b0cf428efe?run=fb9389edfce7483485f5c035fd15e464), concluído em **17/12/2026**, conferido pela API local na mesma data. Sessão `bfb48c0e54144c7d823435b0cf428efe`; processamento `fb9389edfce7483485f5c035fd15e464`.

**Finalidade:** Combinar direção por EMAs, força por ADX e saída ajustada à volatilidade por ATR.

**Quando utilizar:** Tendência de alta com confirmação de força; o filtro não impede entradas tardias nem perdas em oscilações de curto prazo.

**Candles:** 66 candles de 1 hora, de **12/01/2026 00:00** a **14/01/2026 17:00 UTC** (horários de abertura). O dataset `ema-adx-atr-binance-klines.json` tem os mesmos timestamps e valores OHLCV do arquivo deste tutorial. São dados sintéticos importados no formato Binance.

**Indicadores exportados:** **EMA(8)** (`ema_short`), **EMA(21)** (`ema_long`), **ADX(14)** (`adx`), **ATR(14)** (`atr`) e **trailing stop de 2 ATR** (`atr_stop`). EMAs e stop estão em USDT/BTC, ATR em USDT e ADX é um índice. O gráfico usa as séries da API, preservando o aquecimento: EMA curta a partir do 8º candle, longa no 21º, ATR no 15º e ADX no 28º. O filtro de ADX é o último a ficar pronto; a primeira decisão de compra ocorre nesse 28º candle. O `atr_stop` aparece somente com posição aberta, a partir do candle da execução da compra.

### Parâmetros de entrada no candlelab-web

**Estratégia utilizada:** `EMA_ADX_ATR@1`. É uma única opção do catálogo e um único processamento; não exige arquivo auxiliar. Os parâmetros usados coincidem com os padrões do catálogo.

| Parâmetro | Valor utilizado | Limites / formato | Significado |
|---|---|---|---|
| `stop_pct` | `"3"` | 0.01 a 100 | Perda percentual em relação à entrada, observada no fechamento. |
| `short_window` | `8` | 1 a 10000 | Período da EMA curta; deve ser menor que `long_window`. |
| `long_window` | `21` | 1 a 10000 | Período da EMA longa, em candles. |
| `atr_period` | `14` | 1 a 10000 | Período usado pelo ATR e pelo ADX nesta combinação. |
| `atr_multiple` | `"2"` | 0.1 a 20 | Multiplicador do ATR para o trailing stop. |
| `adx_limit` | `"25"` | 0 a 100 | ADX deve ser estritamente maior que 25 para permitir entrada. |

Não há campo `adx_period` separado nesta combinação. O valor 25 é o parâmetro usado, sem evidência de que tenha sido escolhido por treino ou otimização.

**Sessão:** caixa inicial de **1.000 USDT** e taxa por preenchimento de **0,10%** (`fee_rate="0.001"`). **Execução registrada:** `TUTORIAL_NEXT_OPEN_LIMITS_COLLATERAL@1`, passo de quantidade de **0,000001 BTC** e slippage **zero**.

```json
{
  "strategy_id": "EMA_ADX_ATR@1",
  "parameters": {
    "stop_pct": "3",
    "short_window": 8,
    "long_window": 21,
    "atr_period": 14,
    "atr_multiple": "2",
    "adx_limit": "25"
  }
}
```

### Regras e operações registradas

- **Compra:** após o aquecimento, EMA(8) acima da EMA(21), fechamento acima da EMA(8), fechamento acima da abertura do próprio candle e ADX(14) acima de 25. O sinal é decidido no fechamento e executa na abertura seguinte. Não exige um novo cruzamento das EMAs: basta a relação de alta e as demais condições.
- **Venda pela EMA:** com posição, fechamento abaixo da EMA(21) gera saída na abertura seguinte. A queda do ADX abaixo de 25 não é uma condição de venda desta regra; esse limiar filtra as entradas.
- **Trailing ATR:** com posição, compara o fechamento com o stop disponível antes desse fechamento; se `fechamento <= stop_anterior`, gera `ATR_STOP_CLOSE` para a abertura seguinte. Depois atualiza `stop = max(stop_anterior, fechamento - 2 * ATR)`. O primeiro valor é `fechamento - 2 * ATR`; o stop não diminui dentro da mesma operação e reinicia na entrada seguinte.
- **Stop percentual:** fechamento com perda de 3% sobre a entrada também gera saída na abertura seguinte (`STOP_CLOSE`). Os limiares das três entradas seriam **93.675,3735**, **96.351,4580** e **95.881,5803 USDT**, respectivamente. Não houve acionamento desse stop nem do trailing ATR.

**As três saídas registram `EMA_ADX_ATR_SELL` por fechamento abaixo da EMA longa**, com ADX ainda acima de 25 e sem acionamento do trailing ATR ou do stop percentual. O processamento fez **três operações encerradas: uma vencedora e duas perdedoras**.

Os horários abaixo identificam a **abertura dos candles dos sinais**, em UTC; a decisão só existe no fechamento. Os indicadores estão arredondados; a exportação preserva a precisão da API.

| Sinal de compra | Abertura / fechamento (USDT) | EMA(8) / EMA(21) (USDT) | ADX | ATR (USDT) |
|---|---|---|---:|---:|
| 13/01/2026 03:00 | 96.391,78 / **96.625,70** | 95.926,99500 / 95.374,38872 | **32,21369** | 573,58344 |
| 14/01/2026 13:00 | 98.914,36 / **99.221,51** | 99.060,17895 / 98.867,93700 | **50,77264** | 580,92778 |
| 14/01/2026 15:00 | 98.754,41 / **99.013,95** | 99.005,44825 / 98.875,84091 | **46,11453** | 596,34487 |

| Sinal de venda | Fechamento (USDT) | EMA(21) (USDT) | Trailing ATR anterior (USDT) | Motivo |
|---|---:|---:|---:|---|
| 14/01/2026 10:00 | **98.795,69** | 98.817,94243 | 98.516,14784 | Fechamento abaixo da EMA longa, acima do trailing anterior. |
| 14/01/2026 14:00 | **98.802,96** | 98.862,03000 | Ainda não havia stop anterior | A compra executou na abertura deste candle; o primeiro stop é calculado no fechamento, mas a EMA longa já gera saída. |
| 14/01/2026 16:00 | **98.787,45** | 98.867,80537 | Ainda não havia stop anterior | Mesmo caso: compra na abertura, saída pela EMA longa decidida no primeiro fechamento da posição. |

Nas operações 2 e 3, o primeiro `atr_stop` é **97.622,91412** e **97.630,19809 USDT**, respectivamente, calculado no candle que também gera a venda pela EMA. A série da API contém esses pontos isolados; o gráfico não os conecta entre operações.

| Operação | Compra executada | Venda executada | Quantidade BTC | Taxa compra / venda (USDT) | Lucro líquido (USDT) |
|---|---|---|---:|---:|---:|
| 1 | 13/01 04:00 · **96.572,55 USDT** | 14/01 11:00 · **98.861,49 USDT** | 0,010344 | 0,9989464572 / 1,02262325256 | **+21,65522565024** |
| 2 | 14/01 14:00 · **99.331,40 USDT** | 14/01 15:00 · **98.754,41 USDT** | 0,010275 | 1,020630135 / 1,01470156275 | **-7,96390394775** |
| 3 | 14/01 16:00 · **98.846,99 USDT** | 14/01 17:00 · **98.705,26 USDT** | 0,010244 | 1,01258856556 / 1,01113668344 | **-3,47560736900** |

A terceira compra é decidida no fechamento do candle das 15h, depois de a segunda venda já ter executado em sua abertura. As novas entradas reutilizam o caixa da operação anterior, sem aportes externos. A exportação contém **6 sinais e 6 preenchimentos**, com posição final zerada.

### Gráfico de candles, indicadores e execuções

![Backtest sintético BTC/USDT de 66 candles de 1h com EMA 8/21, ADX 14 e limite 25, ATR 14, trailing de 2 ATR, volume, patrimônio e três operações encerradas, uma vencedora e duas perdedoras.](images/ema-adx-atr.png)

Os triângulos **C1–C3 (COMPRA)** e **V1–V3 (VENDA)** marcam os preenchimentos nos preços de abertura; as linhas verticais pontilhadas identificam os candles dos sinais. EMAs, ADX, ATR, trailing stop, volume e patrimônio vêm da API. O trailing é interrompido nos períodos sem posição; os pontos isolados das duas últimas entradas são mostrados como pontos, sem criar continuidade entre operações. O limite ADX 25 é uma referência do parâmetro.

### Resultado do processamento

| Métrica | Resultado |
|---|---:|
| Compras / vendas / operações encerradas | 3 / 3 / 3 |
| Caixa e patrimônio iniciais | 1.000 USDT |
| Caixa e patrimônio finais | 1.010,21571433349 USDT |
| Lucro realizado líquido | +10,21571433349 USDT |
| Retorno líquido sobre o patrimônio inicial | **+1,021571433349%** |
| Taxas totais | 6,08062665651 USDT |
| Posição final / lucro não realizado | 0 BTC / 0 USDT |
| Operações vencedoras | 33,33333333% (1 de 3) |
| Drawdown máximo do patrimônio | 1,98456557% |

Os caixas residuais após as compras são **0,0545963428**, **0,00446051524** e **0,09016757693 USDT**, respectivamente, devido ao passo de quantidade. O lucro total é `21,65522565024 - 7,96390394775 - 3,47560736900 = 10,21571433349 USDT`. O retorno é `(1010,21571433349 / 1000 - 1) * 100`, incluindo taxas e caixa não investido. A fórmula ilustrativa de uma única compra/venda das convenções gerais não substitui o resultado das três operações.

**Riscos e limitações:** Os candles continuam sintéticos. O filtro de ADX não impediu duas entradas perdedoras, e a ausência de exigência de novo cruzamento permite reentradas rápidas. O atraso das médias e do ADX pode aumentar perdas em transições de regime. Stops avaliados no fechamento podem executar na abertura seguinte a preços diferentes dos limiares. O processamento usa slippage zero e não incorpora spread real, impostos ou impacto de mercado; esta pequena amostra não comprova robustez dos parâmetros.

**Dados para leitura por IA:** [OHLCV e seis preenchimentos](data/ema-adx-atr.json) · [Candles no formato Binance](data/ema-adx-atr-binance-klines.json) · [Sinais e metadados](data/ema-adx-atr-metadados.json) · [Exportação do processamento](data/ema-adx-atr-processamento.json). A exportação preserva sessão, dataset, parâmetros, políticas, resumo, candles, cinco séries de indicadores, eventos e patrimônio da API. Os JSONs de apoio incluem também o lucro derivado de cada operação. Para gerar novamente o PNG offline, executar `python3 tutorial_estrategias_cripto_candles/gerar_grafico_ema_adx_atr.py` com Matplotlib instalado.

---

## 14 — RSI + Bollinger Bands

**Categoria:** Combinação  
**Par:** BTC/USDT · **Intervalo:** 1h · **Natureza:** backtest sobre candles sintéticos

**Referência:** [processamento no candlelab-web](http://localhost:5173/#/sessions/fd41d3422c294aaa95fb5cbf7bd77643?run=94160f17f1534967ae3efbafbd36d313), concluído em **18/12/2026**, conferido pela API local na mesma data. Sessão `fd41d3422c294aaa95fb5cbf7bd77643`; processamento `94160f17f1534967ae3efbafbd36d313`.

**Finalidade:** Exigir recuperação simultânea do RSI e do preço após um fechamento abaixo da banda inferior.

**Quando utilizar:** Reversões após queda, considerando que o retorno para dentro das bandas e a recuperação do RSI não garantem continuidade da alta.

**Candles:** 66 candles de 1 hora, de **12/01/2026 00:00** a **14/01/2026 17:00 UTC** (horários de abertura). O dataset `rsi-bollinger-binance-klines.json` tem os mesmos timestamps e valores OHLCV do arquivo deste tutorial. São dados sintéticos importados no formato Binance.

**Indicadores exportados:** **RSI(14)** (`rsi`), **SMA(30)** (`sma`) e bandas de **Bollinger(30, 1)** (`bollinger_lower` e `bollinger_upper`). As bandas são `SMA(30) ± 1 * desvio_padrao_populacional(30)` dos fechamentos; a média e o desvio incluem o candle atual. RSI é um índice de 0 a 100; média e bandas estão em USDT/BTC. O gráfico usa as séries da API, preservando o aquecimento: RSI a partir do 15º candle e média/bandas a partir do 30º. A regra também exige a banda inferior anterior, podendo avaliar a recuperação a partir do 31º candle. O sinal efetivo ocorre no 32º.

### Parâmetros de entrada no candlelab-web

**Estratégia utilizada:** **`RSI_BOLLINGER@2`**. É uma única combinação do catálogo e um único processamento; não exige arquivo auxiliar. Esta versão exige fechamento de recuperação também menor ou igual à banda superior. Os valores usados para `period`, `deviations` e `recovery` são **30**, **`"1"`** e **`"43"`**; os padrões do catálogo são 20, `"2"` e `"30"`, respectivamente.

| Parâmetro | Valor utilizado | Limites / formato | Significado |
|---|---|---|---|
| `stop_pct` | `"3"` | 0.01 a 100 | Perda percentual em relação à entrada, observada no fechamento. |
| `period` | `30` | 1 a 10000 | Janela da média e das bandas de Bollinger, em candles. |
| `deviations` | `"1"` | 0.1 a 10 | Quantidade de desvios padrão populacionais das bandas. |
| `rsi_period` | `14` | 1 a 10000 | Período do RSI, em candles. |
| `recovery` | `"43"` | 1 a 99 | RSI anterior ≤ 43 e RSI atual > 43 no mesmo candle de retorno às bandas. |

**Sessão:** caixa inicial de **1.000 USDT** e taxa por preenchimento de **0,10%** (`fee_rate="0.001"`). **Execução registrada:** `TUTORIAL_NEXT_OPEN_LIMITS_COLLATERAL@1`, passo de quantidade de **0,000001 BTC** e slippage **zero**.

```json
{
  "strategy_id": "RSI_BOLLINGER@2",
  "parameters": {
    "stop_pct": "3",
    "period": 30,
    "deviations": "1",
    "rsi_period": 14,
    "recovery": "43"
  }
}
```

### Regras e operação registrada

- **Compra:** o fechamento anterior está estritamente abaixo da banda inferior anterior; o fechamento atual volta para dentro das bandas, inclusive seus limites. No mesmo candle, o RSI cruza acima de 43: valor anterior menor ou igual a 43 e atual estritamente maior que 43. As duas recuperações devem coincidir; uma recuperação isolada não satisfaz a combinação.
- **Execução de compra:** o sinal é decidido no fechamento e a compra executa na abertura seguinte. A regra não revalida a posição dessa nova abertura em relação às bandas antes do preenchimento.
- **Venda:** fechamento maior ou igual à **SMA(30)** gera saída na abertura seguinte. Não exige toque na banda superior nem um cruzamento de saída do RSI.
- **Stop:** fechamento com perda de 3% sobre a entrada também gera saída na abertura seguinte. Nesta entrada, o limiar seria **92.064,5915 USDT**. O processamento saiu por `RSI_BOLLINGER_SELL`, ao atingir a média, sem disparar o stop percentual; não usa stop abaixo do fundo recente.

Todos os eventos abaixo ocorreram em **13/01/2026, UTC**. Os horários dos sinais identificam a **abertura do candle avaliado**; a decisão só existe no fechamento. Os indicadores estão arredondados; a exportação preserva a precisão da API.

| Etapa | Candle / abertura UTC | Confirmação / execução |
|---|---|---|
| Condições anteriores | 06:00 | Fechamento **94.917,31 USDT**, abaixo da banda inferior anterior de **95.036,81643 USDT**; RSI **42,31078325**, abaixo de 43. |
| Sinal de compra | 07:00 | `RSI_BOLLINGER_BUY`: fechamento **94.989,69 USDT**, dentro das bandas **94.981,67862–96.706,80605 USDT**; RSI sobe para **43,64746730**, acima de 43. SMA **95.844,24233 USDT**. |
| Compra executada | 08:00 | **0,010525 BTC** a **94.911,95 USDT**; bruto **998,94827375 USDT** e taxa **0,99894827375 USDT**. |
| Último fechamento antes da saída | 16:00 | Fechamento **95.352,77 USDT**, ainda abaixo da SMA **95.357,59333 USDT**. |
| Sinal de venda | 17:00 | `RSI_BOLLINGER_SELL`: fechamento **95.612,25 USDT**, acima da SMA **95.307,868 USDT**, mas ainda abaixo da banda superior **95.918,52365 USDT**; RSI **57,97573531**. |
| Venda executada | 18:00 | **0,010525 BTC** a **95.564,70 USDT**; bruto **1.005,8184675 USDT** e taxa **1,0058184675 USDT**. A posição termina zerada. |

A abertura da compra fica abaixo da banda inferior calculada no candle das 08h; isso não cancela a ordem, decidida no fechamento das 07h. A saída também não ocorre exatamente na média: usa a abertura posterior à confirmação. A exportação contém **2 sinais e 2 preenchimentos**, formando **uma operação encerrada**.

### Gráfico de candles, bandas, RSI e execuções

![Backtest sintético BTC/USDT de 66 candles de 1h com Bollinger 30 e 1 desvio, SMA 30, RSI 14 e recuperação 43; compra em 13/01/2026 às 08h e venda às 18h UTC, volume e patrimônio.](images/rsi-bollinger.png)

Os triângulos **COMPRA** e **VENDA** marcam os preenchimentos nos preços de abertura; as linhas verticais pontilhadas identificam os candles dos sinais. SMA, bandas, RSI, volume e patrimônio vêm da API. O nível horizontal 43 é o parâmetro de recuperação do RSI, não o padrão 30 da ilustração anterior.

### Resultado do processamento

| Métrica | Resultado |
|---|---:|
| Compras / vendas / operações encerradas | 1 / 1 / 1 |
| Caixa e patrimônio iniciais | 1.000 USDT |
| Caixa e patrimônio finais | 1.004,86542700875 USDT |
| Quantidade comprada e vendida | 0,010525 BTC |
| Taxas totais | 2,00476674125 USDT |
| Lucro realizado líquido | +4,86542700875 USDT |
| Retorno líquido sobre o patrimônio inicial | **+0,486542700875%** |
| Posição final / lucro não realizado | 0 BTC / 0 USDT |
| Operações vencedoras | 100% (apenas 1 operação) |
| Drawdown máximo do patrimônio | 0,31578649% |

A compra desembolsa **999,94722202375 USDT** incluindo taxa, deixando caixa residual de **0,05277797625 USDT**. A venda credita **1.004,8126490325 USDT** após taxa. O retorno é `(1004,86542700875 / 1000 - 1) * 100`, considerando a quantidade arredondada e o caixa não investido. A fórmula ilustrativa de preços das convenções gerais não reproduz exatamente esse resumo.

**Riscos e limitações:** Os candles continuam sintéticos. A recuperação em RSI 43 não é evidência de que houve sobrevenda no nível convencional 30, e nenhum desses limiares garante reversão. A coincidência das condições pode reduzir entradas sem impedir novas quedas. Uma operação vencedora não comprova robustez dos parâmetros. Stops avaliados no fechamento podem executar a preços diferentes na abertura seguinte. O processamento usa slippage zero e não incorpora spread real, impostos ou impacto de mercado.

**Dados para leitura por IA:** [OHLCV e execuções](data/rsi-bollinger.json) · [Candles no formato Binance](data/rsi-bollinger-binance-klines.json) · [Sinais e metadados](data/rsi-bollinger-metadados.json) · [Exportação do processamento](data/rsi-bollinger-processamento.json). A exportação preserva sessão, dataset, parâmetros, políticas, resumo, candles, quatro séries de indicadores, eventos e patrimônio da API. Para gerar novamente o PNG offline, executar `python3 tutorial_estrategias_cripto_candles/gerar_grafico_rsi_bollinger.py` com Matplotlib instalado.

---

## 15 — Breakout + Volume + ATR

**Categoria:** Combinação  
**Par:** BTC/USDT · **Intervalo:** 1h · **Natureza:** backtest sobre candles sintéticos, com posição final aberta

**Referência:** [processamento no candlelab-web](http://localhost:5173/#/sessions/266cb667a1954cafb629701b3eff30a5?run=a2046d95364840b48b3b06a0a52cb865), concluído em **18/12/2026**, conferido pela API local na mesma data. Sessão `266cb667a1954cafb629701b3eff30a5`; processamento `a2046d95364840b48b3b06a0a52cb865`.

**Finalidade:** Filtrar rompimentos de resistência por volume e volatilidade, acompanhando a posição com trailing ATR.

**Quando utilizar:** Expansão de preço com participação de volume; esses filtros não garantem continuidade do rompimento.

**Candles:** 66 candles de 1 hora, de **12/01/2026 00:00** a **14/01/2026 17:00 UTC** (horários de abertura). O dataset `breakout-volume-atr-binance-klines.json` tem os mesmos timestamps e valores OHLCV do arquivo deste tutorial. São dados sintéticos importados no formato Binance.

**Indicadores exportados:** **resistência dos 20 candles anteriores** (`resistance`, maior máxima), **ATR(14)** (`atr`), **média dos 20 volumes anteriores** (`volume_mean`) e **trailing stop de 2 ATR** (`atr_stop`). Resistência e média de volume excluem o candle da decisão; o ATR inclui os dados desse candle. Resistência e stop estão em USDT/BTC, ATR em USDT e média de volume em BTC. A razão volume/média é derivada dessas séries, não é um indicador adicional exportado.

O gráfico preserva o aquecimento da API: ATR a partir do 15º candle; resistência e média de volume a partir do 21º. O primeiro `atr_stop` só aparece com a posição aberta, no candle da compra (37º candle). O sinal de entrada ocorre no 36º candle.

### Parâmetros de entrada no candlelab-web

**Estratégia utilizada:** `BREAKOUT_VOLUME_ATR@1`. É uma única combinação do catálogo e um único processamento; não exige arquivo auxiliar. Os valores usados coincidem com os padrões do catálogo.

| Parâmetro | Valor utilizado | Limites / formato | Significado |
|---|---|---|---|
| `stop_pct` | `"3"` | 0.01 a 100 | Perda percentual em relação à entrada, observada no fechamento. |
| `lookback` | `20` | 1 a 10000 | Janela anterior usada para a maior máxima; exclui o candle da decisão. |
| `atr_period` | `14` | 1 a 10000 | Período do ATR, em candles. |
| `atr_multiple` | `"2"` | 0.1 a 20 | Multiplicador do ATR para o trailing stop. |
| `min_atr_pct` | `"0.1"` | 0 a 100 | Mínimo de `ATR / fechamento * 100`, em percentual. |
| `volume_period` | `20` | 1 a 10000 | Janela da média de volume anterior; exclui o candle da decisão. |
| `volume_multiple` | `"1"` | 0.1 a 100 | Volume do candle deve superar estritamente a média anterior multiplicada por este valor. |

**Sessão:** caixa inicial de **1.000 USDT** e taxa por preenchimento de **0,10%** (`fee_rate="0.001"`). **Execução registrada:** `TUTORIAL_NEXT_OPEN_LIMITS_COLLATERAL@1`, passo de quantidade de **0,000001 BTC** e slippage **zero**.

```json
{
  "strategy_id": "BREAKOUT_VOLUME_ATR@1",
  "parameters": {
    "stop_pct": "3",
    "lookback": 20,
    "atr_period": 14,
    "atr_multiple": "2",
    "min_atr_pct": "0.1",
    "volume_period": 20,
    "volume_multiple": "1"
  }
}
```

### Regras e posição registrada

- **Compra:** após o aquecimento, exige fechamento estritamente acima da resistência anterior, `ATR / fechamento * 100 >= 0,1%` e volume do candle estritamente maior que a média dos 20 volumes anteriores multiplicada por 1. O sinal é decidido no fechamento e a compra executa na abertura seguinte.
- **Perda do rompimento:** guarda o nível da resistência do sinal de entrada. Um fechamento posterior abaixo desse nível gera saída na abertura seguinte. A resistência móvel continua sendo calculada, mas não substitui o nível guardado para a posição.
- **Trailing ATR:** com posição, compara o fechamento com o stop disponível antes desse fechamento. Se `fechamento <= stop_anterior`, gera `ATR_STOP_CLOSE` para a abertura seguinte. Depois atualiza `stop = max(stop_anterior, fechamento - 2 * ATR)`; o primeiro valor é `fechamento - 2 * ATR`. O stop não diminui durante a posição.
- **Stop percentual:** fechamento com perda de 3% em relação à entrada também gera saída na abertura seguinte (`STOP_CLOSE`). Nesta compra, o limiar seria **93.269,5934 USDT**. Esses stops são condições de decisão no fechamento, sem garantia de execução no preço do limiar.

**Não houve sinal de venda nem preenchimento de venda.** O processamento manteve a posição aberta até o último candle, sem liquidação automática no fim do dataset. Queda do volume abaixo da média não é, por si só, condição de saída desta combinação.

| Etapa | Candle (abertura UTC) | Confirmação / execução |
|---|---|---|
| Candle anterior ao sinal | 13/01/2026 10:00 | Fechamento **95.817,66 USDT**, ainda abaixo da resistência **95.920,91 USDT**; não confirma o rompimento. |
| Sinal de compra | 13/01 11:00 | `BREAKOUT_VOLUME_ATR_BUY`: fechamento **96.106,11 USDT** acima da resistência **95.920,91 USDT**; ATR **596,82283 USDT**, equivalente a **0,62100405%** do fechamento; volume **179,69 BTC** acima da média anterior **81,3455 BTC**, ou **2,20897284 vezes** a média. |
| Compra executada | 13/01 12:00 | **0,010389 BTC** a **96.154,22 USDT**; bruto **998,94619158 USDT** e taxa **0,99894619158 USDT**. |
| Primeiro trailing stop | 13/01 12:00 | No fechamento: preço **96.478,45 USDT**, ATR **604,50192 USDT**, gerando `atr_stop` de **95.269,44617 USDT**. |
| Último candle / posição aberta | 14/01 17:00 | Fechamento **102.014,02 USDT**; resistência móvel **102.115,53 USDT**; ATR **605,22216 USDT**; trailing stop atualizado **100.803,57567 USDT**; volume **89,69 BTC** e média anterior **69,733 BTC**. Nenhuma venda registrada. |

Os horários dos sinais e indicadores identificam a **abertura do candle avaliado**; a decisão só existe no fechamento. Indicadores na tabela estão arredondados; a exportação preserva a precisão da API. A razão de volume e o ATR percentual são calculados a partir dos dados do sinal. O último fechamento abaixo da resistência móvel não exige saída: o nível rompido guardado da entrada é **95.920,91 USDT**.

### Gráfico de candles, volume, ATR e posição aberta

![Backtest sintético BTC/USDT de 66 candles de 1h com resistência dos 20 candles anteriores, ATR 14, trailing de 2 ATR, volume e média dos 20 volumes anteriores, compra em 13/01/2026 às 12h UTC e posição final aberta.](images/breakout-volume-atr.png)

O triângulo **COMPRA** marca o preenchimento na abertura das 12h; a linha vertical pontilhada identifica o candle do sinal. Resistência, ATR, trailing stop, média de volume e patrimônio são séries da API; o volume é o OHLCV da sessão. O nível horizontal do rompimento é uma referência derivada da resistência do sinal de entrada. O último fechamento é marcado como **POSIÇÃO ABERTA**, sem marcador de venda.

### Resultado do processamento

| Métrica | Resultado |
|---|---:|
| Compras / vendas / operações encerradas | 1 / 0 / 0 |
| Caixa e patrimônio iniciais | 1.000 USDT |
| Caixa final | 0,05486222842 USDT |
| Posição final | 0,010389 BTC |
| Último fechamento | 102.014,02 USDT/BTC |
| Valor da posição no último fechamento | 1.059,82365378 USDT |
| Patrimônio final: caixa + posição | 1.059,87851600842 USDT |
| Taxas totais (somente compra) | 0,99894619158 USDT |
| Lucro realizado | 0 USDT |
| Lucro não realizado registrado | +59,87851600842 USDT |
| Retorno patrimonial, após taxa de compra | **+5,987851600842%** |
| Taxa de acerto | Não aplicável (`win_rate_pct=null`; nenhuma operação encerrada) |
| Drawdown máximo do patrimônio | 0,13429325% |

A compra desembolsa **999,94513777158 USDT** incluindo taxa, deixando caixa residual de **0,05486222842 USDT**. O patrimônio final é `0,05486222842 + 0,010389 * 102014,02 = 1059,87851600842 USDT`. O retorno é `(patrimonio_final / 1000 - 1) * 100`, com taxa de compra, quantidade arredondada e caixa não investido. O ganho registrado é não realizado e **não desconta uma venda futura**, pois não houve saída. A fórmula ilustrativa de compra/venda das convenções gerais não se aplica à posição aberta.

**Riscos e limitações:** Os candles e volumes continuam sintéticos. O filtro de volume não comprova liquidez executável nem impede rompimentos falsos. O ganho no último fechamento pode mudar antes de uma saída efetiva; não há operação vencedora encerrada. O trailing e o stop percentual são avaliados no fechamento e podem executar a preços diferentes na abertura seguinte. O motor usa slippage zero e não incorpora spread real, impostos ou impacto de mercado; esta amostra não comprova robustez dos parâmetros.

**Dados para leitura por IA:** [OHLCV e compra](data/breakout-volume-atr.json) · [Candles no formato Binance](data/breakout-volume-atr-binance-klines.json) · [Sinais e metadados](data/breakout-volume-atr-metadados.json) · [Exportação do processamento](data/breakout-volume-atr-processamento.json). A exportação preserva sessão, dataset, parâmetros, políticas, resumo, candles, quatro séries de indicadores, eventos e patrimônio da API. Para gerar novamente o PNG offline, executar `python3 tutorial_estrategias_cripto_candles/gerar_grafico_breakout_volume_atr.py` com Matplotlib instalado.

---

## 16 — MACD + EMA + RSI

**Categoria:** Combinação  
**Par:** BTC/USDT · **Intervalo:** 1h · **Natureza:** backtest sobre candles sintéticos, sem sinais ou operações

**Referência:** [processamento no candlelab-web](http://localhost:5173/#/sessions/190ad54c3b8d4860b3871d5ce92bf5ee?run=5ec75f16352844c2b79c2bb830da0886), concluído em **18/12/2026**, conferido pela API local na mesma data. Sessão `190ad54c3b8d4860b3871d5ce92bf5ee`; processamento `5ec75f16352844c2b79c2bb830da0886`.

**Finalidade:** Combinar cruzamento altista do MACD, preço acima da EMA e RSI dentro da faixa de entrada.

**Quando utilizar:** Retomada de força com as três condições simultâneas. A regra pode permanecer sem posição mesmo durante uma alta, quando não surge um novo cruzamento válido.

**Candles:** 66 candles de 1 hora, de **12/01/2026 00:00** a **14/01/2026 17:00 UTC** (horários de abertura). O dataset `macd-ema-rsi-binance-klines.json` tem os mesmos timestamps e valores OHLCV do arquivo deste tutorial. São dados sintéticos importados no formato Binance.

**Indicadores exportados:** **MACD(12,26,9)**, com linha `macd` e linha de sinal `macd_signal`; **EMA(21)** (`ema`); e **RSI(14)** (`rsi`). O MACD é a diferença entre EMA(12) e EMA(26); sua linha de sinal é a EMA(9) dos valores disponíveis do MACD. Todas essas séries usam fechamentos. MACD, sinal e EMA estão em USDT; RSI é um índice de 0 a 100.

O gráfico preserva o aquecimento da API: RSI a partir do 15º candle, EMA(21) no 21º, MACD no 26º e linha de sinal no 34º. A regra também exige os valores anteriores do MACD e do sinal, ficando apta a avaliar o cruzamento a partir do **35º candle**, em **13/01/2026 10:00 UTC**. Ter o MACD acima da linha de sinal no primeiro ponto em que ela aparece não equivale a um cruzamento confirmado.

### Parâmetros de entrada no candlelab-web

**Estratégia utilizada:** `MACD_EMA_RSI@1`. É uma única combinação do catálogo e um único processamento; não exige arquivo auxiliar. Os valores usados coincidem com os padrões do catálogo.

| Parâmetro | Valor utilizado | Limites / formato | Significado |
|---|---|---|---|
| `stop_pct` | `"3"` | 0.01 a 100 | Perda percentual em relação à entrada, observada no fechamento. |
| `ema_period` | `21` | 1 a 10000 | Período da EMA de confirmação do preço, em candles. |
| `rsi_period` | `14` | 1 a 10000 | Período do RSI, em candles. |
| `rsi_min` | `"40"` | 0 a 100 | Limite inferior inclusivo do RSI para entrada; deve ser menor que `rsi_max`. |
| `rsi_max` | `"70"` | 0 a 100 | Limite superior inclusivo do RSI para entrada. |

**MACD(12,26,9) é fixo nesta combinação:** seus três períodos não são campos editáveis. Alterar `ema_period` muda a EMA de confirmação, não os períodos internos do MACD.

**Sessão:** caixa inicial de **1.000 USDT** e taxa configurada por preenchimento de **0,10%** (`fee_rate="0.001"`). **Execução registrada:** `TUTORIAL_NEXT_OPEN_LIMITS_COLLATERAL@1`, passo de quantidade de **0,000001 BTC** e slippage **zero**. Não houve cobrança de taxa, pois não ocorreu preenchimento.

```json
{
  "strategy_id": "MACD_EMA_RSI@1",
  "parameters": {
    "stop_pct": "3",
    "ema_period": 21,
    "rsi_period": 14,
    "rsi_min": "40",
    "rsi_max": "70"
  }
}
```

### Regras e ausência de operações

- **Compra:** após o aquecimento completo e sem posição, o MACD deve estar estritamente acima da linha de sinal, tendo estado menor ou igual a ela no candle anterior. No mesmo candle, o fechamento deve superar a EMA(21) e o RSI deve estar entre **40 e 70, inclusive**. A regra não exige inclinação positiva da EMA; compara o preço com ela.
- **Execução:** uma decisão no fechamento geraria compra na abertura seguinte. Neste processamento, nenhuma decisão de compra foi gerada, portanto nenhuma ordem chegou a essa etapa.
- **Venda:** se houvesse posição, MACD abaixo da linha de sinal **ou** menor que no candle anterior geraria saída na abertura seguinte. Não precisa de novo cruzamento baixista. A faixa de RSI filtra entradas; sair dessa faixa não é uma condição autônoma de venda.
- **Stop:** com posição, fechamento com perda de 3% sobre o preço de entrada também geraria saída na abertura seguinte. Como não houve compra, não existe preço de entrada nem limiar de stop aplicado a esta execução.

**O processamento foi concluído normalmente, com `events=[]`. Não houve sinais, compras, vendas nem ordens descartadas.** A ausência de operações decorre das condições da combinação; não é uma venda pendente nem uma posição aberta.

Após o aquecimento, o MACD já estava acima da linha de sinal e não cruzou de baixo para cima durante o restante dos dados. O primeiro cruzamento observável entre as linhas foi **baixista**, em 14/01 às 01h. Sem posição, isso não gerou venda.

| Candle (abertura UTC) | MACD / sinal (USDT) | Fechamento / EMA(21) (USDT) | RSI | Interpretação |
|---|---|---|---:|---|
| 13/01/2026 09:00 | 719,26763 / 611,79696 | 97.603,63 / 96.165,37506 | 75,06123 | Primeiro valor da linha de sinal; seu valor anterior ainda é nulo. O RSI também está acima de 70. |
| 13/01 10:00 | 743,12935 / 638,06344 | 97.601,64 / 96.295,94460 | 75,01308 | Primeiro candle apto à regra completa. MACD já estava acima do sinal no candle anterior: não há cruzamento altista; RSI continua acima da faixa. |
| 14/01 01:00 | 950,63500 / 955,84840 | 99.598,81 / 98.516,59046 | 81,29240 | MACD passa para baixo do sinal. Não é entrada; não existe posição para encerrar. |
| 14/01 17:00 | 154,62392 / 328,12918 | 98.511,54 / 98.814,98920 | 46,21203 | RSI está na faixa, mas MACD permanece abaixo do sinal e o fechamento está abaixo da EMA. Sem entrada. |

Os horários identificam a **abertura dos candles avaliados**; os indicadores e as decisões usam seu fechamento. Os valores da tabela estão arredondados; a exportação preserva a precisão da API. Um preço em alta ou um RSI dentro da faixa, isoladamente, não satisfaz a combinação.

### Gráfico de candles e indicadores, sem compra ou venda

![Backtest sintético BTC/USDT de 66 candles de 1h com EMA 21, MACD 12/26/9 e linha de sinal, RSI 14 com faixa 40–70, volume e patrimônio constante em 1.000 USDT; nenhum sinal ou preenchimento.](images/macd-ema-rsi.png)

O gráfico usa candles, EMA, MACD, linha de sinal, RSI, volume e patrimônio exportados pela API. A faixa RSI 40–70 é uma referência dos parâmetros. Não há marcadores COMPRA/VENDA, pois não existem eventos correspondentes. O patrimônio permanece em **1.000 USDT** durante os 66 candles, com todo o capital em caixa.

### Resultado do processamento

| Métrica | Resultado |
|---|---:|
| Status / candles processados | Concluído / 66 |
| Sinais / ordens descartadas | 0 / 0 |
| Compras / vendas / operações encerradas | 0 / 0 / 0 |
| Caixa e patrimônio iniciais | 1.000 USDT |
| Caixa e patrimônio finais | **1.000 USDT** |
| Taxas totais | 0 USDT |
| Lucro realizado / não realizado | 0 / 0 USDT |
| Retorno patrimonial | **0%** |
| Posição final / valor da posição | 0 BTC / 0 USDT |
| Taxa de acerto | Não aplicável (`win_rate_pct=null`; nenhuma operação encerrada) |
| Drawdown máximo do patrimônio | 0% |

O retorno é `(1000 / 1000 - 1) * 100 = 0%`. Não há preços efetivos de compra ou venda, quantidade negociada ou lucro hipotético a atribuir ao processamento. O drawdown zero descreve o patrimônio sem exposição durante esta execução; não demonstra ausência de risco da estratégia quando ela negocia.

**Riscos e limitações:** Os candles continuam sintéticos. A falta de entradas pode ocorrer por aquecimento e pela exigência de cruzamento, mesmo durante uma alta. MACD, EMA e RSI derivam do mesmo preço e não são confirmações independentes. Este resultado sem operações não permite avaliar rentabilidade de trades ou robustez dos parâmetros. O motor está configurado com slippage zero e não incorpora spread real, impostos ou impacto de mercado.

**Dados para leitura por IA:** [OHLCV e lista vazia de execuções](data/macd-ema-rsi.json) · [Candles no formato Binance](data/macd-ema-rsi-binance-klines.json) · [Metadados e ausência de sinais](data/macd-ema-rsi-metadados.json) · [Exportação do processamento](data/macd-ema-rsi-processamento.json). A exportação preserva sessão, dataset, parâmetros, políticas, resumo, candles, quatro séries de indicadores, eventos vazios e patrimônio da API. Para gerar novamente o PNG offline, executar `python3 tutorial_estrategias_cripto_candles/gerar_grafico_macd_ema_rsi.py` com Matplotlib instalado.

---

## 17 — Grid + ADX + ATR

**Categoria:** Combinação  
**Par:** BTC/USDT · **Intervalo:** 1h · **Natureza:** backtest sobre candles sintéticos

**Referência:** [processamento no candlelab-web](http://localhost:5173/#/sessions/59139dd9add0489e93fd2cbcea1413cc?run=f5f1ae1f668a448a883c7f3a298f04aa), concluído em **18/12/2026**, conferido pela API local na mesma data. Sessão `59139dd9add0489e93fd2cbcea1413cc`; processamento `f5f1ae1f668a448a883c7f3a298f04aa`.

**Finalidade:** Comprar abaixo do centro de uma faixa congelada e vender um espaçamento acima da entrada, com espaçamento definido pelo ATR e desligamento por rompimento ou ADX no limite.

**Quando utilizar:** A proposta é operar oscilações dentro de uma faixa. Neste processamento, porém, `adx_limit="100"` permite operar com ADX elevado; não demonstra uma seleção restrita a mercado lateral.

**Candles:** 66 candles de 1 hora, de **12/01/2026 00:00** a **14/01/2026 17:00 UTC** (horários de abertura). Os timestamps e valores OHLCV foram conferidos contra o dataset `grid-adx-atr-binance-klines.json` e permanecem idênticos aos originais do tutorial. São dados sintéticos importados no formato Binance.

**Indicadores exportados:** `grid_lower`, `grid_center`, `grid_upper`, **ADX(5)** (`adx`) e **ATR(5)** (`atr`). Os três níveis e o ATR estão em USDT; ADX é um índice de força, sem direção. ATR e movimentos direcionais usam suavização de Wilder. Embora o ATR interno fique disponível no 6º candle e o ADX no 10º, esta combinação só publica as cinco séries após formar a grade, no **25º candle**, em **13/01/2026 00:00 UTC**. O gráfico preserva os 24 registros anteriores vazios.

### Parâmetros de entrada no candlelab-web

**Estratégia utilizada:** `GRID_ADX_ATR@1`, sem arquivo auxiliar. Os valores abaixo são os desta execução, não os padrões do catálogo.

| Parâmetro | Valor utilizado | Limites / formato | Significado |
|---|---|---|---|
| `stop_pct` | `"3"` | 0.01 a 100 | Perda percentual sobre a entrada, observada no fechamento. |
| `lookback` | `24` | 1 a 10000 | Janela anterior de máximas/mínimas; exclui o candle da decisão. |
| `levels` | `1` | 1 a 10000 | Divisor do caixa inicial para orçamento por lote; não cria ordens simultâneas. |
| `atr_period` | `5` | 1 a 10000 | Período de ATR e ADX, em candles. |
| `adx_limit` | `"100"` | 0 a 100 | ADX deve ficar estritamente abaixo deste valor; atingir o limite desliga a grade. |
| `atr_multiple` | `"2.5"` | 0.1 a 20 | Multiplicador do ATR no instante da formação da grade. |

```json
{
  "strategy_id": "GRID_ADX_ATR@1",
  "parameters": {
    "stop_pct": "3",
    "lookback": 24,
    "levels": 1,
    "atr_period": 5,
    "adx_limit": "100",
    "atr_multiple": "2.5"
  }
}
```

**Sessão:** caixa inicial de **1.000 USDT** e taxa de **0,10%** por preenchimento (`fee_rate="0.001"`). **Execução registrada:** `TUTORIAL_NEXT_OPEN_LIMITS_COLLATERAL@1`, passo de quantidade de **0,000001 BTC** e slippage **zero**.

### Formação da grade e regras de execução

No fechamento do candle de 13/01 às 00h, os extremos dos **24 candles anteriores** congelam a faixa em **93.485,51–97.314,26 USDT**, com centro em **95.399,885 USDT**. O ATR(5) desse candle é **650,1640637224711488536576 USDT**; o espaçamento congelado é `ATR × 2.5 = 1625.410159306177872134144 USDT`. Os valores correntes de ATR continuam variando, mas não recalculam esse espaçamento nem a faixa.

- **Compra:** sem posição e com grade ativa, emite uma ordem limitada em `centro − espaçamento`, isto é, **93.774,474840693822127865856 USDT**, desde que o limite não fique abaixo do piso da faixa. Não exige que o fechamento toque o limite para emitir o sinal.
- **Orçamento:** `caixa inicial / levels = 1.000 USDT` por lote, incluindo a taxa e limitado pelo caixa disponível. A quantidade é arredondada para baixo em passos de 0,000001 BTC. O lucro da primeira operação não aumenta esse teto na segunda.
- **Venda:** com posição e grade ativa, emite uma limitada em `preço efetivo de entrada + espaçamento`. A segunda compra executa abaixo do limite, por isso seu alvo também fica menor que o da primeira operação.
- **Preenchimento:** a ordem é avaliada pelo OHLC do candle seguinte. Compra se a mínima alcançar o limite, ao menor entre abertura e limite; venda se a máxima alcançar o alvo, ao maior entre abertura e alvo. Sem toque, a ordem é descartada; a estratégia pode emitir outro sinal no fechamento seguinte. Não há várias ordens simultâneas.
- **Desligamento:** fechamento fora da faixa congelada ou ADX maior ou igual a 100 desliga a grade definitivamente; com posição, gera saída a mercado na abertura seguinte. O stop de 3% no fechamento também gera saída na abertura seguinte. Nenhuma dessas saídas ocorreu aqui.

O ADX publicado variou de **40,59403 a 80,97799**, sempre abaixo de 100. Os fechamentos após a formação ficaram dentro da faixa congelada. Portanto, a grade permaneceu ativa; ATR não é um trailing stop nesta combinação.

### Sinais, preenchimentos e descartes

| Evento | Candle do sinal (UTC) | Candle do preenchimento (UTC) | Preço efetivo (USDT) | Quantidade (BTC) | Taxa (USDT) |
|---|---|---|---:|---:|---:|
| Compra 1 | 13/01/2026 00h | 13/01 01h | 93.774,474840693822 | 0,010653 | 0,998979480478 |
| Venda 1 | 13/01 05h | 13/01 06h | 95.399,885000000000 | 0,010653 | 1,016294974905 |
| Compra 2 | 14/01 07h | 14/01 08h | 93.760,010000000000 | 0,010654 | 0,998919146540 |
| Venda 2 | 14/01 14h | 14/01 15h | 95.385,420159306178 | 0,010654 | 1,016236266377 |

Os horários da tabela identificam a **abertura dos candles**; os sinais são decisões no fechamento. A compra 2 executou na abertura das 08h, abaixo do limite. A compra 1 e as duas vendas tocaram seus limites dentro do candle: a API registra esses preenchimentos no fechamento, às **01:59:59.999**, **06:59:59.999** e **15:59:59.999 UTC**, respectivamente. O OHLC não informa o instante intrabar exato. A tabela arredonda preços e taxas; os JSONs preservam a precisão da API.

Foram registrados **42 sinais** (30 de compra e 12 de venda), **4 preenchimentos** e **38 descartes**: **37 `LIMIT_NOT_TOUCHED`** e **1 `NO_FUTURE_OPEN`**. O último descarte é o sinal de compra do candle de 14/01 às 17h, sem candle futuro para avaliar a ordem; não é uma posição aberta. Os 84 eventos completos estão na exportação.

### Gráfico de candles, grade e indicadores

![Backtest sintético BTC/USDT com 66 candles de 1h, faixa e centro congelados, limite de compra e alvos derivados, ADX 5 com limite 100, ATR 5, volume, patrimônio e quatro preenchimentos de dois ciclos completos.](images/grid-adx-atr.png)

O gráfico usa as séries da API e marca somente os quatro preenchimentos como COMPRA/VENDA. As linhas tracejadas de compra e alvos são derivadas das regras e do ATR congelado; não são séries adicionais exportadas. ADX e ATR aparecem apenas a partir da formação da grade, conforme os registros do processamento.

### Resultado do processamento

| Métrica | Resultado |
|---|---:|
| Status / candles processados | Concluído / 66 |
| Sinais / preenchimentos / descartes | 42 / 4 / 38 |
| Compras / vendas / operações encerradas | 2 / 2 / 2 |
| Caixa e patrimônio iniciais | 1.000 USDT |
| Caixa e patrimônio finais | **1.030,602184396037 USDT** |
| Lucro realizado | **30,602184396037 USDT** |
| Lucro não realizado | 0 USDT |
| Retorno patrimonial líquido | **+3,060218439604%** |
| Taxas totais | 4,030429868300 USDT |
| Posição final / valor da posição | 0 BTC / 0 USDT |
| Taxa de acerto | 100% (2 de 2 operações) |
| Drawdown máximo do patrimônio | 0,412437089490% |

Os lucros líquidos dos dois ciclos foram **15,300219971706 USDT** e **15,301964424331 USDT**. O retorno é `(1030.602184396036572615384334073856 / 1000 - 1) × 100`; já desconta as quatro taxas e considera o arredondamento das quantidades. Não é o retorno entre os preços ilustrativos de compra/venda do exemplo original.

**Riscos e limitações:** Os candles continuam sintéticos e duas operações não demonstram robustez. O limite ADX 100 admite força de tendência elevada e não comprova lateralização. A faixa e o espaçamento congelados podem deixar de representar o regime atual. O stop é observado no fechamento, sem garantir perda máxima de 3% na execução seguinte. O motor usa slippage zero e não incorpora spread real, impostos ou impacto de mercado; os toques inferidos pelo OHLC não representam garantia de execução real.

**Dados para leitura por IA:** [OHLCV e quatro preenchimentos](data/grid-adx-atr.json) · [Candles no formato Binance](data/grid-adx-atr-binance-klines.json) · [Metadados](data/grid-adx-atr-metadados.json) · [Exportação do processamento](data/grid-adx-atr-processamento.json). A exportação preserva sessão, dataset, parâmetros, políticas, resumo, candles, cinco séries de indicadores, 84 eventos e patrimônio da API. Para gerar novamente o PNG offline, executar `python3 tutorial_estrategias_cripto_candles/gerar_grafico_grid_adx_atr.py` com Matplotlib instalado.

---

## 18 — Momentum + Ranking de moedas

**Categoria:** Combinação  
**Par:** BTC/USDT · **Intervalo:** 1h · **Natureza:** backtest sobre candles e universo auxiliares sintéticos

**Referência:** [processamento no candlelab-web](http://localhost:5173/#/sessions/204cdf069b9744e39bec21f1846bdfa8?run=6af67e7093484d3fb6db115cee2234b1), concluído em **19/12/2026**, conferido pela API local na mesma data. Sessão `204cdf069b9744e39bec21f1846bdfa8`; processamento `6af67e7093484d3fb6db115cee2234b1`.

**Finalidade:** Combinar aceleração do momentum de BTC com sua elegibilidade em um universo filtrado por liquidez e ordenado por ROC.

**Quando utilizar:** Seleção relativa entre ativos. Nesta execução, o motor negocia somente BTC/USDT; ETHUSDT participa da comparação, sem compras ou vendas de ETH. Com apenas dois ativos e `top_n=3`, a posição no ranking não exclui nenhum ativo que passe pelo filtro de liquidez.

**Candles:** 66 candles de 1 hora, de **12/01/2026 00:00** a **14/01/2026 17:00 UTC** (horários de abertura). Os timestamps e valores OHLCV do dataset `momentum-ranking-binance-klines.json` são idênticos aos originais do tutorial. O auxiliar utilizado também é idêntico a [`data/momentum-ranking-data-01.json`](data/momentum-ranking-data-01.json): 66 observações com ROC e liquidez sintéticos de **BTCUSDT e ETHUSDT**.

**Indicadores exportados:** **ROC(5)** (`roc`, percentual), **EMA(2)** (`ema`, USDT), **média dos 2 volumes-base anteriores** (`volume_mean`, BTC) e **posição de BTC no universo elegível** (`rank`). A média de volume exclui o candle atual. EMA aparece no 2º candle, média de volume no 3º e ROC no 6º. Como a regra exige ROC e EMA anteriores, só fica apta a decidir no **7º candle**, em **12/01/2026 06:00 UTC**. O ranking é calculado a partir do auxiliar e pode aparecer antes do aquecimento do momentum.

### Parâmetros e fonte no candlelab-web

**Estratégia utilizada:** `MOMENTUM_RANKING@2`. A versão histórica `@1` permanece aceita para processamentos antigos; a execução documentada usa a regra corrigida `@2`, que exige BTC presente no universo aprovado por liquidez.

**Fonte selecionada:** **Demonstração — Mockoon Momentum Ranking 18**, registrada em `auxiliary_filename`. No formulário: **Fonte de Momentum + Ranking de moedas → Fonte de BTCUSDT → Carregar fonte → Consultar fonte**. A demonstração reproduz o auxiliar por HTTP/WebSocket; também é possível importar o JSON ou reutilizar uma fonte da biblioteca. Carregar a fonte não inicia o processamento. Os endereços `CANDLELAB_MOMENTUM_RANKING_MOCK_REST_URL` e `CANDLELAB_MOMENTUM_RANKING_MOCK_WS_URL` são descritos no [guia da fonte](../docs/momentum_ranking_mockoon.md).

A opção **Binance oficial · BTCUSDT + ETHUSDT** calcula snapshots com candles reais encerrados antes de cada abertura e acompanha as janelas de ROC/liquidez solicitadas. Já o **replay Mockoon é fixo ao alterar os parâmetros**: `volume_period=2` muda a média interna do volume-base, sem recalcular a liquidez importada. O ROC auxiliar disponível na abertura e o ROC interno calculado no fechamento são medidas distintas; não devem ser intercambiados. Este processamento utiliza o replay, não a fonte oficial.

| Parâmetro | Valor utilizado | Limites / formato | Significado |
|---|---|---|---|
| `auxiliary_json` | Conteúdo de `momentum-ranking-data-01.json` | String JSON; até 8 MiB | 66 observações `open_time_ms` e `universe`, com `roc` e `liquidity` por ativo. |
| `stop_pct` | `"3"` | 0.01 a 100 | Perda percentual sobre a entrada, observada no fechamento. |
| `roc_period` | `5` | 1 a 10000 | Janela do ROC interno de BTC, em candles. |
| `ema_period` | `2` | 1 a 10000 | Período da EMA interna. |
| `volume_period` | `2` | 1 a 10000 | Média dos volumes-base dos candles anteriores. |
| `top_n` | `3` | 1 a 10000 | Maior posição elegível de BTC no ranking. |
| `min_liquidity` | `"1000000"` | 0 a 1000000000000 | Liquidez mínima inclusiva em USDT para entrar no ranking. |
| `min_roc` | `"-1"` | -100 a 1000000 | ROC auxiliar de BTC deve superar estritamente −1%. |

Os valores desta execução diferem dos padrões de EMA(10), volume(20) e `min_roc="0"`. Para reproduzir, carregar o auxiliar indicado e usar:

```json
{
  "strategy_id": "MOMENTUM_RANKING@2",
  "parameters": {
    "stop_pct": "3",
    "roc_period": 5,
    "ema_period": 2,
    "volume_period": 2,
    "top_n": 3,
    "min_liquidity": "1000000",
    "min_roc": "-1"
  }
}
```

O trecho omite a string longa de `auxiliary_json`, que deve conter o array carregado; a exportação do processamento preserva seu conteúdo integral. **Sessão:** caixa inicial **1.000 USDT**, taxa **0,10%** por preenchimento (`fee_rate="0.001"`), passo **0,000001 BTC** e slippage **zero**. Políticas: `AUXILIARY_OPEN_SNAPSHOT@1` e `TUTORIAL_NEXT_OPEN_LIMITS_COLLATERAL@1`.

### Regras de entrada e saída

- **Ranking:** mantém ativos com liquidez maior ou igual a 1.000.000 USDT, ordena por ROC auxiliar decrescente e resolve empates por símbolo. BTC deve estar presente, ter posição menor ou igual a 3 e ROC auxiliar maior que −1%. Em `@2`, ausência de BTC no universo filtrado produz `rank=null` e impede a entrada.
- **Compra:** após o aquecimento e sem posição, ROC interno deve ser **positivo e maior que no candle anterior**, EMA deve subir e volume-base atual deve superar a média dos dois candles anteriores. O ranking precisa permitir a entrada no mesmo candle. `min_roc=-1` filtra o ROC auxiliar; não permite comprar com ROC interno negativo.
- **Venda:** com posição, ROC interno menor que no candle anterior, fechamento abaixo da EMA ou perda de elegibilidade no universo gera saída. Não exige ROC interno negativo nem cruzamento de zero.
- **Stop:** fechamento com perda de 3% sobre a entrada também gera saída. Nenhum stop disparou nesta execução.
- **Execução:** decisões no fechamento e preenchimentos na abertura seguinte, com orçamento limitado pelo caixa disponível, taxa incluída e quantidade arredondada para baixo. Lucros e perdas alteram o capital disponível para a entrada seguinte.

BTC ficou sem ranking apenas no primeiro snapshot, quando a liquidez era zero; depois, esteve em 1º lugar em **38** observações e em 2º em **27**. O ROC auxiliar de BTC variou de **−0,61495349% a 1,10363201%**, sempre acima de −1%. Assim, após o aquecimento, a elegibilidade auxiliar não impediu entradas nem motivou saídas neste cenário. As seis vendas ocorreram com enfraquecimento do ROC interno. As condições de momentum e volume continuaram necessárias.

### Operações registradas

Todos os preenchimentos abaixo ocorreram na **abertura** indicada, em UTC; cada sinal corresponde ao fechamento do candle de uma hora imediatamente anterior. As seis compras e seis vendas encerraram seis operações, sem descartes nem posição final.

| Ciclo | Compra (UTC) | Preço de compra (USDT) | Venda (UTC) | Preço de venda (USDT) | Quantidade (BTC) | Lucro líquido (USDT) |
|---|---|---:|---|---:|---:|---:|
| 1 | 12/01/2026 17h | 94.748,04 | 12/01 22h | 95.563,13 | 0,010543 | +6,58704320469 |
| 2 | 12/01 23h | 95.709,72 | 13/01 00h | 95.622,48 | 0,010506 | −2,92667953320 |
| 3 | 13/01 05h | 96.632,27 | 13/01 06h | 96.862,45 | 0,010376 | +0,38064646528 |
| 4 | 13/01 13h | 98.093,82 | 13/01 14h | 98.253,53 | 0,010225 | −0,37461690375 |
| 5 | 13/01 16h | 98.465,29 | 13/01 17h | 98.859,15 | 0,010182 | +2,00112507192 |
| 6 | 13/01 18h | 98.900,14 | 13/01 19h | 99.129,57 | 0,010158 | +0,31896414582 |

O lucro por ciclo é `quantidade × (venda − compra) − taxa_compra − taxa_venda`. No ciclo 4, a valorização do preço foi insuficiente para pagar as duas taxas, resultando em prejuízo líquido. A exportação e os JSONs de apoio preservam as taxas e os horários exatos dos 12 preenchimentos.

### Gráfico de candles, momentum e universo auxiliar

![Backtest sintético BTC/USDT com 66 candles de 1h, EMA 2, ROC 5 interno e ROC auxiliar, ranking de BTC, liquidez auxiliar de BTC e ETH, volume com média anterior de 2 períodos, patrimônio e 12 preenchimentos de seis ciclos.](images/momentum-ranking.png)

O gráfico usa candles, quatro séries de indicadores, eventos e patrimônio da API. ROC auxiliar e liquidez são extraídos do snapshot preservado em `parameters.auxiliary_json`, não recalculados dos candles BTC. C1–C6 e V1–V6 identificam compras e vendas na tabela. As lacunas de aquecimento e o primeiro ranking nulo permanecem visíveis.

### Resultado do processamento

| Métrica | Resultado |
|---|---:|
| Status / candles processados | Concluído / 66 |
| Sinais / preenchimentos / descartes | 12 / 12 / 0 |
| Compras / vendas / operações encerradas | 6 / 6 / 6 |
| Caixa e patrimônio iniciais | 1.000 USDT |
| Caixa e patrimônio finais | **1.005,98648245076 USDT** |
| Lucro realizado | **5,98648245076 USDT** |
| Lucro não realizado | 0 USDT |
| Retorno patrimonial líquido | **+0,598648245076%** |
| Taxas totais | 12,05268286924 USDT |
| Posição final / valor da posição | 0 BTC / 0 USDT |
| Taxa de acerto | 66,66666667% (4 vencedoras e 2 perdedoras) |
| Drawdown máximo do patrimônio | 0,320848398657% |

O retorno é `(1005.98648245076 / 1000 - 1) × 100`, já com taxas e arredondamento das quantidades. Este é o resultado dos parâmetros e da fonte identificados acima. O [cenário padrão do guia Mockoon](../docs/momentum_ranking_mockoon.md), com EMA(10), média de volume(20) e `min_roc=0`, é outra configuração e tem outro resultado.

**Riscos e limitações:** Os candles e o universo são sintéticos; seis operações não demonstram robustez ou desempenho de mercado. O universo BTC/ETH e `top_n=3` tornam o filtro de posição permissivo. Liquidez importada não comprova profundidade de livro nem capacidade real de execução. A EMA e a média de volume curtas aumentam a sensibilidade às oscilações. O stop no fechamento não garante perda máxima de 3% na abertura seguinte. O motor usa slippage zero e não inclui spread real, impostos ou impacto de mercado.

**Dados para leitura por IA:** [OHLCV e 12 preenchimentos](data/momentum-ranking.json) · [Candles no formato Binance](data/momentum-ranking-binance-klines.json) · [Auxiliar sintético BTC/ETH](data/momentum-ranking-data-01.json) · [Metadados](data/momentum-ranking-metadados.json) · [Exportação do processamento](data/momentum-ranking-processamento.json). A exportação preserva sessão, dataset, parâmetros e auxiliar completo, políticas, resumo, candles, indicadores, 24 eventos e patrimônio. Para gerar novamente o PNG offline, executar `python3 tutorial_estrategias_cripto_candles/gerar_grafico_momentum_ranking.py` com Matplotlib instalado.

---

## Como avaliar estratégias sem viés retrospectivo

1. Baixar candles históricos BTC/USDT com timestamps, volume e regras de qualidade de dados.
2. Calcular indicadores apenas com histórico disponível no instante do sinal; operar no candle seguinte ou com simulação de ordens coerente.
3. Incluir taxas reais da conta, spread, slippage, lotes mínimos, arredondamento e ordens parcialmente executadas.
4. Separar treino, validação e teste cronologicamente; usar walk-forward e evitar escolher parâmetros a partir do período de teste.
5. Comparar lucro líquido, drawdown máximo, Sharpe/Sortino, profit factor, expectativa por operação e exposição ao mercado.
6. Comparar contra comprar e manter BTC e também contra permanecer em caixa, com capital inicial equivalente.
7. Validar robustez em vários regimes de mercado e executar paper trading antes de considerar ordens reais.

## Estrutura de arquivos

```text
tutorial_estrategias_cripto_candles/
├── tutorial_estrategias_cripto_candles.md
├── images/                # 18 gráficos PNG BTC/USDT
│   ├── trend-following.png
│   └── ...
└── data/                  # 18 arquivos JSON com candles e sinais
    ├── trend-following.json
    └── ...
```

**Observação:** séries e marcadores são desenhados para exemplificação e não garantem que a execução literal das regras teria gerado as operações indicadas. Particularmente, os indicadores ADX, ATR, RSI, MACD e probabilidades não foram calculados para acionar os marcadores deste material; seus nomes descrevem a metodologia conceitual. Para resultados estatísticos, use um backtest reproduzível com os parâmetros explicitados.
