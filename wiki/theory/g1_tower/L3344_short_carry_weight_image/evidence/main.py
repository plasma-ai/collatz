"""Exact budgets, integral deflations, and admissible-root controls."""

from __future__ import annotations

from fractions import Fraction
from math import gcd

from tools import Checker, evidence_parser


def norm(p: list[int]) -> int:
    """Sum the absolute coefficient values."""
    return sum(abs(x) for x in p)


def multiply_linear(p: list[int], c: int, d: int) -> list[int]:
    """Multiply by c+dX over the integers."""
    result = [0] * (len(p) + 1)
    for i, x in enumerate(p):
        result[i] += c * x
        result[i + 1] += d * x
    return result


def main() -> int:
    """Run the parameter and exact-root controls."""
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    for n in (8, 9, 16, 31, 64, 256):
        for j in (0, 1, 3, 8, n // 2, n):
            order, degree = 7 * n // 4, 8 * (j + 1)
            v, m = (n + 1) * (degree + 1), (order - n - 1) * (degree + j + 1)
            checker.check(
                f'n={n},J={j}: exact counting budget', v > m and 6 * (v - m) >= m
            )
    checker.check('3-specific leading budget', 3**4 < 2**7 < 5**4)
    for exponent in (8, 32, 128):
        intercept = 2**exponent - 1
        checker.check(
            'constant value repair spends the gain at M=1',
            gcd(1, intercept) == 1 and 1 + intercept == 2**exponent,
        )
    for p in ([1], [1, -2, 1], [2, 1, -2, -4, 4], [2, -9, 0, 3, 1]):
        checker.check('carry factor norm', norm(multiply_linear(p, -2, 1)) >= norm(p))
        for a in (3, 5):
            checker.check(
                f'a={a}: rational-point factor norm',
                norm(multiply_linear(p, 2, -a)) >= (a - 2) * norm(p),
            )
    controls = [
        (3, 1, 1, 2, [1, -2], [0, 1], (-1, 1)),
        (3, -1, 5, 4, [1, 0, -2], [0, 0, -1], (1, -1)),
        (5, 1, 1, 4, [1, 0, -8], [0, 0, 7], (-1, 1)),
    ]
    for a, eta, seed, kappa, p, b, expected in controls:
        d = max(len(p), len(b)) - 1
        pp = sum((v * Fraction(2, a) ** i for i, v in enumerate(p)), Fraction(0))
        bb = sum((v * Fraction(2, a) ** i for i, v in enumerate(b)), Fraction(0))
        aa, bb = int(kappa * a**d * pp), int(a**d * bb)
        content = gcd(aa, bb)
        checker.check(
            f'a={a},eta={eta}: complete primitive control',
            (aa // content, bb // content) == expected,
        )
        checker.check(
            f'a={a},eta={eta}: one actual positive bank',
            (a - 2) * seed + eta == kappa and aa + bb == 0,
        )
        state = seed
        visited = []
        while state not in visited:
            visited.append(state)
            state = (a * state + eta) // 2 if state % 2 else state // 2
        checker.check(
            f'a={a},eta={eta}: actual cycle',
            state == seed and all(x > 0 for x in visited),
        )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
