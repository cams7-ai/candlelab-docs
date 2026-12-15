#!/usr/bin/env python3
"""Confere alinhamento, caixa, seleção e texto dos exemplos recalculados."""
from pathlib import Path
import gzip
import hashlib
import json
import math
import re
from consolidar_bollinger import verify_equivalence

R = Path(__file__).resolve().parents[1]


def read(path):
    p = R/path
    with (gzip.open(p, 'rt') if p.suffix == '.gz' else p.open()) as f:
        return json.load(f)


def close(a, b):
    assert math.isclose(a, b, rel_tol=1e-9, abs_tol=1e-7), (a, b)


def main():
    doc = (R/'relatorio_23_estrategias_tradingview.md').read_text()
    rows = read('calculos/resumo_exemplos_warmup_240.json')
    assert len(rows) == 23
    for row in rows:
        kl = read(row['input_file'])
        example = read(row['example_file'])
        calc = read(row['calculation_file'])
        n = len(kl)
        assert example['klines_file'] == Path(row['input_file']).name
        assert example['input_sha256'] == calc['input_sha256'] == hashlib.sha256((R/row['input_file']).read_bytes()).hexdigest()
        assert all(y[0]-x[0] == 3600000 for x, y in zip(kl, kl[1:]))
        assert example['local_bar_indices'] == list(range(n))
        assert example['window']['visible_segments'] == [{'start': 0, 'end_exclusive': n}]
        assert all(len(v) == n for v in example['indicator_series'].values())
        assert len(calc['equity']) == n
        assert all(e[5] == (i >= 240) for i, e in enumerate(calc['equity']))
        initial_cash = example['initial_cash_usdt']
        cash = initial_cash
        qty = 0.
        for order in calc['orders']:
            t = order['bar_index']
            assert 240 <= t < n
            if order['signal_index'] is not None:
                if order.get('cancellation_at_end'):
                    assert order['status'] == 'skipped' and order['reason'] in ('NO_FUTURE_BAR', 'NO_FUTURE_OPEN')
                    assert order['signal_index'] == t == n-1
                    assert order['valid_open_time_ms'] == kl[-1][0]+3600000
                    assert order['occurred_at_ms'] == kl[-1][6]
                else:
                    assert 0 <= order['signal_index'] < t
            if order['status'] != 'filled':
                continue
            gross = order['execution_price']*order['quantity_btc']
            close(order['fee_usdt'], gross*.001)
            if order['side'] == 'buy':
                cash -= gross+order['fee_usdt']
                qty += order['quantity_btc']
            else:
                cash += gross-order['fee_usdt']
                qty -= order['quantity_btc']
            assert cash >= -1e-7 and qty >= -1e-7
        expected_qty = float(calc.get('native_result', {}).get('summary', {}).get('final_position_qty', 0))
        close(qty, expected_qty)
        close(cash+qty*float(kl[-1][4]), row['final_equity_usdt'])
        close(row['net_return_pct'], 100*(row['final_equity_usdt']/initial_cash-1))
        if expected_qty:
            position = calc['open_position']
            close(position['quantity_btc'], qty)
            close(position['market_value_usdt'], qty*float(kl[-1][4]))
            close(position['unrealized_pnl_usdt'], position['market_value_usdt']-position['total_cost_usdt'])
            assert not row['last_open_position_liquidated_for_accounting']
        natural = [t for t in calc['trades'] if not t['forced_exit']]
        wins = [t for t in natural if t['pnl_net_usdt'] > 1e-8]
        assert len(natural) == row['natural_closed_trades']
        assert len(wins) == row['winning_natural_trades']
        for trade in calc['trades']:
            assert 240 <= trade['entry_index'] <= trade['exit_index'] < n
            close(trade['pnl_net_usdt'], trade['net_proceeds_usdt']-trade['total_cost_usdt'])
            close(trade['return_on_cost_pct'], 100*trade['pnl_net_usdt']/trade['total_cost_usdt'])
        selected = max(wins, key=lambda t: t['exit_index']) if wins else None
        assert selected == example['selected_trade'] == row['selected_latest_profitable_trade']
        assert calc['summary'] == example['summary']
        if 'native_result' in calc:
            params = read(row['calculation_file'].replace('-completo.json.gz', '-parametros.json'))
            source = read(params['source_snapshot'])
            native = calc['native_result']
            close(initial_cash, float(source['initial_cash']))
            close(initial_cash, float(native['summary']['initial_cash']))
            close(cash, float(native['summary']['final_cash']))
            close(sum(t['pnl_net_usdt'] for t in calc['trades']), float(native['summary']['realized_pnl']))
            close(row['final_equity_usdt']-initial_cash,
                  float(native['summary']['realized_pnl'])+float(native['summary']['unrealized_pnl']))
            assert len(calc['trades']) == native['summary']['closed_trades']
            if expected_qty:
                close(calc['open_position']['total_cost_usdt'], float(native['ledger'][-1]['cost_basis_after']))
                assert example['open_position'] == calc['open_position']
            assert calc['source_run_id'] == example['source_run_id'] == source['id']
            assert calc['specific_parameters'] == example['parameters'] == params['parameters'] == source['parameters']
            assert calc['execution_policy'] == params['policy'] == source['policy']
            assert native['summary'] == source['summary']
            assert len(native['events']) == len(source['events'])
            for actual, expected in zip(native['events'], source['events']):
                public = {key: value for key, value in actual.items()
                          if key != 'evaluation_index' and value is not None}
                assert public == {key: value for key, value in expected.items() if value is not None}
            assert len(native['equity']) == len(native['indicators']) == n
            for i, (point, indicator) in enumerate(zip(native['equity'], native['indicators'])):
                assert point['open_time_ms'] == indicator['open_time_ms'] == kl[i][0]
                close(float(point['equity']), calc['equity'][i][3])
                for key, values in example['indicator_series'].items():
                    expected = indicator['values'][key]
                    assert values[i] == (None if expected is None else float(expected))
            close(float(source['summary']['final_equity']), row['final_equity_usdt'])
            close(float(source['summary']['return_pct']), row['net_return_pct'])
            close(-float(source['summary']['max_drawdown_pct']), row['max_drawdown_pct'])
            if row['strategy_id'] in (7, 12):
                from decimal import Decimal
                derived = calc['derived_patterns']
                assert example['pattern_series'] == derived
                pattern_key = 'inside' if row['strategy_id'] == 7 else 'outside'
                assert len(derived[pattern_key]) == len(derived['direction']) == n
                for i, (bar, evaluation) in enumerate(zip(kl, native['evaluations'])):
                    if pattern_key == 'inside':
                        matched = i > 0 and Decimal(bar[2]) < Decimal(kl[i-1][2]) and Decimal(bar[3]) > Decimal(kl[i-1][3])
                    else:
                        matched = i > 0 and Decimal(bar[2]) > Decimal(kl[i-1][2]) and Decimal(bar[3]) < Decimal(kl[i-1][3])
                    direction = (1 if Decimal(bar[4]) > Decimal(bar[1]) else -1 if Decimal(bar[4]) < Decimal(bar[1]) else 0) if matched else 0
                    assert derived[pattern_key][i] == matched and derived['direction'][i] == direction
                    expected_side = ('BUY' if direction == 1 else 'SELL' if direction == -1 else None) if evaluation['ready'] else None
                    assert evaluation['side'] == expected_side
                    assert native['indicators'][i]['values'] == {}
            if 'analysis_file' in calc:
                analysis = read(calc['analysis_file'])
                analysis_source = read(analysis['source_snapshot'])
                points = analysis['native_result']
                assert analysis['input_file'] == row['input_file']
                assert analysis['input_sha256'] == calc['input_sha256']
                assert calc['source_analysis_run_id'] == example['source_analysis_run_id'] == analysis_source['id']
                assert example['analysis_file'] == '../'+calc['analysis_file']
                assert analysis_source['session_id'] == source['session_id']
                assert analysis_source['dataset_snapshot'] == source['dataset_snapshot']
                assert points['summary'] is analysis_source['summary'] is None
                assert not any(points[key] for key in ('events', 'equity', 'ledger', 'evaluations'))
                assert len(points['indicators']) == n
                assert points['indicators'] == analysis_source['indicators']
                comparison = analysis.get('series_comparison')
                if comparison:
                    from decimal import Decimal, localcontext
                    assert row['strategy_id'] in (8, 9)
                    assert comparison['absolute_tolerance'] == '1e-24'
                    differences = {key: Decimal(0) for key in analysis['series_mapping']}
                for actual, reference in zip(native['indicators'], points['indicators']):
                    assert actual['open_time_ms'] == reference['open_time_ms']
                    values = reference['values']
                    if 'series_mapping' in analysis:
                        if comparison:
                            with localcontext() as context:
                                context.prec = 120
                                for key, alias in analysis['series_mapping'].items():
                                    left, right = actual['values'][key], values[alias]
                                    assert (left is None) == (right is None)
                                    if left is not None:
                                        difference = abs(Decimal(left)-Decimal(right))
                                        assert difference <= Decimal(comparison['absolute_tolerance'])
                                        differences[key] = max(differences[key], difference)
                        else:
                            mapped = {key: values[value] for key, value in analysis['series_mapping'].items()}
                            if row['strategy_id'] == 11:
                                assert analysis['series_mapping'] == {'sma': 'indicador_1__value'}
                                assert set(actual['values']) == {'sma', 'above_count', 'below_count'}
                                assert actual['values']['sma'] == mapped['sma']
                            elif row['strategy_id'] == 15:
                                assert analysis['series_mapping'] == {'pivot_high': 'indicador_1__high', 'pivot_low': 'indicador_1__low'}
                                assert set(actual['values']) == {'pivot_high', 'pivot_low', 'pivot_buy_stop', 'pivot_sell_stop'}
                                assert {key: actual['values'][key] for key in mapped} == mapped
                            elif row['strategy_id'] == 17:
                                assert set(mapped) == {'adx', 'plus_di', 'minus_di', 'range_upper', 'range_lower'}
                                assert set(actual['values']) == set(mapped)|{'box_upper', 'box_lower'}
                                assert {key: actual['values'][key] for key in mapped} == mapped
                            elif row['strategy_id'] == 23:
                                assert analysis['series_mapping'] == {'true_range_mean': 'indicador_1__value'}
                                assert set(actual['values']) == {'true_range_mean', 'expansion_upper', 'expansion_lower'}
                                assert actual['values']['true_range_mean'] == mapped['true_range_mean']
                            elif row['strategy_id'] == 21:
                                assert analysis['series_mapping'] == {'rating': 'indicador_1__rating', 'atr': 'indicador_2__value'}
                                assert set(actual['values']) == {'rating', 'atr', 'entry_atr', 'protective_stop', 'trailing_stop'}
                                assert {key: actual['values'][key] for key in mapped} == mapped
                            else:
                                assert actual['values'] == mapped
                    else:
                        assert actual['values'] == {'sma': values['indicador_1__mean'],
                                                   'bollinger_lower': values['indicador_1__lower'],
                                                   'bollinger_upper': values['indicador_1__upper']}
                        assert values['indicador_2__value'] == values['indicador_1__mean']
                if comparison:
                    assert differences == {key: Decimal(value) for key, value in comparison['max_abs_difference'].items()}
                    if row['strategy_id'] == 8:
                        assert differences['atr'] == 0
                if row['strategy_id'] == 23:
                    from decimal import Decimal, localcontext
                    ranges = []
                    period = source['parameters']['period']
                    with localcontext() as context:
                        context.prec = 50
                        for i, point in enumerate(native['indicators']):
                            high, low, closing = map(Decimal, (kl[i][2], kl[i][3], kl[i][4]))
                            tr = high-low if i == 0 else max(high-low, abs(high-Decimal(kl[i-1][4])), abs(low-Decimal(kl[i-1][4])))
                            ranges.append(tr)
                            mean = sum(ranges[-period:])/period if i >= period-1 else None
                            width = mean*Decimal(source['parameters']['multiplier']) if mean is not None else None
                            expected = {'true_range_mean': mean, 'expansion_upper': closing+width if width is not None else None,
                                        'expansion_lower': closing-width if width is not None else None}
                            assert {key: None if value is None else Decimal(value) for key, value in point['values'].items()} == expected
                    positions = {c[0]: i for i, c in enumerate(kl)}
                    events = {e['id']: e for e in native['events']}
                    for event in native['events']:
                        i = positions[event['open_time_ms']]
                        if event['kind'] == 'signal':
                            key = 'expansion_upper' if event['side'] == 'BUY' else 'expansion_lower'
                            assert Decimal(event['trigger_price']) == Decimal(native['indicators'][i]['values'][key])
                            assert event['valid_open_time_ms'] == kl[i][0]+3600000
                        elif event['kind'] == 'fill':
                            signal = events[event['signal_id']]
                            assert i == positions[signal['open_time_ms']]+1
                            trigger, opening = Decimal(signal['trigger_price']), Decimal(kl[i][1])
                            if event['side'] == 'BUY':
                                assert Decimal(kl[i][2]) >= trigger
                                price = max(opening, trigger)
                            else:
                                assert Decimal(kl[i][3]) <= trigger
                                price = min(opening, trigger)
                            assert Decimal(event['price']) == price
                    ambiguous = [o for o in calc['orders'] if o['reason'] == 'AMBIGUOUS_STOP_BAR']
                    assert len(ambiguous) == row['ambiguous_bars'] == 1
                    for order in ambiguous:
                        i, j = order['bar_index'], order['signal_index']
                        levels = native['indicators'][j]['values']
                        assert order['side'] == 'buy' and order['status'] == 'skipped'
                        assert Decimal(kl[i][2]) >= Decimal(levels['expansion_upper'])
                        assert Decimal(kl[i][3]) <= Decimal(levels['expansion_lower'])
                if row['strategy_id'] == 9:
                    from decimal import Decimal
                    hist = native['indicators']
                    for i, evaluation in enumerate(native['evaluations']):
                        current = Decimal(hist[i]['values']['macd_histogram'])
                        previous = Decimal(hist[i-1]['values']['macd_histogram']) if i else None
                        expected = None
                        if evaluation['ready'] and previous is not None:
                            expected = 'BUY' if current > 0 and previous <= 0 else 'SELL' if current < 0 and previous >= 0 else None
                        assert evaluation['side'] == expected
                if row['strategy_id'] in (14, 15):
                    from decimal import Decimal
                    left, right = source['parameters']['left'], source['parameters']['right']
                    for i, point in enumerate(native['indicators']):
                        high = low = origin = None
                        if i >= left+right:
                            window = kl[i-left-right:i+1]
                            pivot = kl[i-right]
                            high = pivot[2] if Decimal(pivot[2]) == max(Decimal(c[2]) for c in window) else None
                            low = pivot[3] if Decimal(pivot[3]) == min(Decimal(c[3]) for c in window) else None
                            if high is not None or low is not None:
                                origin = pivot[0]
                        values = point['values']
                        assert (None if values['pivot_high'] is None else Decimal(values['pivot_high'])) == (None if high is None else Decimal(high))
                        assert (None if values['pivot_low'] is None else Decimal(values['pivot_low'])) == (None if low is None else Decimal(low))
                        timestamp = points['indicators'][i]['values']['indicador_1__pivot_time_ms']
                        assert (None if timestamp is None else Decimal(timestamp)) == origin
                        if row['strategy_id'] == 14:
                            evaluation = native['evaluations'][i]
                            expected = None
                            if evaluation['ready']:
                                if high is not None and low is not None:
                                    expected = 'SELL' if calc['equity'][i][2] > 0 else 'BUY'
                                else:
                                    expected = 'SELL' if high is not None else 'BUY' if low is not None else None
                            assert evaluation['side'] == expected
                if row['strategy_id'] == 15:
                    from decimal import Decimal
                    tick = Decimal(source['parameters']['tick'])
                    levels = {'BUY': None, 'SELL': None}
                    tokens = {'BUY': None, 'SELL': None}
                    token_by_bar = []
                    for i, point in enumerate(native['indicators']):
                        values = point['values']
                        for side, key, stop in [('BUY', 'pivot_high', 'pivot_buy_stop'), ('SELL', 'pivot_low', 'pivot_sell_stop')]:
                            if values[key] is not None:
                                levels[side] = Decimal(values[key])+(tick if side == 'BUY' else -tick)
                                tokens[side] = i
                            assert (None if values[stop] is None else Decimal(values[stop])) == levels[side]
                        token_by_bar.append(dict(tokens))
                    positions = {c[0]: i for i, c in enumerate(kl)}
                    events = {e['id']: e for e in native['events']}
                    activated = set()
                    for event in native['events']:
                        if event['kind'] == 'signal':
                            i = positions[event['open_time_ms']]
                            key = 'pivot_buy_stop' if event['side'] == 'BUY' else 'pivot_sell_stop'
                            assert Decimal(event['trigger_price']) == Decimal(native['indicators'][i]['values'][key])
                            assert event['valid_open_time_ms'] == event['open_time_ms']+3600000
                        if event['kind'] != 'fill':
                            continue
                        signal = events[event['signal_id']]
                        i, j = positions[event['open_time_ms']], positions[signal['open_time_ms']]
                        assert i == j+1 and event['valid_open_time_ms'] == signal['valid_open_time_ms']
                        token = (event['side'], token_by_bar[j][event['side']])
                        assert token[1] is not None and token not in activated
                        activated.add(token)
                        trigger, opening = Decimal(signal['trigger_price']), Decimal(kl[i][1])
                        if event['side'] == 'BUY':
                            assert Decimal(kl[i][2]) >= trigger
                            price = max(opening, trigger)
                        else:
                            assert Decimal(kl[i][3]) <= trigger
                            price = min(opening, trigger)
                        assert Decimal(event['price']) == price
                if row['strategy_id'] == 13:
                    from decimal import Decimal
                    assert analysis['series_mapping'] == {'sar': 'indicador_1__value'}
                    assert points['indicators'][0]['values']['indicador_1__state'] == '1'
                    assert Decimal(native['indicators'][0]['values']['sar']) == Decimal(kl[0][3])
                    for i, evaluation in enumerate(native['evaluations']):
                        state = Decimal(points['indicators'][i]['values']['indicador_1__state'])
                        assert state in (-1, 1)
                        expected = None
                        if evaluation['ready'] and i:
                            closing, old_close = Decimal(kl[i][4]), Decimal(kl[i-1][4])
                            sar = Decimal(native['indicators'][i]['values']['sar'])
                            old_sar = Decimal(native['indicators'][i-1]['values']['sar'])
                            expected = 'BUY' if closing > sar and old_close <= old_sar else 'SELL' if closing < sar and old_close >= old_sar else None
                        assert evaluation['side'] == expected
                if row['strategy_id'] == 11:
                    from decimal import Decimal
                    above = below = 0
                    confirmations = source['parameters']['confirmations']
                    for i, point in enumerate(native['indicators']):
                        values = point['values']
                        sma = None if values['sma'] is None else Decimal(values['sma'])
                        closing = Decimal(kl[i][4])
                        above = above+1 if sma is not None and closing > sma else 0
                        below = below+1 if sma is not None and closing < sma else 0
                        assert Decimal(values['above_count']) == above
                        assert Decimal(values['below_count']) == below
                        evaluation = native['evaluations'][i]
                        expected = ('BUY' if above >= confirmations else 'SELL' if below >= confirmations else None) if evaluation['ready'] else None
                        assert evaluation['side'] == expected
                if row['strategy_id'] == 10:
                    from decimal import Decimal
                    period = source['parameters']['period']
                    tick = Decimal(source['parameters']['tick'])
                    for i, point in enumerate(native['indicators']):
                        momentum = Decimal(kl[i][4])-Decimal(kl[i-period][4]) if i >= period else None
                        previous = Decimal(kl[i-1][4])-Decimal(kl[i-1-period][4]) if i > period else None
                        acceleration = momentum-previous if previous is not None else None
                        values = point['values']
                        assert (None if values['momentum'] is None else Decimal(values['momentum'])) == momentum
                        assert (None if values['acceleration'] is None else Decimal(values['acceleration'])) == acceleration
                    positions = {c[0]: i for i, c in enumerate(kl)}
                    for event in native['events']:
                        if event['kind'] != 'signal':
                            continue
                        i = positions[event['open_time_ms']]
                        values = native['indicators'][i]['values']
                        momentum, acceleration = Decimal(values['momentum']), Decimal(values['acceleration'])
                        buy = event['side'] == 'BUY'
                        assert (momentum > 0 and acceleration > 0) if buy else (momentum < 0 and acceleration < 0)
                        trigger = Decimal(kl[i][2])+tick if buy else Decimal(kl[i][3])-tick
                        assert Decimal(event['trigger_price']) == trigger
                        assert event['valid_open_time_ms'] == event['open_time_ms']+3600000
                if row['strategy_id'] == 22:
                    from decimal import Decimal, localcontext
                    previous_fast = previous_slow = None
                    for i, point in enumerate(native['indicators']):
                        values = point['values']
                        current = {}
                        with localcontext() as context:
                            context.prec = 50
                            for key, parameter in [('sma_short', 'short_window'), ('sma_long', 'long_window')]:
                                period = source['parameters'][parameter]
                                expected = sum(Decimal(c[4]) for c in kl[i-period+1:i+1])/period if i >= period-1 else None
                                actual = None if values[key] is None else Decimal(values[key])
                                assert actual == expected
                                current[key] = actual
                        fast, slow = current['sma_short'], current['sma_long']
                        crossing = None
                        if fast is not None and slow is not None:
                            crossing = 0
                            if previous_fast is not None and previous_slow is not None:
                                crossing = 1 if fast > slow and previous_fast <= previous_slow else -1 if fast < slow and previous_fast >= previous_slow else 0
                        flag = points['indicators'][i]['values']['indicador_1__crossing']
                        assert (None if flag is None else Decimal(flag)) == crossing
                        evaluation = native['evaluations'][i]
                        expected_side = ('BUY' if crossing == 1 else 'SELL' if crossing == -1 else None) if evaluation['ready'] else None
                        assert evaluation['side'] == expected_side
                        previous_fast, previous_slow = fast, slow
                    positions = {c[0]: i for i, c in enumerate(kl)}
                    events = {e['id']: e for e in native['events']}
                    for event in native['events']:
                        if event['kind'] != 'fill':
                            continue
                        i = positions[event['open_time_ms']]
                        assert i == positions[events[event['signal_id']]['open_time_ms']]+1
                        assert Decimal(event['price']) == Decimal(kl[i][1])
                if row['strategy_id'] == 21:
                    from decimal import Decimal, localcontext
                    assert source['strategy_id'] == 'TV_TECHNICAL_RATINGS@2'
                    configuration = json.loads(analysis_source['parameters']['indicators_json'])['indicators']
                    assert configuration[0]['indicator_id'] == 'TECHNICAL_RATINGS@3'
                    assert configuration[0]['parameters'] == {'group': 'all', 'ma_rules': 'confirmed_cloud'}
                    assert configuration[1]['indicator_id'] == 'ATR@2'
                    params = source['parameters']
                    threshold_buy, threshold_sell = Decimal(params['buy_threshold']), Decimal(params['sell_threshold'])
                    events = {e['id']: e for e in native['events']}
                    positions = {c[0]: i for i, c in enumerate(kl)}
                    fills = [e for e in native['events'] if e['kind'] == 'fill']
                    current_buy = None
                    by_bar = {}
                    for fill in fills:
                        by_bar.setdefault(positions[fill['open_time_ms']], []).append(fill)
                    for i, point in enumerate(native['indicators']):
                        for fill in by_bar.get(i, []):
                            current_buy = fill if fill['side'] == 'BUY' else None
                        values = point['values']
                        score = None if values['rating'] is None else Decimal(values['rating'])
                        assert score is None or -1 <= score <= 1
                        evaluation = native['evaluations'][i]
                        expected = ('SELL' if score < threshold_sell else 'BUY' if score > threshold_buy else None) if evaluation['ready'] else None
                        assert evaluation['side'] == expected
                        if calc['equity'][i][2] == 0:
                            assert all(values[key] is None for key in ('entry_atr', 'protective_stop', 'trailing_stop'))
                            continue
                        assert current_buy is not None
                        start = positions[current_buy['open_time_ms']]
                        signal_bar = positions[events[current_buy['signal_id']]['open_time_ms']]
                        frozen = Decimal(native['indicators'][signal_bar]['values']['atr'])
                        assert Decimal(values['entry_atr']) == frozen
                        with localcontext() as context:
                            context.prec = 50
                            entry = Decimal(current_buy['price'])
                            initial = entry-Decimal(params['stop_atr'])*frozen
                            peak = max(entry, max(Decimal(c[2]) for c in kl[start:i+1]))
                            trailing = peak-Decimal(params['trail_distance_atr'])*frozen if peak >= entry+Decimal(params['trail_activation_atr'])*frozen else None
                            assert (None if values['trailing_stop'] is None else Decimal(values['trailing_stop'])) == trailing
                            assert Decimal(values['protective_stop']) == (max(initial, trailing) if trailing is not None else initial)
                    with localcontext() as context:
                        context.prec = 120
                        cash = Decimal(source['initial_cash'])
                        step, fee = Decimal(source['policy']['quantity_step']), Decimal(source['fee_rate'])
                        slip = Decimal(source['policy']['slippage'])
                        for fill in fills:
                            i = positions[fill['open_time_ms']]
                            opening = Decimal(kl[i][1])
                            gross, charge = Decimal(fill['gross']), Decimal(fill['fee'])
                            assert Decimal(fill['quantity']) % step == 0
                            if fill['side'] == 'BUY':
                                assert i == positions[events[fill['signal_id']]['open_time_ms']]+1
                                assert Decimal(fill['price']) == opening*(1+slip)
                                budget = cash*Decimal(params['allocation_pct'])/100
                                assert gross >= Decimal(params['min_notional'])
                                assert 0 <= budget-gross-charge < step*Decimal(fill['price'])*(1+fee)
                                cash -= gross+charge
                            else:
                                assert fill['reason'] == 'PROTECTIVE_STOP_GAP' and fill['time_resolution'] == 'OPEN'
                                assert opening <= Decimal(fill['trigger_price'])
                                assert events[fill['signal_id']]['valid_open_time_ms'] <= fill['open_time_ms']
                                assert Decimal(fill['price']) == opening*(1-slip)
                                cash += gross-charge
                        assert cash == Decimal(native['summary']['final_cash'])
                if row['strategy_id'] == 20:
                    from decimal import Decimal
                    first_state = True
                    for i, point in enumerate(native['indicators']):
                        values = point['values']
                        state = None if values['supertrend_state'] is None else Decimal(values['supertrend_state'])
                        complementary = points['indicators'][i]['values']
                        if state is None:
                            assert values['supertrend'] is values['atr'] is None
                            assert complementary['indicador_1__upper'] is complementary['indicador_1__lower'] is None
                        else:
                            assert state in (-1, 1) and Decimal(values['atr']) >= 0
                            if first_state:
                                assert state == -1
                                first_state = False
                            band = 'indicador_1__lower' if state == 1 else 'indicador_1__upper'
                            assert Decimal(values['supertrend']) == Decimal(complementary[band])
                        old = native['indicators'][i-1]['values']['supertrend_state'] if i else None
                        previous = None if old is None else Decimal(old)
                        expected = None
                        evaluation = native['evaluations'][i]
                        if evaluation['ready']:
                            expected = 'BUY' if state == 1 and previous == -1 else 'SELL' if state == -1 and previous == 1 else None
                        assert evaluation['side'] == expected
                    positions = {c[0]: i for i, c in enumerate(kl)}
                    events = {e['id']: e for e in native['events']}
                    for event in native['events']:
                        if event['kind'] != 'fill':
                            continue
                        i = positions[event['open_time_ms']]
                        assert i == positions[events[event['signal_id']]['open_time_ms']]+1
                        assert Decimal(event['price']) == Decimal(kl[i][1])
                if row['strategy_id'] == 19:
                    from decimal import Decimal
                    oversold, overbought = Decimal(source['parameters']['oversold']), Decimal(source['parameters']['overbought'])
                    for i, point in enumerate(native['indicators']):
                        values = point['values']
                        current = [None if values[key] is None else Decimal(values[key]) for key in ('stoch_k', 'stoch_d')]
                        for value in current:
                            assert value is None or 0 <= value <= 100
                        raw = points['indicators'][i]['values']['indicador_1__raw']
                        assert raw is None or 0 <= Decimal(raw) <= 100
                        old = native['indicators'][i-1]['values'] if i else {}
                        previous = [None if old.get(key) is None else Decimal(old[key]) for key in ('stoch_k', 'stoch_d')]
                        expected = None
                        evaluation = native['evaluations'][i]
                        if evaluation['ready'] and all(value is not None for value in current+previous):
                            k, d = current
                            old_k, old_d = previous
                            buy = k > d and old_k <= old_d and k < oversold
                            sell = k < d and old_k >= old_d and k > overbought
                            expected = 'SELL' if sell else 'BUY' if buy else None
                        assert evaluation['side'] == expected
                    positions = {c[0]: i for i, c in enumerate(kl)}
                    events = {e['id']: e for e in native['events']}
                    for event in native['events']:
                        if event['kind'] != 'fill':
                            continue
                        i = positions[event['open_time_ms']]
                        assert i == positions[events[event['signal_id']]['open_time_ms']]+1
                        assert Decimal(event['price']) == Decimal(kl[i][1])
                if row['strategy_id'] == 18:
                    from decimal import Decimal
                    oversold, overbought = Decimal(source['parameters']['oversold']), Decimal(source['parameters']['overbought'])
                    for i, point in enumerate(native['indicators']):
                        value = point['values']['rsi']
                        current = None if value is None else Decimal(value)
                        if current is not None:
                            assert 0 <= current <= 100
                        old = native['indicators'][i-1]['values']['rsi'] if i else None
                        previous = None if old is None else Decimal(old)
                        expected = None
                        evaluation = native['evaluations'][i]
                        if evaluation['ready'] and previous is not None and current is not None:
                            expected = 'SELL' if current < overbought and previous >= overbought else 'BUY' if current > oversold and previous <= oversold else None
                        assert evaluation['side'] == expected
                    positions = {c[0]: i for i, c in enumerate(kl)}
                    events = {e['id']: e for e in native['events']}
                    for event in native['events']:
                        if event['kind'] != 'fill':
                            continue
                        i = positions[event['open_time_ms']]
                        assert i == positions[events[event['signal_id']]['open_time_ms']]+1
                        assert Decimal(event['price']) == Decimal(kl[i][1])
                if row['strategy_id'] == 17:
                    from decimal import Decimal
                    limit = Decimal(source['parameters']['adx_limit'])
                    lookback = source['parameters']['lookback']
                    count = 0
                    stored_upper = stored_lower = None
                    for i, point in enumerate(native['indicators']):
                        values = {key: None if value is None else Decimal(value) for key, value in point['values'].items()}
                        high = low = None
                        if i >= lookback-1:
                            high = max(Decimal(c[2]) for c in kl[i-lookback+1:i+1])
                            low = min(Decimal(c[3]) for c in kl[i-lookback+1:i+1])
                        assert values['range_upper'] == high and values['range_lower'] == low
                        assert values['box_upper'] == stored_upper and values['box_lower'] == stored_lower
                        expected = None
                        evaluation = native['evaluations'][i]
                        if evaluation['ready'] and i:
                            previous = native['indicators'][i-1]['values']
                            if all(previous[key] is not None for key in ('box_upper', 'box_lower')):
                                closing, old_close = Decimal(kl[i][4]), Decimal(kl[i-1][4])
                                buy = closing > stored_upper and old_close <= Decimal(previous['box_upper'])
                                sell = closing < stored_lower and old_close >= Decimal(previous['box_lower'])
                                expected = 'SELL' if sell else 'BUY' if buy else None
                        assert evaluation['side'] == expected
                        count = count+1 if values['adx'] is not None and values['adx'] < limit else 0
                        if count >= source['parameters']['consolidation_bars'] and high is not None:
                            stored_upper, stored_lower = high, low
                    positions = {c[0]: i for i, c in enumerate(kl)}
                    events = {e['id']: e for e in native['events']}
                    for event in native['events']:
                        if event['kind'] != 'fill':
                            continue
                        i = positions[event['open_time_ms']]
                        assert i == positions[events[event['signal_id']]['open_time_ms']]+1
                        assert Decimal(event['price']) == Decimal(kl[i][1])
                if row['strategy_id'] in (4, 16):
                    from decimal import Decimal
                    levels = {p['open_time_ms']: p['values'] for p in native['indicators']}
                    lookback = source['parameters']['lookback']
                    for i, point in enumerate(native['indicators']):
                        high = low = None
                        if i >= lookback-1:
                            window = kl[i-lookback+1:i+1]
                            high = max(Decimal(c[2]) for c in window)
                            low = min(Decimal(c[3]) for c in window)
                        values = point['values']
                        assert (None if values['channel_upper'] is None else Decimal(values['channel_upper'])) == high
                        assert (None if values['channel_lower'] is None else Decimal(values['channel_lower'])) == low
                    positions = {c[0]: i for i, c in enumerate(kl)}
                    events = {e['id']: e for e in native['events']}
                    for event in native['events']:
                        if event['kind'] != 'fill':
                            continue
                        signal = events[event['signal_id']]
                        i, j = positions[event['open_time_ms']], positions[signal['open_time_ms']]
                        assert i == j+1
                        assert event['valid_open_time_ms'] == signal['valid_open_time_ms'] == kl[i][0]
                        trigger, opening = Decimal(signal['trigger_price']), Decimal(kl[i][1])
                        if event['side'] == 'BUY':
                            assert Decimal(kl[i][2]) >= trigger
                            price = max(opening, trigger)
                        else:
                            assert Decimal(kl[i][3]) <= trigger
                            price = min(opening, trigger)
                        assert Decimal(event['price']) == price
                    tick = Decimal(source['parameters']['tick'])
                    for event in native['events']:
                        if event['kind'] != 'signal':
                            continue
                        channel = levels[event['open_time_ms']]
                        trigger = (Decimal(channel['channel_upper'])+tick if event['side'] == 'BUY'
                                   else Decimal(channel['channel_lower'])-tick)
                        assert Decimal(event['trigger_price']) == trigger
                        assert event['valid_open_time_ms'] == event['open_time_ms']+3600000
        k = row['strategy_id']
        section = doc.split(f'<a id="estrategia-{k:02d}"></a>', 1)[1].split('<a id="estrategia-', 1)[0]
        assert row['input_file'] in section and row['example_file'] in section and row['calculation_file'] in section
        content = section
        if k == 3:
            verify_equivalence()
            assert '[ficha 02 — Bollinger Bands strategy](#estrategia-02)' in section
            assert '### Parâmetros usados' not in section and '| Trecho |' not in section
            assert '![' not in section and '**Resultado da sessão deste arquivo:**' not in section
            assert 'direction=1' in section and 'TV_BOLLINGER_DIRECTED_STOP@1' in section
            content = doc.split('<a id="estrategia-02"></a>', 1)[1].split('<a id="estrategia-03"></a>', 1)[0]
        assert f"{row['final_equity_usdt']:.4f} USDT" in content
        if selected:
            assert f"{selected['pnl_net_usdt']:+.4f} USDT" in content
            assert selected['entry_open_utc'] in content and selected['exit_bar_open_utc'] in content
            index_row = re.search(rf'^\| {k:02d} \|.*$', doc, re.M)[0]
            assert f"{selected['pnl_net_usdt']:+.4f}" in index_row
        else:
            assert 'Nenhuma operação naturalmente encerrada com lucro líquido foi encontrada nesta janela' in content
        print(f'OK {k:02d}: {n} candles, aquecimento, caixa, custos, seleção e ficha')
    for link in re.findall(r'\]\(([^)]+)\)', doc):
        if not link.startswith(('https://', 'http://', '#')):
            assert (R/link.split('#')[0]).is_file(), link
    manifest = read('manifest.json')
    assert manifest['shared_example_content'] == {'03': '02'}
    for artifact in manifest['artifacts']:
        p = R/artifact['path']
        assert artifact['bytes'] == p.stat().st_size
        assert artifact['sha256'] == hashlib.sha256(p.read_bytes()).hexdigest(), str(p)
    print('OK: 23 exemplos, links e integridade do manifesto.')


if __name__ == '__main__':
    main()
