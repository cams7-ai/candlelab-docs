# Metodologia, dados e cálculos separados

## Escopo da conversão

As 127 fichas seguem o PDF original de 134 páginas: ficha i corresponde à página i+4. Definições, exemplos aritméticos e cuidados foram preservados. As figuras novas usam dados reais sempre que os dados necessários estão disponíveis. Os gráficos antigos, simulados, foram extraídos e preservados separadamente.

Este é um relatório de indicadores, não um novo conjunto de 127 estratégias. Sem regras de entrada, saída, dimensionamento e risco, não existe resultado financeiro atribuível ao indicador isolado. Por isso, não foram procurados “lucros” de ATR, fases lunares ou volume, nem aplicadas taxas a séries que não representam operações.

## Dados e períodos

| Conjunto | Uso |
|---|---|
| BTCUSDT Spot 1h, 81.149 candles de 2017-08-17 a 2026-11-24 | Origem preservada e sazonalidade |
| Últimos 4.000 candles contínuos de BTCUSDT 1h, desde 2026-06-11 | Janela efetiva dos cálculos dos indicadores |
| Últimos 240 candles, 2026-11-14 16:00 a 2026-11-24 15:59:59.999 UTC | Janela gráfica comum |
| Últimos 60 candles | Visualização de barras largas na ficha 021 |
| ETHUSDT Spot 1h, alinhado às mesmas 4.000 horas | Correlação de retornos BTC/ETH |
| BTCUSDT Spot 1m, 16.800 candles | Delta, CVD, Up/Down Volume e aproximação de perfil |

Os 111 ZIPs mensais do histórico BTC foram conferidos pelos SHA-256 publicados pela Binance. Os arquivos complementares mensais ETH e diários BTC 1m também foram conferidos. As respostas da API do mês/dia mais recente foram preservadas em JSON; não possuem um CHECKSUM publicado equivalente. O manifesto local permite conferir os bytes da edição entregue.

Timestamps do arquivo público Spot de 2025 em diante são originalmente em microssegundos. Os JSONs de klines deste pacote usam milissegundos, com os campos de preço/volume preservados como strings. Não foram fabricados candles para preencher lacunas. A janela recente de 4.000 horas não tem lacunas. O restante do histórico mantém as lacunas declaradas na origem.

## Organização dos arquivos numéricos

| Arquivo | Conteúdo |
|---|---|
| `data/BTCUSDT-1h-historico-klines.json.gz` | Histórico completo preservado, array Binance de 12 campos |
| `data/BTCUSDT-1h-calculo.json.gz` | As 4.000 barras efetivamente usadas nos cálculos |
| `data/BTCUSDT-1h-janela-recente-klines.json` | As 240 barras comuns, importáveis no CandleLab |
| `data/ETHUSDT-1h-comparacao.json.gz` | Segunda série real usada na correlação |
| `data/BTCUSDT-1m-intrabarras.json.gz` | Intrabarras reais com os 12 campos originais |
| `data/NNN-…-exemplo.json` | Valores exatos desenhados, parâmetros, eventos e vínculos |
| `calculos/NNN-…-parametros.json` | Configuração utilizada e parâmetros específicos |
| `calculos/NNN-…-completo.json.gz` | Todas as séries nas 4.000 barras, eventos e detalhes, incluindo âncoras e classificações |
| `calculos/NNN-…-series.csv.gz` | Séries completas em formato de tabela |
| `calculos/intermediarios_completos.json.gz` e `.csv.gz` | Séries intermediárias da base, como TR, ATR, ganhos/perdas, médias e força de volume |
| `calculos/intrabarras_classificadas.csv.gz` | Classificação de cada minuto para Up/Down e Delta, com as duas regras de doji distintas |
| `calculos/catalogo_indicadores.json` | Relação dos 127 itens, status e arquivos |

Índices começam em zero. Nos anexos completos, o índice corresponde a `BTCUSDT-1h-calculo.json.gz`. No exemplo, `global_indices_in_calculation` informa o vínculo com esse índice. `klines_local_start_index` informa onde começa a janela particular no JSON comum de 240 candles. Ausência no aquecimento é `null`, não zero. JSONs são gerados com `allow_nan=False`; não há `NaN`/`Infinity` inválidos.

Os nomes `buy`, `sell`, `delta` e `cvd` na base intermediária identificam cálculos auxiliares a partir do campo Binance *taker buy base asset volume*: `buy=campo9`, `sell=V−buy`, `delta=buy−sell` e `cvd=soma desde a primeira barra`. Esses auxiliares não são os valores finais do CVD por direção de intrabarras das fichas 034/120. Para reproduzir o gráfico, use as séries do anexo específico da ficha.

## Fórmulas e inicialização comuns

O código integral de cada cálculo está em `scripts/calculos_base.py` e nos ajustes de `scripts/gerar_pacote.py`. A configuração aplicada aparece também em cada ficha, evitando parâmetros escondidos.

- SMA: média simples da janela completa; valores anteriores ao aquecimento são ausentes.
- EMA: α=2/(p+1), semente no primeiro valor válido, atualização recursiva sem ajuste retrospectivo de pesos (`adjust=False`).
- Wilder/RMA: semente pela primeira SMA de p valores válidos; atualização `((p−1)×valor_anterior+x)/p`.
- True Range: máximo entre H−L, |H−C anterior| e |L−C anterior|. Na primeira barra do conjunto, TR=H−L.
- ATR: RMA de True Range; o período consta na ficha.
- RSI: 100−100/(1+RMA(ganhos)/RMA(perdas)); perda zero com ganho positivo gera 100; ambos zero geram 50.
- Desvio-padrão de preços: populacional, `ddof=0`, salvo indicação contrária. Sazonalidade usa desvio amostral, `ddof=1`.
- WMA: pesos temporais crescentes de 1 a p. HMA usa metade do período e raiz quadrada arredondadas para baixo.
- Cruzamento de alta: a>b agora e a≤b antes. Cruzamento de baixa: a<b agora e a≥b antes.
- Normalizações com denominador zero podem produzir ausência de valor; não são substituídas por sinais de negociação.

As médias cumulativas, ADL, OBV, PVT e VWAP dependem da âncora inicial declarada. Seu valor absoluto pode diferir de uma plataforma carregando mais barras. O aquecimento de 3.760 barras anteriores à janela comum reduz efeitos de inicialização; não comprova igualdade bit a bit.

## Ajustes desta edição histórica

**Volume de 24h:** usa a soma do quote asset volume em USDT (campo 7), em vez da aproximação por HLC3×volume usada no PDF.

**ADR, pivôs diários e TWAP:** são agregados por dia UTC real. ADR usa apenas cinco dias anteriores completos. Pivôs tradicionais usam o dia anterior fechado. A projeção do pivô do dia seguinte usa somente máxima/mínima/fechamento observados até a barra atual. TWAP reinicia à meia-noite UTC.

**Correlação:** Pearson de retornos percentuais de uma hora de BTC e ETH, janela de 30 observações, alinhamento por timestamp. Não é correlação entre níveis brutos.

**Klinger:** a força de volume é calculada pela fórmula documentada, com direção por H+L+C e acumulação de amplitude. As EMAs 34/55 e o sinal EMA13 usam essa força real. A implementação tem semente própria; não usa uma onda senoidal para criar sinais.

**Special K:** usa os mesmos 4.000 candles reais, com os períodos, suavizações e pesos listados na ficha. Não existe uma série artificial independente.

**Delta e CVD:** usam direção dos candles de 1m, não dados de negócios individuais. Doji é comparado ao fechamento anterior e, em igualdade, mantém a polaridade anterior; a semente da classificação é positiva. Delta tem abertura zero a cada hora; máximas e mínimas vêm do percurso acumulado dentro da hora. CVD reinicia diariamente às 00:00 UTC. São preservados os OHLC calculados, além do fechamento desenhado. Esse método estima pressão e não deve ser confundido com modo tick/agressor.

**Up/Down Volume:** também usa 1m, mas em doji com igualdade ao fechamento anterior considera alta, conforme a regra documentada desse indicador. As duas classificações de doji são mantidas separadas. A soma Up+Down é conferida contra o volume horário real.

**Technical Ratings:** escolhe o grupo suportado “MAs”, com 15 componentes: SMA/EMA de 10/20/30/50/100/200, HMA9, VWMA20 e Ichimoku9/26/52. Votos −1/0/+1 são preservados em `details.component_votes`. O grupo de 11 osciladores e a pontuação All não foram calculados. Não se atribui o nome All à média parcial.

**Sazonalidade:** usa retornos de meses UTC completos e sem horas ausentes. Agosto de 2017 parcial, o mês atual e meses com lacunas são excluídos. As amostras e as contagens por mês ficam no JSON; não foi inserido um padrão sazonal artificial.

## Adaptações e retrospectividade

Fibonacci, pitchfork e trendlines usam pivôs reais, com seleção independente identificada. Os níveis começam após a confirmação da última âncora. Não replicam necessariamente a seleção e os filtros automáticos do TradingView.

Auto Key Levels usa um perfil aproximado do dia UTC anterior, construído com preços típicos de candles reais de 1m em 24 faixas, expansão contígua da área de 70% a partir do POC. Isso ainda não é distribuição real dos negócios por preço nem equivalência ao algoritmo nativo.

Chop Zone mostra uma adaptação de inclinação de EMA34 normalizada por ATR14, com limiares ±0,10. Woodies mostra os componentes CCI, sem reproduzir todos os padrões. Stops brutos de Chande/Chandelier não representam uma ordem executada. SAR e Volatility Stop têm inicialização e estado próprios, descritos no código.

Pivôs e fractais têm preço do extremo e índice de confirmação separados. Divergências usam um detector independente de pivôs 5/5 e distância entre extremos de 5 a 60 barras; Knoxville acrescenta filtro RSI21 e Momentum20. Nenhum marcador antecipa conhecimento do extremo. Pode não haver sinal na janela recente.

Regressão em janela fixa, média da área visível, caixas diárias concluídas e Zigzag são visuais retrospectivos. A última perna do Zigzag pode mudar. As sessões horárias são recortes analíticos UTC, não calendário oficial de bolsas. Uma linha deslocada de Ichimoku/Alligator reposiciona um cálculo, não prevê um preço futuro.

## Complementos reais da revisão 2

As fichas 003, 004 e 035 agora usam o universo fixo BTCUSDT, ETHUSDT, BNBUSDT, SOLUSDT e XRPUSDT Spot, alinhado às mesmas 4.000 horas. É um estudo de amplitude desse conjunto, não de toda a Binance. A direção compara fechamento com o anterior de cada ativo. A primeira barra não possui comparação no conjunto e inicia as linhas cumulativas em zero.

Advance-decline line acumula contagem em alta menos contagem em baixa. A razão A/D divide essas contagens; se a contagem de baixas for zero, o valor é `null` por indefinição matemática, não substituído por uma razão arbitrária. CVI acumula volume financeiro USDT dos pares em alta menos o dos pares em baixa. Não soma volumes-base de moedas diferentes. As matrizes de preço e volume e as contagens foram preservadas em `calculos/amplitude-universo-5-pares.json`.

A ficha 063 usa efemérides geocêntricas calculadas por Astronomy Engine 2.1.19 nas datas UTC reais de abertura dos candles. Iluminação e ângulo da fase, além dos eventos de Lua nova, crescente, cheia e minguante, estão em `data/fases-lunares-efemerides.json`. Isso substitui o ciclo idealizado e não demonstra relação com preço ou lucro. A reprodução usa a biblioteca indicada em `requirements.txt`, sem depender de um calendário inventado.

A ficha 074 agora contém Open Interest real de BTCUSDT perpétuo USD-M, **como exemplo complementar de derivativos**. O painel superior continua mostrando BTCUSDT Spot somente como contexto. As métricas diárias e a API histórica de OI pertencem a futuros, nunca ao Spot. Para cada hora, usa-se a última observação realmente disponível dentro dela; o timestamp exato e o valor nocional USDT permanecem no JSON. Não há interpolação nem preenchimento para a frente. A quantidade mantém a unidade original do campo `sum_open_interest` da Binance.

As origens adicionais e seus SHA-256 estão em `fontes/origem_revisao.json`. Os ZIPs dos arquivos de origem, os JSONs dos três pares adicionais e o conjunto de métricas de futuros foram incluídos. Os auxiliares `adv`, `dec`, `av`, `dv` e `oi` na base intermediária passam a representar esses dados reais complementares.

Technical Ratings usa a opção **MAs**, uma das configurações documentadas do indicador, com 15 componentes efetivamente calculados. O nome da figura foi ajustado para refletir essa seleção; não é apresentado como a opção All de 26 componentes.

## Única fonte ainda indisponível

A ficha 083 (Price Target) depende de previsões de analistas — mínimo, média, máximo, data de publicação e horizonte. Nenhuma série verificada desse consenso foi obtida para o exemplo BTCUSDT. Essa ficha preserva a explicação e o gráfico original, mas não inventa alvos nem os substitui por Fibonacci ou por máximas de candles. O painel vazio foi substituído por um quadro informativo específico.

## Reprodução offline

Python 3.11+ e dependências em `requirements.txt`:

```bash
python3 -m pip install -r requirements.txt
python3 scripts/validar_pacote.py
python3 scripts/validar_revisao.py
python3 scripts/testar_calculos.py
python3 scripts/gerar_pacote.py
```

A geração não exige consultar APIs: todos os dados necessários estão no pacote. Ela regenera Markdown, gráficos, JSONs e CSVs. O manifesto e `SHA256SUMS` descrevem a edição entregue; gere novos hashes se alterar parâmetros e reproduzir outro estudo.

Os scripts de validação conferem estrutura, links, datas, OHLCV, SHA-256 das origens, cálculos selecionados, vínculo entre figuras e séries e tempos de confirmação. Os testes verificam invariância a barras futuras para cálculos causais. Isso não é certificação de equivalência com o TradingView.
