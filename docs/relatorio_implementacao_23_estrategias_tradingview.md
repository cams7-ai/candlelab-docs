# Cobertura das 23 estratégias do TradingView no CandleLab

**Catálogo de estratégias em 09/12/2026:** 56 registros canônicos e oito aliases de compatibilidade. As 23 fichas e seus 24 contratos históricos permanecem reproduzíveis. Veja os [destinos e parâmetros canônicos](refatoracao_v0.4.0.md#estratégias-unificadas-e-compatibilidade); os números e evidências das seções históricas abaixo conservam suas datas e escopos.

**Atualização dos contratos de indicadores — 08/12/2026:** o catálogo atual contém 126 registros canônicos e 16 aliases de compatibilidade, fora do registro. Os núcleos matemáticos foram compartilhados, preservando os contratos das estratégias e os resultados anteriores. A [tabela de aliases e políticas](refatoracao_v0.4.0.md#indicadores-unificados-e-compatibilidade) descreve os destinos atuais. As relações entre fichas, fórmulas e evidências históricas abaixo continuam válidas no escopo e data em que foram registradas.

**Data da análise:** 24 de novembro de 2026.

**Referência analisada:** [Relatório das 23 estratégias do TradingView — BTC/USDT com candles reais](../relatorio_23_estrategias_tradingview/relatorio_23_estrategias_tradingview.md), complementado pela [metodologia](../relatorio_23_estrategias_tradingview/metodologia_calculos.md) e pelo [script de cálculo do pacote](../relatorio_23_estrategias_tradingview/scripts/gerar_relatorio.py).

**Código inspecionado:** `../candlelab-api`, versão declarada `0.3.0`, commit `82f03da`; `../candlelab-web`, versão declarada `0.3.0`, commit `7fa88ae`. Ambos estavam sem alterações locais indicadas por `git status --short`. Nenhum código desses dois projetos foi alterado nesta análise.

## 1. Resultado geral

Das 23 estratégias, **duas têm regras centrais diretamente atendidas pelo código existente**, sendo uma dependente de ajuste de parâmetros. Outras **quatro têm apenas correspondência parcial**, com regras de negociação diferentes. As **17 restantes não possuem a lógica específica implementada**.

| Situação | Quantidade | Estratégias do relatório |
|---|---:|---|
| Regra central implementada, com padrões compatíveis | 1 | **18 — RSI strategy**, por `RSI_REVERSION@1` |
| Regra central implementada, configurável para os parâmetros da referência | 1 | **22 — Two moving averages crossover**, por `SMA_CROSS@1` configurado em 9/18 |
| Correspondência parcial; não reproduz a estratégia completa | 4 | **02 e 03 — Bollinger**, **09 — MACD**, **10 — Momentum** |
| Estratégia específica não implementada | 17 | **01, 04, 05, 06, 07, 08, 11, 12, 13, 14, 15, 16, 17, 19, 20, 21 e 23** |
| **Total** | **23** | |

**Nenhuma das 23 está comprovadamente reproduzida com toda a metodologia do relatório**, porque também existem diferenças gerais de execução, custos, aquecimento, continuidade dos dados e encerramento das posições. “Regra central implementada” significa compatibilidade dos sinais de entrada/saída, não igualdade de retorno, de todas as operações ou do teste contínuo completo.

O catálogo atual da API tem **34 itens**, mas não corresponde a este conjunto de 23: são quatro estratégias legadas, 18 estratégias do tutorial anterior e 12 componentes reutilizáveis. A existência de indicadores semelhantes ou de combinações livres não equivale à implementação das estratégias específicas deste relatório.

## 2. Escopo e critérios

A referência principal é a **edição histórica local**, incluindo suas adaptações Spot, e não uma suposta réplica dos scripts atuais da plataforma TradingView. O próprio documento informa que sua implementação é independente; ADX Breakout e SAR têm adaptações explícitas.

Foram comparados:

1. Indicadores, parâmetros e regras de entrada e saída.
2. Tipo de ordem, instante de confirmação e execução.
3. Gestão de posição, risco e condições de encerramento.
4. Registro executável na API e acesso pelo frontend.
5. Importação dos candles e diferenças na metodologia dos resultados.

**Correspondência parcial** significa que já existe um executor com parte substancial da lógica analítica da estratégia, mas ele negocia de outra forma. Não significa que basta renomeá-lo. **Não implementada** admite que indicadores auxiliares possam existir; o que falta é a regra específica e seu estado de execução.

O pacote documental contém código que calcula as 23 estratégias em `scripts/gerar_relatorio.py`. Esse código está no repositório de documentação e **não é chamado pelo catálogo, serviço ou worker do CandleLab**. Ter um backtest offline no pacote não torna a estratégia disponível no produto.

## 3. Evidências principais no código

| Evidência | Arquivo e pontos relevantes |
|---|---|
| Registro e regras de RSI e cruzamento de médias | [API: strategies.py](../../candlelab-api/candlelab/domain/strategies.py), `CrossParameters` (linhas 15–23), `CrossStrategy` (81–109), `RSIStrategy` (112–128), `REGISTRY` e `catalog` |
| Estratégias e componentes publicados pelo tutorial anterior | [API: tutorial.py](../../candlelab-api/candlelab/domain/tutorial.py), `DEFINITIONS`, `COMPONENT_FIELDS`, `_close` e `register` |
| Bollinger, MACD, Momentum, Breakout, ADX e ATR compartilhados | [API: components.py](../../candlelab-api/candlelab/domain/components.py), `bollinger_recovery`, `macd_signal`, `momentum`, `breakout`, `adx_confirmation` e `atr_exit` |
| Inicialização e cálculo dos indicadores | [API: exportações atuais das primitivas](../../candlelab-api/candlelab/domain/indicators/__init__.py) (antigo `indicators.py`), `MovingAverage`, `RSI`, `Bands`, `MACD` e `Volatility` |
| Ordens, alocação, taxas, posição e encerramento | [API: engine.py](../../candlelab-api/candlelab/domain/engine.py), `simulate` |
| Combinações livres e papéis de componentes | [API: combinations.py](../../candlelab-api/candlelab/domain/combinations.py), `CombinationDefinition` e `CombinedStrategy` |
| Publicação de catálogo e criação do processamento | [API: api.py](../../candlelab-api/candlelab/api.py), endpoint `/api/v1/strategies`; [service.py](../../candlelab-api/candlelab/application/service.py), `Service.run`; [worker.py](../../candlelab-api/candlelab/worker.py) |
| Validação de timestamps e continuidade | [API: candles.py](../../candlelab-api/candlelab/domain/candles.py), `parse_candles` |
| Passo de quantidade e instrumentos | [API: config.py](../../candlelab-api/candlelab/config.py), `Instrument` e `Settings` |
| Seleção e parametrização na interface | [Web: NewRun.tsx](../../candlelab-web/src/components/NewRun.tsx), consulta ao catálogo e construção dos campos pelo schema |
| Séries, marcadores e modo demonstração | [Web: SessionDetail.tsx](../../candlelab-web/src/components/SessionDetail.tsx), [Chart.tsx](../../candlelab-web/src/components/Chart.tsx), [main.tsx](../../candlelab-web/src/main.tsx) e [mocks/fixtures.ts](../../candlelab-web/src/mocks/fixtures.ts) |

## 4. Comparação individual das 23 estratégias

As regras de venda da tabela seguem a adaptação Spot do documento: encerrar BTC comprado e permanecer em caixa. Não se considera ausência de short uma divergência contra essa adaptação, que também não vende a descoberto.

| Nº | Estratégia | Regra da edição histórica | Situação atual no CandleLab e divergências |
|---:|---|---|---|
| **01** | **Bar up/down strategy** | Compra com `C > O` e `O > C anterior`; saída no caso simétrico. Limite intradiário de 1% do pico diário UTC, observado nos fechamentos. | **Não implementada.** Não há executor dessa combinação de cor e abertura nem bloqueio diário por perda patrimonial. O drawdown máximo do resumo é uma métrica, não um limite que interrompe compras ou liquida posição. |
| **02** | **Bollinger Bands strategy** | Bollinger20, dois desvios populacionais; crossover da banda inferior para compra e crossunder da superior para saída. O cálculo do pacote arma ordens stop nas bandas para a barra seguinte. | **Parcial.** `BOLLINGER_RECOVERY@1` e `MEAN_REVERSION@1` reconhecem recuperação da banda inferior, mas saem na média e por stop percentual. Mean Reversion acrescenta ADX < 25. Não existe a saída específica pelo cruzamento da banda superior nem a execução stop nas bandas. |
| **03** | **Bollinger Bands strategy directed** | Mesma lógica da 02, com seletor de direção; nesta edição usa `direction=1` e resulta na mesma adaptação Spot da 02. | **Parcial.** Herda as diferenças da 02. Não há parâmetro equivalente ao seletor `direction`. Ser somente comprado não resolve a diferença da saída nem do tipo de ordem; nesta edição, porém, a igualdade entre 02 e 03 é esperada, não é defeito a corrigir. |
| **04** | **Channel breakout strategy** | Ordens stop em `HH5 + 0,01` e `LL5 − 0,01`, atualizadas a cada barra a partir de níveis conhecidos antes dela. Não possui alvo ou stop-loss separado implícito. | **Não implementada.** `BREAKOUT@1` é relacionado, mas exige fechamento acima da resistência e filtro ATR, compra a mercado na abertura seguinte e sai pelo nível rompido/trailing/stop percentual. Não arma stop no canal superior nem usa o canal inferior como ordem oposta. Ajustar `lookback=5` não corrige isso. |
| **05** | **Consecutive up/down strategy** | Três altas consecutivas dos fechamentos para compra e três baixas para saída. | **Não implementada.** Não há contadores de sequências de `C > C anterior` / `C < C anterior`. O ROC crescente de Momentum não representa essa contagem. |
| **06** | **Greedy strategy** | Gap `O > H anterior`, adições em candles verdes com posição, TP/SL de dez ticks, até 100 entradas e cinco preenchimentos de entrada por dia UTC; parcela de 10% do caixa inicial. | **Não implementada.** Faltam gap, pirâmide, limites diários e proteção em ticks do preço médio. O motor bloqueia compras com posição aberta, exceto para DCA; DCA faz aportes periódicos e não implementa Greedy. O fato de a referência não ter encontrado vencedor líquido não significa ausência de sinais ou ausência de implementação no pacote offline. |
| **07** | **Inside bar strategy** | `H < H anterior` e `L > L anterior`, estritos; cor do candle determina compra ou saída. Não exige rompimento posterior. | **Não implementada.** Não há detector e executor do padrão de amplitude interna com direção pelo corpo. Breakout não o substitui. |
| **08** | **Keltner channels strategy** | EMA20 ± 1,5 ATR10 Wilder; compra cruzando acima da banda superior e saída cruzando abaixo da inferior. | **Não implementada.** EMA e ATR existem isoladamente, mas não há canal Keltner nem seus cruzamentos como estratégia. Bollinger usa desvio dos fechamentos, não largura ATR. |
| **09** | **MACD strategy** | MACD12/26 com sinal EMA9; compra quando histograma cruza zero para cima e saída quando cruza para baixo. | **Parcial.** `MACD_SIGNAL@1` implementa a compra por cruzamento, mas vende também quando a linha MACD cai em relação à anterior, mesmo com histograma positivo. Tem stop percentual adicional. `MACD_EMA_RSI@1` ainda exige EMA/RSI, ausentes na estratégia 09. A semente das EMAs também difere da metodologia local. |
| **10** | **Momentum strategy** | `M = C − C de 12 barras atrás`, aceleração de uma barra; com ambos positivos arma compra stop em `H + 0,01`; com ambos negativos arma saída em `L − 0,01`. Condição inválida cancela ordem, sem necessariamente liquidar posição. | **Parcial.** `MOMENTUM@1` usa ROC percentual de cinco barras, EMA10 crescente e volume acima da média anterior. Entra a mercado e vende na desaceleração do ROC ou perda da EMA, além de stop percentual. Alterar apenas `roc_period=12` não equivale a momentum absoluto e não introduz as ordens stop exigidas. |
| **11** | **Moving average crossover** | **Preço contra uma única SMA9**, com três fechamentos consecutivos acima para compra e abaixo para saída. | **Não implementada.** `SMA_CROSS@1` compara duas médias, não três fechamentos de preço do mesmo lado da SMA. Usar média curta de período 1 representaria preço versus média, mas ainda faltaria a confirmação de três barras. Não confundir esta estratégia com a 22. |
| **12** | **Outside bar strategy** | `H > H anterior` e `L < L anterior`, estritos; cor determina compra ou saída. | **Não implementada.** Não há detector e executor da barra externa. O rompimento de máxima de uma janela não exige o englobamento simultâneo da mínima anterior. |
| **13** | **Parabolic SAR strategy** | SAR com aceleração 0,02/0,02/0,20; nesta edição, mudança de lado confirmada no fechamento e execução na próxima abertura. | **Não implementada.** Não há indicador SAR nem estado de aceleração/extremo/reversão. ATR trailing não é Parabolic SAR. A comparação é com a adaptação por fechamento, não com ordens SAR nativas da plataforma. |
| **14** | **Pivot extension strategy** | Fundo 4/2 confirmado compra; topo 4/2 confirmado vende; ordem apenas após a confirmação das duas barras à direita. | **Não implementada.** `SWING_TRADING@1` usa extremos de janela anterior e reação ao suporte, sem pivô confirmado 4/2. Não implementa o atraso causal de confirmação nem o sinal de topo/fundo local. |
| **15** | **Pivot reversal strategy** | Topo 4/2 confirmado arma compra stop acima dele; fundo confirmado arma saída abaixo dele. Níveis persistentes e uma ativação por pivô/lado. | **Não implementada.** Faltam pivôs confirmados, memória dos níveis, controle de ativação e stop de entrada. Não equivale a vender na confirmação de qualquer topo nem ao Swing Trading atual. |
| **16** | **Price channel strategy** | Ordens stop nos próprios `HH20` e `LL20`, sem tick adicional; alcance intrabar com `>=` e `<=`. | **Não implementada.** Breakout possui máxima de janela, mas exige fechamento estritamente acima dela, usa filtro ATR e não mantém a ordem oposta no LL20. As linhas de faixa de Grid não constituem essa estratégia. |
| **17** | **Rob Booker — ADX breakout** | Adaptação do documento: 20 barras consecutivas de ADX14 < 25 formam caixa HH20/LL20; fora da consolidação, caixa congelada; cruzamento do fechamento nas bordas negocia. | **Não implementada.** Há ADX e filtros de regime, mas não contagem de consolidação, caixa específica congelada e cruzamentos correspondentes. `EMA_ADX_ATR@1` compra com ADX alto e EMAs; `GRID_ADX_ATR@1` negocia uma grade e desativa em rompimento. Nenhuma é essa adaptação. |
| **18** | **RSI strategy** | RSI14 Wilder cruza acima de 30 para comprar e abaixo de 70 para sair; mercado na abertura seguinte. | **Regra central implementada:** `RSI_REVERSION@1`, com `period=14`, `oversold="30"`, `overbought="70"`. Os cruzamentos e a suavização são compatíveis. Permanecem as diferenças gerais de aquecimento, custos, alocação e fechamento final. |
| **19** | **Stochastic slow strategy** | Estocástico14; K=SMA3(raw), D=SMA3(K). Compra no crossover K/D com K < 20; saída no crossunder com K > 80. | **Não implementada.** Não há raw %K, suavização K/D nem cruzamentos condicionados aos extremos. RSI não é substituto do estocástico. |
| **20** | **Supertrend strategy** | ATR10 Wilder × 3, bandas com continuidade e estado recursivo; negociação na mudança de estado. | **Não implementada.** `ATR_EXIT@1` calcula trailing de fechamento menos múltiplo do ATR, sem bandas e estado do Supertrend. Compartilhar ATR não torna as estratégias equivalentes. |
| **21** | **Technical ratings strategy** | Grupo MAs de 15 votos: 12 SMA/EMA, HMA9, VWMA20 e Ichimoku; limiares ±0,5. Stop de 3 ATR14, trailing ativa em +5 ATR e segue a 2 ATR, com ATR inicial congelado. | **Não implementada.** Não há rating médio de votos, HMA/VWMA/Ichimoku ou gestão específica. Combinações `all`/`any` usam consenso de sinais e filtros, não a média de 15 votos contínuos. O catálogo não implementa o grupo MAs descrito. |
| **22** | **Two moving averages crossover** | SMA9 cruza SMA18 para compra; cruzamento descendente para saída; mercado na abertura seguinte. | **Regra central implementada mediante configuração:** `SMA_CROSS@1` com `short_window=9`, `long_window=18`. O padrão atual é 9/21 e precisa ser alterado. `EMA_CROSS@1` e `TREND_FOLLOWING@1` não são substitutos exatos. Diferenças metodológicas gerais permanecem. |
| **23** | **Volatility expansion-close strategy** | Ordens stop em `C ± 0,75 × SMA(TR,5)`, calculadas no candle anterior; não exige fechar além do nível. | **Não implementada.** O ATR disponível usa Wilder, não SMA(TR,5); faltam essas referências de fechamento e os gatilhos stop. Breakout e ATR trailing possuem propósitos e execução diferentes. |

## 5. Como usar as duas regras já suportadas

No frontend conectado à API, selecionar a estratégia existente em “Novo processamento” e preencher os parâmetros. Não há uma tela própria com os 23 nomes desta referência.

**18 — RSI strategy:**

```json
{
  "strategy_id": "RSI_REVERSION@1",
  "parameters": {
    "period": 14,
    "oversold": "30",
    "overbought": "70"
  }
}
```

**22 — Two moving averages crossover:**

```json
{
  "strategy_id": "SMA_CROSS@1",
  "parameters": {
    "short_window": 9,
    "long_window": 18
  }
}
```

São corpos de criação de run, enviados a `/api/v1/sessions/{session_id}/runs`, conforme o contrato do projeto. Caixa e taxa pertencem à sessão; o passo de quantidade vem do instrumento. Esses parâmetros reproduzem a regra central, não todos os custos e convenções da edição histórica.

## 6. Divergências funcionais das correspondências parciais

### 6.1. Bollinger: venda na média, em vez de crossunder da banda superior

Em `components.bollinger_recovery`, a saída é `close >= mean`. No relatório de referência, a saída depende de o fechamento atravessar a banda superior de cima para baixo. São eventos distintos: uma operação pode ser encerrada pelo CandleLab muito antes do evento de referência.

Verificação direta da função real:

```text
banda inferior=90; média=100; banda superior=110
fechamento anterior=95; fechamento atual=105
CandleLab: sell=True, pois 105 >= 100
Referência: sem crossunder da banda superior
```

Além disso:

- A compra atual aceita anterior estritamente abaixo da banda e atual maior ou igual a ela. O crossover definido no pacote aceita anterior menor ou igual e exige atual estritamente acima. A igualdade nos limites pode alterar sinais.
- `MEAN_REVERSION@1` acrescenta filtro de ADX; `RSI_BOLLINGER@1` acrescenta recuperação de RSI. Nenhum filtro pertence às estratégias 02/03 desta edição.
- `BOLLINGER_RECOVERY@1`, o componente mais próximo sem esses filtros adicionais, ainda possui saída na média e stop percentual.
- O pacote usa ordens **stop** nas bandas na barra seguinte. O CandleLab gera uma operação a mercado na próxima abertura nesse componente. Ordem stop não é a ordem limitada usada pelo Grid.

Não se deve transportar automaticamente o critério de “retorno ao interior da banda” do tutorial anterior: esta referência define o evento como crossover da banda inferior, com semântica própria.

### 6.2. MACD: venda antecipada sem cruzamento do histograma

Em `components.macd_signal`, a saída ocorre quando `macd < signal` **ou** `macd < macd anterior`. A segunda condição não exige que o histograma tenha passado para negativo.

Verificação direta:

```text
barra anterior: MACD=5, sinal=2, histograma=+3
barra atual:    MACD=4, sinal=3, histograma=+1
CandleLab: sell=True, pois MACD caiu de 5 para 4
Referência 09: sem saída por cruzamento, pois histograma continua positivo
```

`MACD_SIGNAL@1` também tem o stop percentual genérico. `MACD_EMA_RSI@1` acrescenta condições de entrada que tornam a correspondência ainda menos direta. Não há parâmetro publicado que desligue apenas a saída por queda do MACD e preserve exclusivamente o cruzamento.

### 6.3. Momentum: fórmula, filtros, cancelamento e tipo de ordem diferentes

O relatório usa diferença absoluta de preço em 12 barras e sua aceleração. O CandleLab usa retorno percentual em cinco barras, EMA crescente e confirmação de volume. Mesmo com janela 12, a variação do ROC percentual pode ter sinal diferente da variação do momentum absoluto, porque seus denominadores mudam ao longo do tempo.

Na referência, deixar de cumprir a condição pode cancelar uma ordem pendente sem vender a posição. No CandleLab, queda do ROC já pode produzir venda. A referência arma compra em `H + tick` e saída em `L − tick`; o CandleLab executa a mercado na próxima abertura. Não é uma divergência resolvível apenas escolhendo outros períodos.

## 7. Diferenças gerais que impedem igualdade dos backtests

Estas diferenças também afetam RSI e SMA9/18, mesmo com regras centrais compatíveis.

| Aspecto | Edição histórica das 23 estratégias | CandleLab atual |
|---|---|---|
| Alocação normal | 95% do caixa por entrada | Motor Spot usa todo o caixa disponível, descontando taxa e arredondamento; DCA e Grid têm exceções próprias |
| Taxa | 0,10% em cada lado | Configurável na sessão; pode ser igualada, mas não basta para igualar custos |
| Spread/slippage | 0,05% adverso sobre o preço de referência por lado | Política de run registra `slippage="0"`; não há esse ajuste geral de preço |
| Quantidade | Passo assumido de 0,00001 BTC | Padrão do instrumento: 0,000001; configurável no backend |
| Tick de preço | 0,01 USDT para os gatilhos que o exigem | Sem campo geral de tick e sem ordens stop de entrada correspondentes |
| Mínimo de operação | 5 USDT | Motor verifica quantidade positiva, sem mínimo geral de notional de 5 USDT |
| Aquecimento | 240 candles sem ordens por trecho contínuo; busca trimestral usa histórico anterior | Aquecimento de cada indicador; não há política geral de 240 barras ou separação entre pré-aquecimento e início da sessão |
| Ordem stop de entrada | Gatilho por máxima/mínima intrabar, com tratamento de gap | Motor Spot tem mercado e limites usados por outros executores, sem ramo de execução de stop de entrada |
| Proteção | Stops/alvos intrabar, convenção conservadora de ambiguidade; alguns stops podem atuar no candle de entrada | Stops percentuais/ATR das estratégias do tutorial são observados no fechamento e executados na abertura seguinte |
| Trailing | Regras específicas, como máxima e ATR congelado em Technical Ratings | `ATR_EXIT@1` usa fechamento e ATR corrente; não implementa a gestão de Technical Ratings |
| Lacunas | Liquida no primeiro preço posterior, reinicializa indicadores e exige novo aquecimento | Parser rejeita lacunas; não simula essa política de retomada |
| Fim da amostra | Liquidação contábil com custos, separada das saídas naturais | Mantém posição aberta e calcula P&L não realizado ao último fechamento |
| Busca de exemplo | Sessões trimestrais independentes e seleção da última saída natural lucrativa | Não há essa busca automática nem distinção equivalente de seleção de vencedores |
| Precisão | Script documental usa NumPy/Pandas e ponto flutuante | Motor e indicadores usam Decimal e contextos explícitos |

A convenção Spot de não abrir posição vendida e a execução de **ordens a mercado** na abertura seguinte são compatíveis em princípio. O quadro identifica as diferenças restantes, sem afirmar que toda decisão do CandleLab seja defeituosa: muitas são políticas de simulação de outro escopo.

### 7.1. Inicialização das EMAs e do ATR

A metodologia do pacote declara EMA com semente no primeiro valor. `indicators.MovingAverage` do CandleLab inicializa EMA pela SMA da janela. Isso se propaga a MACD e a outros indicadores baseados em EMA.

Exemplo confirmado ao executar a classe real com janela 3 e preços 10, 20, 30:

```text
Metodologia do pacote: 10, 15, 22,5
CandleLab:            null, null, 20
```

No ATR, o pacote começa o True Range com `H − L` na primeira barra. `Volatility.update` do CandleLab retorna sem inserir TR no primeiro candle. O primeiro ATR válido ocorre uma observação depois. A inicialização do ADX também deve ser comparada antes de reutilizar o cálculo para a estratégia 17. Compatibilidade de nome e período não garante igualdade numérica nas séries.

Para RSI14, ambas as implementações usam ganhos/perdas a partir das variações de fechamento e suavização de Wilder; não foi identificada uma divergência central da regra de cruzamento na amostra verificada.

## 8. Importação dos dados do relatório

**Os 23 arquivos individuais `data/NN-…-klines.json` foram aceitos pelo parser atual** com intervalo `1h`. Isso comprova compatibilidade estrutural dos candles dos exemplos, não implementação das 23 estratégias.

**O histórico completo não pode ser importado diretamente sem tratamento.** A verificação do arquivo `data/BTCUSDT-1h-historico-klines.json.gz`, após descompactação em memória, encontrou:

- **81.149 candles**.
- **29 lacunas** de abertura em relação à sequência horária contínua.
- **57 linhas cujo timestamp de fechamento não corresponde exatamente a `open_time_ms + 3.599.999`**, critério exigido pelo parser.
- A primeira rejeição ocorre no **índice 491, contado a partir de zero**, por incompatibilidade do fechamento, antes de a validação alcançar a primeira lacuna entre os índices 491 e 492.

Exemplo da primeira incompatibilidade:

```text
open_time_ms = 1504710000000
close_time_ms preservado no histórico = 1504713600000
close_time_ms exigido pelo parser     = 1504713599999
Erro: Timestamps não correspondem ao intervalo alinhado UTC.
```

Uma verificação separada com duas linhas válidas em torno de outra lacuna confirmou a rejeição `Lacuna entre candles.`. Assim, normalizar apenas fechamentos não resolve a continuidade. Não foi feita qualquer correção ou preenchimento artificial dos dados de origem nesta auditoria.

O pacote disponibiliza o histórico em gzip, enquanto o fluxo atual de upload espera JSON; descompactá-lo é uma etapa necessária, mas insuficiente. Para reproduzir o estudo, seria necessário definir suporte a trechos e uma política explícita para timestamps excepcionais, preservando os valores originais e sua proveniência.

Importar apenas a janela curta do exemplo também pode produzir sinais diferentes: o relatório calcula suas séries com histórico anterior e aquecimento, ao passo que o CandleLab reinicia indicadores no início do dataset importado. Aceitação estrutural não implica a mesma inicialização da sessão de referência.

## 9. Situação do frontend

O frontend não contém outro motor financeiro independente que complete as estratégias ausentes. Em modo conectado, consulta o catálogo da API, apresenta parâmetros e limitações, envia a configuração e exibe séries/eventos devolvidos pelo processamento.

- `RSI_REVERSION@1` e `SMA_CROSS@1` podem ser selecionados e parametrizados com o formulário existente.
- As quatro correspondências parciais estão acessíveis pelos nomes atuais, como Recuperação Bollinger, Sinal MACD e Momentum; isso não constitui publicação dos executores específicos 02/03/09/10.
- Combinações livres só unem os componentes disponíveis. Não acrescentam contadores, pivôs, SAR, Supertrend, rating ou ordens stop ainda inexistentes.
- Não foi encontrado um importador de scripts Pine, um registro próprio destas 23 estratégias ou uma chamada ao script de geração do pacote documental.
- Com `VITE_DEMO_MODE=true`, o MSW produz séries e eventos ilustrativos. Os marcadores desse modo não validam as regras financeiras nem tornam disponíveis as estratégias ausentes.

Para expandir a cobertura, a principal implementação precisa ocorrer no domínio/motor da API. O formulário genérico pode aproveitar os novos schemas, mas descrições, unidades, indicadores e apresentação gráfica também precisam de verificação para cada novo executor.

## 10. Verificações realizadas

### 10.1. Auditoria direcionada: oito verificações passaram

Foi criado e executado um arquivo temporário de auditoria em `/tmp`, importando as classes e funções reais da API. As verificações cobriram:

1. Inventário real de 34 itens do catálogo.
2. `SMA_CROSS@1` em 9/18 sobre os **70 candles** do exemplo 22: sinais comparados com cálculo independente das duas SMAs, com **dois eventos de cruzamento**.
3. `RSI_REVERSION@1` sobre os **92 candles** do exemplo 18: RSI e sinais comparados com cálculo independente de Wilder, com **dois eventos de cruzamento**.
4. Saída antecipada do MACD sem histograma negativo, reproduzida na função real.
5. Saída Bollinger na média sem crossunder da banda superior, reproduzida na função real.
6. Diferença de semente da EMA, reproduzida na classe real.
7. Rejeição do histórico completo e, separadamente, de lacuna entre linhas válidas.
8. Aceitação estrutural dos 23 arquivos individuais de klines pelo parser.

Os testes de RSI e SMA reinicializaram ambos os cálculos no começo da respectiva janela local. Demonstram a correspondência da regra, **não** a reprodução dos indicadores pré-aquecidos ou dos lucros do estudo completo.

### 10.2. Testes existentes da API: 20 passaram

Executado no diretório de `candlelab-api`, sem gravar bytecode ou cache no projeto:

```bash
PYTHONDONTWRITEBYTECODE=1 PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 \
  .venv/bin/python -m pytest tests/test_engine.py -q -p no:cacheprovider
```

Resultado: **20 testes passaram**, com um aviso de depreciação do Starlette/AnyIO. A suíte verifica cruzamentos, RSI, confirmação, parâmetros inválidos, execução na abertura seguinte, taxas, reconciliação e causalidade. Não é uma suíte de paridade das 23 estratégias.

### 10.3. Testes existentes do frontend: cinco passaram

Executado `src/test/newRun.test.tsx`: **cinco testes passaram**, cobrindo seleção, busca, apresentação e preservação dos parâmetros no fluxo de novo processamento. Foi usada uma configuração temporária equivalente à do projeto, com cache em `/tmp`, por o repositório vizinho estar disponível somente para leitura. Os testes usam mocks; não demonstram integração financeira com um backend publicado.

No total desta rodada, **33 verificações passaram**: oito direcionadas, 20 da API e cinco do frontend. Não foram executados o backtest integral das 23 pelo motor CandleLab, testes com serviços reais ou ordens em exchanges. Não foi feita auditoria de igualdade com os scripts atuais do site TradingView; a comparação foi com o conteúdo local fornecido.

## 11. Pendências recomendadas por etapa

1. **Preservar as correspondências já suportadas:** cadastrar configurações identificáveis para RSI14/30/70 e SMA9/18, deixando explícita a política de execução do CandleLab.
2. **Criar versões específicas das quatro correspondências parciais:** Bollinger com saída superior e ordens stop; direção da variante 03; MACD com saída exclusivamente pelo cruzamento; Momentum absoluto/aceleração com cancelamento e gatilhos próprios. Evitar alterar silenciosamente estratégias do tutorial anterior.
3. **Completar o motor necessário à referência:** ordens stop de entrada, tick, alocação de 95%, slippage, mínimo de notional, regras de ambiguidade, pré-aquecimento e liquidação final configuráveis. Greedy requer ainda pirâmide e controles diários.
4. **Implementar as 17 regras ausentes:** começar pelas regras de candles e confirmações; seguir para canais e pivôs; depois indicadores recursivos, rating e gestões específicas, com identificação e parâmetros próprios no catálogo.
5. **Definir compatibilidade de dados históricos:** tratar timestamps excepcionais e trechos descontínuos com proveniência preservada; não inventar candles para forçar aceitação.
6. **Validar paridade por camadas:** primeiro indicadores e condições, depois ordens e fills, por fim taxas, patrimônio e seleção de sessões. Só declarar igualdade de resultados quando todas as camadas usarem a mesma metodologia.
