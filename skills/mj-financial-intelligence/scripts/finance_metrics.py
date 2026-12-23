#!/usr/bin/env python3
"""Local financial calculations. Input JSON; output JSON; no external services."""
import argparse
import json
import math
import sys
from pathlib import Path


def number(data, key, minimum=None):
    value = data[key]
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
        raise ValueError(f"{key} must be a finite number")
    value = float(value)
    if minimum is not None and value < minimum:
        raise ValueError(f"{key} must be >= {minimum}")
    return value


def ratio(a, b):
    return a / b if b != 0 else None


def npv(rate, flows):
    if rate <= -1 or not math.isfinite(rate):
        raise ValueError("discount_rate must be greater than -1")
    # Horner evaluation avoids constructing large powers of (1 + rate).
    result = 0.0
    for flow in reversed(flows):
        result = flow + result / (1 + rate)
    if not math.isfinite(result):
        raise ValueError("calculation exceeds numeric range")
    return result


def irr_conventional(flows):
    if flows[0] >= 0 or any(x < 0 for x in flows[1:]) or not any(x > 0 for x in flows[1:]):
        return None
    lo, hi = -0.999999999, 1.0
    # Conventional flows have a strictly decreasing NPV. Handle roots outside
    # the supported numeric range without reporting a spurious IRR.
    try:
        if npv(lo, flows) < 0:
            return None
    except ValueError:
        pass  # positive overflow at lower endpoint for conventional flows
    while npv(hi, flows) > 0 and hi < 1e12:
        hi *= 2
    if npv(hi, flows) > 0:
        return None
    for _ in range(150):
        mid = lo + (hi - lo) / 2
        try:
            positive = npv(mid, flows) > 0
        except ValueError:
            positive = True
        if positive:
            lo = mid
        else:
            hi = mid
        if hi - lo <= 1e-12 * max(1, abs(mid)):
            break
    return (lo + hi) / 2


def capital(d):
    raw = d['cash_flows']
    if not isinstance(raw, list) or not 2 <= len(raw) <= 1000:
        raise ValueError("cash_flows must contain 2–1000 equally spaced values")
    flows = [number({'flow': v}, 'flow') for v in raw]
    rate = number(d, 'discount_rate')
    if flows[0] >= 0:
        raise ValueError("initial cash flow must be negative")
    total = npv(rate, flows)
    payback = None
    conventional = all(x >= 0 for x in flows[1:]) and any(x > 0 for x in flows[1:])
    balance = flows[0]
    for period, cash in enumerate(flows[1:], 1):
        prev = balance
        balance += cash
        if balance >= 0:
            payback = period
            break
    ir = irr_conventional(flows)
    return {'npv': total, 'profitability_index': (total - flows[0]) / -flows[0],
            'irr': ir, 'irr_status': 'unique conventional root' if ir is not None else 'not established; do not infer a unique IRR',
            'payback_end_period': payback, 'cash_flow_conventional': conventional,
            'notes': 'Rates are decimals. Cash flows occur at end of each equal period after time zero; payback is the first undiscounted recovery period, not a prorated fraction.'}


def ratios(d):
    # Only compute requested measures when all their named inputs are present.
    specs = {'gross_margin': ('gross_profit', 'revenue'), 'operating_margin': ('ebit', 'revenue'),
             'net_margin': ('net_income', 'revenue'), 'roa': ('net_income', 'assets_basis'),
             'roe': ('net_income', 'equity_basis'), 'debt_to_equity': ('debt_basis', 'equity_basis'),
             'interest_coverage': ('ebit', 'interest_expense'), 'current_ratio': ('current_assets', 'current_liabilities'),
             'quick_ratio': ('quick_assets', 'current_liabilities'), 'inventory_turns': ('cogs', 'inventory_basis'),
             'asset_turnover': ('revenue', 'assets_basis')}
    results = {}; missing = {}
    for name, (a, b) in specs.items():
        if a in d and b in d:
            results[name] = ratio(number(d, a), number(d, b))
        else:
            missing[name] = [x for x in (a, b) if x not in d]
    if not results:
        raise ValueError('no complete ratio inputs')
    return {'ratios': results, 'missing_inputs': missing, 'notes': 'Margins/returns are decimals; other ratios are multiples. Null means denominator zero. Confirm basis and period before interpreting.'}


def working_capital(d):
    days = number(d, 'period_days', 1)
    rec = number(d, 'receivables_basis', 0); inv = number(d, 'inventory_basis', 0); pay = number(d, 'payables_basis', 0)
    sales = number(d, 'credit_sales_or_proxy', 0); cost = number(d, 'cogs', 0); purchases = number(d, 'credit_purchases_or_proxy', 0)
    dso = ratio(rec * days, sales); dii = ratio(inv * days, cost); dpo = ratio(pay * days, purchases)
    out = {'dso': dso, 'dii': dii, 'dpo': dpo,
           'cash_conversion_days': None if None in (dso, dii, dpo) else dso + dii - dpo,
           'receivables_inventory_minus_payables': rec + inv - pay,
           'cash_per_day_dso_reduction': sales / days, 'cash_per_day_dii_reduction': cost / days,
           'cash_per_day_dpo_increase': purchases / days}
    if 'current_assets' in d and 'current_liabilities' in d:
        out['total_working_capital'] = number(d, 'current_assets') - number(d, 'current_liabilities')
    return out


def calculate(payload):
    if not isinstance(payload, dict):
        raise ValueError('expected a JSON object')
    operation = payload['operation']
    functions = {'capital': capital, 'ratios': ratios, 'working-capital': working_capital}
    if operation not in functions:
        raise ValueError('unknown operation')
    return functions[operation](payload)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input', type=Path, help='JSON file; omit to read stdin')
    args = parser.parse_args()
    try:
        data = json.loads(args.input.read_text(encoding='utf-8') if args.input else sys.stdin.read())
        print(json.dumps(calculate(data), indent=2, allow_nan=False))
    except (KeyError, ValueError, TypeError, OverflowError, OSError) as exc:
        print(f'Error: {exc}', file=sys.stderr)
        return 2
    return 0


if __name__ == '__main__':
    sys.exit(main())
