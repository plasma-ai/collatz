"""Exact author evidence for L1051.

Checks the explicit nonunit identities, their failed converse, the cutoff and monotonicity inequalities, and the complete h=1,2,3, p,q>=1, hp+q<340 necessary-test remainder. The proof handles q=0 and h>=4 without a search.

Uses integers and fractions, the standard library, and tools.Checker.
Default coverage is full; expected runtime is seconds to a minute.
From the repository root: uv run --no-sync python wiki/theory/g0_cycles/L1051_repeated_motif_divisor_exclusion/evidence/main.py
The associated proof supplies every infinite reduction; these checks
alone do not establish an infinite theorem or independent verification.
"""

from fractions import Fraction
from math import gcd

from tools import Checker, evidence_parser

checker = Checker(quiet=True)


def require(condition, label):
    """Record obligations without optimization-sensitive asserts."""
    if not checker.check(label, bool(condition)):
        raise ValueError(label)


def data(word, multiplier=3, offset=1):
    rho = 0
    power = 1
    for e in word:
        rho = multiplier * rho + offset * power
        power <<= e
    return (rho, power - multiplier ** len(word))


def nonunit_collapse():
    for p in range(1, 31):
        for q in range(1, 80):
            rho, delta = data([3] * p + [1] * q)
            require(
                5 * rho - delta == 6 * 8**p * (3**q - 2**q),
                '5 * rho - delta == 6 * 8 ** p * (3 ** q - 2 ** q)',
            )
    rho, delta = data([3, 3, 3, 1, 1])
    require(
        (rho, delta, gcd(5, delta)) == (3433, 1805, 5),
        '(rho, delta, gcd(5, delta)) == (3433, 1805, 5)',
    )
    rho, delta = data([3, 1, 1])
    require(
        (rho, delta, gcd(rho, delta), gcd(5 * rho, delta)) == (49, 5, 1, 5),
        '(rho, delta, gcd(rho, delta), gcd(5 * rho, delta)) == (49, 5, 1, 5)',
    )
    require(2**5100 > 1080**40 * 340**532, '2 ** 5100 > 1080 ** 40 * 340 ** 532')
    require(2**15 * 340**532 > 341**532, '2 ** 15 * 340 ** 532 > 341 ** 532')
    survivors = []
    for k in range(2, 340):
        for p in range(1, k):
            q = k - p
            a = 3 * p + q
            delta = 2**a - 3**k
            if delta <= 0 or delta > 3**q - 2**q:
                continue
            if (3**q - 2**q) % delta == 0:
                rho, original_delta = data([3] * p + [1] * q)
                require(delta == original_delta, 'delta == original_delta')
                survivors.append((p, q, delta, rho, rho % delta))
    require(survivors == [(1, 2, 5, 49, 4)], 'survivors == [(1, 2, 5, 49, 4)]')
    print('nonunit collapse necessary-test survivors', survivors)
    motif = [1, 3]
    word = motif * 3 + [1] * 2
    rho, delta = data(word)
    require((rho, delta) == (42125, 9823), '(rho, delta) == (42125, 9823)')
    require(
        7 * rho - 5 * delta == 12 * 16**3 * (3**2 - 2**2),
        '7 * rho - 5 * delta == 12 * 16 ** 3 * (3 ** 2 - 2 ** 2)',
    )
    print(
        'three blocks with all k_i,l_i >=2',
        [(4, 2), (2, 2), (2, 2)],
        'rho',
        rho,
        'Delta',
        delta,
    )
    motif_survivors = []
    for h in (1, 2, 3):
        motif = [1] * (h - 1) + [3]
        r0, d0 = data(motif)
        for p in range(1, 340 // h):
            for q in range(1, 340 - h * p):
                k, a = (h * p + q, (h + 2) * p + q)
                delta = 2**a - 3**k
                if delta <= 0 or delta > 3**q - 2**q:
                    continue
                if (3**q - 2**q) % delta == 0:
                    rho, d = data(motif * p + [1] * q)
                    require(d == delta, 'd == delta')
                    require(
                        d0 * rho - r0 * delta
                        == 3 * 2**h * 2 ** ((h + 2) * p) * (3**q - 2**q),
                        'd0 * rho - r0 * delta == 3 * 2 ** h * 2 ** ((h + 2) * p) * (3 ** q - 2 ** q)',
                    )
                    require(rho % delta != 0, 'rho % delta != 0')
                    motif_survivors.append((h, p, q, delta, rho % delta))
    require(
        motif_survivors == [(1, 1, 2, 5, 4)], 'motif_survivors == [(1, 1, 2, 5, 4)]'
    )
    print('motif-family necessary-test survivors', motif_survivors)


def main():
    evidence_parser(__doc__.splitlines()[0], quick=False).parse_args()
    nonunit_collapse()
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
