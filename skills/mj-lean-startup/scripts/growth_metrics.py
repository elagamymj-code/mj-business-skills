#!/usr/bin/env python3
"""Calculate explicitly defined growth-engine measures from local JSON."""
import argparse
import json
import math
import sys
from pathlib import Path


def nonnegative(d, key):
    x = d[key]
    if isinstance(x, bool) or not isinstance(x, (int, float)) or not math.isfinite(x) or x < 0:
        raise ValueError(f'{key} must be a finite nonnegative number')
    return float(x)


def ratio(a, b):
    return a / b if b else None


def calculate(d):
    if not isinstance(d, dict):
        raise ValueError('expected JSON object')
    mode = d['engine']
    if mode == 'sticky':
        start = nonnegative(d, 'starting_customers'); acquired = nonnegative(d, 'new_customers'); lost = nonnegative(d, 'lost_starting_customers')
        if lost > start:
            raise ValueError('lost_starting_customers cannot exceed starting_customers')
        return {'retention_rate': ratio(start-lost, start), 'churn_rate': ratio(lost, start),
                'acquisition_rate_on_starting_base': ratio(acquired, start),
                'net_change_on_starting_base': ratio(acquired-lost, start),
                'ending_customers_if_no_new_customer_churn': start+acquired-lost,
                'notes': 'Same period, starting cohort. Ending count assumes no losses among new customers and no other movements.'}
    if mode == 'viral':
        users = nonnegative(d, 'eligible_referrers'); referrals = nonnegative(d, 'attributable_activated_referrals')
        return {'activated_referrals_per_referrer': ratio(referrals, users),
                'notes': 'Use one defined referral generation/window; deduplicate activations; this is not a perpetual growth forecast.'}
    if mode == 'paid':
        total = nonnegative(d, 'attributable_acquisition_cost'); buyers = nonnegative(d, 'acquired_customers'); ltv = nonnegative(d, 'estimated_lifetime_contribution_per_customer')
        cac = ratio(total, buyers)
        return {'acquisition_cost_per_customer': cac, 'lifetime_contribution_minus_acquisition_cost': None if cac is None else ltv-cac,
                'contribution_to_acquisition_cost': None if cac is None else ratio(ltv, cac),
                'notes': 'Use consistent cohorts and relevant variable/service costs in lifetime contribution; positive contribution does not establish payback or profitability.'}
    raise ValueError('engine must be sticky, viral or paid')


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
