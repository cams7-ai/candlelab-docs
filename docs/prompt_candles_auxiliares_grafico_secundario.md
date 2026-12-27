# Prompt: candles auxiliares e gráfico secundário no CandleLab

> Registro da solicitação original do recurso visual. Os requisitos abaixo são preservados
> como histórico; consulte o [guia atual](candles_auxiliares.md) para edição, exclusão,
> controles compartilhados e processamento secundário opcional.

Implemente no CandleLab o carregamento opcional de candles auxiliares e sua exibição em um gráfico secundário na tela da sessão, preservando as funcionalidades existentes e seguindo boas práticas de UI/UX.

## 1. Análise antes da implementação

Antes de alterar o código, localize e analise os três projetos:

- `../candlelab-docs`: documentação funcional, arquitetura, contratos e decisões existentes.
- `../candlelab-web`: aquisição de candles, sessões, gráficos, validações e testes.
- `../candlelab-api`: endpoints, persistência, processamento, contratos e testes.

Confirme os caminhos reais no workspace; não presuma que as reticências representam um caminho literal. Leia as instruções dos respectivos `AGENTS.md` e identifique as dependências entre os projetos.

Mapeie o fluxo completo de aquisição, armazenamento, vínculo com sessões e visualização antes de implementar. Preserve as convenções e a arquitetura existentes.

## 2. Tela “Novos candles”

Adicione nas abas **“Buscar na Binance”** e **“Enviar JSON”** a opção **“Carregar candles para o gráfico secundário”**, desativada por padrão. Com a opção desativada, o comportamento atual deve permanecer igual.

Ao ativar:

- Permita selecionar **1m, 5m ou 15m**, desde que o intervalo auxiliar seja menor que o principal e compatível com ele.
- Utilize o mesmo ativo dos candles principais.
- Calcule automaticamente a cobertura auxiliar a partir dos candles principais efetivamente carregados, desde a abertura do primeiro até o fechamento do último.
- Mostre o período calculado e a quantidade estimada de candles auxiliares.
- Antes de carregar o principal, qualquer estimativa baseada nos campos do formulário deve ser identificada como preliminar.

Na aba **“Buscar na Binance”**, carregue os dois conjuntos no mesmo fluxo, respeitando os limites e a paginação existentes.

Na aba **“Enviar JSON”**, disponibilize um segundo campo de arquivo para os candles auxiliares. Valide formato, ativo, intervalo e cobertura temporal.

Não reconstrua candles menores a partir de candles maiores. O cálculo automático se refere ao período de cobertura e à quantidade necessária.

## 3. Validação, API e persistência

- Valide ordenação temporal, duplicidades, lacunas e compatibilidade entre os conjuntos.
- Utilize alinhamento em UTC e intervalos auxiliares que dividam exatamente o intervalo principal.
- Reaproveite conjuntos existentes quando forem compatíveis, preservando o comportamento atual de reutilização.
- Persista o vínculo necessário para recuperar os dados auxiliares ao abrir a sessão.
- Defina a localização desse vínculo conforme o modelo existente, evitando associações ambíguas quando um conjunto principal for reutilizado.
- Preserve a compatibilidade com conjuntos, sessões e clientes antigos.
- Faça migrações e alterações de contrato de forma retrocompatível, quando necessárias.
- Mostre andamento e resultado de cada carregamento separadamente.
- Se o auxiliar falhar, preserve o principal e permita tentar novamente apenas o auxiliar.
- Não apresente sucesso completo quando somente um conjunto tiver sido carregado.
- Considere os vínculos auxiliares nas regras de exclusão para evitar referências quebradas.
- Não substitua persistência por um vínculo temporário apenas no navegador.

## 4. Tela da sessão

Quando houver dados auxiliares vinculados, disponibilize um gráfico secundário abaixo do principal, com opção de expandir e recolher.

- Preserve os candles e os marcadores de **Compra/Venda** no principal.
- Disponibilize a exibição dos marcadores de **Sinal** no secundário.
- Torne essa separação opcional, preservando os controles e a apresentação padrão das sessões existentes.
- Sincronize a janela visível e a navegação por tempo, respeitando as diferentes resoluções e evitando ciclos de atualização.
- Preserve o horário original de cada evento. Quando necessário, associe visualmente o marcador ao candle auxiliar correspondente sem modificar o evento armazenado.
- Identifique claramente o ativo, o intervalo e a função de cada gráfico.
- Permita selecionar **1m, 5m ou 15m** somente quando houver dados disponíveis ou agregação válida a partir de candles menores completos.
- Não faça consultas externas silenciosas ao trocar o intervalo.
- Mantenha o principal funcional se os dados auxiliares estiverem indisponíveis.
- Evite que o carregamento ou a renderização do secundário bloqueiem a interação com o principal.

## 5. Usabilidade e UI/UX

Siga o padrão visual e os componentes existentes da aplicação.

- Use divulgação progressiva: mostre os campos auxiliares somente quando a opção estiver ativada.
- Agrupe claramente os dados principais e auxiliares, evitando campos repetidos para informações compartilhadas.
- Explique de forma breve que os auxiliares serão usados para visualização e que os sinais existentes não serão recalculados.
- Utilize rótulos claros e diferencie **intervalo dos candles** de **período de datas**.
- Apresente validações próximas aos campos, com mensagens que expliquem o problema e como corrigi-lo.
- Preserve os valores preenchidos após erros e evite submissões duplicadas.
- Diferencie visualmente os estados de carregamento, sucesso, falha parcial e indisponibilidade.
- Ofereça recuperação de erros sem exigir repetir etapas já concluídas.
- Garanta navegação por teclado, foco visível, associação entre rótulos e campos, contraste adequado e anúncios acessíveis de status.
- Não dependa apenas de cores para distinguir sinais, operações ou erros.
- Adapte o formulário e os gráficos a telas menores, evitando rolagem horizontal desnecessária.
- Mantenha dimensões e estados de carregamento estáveis para reduzir deslocamentos da interface.

## 6. Preservação do processamento

O escopo é **aquisição, vínculo e visualização dos dados**.

Não altere estratégias, parâmetros, horários dos sinais, regras de execução, custos, patrimônio ou resultados financeiros existentes.

Exibir sinais em candles menores não significa recalculá-los. O recálculo de sinais e o uso dos auxiliares no motor de execução permanecem fora do escopo.

Não associe automaticamente o vínculo visual ao `intrabar_dataset_id` do contrato de execução. Preserve o funcionamento atual dessa configuração.

## 7. Documentação

Atualize as documentações necessárias nos três projetos, conforme as mudanças efetivamente implementadas:

- Instruções de uso para aquisição pela Binance e por JSON.
- Comportamento do gráfico secundário e sua sincronização.
- Diferença entre visualização de sinais, recálculo e execução com intrabarras.
- Requisitos de compatibilidade, cobertura e agregação dos candles.
- Contratos da API, validações, respostas de erro e exemplos.
- Modelo de persistência, migrações e compatibilidade com registros antigos.
- Tratamento de falhas parciais, reutilização e exclusão dos conjuntos.

Mantenha a documentação alinhada ao comportamento entregue, sem apresentar funcionalidades futuras como disponíveis.

## 8. Verificação e critérios de aceite

Verifique:

- Fluxos atuais de Binance e JSON com a nova opção desativada.
- Carregamento principal e auxiliar nas duas origens.
- Cobertura completa do último candle principal e alinhamento UTC.
- Rejeição de arquivos incompatíveis, duplicidades e lacunas.
- Reutilização de conjuntos compatíveis.
- Falha parcial e nova tentativa somente do auxiliar.
- Recuperação do vínculo após recarregar a sessão.
- Funcionamento de sessões antigas e dos controles existentes.
- Regras de exclusão com vínculos auxiliares.
- Sincronização temporal e posicionamento dos sinais.
- Preservação dos resultados financeiros e das configurações de execução.
- Responsividade, navegação por teclado e clareza dos estados da interface.

Execute os testes relevantes do frontend e da API, o build e as verificações de documentação disponíveis. Acrescente testes para os novos comportamentos e riscos de regressão.

Conclua a implementação nos projetos necessários. Ao finalizar, informe as alterações, as documentações atualizadas, as verificações executadas e eventuais limitações ou impedimentos.
