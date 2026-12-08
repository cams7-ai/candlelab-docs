# Refatoração de manutenção — CandleLab 0.4.0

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
- Última validação da implementação: **4.390 testes aprovados**, **17 ignorados** e **15 integrações reais MongoDB/Redis aprovadas** em bancos temporários isolados. Ruff passou. O aviso de depreciação AnyIO/Starlette já existente permaneceu sem falha funcional.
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
