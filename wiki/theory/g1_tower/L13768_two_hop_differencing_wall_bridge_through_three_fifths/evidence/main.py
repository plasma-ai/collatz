#!/usr/bin/env python3
"""Zero-assert exact int, Fraction, and 256-bit flint.arb verification suite for L13768."""

from __future__ import annotations

import time
from fractions import Fraction as F
from itertools import pairwise

from flint import arb, ctx

from tools import Checker, evidence_parser

ctx.prec = 256
LN2 = arb(2).log()
TH = arb(3).log() / LN2


def ball(q: F) -> arb:
    """Convert an exact Fraction to a 256-bit flint.arb ball."""
    return arb(q.numerator) / q.denominator


def entropy(x: F, y: F) -> arb:
    """Compute the binary binomial entropy term (x+y)ln(x+y) - x ln x - y ln y."""

    def term(t: F) -> arb:
        z = ball(t)
        return z * z.log()

    return term(x + y) - term(x) - term(y)


def pade_place3_rate(a: F, b: F, num: bool, n0: int, saving: F) -> arb:
    """Certified base-2 upper rate bound for Place-3 Pade (z = 9) via global concave tangent."""
    top = a if num else b
    rad = 8 if num else 9

    def args(x: F) -> tuple[tuple[F, F], tuple[F, F]]:
        if num:
            return ((a - x, 1 - a), (x, 1 + b - x))
        return ((b - x, a), (x, 1 - a))

    def slope_ratio(x: F) -> F:
        (j, k), (v, w) = args(x)
        return rad * j * (w if num else v + w) / ((j + k) * v)

    left, right = F(0), top
    for _ in range(96):
        mid = (left + right) / 2
        if slope_ratio(mid) > 1:
            left = mid
        else:
            right = mid
    mid = (left + right) / 2
    slope = ball(slope_ratio(mid)).log()
    tangent = (
        sum((entropy(*pair) for pair in args(mid)), arb(0)) + ball(mid) * arb(rad).log()
    )
    tangent += abs(slope) * ball(top)
    factor = (72 if num else 2) * (1 + b)
    overhead = ball(factor * n0 * (top * n0 + 1)).log() / n0
    return (tangent + overhead - ball(saving)) / LN2


def place3_row_sch_only(
    a: F, b: F, n0: int, use_primes: bool
) -> tuple[arb, arb, arb, int]:
    """Compute Place-3 Pade row (D, P, Q, cell_count) using ONLY BKLNW Cor 2.1 + Sch 76 Thm 6* (zero RS 75)."""
    saving = F(0)
    cells_used = 0
    if use_primes:
        events = {
            F(j) / v for v in (a, b, 1 - a, 1 + b) for j in range(1, int(75 * v) + 1)
        }
        s_events = sorted(events)
        cand: set[tuple[int, int, int]] = set()
        for x, y in pairwise(s_events):
            t = (x + y) / 2
            key = (int(a * t), int(b * t), int((1 - a) * t))
            if sum(key) + 2 <= int((1 + b) * t):
                lo = max(
                    (a + F(1, n0)) / (1 + key[0]),
                    b / (1 + key[1]),
                    (1 - a) / (1 + key[2]),
                )
                hi = (1 + b - F(1, n0)) / (sum(key) + 2)
                if lo < hi and lo * n0 >= 5 and hi * n0 >= 1155901:
                    cand.add(key)
        upper = 1 + F(193378, 10**13)
        lower = F(998697, 10**6)
        intervals = sorted(
            (
                max((a + F(1, n0)) / (1 + i), b / (1 + j), (1 - a) / (1 + k)),
                (1 + b - F(1, n0)) / (i + j + k + 2),
            )
            for i, j, k in cand
        )
        end = F(0)
        for lo, hi in intervals:
            if not (end <= lo < hi and lo * n0 >= 5 and hi * n0 >= 1155901):
                raise AssertionError('invalid or overlapping Schoenfeld Kummer cell')
            saving += max(F(0), lower * hi - upper * lo)
            end = hi
            cells_used += 1
    d_rate = 2 * TH * ball(a + b - F(1, n0))
    p_rate = pade_place3_rate(a, b, True, n0, saving)
    q_rate = pade_place3_rate(a, b, False, n0, saving)
    return d_rate, p_rate, q_rate, cells_used


def check_wall_exclusions(chk: Checker) -> None:
    """Verify bootstrap, four normalizations, and Clauses (a) 0.56, (b) 0.58, (c) 0.60."""
    u_rat = F(317, 200)
    slo, shi = F('1.5847'), F('1.5852')
    a_cap = F(1, 10000)
    err = F(1, 10**11)
    high = F('0.5401') * shi
    lo_l = slo - shi * high

    boot_ok = (
        bool(TH / ball(1 + a_cap) > ball(slo))
        and bool(TH + ball(a_cap + err) < ball(shi))
        and (u_rat + a_cap + err < shi)
        and (high < 1)
        and (1 - high > F('0.143'))
        and (lo_l > F('0.2275'))
        and (F('0.46') * (1 - a_cap / slo - err) > F('0.4599'))
        and (F('0.60') * (1 + a_cap) + err < F('0.6001'))
        and ((1 - F('0.60') * (1 + a_cap)) * slo - err > F('0.633'))
    )
    chk.check(
        "Single-hop bootstrap, four-normalization conversion, and positive difference exponents (k' > 0.143 d0, l > 0.2275 d0)",
        boot_ok,
    )

    # Clause (a): c_* = 0.56 (divisibility alone, zero-import).
    low56 = (1 - F('0.56') - F('0.0001')) * slo
    hi_l56 = shi - slo * low56
    w56 = low56**2 - 2 * a_cap - err
    c_cont = 1 - (-TH + (TH * TH + 4 * TH).sqrt()) / (2 * TH)
    chk.check(
        'Clause (a) c_* = 0.56 zero-import divisibility kill (w - l_+ > 0.00527; continuous cutoff in (0.561421, 0.561422))',
        low56 > F('0.63')
        and hi_l56 > lo_l
        and w56 > hi_l56
        and (w56 - hi_l56) > F('0.00527')
        and bool(ball(F('0.561421')) < c_cont < ball(F('0.561422'))),
    )

    # Clause (b): c_* = 0.58 (prime-free Place-3 Pade at (13/25, 21/50), N_0 = 2000).
    d58, p58, q58, nc58 = place3_row_sch_only(
        F(13, 25), F(21, 50), 2000, use_primes=False
    )
    low58 = (1 - F('0.58') - F('0.0001')) * slo
    hi_l58 = shi - slo * low58
    w58 = low58**2 - 2 * a_cap - err
    t58 = (1 - ball((2 * a_cap + err) / lo_l)).min(
        d58 * (arb(1) / 3 - ball(err / lo_l))
    )
    b1_58 = ball(2 * a_cap / lo_l) + p58 / 3
    b2_58 = 1 - ball(w58 / hi_l58) + q58 / 3
    chk.check(
        'Clause (b) c_* = 0.58 prime-free Pade contradiction (slacks > 0.00225 and > 0.06704)',
        nc58 == 0
        and lo_l * (10**12) / 3 - 1 >= 2000
        and bool(t58 - b1_58 > ball(F('0.00225')))
        and bool(t58 - b2_58 > ball(F('0.06704'))),
    )

    # Clause (c): c_* = 0.60 using ONLY BKLNW Cor 2.1 + Schoenfeld 1976 Thm 6* (zero RS 75!).
    low60 = (1 - F('0.60') - F('0.0001')) * slo
    hi_l60 = shi - slo * low60
    w60 = low60**2 - 2 * a_cap - err
    c60_results = []
    for n0, exp_cells, s1_min, s2_min in [
        (62500000, 34, F('0.01715'), F('0.12812')),
        (75000000000, 48, F('0.01750'), F('0.12847')),
    ]:
        d60, p60, q60, nc60 = place3_row_sch_only(
            F(3, 5), F(9, 25), n0, use_primes=True
        )
        t60 = (1 - ball((2 * a_cap + err) / lo_l)).min(
            d60 * (arb(1) / 3 - ball(err / lo_l))
        )
        b1_60 = ball(2 * a_cap / lo_l) + p60 / 3
        b2_60 = 1 - ball(w60 / hi_l60) + q60 / 3
        ok = (
            nc60 == exp_cells
            and lo_l * (10**12) / 3 - 1 >= n0
            and bool(t60 - b1_60 > ball(s1_min))
            and bool(t60 - b2_60 > ball(s2_min))
        )
        c60_results.append(ok)
    chk.check(
        'Clause (c) c_* = 0.60 BKLNW Cor 2.1 + Sch 76 Thm 6* ONLY (zero RS 75: 34 cells at 62.5M slacks > 0.01715/0.12812; 48 cells at 75B slacks > 0.01750/0.12847)',
        all(c60_results),
    )


def check_continuous_model_and_empirical(chk: Checker, quick: bool) -> None:
    """Verify continuous-model carry compression and empirical odd-difference master identities."""
    r = TH * ball(F(2, 5))
    diff_carry = 1 - (r * r) / (TH * (1 - r))
    comp_carry = (1 + ball(F(3, 5)) * r) / (1 + r)
    cont_ok = (
        bool(TH * (1 - r) > r * r)
        and bool(ball(F('0.3071')) < diff_carry < ball(F('0.3072')))
        and bool(diff_carry < ball(F('0.32')))
        and bool(comp_carry > ball(F('0.844')))
    )
    chk.check(
        'Continuous model at g/L = 0.60: difference carry 0.3071... < 0.32 vs direct composition 0.8448... > 0.60',
        cont_ok,
    )

    # Empirical verification of 3^(k')(m0 m2) + J = 2^l m1^2 with odd nonzero J on genuine two-hop Collatz triples.
    limit = 4000 if quick else 20000
    emp_ok = True
    checked_pairs = 0
    for x0 in range(3, limit, 2):
        d0 = ((x0 + 1) & -(x0 + 1)).bit_length() - 1
        m0 = (x0 + 1) >> d0
        ev0 = (3**d0) * m0 - 1
        g0 = (ev0 & -ev0).bit_length() - 1
        x1 = ev0 >> g0
        d1 = ((x1 + 1) & -(x1 + 1)).bit_length() - 1
        m1 = (x1 + 1) >> d1
        ev1 = (3**d1) * m1 - 1
        g1 = (ev1 & -ev1).bit_length() - 1
        x2 = ev1 >> g1
        d2 = ((x2 + 1) & -(x2 + 1)).bit_length() - 1
        m2 = (x2 + 1) >> d2
        l0, l1 = g0 + d1, g1 + d2
        if d0 > d1 and l0 > l1:
            k_p = d0 - d1
            l_p = l0 - l1
            x_int = (1 << l_p) * m1 * m1
            y_int = (3**k_p) * m0 * m2
            j_int = x_int - y_int
            r0 = F((1 << g0) - 1, (1 << l0) * m1)
            r1 = F((1 << g1) - 1, (1 << l1) * m2)
            if not (
                j_int % 2 == 1
                and j_int != 0
                and (3**k_p) * (m0 * m2) + j_int == (1 << l_p) * (m1 * m1)
                and x_int * (1 - r0) == y_int * (1 - r1)
                and abs(j_int) <= max(x_int * r0, y_int * r1)
            ):
                emp_ok = False
                break
            checked_pairs += 1
    expected_pairs = 205 if quick else 981
    chk.check(
        f"Empirical odd nonzero difference master 3^(k')(m0 m2) + J = 2^l m1^2 across {checked_pairs} decreasing-exponent two-hop triples",
        emp_ok and checked_pairs == expected_pairs,
    )


def main(argv: list[str] | None = None) -> int:
    """Run the L13768 verification suite."""
    parser = evidence_parser(
        'Verification suite for L13768 (two-hop differencing across the [0.46, 0.60] wall).'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)
    chk = Checker()
    t0 = time.time()
    print(f'L13768 checks [{"quick" if quick else "full"}]')
    check_wall_exclusions(chk)
    check_continuous_model_and_empirical(chk, quick)
    print(f'Completed in {time.time() - t0:.2f}s')
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
