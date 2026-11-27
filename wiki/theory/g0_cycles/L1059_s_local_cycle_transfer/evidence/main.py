"""Exact checks for the integer-lift transfer criterion and its descent obstructions.

All arithmetic is exact (integers, Fractions, sympy rationals). The general
criterion is proved on paper; these checks verify the first test, the stated
witnesses and the controls.
"""

from __future__ import annotations

from collections.abc import Iterator
from fractions import Fraction as Fr
from math import gcd

import sympy as sp

from tools import Checker, evidence_parser

checker = Checker(quiet=True)


def require(condition: object, label: str) -> None:
    """Record an obligation that remains active under optimized Python."""
    if not checker.check(label, bool(condition)):
        raise ValueError(label)


def word(blocks: list[tuple[int, int]]) -> tuple[int, ...]:
    """Expand positive block parameters to their literal exponent word."""
    w = []
    for k, ell in blocks:
        w += [1] * (k - 1) + [ell + 1]
    return tuple(w)


def rho(w: tuple[int, ...], mult: int = 3) -> int:
    """Compute the exact affine cycle numerator."""
    K = len(w)
    E = 0
    r = 0
    for j, e in enumerate(w):
        r += mult ** (K - 1 - j) * 2**E
        E += e
    return r


def conductor(w: tuple[int, ...], mult: int = 3) -> int:
    """Compute the signed full cycle conductor."""
    return 2 ** sum(w) - mult ** len(w)


def qden(w: tuple[int, ...], mult: int = 3) -> int:
    """Compute the reduced denominator for a nonzero conductor."""
    D = abs(conductor(w, mult))
    return D // gcd(rho(w, mult), D)


def xval(w: tuple[int, ...], mult: int = 3) -> Fr:
    """Return the unique rational cycle start."""
    return Fr(rho(w, mult), conductor(w, mult))


def nblocks(w: tuple[int, ...]) -> int:
    """Count terminal letters of odd/even blocks."""
    return sum(1 for e in w if e >= 2)


def primitive(w: tuple[int, ...]) -> bool:
    """Check that a word is not a proper power."""
    K = len(w)
    return all(w != w[d:] + w[:d] for d in range(1, K) if K % d == 0)


def rotations(w: tuple[int, ...]) -> list[tuple[int, ...]]:
    """Enumerate every cyclic rotation."""
    return [w[i:] + w[:i] for i in range(len(w))]


def xmin(w: tuple[int, ...]) -> Fr:
    """Return the exact minimum of the rational cycle."""
    return min(xval(v) for v in rotations(w))


def rad(n: int) -> int:
    """Return the product of distinct prime factors."""
    r = 1
    for p in sp.factorint(n):
        r *= p
    return r


def poly_transfer(w_from: tuple[int, ...], w_to: tuple[int, ...]) -> bool:
    """x(w_to) in Z[1/6][x(w_from)]  iff  rad(q(w_to)) | q(w_from)."""
    return qden(w_from) % rad(qden(w_to)) == 0


def affine_transfer(w_from: tuple[int, ...], w_to: tuple[int, ...]) -> bool:
    """x(w_to) in Z[1/6] + Z[1/6] x(w_from)  iff  q(w_to) | q(w_from)."""
    return qden(w_from) % qden(w_to) == 0


def necklaces(K: int, A: int) -> Iterator[tuple[int, ...]]:
    """Enumerate least rotations of all positive compositions."""

    def comps(A: int, K: int) -> Iterator[tuple[int, ...]]:
        """Enumerate all positive compositions with fixed length and total."""
        if K == 1:
            yield (A,)
            return
        for first in range(1, A - K + 2):
            for rest in comps(A - first, K - 1):
                yield (first, *rest)

    for w in comps(A, K):
        if min(rotations(w)) == w:
            yield w


def check_criterion_algebra() -> None:
    """Check exact Bezout reconstructions on rational inputs."""
    for r, q in [(217, 59), (19, 25), (133, 175 // 7)]:
        s, t, g = sp.gcdex(r, q)
        s, t = (int(s), int(t))
        require(g == 1 and s * r + t * q == 1, 'g == 1 and s * r + t * q == 1')
        require(s * Fr(r, q) + t == Fr(1, q), 's * Fr(r, q) + t == Fr(1, q)')


def first_test() -> None:
    """Reconstruct the forcing defect and its literal block correction."""
    blocks = [(2, 1), (2, 1), (2, 2)]
    w = word(blocks)
    require(w == (1, 2, 1, 2, 1, 3), 'w == (1, 2, 1, 2, 1, 3)')
    K, A, D, r = (len(w), sum(w), conductor(w), rho(w))
    require((K, A, D, r) == (6, 10, 295, 1085), '(K, A, D, r) == (6, 10, 295, 1085)')
    require(
        D == 5 * 59 and r == 5 * 7 * 31 and (qden(w) == 59),
        'D == 5 * 59 and r == 5 * 7 * 31 and (qden(w) == 59)',
    )
    x = xval(w)
    xs = [x]
    for e in w:
        xs.append((3 * xs[-1] + 1) / 2**e)
    require(xs[-1] == x, 'xs[-1] == x')
    a0, a1, a2 = [(xs[s] + 1) / 2 ** blocks[i][0] for i, s in enumerate((0, 2, 4))]
    require(
        (a0, a1, a2) == (Fr(69, 59), Fr(85, 59), Fr(103, 59)),
        '(a0, a1, a2) == (Fr(69, 59), Fr(85, 59), Fr(103, 59))',
    )
    require(
        9 * a0 - 8 * a1 == -1 and 9 * a1 - 8 * a2 == -1 and (9 * a2 - 16 * a0 == -3),
        '9 * a0 - 8 * a1 == -1 and 9 * a1 - 8 * a2 == -1 and (9 * a2 - 16 * a0 == -3)',
    )
    require(81 * a0 - 64 * a2 == -17, '81 * a0 - 64 * a2 == -17')
    require(
        all(1 - 2**ell != -17 for ell in range(1, 40)),
        'all((-17 != 1 - 2 ** l for l in range(1, 40)))',
    )
    A0, A2 = sp.symbols('a0 a2')
    a0p = sp.Rational(3, 2) * (A0 - 1)
    a2p = 6 * A2 - 9
    merged = 81 * A0 - 64 * A2
    third = 9 * A2 - 16 * A0
    e1 = sp.expand(
        81 * a0p - 16 * a2p - (sp.Rational(3, 2) * merged + sp.Rational(45, 2))
    )
    e2 = sp.expand(9 * a2p - 64 * a0p - (6 * third + 15))
    require(e1 == 0 and e2 == 0, 'e1 == 0 and e2 == 0')
    require(
        sp.Rational(3, 2) * -17 + sp.Rational(45, 2) == -3 == 1 - 2**2,
        'sp.Rational(3, 2) * -17 + sp.Rational(45, 2) == -3 == 1 - 2 ** 2',
    )
    require(6 * -3 + 15 == -3 == 1 - 2**2, '6 * -3 + 15 == -3 == 1 - 2 ** 2')
    for t in range(-50, 50):
        odd = 2 * t + 1
        require(
            (sp.Rational(3, 2) * (odd - 1)).is_integer,
            '(sp.Rational(3, 2) * (odd - 1)).is_integer',
        )
    wt = word([(4, 2), (2, 2)])
    require(wt == (1, 1, 1, 3, 1, 3), 'wt == (1, 1, 1, 3, 1, 3)')
    xt = xval(wt)
    require(
        xt == Fr(181, 59) and xt == 6 * x - 19, 'xt == Fr(181, 59) and xt == 6 * x - 19'
    )
    require(
        (xt + 1) / 16 == Fr(3, 2) * (a0 - 1) == Fr(15, 59),
        '(xt + 1) / 16 == Fr(3, 2) * (a0 - 1) == Fr(15, 59)',
    )
    yt = (81 * xt + 65) / 64
    require(
        (yt + 1) / 4 == 6 * a2 - 9 == Fr(87, 59),
        '(yt + 1) / 4 == 6 * a2 - 9 == Fr(87, 59)',
    )
    require(
        81 * Fr(15, 59) - 16 * Fr(87, 59) == -3
        and 9 * Fr(87, 59) - 64 * Fr(15, 59) == -3,
        '81 * Fr(15, 59) - 16 * Fr(87, 59) == -3 and 9 * Fr(87, 59) - 64 * Fr(15, 59) == -3',
    )
    w1 = word([(6, 4)])
    require(
        xval(w1) == Fr(133, 59) == 28 - 7 * x, 'xval(w1) == Fr(133, 59) == 28 - 7 * x'
    )
    require(rho(wt) == 6 * rho(w) - 19 * D, 'rho(wt) == 6 * rho(w) - 19 * D')
    for ell in (1, 2, 3):
        require(
            qden(word([(4, ell), (2, 4 - ell)])) == 59,
            'qden(word([(4, l), (2, 4 - l)])) == 59',
        )
    for bl in ([(5, 1), (1, 3)], [(5, 2), (1, 2)], [(5, 3), (1, 1)], [(3, 1), (3, 3)]):
        require(qden(word(bl)) == 295, 'qden(word(bl)) == 295')
    require(
        nblocks(w) == 3 and nblocks(wt) == 2 and (nblocks(w1) == 1),
        'nblocks(w) == 3 and nblocks(wt) == 2 and (nblocks(w1) == 1)',
    )
    print(
        "first test: elimination -17 reconstructed; correction a0'=3(a0-1)/2, a2'=6a2-9 verified;",
        'x((4,2),(2,2)) = 6x-19, x((6,4)) = 28-7x; residue multiplier 6 is an S-unit',
    )


def merge_family_failure() -> None:
    """Check the missing-prime obstruction to the proposed merge."""
    w = word([(2, 1), (2, 1), (1, 3)])
    wm = word([(4, 2), (1, 3)])
    D = conductor(w)
    require(
        D == conductor(wm) == 781 == 11 * 71, 'D == conductor(wm) == 781 == 11 * 71'
    )
    require(
        gcd(rho(w), D) == 11 and qden(w) == 71, 'gcd(rho(w), D) == 11 and qden(w) == 71'
    )
    require(
        gcd(rho(wm), D) == 1 and qden(wm) == 781,
        'gcd(rho(wm), D) == 1 and qden(wm) == 781',
    )
    require(
        not poly_transfer(w, wm) and (not affine_transfer(w, wm)),
        'not poly_transfer(w, wm) and (not affine_transfer(w, wm))',
    )
    print(
        'merge family: (2,1),(2,1),(1,3) -> (4,2),(1,3) has no Z[1/6]-polynomial transfer (q 71 vs 781)'
    )


def stuck_three_blocks() -> None:
    """Exhaust the stated three-block obstruction cell."""
    K, A = (9, 15)
    D = 2**A - 3**K
    require(D == 13085 == 5 * 2617, 'D == 13085 == 5 * 2617')
    fewer = []
    three = []
    for w in necklaces(K, A):
        m = nblocks(w)
        if m <= 2:
            fewer.append(w)
            require(qden(w) == D, 'qden(w) == D')
        if m == 3 and qden(w) == 2617:
            three.append(w)
    require(
        len(fewer) == 21 and len(three) == 10, 'len(fewer) == 21 and len(three) == 10'
    )
    for w in three:
        require(primitive(w) and xmin(w) > 1, 'primitive(w) and xmin(w) > 1')
        require(
            all(not poly_transfer(w, v) for v in fewer),
            'all((not poly_transfer(w, v) for v in fewer))',
        )
    best = max(three, key=xmin)
    require(best == (1, 1, 2, 1, 1, 4, 1, 1, 3), 'best == (1, 1, 2, 1, 1, 4, 1, 1, 3)')
    require(xmin(best) > Fr(61, 20), 'xmin(best) > Fr(61, 20)')
    print(
        'stuck: all 21 necklaces with <=2 blocks at (9,15) have q=13085; the 10 primitive three-block',
        'necklaces with q=2617 admit no transfer to fewer blocks; best x_min',
        float(xmin(best)),
    )


def calibration_two_to_one() -> None:
    """Check the primitive two-block counterexample."""
    w = word([(1, 1), (7, 4)])
    w1 = word([(8, 5)])
    require(
        (len(w), sum(w)) == (len(w1), sum(w1)) == (8, 13),
        '(len(w), sum(w)) == (len(w1), sum(w1)) == (8, 13)',
    )
    D = conductor(w)
    require(D == 1631 == 7 * 233, 'D == 1631 == 7 * 233')
    require(qden(w) == 233 and qden(w1) == 1631, 'qden(w) == 233 and qden(w1) == 1631')
    require(primitive(w) and xmin(w) > 5, 'primitive(w) and xmin(w) > 5')
    require(not poly_transfer(w, w1), 'not poly_transfer(w, w1)')
    print(
        'calibration: two-block (1,1),(7,4) at (8,13) has no transfer to its one-block word'
    )


def controls() -> None:
    """Check the denominator criteria on sign and multiplier controls."""
    w = (1, 1, 1, 2, 1, 1, 4)
    require(
        conductor(w) == -139
        and xval(w) == -17
        and (qden(w) == 1)
        and (nblocks(w) == 2),
        'conductor(w) == -139 and xval(w) == -17 and (qden(w) == 1) and (nblocks(w) == 2)',
    )
    w1 = word([(7, 4)])
    require(
        (len(w1), sum(w1)) == (7, 11) and qden(w1) == 139,
        '(len(w1), sum(w1)) == (7, 11) and qden(w1) == 139',
    )
    require(not poly_transfer(w, w1), 'not poly_transfer(w, w1)')
    require(
        xval((1,)) == -1 and xval((1, 2)) == -5,
        'xval((1,)) == -1 and xval((1, 2)) == -5',
    )
    for K in range(3, 9):
        require(xval((2,) * K) == 1, 'xval((2,) * K) == 1')
        require(
            all(qden(v) > 1 for v in necklaces(K, 2 * K) if nblocks(v) <= 2),
            'all((qden(v) > 1 for v in necklaces(K, 2 * K) if nblocks(v) <= 2))',
        )
    require(
        Fr(rho((1, 1, 5), 5), conductor((1, 1, 5), 5)) == 13,
        'Fr(rho((1, 1, 5), 5), conductor((1, 1, 5), 5)) == 13',
    )
    require(
        Fr(rho((1, 3, 3), 5), conductor((1, 3, 3), 5)) == 17,
        'Fr(rho((1, 3, 3), 5), conductor((1, 3, 3), 5)) == 17',
    )
    require(
        nblocks((1, 1, 5)) == 1 and nblocks((1, 3, 3)) == 2,
        'nblocks((1, 1, 5)) == 1 and nblocks((1, 3, 3)) == 2',
    )
    print(
        'controls: -17 cycle cannot transfer to its one-block word; trivial powers block same-(K,A)',
        'descent; 5x+1 13/17 both integral (transfer exists, no contradiction)',
    )


def sign_controls() -> None:
    """Reconstruct each required actual integer control orbit."""
    for multiplier, offset, word_, start in (
        (3, -1, (1, 2), 5),
        (3, -1, (1, 1, 1, 2, 1, 1, 4), 17),
        (3, 1, (1,), -1),
        (3, 1, (1, 2), -5),
        (3, 1, (1, 1, 1, 2, 1, 1, 4), -17),
        (5, 1, (1, 1, 5), 13),
        (5, 1, (1, 3, 3), 17),
    ):
        value = Fr(start)
        for exponent in word_:
            value = (multiplier * value + offset) / 2**exponent
            require(
                value.denominator == 1 and value.numerator % 2,
                'exact odd integer control',
            )
        require(value == start, 'control closes')
        if multiplier == 3:
            require(conductor(word_) < 0, 'sign controls fail positive conductor')


def main() -> int:
    """Run all finite witnesses and algebraic sanity checks."""
    evidence_parser('Exact author evidence for L1059.', quick=False).parse_args()
    check_criterion_algebra()
    first_test()
    merge_family_failure()
    stuck_three_blocks()
    calibration_two_to_one()
    controls()
    sign_controls()
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
