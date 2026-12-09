#!/usr/bin/env python3
"""Exact-integer check of the 2-adic Tschakaloff transposition.

Reproduces every number behind the corridor verdict: Zudilin's clearing
keeps A_n, B_n integral at (3,2); the predicted 2-adic valuation
v2(B_n T - A_n) = e(n^2 + nm) + e(n+m)(n+m+1)/2 is exact on every row;
the margin v2 - log2 max(|A|,|B|) is negative on the beta = 0 fence
slice at (3,2), positive at beta = 3/5 and 55/89 (the golden corridor),
hugely negative for the out-of-window pair (7,2), positive for the
below-3/2 pair (5,4) at beta = 0; and the mutation control fires:
dropping the q1^{m(m-1)/2} clearing factor leaves denominator exactly
3^36 at (n, m) = (16, 9).

Every check is exit-determining: falsifying any asserted sign, the
valuation identity, or the mutation denominator flips the exit.
"""

from __future__ import annotations

import math
from fractions import Fraction


def v2(x: int) -> int | None:
    """Return the 2-adic valuation of x, or None if x == 0."""
    if x == 0:
        return None
    v = 0
    while x % 2 == 0:
        x //= 2
        v += 1
    return v


def build_AB(
    n: int,
    bnum: int,
    bden: int,
    q1: int,
    q2: int,
    drop_q1_clear: bool = False,
) -> tuple[int, int, Fraction, Fraction]:
    """Construct the cleared Tschakaloff linear form coefficients (A, B)."""
    q = Fraction(q1, q2)
    m = (bnum * n) // bden
    C = [Fraction(1)]  # R(T;q) = prod (1 - q^j T)
    for j in range(1, n + 1):
        qj = q**j
        new = [*C, Fraction(0)]
        for k in range(len(C), 0, -1):
            new[k] = new[k] - qj * C[k - 1]
        C = new
    Bp = sum(C[k] * q ** (k * (k - 1) // 2 + k * m) for k in range(n + 1))
    Ap = sum(
        C[k]
        * sum(
            q ** (k * (k - 1) // 2 + k * m - idx * (idx - 1) // 2)
            for idx in range(0, k + m + 1)
        )
        for k in range(n + 1)
    )
    clear = Fraction(q2) ** (n * (n + 1) // 2 + n * (n - 1) // 2 + n * m)
    if not drop_q1_clear:
        clear *= Fraction(q1) ** (m * (m - 1) // 2)
    return n, m, Ap * clear, Bp * clear


def t_2adic(q1: int, q2: int, K: int) -> int:
    """Return the 2-adic Tschakaloff value T(q1/q2) modulo 2^K."""
    e = v2(q2)
    if e is None:
        raise AssertionError(f'q2={q2} must be nonzero')
    M = 1 << K
    T = 0
    nu = 0
    while True:
        ee = nu * (nu - 1) // 2
        if e * ee >= K:
            break
        T = (T + pow(q2, ee, M) * pow(q1, -ee, M)) % M
        nu += 1
    return T


def run(
    tag: str,
    q1: int,
    q2: int,
    bnum: int,
    bden: int,
    ns: list[int],
) -> list[tuple[int, int]]:
    """Run one parameter slice, verify exact valuations, and return (v2, height) rows."""
    e = v2(q2)
    if e is None:
        raise AssertionError(f'{tag}: q2={q2} must be nonzero')
    margins: list[float] = []
    exact_rows: list[tuple[int, int]] = []
    for n0 in ns:
        n, m, A, B = build_AB(n0, bnum, bden, q1, q2)
        if not (A.denominator == 1 and B.denominator == 1):
            raise AssertionError(f'{tag}: clearing must keep A, B integral')
        A_int, B_int = A.numerator, B.numerator
        P = e * (n * n + n * m) + e * ((n + m) * (n + m + 1) // 2)
        K = P + 96
        r = (B_int * t_2adic(q1, q2, K) - A_int) % (1 << K)
        v = v2(r)
        if v is None or v >= K - 8:
            raise AssertionError(f'{tag}: form vanished mod 2^K')
        if v != P:
            raise AssertionError(
                f'{tag}: predicted valuation identity failed at n={n}: {v} != {P}'
            )
        height = max(abs(A_int), abs(B_int))
        if height <= 0:
            raise AssertionError(f'{tag}: zero height at n={n}')
        exact_rows.append((v, height))
        margins.append(v - math.log2(height))
    print(tag, [round(x, 1) for x in margins])
    return exact_rows


def main() -> int:
    """Verify all corridor slices, mutation control, and window certificates."""
    ns = [8, 12, 16, 20, 24, 28]
    s3a = run('S3a fence slice beta=0 at (3,2)', 3, 2, 0, 1, ns)
    if not all((1 << v) < height for v, height in s3a):
        raise AssertionError('beta=0 slice must FAIL at (3,2)')
    s3b = run('S3b golden corridor beta=3/5 at (3,2)', 3, 2, 3, 5, ns)
    if not all((1 << v) > height for v, height in s3b):
        raise AssertionError('beta=3/5 must PASS at (3,2)')
    s3c = run('S3c near-golden beta=55/89 at (3,2)', 3, 2, 55, 89, ns)
    if not all((1 << v) > height for v, height in s3c):
        raise AssertionError('beta=55/89 must PASS at (3,2)')
    m1 = run('M1 out-of-window (7,2)', 7, 2, 3, 5, ns)
    if not all((1 << (v + n * n)) < height for (v, height), n in zip(m1, ns)):
        raise AssertionError('(7,2) must fail hugely (window is real, two-sided)')
    s4 = run('S4 below-3/2 pair (5,4) beta=0', 5, 4, 0, 1, ns)
    if not all((1 << v) > height for v, height in s4):
        raise AssertionError('(5,4) must pass even at beta=0')

    _, m, A, _ = build_AB(16, 3, 5, 3, 2, drop_q1_clear=True)
    if m != 9:
        raise AssertionError(f'expected m == 9, got {m}')
    if A.denominator != 3**36:
        raise AssertionError(
            'mutation control: dropping the q1-clearing must leave '
            f'denominator exactly 3^36, got {A.denominator}'
        )
    print('mutation fired: q1-clearing sharp (denominator 3^36 at m=9)')

    for base, exp2, name in (
        (3**5, 2**8, '3^5 < 2^8'),
        (3**89, 2**144, '3^89 < 2^144'),
    ):
        if not (base < exp2):
            raise AssertionError(f'window certificate {name} failed')
    print(
        '2-adic Tschakaloff transposition green: 30/30 valuation '
        'identities exact, margin signs as predicted, mutation fired, '
        'window certificates hold'
    )
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
