# Validação dos fluxos de fontes e Mockoon — 0.4.0

Consolidado em **08/12/2026**, a partir das evidências registradas em `candlelab-web`. Esta atualização documental preserva essas evidências; não repete as execuções da aplicação nem recalcula os anexos históricos.

## Atualização do formulário de Open Interest — 10/12/2026

A aba padrão passou a ser **Buscar na Binance Futures**, com intervalo e datas UTC editáveis dentro da sessão, com reprodução histórica disponível por **Fonte da consulta → Demonstração — reprodução histórica 074**. A integração oficial já existente na API permanece responsável pela paginação e retenção; Price Target mantém seu fluxo anterior.

Verificações executadas no código local durante essa alteração:

- Frontend: **9 testes aprovados** em `src/test/externalObservationSources.test.tsx`, incluindo requisição oficial com intervalo/datas UTC, ausência da opção Mockoon em OI, datas inválidas, preservação da seleção após falha, importação JSON e consenso de analistas.
- API: **2 testes aprovados**, `test_oi_provider_pagination_retry_and_retention` e `test_oi_empty_or_malformed_response`, com respostas controladas do provedor. Não representam uma consulta ao serviço público.
- TypeScript, build de produção e verificação de espaços do diff aprovados.

Não houve nova verificação visual: o serviço de acesso ao navegador estava indisponível. As capturas e os PDFs abaixo são evidências anteriores, não imagens do formulário atual. Os anexos históricos não foram recalculados e essas contagens não constituem uma execução de toda a suíte.

## Escopo dos fluxos históricos

- Fontes de candles para correlação, amplitude, intrabarras e perfil diário, com seleção de datasets, aquisição e importação pelo modal compartilhado.
- Biblioteca persistente de observações de Open Interest e consenso de analistas, com paginação de metadados, carregamento do snapshot na seleção e reutilização entre sessões.
- Validação decimal exata no frontend com `BigInt` escalado e na API com `Decimal`.
- Busca real de Open Interest pela Binance USD-M Futures e exemplos Mockoon explícitos para Open Interest e Price Target.

## Execuções históricas registradas em 08/12/2026

| Etapa                                   | API: testes direcionados | Frontend: testes direcionados | Verificação integrada                                                                                                                                                                                                       |
| --------------------------------------- | ------------------------ | ----------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Biblioteca, precisão e consenso Mockoon | 76 aprovados             | 42 aprovados                  | Mockoon 9.11.0, API/worker/MongoDB reais; duas fontes, 12 candles e 12 pontos; reuso após recarga, PDF e layouts 1440/390. Quatro cenários de consenso conferidos. Consulta pública separada de OI retornou 12 observações. |
| Open Interest Mockoon                   | 297 aprovados            | 31 aprovados                  | Mockoon 9.11.0, API/worker/MongoDB reais; 12 observações e 12 pontos; reuso após recarga, diagnóstico MOCK, PDF e layouts 1440/390. Seis cenários e intervalos de 1m, 5m e 1h conferidos.                                   |

As seleções de testes se sobrepõem e **não devem ser somadas** como testes distintos ou tratadas como uma execução da suíte completa do catálogo. Um teste de frontend que excedeu o limite de tempo na execução conjunta passou ao ser reexecutado isoladamente. As contagens anteriores de suítes completas continuam como registros históricos nos documentos originais.

Build, TypeScript, Prettier e Ruff aprovados nas implementações. Os testes integrados usaram bancos exclusivos, removidos ao final, e os serviços temporários foram encerrados. As verificações registraram ausência de erros JavaScript e de transbordamento horizontal nos layouts avaliados. O consenso Mockoon e o histórico OI Mockoon permaneceram identificados como fictícios. Isso valida os fluxos alterados e não certifica paridade integral das fórmulas com o TradingView.

## Evidências preservadas

| Etapa                 | Resultados                                                        | Desktop / celular                                                                                                                                                                                                                                                                                 | PDF                                                                        |
| --------------------- | ----------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| Biblioteca e consenso | [results.json](evidencias_fontes_externas_v0.4.0/results.json)    | [Modal desktop](evidencias_fontes_externas_v0.4.0/mockoon-1440.png), [modal celular](evidencias_fontes_externas_v0.4.0/mockoon-390.png), [formulário desktop](evidencias_fontes_externas_v0.4.0/sources-1440.png), [formulário celular](evidencias_fontes_externas_v0.4.0/sources-390.png)        | [Parâmetros](evidencias_fontes_externas_v0.4.0/analysis-parameters.pdf)    |
| Open Interest Mockoon | [results.json](evidencias_open_interest_mock_v0.4.0/results.json) | [Modal desktop](evidencias_open_interest_mock_v0.4.0/mockoon-1440.png), [modal celular](evidencias_open_interest_mock_v0.4.0/mockoon-390.png), [fonte selecionada](evidencias_open_interest_mock_v0.4.0/source-390.png), [processamento](evidencias_open_interest_mock_v0.4.0/processed-1440.png) | [Parâmetros](evidencias_open_interest_mock_v0.4.0/analysis-parameters.pdf) |

## Reprodução dos exemplos documentais

Para reproduzir os testes dos ambientes legados, inicie os ambientes [Price Target](mockoon/analyst-price-target.json) e [Open Interest](mockoon/open-interest.json), seguindo os [guias de configuração](fontes_auxiliares_indicadores.md). Na raiz de `candlelab-docs`, execute:

```sh
node scripts/validate-mockoon-example.cjs
node scripts/validate-mockoon-open-interest.cjs
```

Os scripts fazem consultas aos mocks; não executam negociações nem alteram os históricos do pacote. Os testes de aplicação permanecem em `candlelab-api/tests/test_external_source_library.py` e `candlelab-web/src/test/externalObservationSources.test.tsx`, nos projetos irmãos. Para repetir o ensaio integrado, use API/worker atualizados e um banco exclusivo de teste; os resultados documentados não significam que a configuração já esteja ativa no ambiente habitual do usuário.

## Reprodução histórica 074 — validação de 10/12/2026

O [novo endpoint compatível com o formato Binance](binance_futures_replay_074.md) foi validado nos ambientes Mockoon de `candlelab-web` e deste pacote. Seus data buckets e rotas de replay são idênticos. A comparação do endpoint paginado com os anexos verificou **240/240 barras** em quantidade e USDT. O ensaio Mockoon → endpoint da API → biblioteca isolada em memória → motor também verificou as 240 barras e o diagnóstico de demonstração.

Foram aprovados **20 testes da API** (arquivos `test_open_interest_replay.py` e `test_external_source_library.py`) e **10 testes do formulário** (`externalObservationSources.test.tsx`). TypeScript, build, Ruff e verificação do diff também passaram. Essas contagens são verificações direcionadas, não uma nova suíte completa. Não houve nova conferência visual no navegador nem alteração do banco habitual do usuário.
