# Estado atual — CandleLab 0.4.0

**Manutenção de tabelas e séries — 10/12/2026:** os relatórios usam um núcleo comum para normalização, quebra de texto, medição e paginação de tabelas; gráficos e exportações usam a mesma leitura paginada de séries, preservando suas regras de validação e apresentação. A comparação de três PDFs antes/depois preservou texto e layout em 39 páginas, exceto pelo horário de emissão. Consulte a [revisão de manutenção](refatoracao_v0.4.0.md#tabelas-de-pdf-e-leitura-de-séries-compartilhadas--10122026).

**PDF com janela de tempo — 10/12/2026:** em **Detalhe da sessão → Comparar processamentos → Exportar PDF**, os gráficos de candles, indicadores e patrimônio usam somente a janela ativa no instante do clique, por abertura de candle e com limites inclusivos. As séries são carregadas e validadas integralmente antes do recorte; aquecimento, resumo financeiro e histórico de eventos são preservados. Sem janela ativa, os gráficos abrangem o período completo. Uma janela sem candles da execução escolhida gera uma mensagem, em vez de um PDF de outro intervalo. A validação direcionada aprovou 91 testes, incluindo limites, seleção de um único candle, interseção com snapshot salvo, validação de dados fora da janela e classificação de vendas com compras anteriores ao recorte. Dois PDFs de amostra (análise Donchian com 240/4.000 candles e backtest com 41/180) foram renderizados e inspecionados. Veja os guias de [análises](../../candlelab-web/docs/pdf_indicadores_v0.4.0.md) e [backtests](../../candlelab-web/docs/pdf_backtests_v0.4.0.md).

**Fontes — atualização de 10/12/2026:** A interface de `OPEN_INTEREST@1` abre em **Carregar fonte → Buscar na Binance Futures**, com símbolo vinculado à sessão, intervalo das observações e início/fim em UTC editáveis dentro do período da sessão. A consulta oficial usa `https://fapi.binance.com/futures/data/openInterestHist`, com paginação automática e disponibilidade nos últimos 30 dias. **Enviar JSON** e a biblioteca persistente continuam disponíveis para históricos preservados. A demonstração usa o seletor **Fonte da consulta**, com a opção **Demonstração — reprodução histórica 074**; ambiente e rota antigos permanecem para testes e compatibilidade. `ANALYST_PRICE_TARGET@1` continua com importação JSON, fonte de demonstração de consenso e exemplo local; a Binance Futures não fornece consenso de analistas. Consulte o [guia de fontes](fontes_auxiliares_indicadores.md), o [guia de Open Interest](open_interest_v0.4.0.md) e a [validação direcionada](validacao_fontes_mockoon_v0.4.0.md). As seções históricas abaixo preservam suas datas e contagens.

**Unificação das estratégias:** os contratos históricos Directed Bollinger e Price Channel foram convertidos em aliases, com schemas, parâmetros e eventos preservados. Veja a [revisão de 09/12/2026](refatoracao_v0.4.0.md#estratégias-unificadas-e-compatibilidade). As contagens datadas de etapas anteriores abaixo permanecem históricas.

**Catálogo conferido em 09/12/2026:** 126 registros canônicos de cálculo, 16 aliases de compatibilidade fora do catálogo e 56 estratégias/componentes canônicos, com oito aliases de estratégias. Permanecem as 127 fichas e as 23 fichas de estratégias. Consulte a [entrega consolidada](entrega_consolidada_v0.4.0.md), o [mapa atualizado](cobertura_v0.4.0.json) e a [unificação dos indicadores](refatoracao_v0.4.0.md#indicadores-unificados-e-compatibilidade).

A última consolidação compartilha os núcleos matemáticos e mantém sementes, aquecimento, causalidade e arredondamento Decimal. Novas análises usam os IDs canônicos; nomes antigos continuam aceitos por aliases e proveniência reversível. Os números, IDs de lançamento e resultados de testes nas seções abaixo são registros das etapas anteriores, não o estado atual do catálogo.

# Expansão do CandleLab — histórico das etapas da 0.4.0

## Etapa anterior: correlação de retornos entre ativos

Atualizado em 26/11/2026. Implementado **`RETURN_CORRELATION@1`** para a ficha **033 — Correlation coefficient**: Pearson dos retornos percentuais de duas séries sincronizadas, com janela 30 e lag 1 por padrão, conforme o exemplo BTC/ETH do anexo. A web permite importar ou colar o snapshot dos fechamentos de comparação na análise independente. O backend exige os mesmos horários de abertura e fechamento, sem lacunas ou extras, antes de criar a tarefa.

**Contagem atual por ficha:** **121 indicadores com alguma implementação na API ou web, inclusive parcial**, e **seis sem implementação específica**: **003 Advance-decline line; 004 Advance-decline ratio; 035 Cumulative volume index; 063 Moon phases; 074 Open interest; 083 Price target**. O catálogo passa a **124 registros de cálculo**; permanecem **56 estratégias/componentes** e executores para as **23 fichas de estratégias**, com as diferenças já documentadas. A contagem não representa equivalência integral com o produto nativo.

O cálculo usa Decimal50, pares completos e somas de desvios centrados. Os defaults geram 30 nulos iniciais; variância zero gera `null`. A saída fica em painel próprio, unidade `correlation`, limites [-1,1], disponível no fechamento e sem gerar ordens. Snapshot explícito, sem aquisição automática ou preenchimento de lacunas. O símbolo é declarativo; não autentica a procedência dos valores. Correlação de preços brutos, seleção automática de outro dataset e regras de trading baseadas nela continuam fora desta etapa.

Preparação de parâmetros extraída para `IndicatorGraph.prepare()` e reutilizada pela análise, evitando reler o JSON por candle. A API registra `OHLCV_AND_EXPLICIT_COMPARISON_CLOSE@1` somente nas análises que usam a comparação; mantém a política anterior nas demais. Arquivos até 8 MiB, até 100.000 observações por snapshot e limite combinado de 8 MiB da análise serializada. Interface bloqueia envio durante importação e descarta respostas pendentes ao trocar de modo. Detalhe/PDF resumem a contagem; JSON exportado preserva o snapshot integral e CSV preserva as séries decimais.

Validação: **1.534 testes da suíte geral da API**, mais **um teste adicional do limite combinado**, e **12 integrações MongoDB/Redis** aprovados. Após registrar a política de dados, **295 testes de análise/comparação** repetidos e aprovados. **290 testes do frontend aprovados**, dois HTTP opt-in ignorados; TypeScript, Ruff, Prettier e builds conectado/demo aprovados. Referência independente de 1.230 pares de candles, com **1.200 valores válidos confrontados com o anexo 033** a 10⁻¹⁰ e reextração byte a byte idêntica. Último Pearson: **0.95589078666941280252299679073042138774665580943801**, contra **0.9558907866694142** no anexo.

Compatibilidade estrita: **123 contratos anteriores de indicador, 62 contratos de estratégia e 30.750 pontos históricos idênticos** à base. Chrome com API/worker reais validou importação, valores, painel, SMA de controle, visualizações existentes e desktop/celular sem overflow. Exportações CSV/JSON percorreram 14 páginas reais, mantendo os valores e o snapshot. Capturas inspecionadas; processos próprios e banco exclusivo removidos. Versão **0.4.0**, sem dependências novas ou migração.

Além das seis fichas sem implementação específica, permanecem as equivalências parciais e limitações documentadas nas etapas anteriores, incluindo outros períodos para caixas UTC, desenhos retrospectivos, fontes externas/derivativos, vínculo intrabar, composição de ordens/proteções, políticas financeiras uniformes, sessões trimestrais, ampliação de Ratings, apresentações sazonais e desenhos especializados no PDF.

- [Uso, formato, matemática, limites e evidências](../../candlelab-web/docs/correlacao_retornos_v0.4.0.md).
- [Contrato, sincronização e validação da API](../../candlelab-api/docs/correlacao_retornos_v0.4.0.md).

## Etapa anterior: caixas diárias UTC

Atualizado em 25/11/2026. A ficha **066 — Multi-time period charts** passa a ter o modo **Caixas diárias UTC** na web: retângulos retrospectivos dos extremos H–L dos candles carregados, contorno tracejado para cobertura parcial e resumo do OHLC do último dia. O controle começa desligado. A implementação cobre o exemplo diário UTC; outros períodos, calendários de sessão, Heikin Ashi e exportação desse desenho para PDF continuam pendentes.

**Contagem atual por ficha:** **120 indicadores com alguma implementação na API ou web, inclusive parcial**, e **sete sem implementação específica**: **003, 004, 033, 035, 063, 074 e 083**. As 23 estratégias têm executores, com diferenças documentadas. O catálogo da API permanece em **123 registros de cálculo** e **56 estratégias/componentes**; a visualização diária não foi registrada como cálculo de execução. A contagem não representa equivalência integral com o produto nativo.

Agregação decimal exata em módulo reutilizável, primitiva gráfica sob demanda, busca binária dos dias visíveis e resumo separado da renderização. Bordas calculadas a partir dos centros inteiros e do espaçamento da biblioteca instalada, com suporte a DPR. Alternância preserva canvas/janela e convive com média visível, Barras de Bollinger e marcadores. O desenho usa a escala corrente, sujeito a recorte; não muda autoscale, séries ou timestamps. Dias parciais são definidos pela cobertura do dataset, independentemente do relógio. Extremos finais de um dia completo são retrospectivos e não integram decisões de trading.

Versão mantida em **0.4.0**, sem dependências novas, migração ou alteração do runtime da API, endpoints, snapshots, sinais, ordens e regras financeiras. CSV/JSON e PDF do processamento conservam seus contratos atuais.

Validação: **286 testes do frontend aprovados**, dois HTTP opt-in ignorados; os **26 testes dos módulos afetados** repetidos após corrigir as coordenadas; TypeScript, Prettier, Ruff do extrator e builds conectado/demo aprovados. Referência independente de 1.200 candles: **51 dias, 49 completos e dois parciais**, com 50 dias conferidos no anexo 066, hashes e reextração idêntica. A média visível manteve resultados idênticos em **1.232 janelas**. Os 85 arquivos Python de produção da API permaneceram idênticos; pytest completo não foi reexecutado nesta etapa.

Chrome com API/worker reais validou resumo diário, contornos com largura positiva, zoom/arraste, alternância, candles normais/pavios largos, desktop/celular sem overflow e snapshots idênticos. CSV/JSON percorreram 12 páginas reais sem incorporar as caixas. Backtest com 40 compras e 40 vendas simuladas preservou sinais/execuções. Capturas inspecionadas; processos próprios e banco exclusivo removidos.

Além das sete fichas sem implementação específica, permanecem equivalências parciais, desenho retrospectivo do Zigzag, fontes externas/multiativos/derivativos, vínculo intrabar entre datasets/execução, composição de ordens/proteções, políticas financeiras uniformes, sessões trimestrais, ampliação de Ratings, apresentações sazonais e desenhos especializados no PDF.

- [Uso, arquitetura, limites e evidências](../../candlelab-web/docs/caixas_diarias_v0.4.0.md).
- [Registro e limites do contrato da API](../../candlelab-api/docs/caixas_diarias_v0.4.0.md).

## Etapa anterior: Barras de Bollinger com pavios largos

Atualizado em 25/11/2026. A ficha **021 — Barras de Bollinger** foi implementada como modo visual na web, com corpo e pavios da mesma largura e cores distintas, sobre os mesmos dados OHLC. O controle **Barras de Bollinger** começa desligado; **Últimos 60** reproduz a janela do anexo. Não calcula bandas estatísticas nem transforma preços.

O renderer fica em módulo separado e usa a API pública de série customizada da biblioteca instalada. Aplica largura comum de 0,62×espaçamento, com ajuste por DPR e agregação visual; dojis têm altura mínima de um pixel. Reutiliza os mesmos OHLC da série nativa, que continua como origem de escala, preço, marcadores e média visível. A customizada é criada sob demanda e fica abaixo das linhas dos indicadores. Alternar o modo preserva canvas/janela e restaura os candles normais ao desativar.

**Contagem por ficha:** **119 indicadores com alguma implementação na API ou web, incluindo parcial**, e **oito sem implementação específica**: 003 Advance-decline line; 004 Advance-decline ratio; 033 Correlation coefficient; 035 Cumulative volume index; 063 Moon phases; 066 Multi-time period charts; 074 Open interest; 083 Price target. As 23 estratégias têm executores, com diferenças documentadas. O catálogo da API continua com **123 registros de cálculo** e **56 estratégias/componentes**, pois a ficha 021 é apresentação dos OHLC existentes.

Versão mantida em **0.4.0**, sem dependência nova, migração ou mudança do runtime da API, snapshots, parâmetros e regras financeiras. CSV/JSON conservam os dados anteriores e o PDF usa seu desenho OHLC padrão; exportar o estilo especial do viewport para PDF continua pendente.

Validação: **276 testes do frontend aprovados**, dois testes HTTP opt-in ignorados, TypeScript, Prettier e builds conectado/demo aprovados. Testes verificam largura idêntica de corpo/pavio em DPR 1/1,5/2, OHLC, cores, doji, recorte, escala, descarte, agregação visual e alternância sem recriar gráfico/marcadores. A referência congela as 60 barras do anexo com hashes e reutiliza a matriz de 1.200 candles da ficha 117, sem duplicá-la; reextração byte a byte conferida.

Chrome com backend/worker reais comparou estilos largo/normal em desktop/celular, média visível, amostra de 60 barras, zoom/arraste e snapshot de análise inalterado. CSV/JSON percorreram 12 páginas reais, seis por formato. Um backtest executado na aplicação com 40 compras e 40 vendas simuladas preservou sinais, execuções e snapshot ao trocar o estilo. Capturas finais inspecionadas; processos próprios e banco exclusivo do ensaio removidos. A suíte completa da API/integrações pytest não foi reexecutada nesta etapa; seu runtime permaneceu idêntico.

Continuam equivalências parciais, desenho retrospectivo do Zigzag, apresentações especializadas no PDF, fontes externas/multiativos/derivativos, vínculo intrabar entre datasets/execução, composição de ordens/proteções, políticas financeiras uniformes, sessões trimestrais, ampliação de Ratings e apresentações sazonais adicionais. Registros/versões do catálogo não representam fichas únicas nem equivalência integral com o produto nativo.

- [Uso, renderização, compatibilidade e evidências](../../candlelab-web/docs/barras_bollinger_v0.4.0.md).
- [Registro e limites do contrato da API](../../candlelab-api/docs/barras_bollinger_v0.4.0.md).


## Etapa anterior: média dos fechamentos visíveis

Atualizado em 25/11/2026. A ficha **117 — Visible average price** foi implementada como visualização retrospectiva na web. O controle **Média visível** desenha a média dos fechamentos dos candles cujos centros estão no viewport, recalculando com zoom, arraste, ajuste da janela e redimensionamento. O resumo informa contagem, média e aberturas UTC; **Últimos 240** reproduz a janela do anexo. A opção começa desligada e mantém os dados do processamento separados da visualização.

A soma usa prefixos decimais exatos com BigInt; somente a média visual é arredondada a 12 casas, metade para par. Preparação sob demanda O(N) por fonte, consulta O(1). A matemática fica em módulo separado do ciclo do gráfico; linha e assinatura são removidas no descarte, com proteção contra callbacks antigos. Preços/timestamps inválidos deixam o cálculo indisponível, e os candles originais não são modificados.

**Contagem por ficha:** **118 indicadores com alguma implementação na API ou web, inclusive parcial**, e **nove sem implementação específica**: 003 Advance-decline line; 004 Advance-decline ratio; 021 Barras de Bollinger; 033 Correlation coefficient; 035 Cumulative volume index; 063 Moon phases; 066 Multi-time period charts; 074 Open interest; 083 Price target. As 23 estratégias têm executores, com diferenças documentadas. O catálogo da API permanece em **123 registros de cálculo** e **56 estratégias/componentes**, pois a média dependente do viewport não foi registrada como cálculo de execução.

Versão mantida em **0.4.0**, sem dependências novas, migração ou alterações do runtime da API, regras financeiras, endpoints e snapshots. A média da janela não integra sinais, ordens ou CSV/JSON/PDF do processamento; não constitui uma série causal disponível no primeiro candle da janela. Fonte implementada: close, conforme o exemplo do anexo.

Validação: **268 testes do frontend aprovados**, dois testes HTTP opt-in ignorados, TypeScript, Prettier e builds conectado/demo aprovados. Fixture com 1.200 candles reais e a referência retrospectiva das últimas 240 barras, com hashes e reextração byte a byte. Média do anexo: 62469.48741666667; resultado visual arredondado: 62469.487416666667. Testes cobrem precisão decimal, metade para par, limites do viewport, fonte vazia/inválida, ausência de mutação, atualização e descarte do gráfico.

Chrome com backend/worker reais validou sete janelas, zoom, arraste, período completo, teclado, desktop/celular, linha/resumo e ausência de overflow. O snapshot permaneceu estritamente idêntico. CSV/JSON percorreram 12 páginas reais, seis por formato, conservando apenas a SMA2 de controle e seus metadados, sem a média do viewport. Capturas finais inspecionadas; processos próprios e banco exclusivo do ensaio removidos. A suíte completa da API/integrações pytest não foi reexecutada nesta etapa; seu código de runtime permaneceu idêntico e o fluxo foi conferido no navegador.

Continuam as equivalências parciais, desenho retrospectivo do Zigzag, fontes externas/multiativos/derivativos, desenhos especializados, vínculo intrabar entre datasets/execução, composição de ordens/proteções, políticas financeiras uniformes, sessões trimestrais, ampliação de Ratings e apresentações sazonais adicionais. Os registros do catálogo não equivalem a fichas únicas nem à cobertura integral do produto nativo.

- [Uso, precisão, arquitetura e validação](../../candlelab-web/docs/media_visivel_v0.4.0.md).
- [Registro e limites do contrato da API](../../candlelab-api/docs/media_visivel_v0.4.0.md).


## Etapa anterior: Zigzag publicado na confirmação

Atualizado em 25/11/2026. Implementado `ZIGZAG_CONFIRMED@1` para a ficha **126 — Zigzag**, com **cobertura parcial/online** das regras numéricas do anexo. O catálogo passa de **122 para 123 registros de cálculo**; permanecem **56 estratégias/componentes** e executores para as **23 fichas de estratégias**. As 122 entradas anteriores permanecem integralmente idênticas. Versão mantida em **0.4.0**, sem dependências novas, migração ou mudanças nas regras de trading.

Reutiliza o kernel de pivôs, janelas e âncoras existentes. No padrão, confirma extremos 3/3 e aceita reversões absolutas de pelo menos 2%, com limite inclusivo. No mesmo lado, substitui apenas por extremo estritamente mais forte; empate/mais fraco é ignorado. Se topo/fundo confirmam juntos, processa topo primeiro e preserva ambos os eventos aceitos. Mantém dois extremos e a janela limitada, sem guardar toda a sequência.

Publica extremo vigente, anterior, eventos de topo/fundo aceitos, lado e duas origens temporais. Os valores só aparecem na confirmação; mudanças futuras não reescrevem observações anteriores. O último extremo continua revisável por candidato mais forte: confirmação do pivô local não equivale à estabilização da última perna. Origem do pivô fica fora das escalas de preço. A integração cobre análise independente, schemas, seleção de saídas, snapshots, worker, persistência, gráficos e CSV/JSON.

**Limite visual:** o gráfico apresenta séries genéricas no tempo da confirmação; não reproduz a polilinha retrospectiva nos tempos originais, a última perna provisória nativa, marcadores especiais ou desenho editável. A ficha ganhou uma implementação numérica específica, mas a equivalência visual continua parcial. Não há ordens ou sinais financeiros automáticos.

Validação: **1.506 testes da API**, **doze integrações reais** e **254 testes do frontend** aprovados; dois testes HTTP opt-in ignorados. Ruff, TypeScript, Prettier e builds conectado/demo aprovados. Fixture independente de **1.200 candles reais**, sete séries, 97 eventos aceitos e 45 âncoras; as 44 anteriores à última conferem com o desenho final do anexo 126. Seleção online reconstruída dos eventos do anexo 077, com frações exatas, hashes das fontes e reextração byte a byte.

Testes cobrem desvio abaixo/igual/acima de 2%, substituição/empate, eventos simultâneos, preço constante, desvio zero, atraso, origens, precisão, causalidade, isolamento, parâmetros e snapshots. MongoDB real reabriu todos os sete campos, sem séries financeiras. Chrome conferiu os pontos e exports contra a referência, SMA2 de controle, recarga, zoom e desktop/celular. CSV/JSON percorreram **12 páginas reais** de indicadores, seis por formato. Capturas inspecionadas; processos próprios e banco exclusivo do ensaio removidos.

**Contagem por ficha:** 23 estratégias com executor específico, zero sem executor; **117 indicadores com alguma cobertura, incluindo parcial**, e **dez sem implementação específica**: 003 Advance-decline line; 004 Advance-decline ratio; 021 Barras de Bollinger; 033 Correlation coefficient; 035 Cumulative volume index; 063 Moon phases; 066 Multi-time period charts; 074 Open interest; 083 Price target; 117 Visible average price. Registros/versões não equivalem a fichas únicas nem a equivalência integral com o produto nativo.

Continuam o desenho retrospectivo do Zigzag e outras equivalências parciais, fontes externas/multiativos/derivativos, desenhos especializados, vínculo intrabar entre datasets/execução, composição de ordens/proteções, políticas financeiras uniformes, sessões trimestrais, ampliação de Ratings e apresentações sazonais adicionais.

- [Regras, disponibilidade, origens, limites e validação](../../candlelab-api/docs/zigzag_v0.4.0.md).
- [Interface, reprodução e evidências](../../candlelab-web/docs/zigzag_v0.4.0.md).


## Etapa anterior: Advance-decline ratio (bars)

Atualizado em 25/11/2026. Implementada a ficha **005 — Advance-decline ratio (bars)** como `ADVANCE_DECLINE_BARS@1`, integrada à análise independente, schemas, seleção de saídas, snapshots, worker, persistência, gráficos e CSV/JSON. O catálogo passa de **121 para 122 registros de cálculo**; permanecem **56 estratégias/componentes** e executores para as **23 fichas de estratégias**. As 121 entradas anteriores permanecem integralmente idênticas. Sem dependências novas, migração ou mudanças das regras de trading; versão mantida em **0.4.0**.

O cálculo usa janela completa de 20 candles por padrão, incluindo o atual. Alta se C>O, baixa se C<O. Dojis não votam, mas ocupam posições da janela. Publica razão altas/baixas e as duas contagens, em painéis separados por unidade. Antes da janela completa, todas as saídas são nulas; denominador zero mantém a razão nula e contagens válidas. Numerador zero com baixas presentes produz razão zero. A fila limitada e contadores inteiros garantem atualização O(1), com divisão Decimal50 e memória O(período).

Validação: **1.488 testes da API**, **onze integrações reais** e **253 testes do frontend** aprovados; dois testes HTTP opt-in ignorados. Ruff, TypeScript, Prettier e builds conectado/demo aprovados. Fixture independente de 1.200 candles reais preserva as razões do anexo 005, contagens por C/O e hashes; reextração byte a byte conferida. Testes cobrem dojis, janela/remoção, zeros, direção, independência de corpo/volume, parâmetros, precisão, causalidade, metadados e snapshots. MongoDB real reabriu todas as três séries, sem resultados financeiros.

Chrome conferiu razão e contagens, SMA2 de controle, recarga, zoom, desktop/celular e CSV/JSON completos contra todos os pontos da referência. Exportações percorreram **12 páginas reais** de indicadores, seis por formato (limite 200). Capturas finais inspecionadas; processos próprios e banco exclusivo do ensaio removidos.

**Contagem por ficha:** das 23 estratégias, **zero sem executor específico**; dos 127 indicadores, **116 com alguma implementação (inclusive parcial)** e **11 sem implementação específica**: 003 Advance-decline line; 004 Advance-decline ratio; 021 Barras de Bollinger; 033 Correlation coefficient; 035 Cumulative volume index; 063 Moon phases; 066 Multi-time period charts; 074 Open interest; 083 Price target; 117 Visible average price; 126 Zigzag. Os 122 registros incluem variantes/versões e não equivalem a 122 fichas únicas.

Continuam as equivalências parciais e diferenças financeiras documentadas, fontes externas/multiativos/derivativos, desenhos especializados, vínculo intrabar entre datasets/execução, composição de ordens/proteções, políticas financeiras uniformes, sessões trimestrais, ampliação de Ratings e apresentações sazonais adicionais. A razão por candles não implementa as fichas 003/004 de amplitude multiativos. A referência 1 é interpretativa; não foi acrescentada linha-guia automática ou regra de negociação por esse indicador.

- [Fórmula, aquecimento, fontes, limites e validação](../../candlelab-api/docs/razao_candles_v0.4.0.md).
- [Interface, reprodução e evidências](../../candlelab-web/docs/razao_candles_v0.4.0.md).


## Etapa anterior: tabela sazonal dos 12 meses UTC

Atualizado em 25/11/2026. Implementado `SEASONALITY_CALENDAR@1`, com média de retorno, desvio amostral e contagem para os 12 meses em **36 saídas e uma única seleção**. O catálogo passa de **120 para 121 registros de cálculo**; permanecem **56 estratégias/componentes** e executores para as **23 fichas de estratégias**. A versão continua **0.4.0**, sem dependências novas, migrações ou mudanças nas regras de negociação. As 120 entradas anteriores permanecem integralmente idênticas.

A interface apresenta uma tabela com as estatísticas da última observação persistida, independente do zoom. Preserva strings decimais originais, diferencia zero/nulo/saída não selecionada, quebra valores longos nas células e permite rolagem horizontal no celular. As séries deste registro ficam na tabela; candles e outros indicadores permanecem no gráfico. CSV/JSON preservam todos os pontos. O limite de seleção explícita foi ampliado de 32 para 36 saídas, com OpenAPI atualizado, mantendo oito seleções por análise.

Relógio mensal e acumuladores Welford foram compartilhados entre o registro anterior e o novo calendário. Meses completos e contíguos, fechamento causal, divisor n−1 e tratamento de meses parciais/bissextos foram preservados. **30.528 resultados** de janeiro/fevereiro/dezembro do registro mensal foram comparados antes/depois, com igualdade exata de valores e strings decimais. O estado de cálculo usa 12 acumuladores, sem guardar todo o histórico.

Validação: **1.474 testes da API**, **dez integrações reais** e **252 testes do frontend** aprovados; dois testes HTTP opt-in ignorados. Ruff, TypeScript, Prettier e builds conectado/demo aprovados. Fixture de 10.176 candles reais e 14 ocorrências mensais ganhou referências independentes dos 12 grupos. MongoDB reabriu o calendário e janeiro juntos (41 colunas), sem séries financeiras. Chrome conferiu a tabela contra os anexos, igualdade de janeiro em todos os pontos, recarga, zoom, desktop/celular e CSV/JSON completos, com 42 páginas reais de indicadores. Capturas finais inspecionadas; processos próprios e banco do ensaio removidos.

**Qualidade do histórico:** a auditoria de 81.149 linhas encontrou 29 lacunas e 57 fechamentos inválidos em 14 meses. O arquivo completo não satisfaz a importação pública atual. Um roteiro offline, sem alterar dados ou aceitar a importação, confrontou os 12 grupos com amostras independentes filtradas pelos mesmos meses válidos: 84 ocorrências, frente às 87 do anexo original. A divergência de amostra está documentada; não se afirma igualdade com estatísticas obtidas de dados rejeitados pelo contrato atual.

A tabela numérica dos 12 meses foi concluída na interface para o histórico aceito da sessão. Permanecem heatmap, filtros por anos/janelas e tabela específica no PDF; demais fichas/equivalências parciais dos 127, fontes externas/multiativos/derivativos, desenhos especializados, vínculo intrabar entre datasets/execução, composição de ordens/proteções, políticas financeiras uniformes, sessões trimestrais e Ratings completo. Registros/versões não equivalem a fichas únicas nem à conclusão integral do escopo.

- [Cálculo compartilhado, contratos, compatibilidade e auditoria histórica](../../candlelab-api/docs/calendario_sazonal_v0.4.0.md).
- [Interface, reprodução e evidências](../../candlelab-web/docs/calendario_sazonal_v0.4.0.md).


## Etapa anterior: perfil do dia UTC anterior por candles de 1m

Atualizado em 25/11/2026. A ficha **013 — Auto Key Levels - BETA** ganhou o registro `PRIOR_DAY_VOLUME_PROFILE@1`, identificado como aproximação de perfil por HLC3/volume-base de minutos reais. O catálogo passa de **119 para 120 registros de cálculo**; permanecem **56 estratégias/componentes** e executores para as **23 fichas de estratégias**. As 119 entradas anteriores permanecem integralmente idênticas; a versão continua **0.4.0**, sem dependências novas, migrações ou mudanças nas regras de trading.

O indicador calcula POC, VAL/VAH e extremos do dia UTC anterior completo, com 24 faixas e área de 70% por padrão. Faixas e fração são configuráveis; o POC empatado usa a menor faixa e a expansão empatada escolhe a esquerda. A API exige dataset de 1m antes da fila e a interface aplica esse requisito. A publicação ocorre no fechamento do primeiro minuto do dia seguinte, sem reescrever o dia que formou o perfil. Dia parcial não é usado; volume zero deixa POC/área nulos, preservando extremos e origem.

Cálculo, registro e apresentação permanecem separados. Relógio e sessões UTC, grafo/factory Decimal50, metadados, snapshots, worker, persistência e exportações são reutilizados. O estado mantém até 1.440 minutos e 200 faixas, independentemente do histórico. A origem diária fica fora das linhas de preço; as demais saídas são linhas selecionáveis. Não há novo motor de cálculo no frontend.

**Equivalência parcial:** o próprio anexo 013 apresenta uma aproximação por HLC3 de minutos, reproduzida para amostras equivalentes. Não se implementam o código proprietário, distribuição de negócios por preço, seleção automática de zonas ou histograma horizontal nativo. Vincular o dataset 1m a uma sessão com candles principais de outro intervalo também permanece pendente.

Validação: **1.468 testes da API**, **dez integrações reais** e **247 testes do frontend** aprovados; dois testes HTTP opt-in ignorados. Ruff, TypeScript, Prettier e builds conectado/demo aprovados. A integração real reabriu todos os pontos e confrontou as seis saídas com o anexo, sem séries financeiras. Testes cobrem bins, bordas, empates, amplitude/volume zero, dias parciais, recuperação, gaps, parâmetros, precisão e causalidade.

Chrome conferiu perfil padrão e SMA2 de controle, 1.560 pontos e sete colunas, níveis do anexo, aquecimento, estabilidade no novo dia, recarga, zoom e desktop/celular. CSV/JSON percorreram oito páginas reais de indicadores (quatro por formato); capturas inspecionadas e serviços próprios/banco exclusivo do ensaio removidos. Fixture preserva as fontes e o perfil do anexo; reextração byte a byte conferida.

Permanecem demais fichas e equivalências parciais dos 127, tabela sazonal nativa dos 12 meses, fontes externas/multiativos/derivativos, desenhos especializados, vínculo intrabar entre datasets/execução, composição de ordens/proteções, políticas financeiras uniformes e sessões trimestrais, Ratings completo e revisões versionadas anteriores. Registros/versões não equivalem a fichas únicas; a cobertura integral continua pendente.

- [Fórmulas, requisitos, fontes, limites e validação](../../candlelab-api/docs/perfil_diario_v0.4.0.md).
- [Interface, reprodução e evidências](../../candlelab-web/docs/perfil_diario_v0.4.0.md).


## Etapa anterior: sazonalidade mensal UTC

Atualizado em 25/11/2026. A ficha **101 — Sazonalidade** ganhou o registro `SEASONALITY_MONTH@1`, integrado à análise independente, schema, seleção de saídas, snapshots, worker, persistência, gráficos e CSV/JSON. O catálogo passa de **118 para 119 registros de cálculo**; permanecem **56 estratégias/componentes** e executores para as **23 fichas de estratégias**. Versão mantida em **0.4.0**, sem dependências novas ou alterações das regras de trading. As 118 entradas anteriores do catálogo permanecem integralmente idênticas.

O usuário escolhe um mês UTC (1–12). O cálculo usa somente ocorrências completas e contíguas, com retorno `(fechamento/abertura−1)×100`, média expansiva, desvio amostral (n−1), contagem, último retorno e origem temporal. Publica apenas no fechamento do último candle do mês; não reescreve o histórico. Mês parcial e ocorrência com lacuna ficam fora da amostra. Média sem amostras e desvio com menos de duas são nulos. Contagem, desvio e retornos têm painéis separados; timestamps ficam fora das escalas numéricas.

**Equivalência:** as fórmulas do anexo 101 foram implementadas por mês escolhido, com disponibilidade causal e histórico da sessão. O anexo apresenta estatísticas retrospectivas dos 12 meses do histórico 2017–2026. Ainda não há tabela sazonal nativa dos 12 meses nem seleção simultânea de 12 indicadores; a apresentação completa permanece parcial. Uma sessão curta não reproduz a amostra histórica completa.

Validação: **1.448 testes da API**, **nove integrações reais** e **246 testes do frontend** aprovados; dois testes HTTP opt-in ignorados. Ruff, TypeScript, Prettier e builds conectado/demo aprovados. Fixture independente de **10.176 candles reais**, janeiro/2025–fevereiro/2026, com duas amostras de janeiro e fevereiro extraídas do anexo; hashes e reextração byte a byte conferidos. Testes cobrem valores manuais, desvio amostral, meses parciais, gaps, bissexto, causalidade, precisão, parâmetros e snapshots.

Chrome conferiu janeiro/fevereiro pela interface, persistência, recarga, zoom, desktop/celular e CSV/JSON completos: **42 páginas reais** de indicadores, 21 por formato. Capturas finais inspecionadas; processos próprios e banco temporário removidos. A integração MongoDB real reabriu as estatísticas sem séries financeiras.

Permanecem demais fichas e equivalências parciais dos 127, fontes externas/multiativos/derivativos, desenhos nativos, vínculo intrabar entre datasets/execução, composição de ordens/proteções, políticas financeiras uniformes e sessões trimestrais, Ratings completo e revisões versionadas anteriores. A contagem de registros não representa fichas únicas nem conclusão integral do escopo.

- [Cálculo, calendário, fontes, limites e validação](../../candlelab-api/docs/sazonalidade_v0.4.0.md).
- [Interface, reprodução e evidências](../../candlelab-web/docs/sazonalidade_v0.4.0.md).


## Etapa anterior: indicadores nos PDFs de estratégias e backtests

Atualizado em 25/11/2026. Os PDFs de backtests concluídos agora incluem painéis vetoriais das séries persistidas, reaproveitando o renderizador das análises. Resumo financeiro, parâmetros efetivos, candles/operações, patrimônio e histórico foram preservados. A interface recarrega todas as páginas de indicadores/candles e confere identidade, sessão, snapshot/hash quando existente, contagem, período e alinhamento.

Saídas opcionais ausentes são lacunas na apresentação, sem interpolação ou alteração dos registros. Históricos sem metadados usam o mapeamento legado com aviso; saídas desconhecidas têm painéis individuais e unidade não classificada. Históricos sem hash também são identificados. As análises independentes conservam sua validação estrita. Estatísticas usam strings decimais originais; gráficos usam redução temporal com extremos e separação por painel/unidade, sem depender do viewport.

**245 testes de frontend aprovados e dois ignorados**, TypeScript, Prettier e builds conectado/demo aprovados. Chrome com API/worker reais gerou o PDF de `TV_MACD@1`, com 1.200 candles, seis páginas reais de indicadores e seis de candles. Todas as **13 páginas** do documento foram renderizadas e inspecionadas. Serviços próprios e banco temporário removidos. A API não recebeu alterações de código e sua suíte completa não foi reexecutada nesta etapa.

O catálogo permanece em **118 registros de cálculo e 56 estratégias/componentes**, com executores para as **23 fichas de estratégias**. Isso não representa cobertura integral das 127 fichas de indicadores. Permanecem as equivalências parciais e pendências de fórmulas/fontes, desenhos nativos, vínculo intrabar entre datasets/execução, fontes externas/multiativos/derivativos, composição de ordens/proteções e revisões versionadas já registradas. A pendência de painéis genéricos de indicadores no PDF foi concluída para análises e backtests; desenhos especializados ainda não são reproduzidos integralmente.

- [Implementação, limites e evidências](../../candlelab-web/docs/pdf_backtests_v0.4.0.md).
- [PDF de amostra](../output/pdf/candlelab_backtest_indicadores_v0.4.0.pdf).


## Etapa anterior: painéis de indicadores no PDF de análises

Atualizado em 25/11/2026. O PDF das **análises independentes concluídas** agora inclui os painéis de todas as saídas selecionadas, com tabelas de valores e origens temporais. O catálogo permanece em **118 registros de cálculo e 56 estratégias/componentes**, com executores para as **23 fichas de estratégias**. Nenhuma fórmula foi acrescentada; a cobertura dos 127 indicadores permanece incompleta.

A exportação recarrega o processamento escolhido, o dataset do snapshot e todas as páginas de indicadores/candles. Confere vínculo à sessão, dataset/hash, contagem, timestamps, ordem, chaves e alinhamento. A validação das séries é compartilhada com CSV/JSON. Falha ou dados incompletos não geram download parcial; não se usa o viewport ou a série arredondada do gráfico.

Os painéis são vetoriais, agrupados por painel/unidade, com até quatro séries por página. Tabelas apresentam coluna, contagem de válidos, mínimo, máximo e último valor válido original. Mínimos/máximos são comparados como strings decimais, preservando diferenças além da precisão de `Number`; a conversão numérica fica restrita ao desenho. Timestamps de origem têm tabela própria, sem distorcer preço/volume. Séries ausentes e zeros válidos são diferenciados, com paginação e cabeçalhos/rodapés.

**Representação visual:** até 240 faixas temporais; linhas preservam primeiro/mínimo/máximo/último em ordem e não ligam lacunas. Histogramas representam extremos por faixa, sem somar volumes. O PDF cobre o período completo com redução visual declarada; CSV/JSON continuam preservando todos os valores individuais. Os candles mantêm sua página própria e a agregação OHLC explicitada. Rótulos de análise e seleções sem parâmetros também foram corrigidos.

Validação: **240 testes do frontend** aprovados; dois testes HTTP antigos opt-in continuam ignorados na suíte comum. TypeScript, Prettier e builds normal/demo aprovados. Testes cobrem amostragem/extremos, lacunas, zeros, unidades, divisão de painéis, origens, precisão decimal, snapshots, dados incompletos, paginação e falha sem download parcial. As fórmulas e endpoints da API não foram alterados; o novo fluxo foi validado com API/worker e MongoDB/Redis reais no Chrome.

O ensaio usou **1.200 pontos e 12 colunas selecionadas**. O PDF final tem **oito páginas**, incluindo cinco de painéis e uma de origens; todas as colunas foram conferidas por extração de texto. Durante o PDF, foram buscadas seis páginas reais de séries e seis de candles. As oito páginas finais foram renderizadas com Poppler e inspecionadas visualmente, com SHA-256 registrado. Recarga, desktop/celular e CSV/JSON também passaram. Processos próprios e banco temporário foram removidos.

**Escopo restante:** incluir painéis de indicadores nos PDFs de estratégias/backtests permanece pendente. Também permanecem objetos/desenhos nativos, tabelas por observação no PDF, demais fichas e equivalências parciais, vínculo intrabar entre datasets/execução, fontes externas/multiativos/derivativos, composição de ordens/proteções, políticas financeiras uniformes, sessões trimestrais, Ratings completo e revisões versionadas anteriores. A entrega de painéis PDF está concluída para análises independentes.

- [Arquitetura, uso, precisão, reprodução e evidências](../../candlelab-web/docs/pdf_indicadores_v0.4.0.md).
- [PDF completo de exemplo](../output/pdf/candlelab_analise_indicadores_v0.4.0.pdf).

## Etapa anterior: referências geométricas causais, gaps e Chop Zone — registro histórico

Atualizado em 25/11/2026. Implementados **seis registros novos**, elevando o catálogo de **112 para 118 cálculos**: extensão e retração Fibonacci por pivôs confirmados, projeções Pitchfork, reta por dois extremos confirmados, inclinação normalizada Chop Zone e detecção de gaps de amplitude. Permanecem **56 estratégias/componentes** e executores específicos para as **23 fichas de estratégias**. Registros e versões não equivalem a fichas distintas dos 127; a cobertura permanece incompleta.

Os registros estão integrados à análise independente, schemas, seleção de saídas, snapshots, worker, persistência, gráficos e CSV/JSON. Pivôs, EMA, ATR, relógio UTC e contexto Decimal50 são reutilizados; cálculos e apresentação permanecem separados. O catálogo demonstrativo foi regenerado. A versão permanece em **0.4.0**, sem dependências novas ou alterações das regras de trading anteriores. As **112 entradas anteriores do catálogo foram comparadas integralmente e permanecem idênticas**.

**Âncoras e causalidade:** Fibonacci/Pitchfork usam as três últimas âncoras alternantes confirmadas, substituindo uma âncora consecutiva do mesmo tipo apenas por um extremo mais forte. Empates de preço não a substituem. A reta utiliza os dois últimos pivôs brutos do lado selecionado, com fundos por padrão e opção de topos. Valores só aparecem após a confirmação à direita; alterações de âncora afetam os pontos seguintes, sem reescrever o histórico. Origens temporais são preservadas e ficam fora das linhas numéricas do gráfico.

**Limites de equivalência:** as fichas **011/012/014/015** são adaptações online das fórmulas geométricas, sem os filtros automáticos proprietários ou objetos interativos nativos. O anexo fixa âncoras finais retrospectivamente; a série online inteira difere desse desenho, embora o mesmo ponto final tenha sido validado. Chop Zone (**029**) usa a adaptação ΔEMA34/ATR14 e limiar ±0,1 do anexo, sem reproduzir todo o algoritmo de ângulos/cores. Gaps (**046**) detecta nova falta de sobreposição entre candles contíguos, sem rastrear cobertura ou caixas persistentes; limites ausentes na barra seguinte não significam que o gap foi preenchido.

Validação: **1.431 testes da API**, **oito integrações reais** e **228 testes do frontend** aprovados. Dois testes HTTP antigos opt-in continuam ignorados na suíte comum. Seis casos independentes foram congelados em **1.200 candles horários**, com tipos de referência e SHA-256. Projeções online são reconstruídas dos eventos de pivôs do anexo 077; Chop Zone e gaps usam séries/eventos dos próprios anexos. A extração foi repetida e conferida byte a byte.

Uma janela final adicional de **300 candles** validou os pontos finais das quatro projeções com os anexos retrospectivos. O gap real do índice 2993, fora do prefixo, foi conferido com suas duas barras originais. Testes manuais cobrem fórmulas, empates, troca de âncoras, topos/fundos, confirmação, limites estritos, ATR zero, gaps de preço/dados, causalidade, isolamento, precisão e parâmetros. A oitava integração real persiste e reabre valores e origens sem séries financeiras.

Ruff, TypeScript, Prettier e builds normal/demo aprovados. Chrome verificou sete seleções com SMA2 de controle, 1.200 pontos, referências online/origens, atraso mínimo de confirmação, recarga, zoom e desktop/celular. CSV/JSON percorreram seis páginas reais por formato; PDF de parâmetros também baixado. Capturas finais foram inspecionadas; processos próprios e banco temporário foram removidos.

Permanecem filtros/desenhos nativos completos, cobertura/caixas de gaps e cores nativas de Chop Zone; demais fichas dos 127 e equivalências parciais; vínculo intrabar entre datasets/execução; fontes externas/multiativos/derivativos; composição de ordens/proteções; políticas financeiras uniformes e sessões trimestrais; painéis completos no PDF; Ratings completo e revisões versionadas anteriores. Os novos registros são referências de análise, sem novas estratégias executoras ou ordens.

- [Fichas, fórmulas, arquitetura, diferenças e validação da API](../../candlelab-api/docs/geometria_causal_v0.4.0.md).
- [Interface, reprodução, resultados e capturas](../../candlelab-web/docs/geometria_causal_v0.4.0.md).

## Etapa anterior: volume por intrabarras reais de 1 minuto — registro histórico

Atualizado em 25/11/2026. Implementados **três registros novos**, elevando o catálogo de **109 para 112 cálculos**: Up/Down Volume, Volume Delta OHLC e CVD diário OHLC por candles de 1 minuto. Permanecem **56 estratégias/componentes** e executores específicos para as **23 fichas de estratégias**. Registros e versões não equivalem a fichas distintas dos 127; a cobertura permanece incompleta.

Os registros agregam um dataset **1m** em barras completas de **5m ou 60m** na análise independente, com schemas, seleção de saídas, snapshots, worker, persistência, gráficos e CSV/JSON completos. O acumulador incremental é compartilhado, com estado de tamanho constante e contexto Decimal50. A versão permanece em **0.4.0**, sem dependências novas, migrações ou alterações das regras de trading anteriores.

As fichas **034/116/120** agora possuem variantes com dados de 1m para os modos dos anexos revisados. São estimativas por direção de candles, sem alegar contagem de agressores ou trajetória de negócios dentro do minuto. Up/Down classifica empate com o fechamento anterior como alta; Delta mantém a última polaridade no empate. O OHLC de Delta inclui a abertura zero e os extremos do caminho cumulativo dos minutos; CVD adiciona esse caminho ao acumulado e reinicia à meia-noite UTC. O primeiro dia parcial não é publicado como CVD completo.

**Disponibilidade:** só há saída ao fechar todos os minutos da barra agregada. O ponto continua no minuto que encerra a agregação; `bar_open_time_ms` preserva a origem da barra. Blocos parciais permanecem ausentes e volume zero em bloco completo permanece zero. Não há preenchimento retroativo. Os registros anteriores por campos taker, como `CVD@1`, conservam sua semântica.

O catálogo publica `required_interval: "1m"` somente para os três novos registros. A API rejeita intervalo incompatível antes de criar a tarefa; a interface impede a seleção incompatível e informa a exigência. As **109 entradas anteriores do catálogo foram comparadas integralmente e permanecem idênticas**. O formulário compartilhado também passou a preservar enums numéricos como inteiros, mantendo enums textuais como strings, após detectar essa limitação nos testes e no primeiro ensaio de navegador.

Validação: **1.379 testes da API**, **sete integrações reais** e **227 testes do frontend** aprovados. Dois testes HTTP antigos opt-in continuam ignorados na suíte comum. A referência independente congela **1.500 minutos e 25 barras horárias reais**, incluindo a meia-noite, com SHA-256 dos minutos, dataset horário e anexos. OHLC e volume horário foram reconciliados com os minutos; extração repetida e conferida byte a byte. Há cobertura de doji, caminho OHLC, reinício diário, polaridade carregada, dia/bloco parcial, ausência/zero, gaps, causalidade, precisão, rejeição de fonte e requisitos do catálogo.

A sétima integração MongoDB/Redis persiste e reabre os três registros, confrontando todas as séries com os anexos, sem ordens ou finanças. Ruff, TypeScript, Prettier e builds normal/demo aprovados. O ensaio final no Chrome verificou 1.500 pontos, as 25 barras horárias dos anexos, 300 fechamentos CVD5 recalculados independentemente, recarga, zoom e desktop/celular. CSV/JSON percorreram oito páginas reais por formato; PDF de parâmetros também baixado. Capturas finais foram inspecionadas; processos próprios e banco temporário foram removidos.

**Limites restantes:** o preço da sessão continua no intervalo 1m; vincular minutos a uma sessão com dataset principal em outro intervalo permanece pendente. Não há execução de ordens por trajetória intrabar, ticks ou renderer de candles OHLC de volume; os OHLC são linhas selecionáveis. Permanecem demais fichas dos 127, equivalências parciais, fontes externas/multiativos/derivativos, visualizações especializadas, composição de ordens/proteções, políticas financeiras uniformes, sessões trimestrais, painéis completos no PDF, Ratings completo e revisões versionadas anteriores. O núcleo de volume intrabar para análise independente está implementado.

- [Fichas, fonte, fórmulas, requisitos, arquitetura e validação da API](../../candlelab-api/docs/intrabarras_v0.4.0.md).
- [Uso na interface, reprodução, resultados e capturas](../../candlelab-web/docs/intrabarras_v0.4.0.md).

## Etapa anterior: divergências e pivôs com confirmação causal — registro histórico

Atualizado em 25/11/2026. Implementados **cinco novos registros**, elevando o catálogo de **104 para 109 cálculos**: divergência RSI, divergência Knoxville, conjunção de reversão Rob Booker, pivô do bloco UTC anterior e pivô não tocado confirmado no fechamento do bloco. Permanecem **56 estratégias/componentes** e executores específicos para as **23 fichas de estratégias**. Registros e versões não equivalem a fichas distintas dos 127; a cobertura permanece incompleta.

Os registros estão integrados à análise independente, schemas, seleção de saídas, snapshots, worker, persistência, gráficos e CSV/JSON. São reutilizados os kernels de RSI, momentum, MACD, estocástico, pivôs e relógio UTC, com cálculos e apresentação separados. A versão permanece em **0.4.0**, sem dependências novas e sem incorporar automaticamente as condições às regras de trading anteriores.

**Disponibilidade temporal:** divergências comparam osciladores nos pivôs consecutivos do mesmo lado e só publicam na confirmação. A Knoxville usa RSI extremo apenas entre as barras centrais dos dois pivôs, excluindo as barras posteriores de confirmação. Condições simultâneas de alta/baixa são preservadas. Pivôs de blocos usam apenas o bloco anterior completo, descartando o primeiro parcial; níveis não tocados só são confirmados quando o bloco seguinte inteiro termina sem toque, inclusive na última barra.

**Limites e diferenças:** as fichas 093/094/095/096/098 são adaptações independentes do pacote documental, sem promessa de paridade com scripts proprietários. O pivô anterior fica disponível mesmo quando o bloco atual está parcial; isso difere da omissão retrospectiva da linha no script do anexo 093. Não há coleção de níveis pendentes, conexões geométricas ou marcadores nativos. Reversão exige cruzamento MACD/zero junto a K extremo, sem usar MACD/sinal. Os detectores são componentes de análise, sem novas estratégias executoras ou ordens.

Validação: **1.345 testes da API**, **seis integrações reais** e **224 testes do frontend** aprovados. Dois testes HTTP antigos opt-in continuam ignorados na suíte comum. Cinco casos independentes foram congelados em **1.200 candles horários**, com origem, SHA-256 e tipo de referência. A extração foi repetida e conferida byte a byte. Foram reproduzidas **24 divergências RSI, três Knoxville e 14 pivôs não tocados**. O anexo de reversão não tem ocorrências; testes manuais, inclusive com kernels reais, cobrem alta/baixa e limites estritos, sem fabricar sinais históricos.

Os testes cobrem causalidade, isolamento, precisão, distâncias, pivôs consecutivos, simultaneidade, origem, filtro temporal, blocos completos/parciais, toque inclusivo, gaps, parâmetros, metadados e HTTP/worker. A sexta integração real persistiu e reabriu os cinco registros, confrontando as confirmações com os anexos e sem séries financeiras. Ruff, TypeScript, Prettier e builds normal/demo aprovados.

Chrome verificou 1.200 pontos, os cinco registros com SMA2 de controle, confirmações e níveis dos anexos, recarga, zoom e desktop/celular. CSV/JSON percorreram seis páginas reais por formato; PDF de parâmetros também baixado. Rótulos cortados no celular foram abreviados e o ensaio repetido, com nova aprovação dos 40 testes específicos. Capturas finais foram inspecionadas; processos próprios e banco temporário foram removidos.

Permanecem demais fichas dos 127 e equivalências parciais; métodos nativos adicionais, desenhos/marcadores e coleção de níveis pendentes; calendários/estatísticas de sessão; pipeline intrabar; fontes externas/multiativos/derivativos; composição de ordens/proteções; políticas financeiras uniformes e sessões trimestrais; painéis completos no PDF; grupo completo de Ratings e revisões versionadas das divergências anteriores.

- [Fichas, fórmulas, arquitetura, diferenças e validação da API](../../candlelab-api/docs/confirmacoes_v0.4.0.md).
- [Interface, reprodução, resultados e capturas](../../candlelab-web/docs/confirmacoes_v0.4.0.md).

## Etapa anterior: médias, regressão causal, volume por horário e sessões — registro histórico

Atualizado em 25/11/2026. Implementados **seis novos registros**, elevando o catálogo de **98 para 104 cálculos**: cruzamento de SMAs, faixa de quatro SMAs, canal OLS móvel, fractais Williams, volume relativo por posição UTC e recortes de sessões UTC. Permanecem **56 estratégias/componentes** e executores específicos para as **23 fichas de estratégias**. Versões e registros não equivalem a fichas distintas dos 127; a cobertura ainda não está concluída.

Os registros estão integrados à análise independente, schemas, seleção de saídas, snapshots, worker, persistência, gráficos e exportações CSV/JSON. Médias, pivôs, relógio UTC e contexto Decimal50 são reutilizados; cálculos e apresentação permanecem separados. O catálogo demonstrativo foi regenerado. A versão permanece em **0.4.0**, sem dependências novas e sem incorporar automaticamente as referências às regras de trading.

O volume relativo oferece modos regular e acumulado, comparando a mesma posição do dia UTC com até cinco observações anteriores. No modo acumulado, o primeiro dia parcial não é usado como prefixo histórico. Fractais usam duas barras de cada lado, aceitam empates e só publicam após confirmação, preservando o timestamp da origem. Cruzamentos consideram a diferença anterior válida e não geram ordens na primeira semente. Recortes UTC permitem sobreposição e passagem pela meia-noite, com fim exclusivo.

**Diferenças e limites:** o canal de regressão publica o ponto final causal de cada janela e não reproduz o desenho retrospectivo do anexo sobre todo o trecho. Sessões são máscaras numéricas, sem calendário oficial, horário de verão, fundo colorido ou estatísticas OHLC. Ribbon e fractais não acrescentam preenchimentos ou marcadores nativos. Essas equivalências parciais permanecem documentadas. O PDF conserva parâmetros/candles, sem painéis completos dos indicadores.

Validação: **1.295 testes da API**, **cinco integrações reais** e **223 testes do frontend** aprovados. Dois testes HTTP antigos opt-in continuam ignorados na suíte comum. A referência congelada contém seis casos independentes em 300 candles: séries/eventos dos anexos, recortes derivados de sua configuração UTC e OLS móvel da biblioteca padrão Python. O ponto final OLS foi também comparado ao anexo retrospectivo. SHA-256 e tipos de referência são preservados; a extração foi repetida e conferida byte a byte.

Os testes cobrem causalidade, precisão, igualdade/cruzamento, regressão manual, empates/atraso de fractais, modos de volume em 1m/5m/1h, dias parciais, histórico limitado, zeros, sessões noturnas e limites temporais. A quinta integração real gravou e reabriu os seis componentes em 610 candles de 5m, com saídas restritas e sem séries financeiras. Ruff, TypeScript, Prettier e builds normal/demo aprovados.

Chrome verificou 865 pontos, os seis componentes com SMA2 de controle, recarga, zoom, desktop/celular e downloads CSV/JSON/PDF. O roteiro recalculou cruzamentos, médias, OLS, volume acumulado e recortes UTC; conferiu os fractais contra as janelas e a origem. CSV/JSON percorreram cinco páginas reais por formato. Capturas foram inspecionadas; processos próprios e banco temporário foram removidos.

Permanecem demais fichas dos 127 e equivalências parciais; desenhos e marcadores especializados; sessões com calendário/estatísticas; pipeline intrabar; fontes externas/multiativos/derivativos; composição de ordens/proteções; políticas financeiras uniformes e sessões trimestrais; painéis completos no PDF; grupo completo de Ratings e revisões versionadas das divergências anteriores.

- [Fichas, fórmulas, arquitetura, diferenças e validação da API](../../candlelab-api/docs/contexto_causal_v0.4.0.md).
- [Interface, reprodução, resultados e capturas](../../candlelab-web/docs/contexto_causal_v0.4.0.md).

## Etapa anterior: tendências, stops de referência e sessões UTC — registro histórico

Atualizado em 25/11/2026. Implementados **14 registros novos**, elevando o catálogo de **84 para 98 cálculos**: BBTrend, componentes CCI Woodies, Chande Kroll, Chandelier Exit, PMO, Pring Special K, Williams Alligator, Volatility Stop, VWAP inicial, VWAP periódico, ADR diário, pivôs tradicionais P/R1/S1, TWAP diário e pivô diário em formação. Permanecem **56 estratégias/componentes** e executores específicos para as **23 fichas de estratégias**. Registros e versões não equivalem a fichas distintas dos 127; o catálogo ainda não está concluído.

Os registros estão disponíveis na análise independente, com parâmetros por schema, seleção de saídas, snapshots, worker, persistência, gráficos e CSV/JSON completos. Os cálculos reutilizam as primitivas existentes; relógio UTC, sessões e acumulador VWAP são compartilhados. A versão permanece em **0.4.0**, sem dependências novas. As regras de trading anteriores não foram alteradas para usar automaticamente esses indicadores.

**Convenções temporais:** ADR e pivôs usam apenas dias UTC anteriores completos e descartam o primeiro dia parcial. TWAP e pivô em formação usam somente os dados já observados do dia atual. Alligator aplica atrasos positivos causais às médias de HL2. Special K exige os 12 componentes completos: com defaults, o primeiro valor surge no índice 724 e o primeiro sinal no 922. VWAP periódico reinicia após N dias desde a primeira abertura do dataset, usando HLC3 ponderado pelo volume-base.

**Equivalências parciais:** Woodies contém dois CCIs, sem o sistema de padrões; pivôs contêm apenas o método tradicional diário P/R1/S1; o pivô em formação reproduz a projeção ilustrativa do anexo, sem implementar o sistema completo Rob Booker Ghost Pivots. VWAP periódico não oferece todas as âncoras automáticas. Os stops são referências calculadas, sem novo contrato de execução ou proteção de posição. Essas limitações permanecem documentadas mesmo com registros disponíveis.

Validação: **1.240 testes da API**, **quatro integrações reais** e **222 testes do frontend** aprovados. Dois testes HTTP antigos opt-in do frontend continuam ignorados na suíte comum. Há **14 casos independentes dos anexos em 1.200 candles**, com hashes de origem e reextração conferida byte a byte. Testes cobrem causalidade, precisão, aquecimento, stops e PMO manuais, sessões UTC em 1m/5m/1h, dias parciais, gaps, volume zero e parâmetros inválidos. MongoDB real persistiu e reabriu Alligator com saída restrita e TWAP.

Chrome verificou 865 pontos, recarga, zoom, desktop/celular e downloads CSV/JSON/PDF. SMA2, primeiro valor dos lábios do Alligator e pivô diário foram calculados independentemente no roteiro. CSV/JSON percorreram cinco páginas reais por formato. Ruff, TypeScript, Prettier e builds normal/demo aprovados. Os processos próprios e o banco temporário do ensaio foram removidos.

Continuam pendentes outras fichas dos 127 e a conclusão das equivalências parciais; pipeline intrabar; fontes externas/multiativos/derivativos; composição de ordens/proteções; políticas financeiras uniformes e sessões trimestrais; visualizações adicionais e painéis completos no PDF; grupo completo de Ratings e revisões versionadas das divergências anteriores.

- [Fichas, fórmulas, inicialização, diferenças e arquitetura da API](../../candlelab-api/docs/tendencias_sessoes_v0.4.0.md).
- [Interface, reprodução, resultados e capturas](../../candlelab-web/docs/tendencias_sessoes_v0.4.0.md).

## Etapa anterior: StochRSI, McGinley, RCI e variantes de SMI/RVI — registro histórico

Atualizado em 25/11/2026. Implementados **dez registros**: StochRSI, McGinley Dynamic, RCI, RCI Ribbon, Klinger, Stochastic Momentum Index, SMI Ergodic com histograma, Relative Vigor, Relative Volatility e mediana com EMA/bandas ATR. O catálogo passa de **74 para 84 cálculos**, mantendo **56 estratégias/componentes** e executores específicos para as **23 fichas**. Registros e versões não equivalem a fichas distintas dos 127; o catálogo ainda não está concluído.

Os cálculos estão integrados à análise independente, parâmetros por schema, seleção de saídas, snapshots, gráficos e CSV/JSON completos. Não foram inseridos automaticamente nas regras de trading. O desvio populacional e a dupla suavização foram reaproveitados com preservação dos cálculos anteriores; modelos, cálculos, registro e apresentação permanecem separados.

Foram explicitadas as convenções: RCI usa postos médios em empates; Klinger usa a Volume Force de OHLCV do anexo revisado, com empates de tendência negativos; StochRSI preserva as janelas de RSI/K/D e mantém faixa nula ausente; McGinley usa semente no primeiro fechamento, sem fator k, com erro explícito em zero/magnitude extrema. SMI Ergodic é razão, SMI de amplitude usa −100…100; Relative Vigor e Relative Volatility têm fórmulas e escalas distintas.

Validação: **1.144 testes da API**, **quatro integrações reais** e **221 testes do frontend** aprovados. Dois testes HTTP antigos opt-in do frontend continuam ignorados na suíte comum. Há **11 casos independentes para dez registros**, em 300 candles. Chrome verificou 865 pontos, McGinley calculado independentemente, aquecimentos, escalas, recarga, desktop/celular e exports CSV/JSON/PDF completos. Ruff, TypeScript, Prettier e builds normal/demo aprovados; fixture reextraída e conferida byte a byte. Sem dependências novas; versão mantida em 0.4.0.

StochRSI, McGinley, RCI, Klinger e Stochastic Momentum deixaram de ser pendências de cálculo. Permanecem outras fichas dos 127, pipeline intrabar completo, fontes externas/multiativos/derivativos, composição de ordens/proteções, políticas financeiras uniformes e sessões trimestrais, visualizações adicionais e painéis completos no PDF, grupo completo de Ratings e revisões versionadas de divergências anteriores.

- [Fichas, fórmulas, inicialização, diferenças e arquitetura da API](../../candlelab-api/docs/componentes_avancados_v0.4.0.md).
- [Interface, reprodução e evidências](../../candlelab-web/docs/componentes_avancados_v0.4.0.md).

## Etapa anterior: osciladores, médias adaptativas e risco de preço — registro histórico

Atualizado em 25/11/2026. Implementados **15 novos registros de cálculo**: KAMA, Fisher, Connors RSI, Ulcer Index, Ultimate Oscillator, Vortex, Choppiness, Coppock, Ease of Movement, KST, LSMA, Mass Index, True Strength, Trend Strength e volatilidade histórica anualizada. O catálogo passa de **59 para 74 registros**. Permanecem **56 estratégias/componentes** e executores específicos para as **23 fichas**. Isso não representa a conclusão dos 127 indicadores.

Os registros estão disponíveis na análise independente, com parâmetros por schema, seleção de saídas, metadados, snapshots, gráficos e CSV/JSON completos. Cálculos, registro e apresentação estão separados e reaproveitam as primitivas existentes; construtores novos compartilham o contexto Decimal50. As estratégias de trading e suas versões anteriores conservam o comportamento publicado.

Foram preservadas convenções dos anexos: semente da KAMA, zeros iniciais de Fisher, rank estrito de Connors, duas janelas de Ulcer, movimento inicial ausente de Vortex e variância populacional da volatilidade. A anualização usa 365 dias e a duração real do candle. True Strength (dupla suavização) e Trend Strength (correlação com o tempo) têm nomes e escalas distintos. KAMA adota eficiência zero em movimento total nulo; correlação sem variância e denominadores nulos permanecem ausentes. Detalhes e divergências estão documentados.

Validação: **1.075 testes da API**, **quatro integrações reais** e **220 testes do frontend** aprovados. Dois testes HTTP antigos opt-in do frontend continuam ignorados na suíte comum. Há **15 casos independentes dos anexos**, um por registro, em 300 candles. Chrome verificou 865 pontos, recarga, desktop/celular, KAMA calculada independentemente, aquecimento e exports CSV/JSON/PDF completos. Ruff, TypeScript, Prettier e builds normal/demo aprovados. Nenhuma dependência nova; versão mantida em 0.4.0.

KAMA, Fisher, Connors, Ulcer, Ultimate e Vortex deixaram de ser pendências de cálculo. Permanecem outras fichas dos 127, pipeline intrabar completo, fontes externas/multiativos/derivativos, composição de ordens/proteções, políticas financeiras uniformes e sessões trimestrais, visualizações adicionais e painéis completos no PDF, grupo completo de Ratings e revisões versionadas de divergências anteriores.

- [Fórmulas, fichas, inicialização e arquitetura da API](../../candlelab-api/docs/osciladores_risco_v0.4.0.md).
- [Interface, reprodução e evidências](../../candlelab-web/docs/osciladores_risco_v0.4.0.md).

## Etapa anterior: 31 novos indicadores de mercado — registro histórico

Atualizado em 25/11/2026. Acrescentados **31 registros de cálculo**, elevando o catálogo de **28 para 59 registros**. Permanecem **56 estratégias/componentes** e executores específicos para as **23 fichas**. Isso não conclui os 127 indicadores: versões e fichas não são contagens equivalentes.

A expansão inclui volume/fluxo, médias e osciladores: ADL, CMF, Chaikin, OBV, PVT, Net Volume, NVI/PVI, MFI, volume/média, volume financeiro 24h, delta/CVD por agressor, Awesome, BOP, CMO, Williams %R, Bollinger %B/largura, DEMA/TEMA, envelope, EFI, PPO/PVO, Performance, Bull/Bear Power, SMMA, Aroon, DPO, TRIX e ALMA. Todos estão integrados à análise independente, seleção de saídas, metadados persistidos, gráficos e exportação CSV/JSON. Não foram inseridos automaticamente em regras de trading existentes.

Os cálculos foram separados do registro/apresentação e reutilizam as primitivas existentes. Sementes, aquecimento, denominadores nulos e limites de magnitude de NVI/PVI são explícitos. Volume 24h usa soma do volume financeiro informado, com janela de 24h correspondente ao intervalo real dos candles.

**Divergência preservada:** CVD e Taker Volume utilizam os campos de agressor dos candles agregados. As fichas revisadas 034/116/120 usam intrabarras e têm equivalência parcial; essa entrega não reconstrói polaridade/OHLC intrabar ou reinício diário. Nenhum dado externo foi fabricado para apresentá-las como equivalentes.

Validação: **985 testes da API**, **quatro integrações reais** e **219 testes do frontend** aprovados. Dois testes antigos opt-in do frontend continuam ignorados na suíte comum. Foram congelados **31 casos de anexos independentes para 29 registros novos**, em 300 candles; os dois registros por agressor têm cenários manuais conhecidos. Chrome verificou SMA de controle, ALMA, MFI, Aroon, volume e delta, 865 pontos, recarga, escalas desktop/celular e exports completos CSV/JSON/PDF. Ruff, TypeScript, Prettier e builds normal/demo aprovados. Nenhuma dependência nova; versão mantida em 0.4.0.

Continuam pendentes os demais indicadores dos 127, pipeline intrabar completo, fontes externas/multiativos/derivativos, composição de ordens/proteções, políticas financeiras uniformes e sessões trimestrais, visualizações adicionais e painéis completos no PDF, grupo completo de Ratings e revisões versionadas das divergências anteriores.

- [Tabela por ficha, fórmulas, diferenças e arquitetura da API](../../candlelab-api/docs/indicadores_mercado_v0.4.0.md).
- [Interface, reprodução e evidências](../../candlelab-web/docs/indicadores_mercado_v0.4.0.md).

## Etapa anterior: seleção de saídas e exportação completa — registro histórico

Atualizado em 25/11/2026. A análise independente agora permite escolher quais saídas de cada indicador serão publicadas, exibidas e persistidas. Todas continuam selecionadas por padrão; a interface impede seleção vazia. Snapshots e requisições anteriores conservam o comportamento e formato originais. A API normaliza a ordem das saídas e preserva a idempotência.

A tabela da sessão oferece **Exportar CSV** e **Exportar JSON** para análises concluídas. A exportação busca o snapshot efetivo e todas as páginas das séries, preserva as strings decimais e os valores ausentes e confere dataset/hash, contagem e metadados. Não utiliza a versão arredondada do gráfico nem limita o arquivo à área visível. O JSON inclui o contexto do processamento; o CSV contém timestamps UTC e colunas selecionadas. Falhas ou conteúdo incompleto não geram arquivo parcial. O PDF continua registrando seleção/parâmetros e candles, sem os painéis completos.

Validação: **809 testes da API**, **quatro integrações reais** e **218 testes do frontend** aprovados. Dois testes antigos opt-in do frontend permanecem ignorados na suíte comum. Chrome verificou saídas restritas, 865 pontos, recarga, desktop/celular e downloads CSV/JSON/PDF. Cada formato de séries percorreu cinco páginas reais no ensaio. Ruff, TypeScript, Prettier, OpenAPI e builds normal/demo aprovados.

Não foram acrescentadas fórmulas: permanecem **28 registros de cálculo**, **56 estratégias/componentes** e executores específicos para as **23 fichas**. Continuam pendentes os demais indicadores dos 127, composição de ordens/proteções, fontes externas, visualizações adicionais, políticas financeiras uniformes, sessões trimestrais e revisões versionadas das divergências documentadas. **Seleção de saídas e exportação das séries pela interface estão implementadas.**

- [Contrato, compatibilidade e exportação](../../candlelab-api/docs/saidas_exportacao_v0.4.0.md).
- [Interface, reprodução e evidências](../../candlelab-web/docs/saidas_exportacao_v0.4.0.md).

## Etapa anterior: análise independente de indicadores — registro histórico

Atualizado em 25/11/2026. Os **28 registros de cálculo existentes** agora podem ser selecionados e processados sem estratégia de trading. A nova opção **Análise de indicadores** permite de uma a oito seleções, inclusive a mesma fórmula com períodos distintos, usando os schemas e o grafo existentes. Não foram acrescentadas fórmulas nesta etapa; o catálogo permanece em **56 estratégias/componentes**, com executores específicos para as **23 fichas**.

Foi criado `POST /api/v1/sessions/{id}/analyses`, com seleção validada, parâmetros normalizados, idempotência e snapshots. O worker e o armazenamento existentes cuidam da fila, persistência, paginação, reabertura e exclusão. A análise tem tipo próprio, sem sinais, ordens, patrimônio ou rentabilidade. Os gráficos usam metadados; timestamps de origem de pivôs permanecem na API sem distorcer as escalas.

Validação: **774 testes da API**, **quatro integrações reais** e **210 testes distintos do frontend** aprovados, somando a suíte completa e a cobertura adicional de gráfico. Dois testes antigos opt-in do frontend permanecem ignorados na suíte comum. Chrome verificou seis seleções, 865 pontos, cálculo da SMA2, recarga, gráficos, zoom, desktop/celular, ausência de ordens/finanças e PDF. Ruff, TypeScript, Prettier e builds normal/demo aprovados.

O PDF registra seleção, parâmetros e candles; **não exporta as séries completas dos indicadores**. O modo demonstração exige API/worker para análises, com mensagem explícita. Permanecem os demais indicadores dos 127, composição de ordens/proteções, fontes externas, visualizações adicionais, políticas financeiras uniformes, sessões trimestrais e divergências metodológicas já documentadas. Seleção individual de saídas e exportação de séries pela interface também permanecem pendentes.

- [Contrato, arquitetura e limites da API](../../candlelab-api/docs/analise_independente_v0.4.0.md).
- [Interface, reprodução e evidências](../../candlelab-web/docs/analise_independente_v0.4.0.md).

## Etapa anterior: quatro estratégias finais e controle de risco — registro histórico

Atualizado em 24/11/2026. Implementados **Bar up/down (01)**, **Greedy (06)**, **ADX Breakout (17)** e **Technical Ratings (21)**. As **23 fichas têm executores específicos**; o catálogo contém **56 estratégias/componentes e 28 registros de cálculo**. Isso não conclui os 127 indicadores nem garante paridade financeira/metodológica integral com TradingView.

A API ganhou DMI/ADX, Ichimoku causal e rating de 15 médias, além de carteira e motor de risco próprios, sem migrar os motores anteriores. Os controles incluem orçamento por entrada, adições, limite diário de execuções/perda, TP/SL, ATR congelado, trailing causal, slippage, nocional mínimo e liquidação final opcional. Interface, demo, histórico, PDF e OpenAPI foram integrados.

Validação: **733 testes da API**, **três integrações reais** e **204 testes do frontend** aprovados; dois testes antigos opt-in do frontend permanecem ignorados. Os quatro executores reproduzem **51 preenchimentos** dos anexos em barra/lado; os três com motor de risco também comparam preço efetivo e quantidade dentro das tolerâncias documentadas. Cálculos e caixa ADX foram confrontados com referências independentes. Chrome verificou os quatro fluxos com 865 candles, recarga, teclado, gráficos, histórico, PDF e viewports desktop/celular. Ruff, TypeScript, Prettier e builds normal/demo aprovados.

**Diferenças preservadas:** o rating corresponde ao grupo MAs local, sem o grupo completo de osciladores. O voto Ichimoku conserva uma condição incompatível do anexo e fica neutro após aquecimento; corrigi-la requer nova versão. ADX Breakout e os outros 19 executores conservam suas políticas financeiras anteriores. Não há sessões trimestrais ou política financeira uniforme. As proteções intrabar usam prioridade conservadora explícita; não há trajetória de preços nem horário exato inventados.

**Pendências:** demais indicadores do catálogo de 127; análise independente com seleção de indicadores; composição de ordens/proteções; fontes externas/multiativos/derivativos/intrabarras; visualizações geométricas/deslocadas; grupo completo de Ratings e eventuais revisões versionadas; políticas documentais uniformes e sessões trimestrais.

- [Regras, arquitetura, parâmetros, divergências e validação da API](../../candlelab-api/docs/risco_v0.4.0.md).
- [Interface, reprodução e capturas finais](../../candlelab-web/docs/risco_v0.4.0.md).

## Etapa anterior: ordens stop — registro histórico

Foram acrescentados o contrato `STOP_NEXT_BAR@1` e sete executores das fichas **02, 03, 04, 10, 15, 16 e 23**. O estado atual é **58 estratégias/componentes e 25 cálculos técnicos**, com executores específicos para **19 das 23 fichas**. Isso não representa a conclusão dos 127 indicadores nem paridade financeira integral com o pacote documental.

As ordens têm validade temporal de uma barra, execução explícita por abertura/gatilho e política conservadora para ambiguidade intrabar. Gatilho, validade e resolução temporal aparecem na API, no histórico e no PDF. As versões anteriores foram preservadas. As opções stop podem ser salvas individualmente, mas sua composição por votos ainda é rejeitada.

Validação desta continuação: **681 testes da API**, **três integrações reais** e **201 testes do frontend** aprovados. Os sete executores reproduziram **137 preenchimentos** dos anexos independentes em 491 candles contínuos válidos, comparando barra, lado e preço-base. Chrome real verificou Channel Breakout/Bollinger com 865 candles, recarga, teclado, zoom, histórico, PDF e desktop/celular.

Restam os executores específicos **01 — Bar up/down com limite diário**, **06 — Greedy**, **17 — ADX Breakout** e **21 — Technical Ratings**; também permanecem os demais indicadores, proteções/pirâmide, composição de stops, análise independente e fontes/visualizações adicionais.

- [Contrato stop, regras e implementações restantes na API](../../candlelab-api/docs/ordens_stop_v0.4.0.md).
- [Frontend, roteiro e capturas desta continuação](../../candlelab-web/docs/ordens_stop_v0.4.0.md).

## Primeiro bloco — registro histórico

Atualizado em 24/11/2026. A expansão e a entrega estrutural estão consolidadas na versão 0.4.0.

Foram acrescentados 14 registros de cálculo e 12 estratégias executáveis das fichas **05, 07, 08, 09, 11, 12, 13, 14, 18, 19, 20 e 22**. O catálogo técnico passa a 24 cálculos e o catálogo de estratégias/componentes a 51 itens. Essas contagens não representam a conclusão dos 127 indicadores ou de toda a metodologia das 23 estratégias.

Os cálculos novos incluem EMA/ATR/MACD com inicializações versionadas, WMA, HMA, VWMA, CCI, Estocástico, Keltner, SAR, Supertrend, pivôs confirmados, Momentum absoluto e canal com o candle atual. As versões e resultados anteriores foram preservados.

Validação: **621 testes da API**, **três integrações reais** e **198 testes do frontend** aprovados. Estocástico e MACD também foram executados no Chrome com backend/worker reais, 865 candles, recarga, zoom, teclado e viewports desktop/celular. Doze conjuntos de cálculo foram comparados com os anexos numéricos independentes do relatório.

Ainda faltam os executores completos das fichas **01, 02, 03, 04, 06, 10, 15, 16, 17, 21 e 23**, além dos demais indicadores, análise independente, políticas de execução adicionais, fontes externas e apresentações específicas. A próxima dependência central é o contrato versionado de ordens stop e proteções, incluindo gaps, expiração e prioridade intrabar. Nenhuma regra pendente foi silenciosamente tratada como equivalente a uma já existente.

As novas estratégias usam a execução de mercado na abertura seguinte da aplicação; não se anuncia igualdade financeira com o backtest documental, que usa outras hipóteses de alocação, slippage, encerramento e sessões trimestrais.

- [Detalhamento técnico, IDs e implementações restantes na API](../../candlelab-api/docs/expansao_v0.4.0.md).
- [Frontend, reprodução e capturas de navegador](../../candlelab-web/docs/expansao_v0.4.0.md).

Os relatórios de implementação anteriores registram a análise da versão 0.3.0; suas contagens devem ser lidas como históricas. Este documento registra a expansão efetivamente incorporada depois deles.
