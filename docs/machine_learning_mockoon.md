# Fonte de Machine Learning — exemplo 12

Em **Novo processamento → MACHINE_LEARNING@1 → Fonte de Machine Learning → Fonte de BTCUSDT → Carregar fonte**, use **Consultar fonte** para o replay ou **Enviar JSON** para importar previsões. O símbolo no título do seletor acompanha o dataset da sessão. As fontes ficam salvas na biblioteca, filtradas por estratégia, ativo e moeda. Selecionar uma fonte não inicia o processamento; o snapshot acompanha a execução em `parameters.auxiliary_json`.

O combo **Fonte da consulta** oferece:

- **Demonstração — Mockoon Machine Learning 12**: consulta 66 previsões sintéticas por HTTP e confere cada observação no WebSocket antes de publicar a fonte.
- **Provedor oficial de previsões**: apresenta os requisitos, com consulta desativada até existir um provedor integrado. Esta etapa não cria URL ou credenciais para serviços oficiais. Candles de mercado não substituem previsões de um modelo.

A estratégia consome `probability` (string decimal entre 0 e 1), `trained_until_ms` (inteiro não negativo anterior a `open_time_ms`) e `model_id` (texto não vazio de até 200 caracteres). Exige exatamente uma observação por abertura do dataset, sem lacunas. Treino e calibração são externos ao motor. A validação do timestamp de treino não comprova que o modelo foi treinado nem que as probabilidades são calibradas.

O replay preserva integralmente [machine-learning-data-01.json](../tutorial_estrategias_cripto_candles/data/machine-learning-data-01.json), cujo modelo é identificado como `modelo-sintetico-momentum-5-v1-nao-treinado`.

## Nova configuração personalizada

Em **Estratégias → Machine Learning → Criar configuração personalizada**, **Fonte de Machine Learning** substitui o editor **Dados auxiliares JSON**. O mesmo fluxo está disponível em **Editar parâmetros** da configuração salva. **Carregar fonte** abre diretamente **Carregar Machine Learning**, com **Consultar fonte** e **Enviar JSON**, como em Novo processamento.

- **Demonstração — Mockoon Machine Learning 12** é a opção padrão. As consultas HTTP/WebSocket existentes verificam as mesmas previsões antes de salvar o snapshot na biblioteca compartilhada. Carregar a fonte não salva a configuração nem inicia o processamento.
- **Provedor oficial de previsões** mantém os requisitos informativos e a consulta desativada até existir um provedor integrado. Não foram adicionados URL, credenciais ou API oficial. O contrato exige `probability`, `trained_until_ms` e `model_id`; candles da Binance não substituem essas previsões.
- Sem sessão, `GET /api/v1/external-sources/machine-learning/replay-context` consulta apenas `/v1/mock-info`, validando `ML_PREDICTIONS_REPLAY@1`, `MACHINE_LEARNING_12`, o modelo sintético, o formato do hash e as 66 aberturas horárias. O modal preenche **BTCUSDT**, **1h**, de **12/01/2026 00:00 a 14/01/2026 17:00 UTC**. A leitura de metadados não busca previsões, abre WebSocket ou publica uma fonte; a aquisição continua verificando o conteúdo e o hash.
- Uma única referência compatível é selecionada automaticamente. Havendo várias ou nenhuma, o período permanece preenchido e é necessário escolher ou importar os candles compatíveis para carregar a fonte. **Candles de referência do Machine Learning** fica dentro do mesmo modal, sem etapa intermediária. Uma escolha manual é preservada; com sessão de origem, seus candles definem a referência.
- JSON e biblioteca validam cobertura completa, probabilidade como string decimal entre 0 e 1, identificação de modelo não vazia e `trained_until_ms` inteiro não negativo, estritamente anterior à abertura. Isso não comprova treino ou calibração reais do modelo.
- **Salvar configuração** preserva `parameters.auxiliary_json` e `auxiliary_filename`. Os detalhes exibem **Fonte de Machine Learning**, nome e quantidade de observações. Editar o cadastro não modifica snapshots de processamentos anteriores.

São reutilizadas `CANDLELAB_MACHINE_LEARNING_MOCK_REST_URL`, `CANDLELAB_MACHINE_LEARNING_MOCK_WS_URL`, a rota de aquisição `/external-sources/machine-learning/mockoon` e o ambiente na porta 3007. Não há novas variáveis nem mudanças no comando de inicialização do Mockoon.

## Configuração

Na raiz de `candlelab-docs`, usando Mockoon CLI 9 ou superior:

```bash
mockoon-cli start \
  --data docs/mockoon/machine-learning.json \
  --disable-log-to-file \
  --disable-admin-api
```

O ambiente é autocontido e usa a porta **3007**. Para executar os demais ambientes juntos:

```bash
mockoon-cli start \
  --data docs/mockoon/open-interest.json \
         docs/mockoon/analyst-price-target.json \
         docs/mockoon/arbitragem.json \
         docs/mockoon/market-making.json \
         docs/mockoon/pairs-trading.json \
         docs/mockoon/machine-learning.json \
  --disable-log-to-file \
  --disable-admin-api
```

O replay de Scalping continua separado, sem incluir `docs/mockoon/scalping.json` nesse comando:

```bash
../candlelab-api/.venv/bin/python scripts/serve-scalping-spot-replay.py --port 3003
```

Configure no processo da API (`candlelab-api/.env`) e reinicie-o:

```dotenv
CANDLELAB_MACHINE_LEARNING_MOCK_REST_URL=http://127.0.0.1:3007
CANDLELAB_MACHINE_LEARNING_MOCK_WS_URL=ws://127.0.0.1:3007
```

As URLs são bases, sem caminhos. Em Docker, use um endereço alcançável pelo contêiner. O Compose repassa ambas as variáveis; recrie o serviço da API após alterar a configuração.

## curl — HTTP do Mockoon

```bash
export CANDLELAB_MACHINE_LEARNING_MOCK_REST_URL=http://127.0.0.1:3007
export CANDLELAB_MACHINE_LEARNING_MOCK_WS_URL=ws://127.0.0.1:3007

# Manifesto, fixture, timestamps e hash das observações
curl --fail-with-body "$CANDLELAB_MACHINE_LEARNING_MOCK_REST_URL/v1/mock-info"

# Previsões do exemplo 12: BTCUSDT/1h
curl --fail-with-body --get \
  "$CANDLELAB_MACHINE_LEARNING_MOCK_REST_URL/v1/predictions" \
  --data-urlencode "symbol=BTCUSDT" \
  --data-urlencode "interval=1h" \
  --data-urlencode "startTime=1768176000000" \
  --data-urlencode "endTime=1768410000000" \
  --data-urlencode "limit=1000"

# Array para importação manual pela aba Enviar JSON
curl --fail-with-body \
  "$CANDLELAB_MACHINE_LEARNING_MOCK_REST_URL/v1/machine-learning/observations" \
  --output /tmp/machine-learning-source.json
```

O endpoint `/v1/predictions` retorna um objeto com `synthetic=true`, símbolo, intervalo e `observations`. Aceita somente BTCUSDT/1h; filtra `startTime` e `endTime` inclusivos e depois aplica `limit` (1 a 1000, padrão 500). `/v1/machine-learning/observations` retorna diretamente o array.

## WebSocket do Mockoon

Com `jq` e `wscat` instalados, após os `export` acima:

```bash
SHA=$(curl -fsS "$CANDLELAB_MACHINE_LEARNING_MOCK_REST_URL/v1/mock-info" | jq -r '.replay.sha256')
wscat -H "Content-Type: application/json" \
  -c "$CANDLELAB_MACHINE_LEARNING_MOCK_WS_URL/ws/btcusdt@predictions?symbol=BTCUSDT&interval=1h&replay=MACHINE_LEARNING_12&sha256=$SHA"
```

Depois de conectar, envie uma abertura:

```json
{"open_time_ms":1768176000000}
```

Resposta:

```json
{"event":"prediction","symbol":"BTCUSDT","interval":"1h","observation":{"open_time_ms":1768176000000,"probability":"0.5000","trained_until_ms":1768175999999,"model_id":"modelo-sintetico-momentum-5-v1-nao-treinado"}}
```

O protocolo local `ML_PREDICTIONS_REPLAY@1` é conversacional, com relógio simulado e timestamps históricos preservados. Não é um stream oficial da Binance nem realiza inferência de um modelo treinado. A API exige manifesto, hash e igualdade dos dados HTTP/WebSocket; falhas não publicam fontes parciais.

## Rota do CandleLab

Depois de importar [machine-learning-binance-klines.json](../tutorial_estrategias_cripto_candles/data/machine-learning-binance-klines.json) como BTCUSDT/1h, utilize o ID retornado no cadastro do dataset:

```bash
curl --fail-with-body \
  "http://127.0.0.1:8000/api/v1/external-sources/machine-learning/mockoon" \
  -H "Content-Type: application/json" \
  --data '{"dataset_id":"ID_DO_DATASET_BTCUSDT"}'
```

A resposta é uma fonte `MACHINE_LEARNING@1`, identificada por `MOCK_MACHINE_LEARNING@1 — HTTP/WebSocket`, com `synthetic=true`. Repetir a consulta preserva sua identidade. O replay aceita datasets cujas aberturas estejam cobertas pelo exemplo 12; a importação JSON permite outras sessões. Sem as duas variáveis, a consulta retorna 503 `PROVIDER_NOT_CONFIGURED`. A rota genérica `POST /api/v1/external-sources` também aceita `indicator_id=MACHINE_LEARNING@1`, `symbol`, `currency`, `name`, `source` e `snapshot_json`.

## Resultado reproduzido

Com os candles e o auxiliar do exemplo 12, capital **1000 USDT**, taxa **0.001**, passo **0.000001**, `stop_pct="3"`, `buy_probability="0.6"` e `sell_probability="0.5"`, o replay reproduz o resultado do motor com o arquivo auxiliar original:

| Medida | Resultado |
| --- | --- |
| Observações | 66 |
| Operações completas | 1 |
| Compra | 95230.41 USDT |
| Venda | 99477.58 USDT |
| Quantidade negociada | 0.01049 BTC |
| Caixa e patrimônio finais | 1042.5103264849 USDT |
| Posição final | 0 BTC |
| Taxas | 2.0424868151 USDT |
| Retorno | 4.25103264849% |

O exemplo 12 do tutorial foi atualizado em 17/12/2026 conforme o processamento `c006fb8f6a9744f68869716b59a3a729`, incluindo os mesmos candles, probabilidades, preços e retorno de **4.25103264849%**. O sinal de compra é do candle de 12/01/2026 às 20h UTC (probabilidade 0.6020), executado às 21h; o de venda é de 14/01 às 03h (0.4806), executado às 04h. O replay preserva o auxiliar original e o modelo explicitamente não treinado; esse retorno não demonstra calibração ou qualidade preditiva.

## Regenerar e verificar

```bash
python scripts/build-machine-learning-mockoon.py
../candlelab-api/.venv/bin/python -m pytest scripts/test_machine_learning_mockoon.py -q
```

Os testes iniciam Mockoon real em porta temporária e usam MongoDB em memória. Verificam filtros, identidade das 66 observações, HTTP/WebSocket, deduplicação, resultado completo do motor e rejeição de divergências sem publicação.
