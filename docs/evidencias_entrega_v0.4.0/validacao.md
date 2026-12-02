# Validação da entrega consolidada 0.4.0

26/11/2026. Testes executados sobre a árvore preparada em `/tmp/candlelab-v050-consolidated`, antes da aplicação com conferência SHA-256.

| Verificação | Resultado |
|---|---|
| API `pytest -q -m 'not integration'` | 1.594 aprovados, 14 integrações desmarcadas; 202,28s |
| Integrações `pytest -q -m integration` | 14 aprovadas, 1.594 desmarcados; 20,07s |
| Web `yarn test --maxWorkers=2 --minWorkers=1` | 295 aprovados, dois HTTP opt-in ignorados; 36 arquivos |
| Ruff check / format | Aprovados; 138 arquivos Python formatados |
| Prettier | Aprovado |
| TypeScript e builds conectado/demo | Aprovados |
| Compatibilidade | 124 contratos de indicadores, 62 de estratégias e 31.000 pontos idênticos |
| Mapa de cobertura | 127 fichas de indicadores e 23 estratégias, todos os IDs/caminhos conferidos |
| Referências | Fixtures externas 4.000 barras; 1.500 minutos reconstruídos em 25 horas; hashes de origem preservados |
| Chrome real | Anexos, fontes, exportações, intrabarras, trimestres, OHLC de volume e PDF, em 1440/390px |

A execução web inicial com concorrência padrão teve três timeouts de 5s; a suíte completa passou com dois workers, sem aumentar os timeouts nem alterar as expectativas. Uma tentativa com apenas maxWorkers foi rejeitada pelo pool por conflito com o mínimo padrão e corrigida com minWorkers=1. A API em sandbox ficou bloqueada nos testes HTTP; processos próprios foram encerrados e a suíte passou com sockets/threads locais autorizados. Há um aviso de depreciação AnyIO/Starlette.

MongoDB de produção local não foi reiniciado. Por bloqueio de DDL na instância original, integrações e navegador usaram MongoDB 7.0.16 temporário na porta 27028, banco UUID exclusivo e chaves Redis isoladas. Resultados aprovados não certificam a saúde da instância original.

Os logs completos e backup da aplicação ficam em `/tmp/candlelab-v050-consolidated` e `/tmp/candlelab-v050-consolidated-backup`; o diretório temporário pode ser limpo pelo sistema. Evidências selecionadas são preservadas nesta pasta. Não houve commit ou deploy.

Aplicação concluída: **81 arquivos** (50 API / 31 web), hashes finais conferidos nos diretórios reais, catálogo/rota/dependência importados no ambiente instalado e `git diff --check` aprovado nos arquivos alterados. Ajuste final de nomenclatura de dias para períodos: 14 testes afetados aprovados. [Manifesto SHA-256](arquivos_aplicados.json).

Última conferência no Chrome aprovada após a correção de texto; PDF final renderizado e inspecionado. API/worker/preview temporários encerrados, banco UUID do navegador removido e container MongoDB temporário `candlelab-consolidated-mongo-ee048afabad6` removido com seu volume anônimo.
