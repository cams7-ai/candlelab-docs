# Listas, parâmetros e exportação PDF

Atualizado em **26/12/2026**, para o código local do CandleLab **0.5.0**.
Este guia descreve a interface atual; não altera os resultados nem os contratos
dos processamentos já armazenados.

## Listas com Ver detalhes

As listas **Candles**, **Estratégias**, **Comparar processamentos** e
**Histórico de sinais e execuções** exibem um botão de expansão na linha.
Ao abrir outro detalhe, o painel anterior da mesma lista é fechado. Acionar
novamente o botão do painel aberto recolhe seu conteúdo. As listas são
independentes: abrir detalhes de um processamento não fecha os de um evento.
Os botões informam o estado expandido e podem ser acionados pelo teclado.

O painel ocupa a largura da lista e se adapta ao espaço disponível. A linha
selecionada usa verde; os detalhes expandidos usam azul acinzentado, com fundo
estável ao passar o mouse. Na lista de estratégias, a tabela de parâmetros,
as limitações e os dados necessários acompanham esse fundo.

### Estratégias

**Ver detalhes** permite consultar regras, categoria, disponibilidade de
composição livre, limitações, parâmetros padrão, tipos, limites e dados
necessários. Receitas mostram seus componentes e ajustes; configurações e
combinações salvas mostram os parâmetros e regras de compra/venda preservados,
incluindo grupos incorporados. Fontes externas têm instruções específicas.
O nome da estratégia continua abrindo sua página de detalhes.

### Comparar processamentos

As linhas de resultados concluídos reúnem, na coluna **Ações**, **Ver detalhes**,
**Exportar PDF** e **Excluir**. Análises também oferecem exportação CSV e JSON.
A coluna separada **Relatório** foi removida.

O painel expandido organiza contexto do processamento, parâmetros de entrada,
candles secundários e filtros e, quando presente, contrato comum de execução.
Os dados pertencem ao processamento daquela linha; abrir seus detalhes não
altera o processamento selecionado no gráfico. Nomes de arquivos auxiliares
são preservados, sem despejar o conteúdo JSON das observações na lista.

O botão **Parâmetros** e o painel lateral **Parâmetros efetivos** foram removidos
do detalhe da sessão. Consulte esses dados em **Ver detalhes**. A explicação
do limite diário de perda permanece junto dos parâmetros que usam essa proteção.

## Filtros secundários

Em **Novo processamento → Intervalos dos sinais e das execuções**, cada filtro
pode ser desativado individualmente. O campo numérico correspondente fica
desabilitado, com rótulo e valor em cinza, fundo acinzentado e cursor de
indisponibilidade. Seu valor continua preservado na configuração.

Em **Comparar processamentos → Ver detalhes**, aparece apenas um campo por filtro:

| Filtro | Quando ativado | Quando desativado |
| --- | --- | --- |
| Tendência do principal | **Período do contexto (candles principais)** e seu valor | **Filtro de tendência do principal: Desativado** |
| Confirmação | **Candles de confirmação** e seu valor | **Filtro de confirmação: Desativado** |
| Corpo mínimo | **Corpo mínimo / amplitude** e seu valor | **Filtro de corpo mínimo: Desativado** |
| Pausa | **Candles de pausa** e seu valor | **Pausa entre entradas: Desativado** |

O resumo agregado **Filtros de entrada** não é repetido no painel quando a
configuração pode ser interpretada. A linha mantém seu resumo compacto.
Configurações históricas inválidas continuam identificadas como indisponíveis;
não são substituídas por valores inventados.

A interface apresenta vírgula decimal, por exemplo **0,25**. O contrato JSON
preserva a representação decimal com ponto, como `"min_body_ratio": "0.25"`.
Alterações de apresentação não recalculam sinais, taxas ou patrimônio.

## Intervalos secundários disponíveis

O catálogo admite **1m, 3m, 5m, 15m e 30m** como secundários. A opção deve ser
anunciada pelo instrumento na API, ser menor que o principal e dividi-lo
exatamente. Na edição, intervalos já vinculados ficam fora das opções de cadastro.

| Intervalo principal | Secundários compatíveis, quando disponíveis no catálogo |
| --- | --- |
| 3m | 1m |
| 5m | 1m |
| 15m | 1m, 3m e 5m |
| 30m | 1m, 3m, 5m e 15m |
| 1h | 1m, 3m, 5m, 15m e 30m |

Cadastro, importação, vínculos, gráficos e processamento de sinais reconhecem
3m e 30m. A cobertura inclui o último candle principal completo. Com aquecimento
alinhado, 240 candles principais de 1h equivalem a 4.800 de 3m ou 480 de 30m.
O formulário não reconstrói candles menores a partir de candles maiores.

O carregamento do gráfico secundário consulta somente o período coberto pelos
candles principais, usando `from_ms` e `to_ms`, com paginação de até 1.000 itens.
Uma fonte mais extensa não precisa ser baixada por inteiro para essa visualização.
Essa otimização não muda o período de cálculo nem os resultados financeiros.

## Exportar PDF

Use **Detalhe da sessão → Comparar processamentos → Ações → Exportar PDF**.
O botão de captura **Exportar PDF** do topo do gráfico foi removido. Os registros
históricos que citam **Exportar PDF da visualização** descrevem a interface anterior.

O relatório usa a configuração preservada no processamento da linha exportada.
Na seção **Intervalos dos sinais e das execuções**, informa fonte e hash,
intervalos de sinais e execuções, contrato, base e quantidade efetiva de
aquecimento e filtros de tendência, confirmação, pausa e corpo mínimo.
Filtros desligados são identificados como desativados. Os rótulos e a representação
decimal do PDF podem diferir dos da tela; o valor preservado é o mesmo.
O gráfico secundário é incluído quando a fonte preservada é carregada e validada.

Os parâmetros da estratégia permanecem no relatório, inclusive sob o título
**Parâmetros efetivos**. A remoção do painel lateral não removeu esses dados do PDF.
Uma janela ativa recorta os gráficos conforme as regras de exportação existentes;
resumo financeiro e histórico de operações continuam integrais.

## Escopo das verificações

Consulte o [registro de validação de 26/12/2026](validacao_candles_auxiliares.md).
Os testes foram direcionados às alterações; não representam uma nova auditoria
matemática do catálogo nem uma nova execução integral das suítes.
