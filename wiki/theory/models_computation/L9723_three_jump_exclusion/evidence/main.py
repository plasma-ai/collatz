"""Exact author certificate for the finite legs of the companion proof.

Published Rhin input and unbounded arguments live in the proof, not this
finite check. Uses the repository environment and exact standard-library
arithmetic; run this main.py from the repository root. Typically under a
minute and 1 GiB, with no inputs or output files. This check raises on failure even under Python optimization.
"""

from math import gcd
from itertools import combinations
from util.exact import norm, word, J, profile, numer
from util.checks import CHECK, require
from tools import evidence_parser


def is_interval(f, n, E):
    if set(f) - {0, 1} or 1 not in f:
        return False
    positions = [j for j, a in enumerate(f) if a]
    u, v = min(positions), max(positions) + 1
    return positions == list(range(u, v)) and 2 * n - E <= u < v < n


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    require(3**3000 > 1200**399, 'Rhin cutoff at 600')
    require(32**5 > 2 * 27**5, 'upper-slope conductor bound')
    exceptions = []
    types = 0
    for n in range(3, 600):
        for E in range(n + 1, 2 * n):
            D = 2**E - 3**n
            if D <= 1:
                continue
            types += 1
            if D * D <= 3**E:
                exceptions.append((n, E, D))
    require(
        exceptions == [(3, 5, 5), (5, 8, 13), (10, 16, 6487)],
        'complete finite conductor exception set',
    )
    exnorm = []
    for n, E, D in exceptions:
        if gcd(n, E) > 1:
            continue
        for u in range(2 * n - E, n):
            for v in range(u + 1, n):
                _, H = norm(n, u, v)
                require(H % D != 0, 'exceptional norm not divisible by conductor')
                exnorm.append((n, E, u, v, H))
    require(
        exnorm
        == [(3, 5, 1, 2, 9), (5, 8, 2, 3, 35), (5, 8, 2, 4, 37), (5, 8, 3, 4, 3)],
        'four explicit norms',
    )
    j3 = 0
    allwords = 0
    for n in range(3, 10):
        for E in range(n + 1, 2 * n):
            if 2**E <= 3**n or gcd(n, E) > 1:
                continue
            for cuts in combinations(range(1, E), n - 1):
                cuts = (0,) + cuts + (E,)
                w = tuple(cuts[j + 1] - cuts[j] for j in range(n))
                if any(w[k:] + w[:k] < w for k in range(1, n)):
                    continue
                allwords += 1
                if J(w) != 3:
                    continue
                j3 += 1
                require(
                    any(is_interval(profile(w[k:] + w[:k]), n, E) for k in range(n)),
                    'every small three-jump word has the proved interval form',
                )
                require(numer(w) % (2**E - 3**n) != 0, 'small ordinary exclusion')
    intervals = 0
    for n in range(3, 25):
        E = (3**n).bit_length()
        if gcd(n, E) > 1:
            continue
        D = 2**E - 3**n
        for u in range(1, n):
            for v in range(u + 1, n):
                w = word(n, E, [int(u <= r < v) for r in range(n)])
                require(
                    (min(w) >= 1) == (u >= 2 * n - E),
                    'exact interval positivity criterion',
                )
                if min(w) < 1:
                    continue
                raw, H = norm(n, u, v)
                require(
                    raw == 2**v * H and H % 2 == 1, 'integer odd norm identification'
                )
                require(
                    H * H <= 3**u * 6 ** (v - u) * 9 ** (n - v) < 3**E,
                    'Hadamard inequality',
                )
                require(H % gcd(numer(w), D) == 0, 'norm carries numerator gcd')
                intervals += 1
    out = dict(
        conductor_types=types,
        exceptions=exceptions,
        exceptional_norms=exnorm,
        small_necklaces=allwords,
        three_jump_necklaces=j3,
        exact_norm_intervals=intervals,
        standing='author certificate; published Rhin input and unbounded proof external to this finite check',
    )
    print(out)
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
