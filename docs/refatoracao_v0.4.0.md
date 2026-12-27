# Refatoração de manutenção — CandleLab 0.4.0


## Interface e intervalos secundários — 26/12/2026

O comportamento atual está descrito no [guia de listas, parâmetros e PDF](interface_listas_parametros_pdf.md).
As seções datadas abaixo preservam o registro das refatorações anteriores.

| Módulo atual | Responsabilidade |
| --- | --- |
| Web: `src/components/RunInputDetails.tsx` | Contexto e parâmetros preservados por linha; filtros exibidos como valor ativo ou estado desativado; explicação do risco diário quando aplicável. |
| Web: `src/components/StrategyInformation.tsx` | Regras, composição, parâmetros padrão e dados necessários, compartilhados pela expansão da lista e pela página de detalhes. |
| Web: `src/candleIntervals.ts` | Durações de 1m/3m/5m/15m/30m/1h e seleção de secundários menores que dividam o principal. |
| Web: `src/components/SecondarySignalSettings.tsx` | Valores preservados e campos desabilitados conforme cada filtro. |
| Web: `src/components/Acquisition.tsx`, `Strategies.tsx`, `SessionDetail.tsx` e `EventHistory.tsx` | Uma única linha expandida por lista, com estado independente entre listas. |
| API: `candlelab/domain/candles.py`, `visual_candles.py`, `secondary_signals.py` e `candlelab/config.py` | Durações, catálogo do instrumento e validação de 3m/30m no cadastro e no processamento. |

A interface deixou de usar o painel lateral **Parâmetros efetivos**: a apresentação
por processamento fica em **Comparar processamentos → Ações → Ver detalhes**.
O PDF conserva seus parâmetros e sua seção de configuração secundária.

## Candles secundários e snapshots de processamento — 22/12/2026

A manutenção removeu repetições nos fluxos de cadastro, edição, seleção de fontes,
visualização e exportação. O [guia funcional](candles_auxiliares.md) distingue o vínculo
visual da sessão do processamento opcional no intervalo secundário. Os
[resultados de validação](validacao_candles_auxiliares.md#atualização-de-22122026)
registram o escopo efetivamente testado, incluindo reexecuções e limitações.

| Aplicação | Módulo | Responsabilidade compartilhada |
| --- | --- | --- |
| Web | `src/candleIntervals.ts` | Durações e seleção de intervalos secundários compatíveis, usadas por cadastro e edição. A aquisição continua priorizando as durações informadas pela API. |
| Web | `src/datasetSources.ts` | Caminho da API, paginação, carregamento de fontes e hook `useVisualSources`; catálogo com vínculos em lote e fallback para APIs anteriores. |
| Web | `src/components/DatasetMetadata.tsx` | Nome, origem e primeiras/últimas aberturas nos detalhes, edição e painel selecionado, preservando a apresentação específica de cada tela. |
| Web | `src/secondarySignals.ts` | Tipo, padrões e leitura validada da configuração histórica; compartilhada por tela, comparação de processamentos e PDF. |
| Web | `src/useSecondaryChart.ts` | Estado da visualização secundária, seleção da sessão e fixação da fonte/intervalo do processamento. |
| Web | `src/chartMarkers.ts` e `src/useChartSeries.ts` | Preparação dos marcadores, cores, séries, volumes e votos, separada do ciclo de vida do gráfico em `Chart.tsx`. |
| Web | `src/components/SecondarySignalParameters.tsx` | Apresentação dos parâmetros efetivos do modo secundário, extraída de `SessionDetail.tsx`. |
| API | `candlelab/domain/candle_aggregation.py` | Continuidade de barras e reconstrução OHLC compartilhadas por intrabarras e sinais secundários. |
| API | `candlelab/domain/secondary_snapshot.py` | Representação tipada `SecondarySnapshot`, serialização da política e validação de identidade, hash, intervalo e contrato. |

`GET /api/v1/datasets?include_links=true` anota os itens da página com
`secondary_source_ids` e `is_secondary`. A consulta resolve os vínculos em lote,
considerando apenas pontas publicadas, mesmo quando principal e secundário estão em
páginas diferentes. A interface deixa de consultar vínculos para todos os conjuntos na
carga inicial; busca os detalhes quando necessários. Sem os metadados de uma API anterior,
o fallback mantém o carregamento individual com concorrência limitada. A consulta sem
`include_links` preserva a resposta anterior, incluindo `next_cursor: null` no fim.

A extração OHLC compartilha os mecanismos, mantendo as políticas de cada modo: a execução
intrabar exige cobertura exata por minutos; o processamento secundário aceita uma fonte
mais extensa, recorta o período principal e exige consistência dos preços agregados.
Não foram unificados motores financeiros com contratos diferentes.

A serialização e a validação do snapshot têm uma implementação central, mas são chamadas
em mais de um ponto deliberadamente: na criação, antes/depois da inserção e no worker.
Essas verificações protegem contra mudança ou remoção da fonte entre o agendamento e a
execução. A refatoração não elimina essas proteções nem reescreve dados antigos.

Configurações históricas inválidas não são aceitas como prova de equivalência na detecção
de duplicados. O PDF preserva os identificadores disponíveis e informa quando os filtros
não podem ser interpretados, em vez de interromper a exportação.

Os testes antigos de configuração de Machine Learning foram atualizados para o modal de
fontes atual, preservando as verificações de cancelamento, JSON inválido e nome/conteúdo
do arquivo salvo. O teste de paginação de candles agora fornece os metadados do catálogo
atual; a compatibilidade com a resposta antiga é coberta separadamente.

A manutenção não exige migração do MongoDB. Os novos processamentos optantes registram
seu contrato e configuração; os processamentos somente principais seguem o caminho
existente. `Chart.tsx` e `SessionDetail.tsx` ainda têm responsabilidades que podem ser
separadas incrementalmente, e o build mantém o aviso de bundle acima de 500 kB. Esta etapa
é uma refatoração dirigida, não uma declaração de ausência de toda duplicação nas aplicações.


## Tabelas de PDF e leitura de séries compartilhadas — 10/12/2026

A revisão de manutenção do frontend removeu a repetição de normalização de células, quebra de texto, medição de linhas e paginação de tabelas entre `runPdf.ts` e `analysisPdf.ts`. O núcleo `candlelab-web/src/pdfTable.ts` mantém esses mecanismos; os relatórios definem seus próprios títulos, fontes, cores e políticas de divisão de linhas. Os cabeçalhos se repetem nas continuações e as tabelas curtas continuam agrupadas na mesma página.

`candlelab-web/src/runSeries.ts` concentra a leitura paginada e tipada de indicadores, patrimônio e eventos, usada pelo detalhe da sessão e pelas exportações PDF/CSV/JSON. Para a exportação, os indicadores preservam ordem, duplicatas, nulls e strings decimais originais, permitindo que os validadores existentes rejeitem séries inválidas. Para os gráficos, os timestamps continuam sendo deduplicados e ordenados. A deduplicação do patrimônio por timestamp e dos eventos por ID mantém as regras anteriores. A janela de tempo continua sendo capturada no clique e aplicada somente após a validação das séries completas.

A validação direcionada aprovou **106 testes**, incluindo seis casos novos para paginação, preservação dos dados de exportação, deduplicação e cancelamento. A suíte completa do frontend aprovou **605 testes**, com dois testes de API real ignorados. TypeScript, Prettier e builds conectado/demo passaram; permanece o aviso já existente de bundle acima de 500 kB. Três relatórios de amostra (análise, backtest e histórico extenso) foram comparados antes/depois: **39 páginas**, com texto e corpo das páginas idênticos; o horário de emissão é a diferença esperada. As páginas renderizadas também foram inspecionadas visualmente.

Na API, as auditorias existentes continuam sem apontar registros de estratégias equivalentes nem blocos duplicados de cálculo nos seus critérios: 26 módulos de estratégias/execução e 46 de indicadores. A revisão dos 16 módulos de aplicação/infraestrutura não encontrou funções inteiras idênticas com pelo menos 60 nós AST. Na interface de produção, uma inspeção estrutural não encontrou funções/blocos textualmente idênticos acima de 180 caracteres nem sequências de três instruções acima de 250 caracteres. Esses recortes são evidências delimitadas, não prova de ausência de toda duplicação semântica. Os caches de candles e análises mantêm contratos diferentes de validação, limites e recuperação de falhas.

Esta etapa não altera fórmulas, contratos de compatibilidade, registros do banco nem referências financeiras congeladas. Veja os guias de [PDF de análises](../../candlelab-web/docs/pdf_indicadores_v0.4.0.md) e [PDF de backtests](../../candlelab-web/docs/pdf_backtests_v0.4.0.md).


## Estratégias unificadas e compatibilidade

**Atualização de 09/12/2026:** o catálogo público contém **56 estratégias/componentes canônicos** e **oito aliases de compatibilidade**, fora do registro. Os 64 contratos anteriores continuam descritíveis e executáveis. Permanecem as 23 fichas de estratégias; duas fichas podem compartilhar um executor com parâmetros diferentes.

Os nomes de referência publicados em `name` não incluem mais o sufixo `· relatório NN`. Por exemplo, `Inside bar · relatório 07` passa a `Inside bar`. A alteração vale para o catálogo, a consulta dos aliases e o catálogo demo. Os identificadores versionados, números das fichas, regras e resultados permanecem os mesmos. Nomes de configurações salvas pelo usuário são preservados.

As descrições congeladas anteriores conservam os nomes originais como referência. A regressão de descritores aceita somente a retirada desse sufixo em `name`; todos os demais campos continuam sendo comparados integralmente. As referências financeiras não foram regeneradas.

| Contrato histórico (alias) | Executor canônico | Configuração e compatibilidade |
|---|---|---|
| `TV_BOLLINGER_DIRECTED_STOP@1` | `TV_BOLLINGER_STOP@1` | Mesmo cálculo e planejador de ordens. O alias continua validando somente `direction=1`; o canônico não recebe esse campo e já opera somente comprado Spot. Período, desvios e aquecimento são preservados. |
| `TV_PRICE_CHANNEL@1` | `TV_CHANNEL_BREAKOUT@1` | Mesmas regras de canal e ordens. Para a configuração do exemplo antigo, use `lookback=20`, `tick="0"` e `warmup_bars=240`; o canônico mantém seus próprios defaults `5`, `"0.01"` e `240`. |
| `BOLLINGER_RECOVERY@1` | `BOLLINGER_RECOVERY@2` | Fixa a regra histórica de recuperação, sem exigir fechamento abaixo da banda superior. |
| `MEAN_REVERSION@1` | `MEAN_REVERSION@2` | Preserva a recuperação histórica com filtro ADX; novas seleções usam a recuperação corrigida. |
| `RSI_BOLLINGER@1` | `RSI_BOLLINGER@2` | Fixa a recuperação histórica das bandas e os componentes antigos, com confirmação RSI no mesmo candle. |
| `RANKING_CONFIRMATION@1` | `RANKING_CONFIRMATION@2` | Preserva o tratamento histórico de BTC fora do ranking líquido. |
| `MOMENTUM_RANKING@1` | `MOMENTUM_RANKING@2` | Preserva a política histórica de elegibilidade e seus sinais de entrada/saída. |
| `TV_TECHNICAL_RATINGS@1` | `TV_TECHNICAL_RATINGS@2` | Fixa 15 votos de médias com regras históricas de nuvem; o alias não aceita `group`. O canônico mantém os grupos e as regras confirmadas. |

`GET /api/v1/strategies` retorna `contract_version: STRATEGIES@2`, os canônicos em `items` e o mapa de nomes antigos para destinos em `aliases`. `GET /api/v1/strategies/{strategy_id}` descreve um contrato canônico ou um alias sob demanda. O editor, a criação de processamentos, os históricos e as exportações resolvem os contratos antigos sem recolocá-los no seletor de novas estratégias. APIs anteriores que publicam os nomes antigos continuam sendo atendidas.

Os aliases reutilizam o executor canônico, preservando o schema antigo e os motivos dos eventos históricos (`TV_03_…`/`TV_16_…`). Por isso, o identificador e os rótulos de um processamento antigo não são trocados pelo destino durante a execução. Configurações e snapshots salvos continuam com seus IDs originais, e repetições de uma solicitação preservam sua idempotência. **Esta consolidação não reescreve o banco nem migra IDs de estratégias persistidos.** Novas seleções usam os IDs canônicos; selecionar apenas o canônico sem ajustar seus parâmetros não reproduz automaticamente os defaults do Price Channel antigo.

As seis famílias antes publicadas como `@1/@2` agora têm somente o registro canônico `@2`. Seus nomes `@1` são aliases com políticas históricas fixas e descritores reconstruídos sob demanda. Os executores, cálculos e regras compartilhados continuam únicos; as diferenças de comportamento são políticas explícitas. Os aliases de regras diferentes não são convertidos silenciosamente em parâmetros `@2`: reproduzir a versão histórica exige preservar o ID do alias. Não foi acrescentado um seletor de versões históricas ao formulário de novas estratégias.

SMA/RSI legados versus estratégias do relatório (aquecimento e validação diferentes), receitas e componentes com papéis de sinal/filtro/saída mantêm suas identidades. Cruzamentos, leitura das features e executores equivalentes compartilham código. O ramo `elif` repetido em `grid_orders` foi removido.

### Compartilhamento dos contadores e sinais de RSI — 09/12/2026

`consecutive_signals()` em `candlelab/domain/strategy_rules.py` concentra incremento, reinicialização e comparação dos contadores usados por candles consecutivos e confirmação de média. Cada adaptador mantém sua referência, seu número de confirmações e os nomes das saídas (`up_count/down_count` ou `above_count/below_count`). Referência ausente, igualdade ou mudança de direção reiniciam as contagens correspondentes.

`rsi_signals()` concentra a recuperação da sobrevenda e a saída da sobrecompra para a estratégia legada e a do relatório. Igualdade com o limiar não gera cruzamento; valores ausentes não geram sinais. Aquecimento, schemas de parâmetros e motivos dos eventos permanecem nos contratos originais.

A revisão complementar passou em **446 testes direcionados**, incluindo as **146 execuções financeiras congeladas**, os **64 descritores históricos**, fluxos de configuração/worker e **15 casos novos de limites e adaptação das saídas**. Ruff passou. As referências congeladas não foram regeneradas. A auditoria de catálogo citada abaixo continua verificando registros; ela não é uma detecção geral de trechos de código repetidos. O catálogo permanece com 56 canônicos e oito aliases; esta revisão não altera persistência nem a interface.

### Cálculos compartilhados de risco e execução — 09/12/2026

A revisão de 26 módulos centralizou os cálculos equivalentes em núcleos comuns:

- `risk.py`: preços percentuais de stop/alvo, distância ATR, trailing, atualização de pico/drawdown, percentual de drawdown e resultado da cobertura da perna vendida.
- `orders.py`: conversão exata de unidades para o passo de quantidade, dimensionamento sem taxas, aplicação de slippage e orçamento percentual. A compra mantém seu cálculo próprio de taxas antes do arredondamento compartilhado.
- `execution_events.py`: sequência, identificador e campos comuns dos eventos. Cada motor determina os horários, preços, razões e metadados específicos.
- `strategy_rules.py`: predicado all/any de votação, além dos cruzamentos, RSI e confirmações já compartilhados. Os filtros, as prioridades de saída e o tratamento de conjuntos vazios continuam explícitos nos chamadores.
- `execution_profile.py`: obtenção do trecho de minutos usada pela validação e pela simulação intrabar.

Os motores preservam os contextos `Decimal50` e `Money120`, os traps, a subtração Decimal anterior à divisão exata em `Fraction`, os agrupamentos do PnL, os relógios de ativação de proteções e as prioridades em barras ambíguas. A liquidação final continua ocorrendo no instante previsto por cada contrato.

Antes desta extração foram congeladas **240 execuções completas adicionais**, cobrindo todos os 64 IDs anteriores no motor nativo e/ou no perfil comum elegível, com `keep_open` e `liquidate`, custos, orçamento e proteções explícitos. As comparações incluem o resultado inteiro: eventos, avaliações, séries, ledger, patrimônio e resumo. A referência de 146 execuções anteriores e os anexos dos relatórios permanecem preservados.

A [auditoria estrutural de estratégias](../../candlelab-api/scripts/audit_strategy_logic.py) encontrou **zero blocos repetidos pelo critério definido**, em 26 módulos: expressões e pares de instruções consecutivas com pelo menos 20 nós AST e duas operações aritméticas, normalizando identificadores locais e preservando atributos, alvos de chamadas, constantes e operadores. O script considera repetições dentro de um arquivo e entre arquivos. Comparações isoladas, schemas e adaptações de contrato ficam fora desse critério. O resultado não prova ausência de qualquer semelhança semântica nem autoriza substituir motores com políticas diferentes. A auditoria de catálogo continua separada.

A referência anterior à alteração congela **64 descrições de contrato e 146 execuções completas**, incluindo sinais, motivos, ordens, preços, custos, patrimônio, ledger, séries, políticas e metadados. Os testes comparam também os aliases aos canônicos com os parâmetros correspondentes. A regressão das execuções antigas exige igualdade exata; somente a comparação entre IDs diferentes desconsidera os motivos de eventos específicos da ficha, preservados no alias.

O [script de auditoria das estratégias](../../candlelab-api/scripts/audit_strategy_reuse.py) verifica IDs, versões públicas por família, aliases fora do registro e registros stop que usam o mesmo calculador/planejador e as mesmas saídas. O resultado da consolidação contém 56 canônicos, oito aliases, nenhum ID duplicado e nenhum par stop equivalente registrado separadamente. A auditoria exige uma única versão pública por família e enumera os seis aliases com regras históricas fixas. A [auditoria de indicadores](../../candlelab-api/scripts/audit_indicator_reuse.py) continua separada: 126 canônicos e 16 aliases.

### Validação da consolidação de estratégias em 09/12/2026

- API: **4.826 testes aprovados e 19 ignorados** na suíte completa, após a consolidação dos cálculos de risco e execução; **17 integrações reais MongoDB/Redis aprovadas**, em bancos temporários isolados.
- Interface: **590 testes aprovados e dois ignorados** na validação da interface da etapa de catálogo. A execução final usou `node node_modules/vitest/vitest.mjs run --maxWorkers=1 --minWorkers=1`, sem builds concorrentes. A regressão de compatibilidade verifica os oito aliases, os componentes das receitas históricas, a edição dos parâmetros de uma configuração antiga e de uma execução isolada, sem modificar o cadastro salvo. O seletor de receitas oferece somente contratos canônicos em novos cadastros e preserva o alias selecionado ao editar um cadastro antigo.
- TypeScript e builds conectado/demo aprovados. Ruff, Prettier e a auditoria de registros passaram. O aviso existente de tamanho de bundle permanece nos builds.
- A comparação por SHA-256 dos documentos persistidos preservou **82 processamentos e 172.188 registros de séries**, incluindo **dois processamentos com IDs históricos de estratégias**. Não havia configurações salvas nessa base local; esses fluxos foram cobertos pelos testes. Não houve migração ou recálculo dos históricos.

Fontes locais: [registro e resolução](../../candlelab-api/candlelab/domain/strategies.py), [aliases](../../candlelab-api/candlelab/domain/strategy_aliases.py), [predicados e features compartilhados](../../candlelab-api/candlelab/domain/strategy_rules.py), [executor stop](../../candlelab-api/candlelab/domain/report_stop_strategies.py) e [referências financeiras congeladas](../../candlelab-api/tests/test_strategy_reuse.py). Os anexos históricos e as operações documentais não foram recalculados.

## Indicadores unificados e compatibilidade

**Estado conferido em 08/12/2026 no código local da versão 0.4.0:** **126 registros canônicos**, **16 aliases de compatibilidade** fora do catálogo e **64 estratégias/componentes**. Permanecem as 127 fichas e as 23 fichas de estratégias dos relatórios. A contagem de fichas não é a quantidade de registros.

### Catálogo e consulta dos contratos

`GET /api/v1/indicators` retorna `contract_version: INDICATORS@2`, os 126 registros em `items` e o mapa compacto de nomes antigos para destinos em `aliases`. `GET /api/v1/indicators/{indicator_id}` descreve tanto um registro canônico quanto um alias sob demanda. A interface lista os canônicos e consulta os aliases quando precisa editar ou exportar uma seleção histórica.

Os nomes antigos abaixo não são indicadores cadastrados separadamente: validam seus schemas antigos, fixam os modos necessários, reutilizam o cálculo canônico e projetam as saídas originais. Parâmetros de período já fornecidos continuam preservados, exceto quando o contrato antigo fixava os valores.

| Alias histórico | Registro canônico | Modos fixados / renomeação | Política de compatibilidade |
|---|---|---|---|
| `RETURN_CORRELATION@1` | `CORRELATION@2` | `mode="returns"` | Parâmetros e saídas históricas preservados. |
| `MA_RIBBON@1` | `MA_RIBBON@2` | `average_type="sma"` | Soma completa da janela do @1; arredondamento histórico. |
| `ANCHORED_VWAP@1` | `ANCHORED_VWAP@3` | `anchor="dataset", source="hlc3", anchor_time_ms=0, period_days=3` | Validação temporal permissiva do contrato antigo. |
| `ANCHORED_VWAP@2` | `ANCHORED_VWAP@3` | `Parâmetros fornecidos preservados` | Parâmetros e saídas históricas preservados. |
| `VWAP@1` | `ANCHORED_VWAP@3` | `anchor="day", source="hlc3", anchor_time_ms=0, period_days=3` | Validação temporal permissiva do contrato antigo. |
| `VWAP_PERIODIC@1` | `ANCHORED_VWAP@3` | `anchor="dataset_period", source="hlc3", anchor_time_ms=0; days → period_days` | Parâmetros e saídas históricas preservados. |
| `PIVOTS_STANDARD@1` | `PIVOTS_STANDARD@2` | `method="traditional", period="day"` | Parâmetros e saídas históricas preservados. |
| `DAILY_TWAP@1` | `TWAP@2` | `anchor="day", source="ohlc4", anchor_time_ms=0` | Pesos unitários por candle; soma histórica do TWAP diário. |
| `EMA@1` | `EMA@3` | `initialization="sma_seed"` | Parâmetros e saídas históricas preservados. |
| `EMA@2` | `EMA@3` | `initialization="first_close"` | Parâmetros e saídas históricas preservados. |
| `MACD@1` | `MACD@3` | `initialization="sma_seed", fast=12, slow=26, signal=9` | Parâmetros e saídas históricas preservados. |
| `MACD@2` | `MACD@3` | `initialization="first_close"` | Parâmetros e saídas históricas preservados. |
| `DONCHIAN@1` | `DONCHIAN@3` | `window="previous_candles"` | Parâmetros e saídas históricas preservados. |
| `DONCHIAN@2` | `DONCHIAN@3` | `window="including_current"` | Parâmetros e saídas históricas preservados. |
| `TECHNICAL_RATINGS_MA@1` | `TECHNICAL_RATINGS@3` | `group="mas", ma_rules="unshifted_cloud"` | Somente os 15 votos de médias e suas saídas históricas. |
| `TECHNICAL_RATINGS@2` | `TECHNICAL_RATINGS@3` | `ma_rules="confirmed_cloud"` | Parâmetros e saídas históricas preservados. |

As quatro políticas de compatibilidade não são opções adicionais do formulário público. São aplicadas pelo resolvedor de aliases para preservar resultados anteriores. Em especial, apenas escolher `average_type="sma"` no Ribbon ou `anchor="day", source="ohlc4"` no TWAP não substitui a política histórica de acumulação em toda situação Decimal. A reprodução exata de uma seleção salva usa seu alias/proveniência; novas análises usam os contratos canônicos e suas opções públicas.

### Persistência e resultados anteriores

Novas solicitações com IDs antigos são normalizadas antes da gravação. A proveniência compacta em `indicator_normalization`, versão `INDICATOR_SELECTION_NORMALIZATION@1`, permite reconstruir a seleção original e manter a idempotência. Nos históricos concluídos, `scripts/migrate_indicator_references.py` da API acrescenta uma projeção canônica somente após comparar as séries publicadas. Os parâmetros originais, hashes, políticas, metadados e resultados permanecem preservados. O script audita por padrão; `--apply` grava as projeções e `--rollback` remove essas projeções.

A conferência local realizada durante a refatoração preservou 52 análises e suas séries. Oito projeções históricas foram verificadas em 2.928 candles. Esses números descrevem a base local conferida naquela execução, não um requisito de qualquer instalação. A atualização destes documentos não executa migração nem recalcula anexos.

### Núcleos compartilhados e diferenças preservadas

`candlelab/domain/indicators/kernels.py` da API concentra janelas e médias SMA/EMA/Wilder, RSI, ROC, MACD/diferença entre EMAs, canais, True Range, desvio populacional, momentos/projeções de regressão, DMI/DX, estatísticas de correlação, fontes OHLC, retornos percentuais, normalização estocástica e produtos ponderados. As classes históricas permanecem como adaptadores quando necessário.

As políticas preservam sementes, aquecimento, valores ausentes, primeiro candle, instante de construção do coeficiente exponencial, avanço das janelas, soma incremental versus redução completa e ordem das operações Decimal. Pivôs confirmados, ranking com empates, calendários, perfis de volume, agregação e fontes externas mantêm suas regras próprias. `VOLATILITY@1` e `DMI@1`, por exemplo, compartilham cálculos direcionais sem trocar suas convenções de inicialização.

### Auditoria e validação da consolidação

- Revisão de **46 módulos**. O [script de auditoria](../../candlelab-api/scripts/audit_indicator_reuse.py) procura subárvores repetidas entre módulos com pelo menos 20 nós e três operações aritméticas, normalizando nomes locais e preservando atributos, constantes e ordem dos operadores. Nenhum bloco foi encontrado por esse critério na revisão concluída. A checagem complementa a revisão semântica; não é uma prova de ausência de qualquer semelhança matemática.
- **852 cenários congelados** cobrem todos os 126 registros e 16 aliases em dois conjuntos de candles (reais e casos extremos) e três precisões de construção. Os testes anteriores também cobrem valores ausentes, recuperação e mudanças de precisão na atualização.
- Validação da etapa de indicadores em 08/12/2026: **4.390 testes aprovados**, **17 ignorados** e **15 integrações reais MongoDB/Redis aprovadas** em bancos temporários isolados. Ruff passou. O aviso de depreciação AnyIO/Starlette já existente permaneceu sem falha funcional.
- Catálogo, aliases, configurações e resultados persistidos foram preservados. A versão continua em **0.4.0**. As fórmulas, gráficos e JSON/CSV dos exemplos históricos não foram regenerados por esta revisão documental.

Fontes locais: [catálogo e resolvedor](../../candlelab-api/candlelab/domain/indicators/runtime.py), [tabela de aliases](../../candlelab-api/candlelab/domain/indicators/aliases.py), [núcleos](../../candlelab-api/candlelab/domain/indicators/kernels.py), [normalização](../../candlelab-api/candlelab/domain/indicator_normalization.py), [migração verificável](../../candlelab-api/candlelab/application/indicator_migration.py) e [regressão do catálogo inteiro](../../candlelab-api/tests/test_indicator_catalog_reuse.py).

## Refatoração geral de 26/11/2026 — registro histórico

26/11/2026. Revisão da API e da web solicitada para reduzir duplicação, melhorar a legibilidade e facilitar a evolução do código. A versão permanece 0.4.0.

## Alterações

| Área | Resultado |
|---|---|
| Serviço da API | `application/service.py` passou de **310 para 92 linhas**, coordenando os componentes em vez de concentrar preparação de fontes e políticas. |
| Seleção de configuração | Execuções normais e trimestrais compartilham `resolve_run_selection`, com resultado nomeado/tipado em `RunSelection`. |
| Fontes auxiliares | Uma validação comum para cobertura e restrição de símbolo, preservando as mensagens específicas de cada entrada. |
| Intrabarras | Carregamento e validação compartilhados em `load_intrabar_source`, com `IntrabarSource` nomeando dataset e candles. |
| Análise independente | Vínculos, congelamento de fontes e validações isolados em `application/analysis_sources.py`. |
| Políticas financeiras | Construção pura de políticas em `domain/run_policies.py`, sem consultas ao banco. |
| Trimestres | Orquestração de persistência movida para `application/quarterly.py`; agrupamento UTC e recorte de snapshots continuam como funções puras em `domain/quarterly.py`. |
| Leitura de snapshots na web | `analysisSelections` centraliza parse e validação estrutural para parâmetros/exportação, gráficos, sazonalidade e Ratings. Entradas corrompidas não interrompem a renderização. |
| Listas JSON | `parseStringList` elimina leitura/validação repetida de listas nos consumidores. |
| Dependências da web | `ExecutionProfile` e defaults movidos para `execution.ts`; o cliente HTTP deixa de importar um componente React. |
| Seletores de datasets | `useDatasets` compartilha consulta paginada/cancelável entre fontes e intrabarras. O seletor intrabar agora encontra fontes além da primeira página de 100 itens. |
| Formatação | `Intl.NumberFormat` de Ratings criado uma vez por módulo; o arredondamento visual existente foi preservado. |
| Worker | Importação explícita de JSON, com o mesmo despacho de motores e contratos persistidos. |

## Preservação de comportamento

Comparação independente entre a árvore anterior e a refatorada confirmou:

- **137 contratos de indicadores e 64 contratos de estratégias idênticos**.
- **34.250 pontos de cálculo idênticos**, com as mesmas ausências, timestamps e valores decimais.
- **203 pedidos de processamento idênticos** em parâmetros, políticas, metadados, snapshots de configurações e hashes de idempotência, incluindo análises, estratégias do catálogo e trimestres com fontes auxiliares.
- SHA-256 do replay: `e2b1a5446409ec78cd9fff773276e0a172f2cd0838f1e9a3b0d25c25ab94af4a`.

As mudanças observáveis intencionais são a recuperação segura de snapshots estruturalmente corrompidos e a paginação completa do seletor de intrabarras. Cálculos, ordens, custos, precisão financeira e formatos HTTP permanecem preservados.

## Manutenção

- [Guia de organização da API](../../candlelab-api/docs/manutencao_codigo.md).
- [Guia de organização da web](../../candlelab-web/docs/manutencao_codigo.md).

Para novos fluxos, reutilize a resolução de configurações, a validação de fontes e a construção de políticas existentes. Na web, use o leitor de snapshots e o hook de datasets em vez de copiar parsing e paginação para componentes novos.

## Validação

**1.603 testes gerais da API, 14 integrações e 301 testes web aprovados**, com dois HTTP web opt-in ignorados. Ruff, Prettier, TypeScript e builds conectado/demo aprovados. Os 24 arquivos aplicados foram conferidos por hash nos projetos reais.

Resultados finais e evidências estão em [validação da refatoração](evidencias_refatoracao_v0.4.0/validacao.md), [comparação de compatibilidade](evidencias_refatoracao_v0.4.0/compatibility.json) e [navegador](evidencias_refatoracao_v0.4.0/results.json).

Sem dependências novas, migração de dados, limpeza de volumes Docker, commit ou deploy. Alterações anteriores dos repositórios foram preservadas; a aplicação usa preflight de hashes e backup.
