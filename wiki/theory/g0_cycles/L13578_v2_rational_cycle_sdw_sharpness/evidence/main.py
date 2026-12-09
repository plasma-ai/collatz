#!/usr/bin/env python3
"""Exact integer and 1500-bit flint.arb checks for L13578 (SDW sharpness on (V2) cycles).

Checks:

1. Clause (a) constants for m >= 14: convergent 1054/665, |I(6, 1/3)| > 0.00742
   > 0.00452 > 3/665, exact integer greedy sequence with k_14 = 1373 >= 665,
   S_14 > 1077.57, G > 8, log2(y_1) < 6.8354, and ratio_lb > 0.287 > 0.28.
2. Exact integer verification (primitivity, divisibility, closure, oddness,
   a_j >= 1) and certified 1500-bit ball-arithmetic ratio verification of
   explicit (V2) witnesses for m = 1..13 (plus m = 14, 16, 18, 20, 22 in full
   mode), confirming exact ratio = 1 on {1, 2} at m = 1 and min ratio > 0.399
   > 0.28 on m = 1..13.
3. Clause (b) constants and direct 1500-bit ball-arithmetic checks with exact
   certified integer floors L(m) for all m in [650, 1500] ([650, 750] with
   --quick): L(650) > 10^120, W(650) > 1.008 > 1,
   (1 - 10^-100)^(10/133) * alpha^(250/133) > 2.3767, block step factor > 1.144
   > 1, b * Delta_b < 1.503 < 1.55, (3.79 + 1.55/26)*(25 + 24/26) < 99.8 < 100,
   and (1 - ratio) * m < 100.

Run from the repository root:

    uv run --no-sync python -O \
        wiki/theory/g0_cycles/L13578_v2_rational_cycle_sdw_sharpness/evidence/main.py
"""

from __future__ import annotations

import math
import sys

from flint import arb, ctx

from tools import Checker, evidence_parser

PREC_BITS = 1500


def rat_arb(num: int, den: int = 1) -> arb:
    """Return a certified ball enclosing the exact rational num / den."""
    return arb(num) / arb(den)


def log2_arb(x: arb) -> arb:
    """Return a certified ball enclosing log2(x) in the active flint context."""
    return x.log() / arb(2).log()


def exp2_arb(x: arb) -> arb:
    """Return a certified ball enclosing 2**x in the active flint context."""
    return (x * arb(2).log()).exp()


def certified_floor(x: arb) -> int:
    """Return the unique exact integer floor(x), raising if the ball straddles an integer."""
    z = x.floor().unique_fmpz()
    if z is None:
        msg = f'ambiguous integer floor for ball {x}'
        raise RuntimeError(msg)
    return int(z)


def greedy_ks_exact(m: int, b: int) -> list[int]:
    """Compute k_1 = b, k_{j+1} = floor(alpha * k_j - 1) using exact integer powers."""
    ks = [b]
    for _ in range(1, m):
        p3 = 3 ** ks[-1]
        kj1 = p3.bit_length() - 2
        if not ((1 << (kj1 + 1)) < p3 < (1 << (kj1 + 2))):
            msg = f'exact greedy floor failed at k={ks[-1]}'
            raise RuntimeError(msg)
        ks.append(kj1)
    return ks


def verify_v2_cycle_exact(
    ks: tuple[int, ...], ls: tuple[int, ...]
) -> tuple[bool, arb, bool]:
    """Verify a (V2) cycle in exact integers and return (ok_primitive, ratio_ball, exact_one)."""
    m = len(ks)
    if m < 1 or len(ls) != m or any(k < 1 for k in ks) or any(lv < 1 for lv in ls):
        return False, arb(0), False
    k_tot = sum(ks)
    n_tot = k_tot + sum(ls)
    delta = (1 << n_tot) - 3**k_tot
    if delta <= 0:
        return False, arb(0), False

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
            return False, arb(0), False
        cur = rhs >> shift
        nums.append(cur)

    rhs_close = (3 ** ks[m - 1]) * cur + delta * ((1 << ls[m - 1]) - 1)
    shift_close = ls[m - 1] + ks[0]
    if (rhs_close & ((1 << shift_close) - 1)) != 0 or (
        rhs_close >> shift_close
    ) != num1:
        return False, arb(0), False

    if any((nj & 1) == 0 or nj < delta for nj in nums):
        return False, arb(0), False

    # Exact minimum y_j = (2^{k_j} * nums[j]) / delta over all heads
    y_min_num = min(nums[j] << ks[j] for j in range(m))
    exact_one = m == 1 and k_tot == 1 and n_tot == 2 and delta == 1 and y_min_num == 2

    with ctx.workprec(PREC_BITS):
        alpha = log2_arb(arb(3))
        log2_ymin = log2_arb(arb(y_min_num)) - log2_arb(arb(delta))
        s_m = (alpha**m - arb(1)) / (alpha - arb(1))
        ratio = arb(k_tot) / (s_m * log2_ymin)
        if m >= 2 and not (ratio < arb(1)):
            return False, arb(0), False
    return is_prim, ratio, exact_one


def find_witness(m: int) -> tuple[tuple[int, ...], tuple[int, ...]]:
    """Find a primitive single-big-gap (V2) witness for m >= 5."""
    alpha_f = math.log2(3)
    ln2_f = math.log(2)
    s_m = (alpha_f**m - 1.0) / (alpha_f - 1.0)
    best: tuple[float, tuple[int, ...], tuple[int, ...]] | None = None
    b_hi = min(20, int(0.65 * math.log2(s_m)) + 6)
    for b in range(4, b_hi):
        ks_max = greedy_ks_exact(m, b)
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
    """Verify the m >= 14 analytic constants of clause (a) in 1500-bit ball arithmetic."""
    with ctx.workprec(PREC_BITS):
        ln2 = arb(2).log()
        alpha = arb(3).log() / ln2
        p8, q8 = 1054, 665
        err8 = abs(alpha - rat_arb(p8, q8))
        checker.check(
            'convergent 1054/665 is coprime and within 1/665^2 of log2 3',
            math.gcd(p8, q8) == 1 and err8 < rat_arb(1, q8 * q8),
        )

        width_i = (rat_arb(1, 3) - rat_arb(1, 256)) / (arb(64) * ln2)
        checker.check(
            '|I(6, 1/3)| > 0.00742 > 0.00452 > 3/665',
            width_i > rat_arb(742, 100000) and rat_arb(452, 100000) > rat_arb(3, q8),
        )

        ks = greedy_ks_exact(14, 6)
        k_min_14 = sum(ks[:13]) + 1
        s14 = (alpha**14 - arb(1)) / (alpha - arb(1))
        lhs_14 = (alpha - arb(1)) * (arb(2) * s14 - arb(664))
        step_inc = arb(2) * (alpha - arb(1)) * (alpha**14)
        checker.check(
            'greedy b = 6 has k_14 = 1373 >= 665, sum_{1..13} + 1 = 2371, S_14 > 1077.57, and G > m + 8',
            ks[13] == 1373
            and ks[13] >= q8
            and k_min_14 == 2371
            and all(ks[i + 1] > ks[i] for i in range(13))
            and s14 > rat_arb(107757, 100)
            and arb(3) * (alpha - arb(1)) - arb(1) > rat_arb(754, 1000)
            and lhs_14 > arb(872)
            and step_inc > arb(738),
        )

        c_star = arb(2) / (alpha - arb(1))
        r_ub = arb(2) * exp2_arb(-arb(6) * (alpha - arb(1)))
        delta_lb = (rat_arb(2, 3) - rat_arb(1, 128)) * rat_arb(1, 64)
        log2_y1_ub = log2_arb((arb(1) + r_ub) / delta_lb)
        ratio_lb = ((arb(6) - c_star) - arb(664) / s14) / rat_arb(68354, 10000)
        ratio_lb_printed = (
            (arb(6) - c_star) - arb(664) / rat_arb(107757, 100)
        ) / rat_arb(68354, 10000)
        checker.check(
            'm >= 14 satisfies log2(y_1) < 6.8354 and monotone ratio bound > 0.287 > 0.28',
            log2_y1_ub < rat_arb(68354, 10000)
            and ratio_lb > rat_arb(287, 1000)
            and ratio_lb_printed > rat_arb(287, 1000),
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
    m1_exact_one = False
    with ctx.workprec(PREC_BITS):
        ratio_thresh = rat_arb(399, 1000)
        min_1_13_ok = True
        for m, (ks, ls) in sorted(witnesses.items()):
            is_prim, ratio, exact_one = verify_v2_cycle_exact(ks, ls)
            if not is_prim:
                all_ok = False
            if m == 1:
                m1_exact_one = exact_one
            if m <= 13 and not (ratio > ratio_thresh):
                min_1_13_ok = False
    checker.check(
        'all explicit witnesses are exact primitive (V2) cycles ({1,2} = 1 at m = 1, min ratio > 0.399 on m = 1..13)',
        all_ok and m1_exact_one and min_1_13_ok,
    )


def check_clause_b(checker: Checker, quick: bool) -> None:
    """Verify clause (b) threshold m >= 650, block monotonicity, and m in [650, 1500]."""
    with ctx.workprec(PREC_BITS):
        ln2 = arb(2).log()
        alpha = arb(3).log() / ln2
        c_star = arb(2) / (alpha - arb(1))
        exp_10_133 = rat_arb(10, 133)

        b0, m0 = 26, 650
        l_lb0 = certified_floor(((arb(b0) - c_star) / arb(b0)) * (alpha ** (m0 - 1)))
        gap_ub0 = arb(3) * ((arb(360) / arb(l_lb0)) ** exp_10_133)
        width_lb0 = (rat_arb(1, b0) - rat_arb(1, 1 << (b0 + 2))) / (arb(1 << b0) * ln2)
        w650 = width_lb0 / gap_ub0
        l_step = ((arb(1) - arb(10) ** (-100)) ** exp_10_133) * (
            alpha ** rat_arb(250, 133)
        )
        step_factor = rat_arb(b0, 2 * (b0 + 1)) * l_step
        checker.check(
            'm = 650 satisfies L(650) > 10^120, W(650) > 1.008, l_step > 2.3767, and block factor > 1.144',
            l_lb0 > 10**120
            and w650 > rat_arb(1008, 1000)
            and l_step > rat_arb(23767, 10000)
            and l_step < rat_arb(2377, 1000)
            and rat_arb(26, 54) > rat_arb(4814, 10000)
            and step_factor > rat_arb(1144, 1000),
        )

        s650 = (alpha**650 - arb(1)) / (alpha - arb(1))
        tail_ratio_ok = (alpha**649) / s650 < rat_arb(37, 100)
        c_plus_tail_ok = c_star + rat_arb(37, 100) < rat_arb(379, 100)
        term1_ok = arb(52) * exp2_arb(-arb(26) * (alpha - arb(1))) < rat_arb(14, 10000)
        term2_ok = rat_arb(26, 1 << 27) < rat_arb(2, 10**7)
        term3_ok = rat_arb(25, 26) - rat_arb(1, 1 << 27) > rat_arb(96153, 100000)
        b_delta_ub = (
            rat_arb(14, 10000) + rat_arb(1000001, 1000000) / rat_arb(96153, 100000)
        ) / ln2
        analytic_100 = (rat_arb(379, 100) + rat_arb(155, 2600)) * (
            arb(25) + rat_arb(24, 26)
        )
        checker.check(
            'analytic Delta_b bound satisfies b*Delta_b < 1.503 < 1.55 and (3.79 + 1.55/26)*(25 + 24/26) < 99.8 < 100',
            tail_ratio_ok
            and c_plus_tail_ok
            and term1_ok
            and term2_ok
            and term3_ok
            and b_delta_ub < rat_arb(1503, 1000)
            and analytic_100 < rat_arb(998, 10),
        )

        m_end = 750 if quick else 1500
        all_m_ok = True
        for m in range(650, m_end + 1):
            b = m // 25
            l_lb = certified_floor(((arb(b) - c_star) / arb(b)) * (alpha ** (m - 1)))
            gap_ub = arb(3) * ((arb(360) / arb(l_lb)) ** exp_10_133)
            width_lb = (rat_arb(1, b) - rat_arb(1, 1 << (b + 2))) / (arb(1 << b) * ln2)
            r_ub = arb(2) * exp2_arb(-arb(b) * (alpha - arb(1)))
            delta_fac = arb(1) - rat_arb(1, b) - rat_arb(1, 1 << (b + 1))
            log2_y1_ub = arb(b) + log2_arb((arb(1) + r_ub) / delta_fac)
            ratio_lb = (arb(b) - rat_arb(379, 100)) / log2_y1_ub
            if not (
                width_lb > gap_ub
                and arb(b) * (log2_y1_ub - arb(b)) < rat_arb(155, 100)
                and (arb(1) - ratio_lb) * arb(m) < arb(100)
            ):
                all_m_ok = False
                break
        checker.check(
            f'direct 1500-bit ball check with certified exact floors L(m) passes for every m in [650, {m_end}]',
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
