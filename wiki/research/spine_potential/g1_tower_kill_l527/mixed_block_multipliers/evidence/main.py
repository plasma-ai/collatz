"""Replay complete-source construction tests and exact failed shortcuts.

From the repository root: uv run --no-sync python
wiki/research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/evidence/main.py

Allow one minute, one thread and 4 GiB. The default and --quick have
identical full coverage. Nothing is written. Checks remain active under -O.
These finite cases do not supply a cofinal H1 upper bound.
"""

from collections import Counter
from fractions import Fraction as Q
import json
from pathlib import Path
import sys

import sympy as sp
from tools import evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))
from finite_tests import (
    certificates,
    checker,
    cyclo_reduce,
    exact_firsts,
    greedy,
    mul,
    norm,
    orbit,
    polynomial,
    require,
    transient,
)


def compare(actual, expected):
    if isinstance(expected, dict):
        for k, v in expected.items():
            require(k in actual, 'retained test field')
            compare(actual[k], v)
    elif isinstance(expected, list):
        require(len(actual) == len(expected), 'full finite test coverage')
        for a, e in zip(actual, expected):
            compare(a, e)
    else:
        require(actual == expected, 'exact retained witness')


def load(name):
    return json.loads((HERE / f'assets/{name}.json').read_text())


def main():
    evidence_parser(__doc__).parse_args()
    compare(exact_firsts(), load('exact'))
    compare(greedy(), load('greedy'))
    compare(certificates(), load('certificates'))
    print(
        'Full returns, primitive minors, reset identities, factors and upper certificates replayed.',
        flush=True,
    )
    rows = load('joint_schur')
    require(len(rows) == 5, 'five simultaneous Schur witnesses')
    for row in rows:
        xs = orbit(row['n'], row['N'], row['a'], row['c'])
        auto = Counter(
            (j - i, y - x) for i, x in enumerate(xs) for j, y in enumerate(xs)
        )
        directions = sorted(k for k in auto if k[0] > 0 and k[1] >= 0)
        require(
            len(directions) == row['directions'], 'all admissible source differences'
        )
        h = {(t, int(x)): Q(v) for t, x, v in row['h']}
        require(
            h.get((0, 0)) == 1 and set(h) <= {(0, 0), *directions},
            'normalized bidisk witness',
        )
        F = {(t, x): 1 for t, x in enumerate(xs)}
        g = mul(h, F)
        require(
            norm(h) == Q(row['multiplier_norm']) and norm(g) == Q(row['product_norm']),
            'both complete witness norms',
        )
        require(norm(h) + norm(g) == Q(row['energy']), 'complete Schur energy')
        for t, x in directions:
            value = (row['N'] + 1) * h.get((t, x), 0)
            value += sum(
                v * auto.get((t - j, x - y), 0)
                for (j, y), v in h.items()
                if (j, y) != (t, x)
            )
            require(value == 0, 'every Schur normal equation')
    u = sp.Symbol('u')
    rows = load('cyclotomic_repair')
    require(len(rows) == 9, 'nine root-of-unity norm cases')
    for row in rows:
        r, k = row['r'], row['q_minus_d']
        q = k + 2 * r - 2
        P = polynomial(r)
        reduced = cyclo_reduce(P, q)
        f = sum(c * u**e for e, c in reduced.items())
        absolute = abs(int(sp.resultant(f, u ** (2 ** (q - 1)) + 1, u)))
        require(absolute == int(row['norm']) and absolute > 0, 'exact resultant norm')
        v2 = (absolute & -absolute).bit_length() - 1
        require(
            v2 == row['norm_v2'] and Q(v2, 2 ** (q - 1)) == Q(row['v2_per_embedding']),
            'field-degree-normalized valuation',
        )
        require(row['checked_depths'] == [8, 16, 40], 'declared depth domain')
        for d in row['checked_depths']:
            scale = 2 ** (d - 2 * r + 2)
            direct = cyclo_reduce({e * scale: c for e, c in P.items()}, d + k)
            require(
                direct == {e * scale: c for e, c in reduced.items()},
                'exact cyclotomic scaling',
            )
    rows = load('digit_entry_test')
    require(len(rows) == 4, 'four orbit-selected phase witnesses')
    for row in rows:
        n = int(row['n'])
        xs = transient(n)
        t = row['start']
        C, o = 0, 0
        for j in range(t):
            if xs[j] % 2:
                C = 3 * C + 2**j
                o += 1
        require(
            C == int(row['initial_toll']) and o == row['initial_ternary_exponent'],
            'actual moving toll and ternary exponent',
        )
        require(
            2**t * xs[t] == 3**o * n + C and t >= n.bit_length(),
            'one original integer after bitlength',
        )
        require((C * pow(2, -t, 3**o)) % 3**o == xs[t], 'least ternary past code')
        require(
            all((xs[t + j] + 1) % 16 == 0 for j in range(row['window_length'])),
            'exactly coherent selected dyadic phase',
        )
    print(
        'Full Schur witnesses, cyclotomic scaling and past-code entry tests replayed.'
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
