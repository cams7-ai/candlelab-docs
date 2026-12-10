# OPEN_INTEREST@1 — Binance Futures e importação histórica

Atualizado em **10/12/2026**.

O indicador utiliza observações externas de interesse em aberto de contratos perpétuos USD-M. BTCUSDT Spot não possui Open Interest próprio. Os candles da sessão definem os momentos aos quais as observações de futuros serão associadas.

## Reprodução automática da ficha 074

Na aba **Buscar na Binance Futures**, o seletor **Fonte da consulta** permite escolher **Binance Futures oficial** (padrão) ou **Demonstração — reprodução histórica 074**. A reprodução usa o Mockoon com o formato do endpoint oficial, sem se apresentar como uma consulta online. Consulte [configuração, curl e validação do replay 074](binance_futures_replay_074.md).


## Nomes e origem dos dados de demonstração

Na interface, **Fonte de demonstração** é o nome genérico para dados servidos pelo ambiente de teste. Os avisos de Open Interest orientam a conferir a origem para distinguir valores simulados de reproduções históricas, sem afirmar que todos os dados de demonstração são fictícios. A fonte de demonstração não consulta o provedor em tempo real.

Mockoon continua sendo o nome da ferramenta nas instruções técnicas. Os códigos `MOCK_OPEN_INTEREST@1` e `MOCK_OPEN_INTEREST`, as rotas e as variáveis de ambiente permanecem para compatibilidade; os snapshots antigos não são reescritos. A aba padrão de Open Interest continua sendo **Buscar na Binance Futures**, sem uma aba separada de demonstração; a reprodução histórica é escolhida em **Fonte da consulta**.

## Buscar na Binance Futures

1. Em **Novo processamento → Análise de indicadores**, adicione `OPEN_INTEREST@1` e clique em **Carregar fonte**.
2. A aba padrão é **Buscar na Binance Futures**. O símbolo fica vinculado ao ativo da sessão.
3. Escolha o **Intervalo das observações** e confira **Início (UTC)** e **Fim (UTC)**. As datas são preenchidas com os limites da sessão e podem ser editadas dentro deles; início e fim são obrigatórios e início deve ser anterior ou igual ao fim.
4. Clique em **Buscar Open Interest**. A fonte real é cadastrada na biblioteca e selecionada, sem iniciar o processamento. Falhas preservam a fonte anterior.

Intervalos disponíveis: `5m`, `15m`, `30m`, `1h`, `2h`, `4h`, `6h`, `12h` e `1d`. O formulário sugere o intervalo da sessão quando suportado e `5m` nos demais casos, incluindo sessões de 1m. O intervalo das observações é separado do intervalo dos candles: usar 5m em uma sessão de 1m não cria observações nos minutos intermediários.

A API consulta `https://fapi.binance.com/futures/data/openInterestHist`. Não exige Mockoon nem chave de API. A disponibilidade desse endpoint é limitada ao último mês; a API CandleLab valida os últimos 30 dias, até o momento atual. A busca pagina automaticamente, com até 500 observações por requisição; não há campo de limite por requisição nesse formulário.

## Consulta oficial com curl

```sh
curl --fail-with-body --get \
  'https://fapi.binance.com/futures/data/openInterestHist' \
  --data-urlencode 'symbol=BTCUSDT' \
  --data-urlencode 'period=1h' \
  --data-urlencode 'limit=500'
```

Sem `startTime` e `endTime`, a Binance retorna as observações mais recentes. Para delimitar o histórico, acrescente ambos em milissegundos UTC. `period` define o espaçamento das observações; `startTime` e `endTime` definem o período consultado. Esse curl faz uma requisição; a aplicação gerencia a paginação.

Referência do endpoint: [Open Interest Statistics — Binance](https://developers.binance.com/docs/derivatives/usds-margined-futures/market-data/Open-Interest-Statistics).

## Contrato da aplicação e persistência

O frontend chama `POST /api/v1/external-sources/open-interest/binance`, com `symbol`, `period`, `start_time_ms` e `end_time_ms`. O servidor consulta a Binance e normaliza `timestamp`, `sumOpenInterest` e `sumOpenInterestValue` para `observed_at_ms`, `quantity` e `value_usdt`. Valores decimais são strings.

A origem persistida é `Binance USD-M Futures — Open Interest Statistics`, com proveniência `BINANCE_FUTURES`. A fonte pode ser reutilizada em sessões compatíveis. Cada processamento mantém seu próprio snapshot; atualizar ou buscar outra fonte não modifica execuções anteriores.

No fechamento de cada candle, o cálculo utiliza a última observação dentro daquele candle. Sem observação, o resultado permanece ausente: não há interpolação nem carregamento do valor anterior. O gráfico apresenta `quantity` e `value_usdt` em painéis separados; `observed_at_ms` é metadado oculto no gráfico.

## Enviar JSON e reproduzir a ficha 074

A aba **Enviar JSON** permite declarar a origem e importar uma lista de objetos com `observed_at_ms` (timestamp UTC inteiro em milissegundos), `quantity` e `value_usdt` (strings decimais). O arquivo deve respeitar o contrato de observações, com timestamps crescentes e sem duplicatas; o JSON bruto da Binance deve ser convertido para esses campos. A importação mantém a biblioteca persistente e valida a estrutura antes da seleção.

A ficha [074 — Open interest](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-074) usa [observações históricas preservadas](../relatorio_127_indicadores_tradingview/data/BTCUSDT-USD-M-open-interest.json). Sua figura mostra 240 barras, de **14/11/2026 16:00 UTC a 24/11/2026 15:00 UTC**, selecionando a última observação disponível dentro de cada hora, sem preencher lacunas. O último valor de quantidade é **97289.23**.

Consultar as mesmas datas com `period=1h` não garante os mesmos pontos: a grade de observações consultada pode ser diferente daquela usada na agregação original. Quando o período sair da retenção da API, utilize o histórico preservado. Os candles de preço, por si só, não permitem deduzir o Open Interest.

## Mockoon legado e consenso de analistas

A aba separada **Demonstração** não é usada em Open Interest; a reprodução histórica está disponível pelo seletor **Fonte da consulta** na aba Binance Futures. A rota legada da API, as fontes cadastradas e os snapshots anteriores permanecem para compatibilidade. A configuração `CANDLELAB_OPEN_INTEREST_MOCK_URL` não é necessária para a busca oficial.

Este pacote documental preserva o [ambiente fictício original de Open Interest](mockoon/open-interest.json) como teste independente. Para executá-lo com Mockoon 9.11.0, a partir da raiz de `candlelab-docs`:

```sh
mockoon-cli start --data docs/mockoon/open-interest.json --disable-log-to-file --disable-admin-api
```

Em outro terminal:

```sh
node scripts/validate-mockoon-open-interest.cjs
```

O ambiente legado responde em `http://127.0.0.1:3002/v1/open-interest`, com cenários artificiais de valores cíclicos, constantes, lacunas, lista vazia, dados inválidos e erro. Ele não é uma aquisição oficial. Fontes obtidas pela rota legada recebem origem `MOCK_OPEN_INTEREST@1` e diagnóstico de mock. O pacote de evidências anterior continua em [validação dos fluxos](validacao_fontes_mockoon_v0.4.0.md).

`ANALYST_PRICE_TARGET@1` não foi migrado para a Binance: ela não fornece consenso de preços-alvo de analistas. Permanecem importação JSON, biblioteca, [Mockoon fictício de Price Target](analyst_price_target_v0.4.0.md) e exemplo local.
