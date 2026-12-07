#!/usr/bin/env python3
"""Exact-arithmetic and 256-bit flint.arb verification for L13628.

Verifies:
  1. Self-contained pure-Python mod-2^16 affine descent sieve certifying
     every integer 1 <= x < 2^24 reaches 1 under shortcut T (2114 of
     65536 classes survive; 539070 starts checked directly).
  2. Exact 256-bit flint.arb certification of K >= 12276 from
     P cap [1, 2^24] = empty (minimum at K = 11611 in
     (3.48054995e-8, 3.48054996e-8) > 1 / (3 * 2^24 ln 2)).
  3. Exact 3q class-count lemma (2q non-multiples of 3 per mod-2^j class)
     and L13496(a) integer constants plus tail 25/2^20.
  4. Exact-Fraction 8-multiplier (3, 9, 15, 21, 27, 33, 39, 45)
     sub-dyadic absorbing-barrier certificate (J_MAX = 460, BARR_SPAN = 80)
     by TWO independent constructions (bisection vs. linear search):
       * f = 24 (unconditional): sum(1/x) < 2.75190 < 4 ln 2, sum(eta_C) < 0.99254 < 1
       * f = 68 (under (H68)):   sum(1/x) < 0.41840,          sum(eta_C) < 0.15091 < 4/25 < 1/6
       * f = 71 (under (H71)):   sum(1/x) < 0.37050,          sum(eta_C) < 0.13363 < 1/7
     (--quick runs f = 24 by both constructions; full runs all three).
  5. Part 2 L13583 union-of-cycles exponents (beta = 9273/10000,
     eta = 727/10000, flat-cycle exponent 528529/92730000 > 1/176) and
     negative controls ({1, 2} trivial cycle and 3x - 1 cycles).
"""

from __future__ import annotations

import sys
import time
from collections.abc import Callable
from fractions import Fraction
from math import comb

from flint import arb, ctx

from tools import Checker, evidence_parser

ctx.prec = 256

MULTS = (3, 9, 15, 21, 27, 33, 39, 45)
J_MAX = 460
BARR_SPAN = 80


def t_step(x: int) -> int:
    """Apply one shortcut Collatz step T(x)."""
    return (3 * x + 1) >> 1 if (x & 1) else (x >> 1)


def exact_int(x: arb) -> int:
    """Extract the unique integer from a certified arb enclosure."""
    val = x.unique_fmpz()
    if val is None:
        raise ValueError(f'ambiguous integer enclosure: {x}')
    return int(val)


def min_o_bisect(m_num: int, j: int, t: int, targ_num: int, targ_shift: int) -> int:
    """Find least o >= 0 with 3^o (m_num * 2^(j - t + o) + 1) > targ_num * 2^(targ_shift + o)."""
    lo, hi = 0, t + 1
    while lo < hi:
        mid = (lo + hi) // 2
        if (3**mid) * (m_num * (1 << (j - t + mid)) + 1) > targ_num * (
            1 << (targ_shift + mid)
        ):
            hi = mid
        else:
            lo = mid + 1
    return lo


def min_o_linear(m_num: int, j: int, t: int, targ_num: int, targ_shift: int) -> int:
    """Independent linear search for least o >= 0 exceeding the threshold."""
    o_val = 0
    while o_val <= t and (3**o_val) * (
        m_num * (1 << (j - t + o_val)) + 1
    ) <= targ_num * (1 << (targ_shift + o_val)):
        o_val += 1
    return o_val


def main(argv: list[str] | None = None) -> int:
    """Run the L13628 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13628: unconditional 2^24 sieve, 3q barrier certificates, and L13583 union upgrade.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13628 checks [{"quick" if quick else "full"}]')

    ln2 = arb(2).log()
    ln3 = arb(3).log()
    theta = ln3 / ln2

    # 1. Exhaustive self-contained mod-2^16 descent sieve on 1 <= x < 2^24
    k_sv = 16
    mod_sv = 1 << k_sv
    base_ok = True
    for x in range(1, mod_sv):
        y = x
        while y >= x and y > 1:
            y = t_step(y)
        if not (y < x or x == 1):
            base_ok = False
    surv: list[int] = []
    for r_res in range(mod_sv):
        val_r = r_res
        pow3 = 1
        desc = False
        for t in range(1, k_sv + 1):
            if val_r & 1:
                val_r = (3 * val_r + 1) >> 1
                pow3 *= 3
            else:
                val_r >>= 1
            if pow3 < (1 << t) and pow3 * (1 << (k_sv - t)) + val_r < mod_sv + r_res:
                desc = True
                break
        if not desc:
            surv.append(r_res)
    m_max = (1 << 24) // mod_sv
    checked = 0
    for m_val in range(1, m_max):
        base = m_val << k_sv
        for r_res in surv:
            x = base + r_res
            y = x
            while y >= x:
                y = t_step(y)
            checked += 1
    chk.check(
        'Self-contained 1 <= x < 2^24 verification (2114/65536 classes, 539070 starts)',
        base_ok and len(surv) == 2114 and checked == 539070,
    )

    # 2. Exact K >= 12276 floor from P cap [1, 2^24] = empty
    thresh_24 = 1 / (3 * (1 << 24) * ln2)
    min_val_k: arb | None = None
    min_k: int | None = None
    floor_ok = bool(arb('2.86637e-8') < thresh_24) and bool(
        thresh_24 < arb('2.86638e-8')
    )
    for k_val in range(1, 12276):
        n_c = exact_int((k_val * theta).ceil())
        val = (n_c - k_val * theta) / k_val
        if not bool(val > thresh_24):
            floor_ok = False
        if min_val_k is None or bool(val < min_val_k):
            min_val_k, min_k = val, k_val
    chk.check(
        'Exact K >= 12276 floor (min at K = 11611 in (3.48054995e-8, 3.48054996e-8))',
        floor_ok
        and min_k == 11611
        and min_val_k is not None
        and bool(arb('3.48054995e-8') < min_val_k)
        and bool(min_val_k < arb('3.48054996e-8')),
    )

    # 3. 3q class-count lemma, L13496(a) integer constants, and tail 25/2^20
    class_ok = True
    for j_val in range(1, 8):
        step_m = 1 << j_val
        for m_mult in (3, 9, 15, 21):
            for r_res in range(1, step_m + 1):
                cnt = sum(1 for i in range(m_mult) if (r_res + i * step_m) % 3 != 0)
                if cnt != 2 * (m_mult // 3):
                    class_ok = False
    tail_frac = Fraction(25, 1 << 20)
    chk.check(
        '3q class-count lemma, L13496(a) integer bounds, and tail 200 (3*2^460)^(-1/20) < 25/2^20',
        class_ok
        and (3**6309) < (1 << 10000)
        and (27**10000) < (1 << 9500) * (17**6309) * (10**3691)
        and 2 * Fraction(17, 10) ** 2 < 6
        and (3**19) * (1 << 20) > (5**20)
        and bool(
            arb(200) * (arb(3) * (arb(2) ** 460)) ** (-arb(1) / 20)
            < arb(25) / (1 << 20)
        ),
    )

    # 4. Exact-Fraction 8-multiplier sub-dyadic absorbing-barrier certificates
    raw_pts: list[tuple[int, int, int, int, int]] = []
    for j_val in range(6, J_MAX + 1):
        for m_mult in MULTS:
            sh = j_val
            while m_mult * (1 << sh) > 3 * (1 << j_val):
                sh -= 1
            if sh >= 1:
                raw_pts.append((m_mult << sh, sh, m_mult, 2 * (m_mult // 3), sh))
    by_val: dict[int, tuple[int, int, int, int, int]] = {}
    for pt in raw_pts:
        v_pt = pt[0]
        if v_pt not in by_val or pt[1] > by_val[v_pt][1]:
            by_val[v_pt] = pt
    pts = sorted(by_val.values(), key=lambda item: item[0])
    chk.check(
        'Grid endpoints sorted up to V_max = 3 * 2^460', pts[-1][0] == (3 << J_MAX)
    )

    binom_cache: dict[int, list[int]] = {}

    def get_binom_tail(n_val: int) -> list[int]:
        if n_val not in binom_cache:
            arr = [0] * (n_val + 2)
            for o_val in range(n_val, -1, -1):
                arr[o_val] = arr[o_val + 1] + comb(n_val, o_val)
            binom_cache[n_val] = arr
        return binom_cache[n_val]

    def run_exact_certificate(
        f_bits: int,
        min_o_fn: Callable[[int, int, int, int, int], int],
    ) -> tuple[Fraction, list[int]]:
        f_floor = 1 << f_bits
        b_all: list[int] = []
        mass = Fraction(0)
        for idx, (val, j_st, m_num, pc, _sh) in enumerate(pts):
            if val <= f_floor:
                b_all.append(0)
                continue
            if j_st <= f_bits + BARR_SPAN:
                dp = [1]
                for t in range(1, j_st + 1):
                    m_o = min_o_fn(m_num, j_st, t, 1, f_bits)
                    ndp = [0] * (t + 1)
                    for o_val, cnt in enumerate(dp):
                        if cnt == 0:
                            continue
                        if o_val >= m_o:
                            ndp[o_val] += cnt
                        if o_val + 1 >= m_o:
                            ndp[o_val + 1] += cnt
                    dp = ndp
                tail = [0] * (j_st + 2)
                for o_val in range(j_st, -1, -1):
                    tail[o_val] = tail[o_val + 1] + dp[o_val]
            else:
                tail = get_binom_tail(j_st)

            best: int | None = None
            for prev_idx in range(max(0, idx - 32), idx):
                _, _, p_m, _, p_sh = pts[prev_idx]
                o_end = min_o_fn(m_num, j_st, j_st, p_m, p_sh)
                cand = b_all[prev_idx] + pc * tail[min(o_end, j_st + 1)]
                if best is None or cand < best:
                    best = cand
            if best is None:
                raise RuntimeError('empty predecessor window in grid recursion')
            b_all.append(best)
            lo_v = max(f_floor, pts[idx - 1][0])
            if val > lo_v:
                mass += Fraction(best * (val - lo_v), lo_v * val)
        return mass, b_all

    floors_to_run: list[tuple[int, Fraction, arb, str]] = [
        (24, Fraction(275190, 100000), arb('0.99254'), 'f = 24 unconditional (< 1)'),
    ]
    if not quick:
        floors_to_run.extend(
            [
                (
                    68,
                    Fraction(41840, 100000),
                    arb('0.15091'),
                    'f = 68 under (H68) (< 4/25 < 1/6)',
                ),
                (
                    71,
                    Fraction(37050, 100000),
                    arb('0.13363'),
                    'f = 71 under (H71) (< 1/7)',
                ),
            ]
        )

    for f_bits, mass_cap, eta_cap, label in floors_to_run:
        m_bi, b_bi = run_exact_certificate(f_bits, min_o_bisect)
        m_lin, b_lin = run_exact_certificate(f_bits, min_o_linear)
        tot = m_bi + tail_frac
        tot_arb = arb(tot.numerator) / tot.denominator
        eta_arb = tot_arb / (4 * ln2)
        extra_ok = True
        if f_bits == 24:
            extra_ok = bool(tot_arb < 4 * ln2) and bool(eta_arb < 1)
        elif f_bits == 68:
            extra_ok = bool(eta_arb < arb(4) / 25) and bool(eta_arb < arb(1) / 6)
        elif f_bits == 71:
            extra_ok = bool(eta_arb < arb(1) / 7)
        chk.check(
            f'Dual-construction exact-Fraction certificate ({label})',
            m_bi == m_lin
            and b_bi == b_lin
            and tot < mass_cap
            and bool(eta_arb < eta_cap)
            and extra_ok,
        )

    # 5. Part 2 L13583 union-of-cycles exponents & negative controls
    beta = Fraction(9273, 10000)
    eta = 1 - beta
    flat_exp = (eta * eta) / beta
    p_t = ln2 / ln3
    h2_log3_2 = -(p_t * p_t.log() + (1 - p_t) * (1 - p_t).log()) / ln2
    chk.check(
        'Part 2 exponents: beta = 9273/10000 < H_2(log_3 2), flat_exp = 528529/92730000 > 1/176',
        eta == Fraction(727, 10000)
        and flat_exp == Fraction(528529, 92730000)
        and flat_exp > Fraction(1, 176)
        and flat_exp > 2 * Fraction(1, 380)
        and bool(arb('0.949955') < h2_log3_2)
        and bool(h2_log3_2 < arb('0.949956'))
        and bool(arb(beta.numerator) / beta.denominator < h2_log3_2),
    )

    # Negative controls: trivial cycle {1, 2} and 3x - 1 twin cycles
    triv_margin = 2 - theta
    ctrl_ok = (
        bool(triv_margin > arb(1) / 4) and (1 << 3) < (3**2) and (1 << 11) < (3**7)
    )
    chk.check(
        'Negative controls: trivial cycle {1, 2} margin > 1/4; 3x - 1 cycles have 2^n < 3^K',
        ctrl_ok,
    )

    print(f'Completed L13628 checks in {time.time() - t0:.2f}s.')
    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
