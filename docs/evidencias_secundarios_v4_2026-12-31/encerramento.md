# Encerramento das análises viáveis — custos adversos

Foram concluídas 330 simulações de estresse e 95 controles de equivalência, com as mesmas 110 configurações e cinco fontes do período recente. A janela de dados vai de 25/11/2026 a 31/12/2026 18:59:59,999 UTC, com negociação a partir de 05/12 após 240 candles principais de aquecimento. Não houve busca de parâmetros.

## Preservação das regras financeiras

Bar up/down, Greedy e Technical Ratings mantiveram seu motor financeiro nativo; somente o parâmetro nativo de slippage foi aumentado. Para as demais estratégias, um perfil comum neutro (alocação 100%, nocional mínimo zero e stop/alvo comuns desativados) foi comparado com a execução nativa: os 95 controles reproduziram exatamente os resumos e os preenchimentos anteriores antes de adicionar slippage.

Assim, a comparação evita confundir o custo adicional com mudança de orçamento ou retirada das proteções nativas. A alteração de custos pode mudar a trajetória da carteira e as decisões de risco posteriores. Todos os cenários usam a liquidação na última abertura principal.

## Resultados agregados

O slippage indicado é adicional, por preenchimento e adverso nos dois lados. Para os três motores nativos que já usavam 5 bps, os totais tornam-se 10 ou 15 bps; os demais passam de zero para 5 ou 10 bps. É um teste de sensibilidade, sem calibragem por livro de ofertas, spread observado ou latência real.

| Cenário | Positivas | Negativas | Zero |
|---|---:|---:|---:|
| Referência com liquidação | 40 | 69 | 1 |
| +5 bps, taxa original | 21 | 88 | 1 |
| +10 bps, taxa original | 16 | 93 | 1 |
| +10 bps, taxa dobrada | 9 | 100 | 1 |

## RSI nas cinco fontes

| Fonte | Referência | +5 bps | +10 bps | +10 bps e taxa dobrada |
|---|---:|---:|---:|---:|
| 1m | -2.27% | -3.63% | -4.97% | -7.59% |
| 3m | -4.85% | -9.04% | -13.04% | -20.52% |
| 5m | -7.02% | -9.40% | -11.73% | -16.20% |
| 15m | 4.70% | 3.56% | 2.42% | 0.19% |
| 30m | 2.16% | 1.76% | 1.35% | 0.54% |

## Observações atuais do livro de ofertas

Foram consultados cinco instantâneos públicos de BTCUSDT, com 100 níveis por lado, sem envio de ordens. O spread observado ficou entre 0.002030 e 0.002031 bps. Os horários da fonte, níveis e estimativas completas estão em livro_atual.json.

Nos 10 pares de cálculos para nocionais de 1.000 e 10.000 USDT, houve cobertura exibida suficiente para compra em 10 e venda em 10. As varreduras teóricas supõem quantidades contínuas e ignoram taxas, filtros de lote, cancelamentos e concorrência por liquidez.

Essa observação breve não calibra o custo histórico das operações nem garante esse spread em outro horário. O tempo HTTP registrado é a ida e volta da consulta de dados; não mede a latência de execução de uma ordem. Por isso, não se alterou o slippage padrão a partir destes cinco livros.

Fonte: [documentação oficial de dados de mercado da Binance](https://developers.binance.com/en/docs/catalog/core-trading-spot-trading/api/rest-api/market), endpoint GET /api/v3/depth.


## Verificação e conclusão

Todas as novas simulações reconciliaram saldo, quantidade, patrimônio e taxas. Foram verificadas a validade do sinal, a execução na abertura principal, a pausa configurada e a curva detalhada. Os cenários terminaram sem posição aberta e sem P&L não realizado. Não foi detectada nova falha de execução nos casos examinados.

A interface foi revisada para esclarecer que o contrato financeiro comum substitui os custos, orçamento e proteções correspondentes do perfil nativo também no modo secundário. A descrição de intrabarras foi ajustada ao relógio de execução efetivamente selecionado.

## Pendências que dependem de novos dados

- Validação prospectiva: exige candles produzidos após o congelamento da configuração. O plano existente começa em 01/01/2027; a fonte consultada ainda estava em 31/12/2026. Não há resultado a declarar antes desses dados existirem.
- Calibragem de spread, liquidez, impacto e latência: exige observações de livro/negócios e/ou preenchimentos representativos do ambiente pretendido. OHLCV e slippage fixo não fornecem essas medições.
- Nenhum parâmetro foi aprovado ou substituído automaticamente. A lista de resultados positivos é descritiva e não representa configuração ótima nem prova de rentabilidade futura.

Resultados completos: resultados.json e resultados.csv. Parâmetros congelados e origem: plano.json e a pasta irmã periodo_recente_v4_2026-12-31. Os arquivos case-*.json preservam os preenchimentos e os controles neutros. sha256.json identifica os scripts, o plano e as séries de entrada.
