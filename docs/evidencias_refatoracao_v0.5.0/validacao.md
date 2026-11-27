# Validação da refatoração 0.5.0

26/11/2026. Árvore preparada em `/tmp/candlelab-v050-refactor` e aplicada nos projetos reais com backup em `/tmp/candlelab-v050-refactor-backup`.

| Verificação | Resultado |
|---|---|
| API, suíte geral | 1.603 aprovados, 14 integrações desmarcadas; 188,74s |
| MongoDB/Redis reais | 14 integrações aprovadas, 1.603 desmarcados; 18,85s |
| API, testes afetados | 73 aprovados |
| Web, suíte geral | 301 aprovados, dois HTTP opt-in ignorados; 38 arquivos; 104,98s |
| Web, testes afetados | 43 aprovados |
| Ruff check / format | Aprovados; 145 arquivos Python formatados |
| Prettier / TypeScript | Aprovados |
| Builds conectado/demo | Aprovados |
| Replay comparativo | 137 contratos de indicadores, 64 de estratégias, 34.250 pontos e 203 pedidos de processamento idênticos |
| Navegador | Análise, mock, Ratings MTF, PDF, trimestres auxiliares e telas 1440/390 aprovados |
| Aplicação | 24 arquivos com hashes finais conferidos; importações reais e git diff --check aprovados |

Os testes adicionais da web cobrem snapshots corrompidos, listas de timeframes estruturalmente inválidas e seleção de intrabarras provenientes da segunda página. A recuperação segura não modifica os estudos válidos.

O replay comparou parâmetros, políticas, metadados, snapshots de configurações e hashes persistidos. [Comparação](compatibility.json). A redução de 310 para 92 linhas no serviço principal representa separação de responsabilidades; o código de preparação e validação continua presente em módulos nomeados e reutilizáveis.

Chrome executado com API/worker reais e banco UUID exclusivo na instância MongoDB original. Processos próprios encerrados e banco exclusivo removido. Nenhum container/volume original foi removido. PDF exportado, renderizado e inspecionado.

Avisos preexistentes: portal AnyIO/Starlette depreciado e chunk principal do Vite acima de 500 kB. Não impediram as validações. Sem nova dependência, migração, commit ou deploy.

Evidências: [navegador](results.json), [desktop](remaining-1440.png), [celular](remaining-390.png), [PDF renderizado](pdf-renderizado.png) e [manifesto aplicado](arquivos_aplicados.json).

Logs completos e backup estão nos diretórios temporários mencionados e podem ser removidos pelo sistema; evidências selecionadas ficam preservadas nesta pasta.
