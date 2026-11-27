"""Finite checks of L9256's explicit all-order formula.
uv run --no-sync python wiki/theory/models_computation/L9256_two_marker_binary_selector/evidence/main.py
Python integers and Fraction; under one second. For every 2<=m<=64 and
1<=k<m, checks a deterministic period, exact norm, every column and the
strict geometric inequality (2016 cases, both signs). The all-order statement
is proved in the argument; these cases alone do not prove it.
"""

from __future__ import annotations

import random
from fractions import Fraction as F

from tools import Checker, evidence_parser


def evaluation(g, p, q):
    d = len(g) - 1
    a = sum((x * p**i * q ** (d - i) for i, x in enumerate(g)))
    return F(a, q**d)


def useful(g, m, p=243, q=128, floor=106, amplitude=1):
    H = sum(map(abs, g))
    G = evaluation(g, p, q)
    return floor * abs(G) * p**m > amplitude * H * q**m


def two_marker_formula():
    cases = 0
    sign_counts = {-1: 0, 1: 0}
    for m in range(2, 65):
        rng = random.Random(9100 + m)
        a = [rng.randrange(2) for _ in range(m)]
        for k in range(1, m):
            eps = [a[i % m] for i in range(3 * m + 1)]
            delta0 = 1 - 2 * a[0]
            delta1 = 1 - 2 * a[k]
            sigma = delta0 * delta1
            sign_counts[sigma] += 1
            eps[m] ^= 1
            eps[2 * m + k] ^= 1
            Q = [0] * (m + 1)
            Q[0] = 1
            for j in range((m - 1) // k + 1):
                Q[m - j * k] = sigma**j
            g = Q + [0] * m
            for i, x in enumerate(Q):
                g[m + i] -= x
            if not sum(map(abs, g)) == 2 * ((m + k - 1) // k):
                raise AssertionError('exact obligation failed')
            if not all(
                sum(g[i] * eps[i + j] for i in range(len(g))) == 0 for j in range(m)
            ):
                raise AssertionError('exact obligation failed')
            if not evaluation(Q, 243, 128) > 1:
                raise AssertionError('exact obligation failed')
            if not useful(g, m):
                raise AssertionError('exact obligation failed')
            cases += 1
    if not all(sign_counts.values()):
        raise AssertionError('exact obligation failed')
    return {
        'cases': cases,
        'm_min': 2,
        'm_max': 64,
        'all_phase_offsets_checked': True,
        'l1_formula': '2*ceil(m/k)',
        'constant_column': 0,
        'sigma_counts': sign_counts,
    }


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    data = two_marker_formula()
    c = Checker()
    c.check(
        '2016 exact cases with both signs',
        data['cases'] == 2016 and all(data['sigma_counts'].values()),
    )
    return c.finish()


if __name__ == '__main__':
    raise SystemExit(main())
