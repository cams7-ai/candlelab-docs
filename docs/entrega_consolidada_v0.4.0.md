# Entrega consolidada — CandleLab 0.4.0

> **Referência histórica.** A interface local 0.5.0 foi atualizada em 26/12/2026.
> Consulte [listas, parâmetros e exportação PDF](interface_listas_parametros_pdf.md)
> para os controles atuais, incluindo a remoção de Exportar PDF do topo do gráfico.

Atualização do catálogo e reuso: **09/12/2026**. Entrega inicial: **26/11/2026**. Escopo: código local de `candlelab-api` e `candlelab-web`, comparado às **127 fichas de indicadores e 23 fichas de estratégias** dos relatórios. Esta entrega substitui as listas de pendências técnicas das etapas anteriores, que ficam como histórico. Não inclui commit ou deploy.

## Fechamento complementar

Veja o [fechamento das pendências](fechamento_pendencias_v0.4.0.md): mock identificado, tabela Ratings MTF, recortes auxiliares automáticos e MongoDB original validado. Evidências e contagens abaixo da entrega inicial permanecem históricas quando indicadas.

## Atualização dos fluxos de fontes — 10/12/2026

**Fluxo de fontes atualizado em 10/12/2026:** A interface de `OPEN_INTEREST@1` abre em **Carregar fonte → Buscar na Binance Futures**, com símbolo vinculado à sessão, intervalo das observações e início/fim em UTC editáveis dentro do período da sessão. A consulta oficial usa `https://fapi.binance.com/futures/data/openInterestHist`, com paginação automática e disponibilidade nos últimos 30 dias. **Enviar JSON** e a biblioteca persistente continuam disponíveis para históricos preservados. A demonstração usa o seletor **Fonte da consulta**, com a opção **Demonstração — reprodução histórica 074**; ambiente e rota antigos permanecem para testes e compatibilidade. `ANALYST_PRICE_TARGET@1` continua com importação JSON, fonte de demonstração de consenso e exemplo local; a Binance Futures não fornece consenso de analistas. Consulte o [guia de fontes auxiliares](fontes_auxiliares_indicadores.md) e os [resultados e evidências](validacao_fontes_mockoon_v0.4.0.md). Os anexos e fórmulas do relatório foram preservados.

## Resultado e contagem correta

- **127/127 fichas têm suporte em código**, incluindo cálculos, adaptações, apresentações e contratos de importação. Nenhuma ficha ficou sem caminho técnico específico.
- **126 fichas podem ser exercitadas com os dados/referências disponíveis e suas convenções locais**. A ficha **083 — Price target** tem importação, validação e apresentação, mas **continua sem consenso real de analistas no pacote**. Seu estado padrão é indisponível, com valores nulos e diagnóstico; não é uma previsão produzida por OHLCV.
- **23/23 fichas de estratégias têm executores**. Ratings ganhou uma segunda versão; as duas versões da mesma ficha não contam como duas estratégias do relatório.
- Catálogo atual: **126 registros canônicos**, **16 aliases de compatibilidade** fora do catálogo e **56 estratégias/componentes canônicos**, além de **oito aliases de estratégias**. As 127 fichas e as 23 fichas de estratégias permanecem as mesmas; aliases e fichas não são registros adicionais.
- Suporte em código não certifica igualdade integral com built-ins proprietários. Aproximações e adaptações dos documentos de origem continuam identificadas abaixo.

## Consolidação atual dos indicadores

`GET /api/v1/indicators` publica `INDICATORS@2`, com canônicos em `items` e nomes antigos em `aliases`. A descrição de cada seleção, inclusive histórica, está em `GET /api/v1/indicators/{indicator_id}`. A [refatoração dos indicadores](refatoracao_v0.4.0.md#indicadores-unificados-e-compatibilidade) registra os 16 redirecionamentos, modos fixados, políticas de acumulação e normalização reversível da persistência.

Os cálculos compartilhados foram consolidados após revisão dos 46 módulos. A regressão do catálogo inteiro verificou 852 cenários sobre 126 registros e 16 aliases; a suíte da etapa de indicadores, em 08/12/2026, passou com **4.390 testes**, **17 ignorados** e **15 integrações reais** aprovadas. A base local conferida preservou 52 análises e suas séries, incluindo oito projeções comparadas em 2.928 candles. Nenhum anexo histórico foi recalculado nesta atualização documental. A consolidação posterior das estratégias, em 09/12/2026, passou com **4.826 testes da API**, **19 ignorados**, **17 integrações reais** e **590 testes da interface**, com dois ignorados. TypeScript e builds conectado/demo passaram. A conferência por hash preservou os 82 processamentos e 172.188 registros de séries da base local, incluindo dois processamentos com os IDs antigos de estratégias.

## Consolidação das estratégias — 09/12/2026

O catálogo `STRATEGIES@2` lista 56 registros canônicos e publica oito aliases fora de `items`. Bollinger Directed reutiliza Bollinger Stop; Price Channel reutiliza Channel Breakout com janela 20 e tick zero. Os 64 contratos anteriores continuam válidos, incluindo eventos e configurações salvas. A [tabela de aliases de estratégias](refatoracao_v0.4.0.md#estratégias-unificadas-e-compatibilidade) explica os defaults, as diferenças preservadas e a auditoria. Os registros persistidos não foram reescritos. As cinco famílias de regras corrigidas e Technical Ratings publicam somente @2; os seis IDs @1 são aliases com políticas históricas fixadas, preservando schemas, componentes, sinais e idempotência. As oito compatibilidades não são registros adicionais no catálogo.

A revisão complementar de 09/12/2026 centralizou os contadores de confirmações e os sinais de RSI em `strategy_rules.py`. **446 testes direcionados** passaram, incluindo 146 execuções financeiras congeladas e 15 casos novos de limites, valores ausentes e nomes de saídas. Aquecimento, validações, eventos e resultados históricos permanecem preservados; as referências numéricas não foram regeneradas. A suíte completa citada acima inclui a consolidação posterior dos cálculos de risco e execução.

A consolidação dos cálculos de risco e execução passou na suíte completa com **4.826 testes aprovados e 19 ignorados**, além de **17 integrações reais MongoDB/Redis** em bancos temporários isolados. Foram preservadas exatamente 240 execuções adicionais congeladas antes da extração e as 146 referências financeiras anteriores. A auditoria estrutural revisou 26 módulos sem blocos repetidos pelos critérios publicados; eventos, ordens, custos, relógios e políticas históricas permanecem preservados.

Os nomes de referência das estratégias no catálogo e nos aliases são publicados sem o sufixo `· relatório NN`, inclusive no demo. Identificadores e números das fichas continuam preservados; nomes de configurações salvas pelo usuário permanecem como cadastrados.

## Pendências técnicas tratadas nesta entrega

| Frente | Resultado |
|---|---|
| Amplitude 003/004/035 | A/D line, A/D ratio e CVI; universo fixo declarado, timestamps exatos e volumes cotados USDT. |
| Lua 063 | Efemérides Astronomy Engine 2.1.19, ângulo/iluminação na abertura UTC e eventos astronômicos dentro do candle publicados no fechamento. |
| Open interest 074 | Importação, biblioteca persistente e aba Buscar na Binance Futures com intervalo e datas UTC; reprodução histórica 074 disponível no seletor Fonte da consulta, com identificação de demonstração. Última observação dentro do candle, sem preenchimento de lacunas. |
| Price target 083 | Consenso importável e biblioteca persistente; exemplo Mockoon e botão local explicitamente fictícios. Publicação/horizonte/moeda/fonte/URL, as-of, expiração e indisponibilidade quando vazio preservados. |
| Fontes comparativas | Seleção de datasets carregados para correlação e amplitude, snapshots congelados e proveniência persistida. |
| Ratings | 15 médias + 11 osciladores, grupos `all`, `mas` e `oscillators`; média de grupos com pesos iguais. Versão antiga preservada. |
| Variantes | Seis métodos de pivôs por calendário; VWAP/TWAP com fontes e âncoras; ribbon SMA/EMA/WMA/SMMA/VWMA; correlação de preços ou retornos. |
| Execução comum | Contrato opcional `UNIFORM_SPOT@1` com custos, alocação, stop, alvo, política final e uma posição sem pirâmide. |
| Intrabarras | Dataset 1m vinculado por símbolo, cobertura e reconstrução OHLC exatas; execução ordenada e hash da fonte persistido. |
| Composição | `ORDER_COMBINATION@1` combina sinais/intenções de ordens; conflitos explícitos, sem escolher preço arbitrário. Exige contrato comum na API. |
| Trimestres | Sessões UTC independentes, carteira e indicadores reiniciados, liquidação final e idempotência; recortes parciais identificados. |
| Gráficos | Geometria retrospectiva, nuvem/Chikou e Alligator deslocados, ribbons, gaps, fases lunares, OHLC de volume, sazonalidade e caixas UTC com Heikin Ashi visual. |
| PDF | Exportação adicional da visualização atual, incluindo desenhos; PDF do processamento continua disponível. |
| Reutilização | Validação de fontes centralizada; gráfico causal separado da cena retrospectiva; motor financeiro comum opcional e cálculos versionados. |

## Uso e contratos

Em **Novo processamento → Análise de indicadores**, selecione os indicadores. Para amplitude/correlação, a seção de fontes fica aberta, com seleção de dataset e botão **Carregar fonte** para buscar candles na Binance ou enviar JSON. O JSON de comparação fica nas configurações avançadas. As fontes devem usar o mesmo intervalo e cobrir os horários da sessão; datasets com cobertura maior são recortados pelo servidor. O pedido inclui `dataset_sources: {chave_do_indicador: {SIMBOLO: dataset_id}}`; a API valida e congela os dados antes de enfileirar. Não combine fonte vinculada com JSON manual preenchido.

Snapshots externos usam strings decimais. Amplitude: `[{open_time_ms, close_time_ms, assets: {BTCUSDT: {close, quote_volume}, ...}}]`, com exatamente o universo declarado em todas as barras. OI: `[{observed_at_ms, quantity, value_usdt}]`, além de `source` e `contract_symbol`. Consenso: `[{published_at_ms, horizon_end_ms, symbol, currency, low, mean, high, analyst_count, provider, source_url}]`, com URL HTTPS e `low <= mean <= high`. A moeda USD é apresentada separadamente de USDT, sem conversão implícita. A aquisição de OI real está disponível pela Binance USD-M Futures para os últimos 30 dias; períodos anteriores exigem JSON histórico. As fontes de OI e consenso podem ser importadas e reutilizadas pela biblioteca persistente. O Open Interest oficial não requer configuração de Mockoon. `CANDLELAB_OPEN_INTEREST_MOCK_URL` permanece apenas para a rota legada de testes; `CANDLELAB_ANALYST_MOCK_URL` configura o consenso fictício ainda disponível na interface. Consenso real de analistas continua dependendo de importação; o exemplo não o fornece.

No backtest, marque **Usar contrato comum de execução Spot** para configurar o perfil. O pedido `execution` contém `contract`, `slippage_bps`, `min_notional`, `allocation_pct`, `stop_loss_pct`, `take_profit_pct`, `end_policy` e, opcionalmente, `intrabar_dataset_id`. Custos/proteções desse perfil substituem os controles financeiros da estratégia escolhida. Os defaults são 5 bps, nocional 5, alocação 95%, stop/alvo desativados e liquidação final. A comissão da sessão continua aplicada. Sem `execution`, contratos históricos conservam sua semântica.

A fonte intrabar deve ser de 1m e cobrir exatamente o principal, que deve ter duração maior e múltipla de 1m. Ordens são decididas no fechamento principal e executadas nas barras seguintes; slippage adverso, limite respeitado e stop prioritário quando stop/alvo concorrem sem trajetória conhecida. A sequência de minutos resolve ambiguidades entre minutos, **não revela a trajetória dentro de um minuto**. O dataset intrabar usado por um processamento fica protegido contra exclusão.

A composição aceita 2–8 membros em `members_json`, com regras `all`/`any`. Intenções incompatíveis resultam em `ORDER_CONFLICT`; estratégias que exigem execução atômica multiativos conservam seu contrato próprio. O perfil comum não replica a pirâmide específica da Greedy: use a execução histórica dessa estratégia quando esse comportamento for desejado.

A opção de sessões trimestrais usa `POST /api/v1/sessions/{id}/quarterly-runs` com `Idempotency-Key`. Cada sessão filha recebe o mesmo capital inicial, recorte e snapshots próprios, com liquidação obrigatória. Combinações salvas compatíveis são aceitas. Fontes auxiliares agora são validadas integralmente e recortadas automaticamente, inclusive em combinações salvas/aninhadas. Motores especializados conservam seus contratos e recebem liquidação terminal explícita.

No gráfico, ative **Desenhos retrospectivos**, selecione o período das caixas e, se desejado, **Heikin Ashi**. **Ver projeções** abre espaço à direita sem inventar candles. Esses desenhos não alteram sinais, carteira nem séries exportadas em CSV/JSON. **Exportar PDF da visualização** captura o painel atual; o PDF financeiro tem finalidade distinta.

## Divergências e limites que continuam explícitos

1. O laboratório simula **Spot comprado**. Não implementa vendas a descoberto, funding/liquidação de derivativos ou execução em bolsa. OI Futures é contexto externo separado do preço Spot.
2. Price Target permite importação real e agora oferece mock explicitamente fictício solicitado pelo usuário. Consenso real não foi fornecido; o mock não o substitui.
3. O universo de amplitude padrão tem BTC/ETH/BNB/SOL/XRP contra USDT; não representa todos os ativos da Binance. O usuário pode declarar outro universo compatível de 2–100 símbolos.
4. Auto Fib/Pitchfork/Trendlines, Auto Key Levels, Woodies, Chop Zone e outros itens classificados como aproximação/adaptação na referência mantêm regras locais documentadas. Seleção proprietária de âncoras e aspecto visual nativo não são certificados.
5. O alias `TECHNICAL_RATINGS_MA@1`/estratégia @1 conservam o voto Ichimoku não deslocado do anexo, cujo encadeamento fica neutro. **@2 usa a nuvem publicada na barra atual, formada 26 barras antes**, tornando o voto alcançável sem informação futura. Tendências de Stoch RSI/Bull Bear usam EMA50 explicitamente; a definição textual pública não fixa esse estimador. A tabela simultânea agora está disponível em `TECHNICAL_RATINGS_MTF@1`, usando candles superiores UTC confirmados.
6. Pivôs e divergências continuam disponíveis somente após confirmação. Desenhos retrospectivos podem remontar ao extremo histórico; a última perna Zigzag é revisável e não constitui sinal antecipado.
7. Indicadores isolados não definem ordens automaticamente. Disponibilizar os 127 estudos não cria 127 estratégias de trading nem os injeta indiscriminadamente nas 23 regras.
8. Séries contínuas, aquecimento, lacunas nulas e limites de payload permanecem validados; não se fabricam dados para completar fontes ausentes. Gráficos se limitam aos dados carregados e à escala visível.

Esses limites são características e dependências declaradas, não tarefas de implementação silenciosamente consideradas concluídas. Paridade integral com TradingView e fornecimento comercial de consenso exigem referências/dados adicionais.

## Cobertura das 127 fichas

`Suporte` inclui cálculo/adaptação/visualização conforme a ficha; `Fonte ausente` identifica a dependência de dados remanescente. A natureza é a classificação do relatório de referência, não uma certificação do built-in.

| Nº | Indicador | Implementação específica | Natureza na referência | Estado / divergência |
|---|---|---|---|---|
| 001 | 24-hour volume | `VOLUME_24H@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 002 | Accumulation/distribution | `ADL@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 003 | Advance-decline line | `BREADTH_LINE@1` | Universo real definido: 5 pares Binance Spot | Suporte — Universo explícito e sincronizado; acumulador reinicia por execução. |
| 004 | Advance-decline ratio | `BREADTH_RATIO@1` | Universo real definido: 5 pares Binance Spot | Suporte — Sem baixas, razão nula; estáveis excluídos. |
| 005 | Advance-decline ratio (bars) | `ADVANCE_DECLINE_BARS@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 006 | Amplitude média diária | `DAILY_ADR@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 007 | Amplitude média verdadeira | `ATR@2` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 008 | Arnaud Legoux moving average | `ALMA@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 009 | Aroon | `AROON@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 010 | Aroon oscillator | `AROON@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 011 | Auto fib extension | `PIVOT_FIB_EXTENSION@1` | Adaptação explícita sobre dados reais | Suporte — Adaptação/aproximação declarada na referência; sem certificação do algoritmo nativo. |
| 012 | Auto fib retracement | `PIVOT_FIB_RETRACEMENT@1` | Adaptação explícita sobre dados reais | Suporte — Adaptação/aproximação declarada na referência; sem certificação do algoritmo nativo. |
| 013 | Auto key levels - BETA | `PRIOR_DAY_VOLUME_PROFILE@1` | Aproximação sobre dados reais | Suporte — Adaptação/aproximação declarada na referência; sem certificação do algoritmo nativo. |
| 014 | Auto pitchfork | `PIVOT_PITCHFORK@1` | Adaptação explícita sobre dados reais | Suporte — Adaptação/aproximação declarada na referência; sem certificação do algoritmo nativo. |
| 015 | Auto trendlines - BETA | `PIVOT_TRENDLINE@1` | Adaptação explícita sobre dados reais | Suporte — Adaptação/aproximação declarada na referência; sem certificação do algoritmo nativo. |
| 016 | Average directional index | `DMI@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 017 | Awesome oscillator | `AWESOME_OSCILLATOR@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 018 | Balance of power | `BALANCE_OF_POWER@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 019 | Bandas de Bollinger | `BOLLINGER@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 020 | Bandas de Bollinger %B | `BOLLINGER_METRICS@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 021 | Barras de Bollinger | `web:src/bollingerBars.ts` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 022 | BBTrend | `BBTREND@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 023 | CCI Woodies | `WOODIES_CCI@1` | Aproximação sobre dados reais | Suporte — Adaptação/aproximação declarada na referência; sem certificação do algoritmo nativo. |
| 024 | Chaikin money flow | `CMF@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 025 | Chaikin oscillator | `CHAIKIN_OSCILLATOR@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 026 | Chande Kroll stop | `CHANDE_KROLL@1` | Aproximação sobre dados reais | Suporte — Adaptação/aproximação declarada na referência; sem certificação do algoritmo nativo. |
| 027 | Chande momentum oscillator | `CMO@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 028 | Chandelier exit | `CHANDELIER_EXIT@1` | Aproximação sobre dados reais | Suporte — Adaptação/aproximação declarada na referência; sem certificação do algoritmo nativo. |
| 029 | Chop zone | `CHOP_ZONE@1` | Adaptação explícita sobre dados reais | Suporte — Adaptação/aproximação declarada na referência; sem certificação do algoritmo nativo. |
| 030 | Choppiness index | `CHOPPINESS@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 031 | Commodity channel index | `CCI@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 032 | Coppock curve | `COPPOCK@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 033 | Correlation coefficient | `CORRELATION@2` | Cálculo sobre dados reais | Suporte — CORRELATION@2: mode=returns reproduz a referência de retornos; mode=prices usa preços. Snapshot sincronizado ou fonte por dataset. |
| 034 | Cumulative volume delta | `CVD_INTRABAR@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 035 | Cumulative volume index | `BREADTH_CVI@1` | Universo real definido: 5 pares Binance Spot | Suporte — Volume cotado USDT; universo explícito, não toda a bolsa. |
| 036 | Detrended price oscillator | `DPO@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 037 | Donchian channels | `DONCHIAN@3` | Cálculo sobre dados reais | Suporte — DONCHIAN@3: including_current inclui o candle atual; previous_candles usa somente candles anteriores. O exemplo usa including_current. |
| 038 | Double exponential moving average | `DEMA@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 039 | Ease of movement | `EASE_OF_MOVEMENT@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 040 | Elder's force index | `ELDER_FORCE@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 041 | Envelope | `ENVELOPE@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 042 | Estocástico | `STOCHASTIC@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 043 | Exponential moving average | `EMA@3` | Cálculo sobre dados reais | Suporte — EMA@3: first_close no exemplo; sma_seed preserva a inicialização da variante histórica @1. |
| 044 | Fisher transform | `FISHER@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 045 | Força Altista Baixista | `BULL_BEAR_POWER@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 046 | Gaps | `RANGE_GAPS@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 047 | Historical volatility | `HISTORICAL_VOLATILITY@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 048 | Hull moving average | `HMA@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 049 | IFR de Connors | `CONNORS_RSI@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 050 | Intervalo percentual de Williams | `WILLIAMS_R@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 051 | Kaufman's adaptive moving average | `KAMA@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 052 | Keltner channels | `KELTNER@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 053 | Klinger oscillator | `KLINGER@1` | Adaptação explícita sobre dados reais | Suporte — Adaptação/aproximação declarada na referência; sem certificação do algoritmo nativo. |
| 054 | Know sure thing | `KST@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 055 | Largura da Banda de Bollinger | `BOLLINGER_METRICS@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 056 | Least squares moving average | `LSMA@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 057 | Linear regression channel | `ROLLING_REGRESSION_CHANNEL@1` | Visualização retrospectiva sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 058 | Mass index | `MASS_INDEX@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 059 | McGinley dynamic | `MCGINLEY@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 060 | Mediana | `MEDIAN_BANDS@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 061 | Momentum | `MOMENTUM@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 062 | Money flow index | `MFI@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 063 | Moon phases | `MOON_PHASES@1` | Calendário lunar calculado pelas datas UTC reais | Suporte — Astronomy Engine 2.1.19; eventos publicados no fechamento do candle que contém o instante. |
| 064 | Moving average crossover | `MA_CROSS@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 065 | Moving average ribbon | `MA_RIBBON@2` | Cálculo sobre dados reais | Suporte — MA_RIBBON@2 seleciona SMA/EMA/WMA/SMMA/VWMA. O alias MA_RIBBON@1 preserva a soma completa da janela; apenas average_type=sma não garante os mesmos arredondamentos. |
| 066 | Multi-time period charts | `web:src/periodBoxes.ts` | Visualização retrospectiva sobre dados reais | Suporte — Caixas UTC dia/semana/mês/trimestre/ano; Heikin Ashi apenas visual. |
| 067 | Média móvel convergente e divergente | `MACD@3` | Cálculo sobre dados reais | Suporte — MACD@3: first_close no exemplo; sma_seed preserva o aquecimento histórico @1. Períodos e saídas são explícitos. |
| 068 | Média móvel ponderada por volume | `VWMA@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 069 | Média Móvel Tripla (TRIX) | `TRIX@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 070 | Negative volume index | `NVI@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 071 | Net volume | `NET_VOLUME@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 072 | Nuvem Ichimoku | `ICHIMOKU@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 073 | On-balance volume | `OBV@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 074 | Open interest | `OPEN_INTEREST@1` | Exemplo real de futuros · separado do mercado Spot | Suporte — Biblioteca e aquisição Binance USD-M Futures dos últimos 30 dias; importação histórica e aba oficial com intervalo/datas UTC; reprodução histórica 074 pelo seletor Fonte da consulta. Última observação dentro da barra, sem preenchimento de lacunas. |
| 075 | Percentage volume oscillator | `PVO@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 076 | Performance | `PERFORMANCE@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 077 | Pivot points high low | `PIVOTS@1` | Adaptação explícita sobre dados reais | Suporte — Adaptação/aproximação declarada na referência; sem certificação do algoritmo nativo. |
| 078 | Pivot points standard | `PIVOTS_STANDARD@2` | Cálculo sobre dados reais | Suporte — PIVOTS_STANDARD@2 reúne métodos e calendários. O alias @1 fixa traditional/day e projeta pivot/r1/s1. |
| 079 | Positive volume index | `PVI@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 080 | Preço médio ponderado por volume | `ANCHORED_VWAP@3` | Cálculo sobre dados reais | Suporte — ANCHORED_VWAP@3 reúne fontes e âncoras; o alias @1 preserva anchor=dataset/source=hlc3 e a validação temporal histórica. |
| 081 | Price momentum oscillator | `PMO@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 082 | Price oscillator | `PPO@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 083 | Price target | `ANALYST_PRICE_TARGET@1` | Consenso de analistas não disponível neste estudo | Fonte real ausente no estudo — Importação e biblioteca disponíveis; exemplo Mockoon fictício para teste. Consenso real não fornecido. Vazio produz null e diagnóstico. |
| 084 | Price-volume trend | `PVT@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 085 | Pring's special K | `SPECIAL_K@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 086 | Rank correlation index | `RCI@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 087 | Rate of change | `ROC@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 088 | RCI ribbon | `RCI_RIBBON@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 089 | Relative strength index | `RSI@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 090 | Relative vigor index | `RELATIVE_VIGOR@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 091 | Relative volatility index | `RELATIVE_VOLATILITY@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 092 | Relative volume at time | `RELATIVE_VOLUME_TIME@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 093 | Rob Booker - intraday pivot points | `UTC_BLOCK_PIVOT@1` | Adaptação explícita sobre dados reais | Suporte — Adaptação/aproximação declarada na referência; sem certificação do algoritmo nativo. |
| 094 | Rob Booker - Knoxville divergence | `KNOXVILLE_DIVERGENCE@1` | Adaptação explícita sobre dados reais | Suporte — Adaptação/aproximação declarada na referência; sem certificação do algoritmo nativo. |
| 095 | Rob Booker - missed pivot points | `MISSED_PIVOT@1` | Adaptação explícita sobre dados reais | Suporte — Adaptação/aproximação declarada na referência; sem certificação do algoritmo nativo. |
| 096 | Rob Booker - reversal | `ROB_BOOKER_REVERSAL@1` | Adaptação explícita sobre dados reais | Suporte — Adaptação/aproximação declarada na referência; sem certificação do algoritmo nativo. |
| 097 | Rob Booker - Ziv ghost pivots | `DEVELOPING_PIVOT@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 098 | RSI divergence indicator | `RSI_DIVERGENCE@1` | Adaptação explícita sobre dados reais | Suporte — Adaptação/aproximação declarada na referência; sem certificação do algoritmo nativo. |
| 099 | RSI Estocástico | `STOCH_RSI@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 100 | SAR Parabólico | `PARABOLIC_SAR@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 101 | Sazonalidade | `SEASONALITY_MONTH@1`, `SEASONALITY_CALENDAR@1` | Cálculo sobre dados reais | Suporte — Tabela e barras mensais; exige histórico suficiente. |
| 102 | Simple moving average | `SMA@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 103 | SMI ergodic indicator | `SMI_ERGODIC@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 104 | SMI ergodic oscillator | `SMI_ERGODIC@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 105 | Smoothed moving average | `SMMA@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 106 | Stochastic momentum index | `STOCHASTIC_MOMENTUM@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 107 | Supertrend | `SUPERTREND@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 108 | Technical ratings | `TECHNICAL_RATINGS@3`, `TECHNICAL_RATINGS_MTF@1` | Technical Ratings · opção Médias (15 componentes) | Suporte — TECHNICAL_RATINGS@3: group=mas/ma_rules=unshifted_cloud para o grupo histórico; confirmed_cloud para regras anteriores @2. O alias MA@1 mantém somente os 15 votos de médias. MTF@1 é outro estudo, com intervalos UTC confirmados. |
| 109 | Time-weighted average price | `TWAP@2` | Cálculo sobre dados reais | Suporte — TWAP@2 reúne fontes e âncoras. O alias DAILY_TWAP@1 preserva pesos unitários por candle e somente value; a configuração pública day/ohlc4 mantém a ponderação por duração do contrato canônico. |
| 110 | Trading sessions | `UTC_SESSIONS@1` | Recorte horário ilustrativo sobre preços reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 111 | Trend strength index | `TREND_STRENGTH@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 112 | Triple exponential moving average | `TEMA@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 113 | True strength index | `TRUE_STRENGTH@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 114 | Ulcer index | `ULCER_INDEX@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 115 | Ultimate oscillator | `ULTIMATE_OSCILLATOR@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 116 | Up/down volume | `UP_DOWN_INTRABAR@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 117 | Visible average price | `web:src/visibleAverage.ts` | Visualização retrospectiva sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 118 | Volatility stop | `VOLATILITY_STOP@1` | Adaptação explícita sobre dados reais | Suporte — Adaptação/aproximação declarada na referência; sem certificação do algoritmo nativo. |
| 119 | Volume | `VOLUME@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 120 | Volume delta | `VOLUME_DELTA_INTRABAR@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 121 | Vortex indicator | `VORTEX@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 122 | VWAP auto-anchored | `ANCHORED_VWAP@3` | Cálculo sobre dados reais | Suporte — ANCHORED_VWAP@3: anchor=dataset_period e period_days=3 no exemplo periódico. Reinício relativo ao primeiro candle do dataset; alias VWAP_PERIODIC@1 preservado. |
| 123 | Weighted moving average | `WMA@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 124 | Williams alligator | `WILLIAMS_ALLIGATOR@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |
| 125 | Williams fractal | `WILLIAMS_FRACTAL@1` | Adaptação explícita sobre dados reais | Suporte — Adaptação/aproximação declarada na referência; sem certificação do algoritmo nativo. |
| 126 | Zigzag | `ZIGZAG_CONFIRMED@1` | Visualização retrospectiva sobre dados reais | Suporte — Pivôs confirmados; desenho retrospectivo e última perna revisável, sem antecipar sinais. |
| 127 | Índice de movimento direcional | `DMI@1` | Cálculo sobre dados reais | Suporte — Convenções locais de parâmetros, aquecimento e causalidade; ver documentação do componente. |

## Cobertura das 23 estratégias

Todas têm executor; as condições são as adaptações locais do relatório. Custos uniformes e intrabarras são opt-in.

| Nº | Estratégia | Executor(es) | Observação |
|---|---|---|---|
| 01 | Bar up/down — limite diário UTC | `TV_BAR_UP_DOWN@1` | Limites diários UTC no executor histórico. |
| 02 | Bollinger Bands — ordens stop | `TV_BOLLINGER_STOP@1` | Regras locais e execução Spot; política histórica preservada, perfil comum opcional. |
| 03 | Bollinger Bands Directed — Spot comprado | `TV_BOLLINGER_STOP@1` (configuração equivalente; alias `TV_BOLLINGER_DIRECTED_STOP@1`) | Direção comprada; direções vendidas rejeitadas. |
| 04 | Channel breakout — ordens stop | `TV_CHANNEL_BREAKOUT@1` | Regras locais e execução Spot; política histórica preservada, perfil comum opcional. |
| 05 | Consecutive up/down | `TV_CONSECUTIVE_UP_DOWN@1` | Regras locais e execução Spot; política histórica preservada, perfil comum opcional. |
| 06 | Greedy — adições e proteção em ticks | `TV_GREEDY@1` | Adições e proteção em ticks no histórico; perfil comum usa uma posição sem pirâmide. |
| 07 | Inside bar | `TV_INSIDE_BAR@1` | Regras locais e execução Spot; política histórica preservada, perfil comum opcional. |
| 08 | Keltner channels | `TV_KELTNER@1` | Regras locais e execução Spot; política histórica preservada, perfil comum opcional. |
| 09 | MACD — histograma | `TV_MACD@1` | Regras locais e execução Spot; política histórica preservada, perfil comum opcional. |
| 10 | Momentum — ordens stop | `TV_MOMENTUM_STOP@1` | Regras locais e execução Spot; política histórica preservada, perfil comum opcional. |
| 11 | Moving average crossover — confirmação | `TV_MA_CONFIRMATION@1` | Regras locais e execução Spot; política histórica preservada, perfil comum opcional. |
| 12 | Outside bar | `TV_OUTSIDE_BAR@1` | Regras locais e execução Spot; política histórica preservada, perfil comum opcional. |
| 13 | Parabolic SAR — confirmação no fechamento | `TV_PARABOLIC_SAR@1` | SAR confirmado no fechamento. |
| 14 | Pivot extension — confirmação causal | `TV_PIVOT_EXTENSION@1` | Extensão usa pivô confirmado, sem retroagir a decisão. |
| 15 | Pivot reversal — ordens stop | `TV_PIVOT_REVERSAL@1` | Reversão após confirmação do pivô. |
| 16 | Price channel — ordens stop | `TV_CHANNEL_BREAKOUT@1` (configuração equivalente; alias `TV_PRICE_CHANNEL@1`) | Regras locais e execução Spot; política histórica preservada, perfil comum opcional. |
| 17 | ADX breakout — caixa de consolidação | `TV_ADX_BREAKOUT@1` | Caixa e DMI/ADX locais; custos uniformes disponíveis por opt-in. |
| 18 | RSI — regras do relatório | `TV_RSI@1` | Regras locais e execução Spot; política histórica preservada, perfil comum opcional. |
| 19 | Stochastic slow | `TV_STOCHASTIC_SLOW@1` | Regras locais e execução Spot; política histórica preservada, perfil comum opcional. |
| 20 | Supertrend — mudança de estado | `TV_SUPERTREND@1` | Regras locais e execução Spot; política histórica preservada, perfil comum opcional. |
| 21 | Technical Ratings — grupo MAs 15 | `TV_TECHNICAL_RATINGS@1`, `TV_TECHNICAL_RATINGS@2` | @1 MAs preservado; @2 grupos completos e voto Ichimoku deslocado. |
| 22 | Two moving averages crossover | `TV_TWO_MA_CROSS@1` | Regras locais e execução Spot; política histórica preservada, perfil comum opcional. |
| 23 | Volatility expansion-close — ordens stop | `TV_VOLATILITY_EXPANSION@1` | Regras locais e execução Spot; política histórica preservada, perfil comum opcional. |

## Validação e evidências da entrega inicial — 26/11/2026

- **API: 1.594 testes gerais aprovados + 14 integrações MongoDB/Redis aprovadas. Web: 295 testes aprovados, dois HTTP opt-in ignorados**; Ruff, Prettier e builds conectado/demo aprovados. Houve timeouts na primeira execução web concorrente; a repetição completa com dois workers passou. A API exibe um aviso de depreciação do portal AnyIO/Starlette, sem falhas.
- Compatibilidade: **124 contratos anteriores de indicadores**, **62 contratos de estratégias** e **31.000 pontos de cálculo históricos idênticos**. Hash da comparação: `170a608391526c78c6c2b90af04f3fb5820be70b2af5fe0be4b5d22951afb02d`.
- Referências independentes preservadas: 4.000 barras externas, eventos lunares e OI; recorte intrabar de 1.500 minutos reais reconstruído em 25 barras horárias; fixtures incluem hashes/origens. Testes também cobrem expiração/causalidade de consenso, ausência explícita, conflitos de ordens, ledger e idempotência.
- Chrome com API/worker reais: 1.200 observações confrontadas aos anexos, CSV/JSON em 12 páginas, ausência de consenso exibida corretamente, fontes congeladas, execução intrabar com 4 compras/4 vendas e caixa final `975.20873063437138608775`, sessões trimestrais, volume OHLC e PDF da visualização.
- Capturas inspecionadas em larguras **1440 e 390**, sem overflow; PDF renderizado e inspecionado. Nenhum erro HTTP/JavaScript nessa validação.
- MongoDB de teste isolado foi necessário porque a instância original respondia ao ping mas travava operações DDL. Os testes aprovados não demonstram a saúde operacional da instância original; ela não foi reiniciada ou alterada pelo agente.

Artefatos: [validação](evidencias_entrega_v0.4.0/validacao.md), [compatibilidade](evidencias_entrega_v0.4.0/compatibility.json), [navegador](evidencias_entrega_v0.4.0/results.json), [desktop](evidencias_entrega_v0.4.0/consolidated-1440.png), [celular](evidencias_entrega_v0.4.0/consolidated-390.png), [PDF renderizado](evidencias_entrega_v0.4.0/chart-view-final.png) e [mapa estruturado de cobertura](cobertura_v0.4.0.json).

## Instalação e arquitetura

Mantida a versão **0.4.0** e o prefixo HTTP `/api/v1`. Nova dependência Python fixada: **astronomy-engine==2.1.19**, incluída nos locks. Não há nova dependência JS nem migração destrutiva. Para instalar em outros ambientes, sincronize as dependências do backend e reconstrua os serviços; o demo usa catálogo gerado da API.

Módulos novos separados: `external_snapshots`, `external_registry`, `lunar`, `full_ratings`, `calendar_variants`, `execution_profile`, `order_composition` e `quarterly` na API; `DatasetSources`, `ExecutionSettings`, `reportScene`, `sceneIndex`, `gapRegions`, `periodBoxes`, `volumeCandles`, `SeasonalityBars` e `chartViewPdf` na web. Metadados e esquemas alimentam a interface, evitando formulários duplicados por estudo. Versões antigas continuam reproduzíveis.

Documentação de uso nos projetos: [API](../../candlelab-api/docs/entrega_consolidada_v0.4.0.md) e [web](../../candlelab-web/docs/entrega_consolidada_v0.4.0.md).

Fontes técnicas: [Astronomy Engine](https://github.com/cosinekitty/astronomy), [exemplo oficial de fases lunares](https://github.com/cosinekitty/astronomy/blob/master/demo/python/moonphase.py) e [condições públicas do Technical Ratings](https://www.tradingview.com/support/solutions/43000614331-technical-ratings/). A implementação usa convenções locais declaradas quando a especificação pública é incompleta.
