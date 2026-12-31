# Candles secundários: cadastro, visualização e processamento

Atualizado em **31/12/2026**. Este guia descreve o comportamento atual. As
[evidências de validação](validacao_candles_auxiliares.md) distinguem as verificações
recentes dos registros históricos. Consulte também o [guia de listas, parâmetros e PDF](interface_listas_parametros_pdf.md).

## Modos de uso

| Configuração | Efeito |
| --- | --- |
| Somente candles principais | Mantém o processamento existente, sem enviar `secondary_signals`. |
| Fonte visual de sessão antiga (`visual_dataset_id`) | Compatibilidade histórica; a fonte de cálculo e o relógio são escolhidos por processamento. |
| **Processar sinais nos candles secundários** | Opta explicitamente por avaliar a estratégia no intervalo menor, usar contexto de candles principais fechados e, por padrão, executar ordens na próxima abertura principal. A configuração fica preservada no processamento. |
| **Reação rápida — executar na próxima abertura secundária** | Opção desmarcada por padrão. Ativa `SECONDARY_SIGNALS@5`, com execução na abertura secundária seguinte ao sinal fechado. |

Cadastrar ou selecionar uma fonte visual não ativa automaticamente o processamento
secundário. A fonte visual pertence à sessão; a fonte de cálculo pertence ao processamento.
Os exemplos e resultados históricos dos tutoriais permanecem preservados nos seus modos
e parâmetros originais.
A execução com `execution.intrabar_dataset_id` é uma configuração diferente e não pode
ser combinada com `secondary_signals` no mesmo pedido.

## Cadastro e reutilização

Em **Candles → Novos candles**, nas abas **Buscar na Binance** e **Enviar JSON**, marque
**Carregar candles para o gráfico secundário**. A opção começa desativada. Escolha
1m, 3m, 5m, 15m ou 30m conforme o catálogo: o intervalo deve ser menor que o principal e dividi-lo
exatamente. O ativo é compartilhado. O catálogo da API informa as durações em
`acquisition_limits.interval_ms` e continua determinando os intervalos disponíveis.

Na Binance, o principal é carregado primeiro. A cobertura secundária usa os candles
efetivamente retornados, da primeira abertura até o último fechamento, incluindo todo o
último candle principal. A consulta usa a última **abertura** secundária necessária como
`endTime`, respeitando a paginação e os limites de aquisição. Estimativas anteriores à
carga são identificadas como preliminares. Fontes existentes com mesmo ativo, intervalo
e cobertura suficiente podem ser reutilizadas, com revalidação na API.

Quando ativo, intervalo e datas de primeira e última abertura coincidem com um principal
existente na busca Binance, o conjunto e todos os secundários salvos são carregados para
consulta. O checkbox reflete a existência das fontes e os controles de aquisição ficam
desabilitados. O painel informa **Conjunto existente carregado**, sem substituir preços,
volumes ou vínculos. Use **Editar candles secundários** para gerenciar as fontes ou
**Iniciar novo carregamento** para liberar o formulário. Períodos apenas sobrepostos não
identificam o mesmo conjunto.

Por JSON, selecione o principal e, quando solicitado, um arquivo secundário no formato
Binance original: array de linhas com 12 campos. Os candles devem estar ordenados, sem
lacunas ou duplicatas e alinhados em UTC ao intervalo declarado. A fonte secundária pode
cobrir um período maior. O formato não informa o símbolo: o ativo é uma declaração do
formulário; não é inferido pelos preços. A deduplicação por conteúdo continua ativa.

O status distingue principal disponível, secundário em andamento, sucesso e falha parcial.
Após uma falha secundária, o principal permanece publicado: corrija a fonte e use
**Tentar novamente somente o auxiliar**. Também é possível criar a sessão só com o
principal. Desmarcar a opção não exclui conjuntos já publicados.

## Listagem, detalhes e edição

A listagem oculta conjuntos vinculados como secundários e sinaliza sua existência com um
ícone na linha principal. O botão **Ver detalhes** abre um painel por vez na lista; abrir outro fecha o anterior.
Os detalhes e **Conjunto selecionado** mostram as fontes vinculadas. Quando há mais de uma fonte, o painel usa abas por fonte; com uma só,
a informação aparece diretamente, sem abas.

O ícone **Editar**, ao lado de **Excluir**, abre `/candles/{id}/edit`. A tela preserva os
candles principais e permite cadastrar secundários pela Binance ou por JSON. O ativo e a
cobertura seguem o principal, incluindo seu último candle completo. Intervalos já
cadastrados não aparecem no combo. Após uma remoção, o intervalo volta a ficar disponível
para o próximo cadastro. O formulário de cadastro fica recolhido após concluir o cadastro
ou a remoção; quando houver intervalos disponíveis, **Cadastrar candles secundários**
permite reabri-lo.

A remoção depende da origem e do compartilhamento da fonte:

| Situação | Ação de **Excluir secundário** |
| --- | --- |
| Fonte cadastrada anteriormente e reutilizada | Remove somente o vínculo com este principal, mesmo com processamentos. Preserva conjunto, candles, sessões e demais referências. Um ícone de histórico informa a reutilização; a confirmação descreve **Remover vínculo**. |
| Fonte compartilhada com outro principal | Remove somente o vínculo atual. |
| Vínculo antigo sem origem identificável | Remove somente o vínculo para preservar os dados. |
| Fonte criada para o vínculo atual, sem compartilhamento | Exclui conjunto e candles após confirmação, se não houver referências impeditivas. |

A exclusão física é bloqueada se a fonte participa de um processamento, inclusive análises,
intrabarras e processamento secundário, independentemente do estado, ou é principal de uma
sessão. Sessões sem processamentos que usavam a fonte apenas visualmente passam a usar só
o principal quando a exclusão física é permitida. A API revalida a operação; o estado do
botão não substitui a proteção no servidor.

## Sessão e apresentação dos gráficos

A fonte secundária é escolhida em **Novo processamento**, entre as fontes vinculadas
aos candles principais. O formulário de **Nova sessão** não exige seleção visual.
O campo histórico `visual_dataset_id` continua aceito para compatibilidade, mas não
substitui a fonte preservada em cada processamento.

O gráfico secundário aparece somente quando o processamento selecionado está concluído
(`completed`) e registra fonte e intervalo secundários na política. Ele permanece visível
enquanto esse resultado estiver selecionado, sem controles de recolher ou expandir.
Sessões sem processamentos, resultados principais, processamentos na fila, em andamento
ou com falha não exibem o painel. A preferência `visual_dataset_id` da sessão não substitui o snapshot do resultado.
Falhas na leitura dos candles permitem nova tentativa e mantêm o principal utilizável.

Quando o processamento utiliza candles secundários, os sinais de Compra/Venda são
exibidos exclusivamente no gráfico secundário, respeitando o controle **Sinais**.
O principal exibe os marcadores circulados de execução de Compra/Venda. Sem secundário
habilitado no processamento, sinais e execuções permanecem no principal.
As linhas verticais tracejadas de execução aparecem nos dois gráficos, com as mesmas
cores e âncoras temporais, respeitando o controle **Execuções**. Eventos fora da cobertura
não recebem âncoras artificiais e os eventos armazenados não são alterados.

Os marcadores e guias usam a escala temporal global do gráfico, inclusive ao recortar
uma janela ou trocar as séries. A posição intrabar é interpolada entre coordenadas de
barras inteiras: a biblioteca 5.2 devolve zero para índices fracionários em
`logicalToCoordinate`. O ajuste é apenas de apresentação; os horários, preços, quantidades
e resultados persistidos são preservados.

Os dois gráficos formam um conjunto visual contínuo. **Anterior**, **Próximo**,
**Zoom +** e **Zoom -** aparecem somente no principal e controlam ambos. O secundário
fica visível sem barra de controles nem espaço reservado a botões sobre os candles.
A altura permanece limitada, com margens normais para os marcadores.

Os eixos reservam a mesma largura nos dois gráficos, incluindo o espaço do eixo esquerdo
quando usado no principal, para alinhar horizontalmente as guias. O zoom e a janela UTC
continuam compartilhados. No processamento secundário, a projeção das execuções mantém
a posição fracionária dentro de cada candle, calculada de `occurred_at_ms`. A apresentação
histórica dos processamentos sem esse relógio conserva sua âncora de barra.

A navegação compartilha limites temporais UTC, convertidos para cada resolução sem ciclos
de atualização. O recorte do principal inclui a cobertura secundária até o fechamento do
último candle selecionado. O gráfico usa exclusivamente `secondary_interval` e
`secondary_dataset_id` do processamento concluído. Não há seletor de intervalo, agregação
para outra resolução ou escolha automática de uma alternativa. Se a fonte carregada não
corresponder ao intervalo registrado, a interface informa incompatibilidade e não desenha
outro intervalo. O intervalo aparece somente como informação na legenda do gráfico.

O secundário associa os sinais ao candle que contém `occurred_at_ms`. Eventos fora da
cobertura não recebem âncoras artificiais e continuam disponíveis no histórico.
A apresentação mantém os dados do processamento intactos.

## Detalhes, filtros e exportação na interface atual

Em **Comparar processamentos**, use **Ações → Ver detalhes** para consultar os
parâmetros preservados da linha. O botão **Parâmetros** e o painel lateral
**Parâmetros efetivos** foram removidos. Os quatro filtros mostram apenas o valor
configurado quando ativos, ou o nome do filtro com **Desativado** quando desligados;
o resumo agregado não é repetido no painel. No formulário, os campos de filtros
desativados recebem cores de indisponibilidade e preservam seu valor.

**Exportar PDF** fica na coluna **Ações**, junto de **Ver detalhes** e **Excluir**;
a coluna separada **Relatório** e o botão de PDF do topo do gráfico foram removidos.
A exportação mantém os parâmetros da estratégia e a seção **Intervalos dos sinais
e das execuções**, com fonte, hash, aquecimento e filtros. A representação decimal
do PDF pode conservar o ponto do snapshot, enquanto a tela usa vírgula.

O gráfico secundário carrega apenas a cobertura temporal dos candles principais
com `from_ms`/`to_ms`, mesmo quando a fonte contém um histórico maior. Isso reduz
as páginas transferidas para exibição, sem mudar o cálculo do processamento.
Veja o [guia de listas, parâmetros e PDF](interface_listas_parametros_pdf.md).

## Processamento no intervalo secundário

Em **Novo processamento → Intervalos dos sinais e das execuções**, habilite
**Processar sinais nos candles secundários** e escolha uma fonte vinculada ao
principal. Sem fontes cadastradas, o controle fica desabilitado. A seleção não
depende de uma fonte visual de sessão antiga. Sem habilitar os sinais secundários,
o processamento continua usando somente o principal.

Depois de escolher a fonte, a opção **Reação rápida — executar na próxima abertura
secundária** permite selecionar o relógio rápido. Ela começa desmarcada e pertence
somente ao processamento criado.

O contrato padrão `SECONDARY_SIGNALS@4` exige mesmo ativo, intervalo menor compatível, cobertura
contínua e OHLC secundário agregado igual ao principal. Uma fonte mais extensa é recortada
à cobertura do principal. Estratégias que exigem fontes externas e componentes apenas de
filtro são rejeitados nesse modo; não ocorre conversão automática de estratégias multiativos.

Com reação rápida desativada, o contrato padrão `SECONDARY_SIGNALS@4` e os
históricos `@2`/`@3` usam `PRIMARY_NEXT_OPEN@1`:
os sinais são avaliados no fechamento de cada candle secundário e as ordens executam
somente na próxima abertura do principal. Por exemplo, um sinal de 5m confirmado às
19:14:59.999 UTC agenda a compra para 20:00 UTC quando o principal é de 1h. O preço
base é a abertura principal, com os custos configurados. Os períodos da estratégia
contam candles secundários; o contexto usa somente candles principais já fechados.

Há uma única intenção pendente. O primeiro sinal aceito fica vinculado à ordem;
sinais repetidos recebem `PENDING_PRIMARY_ORDER` e não duplicam compras/vendas.
Um sinal contrário cancela a intenção com `SIGNAL_CANCELLED_BY_OPPOSITE`.
Saídas de risco têm prioridade e não são canceladas por novas entradas. A ordem
é: bloqueio por perda diária, stop de proteção, alvo e liquidação final.
Uma saída de maior prioridade substitui a pendente; a anterior recebe
`RISK_EXIT_REPLACED` vinculado ao sinal original, e um novo sinal identifica
qual saída será executada. Repetições e riscos de menor prioridade não substituem
a ordem já pendente. Stops,
alvos e risco diário são avaliados em candles secundários fechados, mas também
aguardam a próxima abertura principal, sem preenchimento em extremos intrabar.
Ordens stop/limit só executam se o gatilho/limite for atendido nessa abertura;
caso contrário expiram. Não há execução fabricada quando falta uma abertura
principal posterior (`NO_FUTURE_PRIMARY_OPEN`).

No modo padrão, quando a liquidação final é solicitada, ela ocorre na última abertura principal
da amostra: a intenção é registrada no fechamento secundário anterior à abertura,
e não se aceitam novas entradas a partir dessa janela. Sem liquidação, a posição
final é mantida e marcada a mercado. Essa regra também vale no perfil comum e
nos recortes trimestrais.

Resultados históricos `SECONDARY_SIGNALS@1` / `SECONDARY_NEXT_OPEN@1` preservam a
execução na abertura secundária e continuam reproduzíveis. O worker escolhe o motor
pela versão salva; nenhuma migração ou reescrita de resultados é necessária. A
comparação de configurações não reutiliza resultados @1 como equivalentes aos novos
processamentos atuais @3. Interface e PDF distinguem os intervalos de sinais e execuções.

### Filtros de entrada

| Campo | Padrão | Limites e regra |
| --- | --- | --- |
| `context_period` | 20 | Inteiro de 2 a 500; média de fechamentos principais. Compra exige último fechamento principal acima da média e média sem queda quando há média anterior. |
| `confirmations` | 2 | Inteiro de 1 a 5; candles secundários consecutivos de alta, com fechamentos crescentes. |
| `cooldown_bars` | 3 | Inteiro de 0 a 1000; pausa entre candidatos de compra aceitos, contada em candles secundários. |
| `min_body_ratio` | `"0.25"` | String decimal de 0 a 1, com até oito casas; corpo mínimo em relação à amplitude do candle secundário. |

Compras com posição aberta e vendas sem posição são suprimidas. Os filtros de compra não
adiam as saídas nem as proteções do motor. São heurísticas configuráveis, sem otimização
automática ou comprovação de redução de perdas; a avaliação fora da amostra, incluindo
custos, continua necessária.

Cada processamento preserva fonte, hash, intervalo, filtros e versão do contrato.
Idempotência e comparação de configurações consideram essa seleção. O worker verifica o
snapshot e a fonte antes do cálculo. A seleção visual posterior da sessão não muda um
processamento salvo. Nos lotes trimestrais, a fonte é preservada e o aquecimento e o
contexto reiniciam em cada trimestre.

Ao abrir esse resultado, o secundário fica visível e exibe exclusivamente os sinais;
o principal mantém os marcadores de execução. O intervalo visual fica fixado pelo processamento. As execuções aparecem no
principal com sua posição temporal dentro da barra e `occurred_at_ms` preservado. As séries
de indicadores e patrimônio apresentadas no principal usam o último ponto de cada período;
o cálculo utiliza o relógio secundário. O PDF registra fonte, hash e filtros. Configurações
históricas inválidas não comprovam equivalência entre processamentos; a exportação ainda
preserva a identificação disponível da fonte e informa a indisponibilidade dos filtros.

O modo demonstração não simula esse novo cálculo: pedidos com `secondary_signals` recebem
HTTP 503 e exigem API e worker reais da aplicação.

## Contratos da API

Prefixo: `/api/v1`.

| Endpoint | Contrato |
| --- | --- |
| `POST /datasets` e `POST /datasets/binance` | Aquisição com deduplicação; sem alteração do formato Binance. |
| `GET /datasets?include_links=true` | Página de datasets acrescida de `secondary_source_ids` e `is_secondary`. Considera apenas vínculos entre conjuntos publicados, inclusive entre páginas diferentes; sem a opção, preserva o formato anterior. Os campos são calculados, não persistidos nos datasets. |
| `GET /datasets/{principal_id}/visual-sources` | `{"items":[...]}` com fontes publicadas vinculadas ao principal. |
| `POST /datasets/{principal_id}/visual-sources` | Recebe `dataset_id` e `reused` opcional; valida ativo, intervalos, sequência UTC e cobertura. É idempotente por par e preserva outros vínculos. A origem é registrada na criação e não é sobrescrita por repetição. |
| `GET /datasets/{principal_id}/visual-sources/{auxiliar_id}/usage` | Processamentos, sessões principais e campos `reused`, `shared` e `unlink_only`. |
| `DELETE /datasets/{principal_id}/visual-sources/{auxiliar_id}` | HTTP 204; remove só o vínculo quando `unlink_only` é verdadeiro, ou exclui o conjunto com proteção de referências. |
| `POST /sessions` | Aceita `visual_dataset_id` opcional e revalida a fonte. A seleção pertence à sessão; registros antigos sem seleção são tratados como `null`. |
| `POST /sessions/{session_id}/runs` | Aceita `secondary_signals` opcional. O servidor valida a fonte e registra o snapshot na política do processamento. |

Exemplo de sessão com fonte visual:

```json
{
  "name": "BTC com detalhe visual",
  "dataset_id": "principal_id",
  "visual_dataset_id": "auxiliar_id",
  "initial_cash": "1000",
  "fee_rate": "0.001"
}
```

Exemplo de processamento no intervalo secundário, usando uma fonte já vinculada:

```json
{
  "strategy_id": "SMA_CROSS@1",
  "parameters": {"short_window": 9, "long_window": 21},
  "secondary_signals": {
    "dataset_id": "auxiliar_id",
    "interval": "5m",
    "warmup_basis": "primary",
    "trend_filter": true,
    "confirmation_filter": true,
    "body_filter": true,
    "cooldown_filter": true,
    "context_period": 20,
    "confirmations": 2,
    "cooldown_bars": 3,
    "min_body_ratio": "0.25"
  }
}
```

A política registra `secondary_contract`, `secondary_signals` (string JSON serializada),
`secondary_dataset_id`, `secondary_content_hash` e `secondary_interval`. O contrato é
`SECONDARY_SIGNALS@3`; `engine_version` recebe esse sufixo, e `execution_policy` recebe
`PRIMARY_NEXT_OPEN@1`. `secondary_execution_interval` preserva o intervalo principal;
`secondary_pending_policy` e `secondary_end_policy` identificam as regras de intenção
pendente e liquidação final. O objeto do pedido e a string preservada na política têm formatos
diferentes intencionalmente.

IDs inexistentes retornam 404; incompatibilidades de fonte, OHLC, cobertura ou configuração
retornam 422 no envelope de validação existente. Exclusões físicas impedidas por uso
retornam 409 `DATASET_IN_USE`. Uma falha no worker é registrada no processamento; não se
converte em resposta 422 retroativa ao pedido já enfileirado. Falhas na aquisição secundária
não desfazem o principal; uma fonte publicada cujo vínculo falhe permanece na biblioteca.

## Persistência e compatibilidade da base

A coleção `visual_sources` mantém pares `main_id`/`auxiliary_id`, `_id` determinístico por
par, índices de consulta e a origem `reused`; vínculos novos também registram `linked_at`.
A escolha visual fica em `sessions.visual_dataset_id`; o vínculo de cálculo fica na
política de cada processamento. Verificações antes e depois da inserção, além da validação
no worker, protegem a fonte preservada.

**Não há migração obrigatória nem atualização retroativa dos resultados existentes.**
A inicialização cria índices de forma aditiva. Campos novos são gravados pelos fluxos que
os utilizam; registros antigos não recebem por suposição um intervalo de processamento ou
um hash secundário. A ausência de origem em vínculos antigos recebe tratamento conservador
na remoção. A anotação de vínculos da listagem é calculada pela API, sem novos campos no
registro persistido de cada dataset.

Carregue o código atualizado na API, no worker e na interface para utilizar o novo modo.
Excluir uma sessão não apaga datasets nem vínculos disponíveis para outras sessões.
O endpoint geral de exclusão de datasets conserva suas próprias verificações de referências;
remover um vínculo secundário é uma operação distinta.

## Organização e reprodução das verificações

A [refatoração de manutenção](refatoracao_v0.4.0.md#candles-secundários-e-snapshots-de-processamento--22122026)
descreve os módulos compartilhados. A [validação](validacao_candles_auxiliares.md) registra
os comandos executados, resultados e limitações. Os arquivos de referência da implementação
são `candlelab-web/src/secondarySignals.ts`, `src/datasetSources.ts`,
`candlelab-api/candlelab/domain/secondary_signals.py` e `secondary_snapshot.py`.

Para verificar a apresentação atual em instância isolada, inicie `yarn demo` em
`candlelab-web` e execute `scripts/validate-secondary-chart.cjs` com `CANDLELAB_WEB_URL`,
`PLAYWRIGHT_MODULE_PATH` e, se necessário, `CHROME_BIN`. O roteiro exige o banner de demo
e escreve capturas e `results.json` em `CANDLELAB_VISUAL_OUTPUT` (padrão
`/tmp/candlelab-secondary-visual`). O roteiro usa uma fixture sintética de resultado
concluído em 1m, verifica a ausência do gráfico antes desse resultado, o intervalo fixo
e o reload. Não calcula um processamento
secundário nem substitui a validação do motor pela API e pelo worker.


## Comparação controlada e aquecimento alinhado (`SECONDARY_SIGNALS@3`)

Novos processamentos usam `SECONDARY_SIGNALS@3`. O contrato mantém sinais no
secundário e execuções na próxima abertura principal. Por padrão, o aquecimento
explícito usa a duração do principal: `warmup_bars=240`, principal de 1h e fonte de
5m correspondem a 2.880 candles secundários. Em 1m, correspondem a 14.400. A
conversão é interna, após validar o número informado; o snapshot conserva o valor
original de 240. Os demais períodos dos indicadores continuam no secundário.

O checkbox **Alinhar aquecimento ao período principal** controla `warmup_basis`
(`primary`, padrão; ou `secondary`). Os filtros `trend_filter`,
`confirmation_filter`, `body_filter` e `cooldown_filter` são booleanos estritos e
podem ser desativados individualmente. Todos continuam habilitados por padrão;
não se escolhe uma configuração automaticamente pelo lucro de um histórico.
Desativar um filtro não desativa os controles de posição, custos ou risco.

A política preserva `secondary_warmup_basis`, `secondary_effective_warmup_bars`,
a configuração JSON completa e o contrato @3. O formulário, **Ver detalhes** em
**Comparar processamentos** e o PDF exibem essas escolhas. Configurações com outro aquecimento ou conjunto de
filtros não são reutilizadas como processamentos equivalentes.

Contratos @1 e @2 mantêm o aquecimento em candles secundários e todos os filtros
originais ativos ao serem reproduzidos. @1 executa no secundário; @2 mantém a
execução principal. Não há migração nem reescrita dos resultados salvos.

### Comparação local reproduzível

No repositório da API, o comando abaixo lê snapshots locais e produz somente
`comparison.json` e `comparison.md`, sem acessar o banco ou enfileirar resultados:

```bash
.venv/bin/python -m candlelab.compare_secondary \
  --primary-run referencia-principal.json \
  --secondary-run referencia-secundaria.json \
  --primary-candles candles-principais.json \
  --secondary-candles candles-secundarios.json \
  --output /tmp/candlelab-secondary-controlled
```

Cada referência deve conter `run` (resposta de `GET /runs/{id}`) e `session`
(resposta de `GET /sessions/{id}`). Os arquivos de candles contêm o array completo
de `items` de `GET /datasets/{id}/candles`, reunindo todas as páginas. O plano é
restrito a `TV_BAR_UP_DOWN@1`, custos nativos iguais, `keep_open` e aquecimento
explícito. O recorte temporal exige até 10.000 candles principais de aquecimento.

O plano fixo compara principal, contrato secundário @2, secundário alinhado,
remoção de cada filtro isoladamente e remoção dos quatro filtros. Separa 70% dos
candles posteriores ao aquecimento e verifica os 30% finais em carteiras novas,
com história anterior apenas para aquecimento e contexto. As configurações não
são ordenadas nem aplicadas pelo maior lucro. Dados já examinados constituem uma
verificação retrospectiva, não uma validação independente fora da amostra.

Na comparação de 23/12/2026 havia apenas 45 candles principais após o aquecimento
(31 no primeiro recorte e 14 no final). Aquecimento alinhado e somente o filtro de
tendência desativado produziram +119,61 USDT no período completo e +23,04 USDT no
recorte final, incluindo custos. A confirmação de alta permaneceu ativa. A amostra
pequena e já examinada não comprova rentabilidade em novos dados; o padrão não foi
alterado para adotar essa combinação.


O alinhamento aplica-se ao aquecimento global (`warmup_bars` dos parâmetros da
estratégia). Se a seleção não expõe esse aquecimento, o controle fica inativo;
aquecimentos dos componentes e períodos dos indicadores continuam no secundário.


## Contrato de sinais secundários @4 — 31/12/2026

Sem reação rápida, novos processamentos usam `SECONDARY_SIGNALS@4`. Os contratos `@1`, `@2` e `@3`
continuam reproduzíveis; não há migração nem reescrita dos resultados salvos.

- A pausa é o intervalo mínimo entre **compras executadas**, contado no tempo do
  intervalo secundário. O limite exato é permitido: 12 candles de 5m equivalem a
  60 minutos entre compras. Cancelamentos, gatilhos não alcançados e rejeições
  não iniciam nem reiniciam a pausa.
- Adições de posição são permitidas somente quando a estratégia declara essa
  capacidade (Greedy e DCA), respeitando caixa, orçamento e limites de risco.
  Sinais repetidos ainda não duplicam uma intenção já pendente.
- A identidade do pivô é congelada na ordem aceita. Com posição aberta, o pivô
  de saída fica elegível até o preenchimento, inclusive após expiração de uma
  ordem sem gatilho na abertura. Enquanto em caixa, permanece a regra nativa de
  invalidação do pivô de venda por toque. Saídas de risco atualizam a posição
  sem consumir o pivô de uma ordem de estratégia diferente.
- Sinais e saídas de risco continuam aguardando a próxima abertura principal.
  Stops exigem que essa abertura satisfaça o gatilho; não se usa o extremo futuro
  do candle principal. A liquidação final usa a última abertura principal.
- O alinhamento converte somente o aquecimento explícito. Períodos de médias,
  ATR e outros indicadores continuam contando candles da fonte escolhida.
- A cobertura e o OHLC agregado continuam obrigatórios. O volume base agregado
  também é validado, com tolerância absoluta de `0.00000001` por candle principal.

O resumo mantém `max_drawdown_pct` nos fechamentos secundários e inclui, para
`@4`, `max_drawdown_primary_pct` nos fechamentos principais. A série `equity`
continua adequada ao gráfico principal. A série completa é preservada em
`GET /api/v1/runs/{id}/series?kind=equity_secondary`, com a paginação usual.
O resumo financeiro permite baixar essa curva em CSV, sem arredondar os valores.
O histórico e o PDF descrevem a liquidação conforme a resolução efetiva do evento.

As novas regras podem mudar trades, exposição e lucro. Repetir comparações
relevantes em novas execuções, preservando os snapshots antigos; maior lucro em
uma grade histórica não comprova estabilidade nem rentabilidade futura.


## Custos e evidências da validação em 31/12/2026

O contrato comum de execução substitui custos, orçamento e proteções
correspondentes do perfil financeiro nativo, inclusive no modo secundário.
Comparações que pretendem isolar custos precisam preservar as demais regras.
Nesta rodada, 95 controles neutros reproduziram exatamente os resultados nativos;
Bar up/down, Greedy e Technical Ratings mantiveram seu motor financeiro e
receberam apenas o acréscimo de slippage no parâmetro nativo.

O estresse de 330 simulações não identificou falhas adicionais no motor.
A rentabilidade permaneceu sensível a custos e período. Os cenários de 5 e 10 bps
adicionais são testes fixos de sensibilidade, sem calibragem por liquidez histórica.
As condições reais de spread, impacto e latência não podem ser inferidas de OHLCV.

Consulte o [registro de validação](validacao_candles_auxiliares.md) e suas evidências.
A validação prospectiva depende de candles posteriores ao congelamento dos
parâmetros e permanece explicitamente pendente até esses dados existirem.


## Reação rápida opcional — SECONDARY_SIGNALS@5

| Opção | Sinal | Execução | Liquidação final, quando solicitada |
| --- | --- | --- | --- |
| Desmarcada (padrão @4) | Fechamento secundário | Próxima abertura principal | Última abertura principal |
| Marcada (@5) | Fechamento secundário | Próxima abertura secundária | Última abertura secundária |

Por exemplo, um candle de 5m que fecha às 10:14:59,999 pode gerar execução na
abertura secundária de 10:15:00, em vez de aguardar a próxima abertura de 1h.
Entradas, saídas e proteções agendadas seguem o relógio selecionado. Stop e alvo
continuam avaliados em candles secundários fechados; o contrato não executa em
extremos intrabar. Stop/limit exige condição satisfeita na abertura de execução,
caso contrário a ordem expira nessa oportunidade. Uma ordem sem abertura futura
não recebe preenchimento artificial.

O contexto permanece no principal fechado e a conversão de aquecimento continua
baseada no intervalo principal. Pausa entre compras executadas, adições permitidas,
pivôs, caixa e controles de risco mantêm as regras @4. A liquidação rápida e o
bloqueio de novas entradas na última abertura secundária também se aplicam ao
perfil comum e aos recortes trimestrais.

Na API, `secondary_signals.execute_on_secondary` é um booleano estrito, opcional,
com padrão `false`. O valor falso é omitido do snapshot para manter a representação
anterior. Com `true`, o snapshot recebe `SECONDARY_SIGNALS@5`,
`SECONDARY_NEXT_OPEN@1`, intervalo de execução secundário e
`LIQUIDATE_FINAL_SECONDARY_OPEN@1`. A API e o worker rejeitam snapshots incoerentes.
O relógio diferencia pedidos idempotentes e resultados equivalentes na interface.
Não há migração dos processamentos @1–@4.

Detalhes e PDF identificam o modo rápido e o intervalo efetivo. As guias de
execução no gráfico secundário e no PDF usam a ocorrência registrada. A curva
patrimonial detalhada e seu CSV permanecem disponíveis.

Os testes experimentais de comparação entre relógios usaram o mesmo horário
final principal para isolar o efeito da execução. O contrato @5 implementado usa
a última abertura secundária quando liquida; por isso os resultados finais
precisam ser calculados para a configuração efetivamente selecionada. O modo
rápido pode aumentar operações e custos e não garante maior lucro.
