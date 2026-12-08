# Documentação do CandleLab

Atualização dos fluxos de fontes: **08/12/2026**.

## Uso atual da aplicação

- [Entrega consolidada 0.4.0](docs/entrega_consolidada_v0.4.0.md): cobertura e contratos atuais da aplicação.
- [Fontes auxiliares de indicadores](docs/fontes_auxiliares_indicadores.md): seleção de candles, correlação, amplitude, perfil diário, intrabarras e biblioteca de observações externas.
- [OPEN_INTEREST@1](docs/open_interest_v0.4.0.md): Binance USD-M Futures, importação histórica e exemplo Mockoon de Open Interest.
- [ANALYST_PRICE_TARGET@1](docs/analyst_price_target_v0.4.0.md): importação de consenso e exemplo fictício no Mockoon.
- [Validação dos fluxos de fontes e mocks](docs/validacao_fontes_mockoon_v0.4.0.md): escopo das verificações e evidências preservadas.

## Ambientes Mockoon

Os exemplos são **inteiramente fictícios** e servem para testar aquisição, validação e processamento. O cadastro das fontes e os snapshots continuam sendo persistidos no MongoDB da aplicação.

| Indicador                | Ambiente importável                                                 | Endereço padrão                              | Configuração na API                |
| ------------------------ | ------------------------------------------------------------------- | -------------------------------------------- | ---------------------------------- |
| `ANALYST_PRICE_TARGET@1` | [analyst-price-target.json](docs/mockoon/analyst-price-target.json) | `http://127.0.0.1:3001/v1/analyst-consensus` | `CANDLELAB_ANALYST_MOCK_URL`       |
| `OPEN_INTEREST@1`        | [open-interest.json](docs/mockoon/open-interest.json)               | `http://127.0.0.1:3002/v1/open-interest`     | `CANDLELAB_OPEN_INTEREST_MOCK_URL` |

Cada guia informa como iniciar o ambiente, configurar e reiniciar a API e selecionar a fonte no formulário. Os scripts de verificação estão em [scripts/](scripts/); execute-os a partir da raiz deste repositório, com o Mockoon correspondente iniciado.

## Relatórios históricos

- [127 indicadores](relatorio_127_indicadores_tradingview/README.md): definições, estudos históricos, parâmetros e anexos numéricos.
- [23 estratégias](relatorio_23_estrategias_tradingview/README.md): regras e exemplos das estratégias.

As fichas e os anexos históricos conservam suas fontes, datas, cálculos e classificações. Os mocks de teste são documentados separadamente; o estudo histórico de Price Target continua sem consenso real de analistas. As atualizações de carregamento não constituem uma nova auditoria matemática de todo o catálogo nem publicação de uma versão remota.
