# Market Making 10 — execuções maker no Mockoon

O ambiente [`mockoon/market-making.json`](mockoon/market-making.json) fornece dados sintéticos no formato de histórico REST de negociações da conta e eventos WebSocket `executionReport`, tomando como referência o exemplo **10 — Market Making**.

Os dados derivam de `tutorial_estrategias_cripto_candles/data/market-making-data-02.json`. As execuções usam os preços cotados no candle anterior, conforme o contrato do motor. O arquivo `01` possui apenas confirmações `false`; o `02` confirma a compra e a venda ilustradas.

Este ambiente não acessa a Binance nem uma conta real. A autenticação, assinatura HMAC e o processo de assinatura do User Data Stream de produção não são emulados. Não envie credenciais reais ao mock. Os formatos de referência são [Account trade list — myTrades](https://developers.binance.com/docs/binance-spot-api-docs/rest-api/account-endpoints) e [User Data Stream — executionReport](https://developers.binance.com/docs/binance-spot-api-docs/user-data-stream). Na Binance real, esses dados pertencem à conta autenticada.


## Nova configuração personalizada

Em **Estratégias → Market Making → Criar configuração personalizada**, o editor **Dados auxiliares JSON** é substituído por **Fonte de Market Making**. O mesmo seletor é usado em **Editar parâmetros** da configuração salva. **Carregar fonte** abre diretamente o modal **Carregar Market Making**, com as abas **Consultar fonte** e **Enviar JSON**, como em Novo processamento.

- **Demonstração — Mockoon Market Making 10** é a opção padrão. A consulta reconstrói o snapshot pelos quotes e execuções HTTP/WebSocket do ambiente existente e o salva na biblioteca compartilhada. Carregar a fonte não salva a configuração nem inicia um processamento.
- **Binance oficial · Spot (conta)** permanece informativa e com consulta desativada, exatamente como em Novo processamento. A conexão autenticada à conta ainda não está implementada. A interface apresenta os requisitos de acesso somente leitura, quotes coletados e fills maker correlacionados; cotações públicas não comprovam execução passiva.
- Sem sessão, `GET /api/v1/external-sources/market-making/replay-context` consulta `/v1/mock-info` e valida o manifesto `MARKET_MAKING_10`, incluindo protocolo, parâmetros, ordens e timestamps. O modal preenche BTCUSDT/1h, de **12/01/2026 00:00 a 14/01/2026 17:00 UTC**, com **66 observações**, pelos metadados do replay. Essa consulta não acessa execuções de conta nem abre WebSocket.
- Uma única referência compatível é selecionada automaticamente. Com várias referências ou sem candles compatíveis, o período continua preenchido e o usuário escolhe ou importa os candles. **Candles de referência do Market Making** fica dentro do mesmo modal, sem etapa intermediária; uma seleção manual não é substituída. Quando o cadastro vem de uma sessão, seus candles definem a referência.
- **Enviar JSON** e a biblioteca usam `open_time_ms`, `bid`, `ask`, `capacity_base`, `maker_buy_filled` e `maker_sell_filled`, com cobertura exata da referência. As flags são booleanos estritos; ambas podem ser `false`. O arquivo auxiliar do exemplo 10 pode ser importado declarando sua origem sintética.
- **Salvar configuração** preserva o snapshot em `parameters.auxiliary_json` e o nome em `auxiliary_filename`. Nos detalhes, **Fonte de Market Making** mostra o nome e a quantidade de observações. Edições não alteram os snapshots de processamentos anteriores.

Não há novas variáveis ou outro ambiente Mockoon. São reutilizadas `CANDLELAB_MARKET_MAKING_MOCK_REST_URL` e `CANDLELAB_MARKET_MAKING_MOCK_WS_URL`, além da rota de aquisição `/external-sources/market-making/mockoon` e da biblioteca existentes.

## Iniciar

Na raiz de `candlelab-docs`, com Mockoon CLI 9 ou superior:

```bash
mockoon-cli start \
  --data docs/mockoon/market-making.json \
  --disable-log-to-file \
  --disable-admin-api
```

A porta padrão é **3005**, separada de Scalping (3003) e Arbitragem (3004). Para iniciar todos os ambientes Mockoon, mantendo o servidor de replay Scalping já em execução na porta 3003:

```bash
mockoon-cli start \
  --data docs/mockoon/open-interest.json \
         docs/mockoon/analyst-price-target.json \
         docs/mockoon/arbitragem.json \
         docs/mockoon/market-making.json \
  --disable-log-to-file \
  --disable-admin-api
```

O ambiente é autocontido e não depende do gerador ou dos arquivos originais durante a execução. Para regenerá-lo:

```bash
python scripts/build-market-making-mockoon.py
```

## Rotas

| Tipo | Rota | Uso |
| --- | --- | --- |
| HTTP | `GET /v1/mock-info` | Manifesto sintético, fixture, hash do auxiliar, parâmetros e saldo final esperado |
| HTTP | `GET /api/v3/myTrades?symbol=BTCUSDT` | Duas negociações maker da conta fictícia |
| HTTP | `GET /api/v3/ticker/bookTicker?symbol=BTCUSDT&openTime=TIMESTAMP` | Bid/ask e capacidade na abertura indicada |
| HTTP | `GET /v1/market-making/observations` | As 66 observações auxiliares prontas para importar no CandleLab |
| WebSocket | `/ws/market-making-10` | Replay dos dois `executionReport`, encapsulados com `subscriptionId=0` |

As respostas HTTP incluem `X-CandleLab-Synthetic: true`. O manifesto declara `MARKET_MAKING_ACCOUNT_REPLAY@1`, fixture `MARKET_MAKING_10` e os timestamps originais. Os valores financeiros são strings decimais; os timestamps permanecem em milissegundos UTC.

## Exemplos de curl

```bash
REST=http://127.0.0.1:3005

# Identificar a fonte e os parâmetros do cenário
curl -fsS "$REST/v1/mock-info"

# Histórico completo: compra e venda
curl --get "$REST/api/v3/myTrades" \
  --data-urlencode "symbol=BTCUSDT"

# Somente a execução de venda
curl --get "$REST/api/v3/myTrades" \
  --data-urlencode "symbol=BTCUSDT" \
  --data-urlencode "orderId=100002"

# Compra ocorrida em 13/01/2026 00:00 UTC
curl --get "$REST/api/v3/myTrades" \
  --data-urlencode "symbol=BTCUSDT" \
  --data-urlencode "startTime=1768262400000" \
  --data-urlencode "endTime=1768262400000"

# Paginação inclusiva por ID de negociação
curl --get "$REST/api/v3/myTrades" \
  --data-urlencode "symbol=BTCUSDT" \
  --data-urlencode "fromId=900002" \
  --data-urlencode "limit=1"

# Quotes da abertura da compra
curl --get "$REST/api/v3/ticker/bookTicker" \
  --data-urlencode "symbol=BTCUSDT" \
  --data-urlencode "openTime=1768262400000"
```

`myTrades` implementa os filtros inclusivos `fromId`, `orderId`, `startTime` e `endTime`, aplicando `limit` após a filtragem. O limite padrão é 500, com faixa de 1 a 1000. Apenas `BTCUSDT` é aceito. O mock não implementa integralmente as combinações, permissões e regras de autenticação da API de produção. Parâmetros `timestamp`, `signature` e cabeçalhos de autenticação não são usados para autorizar o acesso.

No ticker, `openTime` é uma extensão exclusiva do replay; sem ele, a primeira abertura é utilizada. A Binance pública não oferece esse parâmetro para recuperar bookTicker histórico.

A primeira negociação é:

```json
{
  "symbol": "BTCUSDT",
  "id": 900001,
  "orderId": 100001,
  "orderListId": -1,
  "price": "93785.09",
  "qty": "0.010652",
  "quoteQty": "998.99877868",
  "commission": "0.99899877868",
  "commissionAsset": "USDT",
  "time": 1768262400000,
  "isBuyer": true,
  "isMaker": true,
  "isBestMatch": true
}
```

## Exemplos de curl — Binance oficial

Os comandos desta seção acessam diretamente os serviços oficiais da Binance. Todos fazem consultas GET, sem enviar ordens. As consultas públicas retornam cotações atuais; o histórico de execuções pertence à conta autenticada.

### Melhores ofertas — sem autenticação

```bash
curl --fail-with-body --get \
  "https://data-api.binance.vision/api/v3/ticker/bookTicker" \
  --data-urlencode "symbol=BTCUSDT"
```

### Livro de ofertas — sem autenticação

```bash
curl --fail-with-body --get \
  "https://data-api.binance.vision/api/v3/depth" \
  --data-urlencode "symbol=BTCUSDT" \
  --data-urlencode "limit=5"
```

Esses endpoints públicos não exigem chave de API. Eles não usam o parâmetro `openTime` exclusivo do replay local. Referência: [Market Data Only URLs](https://developers.binance.com/docs/binance-spot-api-docs/faqs/market_data_only).

### Execuções da conta — autenticação HMAC

Execute o bloco no **Bash**, com **Python 3** disponível e uma chave HMAC da Binance com permissão de leitura. As credenciais são solicitadas no terminal; a assinatura é gerada a partir dos parâmetros enviados. Mantenha o relógio do computador sincronizado para validar o timestamp.

```bash
read -r -p "API Key Binance: " BINANCE_API_KEY
read -r -s -p "API Secret Binance: " BINANCE_API_SECRET
printf '\n'
export BINANCE_API_KEY BINANCE_API_SECRET

QUERY=$(python3 - <<'PY'
import hashlib
import hmac
import os
import time
from urllib.parse import urlencode

params = {
    "symbol": "BTCUSDT",
    "limit": 100,
    "recvWindow": 5000,
    "timestamp": int(time.time() * 1000),
}
query = urlencode(params)
signature = hmac.new(
    os.environ["BINANCE_API_SECRET"].encode(),
    query.encode(),
    hashlib.sha256,
).hexdigest()

print(f"{query}&signature={signature}")
PY
)

curl --fail-with-body --silent --show-error \
  "https://api.binance.com/api/v3/myTrades?${QUERY}" \
  --header "X-MBX-APIKEY: ${BINANCE_API_KEY}"

unset BINANCE_API_KEY BINANCE_API_SECRET QUERY
```

O endpoint retorna até 100 negociações de BTCUSDT da conta, com `isMaker`, `isBuyer`, `orderId`, preço, quantidade e horário. `isMaker=true` identifica uma execução maker. Para obter os booleanos da estratégia, ainda é necessário correlacionar as execuções com as ordens cotadas e os timestamps da sessão; os campos `maker_buy_filled` e `maker_sell_filled` não são retornados prontos pela Binance. Referência: [Account trade list — myTrades](https://developers.binance.com/docs/binance-spot-api-docs/rest-api/account-endpoints).

`BINANCE_API_KEY` e `BINANCE_API_SECRET` são variáveis temporárias destes comandos, não novas configurações reconhecidas pelo CandleLab. Executar o exemplo não habilita a consulta oficial no formulário: a opção **Binance oficial · Spot (conta)** continua exibindo os requisitos com a consulta desativada.

## WebSocket

Com `wscat` instalado:

```bash
wscat -c "ws://127.0.0.1:3005/ws/market-making-10"
```

O replay começa ao conectar, em modo **One-to-One / Sequential** do Mockoon. Envia compra e venda com intervalo de um segundo e repete o ciclo. Uma nova conexão começa pela compra. Os timestamps históricos não são alterados; a diferença de 17 horas entre execuções não é esperada no relógio real.

Os clientes devem eliminar duplicatas por `(symbol, orderId, tradeId)` — nos eventos, `(s, i, t)`. Uma repetição não é uma nova execução. Encerre com Ctrl+C.

O envelope contém `subscriptionId` e `event`. Os campos relevantes do evento são:

| Campo | Compra | Venda |
| --- | --- | --- |
| `e` | `executionReport` | `executionReport` |
| `x` / `X` | `TRADE` / `FILLED` | `TRADE` / `FILLED` |
| `S` | `BUY` | `SELL` |
| `m` | `true` (maker) | `true` (maker) |
| `i` (ordem) | `100001` | `100002` |
| `t` (negociação) | `900001` | `900002` |
| `L` (preço executado) | `93785.09` | `97107.54` |
| `l` (quantidade executada) | `0.010652` | `0.010652` |
| `T` (horário da execução) | `1768262400000` | `1768323600000` |

`/ws/market-making-10` é uma rota explícita de replay local. Não substitui `/ws-api/v3` da Binance nem implementa `session.logon`, `userDataStream.subscribe` ou `userDataStream.subscribe.signature`. O exemplo simula duas ordens totalmente preenchidas; preenchimentos parciais e cancelamentos não fazem parte deste cenário.

## Relação com os booleanos da estratégia

Os campos `maker_buy_filled` e `maker_sell_filled` são derivados, não são campos originais da Binance:

- Compra confirmada: negociação da ordem esperada com `isMaker=true` e `isBuyer=true`, ou evento `x=TRADE`, `m=true`, `S=BUY`, quantidade positiva, na abertura correspondente.
- Venda confirmada: equivalente com `isBuyer=false` ou `S=SELL`.
- Sem execução confirmada nessa abertura: ambos `false`.

A correlação usa também ordem, símbolo, preço e timestamp. Os dois preços executados correspondem ao bid de compra e ao ask de venda **da abertura anterior**, cujas ordens são cotadas no fechamento anterior. O ticker da própria abertura da execução não substitui esse preço cotado. Neste cenário, as flags são verdadeiras somente em 13/01/2026 00h (compra) e 17h UTC (venda).

## Consultar pelo formulário

Configure no processo da API (`candlelab-api/.env`) e reinicie-o:

```dotenv
CANDLELAB_MARKET_MAKING_MOCK_REST_URL=http://127.0.0.1:3005
CANDLELAB_MARKET_MAKING_MOCK_WS_URL=ws://127.0.0.1:3005
```

A URL WebSocket deve conter somente a base; a API acrescenta `/ws/market-making-10`. Em Docker, use um endereço do Mockoon alcançável pelo contêiner; as duas variáveis também são repassadas pelo `compose.yaml`. Após alterar a configuração, recrie o serviço da API conforme o modo de execução utilizado.

Importe `market-making-binance-klines.json` como BTCUSDT/1h. Em **Novo processamento → MARKET_MAKING@1 → Fonte de Market Making → Fonte de BTCUSDT → Carregar fonte → Consultar fonte**, selecione **Demonstração — Mockoon Market Making 10** e clique em **Consultar e carregar fonte**. Isso seleciona o snapshot; o processamento só começa ao clicar em **Iniciar processamento**.

O combo também oferece **Binance oficial · Spot (conta)** para apresentar os requisitos de uma futura conexão real. Ao selecioná-la, o modal informa a necessidade de acesso autenticado em modo somente leitura, quotes previamente coletados e execuções maker correlacionadas às ordens e aos timestamps. O botão **Consulta oficial indisponível** fica desativado. Essa seleção não consulta a conta nem o mock; a integração autenticada não está habilitada. A demonstração continua como seleção inicial. Não foram criadas variáveis de credenciais para essa opção nesta etapa.

A API consulta o manifesto, o histórico `myTrades`, os quotes das 66 aberturas e o WebSocket. Confere ordem, símbolo, quantidade, preço, taxas e timestamps das execuções entre HTTP e WebSocket, deriva os dois booleanos e valida o hash do snapshot completo. Só então salva uma fonte sintética com proveniência na biblioteca. Falhas não publicam uma fonte parcial e preservam a seleção anterior no formulário. Repetir a consulta reutiliza a mesma fonte; outros datasets precisam ter todas as suas aberturas cobertas pelo replay.

A rota do CandleLab é `POST /api/v1/external-sources/market-making/mockoon`, com o corpo `{"dataset_id":"ID_DO_DATASET"}`. Exemplo:

```bash
curl --fail-with-body "http://127.0.0.1:8000/api/v1/external-sources/market-making/mockoon" \
  -H "Content-Type: application/json" \
  --data '{"dataset_id":"ID_DO_DATASET"}'
```

A fonte usa `indicator_id=MARKET_MAKING@1`, `synthetic=true` e `source=MOCK_MARKET_MAKING@1 — HTTP/WebSocket`. O processamento recebe o snapshot em `parameters.auxiliary_json`. Essa opção consulta o mock do exemplo 10; a integração com uma conta real da Binance continua exigindo autenticação e não está habilitada para consulta neste formulário.

### Alternativa: importar JSON

Para baixar as observações e utilizar a aba **Enviar JSON**:

```bash
curl -fsS "http://127.0.0.1:3005/v1/market-making/observations" \
  --output /tmp/market-making-source.json
```

Importe `market-making-binance-klines.json` como BTCUSDT/1h e, em **Novo processamento → MARKET_MAKING@1 → Fonte de Market Making → Fonte de BTCUSDT → Carregar fonte → Enviar JSON**, selecione `/tmp/market-making-source.json`. Declare a origem sintética e use capital inicial **1000 USDT**, taxa **0.001**, passo de quantidade **0.000001** e `stop_pct="3"`.

Resultado esperado:

| Medida | Valor |
| --- | --- |
| Operações completas | 1 |
| Quantidade comprada e vendida | 0.010652 BTC |
| Compra | 93785.09 USDT, 13/01/2026 00h UTC |
| Venda | 97107.54 USDT, 13/01/2026 17h UTC |
| Taxas totais | 2.03338829476 USDT |
| Lucro realizado | 33.35734910524 USDT |
| Caixa final | 1033.35734910524 USDT |
| Retorno sobre o capital inicial | 3.335734910524%, arredondado para +3.34% |

As variáveis `CANDLELAB_MARKET_MAKING_MOCK_REST_URL` e `CANDLELAB_MARKET_MAKING_MOCK_WS_URL` são reconhecidas pela API. Nenhuma ordem real é enviada.

## Validar

A partir de `candlelab-docs`, com as dependências da API instaladas e o Mockoon CLI disponível:

```bash
../candlelab-api/.venv/bin/python -m pytest scripts/test_market_making_mockoon.py -q
```

Os testes iniciam um Mockoon real em porta temporária. Verificam os filtros REST, os eventos WebSocket e suas duplicatas, a reconstrução das 66 observações a partir dos quotes e das execuções, e o resultado do motor com os candles do tutorial. Também verificam a consulta pela API do CandleLab, a proveniência sintética e a persistência na biblioteca sem duplicatas.
