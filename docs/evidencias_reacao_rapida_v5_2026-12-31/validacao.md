# Reação rápida opcional — validação de 31/12/2026

A opção **Reação rápida — executar na próxima abertura secundária** foi adicionada
em **Novo processamento → Intervalos dos sinais e das execuções**. Começa
desmarcada e fica disponível após habilitar os sinais e escolher a fonte.

- Desmarcada: contrato @4, ordens na próxima abertura principal.
- Marcada: contrato @5, ordens na próxima abertura secundária, inclusive saídas
  de risco agendadas após o fechamento secundário.
- Contexto principal fechado e aquecimento alinhado preservados.
- Liquidação final, quando solicitada no modo rápido, na última abertura
  secundária; novas entradas bloqueadas nessa janela.
- O valor falso é omitido da configuração serializada. Os snapshots @1–@4 não
  são migrados nem reinterpretados. Os hashes de regressão históricos passaram,
  incluindo uma referência @4 capturada antes desta alteração.
- Detalhes e PDF identificam o intervalo e o modo. A projeção das execuções no
  secundário usa o horário registrado, preservando a curva detalhada e o CSV.

## Verificações

- 707 testes direcionados da API passaram: novo modo, versões históricas,
  sinais, ordens, risco, API/worker, idempotência, séries e perfis.
- 863 testes da suíte web completa passaram; 2 foram ignorados e nenhum falhou.
- TypeScript/Vite, Ruff dos arquivos Python alterados, Prettier e diff-check
  passaram. Permanece o aviso conhecido de bundle maior que 500 kB.
- 44 comparações com dados históricos: 22 sessões (21 estratégias) em 30m,
  com taxa original e dobrada, reproduziram exatamente resumo, preenchimentos
  e curva detalhada do executor experimental quando ambos usaram a última
  abertura secundária como horário terminal.
- A API foi atualizada e o worker reiniciado após confirmar fila sem tarefas.
  Nenhum processamento de validação foi criado na aplicação real; os testes
  API/worker usaram armazenamento em memória.

## Limites

A comparação experimental anterior entre relógios fixava a última abertura
principal nos dois modos para isolar o efeito da execução. O contrato @5 usa o
terminal secundário; a configuração final deve ser recalculada como selecionada.

O modo reage a candles secundários fechados, sem preenchimentos intrabar.
Ordens condicionais exigem gatilho/limite satisfeito na abertura selecionada e
não criam execução sem abertura futura. Custos, tamanho da entrada, proteções e
pausa continuam aplicáveis. A opção pode melhorar ou piorar os resultados e não
aprova automaticamente nenhuma configuração para uso real.
