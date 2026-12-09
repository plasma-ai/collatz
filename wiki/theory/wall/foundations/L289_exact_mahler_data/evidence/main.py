#!/usr/bin/env python3
"""Evidence for L289 (exact Mahler data).

What this checks
----------------
1. Parity indicator (1): the closed form c_0 = 0, c_k =
   (-1)^(k-1) 2^(k-1) matches the finite differences at 0 for
   k <= 60, and v_2(c_k) = k - 1 EXACTLY at every k >= 1 (slope
   exactly 1).
2. C-step (2): the closed form c_0 = 0, c_1 = 4, c_k =
   (-1)^(k-1) 2^(k-3) (5k + 4) matches the finite differences for
   k <= 60; v_2(c_k) = k - 3 + v_2(5k + 4) at every k >= 2, and
   v_2(c_k) = k - 3 exactly at every odd k (slope exactly 1, the
   5k + 4 factor never interferes on odd k).
3. Cylinder indicators (3): for every level m and every residue r,
   the exact rational generating function T^r (1+T)^(2^m - r - 1) /
   ((1+T)^(2^m) - T^(2^m)) reproduces the finite-difference
   coefficients out to k = 200; every nonzero coefficient obeys the
   valuation bound v_2(c_k) >= ceil((k - 2^m + 1)/2^(m-1)); and the
   bound is attained with EQUALITY at >= 140 of the first 200
   coefficients of the r = 0 cylinder (exact per-m counts 199, 148,
   145, 140 for m = 1..4: the tail slope is not better than
   1/2^(m-1) on that range). Anchor: m = 1, r = 1 reproduces the
   parity coefficients of leg 1.
4. Composition operator (4): the band U_{k,m} = 0 for
   3k + 1 < m <= 3k + 20 at every k in range (row-finiteness), and
   the operator identity c(f o C) = U c(f) holds coefficient by
   coefficient for f = parity and for all four level-2 cylinder
   indicators 1_{r mod 4}, with f's coefficients supplied by legs
   1 and 3 (not by finite differences of f o C).
5. Two-branch transforms (4d): binom(2y, m) = sum_j binom(j, m-j)
   2^(2j-m) binom(y, j) and binom(3y+1, m) = sum_j binom(y, j)
   (t_j(m-j) + t_j(m-1-j)), t_j(n) = [T^n](3 + 3T + T^2)^j, both
   exactly for y <= 40, m <= 12.
6. Window growth (4b): g^n(K) = 3^n K + (3^n - 1)/2 for
   g(K) = 3K + 1, checked by iteration for K <= 8, n <= 12.

Exact integer arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: ~0.15 s (--quick: cylinder levels m <= 2, operator band
k <= 20), ~0.4 s (default = full: cylinder levels m <= 4 with the
attainment counts, operator band k <= 40).
"""

from __future__ import annotations

import sys
from math import comb
from typing import Any

from tools import Checker, evidence_parser, v2

# ------------------------------------------------------ the map C


def c_extended(n: Any) -> Any:
    """The residue-branch formula literally (the tools map is Z+-domain; the 2-adic extension applies the same formula, and Mahler coefficients evaluate it at nonnegative integers)."""
    return 3 * n + 1 if n % 2 else n // 2


def parity(n: Any) -> Any:
    """Compute parity."""
    return n % 2


def mahler(f: Any, K: Any) -> Any:
    """First K+1 Mahler coefficients of f via finite differences at 0 (exact integers for integer-valued f)."""
    return [
        sum((-1) ** (k - j) * comb(k, j) * f(j) for j in range(k + 1))
        for k in range(K + 1)
    ]


# ------------------------------------------- generating functions


def poly_mul(p: Any, q: Any) -> Any:
    """Compute poly mul."""
    r = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            r[i + j] += a * b
    return r


def series_div(num: Any, den: Any, K: Any) -> Any:
    """First K+1 coefficients of num/den as exact integers (den[0] == 1 makes the recurrence integral)."""
    if not (den[0] == 1):
        raise AssertionError('check failed: den[0] == 1')
    c = []
    for n in range(K + 1):
        acc = num[n] if n < len(num) else 0
        for i in range(1, min(n, len(den) - 1) + 1):
            acc -= den[i] * c[n - i]
        c.append(acc)
    return c


def cylinder_gf_coeffs(m: Any, r: Any, K: Any) -> Any:
    """Coefficients of T^r (1+T)^(2^m - r - 1) / ((1+T)^(2^m) - T^(2^m)) out to k = K."""
    M = 2**m
    den = [comb(M, i) for i in range(M)]  # degree M-1 after the T^M cancel
    num = poly_mul([0] * r + [1], [comb(M - r - 1, i) for i in range(M - r)])
    return series_div(num, den, K)


def ceil_div(a: Any, b: Any) -> Any:
    """Compute ceil div."""
    return -((-a) // b)


# ----------------------------------------------------------- legs

PARITY_K = 60


def parity_coefficient(k: Any) -> Any:
    """Compute parity coefficient."""
    return 0 if k == 0 else (-1) ** (k - 1) * 2 ** (k - 1)


def check_parity(checker: Checker) -> None:
    """Check parity."""
    got = mahler(parity, PARITY_K)
    want = [parity_coefficient(k) for k in range(PARITY_K + 1)]
    checker.check(
        f'parity closed form c_k = (-1)^(k-1) 2^(k-1) matches finite '
        f'differences, k <= {PARITY_K}',
        got == want,
    )
    checker.check(
        'parity valuation exact: v_2(c_k) = k - 1 at every k >= 1',
        all(v2(got[k]) == k - 1 for k in range(1, PARITY_K + 1)),
    )


def c_step_coefficient(k: Any) -> Any:
    """Compute c step coefficient."""
    if k == 0:
        return 0
    if k == 1:
        return 4
    return (-1) ** (k - 1) * ((5 * k + 4) * 2**k) // 8


def check_c_step(checker: Checker) -> None:
    """Check c step."""
    got = mahler(c_extended, PARITY_K)
    want = [c_step_coefficient(k) for k in range(PARITY_K + 1)]
    checker.check(
        f'C-step closed form c_1 = 4, c_k = (-1)^(k-1) 2^(k-3) (5k+4) '
        f'matches finite differences, k <= {PARITY_K}',
        got == want,
    )
    checker.check(
        'C-step valuation v_2(c_k) = k - 3 + v_2(5k+4) at every k >= 2',
        all(v2(got[k]) == k - 3 + v2(5 * k + 4) for k in range(2, PARITY_K + 1)),
    )
    checker.check(
        'C-step slope exactly 1: v_2(c_k) = k - 3 at every odd k >= 3',
        all(v2(got[k]) == k - 3 for k in range(3, PARITY_K + 1, 2)),
    )


CYL_K = 200
ATTAINMENT = {1: 199, 2: 148, 3: 145, 4: 140}


def check_cylinders(checker: Checker, m_max: Any) -> None:
    """Check cylinders."""
    for m in range(1, m_max + 1):
        M = 2**m
        ok_gf = ok_val = True
        attained0 = 0
        for r in range(M):
            got = cylinder_gf_coeffs(m, r, CYL_K)
            want = mahler(lambda j, rr=r, mm=M: 1 if j % mm == rr else 0, CYL_K)
            ok_gf = ok_gf and got == want
            for k in range(CYL_K + 1):
                if got[k] != 0 and v2(got[k]) < ceil_div(k - M + 1, 2 ** (m - 1)):
                    ok_val = False
            if r == 0:
                attained0 = sum(
                    1
                    for k in range(M, CYL_K + 1)
                    if got[k] != 0 and v2(got[k]) == ceil_div(k - M + 1, 2 ** (m - 1))
                )
        checker.check(
            f'cylinder generating function = finite differences, '
            f'm = {m}, all r, k <= {CYL_K}',
            ok_gf,
        )
        checker.check(
            f'cylinder valuation bound v_2(c_k) >= '
            f'ceil((k - 2^m + 1)/2^(m-1)), m = {m}',
            ok_val,
        )
        checker.check(
            f'slope attainment r = 0, m = {m}: equality at '
            f'{attained0} >= 140 of the first {CYL_K} coefficients '
            f'(exact count {ATTAINMENT[m]})',
            attained0 == ATTAINMENT[m] and attained0 >= 140,
        )
    anchor = cylinder_gf_coeffs(1, 1, PARITY_K)
    checker.check(
        'anchor: m = 1, r = 1 generating function reproduces the parity coefficients',
        anchor == [parity_coefficient(k) for k in range(PARITY_K + 1)],
    )


def u_entry(k: Any, m: Any) -> Any:
    """Compute u entry."""
    return sum(
        (-1) ** (k - j) * comb(k, j) * comb(c_extended(j), m) for j in range(k + 1)
    )


def check_operator(checker: Checker, k_max: Any) -> None:
    """Check operator."""
    checker.check(
        f'band: U_(k,m) = 0 for 3k+1 < m <= 3k+20, k <= {k_max}',
        all(
            u_entry(k, m) == 0
            for k in range(k_max + 1)
            for m in range(3 * k + 2, 3 * k + 21)
        ),
    )

    def compose_via_u(coeffs: Any, k: Any) -> Any:
        return sum(u_entry(k, m) * coeffs[m] for m in range(3 * k + 2))

    cf = [parity_coefficient(k) for k in range(3 * k_max + 2)]
    direct = mahler(lambda j: parity(c_extended(j)), k_max)
    checker.check(
        f'operator identity c(parity o C) = U c(parity), k <= {k_max}',
        direct == [compose_via_u(cf, k) for k in range(k_max + 1)],
    )
    ok = True
    for r in range(4):
        cf4 = cylinder_gf_coeffs(2, r, 3 * k_max + 1)
        direct = mahler(lambda j, rr=r: 1 if c_extended(j) % 4 == rr else 0, k_max)
        ok = ok and direct == [compose_via_u(cf4, k) for k in range(k_max + 1)]
    checker.check(
        f'operator identity c(1_(r mod 4) o C) = U c(1_(r mod 4)), all r, k <= {k_max}',
        ok,
    )


def trinomial(j: Any, n: Any) -> Any:
    """[T^n] (3 + 3T + T^2)^j, exact."""
    p = [1]
    for _ in range(j):
        p = poly_mul(p, [3, 3, 1])
    return p[n] if 0 <= n < len(p) else 0


def check_transforms(checker: Checker) -> None:
    """Check transforms."""
    checker.check(
        'binom(2y, m) transform identity, y <= 40, m <= 12',
        all(
            comb(2 * y, m)
            == sum(
                comb(j, m - j) * 2 ** (2 * j - m) * comb(y, j)
                for j in range(ceil_div(m, 2), m + 1)
            )
            for y in range(41)
            for m in range(13)
        ),
    )
    checker.check(
        'binom(3y+1, m) transform identity, y <= 40, m <= 12',
        all(
            comb(3 * y + 1, m)
            == sum(
                comb(y, j) * (trinomial(j, m - j) + trinomial(j, m - 1 - j))
                for j in range(m + 1)
            )
            for y in range(41)
            for m in range(13)
        ),
    )


def check_window_growth(checker: Checker) -> None:
    """Check window growth."""
    ok = True
    for K in range(9):
        w = K
        for n in range(1, 13):
            w = 3 * w + 1
            ok = ok and w == 3**n * K + (3**n - 1) // 2
    checker.check('window growth g^n(K) = 3^n K + (3^n - 1)/2, K <= 8, n <= 12', ok)


def main() -> Any:
    """Run the evidence verification suite."""
    arguments = evidence_parser(
        'Verify L289 (exact Mahler data): the parity and C-step closed '
        'forms with exact valuations, the cylinder generating functions '
        'with the level-m valuation bound and its attainment counts, '
        'the composition operator band and identity, the two-branch '
        'binomial transforms, and the window-growth formula.'
    ).parse_args()
    checker = Checker()
    m_max = 2 if arguments.quick else 4
    k_op = 20 if arguments.quick else 40
    check_parity(checker)
    check_c_step(checker)
    check_cylinders(checker, m_max)
    check_operator(checker, k_op)
    check_transforms(checker)
    check_window_growth(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
