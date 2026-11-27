"""Finite exact evidence for L3319 and its polynomial-head inequality.

Reconstruct both infinite-series residual recurrences, test the explicit
confinement bounds, and preserve the ordinary cyclic banks. No quick mode.
"""

from __future__ import annotations

import json
from fractions import Fraction as F
from math import gcd
from pathlib import Path

from flint import fmpz_poly as Poly

from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)
XI = F(2, 3)


def ck(value: object, label: str) -> None:
    """Keep every mathematical check active under optimized Python."""
    if not CHECKER.check(label, bool(value)):
        raise ArithmeticError(label)


def v2(value: int) -> int:
    """Exact order of a nonzero integer."""
    value = abs(value)
    if not value:
        raise ArithmeticError('valuation at zero')
    return (value & -value).bit_length() - 1


def construction(count: int) -> list[tuple[int, int]]:
    """Return support and coefficients, checking every finite residual."""
    r, v, p = -27, -1, 0
    total_one, total_xi = 0, F(0)
    source = []
    for j in range(count):
        ck(r < 0 and v < 0 and r % 2 and v % 2, 'negative odd states')
        ck((r - v + 2) % 4 == 0, 'two-point compatibility')
        ck(p == j * (j + 13) // 2, 'exact quadratic support')
        ck(-1 - total_one == 2**j * v, 'ordinary residual at one')
        ck(
            -27 - total_xi == F(2 ** (p + j) * r, 3**p),
            'ordinary rational residual at two thirds',
        )
        ck(v2(-1 - total_one) == j, 'exact residual order at one')
        residual = -27 - total_xi
        ck(
            v2(residual.numerator) - v2(residual.denominator) == p + j,
            'exact residual order at two thirds',
        )
        s = j + 7
        u0 = (r - 2 ** (s + 1)) % 2 ** (s + 2)
        choices = []
        for u in (u0, u0 + 2 ** (s + 2)):
            ck((r - u) % 2 ** (s + 1) == 0, 'integral next residual')
            rn = 3**s * (r - u) // 2 ** (s + 1)
            vn = (v - u) // 2
            ck(rn < 0 and vn < 0 and rn % 2 and vn % 2, 'odd candidate states')
            if (rn - vn + 2) % 4 == 0:
                choices.append((u, rn, vn))
        ck(len(choices) == 1, 'unique compatible positive unit')
        u, r, v = choices[0]
        c = 2**j * u
        ck(0 < u < 2 ** (j + 10) and v2(c) == j, 'unit bound and exact clock order')
        if j == 0:
            ck(u == 741 and 1 + c != 2, 'finite literal-power identity fails')
        source.append((p, c))
        total_one += c
        total_xi += c * XI**p
        p += s
    ck(-1 - total_one == 2**count * v, 'last residual at one')
    ck(-27 - total_xi == F(2 ** (p + count) * r, 3**p), 'last residual at two thirds')
    ck(F(1, 2) > 4 * XI**7, 'geometric real majorant ratio')
    ck(total_xi < 1024 / (1 - 4 * XI**7) < 2048, 'bounded positive real prefix')
    return source


def evaluate(coefficients: list[int]) -> F:
    """Exact ordinary value."""
    return sum((F(c) * XI**i for i, c in enumerate(coefficients)), F(0))


def norm(coefficients: list[int]) -> F:
    """Exact weighted coefficient norm."""
    return evaluate([abs(c) for c in coefficients])


def polynomial_heads() -> None:
    """Test finite inequalities even when the real infinite source diverges."""
    for D in (12, 24, 48):
        m, K = 3, D // 2
        for c in (
            [1 + (17 * i * i + 5 * i) % 13 for i in range(D + 1)],
            [4**i for i in range(D + 1)],
        ):
            for head in ([2, -1, 1], [-2, 1, -1], [-2, 3, 0]):
                H = list(head) + [0] * (D + 1 - m)
                T = [0] * (D + 1)
                T[K], T[D] = -3, 1
                B = [h + t for h, t in zip(H, T)]
                A = [sum(B[i] * c[k - i] for i in range(k + 1)) for k in range(D + 1)]
                M = evaluate(c)
                edge = M - evaluate(c[: D - m + 2])
                hx, bx, ax = evaluate(H), evaluate(B), evaluate(A)
                ck(abs(bx - hx) <= norm(T), 'finite head slope perturbation')
                ck(
                    abs(ax - hx * M) <= norm(H) * edge + norm(T) * M,
                    'finite head intercept perturbation',
                )
                if norm(T) + norm(H) * edge / M < abs(hx):
                    ck(bx * hx > 0 and ax * hx > 0, 'head cone gives both signs')


def explicit_bounds() -> None:
    """Exact boundary checks supplement the uniform written argument."""
    ck(2**3 < 3**2 and 3**5 < 2**8, 'strict logarithmic bounds')
    ck(81 + 24 * 2048 < 2**16, 'complete original-prefix price constant')
    for D in (256, 320, 512, 1024):
        L = (9 * D + 4) // 5
        K, m, q = 2 * D + 2 - L, D // 32, 2 ** (D // 32)
        tail_ratio = q * 3**m * XI**K
        edge_ratio = q * 3**m * m * 2 ** (D // 4 + 10) * XI ** (D - m + 1)
        ck(m <= K and m >= 1, 'valid separated head and tail')
        ck(tail_ratio < F(1, 4), 'explicit tail-to-head bound')
        ck(edge_ratio < F(1, 4), 'explicit terminal-mass bound')
        ck(
            8 * 2**16 * q * 3**D < 2 ** (L + 3),
            'positive integer size contradicts divisor',
        )


def literal_and_cycle_controls() -> None:
    """Restoring literal units forces the known seed-seven word."""
    r = -27
    states = []
    for _ in range(5):
        g = v2(r + 1)
        next_odd = -(r + 1) // 2**g
        s = v2(next_odd + 1)
        u = 2**g - 1
        rn = 3**s * (r - u) // 2 ** (g + s)
        ck(rn * 2 ** (g + s) == 3**s * (r - u), 'literal residual update is exact')
        states.append((g, s, next_odd))
        r = rn
    ck(
        states == [(1, 1, 13), (2, 1, 5), (3, 1, 1), (1, 1, 1), (1, 1, 1)],
        'seed seven literalization control',
    )
    ck(
        8 * (1 - 2 * XI) + XI**3 + 4 * XI**4 + 44 * XI**5 - 48 * XI**6 == 0,
        'seed-seven original-bank root',
    )
    ck(4 * (1 - 2 * XI**2) - XI**2 == 0, 'minus-sign cyclic root')
    xi5 = F(2, 5)
    ck(4 * (1 - 8 * xi5**2) + 7 * xi5**2 == 0, 'multiplier-five cyclic root')


def retained_literal_heads() -> None:
    """Verify two literal positive witnesses outside constant-term dominance."""
    cases = json.loads(Path(__file__).with_name('heads.json').read_text())
    ck(len(cases) == 2, 'complete finite head-witness set')
    for case in cases:
        D, L, m, K = (case[key] for key in ('D', 'L', 'm', 'K'))
        depth = case['initial_depth']
        p = j = 0
        values = {}
        while p < L + 2 * D + 100:
            values[p] = 2**j
            j += 1
            defect = j == 12 if case['kind'] == 'single12' else j % 12 == 0
            p += j + 6 + int(defect)
        c = [values.get(i, 0) for i in range(max(values) + 1)]
        ck(1 + sum(values.values()) == 2**j, 'literal finite cumulative-power identity')
        B = case['B']
        ck(len(B) == D + 1 and K == 2 * D + 2 - L, 'declared source cut')
        ck(not any(B[m:K]), 'retained head gap')
        product = Poly(B) * Poly(c)
        A = [int(product[i]) for i in range(D + 1)]
        residual = product - Poly(A)
        ck(not any(residual[i] for i in range(L)), 'complete literal formal contact')
        raw_order = min(
            i + v2(int(residual[i])) for i in range(len(residual)) if residual[i]
        )
        ck(p + j > raw_order, 'omitted infinite source cannot lower precision')
        hx = evaluate(B[:m])
        tn = norm([0] * K + B[K:])
        mass = evaluate(c[: D + 1])
        edge = mass - evaluate(c[: D - m + 2])
        ck(tn + norm(B[:m]) * edge / mass < abs(hx), 'polynomial-head cone certificate')
        bx, ax = evaluate(B), evaluate(A)
        ck(
            bx * hx > 0 and ax * hx > 0,
            'both original evaluations have the certified sign',
        )
        ck(
            norm(B[1:]) * XI >= abs(B[0]),
            'constant-term dominance does not certify this row',
        )
        u = 3 ** (D + depth) * bx
        v = 2**depth * 3**D * ax
        price = 3 ** (D + depth) * (norm(B) + XI**depth * norm(A))
        ck(
            u.denominator == v.denominator == price.denominator == 1,
            'full original degree clears integers',
        )
        common = gcd(u.numerator, v.numerator)
        odd = common >> v2(common)
        ck(
            2 ** (raw_order + depth) * odd > 2 ** case['margin_bits'] * price,
            'exact positive paid margin after full original content',
        )


def main() -> int:
    """Run all exact finite obligations; the proof covers the infinite claims."""
    evidence_parser(__doc__, quick=False).parse_args()
    construction(80)
    polynomial_heads()
    explicit_bounds()
    literal_and_cycle_controls()
    retained_literal_heads()
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
