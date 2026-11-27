"""Repeat paid renewal with the exact uniform order of the original prefix."""

from __future__ import annotations

import json
from fractions import Fraction as Q
from pathlib import Path

from . import profile_walk as w
from .ball_precision import order

HERE = Path(__file__).resolve().parents[1] / 'output'
HERE.mkdir(exist_ok=True)
describe = w.describe


def optimal(vector, data, origin='fresh'):
    s = describe(vector, data, origin)
    if s is None:
        return None
    k, _ = order(s['primitive'], data['source_alpha'], data['precision'])
    w.check(k >= s['order'], 'uniform nonlinear order strengthens linear cap')
    s['linear_cap_order'] = s['order']
    s['order'] = k
    s['order_lower_bound'] = True
    s['gain'] = str(Q(2**k * s['content'], int(s['U'])))
    s['valuation_method'] = 'exact minimum over the original dyadic residue class'
    # Every bank compatible with this prefix obeys the same ceiling.
    bank = data['source_alpha'] or 2 ** data['precision']
    val = w.value(s['primitive'], bank)
    w.check(val % 2**k == 0, 'least compatible positive bank retains divisibility')
    if bank <= data['trial_bank'] and val:
        w.check(Q(s['gain']) <= 1, 'information ceiling at a compatible bank')
    return s


def main():
    w.describe = optimal
    out = {'controls': w.controls(), 'walks': []}
    for name in ['tm', 'shallow']:
        out['walks'].append(w.walk(name))
        out['checks'] = w.CHECKS
        (HERE / 'optimal_profile.json').write_text(json.dumps(out, indent=1) + '\n')
    print('PASS', w.CHECKS, flush=True)


if __name__ == '__main__':
    main()
