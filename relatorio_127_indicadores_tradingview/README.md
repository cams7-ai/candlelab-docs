# 127 indicadores do TradingView — BTC/USDT 1h

**Fontes — atualização de 10/12/2026:** a aba padrão de Open Interest é **Buscar na Binance Futures**, com intervalo e datas UTC; a reprodução histórica da ficha 074 pode ser escolhida em **Fonte da consulta**. Importação histórica e biblioteca persistente continuam disponíveis. Price Target mantém JSON e Mockoon fictício. Consulte os guias de [fontes](../docs/fontes_auxiliares_indicadores.md), [Open Interest](../docs/open_interest_v0.4.0.md), [Price Target](../docs/analyst_price_target_v0.4.0.md) e a [validação dos fluxos](../docs/validacao_fontes_mockoon_v0.4.0.md). Os estudos históricos e anexos deste pacote permanecem preservados.

**Compatibilidade com a aplicação, atualizada em 08/12/2026:** os anexos desta edição histórica não foram recalculados. A API possui 126 registros canônicos e 16 aliases fora do catálogo. Consulte a [unificação dos indicadores](../docs/refatoracao_v0.4.0.md#indicadores-unificados-e-compatibilidade) para IDs atuais, políticas de reprodução e núcleos compartilhados.

**Revisão 2:** cinco gráficos anteriormente sem cálculo foram completados. Amplitude usa BTC/ETH/BNB/SOL/XRP reais; fases lunares usam efemérides; Open Interest usa futuros em conjunto separado. Somente Price Target permanece sem uma fonte verificada de consenso de analistas. O modo Médias do Technical Ratings é uma configuração selecionada, com 15 componentes calculados.

Abra [relatorio_127_indicadores_tradingview.md](relatorio_127_indicadores_tradingview.md).

O pacote contém as 127 fichas do PDF, 127 figuras novas, os 127 gráficos originais, candles reais da Binance, parâmetros, cálculos em JSON/CSV e scripts para reprodução offline.

- `images/`: figuras novas sobre dados reais ou contexto indicando dados externos ausentes.
- `images/originais_pdf/`: gráficos simulados originais, extraídos sem alterações.
- `data/`: candles Binance, dados intrabar de 1m e exemplos numéricos dos 127 itens.
- `calculos/`: séries completas, valores intermediários, eventos e parâmetros.
- `fontes/`: PDF de origem, texto extraído, URLs e arquivos históricos com checksums.
- `scripts/`: geração, validação, testes e descompactação dos anexos.

O histórico BTC de 81.149 candles foi preservado. Os indicadores usam uma janela contínua de 4.000 horas para cálculo e, em geral, mostram as últimas 240 horas. Delta e Up/Down Volume usam dados reais de 1m; correlação usa BTC e ETH; sazonalidade usa meses completos do histórico.

Não há simulação de carteira nem promessa de lucro por indicador. Dados externos ausentes e adaptações são identificados. Technical Ratings usa o grupo de médias (15 componentes), sem inventar o grupo combinado de 26.

Extraia todo o ZIP antes de abrir o Markdown, para preservar as imagens e os links. Os anexos `.gz` podem ser descompactados com `python3 scripts/descompactar_anexos.py`.

Consulte [metodologia_calculos.md](metodologia_calculos.md) para fórmulas, limites e reprodução.

A revisão pode ser conferida com `python3 scripts/validar_revisao.py`. As novas origens estão em [origem_revisao.json](fontes/origem_revisao.json).
