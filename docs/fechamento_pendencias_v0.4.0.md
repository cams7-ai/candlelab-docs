# Fechamento das pendências — CandleLab 0.4.0

**Fontes — atualização de 10/12/2026:** A interface de `OPEN_INTEREST@1` abre em **Carregar fonte → Buscar na Binance Futures**, com símbolo vinculado à sessão, intervalo das observações e início/fim em UTC editáveis dentro do período da sessão. A consulta oficial usa `https://fapi.binance.com/futures/data/openInterestHist`, com paginação automática e disponibilidade nos últimos 30 dias. **Enviar JSON** e a biblioteca persistente continuam disponíveis para históricos preservados. A demonstração usa o seletor **Fonte da consulta**, com a opção **Demonstração — reprodução histórica 074**; ambiente e rota antigos permanecem para testes e compatibilidade. `ANALYST_PRICE_TARGET@1` continua com importação JSON, fonte de demonstração de consenso e exemplo local; a Binance Futures não fornece consenso de analistas. Consulte o [guia de fontes](fontes_auxiliares_indicadores.md), o [guia de Open Interest](open_interest_v0.4.0.md) e a [validação direcionada](validacao_fontes_mockoon_v0.4.0.md). As seções históricas abaixo preservam suas datas e contagens.

**Unificação das estratégias:** os contratos históricos Directed Bollinger e Price Channel foram convertidos em aliases, com schemas, parâmetros e eventos preservados. Veja a [revisão de 09/12/2026](refatoracao_v0.4.0.md#estratégias-unificadas-e-compatibilidade). As contagens datadas de etapas anteriores abaixo permanecem históricas.

**Estado atual dos contratos (09/12/2026):** 126 registros canônicos, 16 aliases de compatibilidade e 56 estratégias/componentes canônicos, com oito aliases de estratégias. Veja os [redirecionamentos e núcleos unificados](refatoracao_v0.4.0.md#indicadores-unificados-e-compatibilidade). As contagens e evidências datadas de 26/11 abaixo descrevem o fechamento histórico; os gráficos e resultados continuam preservados.

Atualização: **26/11/2026**. Implementação complementar à entrega consolidada, solicitada para concluir as pendências técnicas restantes. O usuário autorizou limpeza de recursos MongoDB se necessária e, em seguida, escolheu um **mock de Price Target** para testar esse recurso.

## Entregue

| Pendência | Resolução |
|---|---|
| Price Target | Botão **Usar dados de demonstração** na análise. Fonte `MOCK_PRICE_TARGET@1`, fornecedor e analistas fictícios, URL reservada `example.invalid`, preços fixos de exemplo 60000/70000/80000 USDT. Publicação alinhada ao início do dataset e horizonte posterior ao seu fim. Não usa preço de mercado para fabricar consenso. |
| Identificação do mock | Aviso no formulário, diagnóstico `MOCK_PRICE_TARGET:<chave>` persistido, aviso no detalhe/gráfico/PDF da visualização. Snapshots e precisão permanecem no JSON; o cálculo continua respeitando publicação/expiração. Defaults reais continuam vazios. |
| Ratings MTF | Novo `TECHNICAL_RATINGS_MTF@1`, com tabela simultânea dos grupos All/MAs/Oscillators, reutilizando o mesmo cálculo de ratings. Atualmente esse núcleo está no contrato canônico `TECHNICAL_RATINGS@3`, com as regras `confirmed_cloud`; `TECHNICAL_RATINGS@2` é alias de compatibilidade. Timeframes: **5m, 15m, 1h, 4h, 1d, 1w e 1M**; seleção em `timeframes_json`, padrão 1h/4h/1d. |
| Causalidade MTF | Agregação UTC somente de períodos completos. Primeiro período parcial não alimenta o cálculo; último período aberto não publica valores. Último fechamento confirmado se mantém até o próximo. Intervalos inferiores ao principal são rejeitados antes da fila. Sem valores suficientes, a tabela mostra indisponibilidade. |
| Apresentação MTF | Tabela e horário do último fechamento por timeframe, incluídos no PDF da visualização. Arredondamento visual a quatro casas; valores completos preservados em API/CSV/JSON e no título da célula. |
| Trimestres com fontes auxiliares | Recorte automático de `auxiliary_json`, inclusive dentro de combinações salvas e grupos aninhados. Validação da cobertura integral e de todos os recortes antes de criar sessões. Snapshots filhos imutáveis conservam tempos de observação e treinamento originais. |
| Motores auxiliares | Livros, capacidade, confirmação maker e execuções atômicas continuam nos motores nativos. Liquidação final explícita ao fechamento, incluindo as duas pernas BTC/ETH e taxas; política persistida e incluída na idempotência. O perfil comum continua opcional e incompatível com esses contratos especializados. |
| Interface trimestral | Opção **Criar sessões trimestrais independentes** disponível também sem marcar o contrato comum. As sessões auxiliares usam motor nativo; OHLCV compatível pode usar o perfil comum. |
| MongoDB original | Ping, escrita, criação de índice e remoção do banco UUID passaram na porta 27017. **14 integrações reais aprovadas na instância original**. O bloqueio DDL anterior não se reproduziu; não houve necessidade de remover container ou volume. |

## O que permanece como limite de especificação

O mock conclui o fluxo de teste solicitado; **não entrega consenso real**. Para uso com dados reais, continua disponível a importação validada com fornecedor, URL, moeda, publicação e horizonte. Não se deve usar a fixture como dado financeiro real.

As regras locais das 127 fichas e 23 estratégias estão implementadas. Aproximações declaradas nos relatórios (seleção automática de âncoras, Auto Key Levels, Woodies, Chop Zone etc.) permanecem identificadas como adaptações. **Não existe especificação suficiente para certificar cópia integral dos algoritmos proprietários do TradingView**. Isso não pode ser resolvido com números fabricados nem tratado como paridade comprovada.

A liquidação terminal é uma convenção de encerramento da simulação ao fechamento, com custos registrados; não garante liquidez real em bolsa. Ambiguidades dentro de um candle/minuto continuam sujeitas à política documentada. MTF trabalha com histórico carregado e candles confirmados, sem dados de formação em tempo real.

## Contagem e compatibilidade do fechamento histórico — 26/11/2026

- **137 registros de cálculo**, **64 estratégias/componentes**; cobertura das mesmas **127 fichas e 23 estratégias**. MTF é uma variante adicional da ficha Ratings.
- **136 contratos anteriores de cálculo e 64 contratos de estratégias preservados**, com **34.000 pontos históricos idênticos**. SHA-256 da comparação: `bddf0470626c2c5048b0dde9763926c2ca24e86494c0f2547238464ca240964b`.
- **1.603 testes gerais da API**, **14 integrações no MongoDB original** e **298 testes web** aprovados; dois testes HTTP web opt-in ignorados. Os 11 testes de domínio/HTTP afetados e 25 testes web afetados passaram. Após ajustar a apresentação numérica da tabela, os três testes específicos foram repetidos.
- Ruff e Prettier aprovados; TypeScript e builds conectado/demo aprovados. O build informa chunk principal pouco acima de 500 kB; é aviso de tamanho, sem falha funcional. Permanece aviso de depreciação AnyIO/Starlette na suíte Python.
- Chrome com API/worker reais: formulário do mock, diagnóstico persistido, tabela MTF, exportação PDF e sessões auxiliares trimestrais liquidadas. Desktop 1440 e celular 390 sem overflow da página; tabelas permitem rolagem interna quando necessário. PDF renderizado e inspecionado.

Sem dependências novas, alteração da versão 0.4.0, commit ou deploy. Nenhum volume Docker foi apagado. Bancos UUID e processos temporários desta validação são removidos ao terminar.

[Relatório geral com todas as fichas](entrega_consolidada_v0.4.0.md) · [evidências](evidencias_fechamento_v0.4.0/validacao.md) · [mapa de cobertura](cobertura_v0.4.0.json).
