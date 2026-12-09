#!/usr/bin/env python3
"""Exact rational and 110-dps mpmath.iv verification for L13708.

Verifies:
  1. Clause (a): Group-1/2 marginal-retention budgets, signed/translated
     parity lift for d in {-1, 1, 5} (3,060 exact identities), and L13632-backed
     B^(-0.0781) tilted-head margin & Nashida ratio (> 22,275x).
  2. Clause (b): exact integer 1 - H_2(0.58) > 0.018, exact rational (X, z)
     recurrence & upward-rounded 14-state integer recurrence (sum = 5451578319),
     c_long = 1.756 * 0.631, and clock < 15.513 < 16 (s=0 upper bound 13.225748).
  3. Clause (c): exact two-window negative-variation minimum > 1/K and total
     duration < 4 for K = 42 (Schedule I+II) and K = 224 (Schedule II+II).
  4. Clause (d): exact 697/2304 chord bound, b_0 < 0.908253 & m = 1/175
     pullback < 0.955, and zero-import single-peak obstruction.
"""

from __future__ import annotations

import sys
import time
from fractions import Fraction
from typing import Any

import mpmath as _mp  # type: ignore[import-untyped]

from tools import Checker, evidence_parser

iv: Any = _mp.iv

iv.dps = 110


def ceildiv(a: int, b: int) -> int:
    """Return exact integer ceiling ceil(a / b) for b > 0."""
    return -((-a) // b)


def iv_gt(lhs: object, rhs: object) -> bool:
    """Return True iff interval lhs > interval rhs."""
    return bool(lhs.a > rhs.b)  # type: ignore[attr-defined]


def iv_lt(lhs: object, rhs: object) -> bool:
    """Return True iff interval lhs < interval rhs."""
    return bool(lhs.b < rhs.a)  # type: ignore[attr-defined]


def check_signed_parity_lift() -> bool:
    """Verify exact T_d(d u) = d T_1(u) parity lift on translated intervals for d in {-1, 1, 5}."""
    identities = 0
    for d in (-1, 1, 5):
        for n in range(1, 9):
            mod = 1 << n
            for start in (-3 * mod + 7, 2 * mod + 11):
                words: set[int] = set()
                for x in range(start, start + mod):
                    y = x
                    z = (pow(d, -1, mod) * x) % mod
                    word = 0
                    a = 0
                    c_off = 0
                    for i in range(n):
                        bit = y & 1
                        if bit != (z & 1):
                            return False
                        word += bit << i
                        if bit:
                            a += 1
                            c_off = 3 * c_off + (1 << i)
                        y = (3 * y + d if bit else y) // 2
                        z = (3 * z + 1 if bit else z) // 2
                    if mod * y != (3**a) * x + d * c_off:
                        return False
                    words.add(word)
                    identities += 1
                if len(words) != mod:
                    return False
    return identities == 3060


def check_clause_a(alpha: object) -> bool:
    """Verify Group-1/2 budgets, signed lift, and L13632-backed B^(-0.0781) transfer."""
    # Group-1/2 marginal retention check: t_k >= 1/12, gamma in (0, 1] => t_k^- >= 0, t_k^+ <= 1
    for k in (12, 14, 26, 30):
        tk = Fraction(k - 1, k)
        if not (tk >= Fraction(1, 12) and tk - Fraction(1, 11) * (1 - tk) >= 0):
            return False
    # Concrete budget lower bounds at L = 1.756, u in [0.204999, 0.205]
    l_val = Fraction(1756, 1000)
    b0 = l_val - 1
    u_hi = Fraction(205, 1000)
    u_lo = u_hi - Fraction(1, 10**6)
    ta = Fraction(11, 12)
    b1_lo = (b0 - ta * u_hi) / (l_val - u_hi)
    b2_lo = ta * (b0 - u_hi) / (l_val - u_hi)
    b3_lo = b0 / (l_val - u_lo)
    if not (
        int(b1_lo * 10**8) == 36626907
        and int(b2_lo * 10**8) == 32565011
        and int(b3_lo * 10**8) == 48742715
    ):
        return False

    # L13632-backed unconditional B^(-0.0781) transfer
    p0 = iv.mpf(15773) / 25000
    c_tilt = iv.mpf(1) / (1 << 18)
    nu = Fraction(5761472256199, 6250000000000)
    beta = Fraction(9219, 10000)
    nashida_ratio = iv.mpf('0.0781') / iv.mpf('3.5061397668e-6')
    return (
        check_signed_parity_lift()
        and iv_lt(2 * c_tilt, 1 - alpha * p0)  # type: ignore[operator]
        and nu < beta
        and (1 - beta == Fraction(781, 10000))
        and iv_gt(nashida_ratio, iv.mpf(22275))
    )


def check_clause_b(alpha: object) -> bool:
    """Verify exact 14-state light-drop-monotone clock recurrence and < 15.513 < 16 bound."""
    ent_ok = ((29**29) * (21**21)) ** 500 * (2**24550) > 50**25000
    b_star = Fraction(82506, 1000000)
    c_star = Fraction(587, 1000)
    e_val = Fraction(18, 1000)
    p_val = Fraction(58, 100)

    # Exact rational (X, z) dominance recurrence
    z = b_star
    x_exact = Fraction(1)
    tot_exact = Fraction(0)
    n_exact = 0
    while True:
        tot_exact += x_exact
        n_exact += 1
        if z >= c_star:
            break
        w = z / c_star
        z_next = (z - (b_star - e_val) * w) / (1 - w)
        if not (z_next > z):
            return False
        z = z_next
        x_exact *= 1 - w

    # Exact upward-rounded 10^(-9) integer recurrence
    xi = 10**9
    si = 0
    ni = 0
    while xi > 0:
        si += xi
        ni += 1
        xi = max(0, ceildiv(522494 * xi - 18000 * 10**9, 587000))

    c_long = Fraction(1756, 1000) * Fraction(631, 1000)
    light_hi = p_val / (1 - p_val * Fraction(1584963, 1000000))
    clk_s1 = 14 * c_long
    clk_s0 = c_long * Fraction(si, 10**9) + light_hi
    return (
        ent_ok
        and n_exact == 14
        and ni == 14
        and si == 5451578319
        and tot_exact < Fraction(si, 10**9)
        and iv_lt(1 / alpha, iv.mpf('0.631'))  # type: ignore[operator]
        and iv_lt(alpha, iv.mpf('1.584963'))
        and clk_s1 == Fraction(15512504, 10**6)
        and clk_s1 < Fraction(15513, 1000)
        and clk_s0 > Fraction(13225747, 10**6)
        and clk_s0 < Fraction(13225748, 10**6)
        and clk_s0 < Fraction(15513, 1000)
        and Fraction(41252, 10**6) < b_star / 2
    )


def check_clause_c() -> bool:
    """Verify two-window negative-variation minimum > 1/K and duration < 4 for K = 42, 224."""
    c0 = Fraction(908208, 10**6)
    m0 = Fraction(45031, 10**5)
    for k_val, t_val, c_s, neg_s, m_s, pb_bound in (
        (
            42,
            Fraction(9159799, 10**7),
            Fraction(91011, 10**5),
            Fraction(39710, 10**5),
            Fraction(1129, 10**4),
            Fraction(95799, 10**5),
        ),
        (
            224,
            Fraction(9099999, 10**7),
            c0,
            m0,
            Fraction(34, 1000),
            Fraction(955, 1000),
        ),
    ):
        q_s = neg_s - m_s
        if not (m_s / q_s < c0 / m0):
            return False
        min_var = (t_val - c_s + m_s * (t_val / c0 - 1)) / q_s
        b_max = (q_s / k_val + c_s - t_val) / m_s
        dur = Fraction(52, 27) * (1 + (b_max + Fraction(1, k_val)) / 2) + 2 * (
            1 + b_max
        )
        pullback = (1 + t_val) / 2
        if not (min_var > Fraction(1, k_val) and dur < 4 and pullback < pb_bound):
            return False
    return True


def check_clause_d() -> bool:
    """Verify exact 697/2304 chord bound, m = 1/175 pullback, and single-peak obstruction."""
    chord_coeff = Fraction(1, 4) + (Fraction(11, 24) ** 2) / 4
    b0_val = Fraction(24, 13) * Fraction(491970, 10**6)
    head_175 = b0_val + chord_coeff * Fraction(1, 175)
    if not (
        chord_coeff == Fraction(697, 2304)
        and b0_val < Fraction(908253, 10**6)
        and head_175 < Fraction(910, 1000)
        and (1 + head_175) / 2 < Fraction(955, 1000)
    ):
        return False

    # Single-peak obstruction B(t) = min(t, L - t)/4
    l_ex = Fraction(2)

    def b_ex(t: Fraction) -> Fraction:
        return min(t, l_ex - t) / 4

    for parts in (
        [
            (Fraction(0), Fraction(1, 4)),
            (Fraction(3, 4), Fraction(5, 4)),
            (Fraction(3, 2), Fraction(7, 4)),
        ],
        [(Fraction(1, 5), Fraction(4, 5)), (Fraction(6, 5), Fraction(9, 5))],
        [
            (Fraction(0), Fraction(9, 10)),
            (Fraction(9, 10), Fraction(11, 10)),
            (Fraction(11, 10), Fraction(2)),
        ],
    ):
        u_tot = sum(b - a for a, b in parts)
        w_max = max(b - a for a, b in parts)
        tot_d = sum(abs(b_ex(b) - b_ex(a)) for a, b in parts)
        if not (tot_d >= (u_tot - w_max) / 4):
            return False
    return True


def main(argv: list[str] | None = None) -> int:
    """Run the L13708 verification suite and return the process exit code."""
    parser = evidence_parser(
        'Check L13708: Group-1/2 retention, L13632-backed B^(-0.0781), guarded clock, two-window stopping, 697/2304 chord.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13708 checks [{"quick" if quick else "full"}, iv.dps={iv.dps}]')

    alpha = iv.log(3) / iv.log(2)

    chk.check(
        'Clause (a): Group-1/2 budgets, 3,060 signed/translated parity lifts, L13632 B^(-0.0781) (> 22,275x Nashida)',
        check_clause_a(alpha),
    )
    chk.check(
        'Clause (b): 1 - H_2(0.58) > 0.018, exact 14-state clock recurrence (sum 5451578319, s=0 < 13.225748, < 15.513 < 16)',
        check_clause_b(alpha),
    )
    chk.check(
        'Clause (c): two-window negative-variation minimum > 1/K and duration < 4 for K = 42 and K = 224',
        check_clause_c(),
    )
    chk.check(
        'Clause (d): exact 697/2304 chord bound, m = 1/175 pullback < 0.955, and single-peak obstruction',
        check_clause_d(),
    )

    print(f'elapsed = {time.time() - t0:.2f}s')
    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
