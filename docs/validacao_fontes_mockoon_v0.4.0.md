# Validação dos fluxos de fontes e Mockoon — 0.4.0

Consolidado em **08/12/2026**, a partir das evidências registradas em `candlelab-web`. Esta atualização documental preserva essas evidências; não repete as execuções da aplicação nem recalcula os anexos históricos.

## Escopo dos fluxos

- Fontes de candles para correlação, amplitude, intrabarras e perfil diário, com seleção de datasets, aquisição e importação pelo modal compartilhado.
- Biblioteca persistente de observações de Open Interest e consenso de analistas, com paginação de metadados, carregamento do snapshot na seleção e reutilização entre sessões.
- Validação decimal exata no frontend com `BigInt` escalado e na API com `Decimal`.
- Busca real de Open Interest pela Binance USD-M Futures e exemplos Mockoon explícitos para Open Interest e Price Target.

## Execuções registradas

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

Inicie os ambientes [Price Target](mockoon/analyst-price-target.json) e [Open Interest](mockoon/open-interest.json), seguindo os [guias de configuração](fontes_auxiliares_indicadores.md). Na raiz de `candlelab-docs`, execute:

```sh
node scripts/validate-mockoon-example.cjs
node scripts/validate-mockoon-open-interest.cjs
```

Os scripts fazem consultas aos mocks; não executam negociações nem alteram os históricos do pacote. Os testes de aplicação permanecem em `candlelab-api/tests/test_external_source_library.py` e `candlelab-web/src/test/externalObservationSources.test.tsx`, nos projetos irmãos. Para repetir o ensaio integrado, use API/worker atualizados e um banco exclusivo de teste; os resultados documentados não significam que a configuração já esteja ativa no ambiente habitual do usuário.
