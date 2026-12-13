# 23 estratégias do TradingView — BTC/USDT 1h

**Contratos da aplicação atualizados em 09/12/2026:** 56 estratégias/componentes canônicos e oito aliases preservam os 64 contratos anteriores. As fichas 03 e 16 usam os executores canônicos de Bollinger Stop e Channel Breakout, com as configurações documentadas no relatório principal; os IDs antigos continuam aceitos. Veja [aliases e reprodução histórica](../docs/refatoracao_v0.4.0.md#estratégias-unificadas-e-compatibilidade). Fórmulas, operações e anexos desta edição não foram recalculados.

**Compatibilidade com a aplicação, atualizada em 08/12/2026:** os anexos desta edição histórica não foram recalculados. A API possui 126 registros canônicos e 16 aliases fora do catálogo. Consulte a [unificação dos indicadores](../docs/refatoracao_v0.4.0.md#indicadores-unificados-e-compatibilidade) para IDs atuais, políticas de reprodução e núcleos compartilhados.

Abra [relatorio_23_estrategias_tradingview.md](relatorio_23_estrategias_tradingview.md).

- **Relatório principal:** explicações, parâmetros usados e 23 gráficos com candles reais.
- **Exemplo 01 revisado em 13/12/2026:** 285 candles (240 de aquecimento e 45 de negociação), conferidos com a sessão Bar up/down. O recálculo usa o motor `CANDLELAB_ENGINE@4` e passo de 0,000001 BTC, com resumo e eventos idênticos à sessão. Reproduza com [atualizar_bar_up_down_sessao.py](scripts/atualizar_bar_up_down_sessao.py); o script geral preserva essa revisão.
- **Exemplo 02 revisado em 13/12/2026:** 295 candles (240 de aquecimento e 55 de negociação), conferidos com a sessão Bollinger. Reprodução com ordens stop no motor `CANDLELAB_ENGINE@3`, todo o caixa disponível, slippage zero e passo de 0,000001 BTC. Resumo e eventos conferidos contra a sessão. Use [atualizar_bollinger_sessao.py](scripts/atualizar_bollinger_sessao.py); o script geral preserva a revisão.
- **Exemplo 03 revisado em 13/12/2026:** 295 candles, com 240 de aquecimento e 55 de negociação. O backtest indicado é a referência principal para parâmetros, operações, séries e resultados; a análise de Bollinger e SMA20 da mesma sessão é complementar. A nova conferência manteve os intervalos e resultados anteriores, que já vinham desse backtest. Use [atualizar_bollinger_directed_sessao.py](scripts/atualizar_bollinger_directed_sessao.py), que compartilha a geração com o exemplo 02.
- **Exemplo 06 revisado em 13/12/2026:** 312 candles (240 de aquecimento), parâmetros da sessão Greedy e recálculo no motor `CANDLELAB_ENGINE@4`, com resumo e eventos conferidos contra a sessão. Reproduza com [atualizar_greedy_sessao.py](scripts/atualizar_greedy_sessao.py); o script geral preserva essa revisão.
- **Demais exemplos atualizados em 11/12/2026:** cada JSON `data/*-klines-warmup-240.json` inicia uma sessão independente de 10.000 USDT, com 240 barras de aquecimento. Indicadores, operações, resultados e gráficos são recalculados apenas nessa janela; seleciona-se a última saída natural lucrativa, quando existente. O teste contínuo e a busca trimestral da edição histórica permanecem nos anexos.
- **Cálculos separados:** JSON/CSV em `calculos`; candles importáveis no formato Binance em `data`.
- **Metodologia:** [metodologia_calculos.md](metodologia_calculos.md), com fórmulas e regras de execução.
- **Originais:** PDF de referência e arquivos mensais verificados em `fontes`.
- **Reprodução:** com as dependências de `requirements.txt`, execute `python scripts/atualizar_exemplos_warmup.py` para os exemplos sem revisão por sessão e `python scripts/validar_exemplos_warmup.py` para conferi-los. `scripts/gerar_relatorio.py` reproduz a edição histórica e sobrescreve o relatório; `scripts/validar_pacote.py` confere os anexos históricos e a integridade do pacote.

Extraia a pasta inteira antes de abrir o Markdown, para preservar os links das imagens. Os anexos `.gz` reduzem o tamanho do pacote; podem ser abertos por Python/gzip ou descompactados por `scripts/descompactar_anexos.py`.

Candles reais não tornam uma execução simulada uma negociação real. As tarifas e o slippage são hipóteses. ADX Breakout e a execução por SAR têm adaptações identificadas; todas as estratégias usam modo somente comprado Spot. Um exemplo vencedor não comprova lucro no conjunto do histórico.
