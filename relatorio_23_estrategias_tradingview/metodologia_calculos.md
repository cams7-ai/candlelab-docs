# Metodologia e cálculos detalhados

Este anexo explica os arquivos numéricos. Os gráficos são exemplos escolhidos retrospectivamente; as operações não foram filtradas antes da contabilização.

## Organização

| Arquivo | Conteúdo |
|---|---|
| `data/BTCUSDT-1h-historico-klines.json.gz` | Todos os candles efetivamente obtidos, no formato Binance de 12 campos; preços e volumes preservados como strings, tempos convertidos para milissegundos |
| `data/origem_dados.json` | Período, lacunas, URLs, horários de coleta e SHA-256 dos arquivos de origem |
| `calculos/indicadores_completos.json.gz` | Todas as séries intermediárias: variações, TR, ATR, RSI, bandas, médias, pivôs confirmados, SAR, Supertrend e votos dos 15 componentes do rating de médias |
| `calculos/NN-…-parametros.json` | Parâmetros específicos e referência aos comuns |
| `calculos/NN-…-completo.json.gz` | Sinais, níveis de ordens, eventos de execução/cancelamento, todas as operações, patrimônio por candle e ambiguidades |
| `calculos/NN-…-operacoes.csv` | Operações ganhadoras e perdedoras; saídas forçadas identificadas |
| `calculos/NN-…-patrimonio.csv.gz` | Caixa, BTC, patrimônio, trailing e estado de aquecimento por candle |
| `data/NN-…-exemplo.json` | Operação escolhida, janela, parâmetros e séries exatas usadas no gráfico |
| `data/NN-…-klines.json` | Candles do exemplo; array puro importável como klines Binance |

Os índices são inteiros começando em zero, compartilhados entre as séries e o histórico completo. Nos exemplos, `global_bar_indices` traduz o índice local para o global. Campos ausentes no aquecimento são `null`, nunca zero inventado. Em `equity`, a ordem das colunas está em `equity_columns`. As listas `buy_condition_indices` e `sell_condition_indices` contêm condições calculadas no fechamento; não significam ordens preenchidas. Stops registrados no índice t são níveis calculados no fechamento t, válidos a partir de t+1. Níveis não acionados expiram e podem ser renovados; no pivô, a ativação é controlada por nível. Uma saída Spot por sinal de short usa a quantidade já comprada.

O log registra ordens relevantes para a posição, inclusive rejeições/expirações/entradas ignoradas. Um sinal de venda sem BTC não produz uma venda a descoberto; sua condição continua preservada nos índices. Durante o aquecimento não se criam ordens. Uma compra Greedy adicional pode vir da regra dinâmica de candle verde com posição aberta; ela fica no log mesmo que não conste nos índices estáticos de gaps.

## Fórmulas e inicialização

Para cada trecho sem lacunas, O, H, L, C e V são abertura, máxima, mínima, fechamento e volume. Nenhuma série usa barra futura, exceto a espera explícita para confirmar um pivô.

- **SMA(p):** média aritmética das últimas p observações; exige p valores.
- **EMA(p):** α=2/(p+1), semente no primeiro valor, atualização αx+(1−α)EMA anterior. Não confundir com semente por SMA.
- **Wilder/RMA(p):** primeira média simples de p valores válidos; depois ((p−1)RMA anterior+x)/p.
- **True Range:** máximo entre H−L, |H−C anterior| e |L−C anterior|. Na primeira barra do trecho, TR=H−L.
- **ATR:** RMA do True Range, com período 10 ou 14 conforme a estratégia.
- **RSI14:** ganhos=RMA(max(ΔC,0),14), perdas=RMA(max(−ΔC,0),14); RSI=100−100/(1+ganhos/perdas). Perda zero com ganho positivo resulta em 100; ambos zero resultam em 50.
- **Bollinger:** SMA20 ± 2×desvio-padrão populacional dos 20 fechamentos, `ddof=0`.
- **Keltner desta edição:** EMA20 ± 1,5×ATR10 Wilder.
- **MACD:** EMA12−EMA26; sinal=EMA9 do MACD; histograma=MACD−sinal.
- **Momentum12:** C−C de 12 barras atrás; aceleração é a diferença de uma barra do momentum.
- **Estocástico:** raw=100(C−LL14)/(HH14−LL14), K=SMA3(raw), D=SMA3(K). Amplitude zero gera ausência de valor.
- **DMI/ADX:** +DM seleciona aumento positivo da máxima que supera o deslocamento da mínima; −DM seleciona o deslocamento positivo da mínima que supera o da máxima. DI±=100×RMA14(DM±)/ATR14; DX=100×|DI+−DI−|/(DI++DI−); ADX=RMA14(DX). No primeiro candle de cada trecho, DM é zero.
- **Pivôs 4/2:** o extremo da barra j só é confirmado em j+2 se for igual ao máximo/mínimo das sete barras j−4…j+2. Empates são aceitos. A série guarda o preço do extremo na barra de confirmação, nunca na barra passada.
- **SAR:** semente comprada, ponto inicial na primeira mínima; aceleração inicial e passo 0,02, máximo 0,20; restringe o ponto pelas duas barras anteriores, atualiza extremo e troca estado quando o preço atravessa o ponto. A implementação completa está no código. O exemplo opera por troca de lado confirmada, sem reivindicar equivalência à execução do built-in.
- **Supertrend:** bandas básicas HL2±3ATR10, continuidade das bandas e estado recursivo. A banda superior só sobe após o fechamento anterior superar a banda superior anterior; a inferior só desce após o fechamento anterior cair abaixo da banda inferior anterior. Inicialização vendedora na primeira ATR válida. A mudança de estado usa fechamento e banda final da barra.
- **WMA(p):** pesos crescentes 1…p do valor mais antigo ao mais recente.
- **HMA9:** WMA3(2×WMA4(C)−WMA9(C)); metade do período arredondada para baixo.
- **VWMA20:** SMA20(C×V)/SMA20(V).
- **Technical Ratings desta edição:** grupo permitido “MAs”, não o grupo combinado com osciladores. São 12 médias (SMA/EMA 10, 20, 30, 50, 100 e 200), HMA9, VWMA20 e o voto Ichimoku. Cada média vota +1 se C>média, −1 se C<média, zero na igualdade. O voto Ichimoku utiliza a ordenação direcional de conversão, base e spans, calculados sem deslocamento gráfico. A pontuação é a média dos 15 votos. Não há rating fictício nem oscilador senoidal. Este grupo e os limiares são documentados no [artigo oficial](https://www.tradingview.com/support/solutions/43000614331-technical-ratings/); detalhes de inicialização podem diferir da plataforma.

A inversão de sinais tem condições estritas e usa o valor anterior: crossover significa a>b agora e a≤b antes. Uma permanência acima/abaixo não é um novo crossover. O código contém as regras integrais para reprodução.

## Contabilidade

As hipóteses de custo são constantes e configuráveis no início de `scripts/gerar_relatorio.py`. Não representam a tabela de tarifas histórica nem sua conta Binance.

Para uma compra:

1. Preço efetivo = referência × (1+0,0005).
2. Orçamento normal = 95% do caixa; no Greedy, até 10% do caixa inicial.
3. Quantidade = piso(orçamento / [preço efetivo × (1+0,001)] / 0,00001) × 0,00001 BTC.
4. Taxa = quantidade × preço efetivo × 0,001 USDT.
5. Caixa reduz pelo notional mais a taxa. Custo da posição acumula todas as entradas, incluindo taxas.

Para uma venda:

1. Preço efetivo = referência × (1−0,0005).
2. Receita líquida = quantidade × preço efetivo × (1−0,001).
3. Lucro líquido = receita líquida − custo total acumulado da posição.
4. Retorno da operação = lucro líquido / custo acumulado × 100.

O patrimônio por fechamento é caixa+BTC×C. Drawdown é patrimônio/pico acumulado−1, medido apenas nos fechamentos; quedas intrabar podem ter sido maiores. Patrimônio com posição aberta não desconta uma taxa hipotética de liquidação em cada candle. A saída final efetiva inclui custos e é identificada como forçada.

O campo `slippage_vs_reference_usdt` mede o custo adverso implícito nos preços efetivos. Não subtraia esse campo outra vez do PnL: já está incorporado nos preços. O mesmo vale para as taxas incluídas no custo e na receita líquida.

O stop/trailing do Technical Ratings fixa ATR14 da barra de sinal anterior à entrada. Não recalcula a distância com ATR futuro. A máxima de uma barra atualiza o trailing somente para a próxima barra. A convenção de ATR fixo e a execução de proteção são hipóteses desta implementação.

O Greedy mantém TP/SL de 10 ticks (0,10 USDT com o tick assumido), sem transformar isso em 10%. Em BTC caro, custos podem exceder esse alvo. Isso pode impedir qualquer vencedor líquido. Não se aumenta o alvo depois de ver o resultado. São permitidas saídas protetivas após o limite de preenchimentos diário para não impedir a gestão do BTC existente; isso é uma adaptação explícita.

O limite diário da Bar up/down usa o pico do patrimônio observado no dia UTC, verificação por fechamento e ordem de saída para a próxima abertura. Não é uma garantia de perda máxima de 1%, porque gaps, custos e movimentos intrabar podem excedê-la. A posição ainda pode ser encerrada no primeiro preço após uma lacuna.

## Seleção e limitações

A simulação começa no passado com 10.000 USDT independentes por estratégia e reinveste conforme o caixa. Não há capital novo anual nem reposição a cada trade. Separadamente, a busca de exemplos usa sessões trimestrais independentes, iniciadas com 10.000 USDT e até 240 barras anteriores para aquecimento. Busca do trimestre mais recente para o mais antigo e para no primeiro com uma operação naturalmente encerrada e lucrativa; dentro dele escolhe a saída lucrativa mais recente. O teste contínuo permanece integral e não fornece necessariamente o exemplo escolhido. Liquidações por lacuna e fim da amostra são excluídas dessa seleção, mas permanecem na contabilidade. Cada índice escolhido pode ser conferido em `resumo_resultados.json`, no arquivo `NN-…-busca.json` e no anexo da sessão em `calculos/busca-trimestral/`. Nos anexos trimestrais, some `global_bar_offset` ao índice local para chegar ao índice do histórico completo. Períodos sem vencedor também são preservados. Um teste trimestral inicia sem BTC, não transporta posições de outro trimestre e não equivale a continuar uma carteira anterior. O primeiro trimestre disponível pode não ter 240 barras anteriores e usa 240 barras iniciais para aquecimento.

O período exato aparece no relatório e em `data/origem_dados.json`. A lista de lacunas distingue uma falha real de continuidade de um preço inventado. Os arquivos mensais são conferidos pelo SHA-256 publicado. O complemento do último mês é uma resposta da API, sem CHECKSUM publicado equivalente; a integridade local do pacote é registrada no manifesto.

Não há reconstrução de trades individuais, livro de ofertas, latência, ordens parcialmente preenchidas, liquidez disponível, descontos BNB, tarifas históricas da conta, tributação, empréstimos ou funding. Tick, step e mínimo são hipóteses fixas, não filtros históricos verificados. O motor não limita a participação no volume. Esses limites impedem chamar a execução de “resultado real de negociação”, ainda que todos os candles sejam reais.

## Reprodução e validação

Python 3.11+ e bibliotecas listadas em `requirements.txt`:

```bash
python3 -m pip install -r requirements.txt
python3 scripts/validar_pacote.py
python3 scripts/testar_motor.py
python3 scripts/gerar_relatorio.py
```

A geração é offline: usa os 111 arquivos ZIP mensais e o complemento de API já preservados em `fontes`. As configurações ficam no código e nos JSONs. Alterar parâmetros e executar novamente cria outro estudo; não confundir com o estudo entregue.

Para abrir os anexos em texto ou em uma planilha:

```bash
python3 scripts/descompactar_anexos.py
```

O arquivo `SHA256SUMS` descreve os bytes da versão entregue. Após uma nova geração ou descompactação, novos arquivos podem aparecer e o manifesto original continua descrevendo a edição recebida.
