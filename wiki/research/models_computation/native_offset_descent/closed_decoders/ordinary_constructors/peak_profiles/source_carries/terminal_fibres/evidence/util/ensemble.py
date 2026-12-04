"""Test the seven-entry repair on the certified reachable terminal ray."""

from pathlib import Path
from fractions import Fraction as F
import json, sys
from .fixed import v2, scale, value, require

ROOT = Path(__file__).resolve().parents[1] / 'assets'
from .periods import SEEDS


def run():
    data = json.loads((ROOT / 'fixed_entry_terminal_witness.json').read_text())
    z = (F(1, 3**96), -F(data['C'], 3**96))
    x = scale(z, F(93312, 13), F(319, 13))
    require(data['J0'] >= 10000, 'ray exceeds all symbolic thresholds')
    charge = scale(x, 3, 1)
    Tfloor = 2**10000
    paths = []
    rows = []
    for s, b in SEEDS:
        cur = scale(z, 2**s, b)
        word = []
        path = [cur]
        seen = {}
        maxp = (F(0), F(0))
        same = None
        for k in range(1000):
            if cur == (0, 1):
                reason = 'terminal'
                break
            p = scale(cur, 3, 1)
            if p[0] > maxp[0] or (p[0] == maxp[0] and p[1] > maxp[1]):
                maxp = p
            if value(p, Tfloor) >= value(charge, Tfloor) and p[0] >= charge[0]:
                reason = 'height_exceeds_charge'
                break
            require(
                charge[0] >= p[0] and value(charge, Tfloor) > value(p, Tfloor),
                'all-parameter height verdict',
            )
            if p[1]:
                e = v2(p[1])
                require(e >= 1, 'native exponent')
                if p[0]:
                    require(10000 + v2(p[0]) > e, 'stable valuation on ray')
                cur = scale(p, F(1, 2**e))
                word.append(e)
            else:
                e = v2(p[0])
                odd = p[0] / F(2) ** e
                require(
                    odd.denominator == 1 and odd > 0 and odd.numerator % 2 == 1,
                    'odd endpoint after variable exponent',
                )
                cur = (F(0), odd)
                word.append('J' + ('+' if e >= 0 else '') + str(e))
            path.append(cur)
            if paths and same is None:
                if cur in paths[0]:
                    same = [k + 1, paths[0].index(cur)]
        else:
            reason = 'cap'
            k = 1000
        rec = dict(
            seed=[s, b],
            reason=reason,
            steps=k,
            coalescence_with_first=same,
            word=word,
            maximum_production=[str(v) for v in maxp],
            last_label=[str(v) for v in cur],
        )
        rows.append(rec)
        paths.append(path)
        print(
            {
                key: rec[key]
                for key in ('seed', 'reason', 'steps', 'coalescence_with_first')
            },
            flush=True,
        )

    require(
        [r['reason'] for r in rows]
        == ['terminal'] + ['height_exceeds_charge'] * 5 + ['terminal'],
        'seven-entry verdicts at the local payer',
    )
    require(
        rows[-1]['coalescence_with_first'] == [13, 13],
        'fixed-entry coalescence after thirteen odd steps',
    )
    return rows
