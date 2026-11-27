# Validação do fechamento 0.5.0

26/11/2026. Alterações preparadas em `/tmp/candlelab-v050-remaining`, aplicadas em API/web com backup em `/tmp/candlelab-v050-remaining-backup` e conferência dos hashes finais.

| Verificação | Resultado |
|---|---|
| API `pytest -q -m 'not integration'` | 1.603 aprovados, 14 integrações desmarcadas; 188,82s |
| Integração no MongoDB original, porta 27017 | 14 aprovadas, 1.603 desmarcados; 16,40s |
| Testes novos/afetados API | 11 aprovados |
| Web `yarn test --maxWorkers=2 --minWorkers=1` | 298 aprovados, dois HTTP opt-in ignorados; 37 arquivos; 94,21s |
| Testes novos/afetados web | 25 aprovados; três específicos repetidos após ajuste visual |
| Ruff check e format | Aprovados; 140 arquivos Python formatados |
| Prettier / TypeScript | Aprovados |
| Builds conectado/demo | Aprovados; aviso de chunk principal acima de 500 kB |
| Compatibilidade histórica | 136 contratos de indicadores, 64 contratos de estratégias e 34.000 pontos idênticos |
| Aplicação | 31 arquivos, hashes finais e importações reais conferidos; git diff --check aprovado |
| Chrome com serviços reais | Mock pelo formulário, diagnóstico persistido, tabela MTF, PDF, trimestres auxiliares e layout 1440/390 aprovados |

A inspeção do primeiro PDF encontrou números de rating com precisão extensa que escondiam colunas na rolagem interna. A apresentação foi ajustada para quatro casas, com valor completo no título da célula e API/JSON/CSV preservados. A nova exportação foi renderizada e inspecionada com as cinco colunas visíveis no desktop.

Os testes validam confirmação/causalidade MTF e comparação independente com barras agregadas, primeiro período parcial, rejeição de timeframe inferior, recortes de fontes aninhadas/salvas, idempotência, rejeição antes de criar filhos, liquidação do motor auxiliar e de duas pernas, reconciliação patrimonial e diagnóstico de mock.

O MongoDB original respondeu a ping em 0,010s, escrita em 0,018s, índice único em 0,032s e remoção do banco UUID em 0,001s. O bloqueio DDL anterior não se reproduziu. Nenhum container ou volume original foi apagado. Bancos UUID de integração/navegador e processos próprios foram removidos. Não foi aplicado flush no Redis.

Evidências: [navegador](results.json), [desktop](remaining-1440.png), [celular](remaining-390.png), [PDF renderizado](remaining-pdf.png), [compatibilidade](compatibility.json) e [manifesto de aplicação](arquivos_aplicados.json).

Permanece um aviso de depreciação do portal AnyIO/Starlette. Não houve commit ou deploy. Os logs completos e PDF de teste ficam no diretório temporário; a evidência selecionada está preservada nesta pasta.
