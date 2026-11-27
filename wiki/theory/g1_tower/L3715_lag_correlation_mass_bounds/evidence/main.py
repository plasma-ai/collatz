"""Exact finite lag-correlation and complete-return checks.

From the repository root: uv run --no-sync python
wiki/theory/g1_tower/L3715_lag_correlation_mass_bounds/evidence/main.py

Python integer arithmetic compares lag and pair-sum fourth moments, the
complete-return and parity-run multiplicity bounds, and the relaxed
counterexample's finite counts. The same inexpensive full domain runs with
--quick. Allow a few seconds and one thread. Nothing is written. The
counterexample's infinite mass is proved on the mathematical page, not by
these counts; no actual H1 upper bound is tested or asserted.
"""

from collections import Counter
import json
from pathlib import Path

from tools import Checker, evidence_parser

checker = Checker(quiet=True)


def require(condition, message):
    if not checker.check(message, bool(condition)):
        raise ValueError(message)


def step(x, a=3, c=1):
    return x // 2 if x % 2 == 0 else (a * x + c) // 2


def complete_return(n, a=3, c=1):
    xs = [n]
    for _ in range(10000):
        if xs[-1] % 2 == 0:
            break
        xs.append(step(xs[-1], a, c))
    else:
        require(False, 'finite test exhausted its odd-run limit')
    odd_steps = len(xs) - 1
    for _ in range(10000):
        if xs[-1] % 2:
            break
        xs.append(step(xs[-1], a, c))
    else:
        require(False, 'finite test exhausted its halving-return limit')
    return xs, odd_steps


def distinct_prefix(n):
    xs, seen = [], set()
    for _ in range(10000):
        if n in seen:
            return xs
        xs.append(n)
        seen.add(n)
        n = step(n)
    require(False, 'finite test exhausted its transient limit')


def counts(xs):
    size = len(xs)
    lags = [Counter(xs[t + p] - xs[t] for t in range(size - p)) for p in range(1, size)]
    excess = sum(value * (value - 1) for row in lags for value in row.values())
    pair_sums = Counter(
        (i + j, xs[i] + xs[j]) for i in range(size) for j in range(size)
    )
    fourth = sum(value * value for value in pair_sums.values())
    require(
        fourth == 2 * size * size - size + 2 * excess,
        'independent fourth-moment expansion',
    )
    maximum = max((max(row.values()) for row in lags), default=1)
    return excess, maximum


def main():
    evidence_parser(__doc__).parse_args()
    data = json.loads(
        (Path(__file__).resolve().parent / 'assets' / 'cases.json').read_text()
    )
    print('Full finite domain, also used for --quick.')
    for a, c in ((3, 1), (3, -1), (5, 1)):
        for n in range(3, 160, 2):
            xs, _ = complete_return(n, a, c)
            if len(set(xs)) != len(xs):
                continue
            excess, maximum = counts(xs)
            require(maximum <= 2, 'distinct complete-run multiplicity')
            require(excess <= len(xs) * (len(xs) - 1) // 2, 'complete-run excess bound')
    for n in range(1, 160):
        xs = distinct_prefix(n)
        runs = 1 + sum(x % 2 != y % 2 for x, y in zip(xs, xs[1:]))
        excess, maximum = counts(xs)
        require(maximum <= 2 * runs - 1, 'full parity-run multiplicity')
        require(
            excess <= (runs - 1) * len(xs) * (len(xs) - 1),
            'full parity-run excess bound',
        )
    for depth in data['complete_return_depths']:
        xs, actual_depth = complete_return(2**depth - 1)
        excess, maximum = counts(xs)
        require(
            actual_depth == depth and excess == 0 and maximum == 1,
            'retained deep-run and complete-return witness',
        )
    for row in data['relaxed_sequence']:
        size = row['N']
        xs = [t + 1 + (t + 1).bit_length() - 1 for t in range(size)]
        excess, _ = counts(xs)
        length = (size + 1) // 2
        require(excess == row['X'], 'retained count-only countermodel witness')
        require(
            excess >= length * (length - 1) * (length - 2) // 3,
            'cubic relaxed lower bound',
        )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
