"""Exact author evidence for proper-divisor minima and arithmetic limits.

Re-enumerates every greatest-phase word of type (19,33) below the retained
height bound, replays its full rational cycle, independently compares the
pruned search with complete compositions on nine smaller types, checks the
three-jump coprimality counterexample, and recomputes the stated grouped gcd
sample. Standard-library exact arithmetic and the repository tools package;
usually under a second and 1 GiB. Run from the repository root. Reads only
sibling assets, writes nothing, and keeps all checks active under python -O.
No ordinary cycle is supplied or excluded by this finite class-minimum test.
"""

from pathlib import Path
from math import gcd
from itertools import combinations
from fractions import Fraction as F
import json
from util.enumerate_words import run
from util import resonance
from util.checks import CHECK, require
from tools import evidence_parser


def numerator(w):
    C = A = 0
    for a in w:
        C = 3 * C + 2**A
        A += a
    return C


def brute(n, E, B):
    D = 2**E - 3**n
    out = []
    for cuts in combinations(range(1, E), n - 1):
        cs = (0,) + cuts + (E,)
        w = tuple(cs[i + 1] - cs[i] for i in range(n))
        N = numerator(w)
        if N > B:
            continue
        x = F(N, D)
        phases = []
        u = x
        for a in w:
            phases.append(u)
            u = (3 * u + 1) / 2**a
        require(u == x, 'direct rational fixed point')
        if max(phases) == x:
            out.append((N, gcd(N, D), w))
    return sorted(out)


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    expected = json.loads(
        (
            Path(__file__).resolve().parent / 'assets/partial_class_minimum.json'
        ).read_text()
    )
    D, visits, rows = run(19, 33, 33923727025)
    require(
        D == 7427673125 and visits == 74925 and len(rows) == 10,
        'complete finite search size',
    )
    require(
        [[N, g, list(w)] for N, g, w in rows] == expected['words'],
        'all ten literal greatest-phase words',
    )
    require(
        rows[5][:2] == (33679264165, 5) and all(g % 5 for _, g, _ in rows[:5]),
        'partial-primary minimum for five',
    )
    require(
        rows[9][:2] == (33923727025, 25) and all(g % 25 for _, g, _ in rows[:9]),
        'partial-primary minimum for twenty-five',
    )
    pairs = [
        (n, E) for n in range(3, 8) for E in range(n + 1, 2 * n) if 2**E - 3**n > 1
    ] + [(8, 13)]
    require(len(pairs) == 9, 'independent small-type comparison domain')
    for n, E in pairs:
        B = 10 * (2**E - 3**n)
        require(
            run(n, E, B)[2] == brute(n, E, B),
            'pruned search agrees with complete compositions',
        )
    w = (1, 2, 3, 2, 2, 1, 2)
    require(
        numerator(w) == 11015
        and 2 ** sum(w) - 3 ** len(w) == 6005
        and gcd(11015, 6005) == 5,
        'three-jump coprimality counterexample',
    )
    f = [None] * 7
    A = 0
    for j, a in enumerate(w):
        f[j * 13 % 7] = A - j * 13 // 7
        A += a
    require(f == [0, 0, 1, 1, 1, 0, 0], 'exact raised interval for the counterexample')
    resonance.run()
    print(
        'ten class-minimum witnesses, nine independent small types, and phase counterexample verified'
    )
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
