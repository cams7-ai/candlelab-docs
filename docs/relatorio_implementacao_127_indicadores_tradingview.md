# Cobertura dos 127 indicadores do TradingView no CandleLab

**Fontes — atualização de 10/12/2026:** A interface de `OPEN_INTEREST@1` abre em **Carregar fonte → Buscar na Binance Futures**, com símbolo vinculado à sessão, intervalo das observações e início/fim em UTC editáveis dentro do período da sessão. A consulta oficial usa `https://fapi.binance.com/futures/data/openInterestHist`, com paginação automática e disponibilidade nos últimos 30 dias. **Enviar JSON** e a biblioteca persistente continuam disponíveis para históricos preservados. A demonstração usa o seletor **Fonte da consulta**, com a opção **Demonstração — reprodução histórica 074**; ambiente e rota antigos permanecem para testes e compatibilidade. `ANALYST_PRICE_TARGET@1` continua com importação JSON, fonte de demonstração de consenso e exemplo local; a Binance Futures não fornece consenso de analistas. Consulte o [guia de fontes](fontes_auxiliares_indicadores.md), o [guia de Open Interest](open_interest_v0.4.0.md) e a [validação direcionada](validacao_fontes_mockoon_v0.4.0.md). As seções históricas abaixo preservam suas datas e contagens.

Registro histórico da versão 0.3.0. As classificações e contagens abaixo refletem essa base. Consulte o [estado atual da expansão 0.4.0](expansao_v0.4.0.md), com análise independente, exportação e novos indicadores; as equivalências parciais de CVD/delta continuam explicitadas.

**Data da análise:** 24 de novembro de 2026.

**Consulta dos códigos atuais (08/12/2026):** o [índice dos 127 indicadores](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indice) e cada ficha agora informam os IDs versionados cadastrados na aplicação 0.4.0, conferidos no catálogo local da API (126 registros canônicos e 16 aliases fora do registro). A [tabela de compatibilidade](refatoracao_v0.4.0.md#indicadores-unificados-e-compatibilidade) distingue os IDs antigos e seus destinos. As fichas 021, 066 e 117 são visualizações web sem ID de cálculo. Consulte também o [mapa de cobertura](cobertura_v0.4.0.json). A matriz e as contagens deste documento continuam sendo o registro histórico da 0.3.0.

**Referência:** [Relatório dos 127 indicadores do TradingView — edição Markdown com exemplos históricos](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md), sua [metodologia](../relatorio_127_indicadores_tradingview/metodologia_calculos.md), parâmetros e anexos numéricos completos. Foi considerada a revisão que inclui amplitude de cinco pares, efemérides lunares e Open Interest real de futuros.

**Projetos:** `../candlelab-api`, versão declarada `0.3.0`, commit `82f03da`; `../candlelab-web`, versão declarada `0.3.0`, commit `7fa88ae`. Ambos estavam sem alterações locais indicadas por `git status --short`. Nenhum código desses projetos foi modificado.

## 1. Resultado geral

O CandleLab atual **não tem um catálogo de 127 indicadores independentes**. A API calcula alguns indicadores como parte das estratégias e publica séries após um processamento. O frontend desenha as séries recebidas; não completa os cálculos ausentes.

| Classificação | Quantidade | Fichas do relatório |
|---|---:|---|
| **C — Núcleo de cálculo compatível** | **6** | 019 Bollinger; 037 Donchian; 064 cruzamento SMA9/21; 087 ROC; 089 RSI; 102 SMA |
| **D — Cálculo existente com divergências** | **6** | 007 ATR; 016 ADX; 043 EMA; 067 MACD; 080 VWAP cumulativo; 122 VWAP autoancorado |
| **P — Suporte parcial ou primitiva disponível** | **5** | 065 ribbon de médias; 105 SMMA; 118 Volatility Stop; 119 Volume; 127 DMI |
| **N — Indicador específico não implementado** | **110** | Demais fichas da matriz |
| **Total** | **127** | |

Essas categorias são exclusivas. Há **12 fichas com um cálculo principal disponível**, sendo seis com divergências, e outras cinco com suporte parcial. Isso não significa 17 indicadores completos acessíveis por um seletor independente, nem 17 implementações distintas: as fichas 080 e 122 são relacionadas ao mesmo VWAP diário existente.

Os seis núcleos compatíveis foram comparados aos anexos sobre os mesmos **4.000 candles reais**, incluindo os parâmetros da referência. Essa compatibilidade matemática não certifica igualdade visual com o TradingView nem reproduz operações lucrativas: **indicador não é estratégia**.

## 2. Critérios e escopo

- **C:** o núcleo descrito na ficha é efetivamente calculado e pode aparecer nas séries das estratégias atuais, com os parâmetros adequados. Não é apenas uma fórmula que seria fácil acrescentar.
- **D:** o cálculo principal existe, mas inicialização, âncora, componentes publicados ou parametrização impedem igualdade com a ficha.
- **P:** há dados, uma primitiva ou parte relevante da construção, mas falta o indicador completo e/ou sua publicação e visualização próprias.
- **N:** não foi encontrada implementação integrada do indicador específico, mesmo quando EMA, ATR, volume ou outra matéria-prima existe.

Uma primitiva não conta automaticamente como todos os indicadores derivados dela. Ter RSI não implementa Stoch RSI ou divergência; ter ATR não implementa Supertrend, Chandelier ou Keltner; ter dados de ETH não calcula correlação; retorno da carteira não é Performance do ativo.

O escopo é o conteúdo local fornecido, incluindo suas adaptações declaradas. Não foi feita auditoria dos scripts atuais da plataforma TradingView. As fórmulas do pacote são independentes, e várias fichas são explicitamente aproximações ou visualizações retrospectivas.

Os scripts do pacote documental calculam os indicadores offline, mas **não são importados ou executados pelo serviço/worker do CandleLab**. Além disso, `scripts/calculos_base.py` contém definições que recebem ajustes posteriores em `gerar_pacote.py` e na revisão de dados. Por isso, foram usados o Markdown revisado, a metodologia e os JSONs finais; descrições antigas intermediárias não foram tratadas como a versão final do estudo.

## 3. Onde a lógica atual está

| Responsabilidade | Evidência |
|---|---|
| SMA, EMA, RSI, Bollinger, MACD, ATR/ADX e suavização Wilder | [API: exportações atuais das primitivas](../../candlelab-api/candlelab/domain/indicators/__init__.py) (antigo `indicators.py`), classes `MovingAverage`, `RSI`, `Bands`, `MACD`, `Volatility` e `Wilder` |
| Cruzamento de duas médias e reversão RSI | [API: strategies.py](../../candlelab-api/candlelab/domain/strategies.py), `CrossStrategy`, `RSIStrategy` e registro |
| ROC, extremos da janela anterior, VWAP diário e média anterior de volume | [API: tutorial.py](../../candlelab-api/candlelab/domain/tutorial.py), `TutorialStrategy._close`, especialmente linhas 397–428 |
| Valores publicados por componente e trailing ATR | [API: components.py](../../candlelab-api/candlelab/domain/components.py), funções de regras e `atr_exit` |
| Serialização dos indicadores por candle e patrimônio da carteira | [API: engine.py](../../candlelab-api/candlelab/domain/engine.py), `simulate` |
| Combinações livres e séries com prefixo por membro | [API: combinations.py](../../candlelab-api/candlelab/domain/combinations.py), `CombinedStrategy` |
| Importação de OHLCV e dados preservados | [API: candles.py](../../candlelab-api/candlelab/domain/candles.py), `Candle` e `parse_candles` |
| Contrato de candles e endpoint de séries | [API: schemas.py](../../candlelab-api/candlelab/schemas.py), `CandleResponse`; [api.py](../../candlelab-api/candlelab/api.py), `/runs/{run_id}/series` |
| Interface de parâmetros e carregamento dos resultados | [Web: NewRun.tsx](../../candlelab-web/src/components/NewRun.tsx) e [SessionDetail.tsx](../../candlelab-web/src/components/SessionDetail.tsx) |
| Gráfico, painéis, linhas e histogramas | [Web: Chart.tsx](../../candlelab-web/src/components/Chart.tsx), especialmente linhas 103–166 |
| Modo demonstração e séries ilustrativas | [Web: main.tsx](../../candlelab-web/src/main.tsx) e [mocks/fixtures.ts](../../candlelab-web/src/mocks/fixtures.ts) |

O catálogo publicado tem 34 estratégias/componentes, não 34 indicadores independentes. O endpoint de indicadores retorna valores vinculados a uma run concluída; não oferece uma API geral para escolher livremente qualquer indicador da lista de 127.

## 4. Matriz dos 127 indicadores

Cada nome aponta para sua ficha no documento de referência. A coluna de configuração reproduz a configuração da edição local, não uma alegação de parâmetros universais do built-in.

### Fichas 001–032

| Nº / Indicador | Configuração da referência | Status | Implementação atual / lacuna |
|---|---|:---:|---|
| 001 — [24-hour volume](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-001) | Soma do quote asset volume Binance (campo 7) de 24 candles horários fechados. | **N** | `quote_volume` é preservado, mas não há soma móvel de 24h do campo 7. |
| 002 — [Accumulation/distribution](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-002) | Multiplicador (2C-H-L)/(H-L), aplicado ao volume e acumulado desde a primeira barra. | **N** | Sem ADL cumulativa; volume e fechamento no OHLCV não geram a série automaticamente. |
| 003 — [Advance-decline line](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-003) | Universo fixo BTC/ETH/BNB/SOL/XRP contra USDT; soma cumulativa de ativos em alta menos em baixa, por fechamento horário. | **N** | Sem alinhamento do universo de cinco pares nem contagem cumulativa de altas/baixas. |
| 004 — [Advance-decline ratio](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-004) | Mesmo universo real de cinco pares; número em alta dividido pelo número em baixa; fechamento contra hora anterior. | **N** | Sem contagem e razão A/D multiativos; ranking importado não é essa razão. |
| 005 — [Advance-decline ratio (bars)](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-005) | Janela 20; alta se C>O e baixa se C<O; dojis excluídos. | **N** | Sem contagem móvel de candles verdes/vermelhos e razão entre contagens. |
| 006 — [Amplitude média diária](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-006) | Média das amplitudes H−L de 5 dias UTC anteriores completos; valor constante no dia atual. | **N** | Sem agregação diária UTC e média das amplitudes dos cinco dias anteriores completos. |
| 007 — [Amplitude média verdadeira](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-007) | True Range suavizado por Wilder em 14 barras. | **D** | `Volatility` calcula ATR Wilder; descarta TR da barra inicial. Ver seção 6.2. |
| 008 — [Arnaud Legoux moving average](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-008) | Janela 20; offset 0,85; sigma 6; pesos gaussianos. | **N** | Sem pesos gaussianos ALMA ou parâmetros offset/sigma no domínio. |
| 009 — [Aroon](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-009) | 25 intervalos entre extremos; janela de 26 barras; empate favorece o extremo mais recente. | **N** | Sem recência de máximas/mínimas e linhas Aroon Up/Down. |
| 010 — [Aroon oscillator](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-010) | Mesmas linhas Aroon 25; diferença em pontos. | **N** | Sem Aroon Up/Down e sua diferença. |
| 011 — [Auto fib extension](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-011) | Pivôs 3/3 reais; três âncoras confirmadas; C+r×(B−A), r=1/1,272/1,618; níveis só após confirmação de C. | **N** | Sem pivôs 3/3 confirmados, três âncoras e projeções Fibonacci. |
| 012 — [Auto fib retracement](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-012) | Último movimento entre dois pivôs 3/3 reais; retrações 38,2/50/61,8%; só após confirmar o extremo final. | **N** | Sem pivôs/âncoras confirmadas e níveis de retração. |
| 013 — [Auto key levels - BETA](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-013) | DiaUTC anterior;24 faixas; volume de cada candle real de 1m alocado ao preço típico; área de 70% expandida contiguamente a partir do POC. | **N** | Sem perfil de volume intrabar, POC e área de valor do dia anterior. |
| 014 — [Auto pitchfork](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-014) | Garfo de Andrews por três pivôs 3/3 reais; medianaA→ponto médioBC; paralelas por B e C; desenho após confirmação de C. | **N** | Sem três âncoras confirmadas ou geometria do garfo de Andrews. |
| 015 — [Auto trendlines - BETA](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-015) | Dois últimos fundos 3/3 confirmados; extensão linear após confirmação do segundo. | **N** | Sem detector de fundos confirmados e extensão linear entre âncoras. |
| 016 — [Average directional index](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-016) | Suavização Wilder; DMI 14 e ADX 14. | **D** | `Volatility` calcula ADX; sementes e primeiro índice válido diferem. Ver seção 6.2. |
| 017 — [Awesome oscillator](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-017) | SMA5 - SMA34 do ponto médio H/L. | **N** | Sem diferença de SMA5 e SMA34 da fonte HL2. |
| 018 — [Balance of power](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-018) | BOP bruto = (C-O)/(H-L); gráfico suavizado por SMA5. | **N** | Sem BOP bruto e sua SMA5. |
| 019 — [Bandas de Bollinger](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-019) | SMA20 ± 2 desvios-padrão populacionais do fechamento. | **C** | `Bands(20,2)` publica média e bandas populacionais em componentes Bollinger. |
| 020 — [Bandas de Bollinger %B](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-020) | Bandas SMA20/2 desvios; escala em razão 0-1. | **N** | Bandas existem, mas a normalização %B não é calculada/publicada. |
| 021 — [Barras de Bollinger](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-021) | OHLC reais; pavios e corpo com largura visual igual; últimas 60 horas. | **N** | Candles normais existem; não há apresentação específica de corpo/pavio largos. |
| 022 — [BBTrend](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-022) | Bandas curtas 20 e longas 50, ambas com 2 desvios-padrão. | **N** | Sem combinação das bandas curtas/longas e normalização do BBTrend. |
| 023 — [CCI Woodies](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-023) | Dois CCIs do preço típico; não são reproduzidas todas as cores e regras dos padrões Woodies. | **N** | Sem CCI ou apresentação dos componentes Woodies. |
| 024 — [Chaikin money flow](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-024) | Soma do volume ponderado pelo fechamento na amplitude / soma de volume; janela 20. | **N** | Sem fluxo monetário Chaikin e normalização por volume. |
| 025 — [Chaikin oscillator](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-025) | EMA3 da ADL - EMA10 da ADL. | **N** | Sem ADL e diferença das suas EMAs 3/10. |
| 026 — [Chande Kroll stop](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-026) | ATR10 × 1; extremos de 10 barras; segunda janela de 9 barras. | **N** | ATR existe; não há extremos e segunda janela do Chande Kroll. |
| 027 — [Chande momentum oscillator](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-027) | 100 × (altas - baixas)/(altas + baixas); janela 14. | **N** | Ganhos/perdas internos do RSI não são o CMO por somas de janela. |
| 028 — [Chandelier exit](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-028) | Extremos de 22 e ATR22 × 3; fórmulas brutas dos dois lados, sem estado de posição. | **N** | Trailing ATR atual não usa a fórmula de extremos 22/ATR22 dos dois lados. |
| 029 — [Chop zone](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-029) | Mapa simplificado: ΔEMA34/ATR14; positivo>0,10, negativo<−0,10, neutro entre ambos. | **N** | EMA/ATR existem; não há índice de inclinação normalizado e mapa de zonas. |
| 030 — [Choppiness index](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-030) | 14 barras; razão logarítmica entre caminho por True Range e amplitude total. | **N** | Sem logaritmo da relação caminho TR/amplitude em 14 barras. |
| 031 — [Commodity channel index](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-031) | Preço típico; SMA20; desvio absoluto médio; constante 0,015. | **N** | Sem desvio absoluto médio do preço típico e CCI20. |
| 032 — [Coppock curve](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-032) | ROC14 + ROC11, suavizados por WMA10. Barras horárias para ensino, sem equivalência ao uso mensal original. | **N** | ROC é disponível; faltam combinação ROC14/11 e WMA10. |

### Fichas 033–064

| Nº / Indicador | Configuração da referência | Status | Implementação atual / lacuna |
|---|---|:---:|---|
| 033 — [Correlation coefficient](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-033) | Pearson dos retornos percentuais de 1h de BTCUSDT e ETHUSDT, janela 30; alinhamento por timestampUTC. | **N** | Z-score BTC/ETH de Pairs não é Pearson dos retornos alinhados. |
| 034 — [Cumulative volume delta](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-034) | Delta por direção dos candles reais de 1m; doji usa C anterior e mantém polaridade em empate; soma diáriaUTC. | **N** | Sem classificação das intrabarras de 1m e acumulação diária; `flow` importado não é CVD. |
| 035 — [Cumulative volume index](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-035) | Mesmo universo de cinco pares; acumula volume financeiro em USDT dos ativos em alta menos dos ativos em baixa. | **N** | Sem agregação do volume financeiro de altas/baixas de cinco pares. |
| 036 — [Detrended price oscillator](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-036) | Preço de 11 barras atrás menos SMA20 atual; valor exibido na barra de cálculo, sem deslocar o desenho para o passado. | **N** | SMA existe; não há DPO de preço defasado menos média atual. |
| 037 — [Donchian channels](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-037) | Canal de 20 barras anteriores; candle atual excluído para ilustrar comparação de rompimentos. | **C** | Swing publica máxima/mínima das 20 barras anteriores como `resistance`/`support`. |
| 038 — [Double exponential moving average](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-038) | DEMA = 2 EMA20 - EMA20(EMA20). | **N** | EMA simples existe; não há duas cascatas e combinação DEMA. |
| 039 — [Ease of movement](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-039) | Deslocamento do ponto médio × amplitude / volume; escala visual ×10.000; SMA14. | **N** | Sem deslocamento HL2/amplitude/volume e suavização EOM. |
| 040 — [Elder's force index](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-040) | Variação absoluta do fechamento × volume, suavizada por EMA13. | **N** | Sem produto variação absoluta×volume e EMA13 do EFI. |
| 041 — [Envelope](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-041) | Envelope fixo de ±2% em torno da SMA20. | **N** | SMA20 existe, mas não há bandas percentuais de Envelope. |
| 042 — [Estocástico](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-042) | Amplitude 14; %K suavizado por SMA3; %D=SMA3 de %K. | **N** | Sem raw %K, suavizações K/D ou estocástico completo. |
| 043 — [Exponential moving average](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-043) | Alfa=2/21; inicialização no primeiro fechamento. | **D** | `MovingAverage` exponencial existe; semente SMA em vez do primeiro fechamento. |
| 044 — [Fisher transform](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-044) | Normalização H/L em 10 barras; filtro recursivo 0,33/0,67; clipping ±0,999; transformação logarítmica. | **N** | Sem normalização, clipping e recursão Fisher. |
| 045 — [Força Altista Baixista](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-045) | Dois componentes exibidos separadamente para facilitar a leitura. | **N** | EMA existe, mas Bull Power e Bear Power não são publicados/calculados como indicador. |
| 046 — [Gaps](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-046) | Gap de amplitude: L atual>H anterior ou H atual<L anterior; busca nas 4.000 horas reais. | **N** | Parser valida lacunas de tempo; não detecta os gaps de amplitude desta ficha. |
| 047 — [Historical volatility](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-047) | Desvio-padrão de retornos logarítmicos horários em 30 barras; anualização √(365×24). | **N** | Sem desvio dos retornos logarítmicos e anualização; ATR não é volatilidade histórica. |
| 048 — [Hull moving average](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-048) | WMA4 de (2 WMA10 - WMA20); raiz de 20 arredondada para baixo. | **N** | Sem WMA/HMA e combinação de médias ponderadas. |
| 049 — [IFR de Connors](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-049) | Média de RSI3 do preço, RSI2 da sequência e rank da variação atual contra 100 anteriores. | **N** | RSI existe; faltam sequência, percent rank e média dos três componentes. |
| 050 — [Intervalo percentual de Williams](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-050) | Maior máxima e menor mínima de 14 barras; escala -100 a 0. | **N** | Extremos móveis existem; não há cálculo normalizado Williams %R. |
| 051 — [Kaufman's adaptive moving average](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-051) | Eficiência 10; limites de resposta 2/30; constante de suavização elevada ao quadrado. | **N** | Sem razão de eficiência e atualização adaptativa KAMA. |
| 052 — [Keltner channels](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-052) | Canal de Keltner ilustrativo: EMA20 e ATR14 × 2. | **N** | EMA/ATR são disponíveis; não há série do canal Keltner. |
| 053 — [Klinger oscillator](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-053) | VF=V×2×(dm/cm−1)×Trend×100; dm=H−L; cm acumula dm no mesmoTrend e reinicia com dm anterior+atual na mudança; EMAs 34/55 e sinal 13. | **N** | Sem construção de Volume Force, acumulação de amplitude e EMAs do Klinger. |
| 054 — [Know sure thing](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-054) | ROCs 10/15/20/30; SMAs 10/10/10/15; pesos 1/2/3/4; sinal 9. | **N** | ROC/SMA existem; não há combinação de quatro horizontes e sinal KST. |
| 055 — [Largura da Banda de Bollinger](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-055) | 100 × (banda superior - inferior)/SMA20; bandas de 2 desvios. | **N** | Bandas existem; não há largura relativa BBW calculada/publicada. |
| 056 — [Least squares moving average](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-056) | Regressão linear em 25 barras; valor da reta no extremo direito; offset zero. | **N** | Sem regressão móvel e valor da reta no extremo direito. |
| 057 — [Linear regression channel](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-057) | RegressãoOLS das últimas 120 barras; ±2 desvios populacionais dos resíduos; janela fixa. | **N** | Sem regressão OLS de janela fixa e bandas dos resíduos. |
| 058 — [Mass index](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-058) | Soma 25 de EMA9(H-L)/EMA9(EMA9(H-L)). | **N** | Sem cascata de EMA de amplitude, razão e soma do Mass Index. |
| 059 — [McGinley dynamic](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-059) | MD = MD anterior + (C-MD anterior)/(14 × (C/MD anterior)^4); sem fator adicional k. | **N** | Sem recorrência McGinley e resposta pela quarta potência da razão. |
| 060 — [Mediana](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-060) | Mediana 20 da fonte HL2, EMA20 e bandas de ATR14 × 2. | **N** | Sem mediana móvel de HL2, sua EMA e bandas próprias. |
| 061 — [Momentum](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-061) | Fechamento atual menos fechamento de dez barras atrás. | **N** | `MOMENTUM@1` calcula ROC percentual, não diferença absoluta em dez barras. |
| 062 — [Money flow index](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-062) | Preço típico × volume; fluxo separado pela direção do preço típico; janela 14. | **N** | Sem fluxos monetários positivos/negativos e MFI. |
| 063 — [Moon phases](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-063) | Efemérides geocêntricas Astronomy Engine 2.1.19, calculadas no horário UTC real de abertura de cada candle; quatro fases por ângulo eclíptico. | **N** | Sem biblioteca/integração de efemérides e eventos lunares. |
| 064 — [Moving average crossover](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-064) | Cruzamentos de duas médias simples, 9 e 21. | **C** | `SMA_CROSS@1` padrão 9/21 calcula as duas linhas e cruzamentos. |

### Fichas 065–096

| Nº / Indicador | Configuração da referência | Status | Implementação atual / lacuna |
|---|---|:---:|---|
| 065 — [Moving average ribbon](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-065) | Faixa com quatro SMAs: 5, 10, 20 e 40. | **P** | SMAs são componíveis, mas não há ribbon publicada das quatro janelas. Ver seção 7.1. |
| 066 — [Multi-time period charts](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-066) | CaixasOHLC de cada diaUTC; dia atual parcial identificado; semHeikinAshi. | **N** | Suportar 1m/5m/1h separadamente não cria caixas OHLC diárias sobrepostas. |
| 067 — [Média móvel convergente e divergente](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-067) | EMA12 - EMA26; EMA9 do MACD; histograma MACD - sinal. | **D** | Linhas MACD/sinal existem, com sementes diferentes; falta histograma. Ver seção 6.3. |
| 068 — [Média móvel ponderada por volume](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-068) | Soma 20 de fechamento × volume / soma 20 de volume. | **N** | VWAP diário não é VWMA20 de janela móvel; esta não está calculada. |
| 069 — [Média Móvel Tripla (TRIX)](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-069) | Variação percentual da terceira EMA15; sinal EMA9. | **N** | Sem tripla suavização EMA15 e ROC da terceira média/sinal TRIX. |
| 070 — [Negative volume index](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-070) | Atualização pelo retorno apenas quando V atual < V anterior. | **N** | Sem índice acumulado condicionado à redução do volume. |
| 071 — [Net volume](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-071) | Sinal pela variação C-C anterior; volume com sinal; empates produzem zero. | **N** | Sem volume com sinal pela variação do fechamento. |
| 072 — [Nuvem Ichimoku](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-072) | Ichimoku 9/26/52; nuvem deslocada 26 barras à direita; Chikou 26 à esquerda. | **N** | Sem Tenkan/Kijun/spans/Chikou e deslocamentos da nuvem. |
| 073 — [On-balance volume](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-073) | Volume somado em altas de fechamento, subtraído em baixas, zero em empates. | **N** | Sem soma cumulativa de volume com sinal da variação de fechamento. |
| 074 — [Open interest](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-074) | Binance BTCUSDT perpétuo USD-M; última observação realmente disponível dentro de cada hora; campos sum_open_interest e valor nocional preservados. | **N** | Instrumentos atuais são Spot; sem aquisição/contrato de Open Interest de futuros. |
| 075 — [Percentage volume oscillator](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-075) | Diferença percentual entre EMA12 e EMA26 do volume. | **N** | Sem EMAs do volume, razão percentual PVO e seu sinal. |
| 076 — [Performance](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-076) | Base fixa no primeiro fechamento; retorno simples do ativo. | **N** | `return_pct` é da carteira da estratégia; não existe série de Performance do ativo. |
| 077 — [Pivot points high low](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-077) | Pivôs 3/3; empate de extremos aceito; valores alinhados na confirmação. | **N** | Suportes/resistências móveis não são pivôs 3/3 confirmados. |
| 078 — [Pivot points standard](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-078) | H/L/C do dia UTC anterior completo: P=(H+L+C)/3; R1=2P−L; S1=2P−H. | **N** | Sem OHLC diário anterior e cálculo de P/R1/S1. |
| 079 — [Positive volume index](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-079) | Atualização pelo retorno apenas quando V atual > V anterior. | **N** | Sem índice acumulado condicionado ao aumento do volume. |
| 080 — [Preço médio ponderado por volume](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-080) | Âncora na barra 0; soma de preço típico × volume / soma do volume. | **D** | Scalping calcula VWAP HLC3, porém reinicia diariamente, não só na barra 0. |
| 081 — [Price momentum oscillator](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-081) | ROC1; filtros exponenciais com alfa 2/35 e 2/20; fator 10; sinal EMA10. | **N** | Sem ROC1 com filtros de alfa 2/35 e 2/20 e sinal PMO. |
| 082 — [Price oscillator](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-082) | Forma percentual: 100 × (EMA12-EMA26)/EMA26. | **N** | MACD absoluto existe; não há normalização percentual PPO nem seu sinal próprio. |
| 083 — [Price target](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-083) | Nenhuma série de consenso de analistas verificada foi obtida para este exemplo BTCUSDT. | **N** | Sem importação de consenso de analistas; a própria referência não obteve essa série. |
| 084 — [Price-volume trend](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-084) | Soma de volume × retorno fracionário de cada barra. | **N** | Sem acumulação de volume×retorno fracionário do preço. |
| 085 — [Pring's special K](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-085) | 12 ROCs 10/15/20/30/40/65/75/100/195/265/390/530; SMAs 10/10/10/15/50/65/75/100/130/130/130/195; pesos 1/2/3/4 repetidos; sinalSMA100+SMA100. | **N** | Sem soma dos 12 ROCs suavizados e sinal de longo prazo. |
| 086 — [Rank correlation index](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-086) | Correlação de Spearman entre ordem dos preços e ordem temporal em 14 barras; escala ×100. | **N** | Ranking entre moedas não é correlação de postos preço/tempo em janela. |
| 087 — [Rate of change](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-087) | 100 × (C/C de dez barras atrás - 1). | **C** | `MOMENTUM@1` calcula a fórmula ROC; configurar `roc_period=10` (padrão 5). |
| 088 — [RCI ribbon](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-088) | Três correlações por postos; períodos 9/26/52. | **N** | Sem RCI e suas três janelas 9/26/52. |
| 089 — [Relative strength index](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-089) | Ganhos e perdas suavizados por Wilder; período 14. | **C** | `RSI(14)` e estratégias RSI implementam Wilder e publicam a série. |
| 090 — [Relative vigor index](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-090) | Ponderação simétrica 1-2-2-1 de C-O e H-L, seguida de SMA10 e razão; sinal simétrico 4. | **N** | Sem ponderação simétrica do corpo/amplitude e razão de Vigor. |
| 091 — [Relative volatility index](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-091) | Desvio-padrão 10 separado pela direção C-C anterior; suavização Wilder 14; escala 0-100. | **N** | Sem dispersão separada pela direção e suavização RVI; RSI não é substituto. |
| 092 — [Relative volume at time](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-092) | Volume de cada hora / média da mesma hora em até cinco dias anteriores; modo não acumulado. | **N** | Média anterior de volume não compara a mesma hora dos cinco dias anteriores. |
| 093 — [Rob Booker - intraday pivot points](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-093) | Pivô(H+L+C)/3 do blocoUTC anterior de 8h; ausência de toque conhecida só ao fechar todo o bloco seguinte. | **N** | Sem pivôs por bloco UTC de 8h e verificação de toque após fechamento do bloco. |
| 094 — [Rob Booker - Knoxville divergence](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-094) | Pivôs 5/5 do preço; distância 5–60 barras; divergência regular pela comparação do oscilador nos mesmos extremos. FiltroRSI21 extremo 30/70 entre os pivôs. | **N** | Sem pivôs 5/5/divergência, distância temporal e filtros de Knoxville. |
| 095 — [Rob Booker - missed pivot points](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-095) | Pivô(H+L+C)/3 do blocoUTC anterior de 24h; ausência de toque conhecida só ao fechar todo o bloco seguinte. | **N** | Sem níveis e detecção de pivôs não tocados por bloco completo. |
| 096 — [Rob Booker - reversal](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-096) | MACD12/26 cruza zero junto com K(14,3)<20 para condição de alta; caso simétrico com K>80 para baixa. | **N** | MACD parcial existe; falta estocástico e evento composto desta adaptação. |

### Fichas 097–127

| Nº / Indicador | Configuração da referência | Status | Implementação atual / lacuna |
|---|---|:---:|---|
| 097 — [Rob Booker - Ziv ghost pivots](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-097) | P=(máxima do dia até agora+mínima do dia até agora+C atual)/3. | **N** | Sem extrema diária acumulada e projeção do pivô do dia seguinte. |
| 098 — [RSI divergence indicator](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-098) | Pivôs 5/5 do preço; distância 5–60 barras; divergência regular pela comparação do oscilador nos mesmos extremos. | **N** | RSI existe, mas não há detector de pivôs e divergências confirmadas. |
| 099 — [RSI Estocástico](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-099) | RSI14; janela estocástica 14; %K SMA3; escala 0-100. | **N** | RSI existe; faltam normalização estocástica e suavizações K/D. |
| 100 — [SAR Parabólico](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-100) | Fator de aceleração inicial/passo 0,02; máximo 0,20; inicialização comprada na primeira barra. | **N** | Sem estado/extremo/aceleração e pontos do Parabolic SAR. |
| 101 — [Sazonalidade](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-101) | Retorno mensal(C fim/O início−1)×100; somente mesesUTC completos e sem lacunas do histórico 2017–2026; média e desvio amostral por mês. | **N** | Sem agregação de meses completos, exclusão de lacunas e estatística sazonal. |
| 102 — [Simple moving average](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-102) | Média aritmética dos últimos 20 fechamentos. | **C** | `MovingAverage` simples e média20 de Bollinger/Swing são compatíveis. |
| 103 — [SMI ergodic indicator](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-103) | Dupla EMA5/20 de variação / dupla EMA5/20 de variação absoluta; escala em razão. | **N** | Sem dupla EMA da variação/variação absoluta, razão e sinal Ergodic. |
| 104 — [SMI ergodic oscillator](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-104) | Mesmo SMI Ergodic 5/20 e sinal 5 da ficha 103; histograma da diferença. | **N** | Sem Ergodic e histograma de diferença para o sinal. |
| 105 — [Smoothed moving average](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-105) | Semente por SMA20; atualização (19×média anterior + C)/20. | **P** | `Wilder` tem a recorrência correta; SMMA de fechamento não é publicada. Ver seção 7.2. |
| 106 — [Stochastic momentum index](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-106) | Amplitude 10; dupla EMA3 para distância ao centro e amplitude; razão ×200; sinal 3. | **N** | Sem distância ao centro, dupla EMA de amplitude e razão do SMI. |
| 107 — [Supertrend](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-107) | ATR10 de Wilder; multiplicador 3; continuidade das bandas e estado recursivo. | **N** | ATR existe, mas faltam bandas finais, continuidade e estado Supertrend. |
| 108 — [Technical ratings](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-108) | GrupoMAs:12 SMA/EMA(10/20/30/50/100/200), HMA9, VWMA20, Ichimoku 9/26/52; média dos 15 votos−1/0/+1; limiares±0,1/±0,5. | **N** | Sem 15 componentes completos, votos e pontuação MAs; composição all/any não equivale. |
| 109 — [Time-weighted average price](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-109) | Média acumulada de OHLC4 por candles igualmente espaçados; reinício à 00:00UTC. | **N** | Sem média diária acumulada de OHLC4; VWAP tem outra ponderação. |
| 110 — [Trading sessions](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-110) | Recortes analíticos UTC07–15 e 13–21, sobrepostos sobre preços reais; não são horários oficiais de bolsas. | **N** | Sessões de backtest não são faixas horárias desenhadas no gráfico. |
| 111 — [Trend strength index](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-111) | Pearson entre fechamento e índice da barra em 20observações. | **N** | Sem Pearson móvel entre preço e índice temporal das barras. |
| 112 — [Triple exponential moving average](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-112) | 3 EMA1 - 3 EMA2 + EMA3; todas com período 20. | **N** | Sem três cascatas e combinação linear TEMA. |
| 113 — [True strength index](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-113) | Dupla EMA25/13 de variação e variação absoluta; razão ×100; sinal 7. | **N** | Sem dupla EMA25/13 do impulso normalizado e sinal TSI. |
| 114 — [Ulcer index](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-114) | Recuos percentuais de máximos móveis 14; raiz da média de 14 recuos ao quadrado. | **N** | Drawdown máximo da carteira não é média quadrática dos recuos de preço. |
| 115 — [Ultimate oscillator](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-115) | Pressão C-min(L,C anterior); True Range; três razões ponderadas 4/2/1. | **N** | Sem pressão compradora/TR e combinação das três janelas. |
| 116 — [Up/down volume](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-116) | Soma dos volumes de 1m conforme C>O ou C<O; doji compara C com C anterior e empate é alta. | **N** | Volumes/taker preservados não são classificação direcional de intrabarras por esta regra. |
| 117 — [Visible average price](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-117) | Média aritmética dos 240 fechamentos da janela gráfica fixa; cálculo retrospectivo. | **N** | Zoom existe, mas não calcula média dos fechamentos da área visível. |
| 118 — [Volatility stop](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-118) | ATR20 ×2; extremo de fechamento desde a mudança de estado; referência móvel com troca de lado. | **P** | Há trailing ATR comprado; falta o estado bidirecional e extremos próprios. Ver seção 7.3. |
| 119 — [Volume](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-119) | Volume-base real Binance em BTC; SMA20; cor do histograma conformeC−O. | **P** | Volume bruto está no candle; faltam histograma por cor e SMA20 atual. Ver seção 7.4. |
| 120 — [Volume delta](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-120) | Delta por polaridade dos candles reais de 1m; abertura do candle de Delta=0; H/L do caminho acumulado intrahora. | **N** | `flow`/campos taker não implementam delta OHLC pela polaridade dos candles 1m. |
| 121 — [Vortex indicator](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-121) | Somas 14 dos deslocamentos H-L anterior e L-H anterior; normalização pelo True Range. | **N** | Sem deslocamentos entre H/L anteriores e normalização Vortex. |
| 122 — [VWAP auto-anchored](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-122) | Reinício determinístico a cada 72barras (três dias); fonte preço típico. | **D** | VWAP existente reinicia por dia UTC; não há âncora configurável em blocos de 72 barras. |
| 123 — [Weighted moving average](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-123) | Pesos lineares 1a 20; o maior peso corresponde ao fechamento mais recente. | **N** | Sem WMA de pesos temporais 1…20; SMA/EMA não a substituem. |
| 124 — [Williams alligator](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-124) | FonteHL2; médias suavizadas 13/8/5 e deslocamentos positivos 8/5/3. | **N** | Primitiva Wilder existe, mas não as três médias HL2 e deslocamentos Alligator. |
| 125 — [Williams fractal](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-125) | Pivôs 2/2; empate de extremos aceito; valores alinhados na confirmação. | **N** | Sem pivôs 2/2 e série de fractais alinhada à confirmação. |
| 126 — [Zigzag](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-126) | Pivôs 3/3 alternados; reversão mínima 2%; substitui pelo extremo mais forte do mesmo lado. | **N** | Sem pivôs alternados, filtro de reversão 2% e gestão da última perna. |
| 127 — [Índice de movimento direcional](../relatorio_127_indicadores_tradingview/relatorio_127_indicadores_tradingview.md#indicador-127) | DMI14; ATR e suavizações de Wilder; ADX14. | **P** | ADX e médias DM internas existem; +DI/−DI normalizados não são publicados. Ver seção 7.5. |


## 5. Indicadores com núcleo compatível

| Ficha | Como o cálculo aparece hoje | Parâmetros e observações |
|---|---|---|
| 019 — Bollinger | `Bands`; componentes `BOLLINGER_RECOVERY@1` e receitas publicam `sma`, `bollinger_lower`, `bollinger_upper` | Período 20, dois desvios populacionais. A regra de compra/venda das estratégias pode divergir sem que o cálculo das bandas esteja incorreto. |
| 037 — Donchian | Swing publica `support` e `resistance` da janela anterior | `SWING_TRADING@1`, `lookback=20`: mínima/máxima anteriores, excluindo candle atual. A ficha final tem essas duas linhas. Grid congela sua faixa e não deve ser usado como substituto do canal móvel. |
| 064 — Cruzamento de médias | `SMA_CROSS@1` publica as duas SMAs e sinais de cruzamento | Padrão 9/21, correspondente a esta ficha. **Aqui o relatório descreve duas médias**; não confundir com a estratégia de preço contra uma média da outra referência de 23 estratégias. |
| 087 — ROC | `MOMENTUM@1` publica `roc` | Usar `roc_period=10`; o padrão é 5. Fórmula percentual compatível. Os filtros de EMA/volume da estratégia são adicionais ao indicador. |
| 089 — RSI | `RSI_REVERSION@1` e diversos componentes publicam `rsi` | Período 14, Wilder; perda zero com ganho positivo produz 100, série constante produz 50. |
| 102 — SMA | `MovingAverage` simples; Swing e Bollinger publicam média 20 | Média aritmética dos 20 fechamentos; não há valor antes de completar a janela. |

O acesso ainda depende de escolher uma estratégia que publique o valor desejado. Os cálculos internos executados por `TutorialStrategy` não são todos serializados: apenas os campos selecionados em `Evaluation.values` viram pontos da série.

## 6. Divergências dos cálculos existentes

### 6.1. EMA: semente por SMA em vez do primeiro fechamento

**Ficha 043**, com efeito também sobre **067 — MACD** e outras estratégias que usam EMA.

A referência inicializa EMA no primeiro valor válido, com `alpha=2/(p+1)`. `MovingAverage(..., exponential=True)` do CandleLab espera a janela e usa a SMA como semente, mantendo a mesma atualização exponencial depois disso.

Exemplo com período 3 e fechamentos 10, 20 e 30:

```text
Referência: 10; 15; 22,5
CandleLab: null; null; 20
```

Nos dados reais da ficha, a EMA20 da referência começa no índice 0; a do CandleLab começa no índice 19. O efeito tende a diminuir com histórico, mas a inicialização permanece diferente e pode alterar valores e cruzamentos no começo do dataset. Isso é uma política de inicialização distinta, não prova de erro na fórmula recursiva.

### 6.2. ATR e ADX: primeira barra descartada e aquecimento deslocado

**Fichas 007 e 016**, afetando também a parte disponível da **127**.

A referência define TR inicial como `H−L` e inicia DM da primeira barra com zero. `Volatility.update` do CandleLab guarda o primeiro candle e retorna sem alimentar os suavizadores. Com período 14:

| Série | Primeiro índice válido na referência | Primeiro índice válido no CandleLab |
|---|---:|---:|
| ATR14 | 13 | 14 |
| ADX14 | 26 | 27 |

O primeiro ATR14 da referência usa barras 0–13; o primeiro do CandleLab usa 1–14. Portanto, não basta deslocar visualmente a linha: as sementes também mudam. A classe do CandleLab usa um único período para TR/DM e ADX, enquanto uma implementação geral de DMI pode expor períodos separados. Para a configuração 14/14 da ficha, a divergência confirmada é a inicialização.

O tratamento de uma faixa totalmente plana também precisa de contrato explícito: o CandleLab usa DX zero quando a soma dos movimentos suavizados é zero; divisões indefinidas do código documental podem resultar em ausência numérica. Esse caso deve ser coberto ao buscar paridade integral.

### 6.3. MACD: duas linhas existentes, histograma ausente

**Ficha 067**.

`MACD` calcula EMA12−EMA26 e sinal EMA9, mas herda as sementes por SMA. Nos dados verificados, a linha MACD do CandleLab aparece no índice 25 e o sinal no 33; a referência com EMA inicializada no primeiro valor tem ambas desde o índice 0.

`components.macd_signal` publica somente `macd` e `macd_signal`. Não há campo de histograma `macd−signal`. `Chart.tsx` agrupa as duas linhas em um painel, mas não calcula nem desenha automaticamente o histograma ausente.

A saída antecipada de uma estratégia baseada em MACD é um assunto separado: não muda os valores matemáticos das linhas. Esta auditoria não conta uma regra de venda como indicador adicional.

### 6.4. VWAP: mesma ponderação, âncoras diferentes

**Fichas 080 e 122**.

O CandleLab calcula `sum(HLC3×V)/sum(V)` com **reinício diário UTC**, publicado pelo Scalping. A ficha 080 acumula desde a barra 0 das 4.000 observações. A ficha 122 reinicia a cada **72 barras**, a partir da âncora declarada. O VWAP diário não reproduz nenhuma dessas duas convenções em todo o histórico.

Reprodução no índice 24 da janela real, cuja barra inicial está às 00:00 UTC:

```text
CandleLab, já reiniciado no segundo dia: 63659,89000000
Ficha 080, cumulativo desde a barra 0:  62962,59884380805
Ficha 122, ainda no bloco de 72 barras: 62962,59884380805
```

Não há parâmetro atual que transforme esse reinício diário em âncora fixa ou blocos de 72 barras. O cálculo dentro de um mesmo bloco pode coincidir; a série completa não coincide. Executar Scalping para obter VWAP também exige seus quotes/fluxo auxiliares, embora esses dados não sejam necessários à fórmula do indicador isolado.

## 7. Suportes parciais e diferenças de apresentação

### 7.1. Ribbon de médias — ficha 065

As quatro SMAs 5/10/20/40 podem ser calculadas com a primitiva existente e organizadas em composições, mas não há executor publicado da ribbon com as quatro séries e configuração própria. Isso é suporte componível, não uma ribbon pronta. O validador também proíbe IDs repetidos no mesmo grupo direto; eventuais composições exigem respeitar o modelo de grupos/snapshots e não apenas inserir duas vezes o mesmo ID.

### 7.2. SMMA — ficha 105

`Wilder(20)` já implementa a recorrência e a semente SMA20 necessárias. Ao alimentar essa classe diretamente com fechamentos, a série coincide numericamente com a SMMA20 do anexo. Porém, no fluxo do produto, Wilder é usado em RSI/ATR/ADX, e não há estratégia/componente que publique SMMA20 de fechamento como indicador selecionável. A lacuna é de integração e exposição, não de criação da primitiva matemática.

### 7.3. Volatility Stop — ficha 118

`atr_exit` oferece trailing de posição comprada, com candidato `close−multiplicador×ATR`, monotonicidade e reinicialização associada aos fills. A ficha usa ATR20×2, extremos de fechamento desde a mudança de regime e estado que alterna entre suporte e resistência. O CandleLab não mantém essa série bidirecional independente da carteira. Compartilhar ATR e uma linha móvel não reproduz o indicador completo.

### 7.4. Volume — ficha 119

Há volume-base verdadeiro no modelo de candle e na resposta HTTP. Entretanto:

- `Chart.tsx` usa OHLC dos candles para a série de preço e **não cria automaticamente histograma de `candles[].base_volume`**.
- Os histogramas existentes são criados a partir de chaves de indicadores que contêm `volume`, como `volume_mean`, com cor uniforme. Não correspondem ao volume bruto colorido por `C−O` e à linha SMA20 do volume da ficha.
- `volume_mean` usa os **20 candles anteriores**, excluindo o atual. A SMA20 da ficha inclui o candle atual: primeiro valor no índice 19, contra índice 20 na média anterior do filtro.

Portanto, o dado bruto está disponível e há média usada em filtros, mas o indicador visual completo Volume ainda é parcial. Não se deve interpretar a existência de `HistogramSeries` como prova de implementação de todos os histogramas de volume ou de MACD.

### 7.5. DMI — ficha 127

`Volatility` calcula médias de +DM e −DM e obtém DX pela razão em que o denominador comum de TR cancela. Isso permite calcular ADX sem expor `+DI=100×RMA(+DM)/ATR` e `−DI=100×RMA(−DM)/ATR`.

A API não retorna as duas linhas DI nem seus cruzamentos como indicador DMI completo; retorna ATR/ADX nos componentes que os publicam. O nome dos atributos internos `plus` e `minus` não significa que sejam +DI/−DI já normalizados.

## 8. Ausências que podem ser confundidas com recursos existentes

- **001 — Volume de 24h:** guardar `quote_volume` não calcula a soma móvel em USDT de 24 barras. Não é a média de volume dos filtros.
- **021 — Barras de Bollinger:** esta ficha é a visualização de OHLC com corpo e pavio de largura visual igual, não Bandas de Bollinger. Candles normais de `CandlestickSeries` não implementam essa apresentação específica.
- **033 — Correlação:** o z-score da razão BTC/ETH de Pairs Trading não é Pearson de retornos alinhados em 30 observações.
- **034, 116 e 120 — CVD, Up/Down e Delta:** importar campos taker Binance ou receber `flow` auxiliar não reconstrói a classificação de direção das intrabarras de 1m, os dojis, o percurso intrahora e as âncoras definidos na revisão do pacote.
- **061 — Momentum:** `MOMENTUM@1` calcula ROC percentual; a ficha pede diferença absoluta `C−C[t−10]`. O nome da estratégia não prova presença desse indicador.
- **068 — VWMA:** média de fechamento×volume em janela móvel não é o VWAP diário já calculado pelo sistema.
- **076 — Performance:** `return_pct` do resumo é retorno da carteira simulada, não a série `100×(C/C inicial−1)` do ativo.
- **092 — Relative volume at time:** exige comparação da mesma hora em dias anteriores, não volume contra média dos últimos candles.
- **098 — Divergência RSI:** já calcular RSI não implementa identificação e confirmação de pivôs nem comparação dos extremos.
- **108 — Technical Ratings:** combinações `all`/`any` de sinais não equivalem à média de 15 votos dos componentes MAs. HMA, VWMA e Ichimoku também não estão implementados no domínio atual.
- **110 — Trading sessions:** sessões do CandleLab são configurações de backtest; a ficha trata de faixas horárias desenhadas sobre o gráfico.
- **114 — Ulcer Index:** drawdown máximo da carteira não é raiz da média dos recuos quadráticos do preço em janela 14.
- **117 — Visible average price:** comandos de zoom não recalculam média da área visível; a edição da ficha usa uma janela gráfica fixa retrospectiva.

## 9. Dados externos e visualizações ainda ausentes

| Grupo | Fichas | O que falta na integração atual |
|---|---|---|
| Amplitude entre ativos | 003, 004, 035 | Universo BTC/ETH/BNB/SOL/XRP alinhado, contagem de altas/baixas e agregação financeira. O ranking auxiliar não calcula esses indicadores. |
| Segunda série sincronizada | 033 | Retornos BTC/ETH alinhados e Pearson móvel. Importar um dataset ETH separado não faz essa análise automaticamente. |
| Intrabarras | 013, 034, 116, 120 | Ligação entre 1h e 1m, classificação, agregação, OHLC do delta e/ou perfil aproximado. O sistema aceita intervalos separadamente, sem esse pipeline. |
| Astronomia | 063 | Efemérides nas datas UTC e eventos de fase lunar; não inferíveis do preço. |
| Derivativos | 074 | Fonte, contrato, timestamps e unidade de OI de futuros. O catálogo de instrumentos atual é Spot; não existe Open Interest Spot inferível dos candles. |
| Analistas | 083 | Consenso verificado com horizonte/data de publicação. A própria referência não obteve a série; não cabe substituir por alvo técnico fictício. |
| Histórico e agregação calendário | 006, 078, 093, 095, 097, 101, 109, 110 | Dias/blocos UTC, meses completos, faixas horárias e/ou estatísticas próprias. Reiniciar VWAP diariamente não implementa essas construções. |
| Geometria e retrospectividade | 011–015, 057, 066, 077, 117, 125, 126 | Âncoras confirmadas, linhas/caixas, controle de disponibilidade, deslocamentos ou cálculo da janela visível. Extremos móveis de Swing não são esses objetos. |

Os dados externos necessários a várias fichas estão preservados no pacote documental, mas não foram incorporados ao contrato atual de importação auxiliar do produto. Esse contrato atende campos específicos das estratégias, não qualquer série arbitrária de indicadores.

## 10. Situação da API e do frontend

No modo conectado, a API avalia estratégias, serializa `Evaluation.values` e publica as séries da run. O frontend identifica as chaves recebidas, desenha linhas e cria painéis separados para alguns nomes conhecidos. Isso já atende, por exemplo, RSI, ROC, ADX e as duas linhas de MACD; não existe cálculo genérico de indicadores no navegador.

Limitações relevantes:

- Não há seletor independente “adicionar indicador” com os 127 itens e parâmetros próprios, sem criar um processamento de estratégia.
- Bollinger é desenhado como linhas; não há necessariamente o mesmo preenchimento, cores e recursos gráficos do exemplo de referência.
- Painéis e histogramas são escolhidos por regras de nomes. Novos indicadores precisam ter unidades, escala e agrupamento verificados; não basta devolver números.
- Séries ausentes não são calculadas pelo gráfico, inclusive histograma MACD, +DI/−DI e volume bruto com sua média.
- Pivôs confirmados, nuvens, ribbons, deslocamentos, objetos geométricos e calendários precisam de apresentação específica.
- O modo `VITE_DEMO_MODE=true` usa séries ilustrativas do MSW; não certifica os cálculos financeiros da API nem a cobertura dos 127 indicadores.

O trabalho de ampliar cobertura deve separar três camadas: **cálculo**, **publicação/contrato** e **visualização**. Uma camada pronta não comprova as outras duas.

## 11. Validação realizada e limites

### 11.1. Comparação com os anexos reais

Foram executadas **dez verificações direcionadas**, todas aprovadas, usando um arquivo temporário em `/tmp`, as classes/funções reais da API e os JSONs completos da referência. Não foram recalculados os 127 indicadores por outro motor para presumir sua integração.

| Verificação | Resultado |
|---|---|
| Importação das janelas | 4.000 candles de cálculo e 240 candles recentes aceitos pelo parser; catálogo atual com 34 estratégias/componentes |
| SMA20 e Bollinger20/2 | SMA com maior diferença absoluta de aproximadamente `1,46×10⁻¹¹` USDT; bandas com diferença abaixo de `8,76×10⁻⁸` USDT |
| RSI14 Wilder | Maior diferença absoluta de aproximadamente `5,97×10⁻¹³` ponto |
| SMA9/21 | Duas linhas compatíveis e **211 eventos** de cruzamento coincidentes com os eventos do anexo |
| Donchian20 anterior | Máximas e mínimas coincidentes, diferença numérica zero na comparação |
| ROC10 | Maior diferença absoluta de aproximadamente `2,58×10⁻¹⁴` ponto percentual |
| EMA/MACD | Inicialização diferente e ausência do campo de histograma confirmadas |
| ATR/ADX | Primeiros índices válidos 14/27 contra 13/26 na referência |
| Âncoras VWAP | Diferença após o primeiro reinício diário confirmada nos dados reais |
| Primitiva SMMA e média de volume | Wilder20 sobre fechamentos compatível com SMMA; defasagem da média anterior de volume confirmada |

As comparações numéricas compatíveis usaram tolerância absoluta de `10⁻⁷`, comparando ausência numérica e valores na mesma posição. Decimal50 no produto e float64/Pandas no pacote explicam diferenças pequenas de precisão; não se alegou igualdade byte a byte.

### 11.2. Verificação da apresentação atual

Foram executados os **sete testes existentes de `src/test/chart.test.tsx`**, todos aprovados. Eles cobrem painéis RSI, limiares, valores ausentes, zoom, marcadores e isolamento de fills ETH. A configuração temporária equivalente à do projeto colocou o cache em `/tmp`, sem alterar o repositório vizinho.

Esses testes usam mocks da biblioteca gráfica; não comprovam equivalência visual dos 127 exemplos ou integração de navegador e API reais. No total desta rodada, **17 verificações passaram**: dez direcionadas e sete do gráfico.

Não houve acesso a exchanges, serviços de produção ou envio de ordens. Os gráficos PNG não foram usados como prova numérica; foram utilizados os dados e as regras dos anexos. A conclusão de ausência resulta da inspeção do domínio, registro, publicações de valores e frontend, não apenas de busca por nomes.

## 12. Próximos passos recomendados

1. Criar um contrato próprio de indicadores, separado de ordens e estratégia, com identificação, parâmetros, fonte, unidade, âncora, aquecimento e séries de saída.
2. Reaproveitar os seis núcleos compatíveis e publicar explicitamente SMMA, DI e volume bruto/SMA, que têm parte substancial da infraestrutura disponível.
3. Tornar explícitas e versionáveis as políticas de semente EMA, TR/DM inicial e âncora VWAP; acrescentar histograma MACD sem mudar silenciosamente resultados antigos.
4. Acrescentar derivados simples, como %B, largura Bollinger, Momentum absoluto, VWMA, WMA e Performance, com testes contra os anexos específicos.
5. Implementar famílias recursivas, compostas e de pivôs com controle temporal; integrar depois pipelines multiativos/intrabarras e fontes externas.
6. Validar a visualização de cada família, incluindo escala, painel, cores, deslocamentos e confirmação. Preservar a classificação de adaptação/retrospectividade da referência e não transformar indicadores em promessas de lucro.
