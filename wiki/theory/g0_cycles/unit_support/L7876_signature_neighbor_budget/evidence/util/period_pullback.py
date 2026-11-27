"""First test of fixed and switched full-period backward lifting.

The exact rational formulas are checked against individual inverse steps.
Source-only control seeds include all eligible rows of either orientation
from the conditional all-product reconstruction. No completeness claim is
needed for a displayed failure or for the elementary integrality law.
"""

from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path

from .checks import factor, need, valuation

ROOT = Path(__file__).resolve().parents[1] / 'output'


def inverse(t, word, m, c):
    z = Fraction(t)
    intermediates = []
    for a in reversed(word):
        z = (2**a * z - c) / m
        intermediates.append(str(z))
    return z, intermediates


def run():
    out = {}
    for name in ('T1', 'M5', 'M17', 'F13', 'F17', 'R47'):
        data = json.loads((ROOT / (name + '.json')).read_text())
        ns, aa, m, c = (
            data['states'],
            data['exponents'],
            data['multiplier'],
            data['offset'],
        )
        k, A = len(ns), sum(aa)
        seeds = set(ns)
        for rows in data['accepted'].values():
            seeds.update(row['n'] for row in rows)
        fixed, nonfixed, rejected = [], [], []
        for j, n in enumerate(ns):
            word = aa[j:] + aa[:j]
            for t in sorted(seeds):
                r, steps = inverse(t, word, m, c)
                formula = n + Fraction(2**A, m**k) * (t - n)
                need(r == formula, 'exact period inverse')
                if t == n:
                    need(r == t, 'fixed source state')
                    fixed.append([j, t])
                    continue
                max_integral = valuation(abs(t - n), m) // k
                for power in range(1, max_integral + 2):
                    image = n + Fraction(2 ** (A * power), m ** (k * power)) * (t - n)
                    need(
                        (image.denominator == 1) == (power <= max_integral),
                        'exact repeated integrality law',
                    )
                record = dict(
                    phase=j, seed=t, image=str(r), max_integral_powers=max_integral
                )
                if r.denominator == 1:
                    need(
                        all(Fraction(z).denominator == 1 for z in steps),
                        'integral intermediate inverse steps',
                    )
                    nonfixed.append(record)
                else:
                    rejected.append(record)
        out[name] = dict(
            states=ns,
            word=aa,
            multiplier=m,
            offset=c,
            seeds=sorted(seeds),
            fixed_lifts=fixed,
            nonfixed_integer_lifts=nonfixed,
            rejected_nonfixed_count=len(rejected),
            first_rejected=rejected[:2],
        )
        # With no nonfixed integer move, adaptive phase choice adds nothing.
        print(
            name,
            'seeds',
            len(seeds),
            'phase trials',
            len(seeds) * k,
            'nonfixed integer lifts',
            len(nonfixed),
            flush=True,
        )
    # A positive ordinary supported output feeding the trivial period:
    # 121 -> 91 is generated from the path of 7, while its inverse-period
    # image at the trivial cycle's phase leaks prime 23 and then loses integrality.
    n, t, k, A = 1, 121, 1, 2
    first = n + Fraction(2**A, 3**k) * (t - n)
    second = n + Fraction(2 ** (2 * A), 3 ** (2 * k)) * (t - n)
    need((first, second) == (Fraction(161), Fraction(643, 3)), 'positive path witness')
    out['positive_tail'] = dict(
        seed=t,
        first=str(first),
        second=str(second),
        first_factors=factor(first.numerator),
        source_support=[2, 3, 7, 11, 13, 17],
    )
    (ROOT / 'period_pullback.json').write_text(json.dumps(out, indent=2) + '\n')


if __name__ == '__main__':
    run()
