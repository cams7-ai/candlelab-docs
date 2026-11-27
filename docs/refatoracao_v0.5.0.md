# Refatoração de manutenção — CandleLab 0.5.0

26/11/2026. Revisão da API e da web solicitada para reduzir duplicação, melhorar a legibilidade e facilitar a evolução do código. A versão permanece 0.5.0.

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

Resultados finais e evidências estão em [validação da refatoração](evidencias_refatoracao_v0.5.0/validacao.md), [comparação de compatibilidade](evidencias_refatoracao_v0.5.0/compatibility.json) e [navegador](evidencias_refatoracao_v0.5.0/results.json).

Sem dependências novas, migração de dados, limpeza de volumes Docker, commit ou deploy. Alterações anteriores dos repositórios foram preservadas; a aplicação usa preflight de hashes e backup.
