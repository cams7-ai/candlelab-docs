# Fonte de Pairs Trading — Binance oficial e Mockoon

Em **Novo processamento → PAIRS_TRADING@1 → Fonte de Pairs Trading → Fonte de BTCUSDT → Carregar fonte → Consultar fonte**, escolha:

- **Binance oficial · ETHUSDT**: consulta candles históricos reais de ETHUSDT pela API pública, sem chave de API. Usa o intervalo e os timestamps do dataset BTCUSDT da sessão. Aceita apenas candles de ETH encerrados.
- **Demonstração — Mockoon Pairs Trading 11**: consulta candles ETHUSDT sintéticos por HTTP e verifica os mesmos dados em eventos WebSocket de replay, preservando as 66 observações de `pairs-trading-data-01.json`.

Clique em **Consultar e carregar fonte** para salvar o snapshot na biblioteca e selecioná-lo. Isso não inicia o processamento. A aba **Enviar JSON** e a seleção de fontes salvas continuam disponíveis. Fontes são filtradas por estratégia, ativo e moeda; a cobertura é validada antes da seleção.

A estratégia exige sessão **BTCUSDT** e usa **ETHUSDT** como ativo auxiliar. `eth_price` é a abertura de ETH; `eth_close` é seu fechamento. O motor utiliza a abertura para executar a perna ETH e o fechamento somente no fechamento do candle, para a razão BTC/ETH, o patrimônio e o empréstimo. O fechamento não é tratado como informação disponível na abertura.

## Configurar o Mockoon

Na raiz de `candlelab-docs`, com Mockoon CLI 9 ou superior:

```bash
mockoon-cli start \
  --data docs/mockoon/pairs-trading.json \
  --disable-log-to-file \
  --disable-admin-api
```

O ambiente usa a porta **3006**. Para manter os demais mocks, com o replay de Scalping já executando separadamente na porta 3003:

```bash
mockoon-cli start \
  --data docs/mockoon/open-interest.json \
         docs/mockoon/analyst-price-target.json \
         docs/mockoon/arbitragem.json \
         docs/mockoon/market-making.json \
         docs/mockoon/pairs-trading.json \
  --disable-log-to-file \
  --disable-admin-api
```

Configure no processo da API (`candlelab-api/.env`) e reinicie-o:

```dotenv
CANDLELAB_PAIRS_TRADING_MOCK_REST_URL=http://127.0.0.1:3006
CANDLELAB_PAIRS_TRADING_MOCK_WS_URL=ws://127.0.0.1:3006
```

As URLs são bases, sem caminhos de endpoint. Em Docker, use um endereço do Mockoon alcançável pelo contêiner. O `compose.yaml` repassa as duas variáveis; recrie o serviço da API após alterar sua configuração. A opção oficial usa endereço fixo de produção e não precisa dessas variáveis nem de credenciais.

O ambiente Mockoon é autocontido. Para regenerá-lo a partir de `pairs-trading-data-01.json`:

```bash
python scripts/build-pairs-trading-mockoon.py
```

## Rotas do CandleLab

| Rota | Uso |
| --- | --- |
| `POST /api/v1/external-sources/pairs-trading/binance` | Publicar fonte com candles reais de ETHUSDT |
| `POST /api/v1/external-sources/pairs-trading/mockoon` | Publicar fonte com replay HTTP/WebSocket do exemplo 11 |
| `POST /api/v1/external-sources` | Importar fonte com `indicator_id=PAIRS_TRADING@1` |

As duas rotas de consulta recebem somente `dataset_id`:

```bash
curl --fail-with-body "http://127.0.0.1:8000/api/v1/external-sources/pairs-trading/mockoon" \
  -H "Content-Type: application/json" \
  --data '{"dataset_id":"ID_DO_DATASET_BTCUSDT"}'
```

Substitua `/mockoon` por `/binance` para consultar a fonte oficial. A API verifica estrutura, preços, ordem temporal e cobertura exata. O replay também verifica manifesto, hash e correspondência HTTP/WebSocket antes de publicar. Repetir a consulta preserva a identidade da fonte; falhas não publicam snapshots parciais. As observações selecionadas acompanham o processamento em `parameters.auxiliary_json`, com limite de 8 MiB e 100000 observações.

A fonte oficial recebe `source=BINANCE_PAIRS_TRADING@1 — klines ETHUSDT` e `synthetic=false`. Isso identifica a origem dos dados auxiliares de ETH; não comprova a origem dos candles BTC importados pelo usuário. O replay recebe `source=MOCK_PAIRS_TRADING@1 — HTTP/WebSocket` e `synthetic=true`.

## curl — API oficial da Binance

Consulta pública de ETHUSDT no período do tutorial, com 66 candles de 1 hora:

```bash
curl --fail-with-body --get \
  "https://data-api.binance.vision/api/v3/klines" \
  --data-urlencode "symbol=ETHUSDT" \
  --data-urlencode "interval=1h" \
  --data-urlencode "startTime=1768176000000" \
  --data-urlencode "endTime=1768410000000" \
  --data-urlencode "limit=1000"
```

A fonte do CandleLab pagina consultas maiores, exige todas as aberturas e rejeita candles ainda abertos. O endpoint oficial aceita outros intervalos, mas o CandleLab suporta sessões de 1m, 5m e 1h. Referência: [Binance Spot — Kline/Candlestick data](https://developers.binance.com/docs/binance-spot-api-docs/rest-api/market-data-endpoints).

A consulta oficial usa HTTP histórico. Não precisa de um stream ao vivo para recuperar aberturas e fechamentos de candles encerrados. Os dados reais não reproduzem necessariamente os sinais ou resultados do cenário sintético.

## curl — HTTP do Mockoon

```bash
# Manifesto, fixture, aberturas e hash do auxiliar
curl --fail-with-body "http://127.0.0.1:3006/v1/mock-info"

# Candles ETHUSDT sintéticos no formato Binance de 12 posições
curl --fail-with-body --get "http://127.0.0.1:3006/api/v3/klines" \
  --data-urlencode "symbol=ETHUSDT" \
  --data-urlencode "interval=1h" \
  --data-urlencode "startTime=1768176000000" \
  --data-urlencode "endTime=1768410000000" \
  --data-urlencode "limit=1000"

# Alternativa para importar manualmente pelo formulário
curl --fail-with-body "http://127.0.0.1:3006/v1/pairs-trading/observations" \
  --output /tmp/pairs-trading-source.json
```

O mock aceita apenas ETHUSDT/1h. Os filtros `startTime` e `endTime` são inclusivos e `limit` é aplicado após a filtragem. Todos os dados são sintéticos; high/low são derivados de open/close e os volumes são zero, suficientes para demonstrar o contrato auxiliar. A estratégia utiliza somente abertura e fechamento de ETH.

## WebSocket do Mockoon

Com `jq` e `wscat` instalados:

```bash
SHA=$(curl -fsS "http://127.0.0.1:3006/v1/mock-info" | jq -r '.replay.sha256')
wscat -H "Content-Type: application/json" \
  -c "ws://127.0.0.1:3006/ws/ethusdt@kline_1h?symbol=ETHUSDT&interval=1h&replay=PAIRS_TRADING_11&sha256=$SHA"
```

Após conectar, envie uma abertura do tutorial:

```json
{"open_time_ms":1768176000000}
```

O Mockoon responde com um evento `kline` de ETHUSDT, contendo `k.o`, `k.c`, `k.t`, `k.T` e `k.x=true`. O replay usa modo conversacional para permitir aquisição determinística e preserva os horários históricos; essa mensagem de seleção por abertura é uma extensão local, não um pedido suportado por um stream público da Binance. O manifesto declara `PAIRS_TRADING_REPLAY@1`, fixture `PAIRS_TRADING_11` e o hash das observações auxiliares.

A API confere timestamps, símbolo, intervalo, estado fechado e os valores de cada candle entre HTTP e WebSocket. O campo `eth_close` só é consumido pelo motor no fechamento correspondente, apesar de estar presente no snapshot histórico completo.

## Resultado do exemplo 11

Importe `tutorial_estrategias_cripto_candles/data/pairs-trading-binance-klines.json` como BTCUSDT/1h. Use capital **1000 USDT**, taxa **0.001**, passo de quantidade **0.000001** e os padrões `period=20`, `entry_z="2"`, `stop_z="4"`, `stop_pct="3"`, `borrow_rate_per_candle="0.00001"`. Selecione a fonte Mockoon e inicie o processamento.

O replay reproduz exatamente o resultado do motor com `pairs-trading-data-01.json`:

| Medida | Resultado |
| --- | --- |
| Observações ETH | 66 |
| Operações completas do par | 1 |
| Par ainda aberto no final | 1 |
| Preenchimentos | 6, distribuídos entre BTC e ETH |
| Caixa final | 1000.613948624217 USDT |
| Patrimônio final, incluindo as duas pernas | 1000.518916724217 USDT |
| Quantidade final de BTC | 0.005157 BTC |
| Retorno sobre o patrimônio inicial | 0.0518916724217% |
| Taxas e custos registrados pelo motor | 3.063808165783 USDT |

O **+2,91%** e os preços **94600.69 / 97551.60 USDT** da ilustração do tutorial representam uma operação hipotética isolada em BTC. Eles não representam o retorno desta carteira BTC comprado/ETH vendido, que inclui sinal relativo, colateral, taxas, empréstimo e posição final aberta. A integração preserva os dados e as regras da estratégia; não ajusta o motor para forçar o retorno ilustrativo. A fonte oficial usa ETH real, portanto seus sinais e resultados também podem diferir.

## Verificar

```bash
../candlelab-api/.venv/bin/python -m pytest scripts/test_pairs_trading_mockoon.py -q
```

Os testes usam um processo Mockoon real em porta temporária e MongoDB em memória. Conferem filtros, as 66 observações reconstruídas, publicação sem duplicatas, correspondência do resultado do motor e rejeição de divergência WebSocket sem publicação parcial.
