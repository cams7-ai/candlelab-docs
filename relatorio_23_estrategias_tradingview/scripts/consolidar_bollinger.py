#!/usr/bin/env python3
"""Centraliza a apresentação dos exemplos Bollinger enquanto forem equivalentes."""
import gzip
import json
from pathlib import Path

R = Path(__file__).resolve().parents[1]
STEMS = {2: '02-bollinger-bands-strategy', 3: '03-bollinger-bands-strategy-directed'}


def read(path):
    p = R/path
    with (gzip.open(p, 'rt') if p.suffix == '.gz' else p.open()) as f:
        return json.load(f)


def verify_equivalence(overrides=None):
    """Impede que fichas com dados, políticas ou resultados diferentes sejam unidas."""
    sources = [read('fontes/02-bollinger-bands-sessao.json'), read('fontes/03-bollinger-directed-sessao.json')]
    keys = ('strategy_id', 'parameters', 'policy', 'initial_cash', 'fee_rate', 'dataset_snapshot', 'summary')
    same = all(sources[0][key] == sources[1][key] for key in keys)
    candles = [read(f'data/{stem}-klines-warmup-240.json') for stem in STEMS.values()]
    calcs = [(overrides or {}).get(k) or read(f'calculos/{stem}-warmup-240-completo.json.gz')
             for k, stem in STEMS.items()]
    same = same and candles[0] == candles[1] and calcs[0]['native_result'] == calcs[1]['native_result']
    same = same and all(calcs[0][key] == calcs[1][key] for key in ('orders', 'trades', 'equity', 'specific_parameters', 'execution_policy'))
    if not same:
        raise ValueError('As fichas 02 e 03 divergiram. Separe o conteúdo antes de publicar novos resultados.')


def consolidate(doc, overrides=None):
    verify_equivalence(overrides)
    start = doc.index('<a id="estrategia-02"></a>')
    middle = doc.index('<a id="estrategia-03"></a>')
    end = doc.index('<a id="estrategia-04"></a>')
    section = doc[start:middle]
    note = ('**Conteúdo comum às fichas 02 e 03:** esta ficha reúne regras, parâmetros, intervalos, resultados, gráfico '
            'e cálculos do exemplo atual de Bollinger. A [ficha 03](#estrategia-03) apresenta as diferenças de direção '
            'na referência e a compatibilidade do contrato, além dos processamentos e anexos próprios. '
            'A equivalência foi conferida nos dados, parâmetros, políticas de execução e resultados das duas sessões.\n\n')
    if note not in section:
        section = section.replace('### Ideia e regras de referência\n\n', note+'### Ideia e regras de referência\n\n', 1)
    source = read('fontes/03-bollinger-directed-sessao.json')
    analysis = read(source['analysis_snapshot'])
    stem = STEMS[3]
    complement = f'''<a id="estrategia-03"></a>
## 03 — Bollinger Bands strategy directed

**Complemento da [ficha 02 — Bollinger Bands strategy](#estrategia-02).** As regras de cálculo, parâmetros, intervalos, resultados e gráfico do exemplo atual estão centralizados na ficha 02. As duas sessões usam os mesmos candles, executor, parâmetros e políticas e produzem as mesmas operações e resultados. Essa equivalência vale para as configurações conferidas; mudanças nos dados, parâmetros ou execução exigem nova comparação. Os resultados das duas sessões não devem ser somados como se fossem uma carteira única.

### Direção e compatibilidade

Na referência, a variante directed acrescenta um seletor de direção:

- `direction=1`: permite somente posições compradas.
- `direction=-1`: permite somente posições vendidas.
- `direction=0`: permite ambos os lados.

Uma entrada contrária proibida pode encerrar a posição existente sem abrir a direção bloqueada. Por exemplo, um sinal vendedor poderia encerrar uma compra, mas não abrir um short quando `direction=1`. Essa restrição pode alterar os resultados em um ambiente que permita posições compradas e vendidas.

**Código para novas configurações no CandleLab:** `TV_BOLLINGER_STOP@1`. O executor canônico opera somente comprado Spot, não recebe `direction` e emite rótulos `TV_02_STOP_*`. Por isso, a restrição de direção não acrescenta operações nem modifica o resultado do exemplo atual em relação à ficha 02.

**Alias histórico:** `TV_BOLLINGER_DIRECTED_STOP@1` mantém `direction=1`, seu schema e seus rótulos próprios. Os valores `0` e `-1` acima descrevem a referência; não são configurações disponíveis nesse alias local.

### Processamentos e anexos próprios

O [backtest da ficha 03]({source['url']}) é a referência das suas operações. A [análise de Bollinger e SMA20]({analysis['url']}) confere os indicadores, sem ordens ou resultado financeiro; a SMA20 independente coincide com a média central de Bollinger. A sessão da ficha 03 continua rastreável pelos anexos abaixo, com o conteúdo comum centralizado na ficha 02.

- [Snapshot do backtest](fontes/03-bollinger-directed-sessao.json) e [parâmetros e política](calculos/{stem}-warmup-240-parametros.json).
- [Candles da sessão](data/{stem}-klines-warmup-240.json), [cálculos completos](calculos/{stem}-warmup-240-completo.json.gz) e [exemplo e séries em JSON](data/{stem}-warmup-240-exemplo.json).
- [Snapshot da análise](fontes/03-bollinger-directed-analise.json) e [bandas e SMA20 reproduzidas](calculos/{stem}-warmup-240-analise.json.gz).

Os anexos históricos da ficha 03 foram preservados com seus parâmetros de execução originais:

- [Parâmetros históricos](calculos/{stem}-parametros.json), [busca trimestral](calculos/{stem}-busca.json) e [sessão trimestral histórica](calculos/busca-trimestral/{stem}/2026Q4-completo.json.gz).
- [Teste contínuo histórico](calculos/{stem}-completo.json.gz), [operações](calculos/{stem}-operacoes.csv) e [patrimônio](calculos/{stem}-patrimonio.csv.gz).

[Fonte oficial da estratégia directed](https://www.tradingview.com/support/solutions/43000599826-bollinger-bands-strategy-directed/).

[Voltar ao índice](#indice)

'''
    return doc[:start]+section+complement+doc[end:]
