"""Exact author evidence for L1055.

Checks the elementary modular relations at each proper prefix of three specified coprime words and the exact dependent exceptions A=4t,K=2t,a=2t,k=t for 1<=t<=24. These controls neither prove Levin's theorem nor supply its unspecified constant.

Uses integers and fractions, the standard library, and tools.Checker.
Default coverage is full; expected runtime is seconds to a minute.
From the repository root: uv run --no-sync python wiki/theory/g0_cycles/L1055_proper_prefix_conductor_gcd/evidence/main.py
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


def prefix_gcd_controls():
    for word in ([3, 3, 3, 1, 1], [1, 1, 2, 2, 2], [1, 2, 2, 1, 2, 2, 2]):
        k_total, a_total = (len(word), sum(word))
        require(gcd(k_total, a_total) == 1, 'gcd(k_total, a_total) == 1')
        delta = 2**a_total - 3**k_total
        a = 0
        for k, e in enumerate(word[:-1], start=1):
            a += e
            pivot = 2**a - 3**k
            common = gcd(delta, pivot)
            determinant = a_total * k - a * k_total
            require(determinant != 0, 'determinant != 0')
            require(
                pow(2, abs(determinant), common) == 1 % common,
                'pow(2, abs(determinant), common) == 1 % common',
            )
            require(
                pow(3, abs(determinant), common) == 1 % common,
                'pow(3, abs(determinant), common) == 1 % common',
            )
    for t in range(1, 25):
        full = 4 ** (2 * t) - 3 ** (2 * t)
        pivot = 4**t - 3**t
        require(gcd(full, pivot) == pivot, 'gcd(full, pivot) == pivot')
    print('proper-prefix modular controls and dependent exceptions checked')


def main():
    evidence_parser(__doc__.splitlines()[0], quick=False).parse_args()
    prefix_gcd_controls()
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
