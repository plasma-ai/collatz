#!/usr/bin/env python3
"""Exact integer and 100-digit checks for L13578 (SDW sharpness on (V2) cycles).

Checks:

1. Clause (a) constants for m >= 14: convergent 1054/665, |I(6, 1/3)| > 3/665,
   k_14 = 1373 >= 665, log2(y_1) < 6.8354, and ratio > 0.28.
2. Exact integer verification (primitivity, divisibility, closure, oddness,
   a_j >= 1) of explicit (V2) witnesses for m = 1..13 (plus m = 14, 16, 18,
   20, 22 in full mode) with min ratio over m = 1..13 exceeding 0.39.
3. Clause (b) constants and direct 100-digit checks for all m in [650, 1500]
   ([650, 750] with --quick): W(650) > 1, block step factor > 1.14,
   b * Delta_b < 1.55, (3.79 + 1.55/26)*(25 + 24/26) < 100, and
   (1 - ratio) * m < 100.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13578_v2_rational_cycle_sdw_sharpness/evidence/main.py
"""

from __future__ import annotations

import math
import sys
from decimal import Decimal, localcontext

from tools import Checker, evidence_parser


def log2_dec(x: Decimal) -> Decimal:
    """Return log2(x) in the active Decimal context."""
    return x.ln() / Decimal(2).ln()


def exp2_dec(x: Decimal) -> Decimal:
    """Return 2^x in the active Decimal context."""
    return (x * Decimal(2).ln()).exp()


def pow_dec(base: Decimal, exponent: Decimal) -> Decimal:
    """Return base**exponent for positive Decimal base."""
    return (exponent * base.ln()).exp()


def log2_int_dec(n: int) -> Decimal:
    """Return log2(n) for an arbitrarily large positive int in the active Decimal context."""
    bl = n.bit_length()
    shift = max(0, bl - 120)
    top = n >> shift
    return Decimal(shift) + log2_dec(Decimal(top))


def verify_v2_cycle_exact(
    ks: tuple[int, ...], ls: tuple[int, ...]
) -> tuple[bool, Decimal]:
    """Verify a (V2) cycle in exact integer arithmetic and return (is_primitive, ratio)."""
    m = len(ks)
    if any(k < 1 for k in ks) or any(lv < 1 for lv in ls):
        return False, Decimal(0)
    k_tot = sum(ks)
    n_tot = k_tot + sum(ls)
    delta = (1 << n_tot) - 3**k_tot
    if delta <= 0:
        return False, Decimal(0)

    pairs = list(zip(ks, ls))
    is_prim = all(pairs[s:] + pairs[:s] != pairs for s in range(1, m))

    pow2_exp = 0
    rem_k = k_tot - ks[0]
    num1 = 0
    for j in range(m):
        num1 += ((3**rem_k) * ((1 << ls[j]) - 1)) << pow2_exp
        if j + 1 < m:
            pow2_exp += ls[j] + ks[j + 1]
            rem_k -= ks[j + 1]

    nums = [num1]
    cur = num1
    for j in range(m - 1):
        rhs = (3 ** ks[j]) * cur + delta * ((1 << ls[j]) - 1)
        shift = ls[j] + ks[j + 1]
        if rhs & ((1 << shift) - 1):
            return False, Decimal(0)
        cur = rhs >> shift
        nums.append(cur)

    rhs_close = (3 ** ks[m - 1]) * cur + delta * ((1 << ls[m - 1]) - 1)
    shift_close = ls[m - 1] + ks[0]
    if (rhs_close & ((1 << shift_close) - 1)) != 0 or (
        rhs_close >> shift_close
    ) != num1:
        return False, Decimal(0)

    if any((nj & 1) == 0 or nj < delta for nj in nums):
        return False, Decimal(0)

    with localcontext() as ctx:
        ctx.prec = 100
        alpha = log2_dec(Decimal(3))
        log2_d = log2_int_dec(delta)
        log2_ys = [Decimal(ks[j]) + log2_int_dec(nums[j]) - log2_d for j in range(m)]
        log2_ymin = min(log2_ys)
        s_m = (pow_dec(alpha, Decimal(m)) - Decimal(1)) / (alpha - Decimal(1))
        ratio = Decimal(k_tot) / (s_m * log2_ymin)
    return is_prim, ratio


def find_witness(m: int) -> tuple[tuple[int, ...], tuple[int, ...]]:
    """Find a primitive single-big-gap (V2) witness for m >= 5."""
    alpha_f = math.log2(3)
    ln2_f = math.log(2)
    s_m = (alpha_f**m - 1.0) / (alpha_f - 1.0)
    best: tuple[float, tuple[int, ...], tuple[int, ...]] | None = None
    b_hi = min(20, int(0.65 * math.log2(s_m)) + 6)
    for b in range(4, b_hi):
        ks_max = [b]
        for _ in range(m - 1):
            ks_max.append(max(1, math.floor(alpha_f * ks_max[-1] - 1.0)))
        k_hi = sum(ks_max)
        prefix_sum = sum(ks_max[:-1])
        k_lo = max(prefix_sum + 1, k_hi - 30000)
        target = -math.log(1.0 - 2.0 ** (-b)) / ln2_f
        for k_val in range(k_hi, k_lo - 1, -1):
            n_val = math.floor(k_val * alpha_f) + 1
            margin = n_val - k_val * alpha_f
            if 0.0 < margin < target * 0.999999:
                ks = (*ks_max[:-1], k_val - prefix_sum)
                ls = (*([1] * (m - 1)), n_val - k_val - (m - 1))
                if ls[-1] >= 2 and ks[-1] >= 1:
                    est_y = -math.log2(1.0 - 2.0 ** (-margin))
                    sc = k_val / (s_m * est_y)
                    if best is None or sc > best[0]:
                        best = (sc, ks, ls)
    if best is None:
        msg = f'no witness found for m={m}'
        raise RuntimeError(msg)
    return best[1], best[2]


def check_clause_a_constants(checker: Checker) -> None:
    """Verify the m >= 14 analytic constants of clause (a)."""
    with localcontext() as ctx:
        ctx.prec = 100
        alpha = log2_dec(Decimal(3))
        ln2 = Decimal(2).ln()
        p8, q8 = 1054, 665
        err8 = abs(alpha - Decimal(p8) / Decimal(q8))
        checker.check(
            'convergent 1054/665 is coprime and within 1/665^2 of log2 3',
            math.gcd(p8, q8) == 1 and err8 < Decimal(1) / Decimal(q8 * q8),
        )

        lo = (Decimal(2) / Decimal(3)) / (Decimal(64) * ln2)
        hi = (Decimal(1) - Decimal(1) / Decimal(256)) / (Decimal(64) * ln2)
        checker.check('|I(6, 1/3)| > 3/665', (hi - lo) > Decimal(3) / Decimal(q8))

        ks = [6]
        for _ in range(1, 15):
            ks.append(int(alpha * Decimal(ks[-1]) - Decimal(1)))
        k_min_14 = sum(ks[:13]) + 1
        checker.check(
            'greedy sequence at b = 6 has k_14 = 1373 >= 665 and G > 8',
            ks[13] == 1373
            and ks[13] >= q8
            and Decimal('0.584') * Decimal(k_min_14) - Decimal(13) >= Decimal(8),
        )

        c_star = Decimal(2) / (alpha - Decimal(1))
        r_ub = Decimal(2) * exp2_dec(-Decimal(6) * (alpha - Decimal(1)))
        delta_lb = (Decimal(2) / Decimal(3) - exp2_dec(Decimal(-7))) * exp2_dec(
            Decimal(-6)
        )
        log2_y1_ub = log2_dec((Decimal(1) + r_ub) / delta_lb)
        s14 = (pow_dec(alpha, Decimal(14)) - Decimal(1)) / (alpha - Decimal(1))
        ratio_lb = ((Decimal(6) - c_star) - Decimal(664) / s14) / Decimal('6.8354')
        checker.check(
            'm >= 14 satisfies log2(y_1) < 6.8354 and monotone ratio bound > 0.28',
            log2_y1_ub < Decimal('6.8354') and ratio_lb > Decimal('0.28'),
        )


def check_clause_a_witnesses(checker: Checker, quick: bool) -> None:
    """Verify exact primitive (V2) witnesses for m = 1..13 (plus spot checks up to m = 22)."""
    witnesses: dict[int, tuple[tuple[int, ...], tuple[int, ...]]] = {
        1: ((1,), (1,)),
        2: ((1, 4), (2, 1)),
        3: ((5, 5, 7), (1, 2, 7)),
        4: ((6, 9, 13, 13), (1, 1, 1, 21)),
    }
    ms = list(range(5, 14)) if quick else [*range(5, 14), 14, 16, 18, 20, 22]
    for m in ms:
        witnesses[m] = find_witness(m)

    all_ok = True
    min_ratio_1_13 = Decimal(10)
    for m, (ks, ls) in sorted(witnesses.items()):
        is_prim, ratio = verify_v2_cycle_exact(ks, ls)
        if not is_prim:
            all_ok = False
        if m <= 13 and ratio < min_ratio_1_13:
            min_ratio_1_13 = ratio
    checker.check(
        'all explicit witnesses are exact primitive (V2) cycles with min ratio on m = 1..13 exceeding 0.39',
        all_ok and min_ratio_1_13 > Decimal('0.39'),
    )


def check_clause_b(checker: Checker, quick: bool) -> None:
    """Verify clause (b) threshold m >= 650, block monotonicity, and m in [650, 1500]."""
    with localcontext() as ctx:
        ctx.prec = 100
        alpha = log2_dec(Decimal(3))
        ln2 = Decimal(2).ln()
        c_star = Decimal(2) / (alpha - Decimal(1))
        exp_10_133 = Decimal(10) / Decimal(133)

        b0, m0 = 26, 650
        l_lb0 = int(
            ((Decimal(b0) - c_star) / Decimal(b0)) * pow_dec(alpha, Decimal(m0 - 1))
        )
        gap_ub0 = Decimal(3) * pow_dec(Decimal(360) / Decimal(l_lb0), exp_10_133)
        width_lb0 = (Decimal(1) / Decimal(b0) - exp2_dec(Decimal(-b0 - 2))) / (
            exp2_dec(Decimal(b0)) * ln2
        )
        step_factor = (Decimal(b0) / Decimal(2 * (b0 + 1))) * pow_dec(
            alpha, Decimal(250) / Decimal(133)
        )
        checker.check(
            'm = 650 satisfies W(650) > 1 and block step factor > 1.14',
            width_lb0 > gap_ub0
            and step_factor > Decimal('1.14')
            and Decimal(l_lb0) > Decimal('1e120'),
        )

        term1_ok = Decimal(52) * exp2_dec(
            Decimal(-26) * (alpha - Decimal(1))
        ) < Decimal('0.0014')
        term2_ok = Decimal(26) * exp2_dec(Decimal(-27)) < Decimal('2e-7')
        term3_ok = Decimal(25) / Decimal(26) - exp2_dec(Decimal(-27)) > Decimal(
            '0.96153'
        )
        b_delta_ub = (
            Decimal('0.0014') + Decimal('1.000001') / Decimal('0.96153')
        ) / ln2
        analytic_100 = (Decimal('3.79') + Decimal('1.55') / Decimal(26)) * (
            Decimal(25) + Decimal(24) / Decimal(26)
        )
        checker.check(
            'analytic Delta_b bound satisfies b*Delta_b < 1.55 and (3.79 + 1.55/26)*(25 + 24/26) < 100',
            term1_ok
            and term2_ok
            and term3_ok
            and b_delta_ub < Decimal('1.55')
            and analytic_100 < Decimal(100),
        )

        m_end = 750 if quick else 1500
        all_m_ok = True
        for m in range(650, m_end + 1):
            b = m // 25
            l_lb = int(
                ((Decimal(b) - c_star) / Decimal(b)) * pow_dec(alpha, Decimal(m - 1))
            )
            gap_ub = Decimal(3) * pow_dec(Decimal(360) / Decimal(l_lb), exp_10_133)
            width_lb = (Decimal(1) / Decimal(b) - exp2_dec(Decimal(-b - 2))) / (
                exp2_dec(Decimal(b)) * ln2
            )
            r_ub = Decimal(2) * exp2_dec(Decimal(-b) * (alpha - Decimal(1)))
            delta_fac = Decimal(1) - Decimal(1) / Decimal(b) - exp2_dec(Decimal(-b - 1))
            log2_y1_ub = Decimal(b) + log2_dec((Decimal(1) + r_ub) / delta_fac)
            ratio_lb = (Decimal(b) - Decimal('3.79')) / log2_y1_ub
            if not (
                width_lb > gap_ub
                and Decimal(b) * (log2_y1_ub - Decimal(b)) < Decimal('1.55')
                and (Decimal(1) - ratio_lb) * Decimal(m) < Decimal(100)
            ):
                all_m_ok = False
                break
        checker.check(
            f'direct 100-digit check passes for every m in [650, {m_end}]',
            all_m_ok,
        )


def main() -> int:
    """Run every check and return the Checker exit status."""
    args = evidence_parser((__doc__ or '').split('\n')[0]).parse_args()
    checker = Checker()
    check_clause_a_constants(checker)
    check_clause_a_witnesses(checker, quick=args.quick)
    check_clause_b(checker, quick=args.quick)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
