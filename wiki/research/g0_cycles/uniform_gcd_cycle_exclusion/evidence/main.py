"""Exact limitations and literal bridge fixtures for the uniform carry sketch."""

from __future__ import annotations

import json
from bisect import bisect_left
from fractions import Fraction
from itertools import combinations_with_replacement
from pathlib import Path

from util.carry_tests import run as carry_tests
from util.selector_tests import run as selector_tests

from tools import Checker, evidence_parser

checker = Checker(quiet=True)
WIKI = Path(__file__).resolve().parents[4]


def require(ok: object, message: str) -> None:
    """Record an obligation that remains active under optimized Python."""
    if not checker.check(message, bool(ok)):
        raise ValueError(message)


def main() -> int:
    """Check the density limitation and the retained exact carry instances."""
    evidence_parser(__doc__, quick=False).parse_args()
    carry_tests(WIKI, checker)
    selector_tests(WIKI, checker)
    word = json.loads(
        (
            WIKI
            / 'theory/g0_cycles/L1057_uniform_weighted_pair_certificate/evidence/assets/word.json'
        ).read_text()
    )
    rho, power = 0, 1
    for e in word:
        rho = 3 * rho + power
        power <<= e
    delta = power - 3 ** len(word)
    rs = [rho]
    for e in word[:-1]:
        n = 3 * rs[-1] + delta
        require(n % (2**e) == 0, 'exact rotation')
        rs.append(n // (2**e))
    require(len(word) == 306 and sum(word) == 485 and delta > 0, 'input domain')
    require(all(r % 2 for r in rs), 'even-modulus pair subgroup')
    pairs = sorted(a + b for a, b in combinations_with_replacement(rs, 2))
    k = len(rs)
    require(len(pairs) == k * (k + 1) // 2, 'complete pair count')
    cutoff = 2 * k * (k + 1)
    moduli = []
    p2 = 1
    while p2 <= cutoff:
        m = p2
        while m <= cutoff:
            moduli.append(m)
            m *= 3
        p2 *= 2
    require(cutoff == 187884 and len(moduli) == 112, 'complete possible modulus list')
    best = Fraction(0)
    where = None
    for m in moduli:
        q = bisect_left(pairs, (m * delta + 1) // 2)
        ambient = m // 2 if m % 2 == 0 else m
        ratio = Fraction(2 * q, ambient)
        require(ratio <= 1, 'pair capacity cannot force complementary residues')
        if ratio > best:
            best, where = ratio, (m, q, ambient)
    require(best == Fraction(391, 20736), 'exact greatest density capacity ratio')
    require(where == (165888, 782, 82944), 'maximizing modulus and count')
    # Outside the finite range, even the complete pair set has insufficient size.
    require(4 * len(pairs) == cutoff, 'all larger moduli excluded by total pair count')
    positive_four = 2 * rs[170] + rs[167] + rs[189]
    require(
        positive_four % 34992 == 0 and 0 < positive_four < 34992 * delta,
        'actual four-sum exists despite density-test failure',
    )
    print('All 112 moduli fail the sufficient density criterion; maximum 391/20736')
    print('Larger moduli fail by pair count; the known four-sum certificate survives')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
