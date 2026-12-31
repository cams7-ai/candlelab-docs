# Verificação de candles secundários

Consulte o [guia funcional e de contratos](candles_auxiliares.md) e o
[registro da refatoração](refatoracao_v0.4.0.md#candles-secundários-e-snapshots-de-processamento--22122026).
As rodadas abaixo têm escopos diferentes e seus totais não devem ser somados.

## Reação rápida opcional — 31/12/2026

Em **Intervalos dos sinais e das execuções**, a opção **Executar na próxima
abertura secundária (reação rápida)** é desmarcada por padrão. Sem ela, o contrato
continua @4. Com ela, a configuração recebe @5 e `SECONDARY_NEXT_OPEN@1`.

Entradas e saídas agendadas seguem a abertura secundária seguinte ao fechamento.
O principal fechado continua fornecendo contexto; o aquecimento alinhado mantém
a duração do principal. A liquidação final segue a última abertura secundária.
Snapshots históricos e pedidos padrão mantêm suas representações anteriores.

| Verificação | Resultado |
| --- | --- |
| API direcionada | 707 testes aprovados |
| Web completa | 863 aprovados, 2 ignorados, nenhuma falha |
| Comparação com executor experimental | 44 casos com igualdade de resumo, preenchimentos e curva detalhada |
| Qualidade | Build TypeScript/Vite, Ruff, Prettier e diff-check aprovados |
| Ativação local | API confirmou o parâmetro opcional com padrão falso; worker atualizado com fila vazia |

Consulte as [evidências do modo rápido](evidencias_reacao_rapida_v5_2026-12-31/validacao.md),
o [resumo das verificações](evidencias_reacao_rapida_v5_2026-12-31/summary.json),
o [log da API](evidencias_reacao_rapida_v5_2026-12-31/api-tests.txt),
o [build](evidencias_reacao_rapida_v5_2026-12-31/build.txt) e
as [comparações de replay](evidencias_reacao_rapida_v5_2026-12-31/replay-results.json).
Os dados e a suíte web detalhada permanecem em
`candlelab-web/output/validacao_reacao_rapida_v5_2026-12-31`.
As contagens desta rodada não devem ser somadas às rodadas históricas abaixo.

## Atualização de 31/12/2026 — custos e limites da validação

O contrato atual é `SECONDARY_SIGNALS@4`; a semântica e a compatibilidade histórica
estão descritas no [guia funcional](candles_auxiliares.md). Esta rodada acrescenta
estresse de custos sobre as 110 configurações congeladas das 21 estratégias e
22 sessões, incluindo 1m, 3m, 5m, 15m e 30m. Não houve reotimização.

| Verificação | Resultado desta rodada |
| --- | --- |
| Custos adversos | 330 simulações com liquidação: +5 bps, +10 bps e +10 bps com taxa dobrada |
| Equivalência financeira | 95 perfis comuns neutros reproduziram exatamente resumos e preenchimentos nativos |
| Preservação de risco | Bar up/down, Greedy e Technical Ratings usaram seus parâmetros nativos de slippage, preservando orçamento e proteções |
| Integridade | Saldo, quantidade, taxas, patrimônio, validade de sinais, relógio principal e pausa verificados; todos os cenários liquidados terminaram sem posição |
| Dados de mercado atuais | Cinco instantâneos públicos do livro BTCUSDT; nenhuma ordem enviada |
| Interface | 24 testes direcionados aprovados; TypeScript/Vite e Prettier aprovados |

As configurações positivas passaram de 40/110 na referência para 21/110 com
+5 bps, 16/110 com +10 bps e 9/110 com +10 bps e taxa dobrada. Esses resultados
não aprovam parâmetros para uso real nem estabelecem um ótimo global.

A descrição do contrato comum na interface agora explicita a substituição do
perfil financeiro nativo também quando os sinais são secundários. A explicação
de cobertura distingue a fonte secundária das intrabarras de execução.
Nenhuma nova falha no motor foi identificada nos cenários desta rodada.

Evidências preservadas:

- [Relatório de encerramento](evidencias_secundarios_v4_2026-12-31/encerramento.md)
- [Contagens verificadas](evidencias_secundarios_v4_2026-12-31/resumo.json)
- [Hashes das entradas locais](evidencias_secundarios_v4_2026-12-31/sha256.json)
- [Testes direcionados da interface](evidencias_secundarios_v4_2026-12-31/web-testes.txt)
- [Build](evidencias_secundarios_v4_2026-12-31/build.txt)
- [Plano prospectivo congelado](evidencias_secundarios_v4_2026-12-31/plano-prospectivo.json)
- [Observação atual do livro](evidencias_secundarios_v4_2026-12-31/livro-atual.json)

Os dados, scripts e preenchimentos detalhados permanecem localmente em
`candlelab-web/output/encerramento_analises_v4_2026-12-31`; as séries de entrada
estão em `candlelab-web/output/periodo_recente_v4_2026-12-31`. Essas pastas de
análise são ignoradas pelo Git. As contagens de testes anteriores não foram
somadas às 24 verificações desta rodada. Não houve alteração da API nesta etapa,
nem repetição de sua suíte; o build mantém o aviso conhecido de bundle grande.

**Pendências dependentes de dados:** a validação prospectiva foi congelada para
negociação em janeiro de 2027, com aquecimento desde 22/12/2026. No instante da
consulta, a fonte ainda estava em 31/12/2026; resultados futuros permanecem
indisponíveis. Spread, impacto e latência reais exigem dados representativos de
livro/negócios e preenchimentos do ambiente pretendido. Cinco instantâneos atuais
não reconstroem a liquidez histórica; tempo HTTP não é latência de execução.
Não foi criada automação nem enviada ordem.

## Atualização de 26/12/2026

A documentação de uso foi conferida contra o código local de `candlelab-web` e
`candlelab-api`. As evidências abaixo foram copiadas das execuções direcionadas
realizadas durante os ajustes. As contagens têm escopos sobrepostos e não devem
ser somadas como uma suíte única.

| Rodada | Resultado | Evidência |
| --- | --- | --- |
| Uma expansão por lista | 56 testes web aprovados: Estratégias, Comparar processamentos, Candles e Histórico | [Log](evidencias_ui_intervalos_2026-12-26/web-acordeao.txt) |
| Filtros condicionais nos detalhes | 19 testes web aprovados: valores ativos, estado desativado, compatibilidade histórica e comparação | [Log](evidencias_ui_intervalos_2026-12-26/web-filtros.txt) |
| Novos intervalos na API | 49 testes aprovados: importação, cobertura, vínculos, execução pelo worker e limites de aquisição | [Log](evidencias_ui_intervalos_2026-12-26/api-intervalos.txt) |
| Novos intervalos na interface | 24 testes aprovados: cadastro, edição de 3m/30m, compatibilidade de intervalos e gráfico secundário | [Log](evidencias_ui_intervalos_2026-12-26/web-intervalos.txt) |
| Parâmetros secundários no PDF | 2 testes direcionados aprovados: fonte/hash/filtros e aquecimento com filtro desativado | [Log](evidencias_ui_intervalos_2026-12-26/web-pdf.txt) |
| Build após inclusão de intervalos | TypeScript e Vite aprovados | [Log](evidencias_ui_intervalos_2026-12-26/build.txt) |

A API local também foi consultada em `GET /api/v1/instruments`: o catálogo anunciou
1m, 3m, 5m, 15m, 30m e 1h, com as durações correspondentes em
`acquisition_limits.interval_ms`. A consulta foi somente de leitura.

A primeira execução dos testes da API encontrou restrições de descritores no
sandbox e foi interrompida. A repetição no ambiente local passou nos 49 testes.
Na interface, três falhas iniciais nos testes de edição foram corrigidas: duas
verificações buscavam o seletor antes de abrir o formulário, e a terceira ainda
considerava apenas os três intervalos antigos. A repetição final passou nos 24 testes.

**Limites desta rodada:** não houve nova execução integral das suítes, nova
inspeção visual em navegador real nem renderização visual de PDFs. Os ajustes de
cores foram verificados por revisão do CSS e build; os testes do PDF verificam o
conteúdo gerado. Permanece o aviso de bundle maior que 500 kB, e a API emite aviso
de depreciação do portal AnyIO/Starlette. Não houve commit, publicação nem migração
de dados nesta atualização documental. As evidências mais antigas continuam abaixo.

## Atualização de 22/12/2026

Os resultados desta seção são das execuções realizadas durante a implementação e a
refatoração. A atualização documental registra essas evidências; não representa uma nova
execução integral das suítes nem uma nova inspeção em navegador.

| Verificação | Resultado e escopo |
| --- | --- |
| API, após aplicação no projeto original | **72 aprovados** em `test_secondary_refactoring.py`, `test_secondary_signals.py`, `test_visual_candles.py`, `test_edit_secondary.py` e `test_api_worker.py`. MongoDB simulado e fontes controladas. |
| API, regressões ampliadas em cópia isolada | **361 aprovados e 2 falhas** na rodada dos motores, perfil, fontes, janelas temporais, contratos restantes e reutilização de regras. As duas falhas revelaram um helper intrabar ainda necessário; ele foi restaurado antes da aplicação. |
| API, revalidação isolada após correção | **79 aprovados** em `test_secondary_refactoring.py`, `test_secondary_signals.py` e no arquivo completo `test_execution_profile.py`, incluindo os dois casos que falharam. O conjunto aplicado foi conferido contra os arquivos revisados. |
| Web, rodada ampla com paralelismo limitado | **785 aprovados, 8 falhas e 2 ignorados**, em 87 arquivos. Houve timeouts, dois testes antigos do formulário JSON e um caso de parser executado enquanto os arquivos ainda estavam em alteração. |
| Web, reexecução direcionada com um worker | **134 aprovados e 3 falhas**, em 12 arquivos; os demais casos da rodada ampla passaram. Restaram paginação de candles e os dois testes antigos de configuração. |
| Web, fechamento dos casos restantes | **15 aprovados** em `strategyConfigurations.test.tsx` e `listPagination.test.tsx`, após atualizar o fluxo de Machine Learning e os metadados do catálogo simulado. Os 7 testes de configuração e os 8 de paginação passaram. |
| Build final da interface | TypeScript e Vite aprovados; permanece o aviso de bundle maior que 500 kB. |
| Qualidade estática | Ruff dos arquivos Python alterados, Prettier dos arquivos da interface verificados e `git diff --check` aprovados. |

Todos os casos falhos da rodada ampla da web foram revalidados nas execuções direcionadas.
**Não houve uma nova rodada completa da web após as correções finais.** As evidências acima
não devem ser apresentadas como uma execução completa sem falhas. A validação da API
original foi direcionada; a suíte completa de milhares de testes não foi repetida nesta etapa.

Os dois testes antigos de `strategyConfigurations.test.tsx`, registrados como pendentes
em 21/12, foram atualizados para **Carregar fonte → Enviar JSON**. Continuam verificando
cancelamento sem criação de cadastro, rejeição de JSON inválido e preservação do nome e
conteúdo do arquivo. O teste de paginação usa a resposta atual do catálogo com vínculos;
um teste separado verifica o fallback para APIs anteriores.

### Cobertura acrescentada

- Identificação e carga do principal existente, com seus secundários, em modo de consulta.
- Listagem de principais, ícone de vínculos, detalhes, abas e edição de secundários.
- Intervalos disponíveis após cadastro e remoção; preservação dos conjuntos reutilizados
  ou compartilhados ao remover apenas o vínculo; bloqueio de exclusão física de fontes usadas.
- Seleção padrão de uma fonte única e seletor desabilitado quando não há fontes.
- Altura limitada do secundário, navegação compartilhada e preservação do ciclo de vida dos gráficos.
- Avaliação causal no intervalo menor, contexto principal fechado, ausência de uso de
  candles futuros, confirmação, corpo mínimo, pausa, posição e prioridade das saídas.
- Execução posterior ao sinal, custos, marcadores no principal e preservação de horários.
- Fonte, hash, intervalo e filtros por processamento; idempotência, divergência do snapshot,
  processamento trimestral e compatibilidade do modo somente principal.
- Validação OHLC compartilhada com regras de cobertura específicas; metadados de vínculos
  entre páginas, exclusão de vínculos inválidos da resposta e leitura em lote.
- Uso da fonte preservada no processamento em vez da seleção visual posterior da sessão.
- PDF com fonte, hash e filtros; exportação com identificação disponível mesmo quando a
  configuração histórica é inválida.

### Reprodução direcionada

Na raiz de `candlelab-api`:

```bash
.venv/bin/python -m pytest -q \
  tests/test_secondary_refactoring.py tests/test_secondary_signals.py \
  tests/test_visual_candles.py tests/test_edit_secondary.py tests/test_api_worker.py
```

O perfil completo e os testes de integridade do processamento secundário podem ser
revalidados com:

```bash
.venv/bin/python -m pytest -q \
  tests/test_secondary_refactoring.py tests/test_secondary_signals.py \
  tests/test_execution_profile.py
```

Na raiz de `candlelab-web`, o conjunto direcionado usado no fechamento da interface:

```bash
npm test -- --maxWorkers=1 --minWorkers=1 \
  src/test/listPagination.test.tsx src/test/sessionsListState.test.tsx \
  src/test/strategiesWorkspace.test.tsx src/test/secondaryRefactoring.test.ts \
  src/test/stopPresentation.test.tsx src/test/strategyConfigurations.test.tsx \
  src/test/runPdf.test.ts src/test/chart.test.tsx \
  src/test/secondaryProcessing.test.tsx src/test/secondaryAcquisition.test.tsx \
  src/test/candlesNavigation.test.tsx src/test/editCandles.test.tsx
npm run build
```

Os 12 arquivos foram executados com os resultados intermediários registrados acima; os
2 arquivos restantes foram então corrigidos e reexecutados. O comando reunido permite
reproduzir a cobertura direcionada com o estado final. Para uma nova rodada ampla, use
`npm test -- --maxWorkers=2 --minWorkers=1`, considerando os recursos disponíveis e os
timeouts do ambiente. Esta documentação não registra a execução posterior desses comandos.

### Limitações desta etapa

Não houve nova inspeção no Chrome real para o processamento secundário; as capturas de
21/12 abaixo verificam o modo visual então existente. Também não foram executados testes
com Binance, MongoDB ou Redis reais, implantação, migração de dados ou avaliação financeira
fora da amostra. Os filtros de entrada foram verificados quanto às regras e à causalidade,
sem demonstração de rentabilidade ou garantia de redução de sinais falsos.

## Registro histórico de 21/12/2026

O registro a seguir conserva os resultados e as limitações daquela data. A situação dos
dois testes de configuração da web foi atualizada na seção de 22/12 acima.

Implementação em `candlelab-api`, `candlelab-web` e `candlelab-docs`. Consulte o
[guia funcional e de contratos](candles_auxiliares.md).

### Resultados

| Verificação | Resultado |
| --- | --- |
| API, suíte completa sem integração | 5.016 aprovados, 5 falhas, 19 desmarcados na primeira rodada em cópia temporária |
| API, rechecagem nos caminhos finais | 31 aprovados: vínculo visual, preservação financeira, limites de aquisição e auditoria dos kernels |
| API, aquisição/armazenamento/Binance | 71 aprovados, excluindo a expectativa antiga da contagem de rotas; nova comparação financeira também passou separadamente |
| Web, suíte completa | 758 aprovados, 2 falhas, 2 ignorados |
| Web, regressões selecionadas | 51 aprovados na primeira rodada; 12 aprovados após aplicação nos caminhos finais; teste adicional cobre edição após sucesso |
| Build de produção | TypeScript e Vite aprovados, incluindo chunk do Web Worker |
| Ruff dos arquivos Python alterados | Aprovado |
| Documentação | Exemplos JSON válidos e links dos READMEs para o guia existentes nos três projetos |
| Chrome real, modo demo isolado | Aprovado em 1440px e 390px, sem overflow horizontal ou erros JavaScript |

Na primeira rodada completa da API, uma expectativa ainda não atualizada do catálogo
não incluía 15m. Essa expectativa foi atualizada e revalidada. Três testes de auditoria
falharam porque a cópia temporária não incluía `scripts/audit_strategy_logic.py`; os
três passaram nos caminhos finais. A única falha residual da API é
`test_errors_and_catalog_openapi`, que espera 28 rotas. Foi reproduzida no projeto
original: já havia 47 rotas antes desta alteração; agora há 48, incluindo o novo caminho.

As duas falhas residuais da web estão em `strategyConfigurations.test.tsx`:
`cancela a edição sem criar um cadastro e valida JSON auxiliar` e
`preserva o nome do arquivo auxiliar importado na configuração personalizada`.
Ambas procuram o rótulo antigo `Importar dados auxiliares JSON` e foram reproduzidas
no frontend original antes da aplicação das mudanças. Esses testes não foram alterados.

### Cobertura das verificações novas

- Importação por dois arquivos e aquisição Binance no mesmo fluxo, com ativo compartilhado.
- Cobertura efetiva até a última abertura auxiliar necessária para fechar o principal.
- Falha parcial, principal preservado e nova tentativa sem repetir sua aquisição.
- Status pendente ao editar o auxiliar após um carregamento concluído.
- Ordenação, duplicatas, lacunas, UTC, ativo, intervalos e cobertura inválidos.
- Reutilização por conteúdo, pares persistidos, seleção independente por sessão e exclusão.
- Agregação de grupos completos com precisão decimal e sinal associado por ocorrência.
- Sincronização entre resoluções, ausência de ciclos e cancelamento das inscrições.
- Comparação de eventos, indicadores, patrimônio, resumo financeiro e política entre
  sessões com e sem vínculo visual, sem preenchimento automático de intrabarras.
- No Chrome: reload da sessão, expansão/recolhimento, sinais separados, 1m/5m/15m,
  agregação de 6.000 candles em Worker, navegação, teclado e ausência de novas requisições
  HTTP ao trocar o intervalo.

As capturas e `results.json` estão em `output/candles_auxiliares/` no repositório de
documentação. O roteiro reproduzível está em
`candlelab-web/scripts/validate-secondary-chart.cjs`.

### Limites da verificação

Os testes da API usam MongoDB simulado e respostas Binance controladas. O teste de
navegador usa dados sintéticos no modo demonstração. Não foram realizadas consultas
Binance reais, testes de integração com MongoDB/Redis reais nem implantação.
A identificação do ativo em JSON depende da declaração do usuário: o array Binance
original não contém símbolo.
