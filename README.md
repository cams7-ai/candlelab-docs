# Documentação do CandleLab

Atualização dos fluxos de fontes: **10/12/2026**.

## Uso atual da aplicação

- [Entrega consolidada 0.4.0](docs/entrega_consolidada_v0.4.0.md): cobertura e contratos atuais da aplicação.
- [Fontes auxiliares de indicadores](docs/fontes_auxiliares_indicadores.md): seleção de candles, correlação, amplitude, perfil diário, intrabarras e biblioteca de observações externas.
- [OPEN_INTEREST@1](docs/open_interest_v0.4.0.md): aba Buscar na Binance Futures, datas UTC, intervalo e importação histórica; demonstração legada fora do formulário.
- [ANALYST_PRICE_TARGET@1](docs/analyst_price_target_v0.4.0.md): importação de consenso e exemplo fictício no Mockoon.
- [Fonte de Momentum + Ranking de moedas](docs/momentum_ranking_mockoon.md): exemplo 18 em `@2`, consulta oficial BTC/ETH e replay Mockoon HTTP/WebSocket.
- [Fonte de Machine Learning](docs/machine_learning_mockoon.md): exemplo 12 por HTTP/WebSocket, variáveis, curl e requisitos da opção oficial.
- [Validação dos fluxos de fontes e mocks](docs/validacao_fontes_mockoon_v0.4.0.md): escopo das verificações e evidências preservadas.

## Demonstração na aplicação

A fonte de exemplo de Price Target aparece na aba **Demonstração**, com o botão **Carregar dados de demonstração** e o aviso de dados simulados. O exemplo local usa **Usar dados de demonstração**. Mockoon é citado nas instruções técnicas; identificadores `MOCK_*`, rotas e snapshots anteriores continuam compatíveis. Open Interest continua com a aba oficial **Buscar na Binance Futures**.

## Ambientes Mockoon (configuração técnica)

Os cenários artificiais e o consenso de analistas são **fictícios**. O ambiente de Open Interest também inclui um endpoint de **reprodução histórica real da ficha 074**, selecionável como demonstração no fluxo Binance Futures. A busca oficial permanece separada e não requer Mockoon. O cadastro das fontes e os snapshots continuam sendo persistidos no MongoDB da aplicação.

| Indicador                | Ambiente importável                                                 | Endereço padrão                              | Configuração na API                |
| ------------------------ | ------------------------------------------------------------------- | -------------------------------------------- | ---------------------------------- |
| `ANALYST_PRICE_TARGET@1` | [analyst-price-target.json](docs/mockoon/analyst-price-target.json) | `http://127.0.0.1:3001/v1/analyst-consensus` | `CANDLELAB_ANALYST_MOCK_URL`       |
| `OPEN_INTEREST@1`        | [open-interest.json](docs/mockoon/open-interest.json)               | `http://127.0.0.1:3002/v1/open-interest`     | `CANDLELAB_OPEN_INTEREST_MOCK_URL` |
| `OPEN_INTEREST@1` — reprodução 074 | [open-interest.json](docs/mockoon/open-interest.json) | `http://127.0.0.1:3002/futures/data/openInterestHist` | `CANDLELAB_OPEN_INTEREST_REPLAY_URL` |

O [guia de Open Interest](docs/open_interest_v0.4.0.md) descreve a busca oficial e a compatibilidade legada; o [guia de Price Target](docs/analyst_price_target_v0.4.0.md) descreve o Mockoon ainda disponível nesse formulário. Os scripts de verificação estão em [scripts/](scripts/); execute-os a partir da raiz deste repositório, com o Mockoon correspondente iniciado.

## Relatórios históricos

- [127 indicadores](relatorio_127_indicadores_tradingview/README.md): definições, estudos históricos, parâmetros e anexos numéricos.
- [23 estratégias](relatorio_23_estrategias_tradingview/README.md): regras e exemplos das estratégias.

As fichas e os anexos históricos conservam suas fontes, datas, cálculos e classificações. Os mocks de teste são documentados separadamente; o estudo histórico de Price Target continua sem consenso real de analistas. As atualizações de carregamento não constituem uma nova auditoria matemática de todo o catálogo nem publicação de uma versão remota.

## Reprodução histórica de Open Interest (ficha 074)

O fluxo **Buscar na Binance Futures** permite escolher a fonte oficial ou **Demonstração — reprodução histórica 074**. O [guia do replay](docs/binance_futures_replay_074.md) inclui o exemplo Mockoon com endpoint compatível, a configuração da API, o curl e a comparação das 240 barras com o relatório. A escolha é explícita e os dados ficam identificados como reprodução histórica.
