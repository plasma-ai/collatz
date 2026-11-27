"""Check twelve exact changed-forcing controls and complete shorter-period exclusion.

Inputs: assets/words.json. Exact rational arithmetic and bounded minimum
enumeration; a few seconds, no output files. Standard library only.
Finite control certificates, not a claim about ordinary unit sources.
Author evidence, not review. Run from the repository root:
uv run --no-sync python -O wiki/theory/g0_cycles/L12167_ordinary_sum_missing_difference_controls/evidence/main.py
"""

import json
from fractions import Fraction as F
from itertools import combinations
from math import gcd
from pathlib import Path

from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)


def need(condition, label):
    if not CHECKER.check(label, bool(condition)):
        raise ValueError(label)


def rho(word):
    value, clock = 0, 0
    for e in word:
        value = 3 * value + 2**clock
        clock += e
    return value


def v2(x):
    return (x & -x).bit_length() - 1


def profile(word):
    word = list(word)
    n, s = len(word), sum(word)
    need(n % 2 == 0 and s % 2 == 0, 'even-even input')
    t, a = n // 2, s // 2
    x0 = F(rho(word), 2**s - 3**n)
    x, value = [], x0
    for e in word:
        x.append(value)
        value = (3 * value + 1) / 2**e
    need(value == x0, 'closed word')
    h = [sum(word[(i + j) % n] for j in range(t)) - a for i in range(n)]
    ell = [max(-v, 0) for v in h]
    r = [max(v, 0) for v in h]
    P = [2 ** ell[i] * x[i] for i in range(n)]
    Q = [2 ** r[i] * x[(i + t) % n] for i in range(n)]
    U = [P[i] - Q[i] for i in range(n)]
    S = [P[i] + Q[i] for i in range(n)]
    alpha = [word[i] + ell[i] - ell[(i + 1) % n] for i in range(n)]
    need(all(U[(i + t) % n] == -U[i] for i in range(n)), 'antiperiodic U')
    return dict(
        w=word,
        x=x,
        h=h,
        H=list(map(abs, h)),
        alpha=alpha,
        U=U,
        S=S,
        t=t,
        a=a,
        D=2**a - 3**t,
        M=2**a + 3**t,
    )


def words(t, a):
    for cuts in combinations(range(1, a), t - 1):
        yield [b - c for b, c in zip(cuts + (a,), (0,) + cuts)]


def short_cycle_exclusion(d, n):
    # Exact minimum bound, with no orbit cutoff or slope-band restriction.
    for k in range(1, n):
        smin = (3**k).bit_length()
        need(106**k < 2**smin * 35**k, 'minimum below 35d')
    returns = set()
    for x0 in range(1, 35 * d + 1, 2):
        x = x0
        for k in range(1, n):
            x = (3 * x + d) >> v2(3 * x + d)
            if x == x0:
                if k > 1:
                    returns.add(k)
                break
    need(not returns, 'no shorter nonfixed cycle')


def main():
    evidence_parser(__doc__).parse_args()
    rows = json.loads((Path(__file__).parent / 'assets/words.json').read_text())
    need(len(rows) == 12, 'twelve exact controls')
    in_band_count = fixed_count = 0
    for row in rows:
        d, start, word = row['d'], row['start'], row['word']
        p = profile(word)
        xs = [d * x for x in p['x']]
        need(xs[0] == start and start == min(xs), 'declared cycle minimum')
        need(len(set(xs)) == len(xs), 'primitive cycle')
        need(
            all(x > 0 and x.denominator == 1 and x.numerator % 2 == 1 for x in xs),
            'positive ordinary changed-forcing source',
        )
        need(
            all(v2(3 * int(x) + d) == e for x, e in zip(xs, word, strict=True)),
            'exact physical valuations',
        )
        need(len(set(p['H'])) > 1, 'changing absolute half-height')
        t, a, D, M = (p[k] for k in ('t', 'a', 'D', 'M'))
        need(all(s.denominator == 1 for s in p['S']), 'ordinary unit-normalized S')
        need(
            all(u.denominator == d for u in p['U']),
            'unit-normalized U has denominator d',
        )
        need(gcd(d, D) == 1 and M % d == 0, 'different conductor admissions')
        admitted = [w for w in words(t, a) if rho(w) % D == 0]
        need(
            all(all(e == 2 for e in w) for w in admitted), 'only fixed half admissions'
        )
        band = 3**t < 2**a < 4**t
        need(not band or not admitted, 'strict-band control has empty half admission')
        in_band_count += band
        fixed_count += bool(admitted)
        for i in range(2 * t):
            j = (i + 1) % (2 * t)
            if p['U'][i] * p['U'][j] < 0:
                need(
                    2 ** p['H'][i]
                    == 1 + 3 * abs(p['U'][i]) + 2 ** p['alpha'][i] * abs(p['U'][j]),
                    'rational sign identity is still exact',
                )
        short_cycle_exclusion(d, 2 * t)
    need(
        in_band_count == 6 and fixed_count == 5,
        'six strict-band controls and five fixed admissions',
    )
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
