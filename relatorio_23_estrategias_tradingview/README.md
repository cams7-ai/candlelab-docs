# 23 estratégias do TradingView — BTC/USDT 1h

**Contratos da aplicação atualizados em 09/12/2026:** 56 estratégias/componentes canônicos e oito aliases preservam os 64 contratos anteriores. As fichas 03 e 16 usam os executores canônicos de Bollinger Stop e Channel Breakout, com as configurações documentadas no relatório principal; os IDs antigos continuam aceitos. Veja [aliases e reprodução histórica](../docs/refatoracao_v0.4.0.md#estratégias-unificadas-e-compatibilidade). Fórmulas, operações e anexos desta edição não foram recalculados.

**Compatibilidade com a aplicação, atualizada em 08/12/2026:** os anexos desta edição histórica não foram recalculados. A API possui 126 registros canônicos e 16 aliases fora do catálogo. Consulte a [unificação dos indicadores](../docs/refatoracao_v0.4.0.md#indicadores-unificados-e-compatibilidade) para IDs atuais, políticas de reprodução e núcleos compartilhados.

Abra [relatorio_23_estrategias_tradingview.md](relatorio_23_estrategias_tradingview.md).

- **Relatório principal:** explicações, parâmetros usados e 23 gráficos com candles reais.
- **Exemplos selecionados:** busca em sessões trimestrais independentes de 10.000 USDT, do mais recente para o mais antigo, escolhendo a última operação naturalmente encerrada com lucro líquido, quando existente. O teste contínuo desde 2017 é preservado separadamente. Perdas e custos permanecem nos anexos.
- **Cálculos separados:** JSON/CSV em `calculos`; candles importáveis no formato Binance em `data`.
- **Metodologia:** [metodologia_calculos.md](metodologia_calculos.md), com fórmulas e regras de execução.
- **Originais:** PDF de referência e arquivos mensais verificados em `fontes`.
- **Reprodução:** scripts Python; `scripts/validar_pacote.py` confere integridade, contas e seleção dos exemplos.

Extraia a pasta inteira antes de abrir o Markdown, para preservar os links das imagens. Os anexos `.gz` reduzem o tamanho do pacote; podem ser abertos por Python/gzip ou descompactados por `scripts/descompactar_anexos.py`.

Candles reais não tornam uma execução simulada uma negociação real. As tarifas e o slippage são hipóteses. ADX Breakout e a execução por SAR têm adaptações identificadas; todas as estratégias usam modo somente comprado Spot. Um exemplo vencedor não comprova lucro no conjunto do histórico.
