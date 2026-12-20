# Fonte de Momentum + Ranking de moedas — exemplo 18

Em **Novo processamento → MOMENTUM_RANKING@2 → Fonte de Momentum + Ranking de moedas → Fonte de BTCUSDT → Carregar fonte**, escolha **Consultar fonte** ou **Enviar JSON**. As fontes ficam na biblioteca, filtradas por estratégia, ativo e moeda. O snapshot selecionado acompanha o processamento em `parameters.auxiliary_json`; carregar uma fonte não inicia o processamento.

O seletor **Fonte da consulta** oferece:

- **Binance oficial · BTCUSDT + ETHUSDT**: busca candles históricos reais dos dois pares por HTTP e calcula ROC e liquidez disponíveis antes de cada abertura da sessão. Não exige chave de API.
- **Demonstração — Mockoon Momentum Ranking 18**: carrega 66 observações sintéticas por HTTP e verifica os mesmos dados por WebSocket. Preserva integralmente [momentum-ranking-data-01.json](../tutorial_estrategias_cripto_candles/data/momentum-ranking-data-01.json).

A fonte exige sessão **BTCUSDT em USDT**. Cada observação tem `open_time_ms` e `universe`, com `roc` e `liquidity` como strings decimais por ativo. ROC pode ser negativo e liquidez pode ser zero. O universo precisa incluir BTCUSDT e pelo menos outro ativo; são exigidas aberturas únicas, crescentes e cobertura exata do dataset. Os limites são 8 MiB e 100000 observações. Importação JSON permite outros universos; as consultas integradas usam o universo fixo **BTCUSDT/ETHUSDT**, sem representar toda a Binance.

## Seleção por ranking nas combinações

O componente **RANKING_CONFIRMATION@2** usa o mesmo seletor **Fonte de Momentum + Ranking de moedas** no cadastro de **Combinações**, nos grupos internos e na edição de parâmetros de **Novo processamento**. As opções são as mesmas: **Binance oficial · BTCUSDT + ETHUSDT**, **Demonstração — Mockoon Momentum Ranking 18**, **Enviar JSON** e biblioteca de fontes.

- Ao abrir o cadastro a partir de uma sessão, os candles dessa sessão definem a referência. No cadastro sem sessão, selecione **Candles de referência do ranking** entre os datasets BTCUSDT/USDT carregados.
- Em **Configurar consulta oficial**, os campos **Período do ROC da fonte** e **Período da liquidez da fonte** permitem configurar a consulta oficial, com padrões 5 e 20. Após alterá-los, consulte novamente. Essas janelas configuram a aquisição; os parâmetros de seleção do componente continuam sendo `top_n`, `min_liquidity` e `min_roc`.
- A biblioteca é compartilhada com `MOMENTUM_RANKING@2`; as mesmas rotas `/external-sources/momentum-ranking/binance` e `/mockoon` são utilizadas, sem criar outro ambiente Mockoon ou novas variáveis.
- A seleção salva o universo em `parameters.auxiliary_json` e o nome da fonte em `auxiliary_filename` do membro `RANKING_CONFIRMATION@2`. A estratégia do membro permanece inalterada. O snapshot é preservado ao salvar e reabrir a combinação, inclusive dentro de grupos.
- No processamento, a referência vem da sessão. A execução exige uma observação para cada abertura dos candles; uma fonte de outro período não permite iniciar o processamento. Carregar uma fonte nos parâmetros da execução não altera o cadastro original.

O contrato histórico `RANKING_CONFIRMATION@1` mantém o editor JSON. O componente `@2` continua sendo **filtro de compra**: perder elegibilidade não cria uma ordem de venda na combinação. Reutilizar o universo do exemplo 18 não implica reproduzir o resultado da estratégia completa `MOMENTUM_RANKING@2`, pois os sinais dependem dos demais componentes e das regras da combinação.

## Metodologia oficial

A Binance fornece candles; o CandleLab calcula o ranking auxiliar. Para uma observação na abertura `t`, com `p=roc_period` e `L=liquidity_period`:

- `roc = (close_anterior / close_de_p_candles_antes_do_anterior - 1) * 100`;
- `liquidity = soma do quote asset volume dos L candles anteriores`, em USDT;
- somente candles encerrados antes de `t` participam; nenhum fechamento ou volume do candle iniciado em `t` entra no snapshot;
- a consulta inclui `max(p+1, L)` candles de aquecimento antes da primeira abertura e pagina em lotes de até 1000. Falta de histórico, lacunas ou dados inválidos impedem a publicação;
- os resultados são arredondados a 12 casas decimais, sem conversão dos cálculos para ponto flutuante binário.

Na interface, `p` acompanha **roc_period** e `L` acompanha **volume_period**, com padrões 5 e 20. Após alterar essas janelas, consulte novamente para selecionar uma fonte calculada com as novas janelas. Snapshots já salvos permanecem imutáveis. A janela de liquidez usa volume em USDT; o filtro interno de momentum usa a média do volume base dos candles BTC da sessão. São medidas distintas.

O motor ordena o universo elegível por ROC decrescente e resolve empates por símbolo. Em `@2`, BTC precisa estar presente no universo filtrado por liquidez, dentro de `top_n` e com ROC estritamente acima de `min_roc`. O sinal de momentum continua calculado dos candles BTC da sessão. A fonte oficial não comprova a origem desses candles importados nem reproduz necessariamente os resultados do cenário sintético.

Referência: [Binance Spot — Kline/Candlestick data](https://developers.binance.com/docs/binance-spot-api-docs/rest-api/market-data-endpoints). A fonte oficial usa HTTP histórico. O WebSocket do Mockoon é um protocolo local de replay, sem equivalência com um stream oficial de ranking.

## Configuração do Mockoon

Na raiz de `candlelab-docs`, com Mockoon CLI 9 ou superior:

```bash
mockoon-cli start \
  --data docs/mockoon/open-interest.json \
         docs/mockoon/analyst-price-target.json \
         docs/mockoon/arbitragem.json \
         docs/mockoon/market-making.json \
         docs/mockoon/pairs-trading.json \
         docs/mockoon/machine-learning.json \
         docs/mockoon/momentum-ranking.json \
  --disable-log-to-file \
  --disable-admin-api
```

Para executar apenas este ambiente, use `--data docs/mockoon/momentum-ranking.json`. Sua porta é **3008**. O replay Scalping permanece separado:

```bash
../candlelab-api/.venv/bin/python scripts/serve-scalping-spot-replay.py --port 3003
```

Configure no processo da API (`candlelab-api/.env`) e reinicie-o:

```dotenv
CANDLELAB_MOMENTUM_RANKING_MOCK_REST_URL=http://127.0.0.1:3008
CANDLELAB_MOMENTUM_RANKING_MOCK_WS_URL=ws://127.0.0.1:3008
```

As URLs são bases, sem caminhos de endpoint. O Compose repassa ambas as variáveis; recrie o serviço da API após alterar a configuração. Em Docker, use um endereço do Mockoon alcançável pelo contêiner. A fonte oficial usa um endereço fixo de produção e funciona sem essas variáveis.

## curl — Mockoon HTTP

```bash
export CANDLELAB_MOMENTUM_RANKING_MOCK_REST_URL=http://127.0.0.1:3008
export CANDLELAB_MOMENTUM_RANKING_MOCK_WS_URL=ws://127.0.0.1:3008

# Manifesto, universo, timestamps e hash do replay
curl --fail-with-body "$CANDLELAB_MOMENTUM_RANKING_MOCK_REST_URL/v1/mock-info"

# Universo BTC/ETH do exemplo 18
curl --fail-with-body --get \
  "$CANDLELAB_MOMENTUM_RANKING_MOCK_REST_URL/v1/ranking" \
  --data-urlencode "symbol=BTCUSDT" \
  --data-urlencode "interval=1h" \
  --data-urlencode "startTime=1768176000000" \
  --data-urlencode "endTime=1768410000000" \
  --data-urlencode "limit=1000"

# Array para importar pela aba Enviar JSON
curl --fail-with-body \
  "$CANDLELAB_MOMENTUM_RANKING_MOCK_REST_URL/v1/momentum-ranking/observations" \
  --output /tmp/momentum-ranking-source.json
```

`/v1/ranking` retorna `synthetic=true`, símbolo, intervalo e `observations`. Aceita somente BTCUSDT/1h, com filtros temporais inclusivos e `limit` de 1 a 1000 (padrão 500) aplicado após a filtragem.

## WebSocket do Mockoon

Com `jq` e `wscat` instalados, após os `export` acima:

```bash
SHA=$(curl -fsS "$CANDLELAB_MOMENTUM_RANKING_MOCK_REST_URL/v1/mock-info" | jq -r '.replay.sha256')
wscat -H "Content-Type: application/json" \
  -c "$CANDLELAB_MOMENTUM_RANKING_MOCK_WS_URL/ws/btcusdt@ranking?symbol=BTCUSDT&interval=1h&replay=MOMENTUM_RANKING_18&sha256=$SHA"
```

Envie uma abertura do tutorial:

```json
{"open_time_ms":1768176000000}
```

A resposta contém `event="ranking"`, `symbol="BTCUSDT"`, `interval="1h"` e `observation` com o universo correspondente. O protocolo `MOMENTUM_RANKING_REPLAY@1` é conversacional, com timestamps históricos e dados sintéticos. A API verifica manifesto, hash e igualdade HTTP/WebSocket antes de publicar; divergências não criam fontes parciais.

## curl — Binance oficial

Para obter os candles usados no cálculo com janelas padrão, incluindo os 20 candles de aquecimento anteriores à primeira abertura e terminando no candle anterior à última observação:

```bash
for SYMBOL in BTCUSDT ETHUSDT; do
  curl --fail-with-body --get \
    "https://data-api.binance.vision/api/v3/klines" \
    --data-urlencode "symbol=$SYMBOL" \
    --data-urlencode "interval=1h" \
    --data-urlencode "startTime=1768104000000" \
    --data-urlencode "endTime=1768406400000" \
    --data-urlencode "limit=1000" \
    --output "/tmp/ranking-$SYMBOL-klines.json"
done
```

Essas respostas são candles no formato Binance; ainda precisam do cálculo de ROC e liquidez. Para obter diretamente uma fonte pronta pela API do CandleLab, use as rotas abaixo.

## curl — CandleLab

Importe [momentum-ranking-binance-klines.json](../tutorial_estrategias_cripto_candles/data/momentum-ranking-binance-klines.json) como BTCUSDT/1h e substitua o ID do dataset:

```bash
# Consulta e cálculo oficial; janelas padrão do formulário
curl --fail-with-body \
  "http://127.0.0.1:8000/api/v1/external-sources/momentum-ranking/binance" \
  -H "Content-Type: application/json" \
  --data '{"dataset_id":"ID_DO_DATASET_BTCUSDT","roc_period":5,"liquidity_period":20}'

# Replay do exemplo 18 com verificação HTTP/WebSocket
curl --fail-with-body \
  "http://127.0.0.1:8000/api/v1/external-sources/momentum-ranking/mockoon" \
  -H "Content-Type: application/json" \
  --data '{"dataset_id":"ID_DO_DATASET_BTCUSDT"}'
```

A rota oficial retorna `source` iniciado por `BINANCE_MOMENTUM_RANKING@2 — klines BTC/ETH`, incluindo janelas e versão da metodologia e `synthetic=false`; a demonstração retorna `source=MOCK_MOMENTUM_RANKING@2 — HTTP/WebSocket` e `synthetic=true`. Repetir a mesma consulta preserva a identidade da fonte. O replay exige BTCUSDT/1h e aberturas cobertas pelas 66 observações; seus dados permanecem fixos ao alterar parâmetros. Sem configuração do mock, retorna 503 `PROVIDER_NOT_CONFIGURED`. A importação genérica `POST /api/v1/external-sources` também aceita `indicator_id=MOMENTUM_RANKING@2`, `symbol`, `currency`, `name`, `source` e `snapshot_json`.

## Resultado reproduzido em @2

Use capital **1000 USDT**, taxa **0.001**, passo **0.000001** e padrões: `stop_pct="3"`, `roc_period=5`, `ema_period=10`, `volume_period=20`, `top_n=3`, `min_liquidity="1000000"`, `min_roc="0"`.

| Medida | Resultado do motor |
| --- | --- |
| Observações do universo | 66 |
| Compras / vendas / operações encerradas | 6 / 6 / 6 |
| Caixa e patrimônio finais | 999.36885350008 USDT |
| Posição final | 0 BTC |
| Taxas totais | 11.97403375992 USDT |
| Lucro realizado | -0.63114649992 USDT |
| Retorno | -0.063114649992% |

O replay produz o mesmo resultado completo que o auxiliar original **com esses parâmetros padrão**. O processamento usa a regra corrigida `@2`, sinais no fechamento e execução na abertura seguinte, com taxas e passo de quantidade. A versão histórica `@1` permanece compatível nos processamentos antigos.

O [exemplo 18 do tutorial](../tutorial_estrategias_cripto_candles/tutorial_estrategias_cripto_candles.md#18--momentum--ranking-de-moedas) foi atualizado em 19/12/2026 conforme o processamento `6af67e7093484d3fb6db115cee2234b1`: usa o mesmo auxiliar, mas `ema_period=2`, `volume_period=2` e `min_roc="-1"`. Essa configuração encerra seis operações, com patrimônio final de **1005.98648245076 USDT**, taxas de **12.05268286924 USDT** e retorno de **+0.598648245076%**. O gráfico e os JSONs do tutorial refletem essa execução; a tabela acima continua documentando o cenário padrão de verificação do Mockoon.

## Regenerar e verificar

```bash
python scripts/build-momentum-ranking-mockoon.py
../candlelab-api/.venv/bin/python -m pytest scripts/test_momentum_ranking_mockoon.py -q
```

Os testes usam Mockoon real em porta temporária e MongoDB em memória. Conferem filtros, as 66 observações, deduplicação, resultado completo do motor e rejeição de divergência WebSocket, inclusive tipos de timestamp.
