#!/usr/bin/env python3
"""Converte sessões Spot em anexos, preservando execuções e posições abertas."""
from collections import defaultdict
from decimal import Decimal as D, localcontext
import hashlib
import json
import sys

import atualizar_exemplos_warmup as w

R = w.R


def reproduce(api_root, source_path, input_path, strategy_number, strategy_name):
    sys.path.insert(0, str(api_root))
    from candlelab.domain.candles import parse_candles
    from candlelab.domain.engine import simulate, ENGINE_VERSION, EXECUTION_POLICY
    from candlelab.domain.numbers import MONEY_CONTEXT
    from candlelab.domain.report_final_strategies import RISK_ENGINE_VERSION, RISK_EXECUTION_POLICY, PROTECTED_IDS
    from candlelab.domain.report_stop_strategies import is_stop_strategy
    from candlelab.domain.stop_orders import STOP_ENGINE_VERSION, STOP_EXECUTION_POLICY

    source = json.loads((R/source_path).read_text())
    kl = json.loads((R/input_path).read_text())
    # Verify every Binance field against the preserved source history.
    import gzip
    with gzip.open(R/'data/BTCUSDT-1h-historico-klines.json.gz', 'rt') as f:
        historical = {row[0]: row for row in json.load(f)}
    assert all(row == historical[row[0]] for row in kl)
    dataset = source.get('dataset')
    if dataset:
        assert len(kl) == dataset['candle_count']
        assert kl[0][0] == dataset['first_open_time_ms'] and kl[-1][0] == dataset['last_open_time_ms']
    warmup = source['parameters']['warmup_bars']
    stop_mode = is_stop_strategy(source['strategy_id'])
    engine_version, execution_policy = ((STOP_ENGINE_VERSION, STOP_EXECUTION_POLICY) if stop_mode else
                                        (RISK_ENGINE_VERSION, RISK_EXECUTION_POLICY)
                                        if source['strategy_id'] in PROTECTED_IDS else (ENGINE_VERSION, EXECUTION_POLICY))
    market_mode = engine_version == ENGINE_VERSION
    assert source['policy']['engine_version'] == engine_version
    assert source['policy']['execution_policy'] == execution_policy
    native = simulate(parse_candles(kl, '1h', 1000), source['strategy_id'], source['parameters'],
                      D(source['initial_cash']), D(source['fee_rate']), D(source['policy']['quantity_step']))
    assert native['numeric_policy'] == source['policy']['numeric_policy']
    assert native['summary'] == source['summary'], 'O motor local divergiu do resumo da sessão'
    assert len(native['events']) == len(source['events'])
    for actual, expected in zip(native['events'], source['events']):
        # evaluation_index is internal bookkeeping, omitted by the HTTP schema;
        # optional fields absent internally are serialized as null by the API.
        public = {k: v for k, v in actual.items() if k != 'evaluation_index' and v is not None}
        assert public == {k: v for k, v in expected.items() if v is not None}, (actual, expected)

    positions = {row[0]: i for i, row in enumerate(kl)}
    events = {e['id']: e for e in native['events']}
    ledger = {r['fill_id']: r for r in native['ledger'][1:]}
    orders, trades, entries = [], [], []
    by_bar = defaultdict(list)
    with localcontext(MONEY_CONTEXT):
        for e in native['events']:
            if e['kind'] == 'signal':
                continue
            signal = events[e['signal_id']]
            execution_time = (e.get('valid_open_time_ms', e['open_time_ms'])
                              if stop_mode and e['kind'] == 'skipped' else e['open_time_ms'])
            if market_mode and e['kind'] == 'skipped':
                execution_time = e['occurred_at_ms']//3600000*3600000
            t = positions.get(execution_time, len(kl)-1)
            # Protection may be armed during the entry bar; it is not a close signal.
            order_type = signal.get('order_type', 'MARKET')
            j = (positions[signal['open_time_ms']]
                 if order_type in ('REPORT_MARKET_RISK@1', 'STOP_NEXT_BAR@1', 'MARKET') else None)
            reason = e.get('reason') or signal.get('reason')
            resolution = e.get('time_resolution') or ('OPEN' if market_mode and e['kind'] == 'fill' else None)
            orders.append(dict(order_id=e['id'], signal_index=j, bar_index=t,
                               side=e['side'].lower(), type=e.get('order_type', 'MARKET'),
                               status='filled' if e['kind'] == 'fill' else 'skipped',
                               execution_price=float(e['price']) if e.get('price') else None,
                               quantity_btc=float(e['quantity']) if e.get('quantity') else None,
                               fee_usdt=float(e['fee']) if e.get('fee') else None,
                               reason=reason, time_resolution=resolution,
                               trigger_price=float(e['trigger_price']) if e.get('trigger_price') else None,
                               source_signal_id=e['signal_id']))
            if e.get('reason') in ('NO_FUTURE_BAR', 'NO_FUTURE_OPEN'):
                # This is a cancellation at the last close, not a same-bar fill.
                orders[-1].update(cancellation_at_end=True,
                                  valid_open_time_ms=signal.get('valid_open_time_ms', signal['open_time_ms']+3600000),
                                  occurred_at_ms=e['occurred_at_ms'])
            if e['kind'] != 'fill':
                continue
            by_bar[t].append(ledger[e['id']])
            if e['side'] == 'BUY':
                entries.append(e)
                continue
            cost = sum(D(b['gross'])+D(b['fee']) for b in entries)
            gross_cost = sum(D(b['gross']) for b in entries)
            net = D(e['gross'])-D(e['fee'])
            first, last = entries[0], entries[-1]
            trades.append(dict(entry_index=positions[first['open_time_ms']],
                               entry_open_utc=w.m.utc(first['open_time_ms']),
                               entry_price=float(first['price']),
                               last_entry_index=positions[last['open_time_ms']],
                               last_entry_open_utc=w.m.utc(last['open_time_ms']),
                               average_entry_price=float(gross_cost/D(e['quantity'])),
                               exit_index=t, exit_bar_open_utc=w.m.utc(e['open_time_ms']),
                               exit_price=float(e['price']), quantity_btc=float(e['quantity']),
                               total_cost_usdt=float(cost), net_proceeds_usdt=float(net),
                               pnl_net_usdt=float(net-cost), return_on_cost_pct=float(100*(net-cost)/cost),
                               entries_in_position=len(entries), exit_reason=reason,
                               forced_exit=reason in ('END_OF_DATASET', 'END_LIQUIDATION'),
                               intrabar_time_known=resolution!='INTRABAR_UNKNOWN'))
            entries = []
    open_position = None
    with localcontext(MONEY_CONTEXT):
        remaining = sum((D(e['quantity']) for e in entries), D(0))
        assert remaining == D(native['summary']['final_position_qty'])
        if remaining:
            cost = sum(D(e['gross'])+D(e['fee']) for e in entries)
            value = remaining*D(kl[-1][4])
            assert value-cost == D(native['summary']['unrealized_pnl'])
            open_position = dict(entry_index=positions[entries[0]['open_time_ms']],
                                 entry_open_utc=w.m.utc(entries[0]['open_time_ms']),
                                 quantity_btc=float(remaining), total_cost_usdt=float(cost),
                                 market_value_usdt=float(value), unrealized_pnl_usdt=float(value-cost),
                                 marked_at_bar_index=len(kl)-1, entries_in_position=len(entries))
    equity = []
    cash, qty = float(source['initial_cash']), 0.
    for t, point in enumerate(native['equity']):
        for row in by_bar[t]:
            cash, qty = float(row['cash_after']), float(row['position_after'])
        values = native['indicators'][t]['values']
        equity.append([t, cash, qty, float(point['equity']), None, t >= warmup,
                       (bool(D(values['daily_blocked'])) if 'daily_blocked' in values else
                        int(values['daily_fills']) >= source['parameters']['max_daily_fills']
                        if 'daily_fills' in values else False)])
    natural = [t for t in trades if not t['forced_exit']]
    wins = [t for t in natural if t['pnl_net_usdt'] > 0]
    ambiguous = [e for e in native['events'] if e.get('reason') in
                 ('STOP_AND_TARGET_STOP_FIRST', 'ADVERSE_STOP_ON_ENTRY_BAR', 'AMBIGUOUS_STOP_BAR')
                 and e['kind'] in ('fill', 'skipped')]
    s = native['summary']
    summary = dict(strategy_id=strategy_number, closed_trades_all=len(trades), natural_closed_trades=len(natural),
                   winning_natural_trades=len(wins), losing_natural_trades=sum(t['pnl_net_usdt']<0 for t in natural),
                   final_equity_usdt=float(s['final_equity']), net_return_pct=float(s['return_pct']),
                   max_drawdown_pct=-float(s['max_drawdown_pct']), total_fees_usdt=float(s['total_fees']),
                   ambiguous_bars=len(ambiguous), selected_latest_profitable_trade=wins[-1] if wins else None,
                   last_open_position_liquidated_for_accounting=any(t['forced_exit'] for t in trades),
                   initial_cash_usdt=float(source['initial_cash']))
    series = {key: [float(p['values'][key]) if p['values'][key] is not None else None
                    for p in native['indicators']] for key in native['indicators'][0]['values']}
    result = dict(summary=summary, orders=orders, trades=trades, equity=equity,
                  equity_columns=['bar_index','cash_usdt','btc_qty','equity_mark_to_close_usdt',
                                  'trailing_stop_next_bar','warmup_complete','daily_buys_blocked'],
                  ambiguities=ambiguous, strategy=strategy_name, input_file=input_path,
                  input_sha256=hashlib.sha256((R/input_path).read_bytes()).hexdigest(),
                  warmup_bars=warmup, trading_starts_at_local_index=warmup,
                  index_alignment='índices locais, zero-based, do arquivo de entrada',
                  specific_parameters=source['parameters'], execution_policy=source['policy'],
                  selection_rule=w.RULE, source_session=source['url'], source_run_id=source['id'],
                  native_result=native)
    if open_position:
        result['open_position'] = open_position
        summary.update(final_cash_usdt=float(s['final_cash']), final_position_qty_btc=float(s['final_position_qty']),
                       final_position_value_usdt=float(s['final_position_value']), realized_pnl_usdt=float(s['realized_pnl']),
                       unrealized_pnl_usdt=float(s['unrealized_pnl']))
    return source, kl, result, series


def reproduce_analysis(api_root, source_path, input_path):
    """Reproduz uma análise sem atribuir a ela ordens ou resultados financeiros."""
    sys.path.insert(0, str(api_root))
    from candlelab.domain.analysis import ANALYSIS_ID
    from candlelab.domain.candles import parse_candles
    from candlelab.domain.engine import simulate

    source = json.loads((R/source_path).read_text())
    kl = json.loads((R/input_path).read_text())
    assert source['strategy_id'] == ANALYSIS_ID
    assert source['policy']['engine_version'] == 'CANDLELAB_ANALYSIS@1'
    assert source['policy']['execution_policy'] == 'NO_ORDERS@1'
    native = simulate(parse_candles(kl, '1h', 1000), source['strategy_id'], source['parameters'],
                      D('10000'), D('0.001'), D(source['policy']['quantity_step']))
    assert native['numeric_policy'] == source['policy']['numeric_policy']
    assert native['indicators'] == source['indicators'], 'As séries divergem da análise indicada'
    assert native['summary'] is source['summary'] is None
    assert not any(native[key] for key in ('events', 'equity', 'ledger', 'evaluations'))
    return source, native

