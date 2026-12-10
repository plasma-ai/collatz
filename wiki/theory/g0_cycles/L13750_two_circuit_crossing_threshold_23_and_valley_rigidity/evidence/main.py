#!/usr/bin/env python3
"""Exact integer, Fraction, and 160-digit flint.arb verification suite for L13750.

Verifies:
  1. Clause (a1): Single-profile one-circuit crossing ceilings via LTE v_3(2^b - 1)
     and Evertse-Ferretti (2013) Theorems 3.3 and 8.1:
     EF 3.3: F_(9/4)(1) <= 2,962,160,865,076,388 < 3e15,
             F_(12/5)(1) <= 510,883,186,522,805 < 5.2e14;
     EF 8.1: F_(9/4)(1) <= 1,730,067,152,
             F_(12/5)(1) <= 563,360,458.
  2. Clause (a2): Two-circuit crossing ceiling F_(12/5)(2) <= 19,571,569,585,630
     (EF 8.1; 134,784,102,667,454,170,126 via EF 3.3) surviving arbitrary ternary
     carry cancellation (exact 3^(2 mu) cancellation, 2-of-3 run selection, 465
     profiles, shared n_c, tied-valuation witnesses 241 -> 181 -> 17 and L13737
     arc 1777 -> 1333 -> 125, plus 18 hostile trajectory controls).
  3. Clause (b): Cycle sub-exponential dominance threshold slashed from ln m >= 45
     to ln m >= 23 (m >= 9,547,073,247 at r = 4, EF 8.1; m >= 9,553,172,188 at
     r = 1, EF 8.1; m >= 8,451,179,317,364,063, ln m >= 36.68 via EF 3.3 alone;
     m >= 33,849,003,145,144, ln m >= 32 via mixed B = 12/5 two-circuit count).
  4. Clause (c): Double-spike valley rigidity (fixed-gap spacing & EF 3.1 count
     338,048,105,508,788,526 at alpha = beta = 3/5, 3D unimodular lift for
     2^b <= z^eta, critical-line complement recurrence and genuine integer
     witnesses at (1/2, 1/2), (2/5, 3/5), (4/5, 1/5), and primitive-root check
     for unrestricted b).
"""

from __future__ import annotations

import math
import sys
import time
from fractions import Fraction

from flint import arb, ctx

from tools import Checker, evidence_parser

CUT_81 = 1 << 20
LO_THETA = Fraction(1_584_962, 10**6)
HI_THETA = Fraction(1_584_963, 10**6)


def vp(n: int, p: int) -> int:
    """Return exact p-adic valuation of nonzero integer n."""
    m = abs(n)
    cnt = 0
    while m % p == 0:
        m //= p
        cnt += 1
    return cnt


def arb_frac(fr: Fraction) -> arb:
    """Convert an exact Fraction to a certified flint.arb enclosure."""
    return arb(fr.numerator) / arb(fr.denominator)


def arb_floor_int(x: arb) -> int:
    """Return certified exact floor(x), raising ValueError if enclosure straddles an integer."""
    return int(x.floor().unique_fmpz())


def arb_ceil_int(x: arb) -> int:
    """Return certified exact ceil(x), raising ValueError if enclosure straddles an integer."""
    return int(x.ceil().unique_fmpz())


def single_profile_81(
    gamma: Fraction,
) -> tuple[tuple[Fraction, Fraction, Fraction], Fraction, Fraction]:
    """Compute exact 10^-5-rounded weights (t, s, r) and (l_H, u_H) at cutoff U_0 = 2^20."""
    v = gamma / HI_THETA
    d_a = (v - 1) / (HI_THETA - 1)
    f_val = (gamma - HI_THETA) / (HI_THETA - 1)
    t_raw = (v - Fraction(1, CUT_81)) / HI_THETA
    s_raw = f_val / HI_THETA
    r_raw = (LO_THETA * d_a - Fraction(24, CUT_81)) / (1 + (LO_THETA - 1) * d_a)
    weights = tuple(
        Fraction(math.floor(x * 10**5), 10**5) for x in (t_raw, s_raw, r_raw)
    )
    return (weights[0], weights[1], weights[2]), v - Fraction(1, CUT_81), HI_THETA


def count_ef81(
    grid_b: Fraction,
    eps: Fraction,
    l_h: Fraction,
    u_h: Fraction,
    profiles: int = 1,
) -> tuple[int, int, int, int, int]:
    """Certify EF Theorem 8.1 scale count (total, M_2, n_0, n_c, n_I) in 160-dps flint.arb."""
    delta = eps / (2 + eps)
    d_arb = arb_frac(delta)
    b_arb = arb_frac(grid_b)
    log_b = b_arb.log()
    m2 = arb_floor_int((arb(62464) / (d_arb**2)) * (arb(1056) / d_arb).log())
    q_lo = arb_frac((1 + eps / 2) * l_h)
    n0 = arb_ceil_int(arb(CUT_81).log() / log_b)
    nc_arg = (arb(2 * m2) * arb(m2).log() - q_lo.log()) / log_b
    nc = max(0, arb_ceil_int(nc_arg))
    ni = arb_ceil_int(
        ((arb(5) / arb(2)) * arb(m2).log() + arb_frac(u_h / l_h).log()) / log_b
    )
    total = n0 + nc + profiles * ni * m2
    return total, m2, n0, nc, ni


def count_ef33(
    grid_b: Fraction,
    eps: Fraction,
    l_h: Fraction,
    u_h: Fraction,
    cut: int = CUT_81,
    profiles: int = 1,
    lines_per_profile: int = 1,
) -> tuple[int, int, int, int]:
    """Certify EF Theorem 3.3 scale count (total, I, n_0, occ) in 160-dps flint.arb."""
    e_arb = arb_frac(eps)
    b_arb = arb_frac(grid_b)
    log_b = b_arb.log()
    n_int = arb_floor_int(
        (arb(10**8 * (1 << 18)) / (e_arb**2)) * (arb(9) / e_arb).log()
    )
    occ = arb_ceil_int(
        (arb_frac(u_h / l_h) * arb(6) * arb(9).log() / e_arb).log() / log_b
    )
    n0 = arb_ceil_int(arb(cut).log() / log_b)
    total = n0 + profiles * (lines_per_profile + occ * n_int)
    return total, n_int, n0, occ


def cycle_m_threshold(grid_b: Fraction, r_step: int, add_count: int) -> int:
    """Certify sufficient cycle circuit count m for ln K < m ln(log_2 3) via 160-dps flint.arb."""
    b_arb = arb_frac(grid_b)
    log_b = b_arb.log()
    slope = arb(r_step + 1) * arb_frac(LO_THETA).log() - log_b
    rhs = log_b * arb(add_count) + arb(r_step + 1) * (
        arb(100) + arb(7) / arb(2) + log_b
    )
    m_val = arb_ceil_int(rhs / slope)
    if not (
        bool(arb(m_val).log() < arb(50))
        and bool(slope * arb(m_val) > arb(2 * (r_step + 1)))
    ):
        msg = f'monotonicity or log bound failed at B={grid_b}, r={r_step}, m={m_val}'
        raise RuntimeError(msg)
    return m_val


def step_d(n: int, d_off: int) -> int:
    """One shortcut step for T_d(n) = (3n + d)/2 (odd), n/2 (even)."""
    return (3 * n + d_off) // 2 if (n & 1) else n // 2


def trace_orbit(n: int, d_off: int, stop_at_one: bool) -> list[int]:
    """Trace a periodic or stopping T_d trajectory."""
    vals: list[int] = []
    seen: set[int] = set()
    cur = n
    while cur not in seen and (not stop_at_one or cur != 1):
        if cur <= 0 or len(vals) >= 10000:
            msg = f'unexpected trajectory length for ({n}, {d_off})'
            raise RuntimeError(msg)
        seen.add(cur)
        vals.append(cur)
        cur = step_d(cur, d_off)
    if cur != (1 if stop_at_one else vals[0]):
        msg = f'orbit did not close cleanly for ({n}, {d_off})'
        raise RuntimeError(msg)
    return vals


def circuit_data(n: int, d_off: int) -> tuple[int, int, int, int, int, int]:
    """Compute one circuit (a, b, z, u, X, Y) from valley numerator n under T_d."""
    a_val = vp(n + d_off, 2)
    u_val = (n + d_off) >> a_val
    y_val = (3**a_val) * u_val - d_off
    b_val = vp(y_val, 2)
    z_val = y_val >> b_val
    big_a = y_val + d_off
    big_v = d_off * ((1 << b_val) - 1)
    g_val = math.gcd(big_a, abs(big_v))
    return a_val, b_val, z_val, u_val, big_a // g_val, big_v // g_val


def check_clause_a1_one_circuit(chk: Checker) -> None:
    """Verify Clause (a1): LTE identity, 2D unimodular/semistable data, and EF 3.3 / 8.1 one-circuit counts."""
    ok = True
    # 1. Exact LTE identity v_3(2^b - 1) for 1 <= b <= 1024 and dyadic shell bounds.
    for b_val in range(1, 1025):
        exp_v3 = 0 if (b_val & 1) else 1 + vp(b_val // 2, 3)
        if vp((1 << b_val) - 1, 3) != exp_v3:
            ok = False
            break
    if not (10 * 4096 < (1 << 32) and 10 * CUT_81 < (1 << 24)):
        ok = False
    theta = arb(3).log() / arb(2).log()
    if not (bool(arb_frac(LO_THETA) < theta) and bool(theta < arb_frac(HI_THETA))):
        ok = False

    # 2. Unimodular 2D determinants and semistability check (8.9).
    forms_2d = ((1, 0), (0, 1), (1, 1))
    for i in range(3):
        for j in range(i):
            det = forms_2d[i][0] * forms_2d[j][1] - forms_2d[i][1] * forms_2d[j][0]
            if abs(det) != 1:
                ok = False

    # 3. EF 3.1 & EF 3.3 at U_0 = 4096 for B = 9/4 and B = 12/5.
    lo_a, hi_a = Fraction(19, 12), Fraction(27, 17)
    if not ((3**12) > (1 << 19) and (3**17) < (1 << 27)):
        ok = False
    wave_a_specs = [
        (
            Fraction(9, 4),
            (Fraction(89, 100), Fraction(7, 10), Fraction(157, 200)),
            Fraction(3, 8),
            5,
            592_432_173_015_275,
            2_962_160_865_076_388,
            27_931_585_466_654_780,
        ),
        (
            Fraction(12, 5),
            (Fraction(19, 20), Fraction(173, 200), Fraction(181, 200)),
            Fraction(18, 25),
            4,
            127_720_796_630_698,
            510_883_186_522_805,
            1_979_138_537_196_159,
        ),
    ]
    for b_rat, (
        t_w,
        s_w,
        r_w,
    ), eps_exp, occ_exp, i_exp, f33_exp, sp31_exp in wave_a_specs:
        eps_val = t_w + s_w + r_w - 2
        v_val = b_rat / hi_a
        d_val = (v_val - 1) / (hi_a - 1)
        f_val = (b_rat - hi_a) / (hi_a - 1)
        if (
            eps_val != eps_exp
            or not ((v_val - Fraction(1, 4096)) / hi_a > t_w)
            or not (f_val / hi_a > s_w)
            or not (((1 - r_w) * lo_a + r_w) * d_val - r_w > Fraction(1, 128))
            or not (f_val * b_rat > hi_a + Fraction(1, 4096))
            or not (v_val * 4096 - 1 > 2 / eps_val)
        ):
            ok = False
        f33_tot, i_got, n0_got, occ_got = count_ef33(
            b_rat, eps_val, v_val - Fraction(1, 4096), hi_a, cut=4096
        )
        e_arb = arb_frac(eps_val)
        sp31 = arb_floor_int(
            (arb(10**9 * (1 << 18)) / (e_arb**3))
            * (arb(9) / e_arb).log()
            * (arb(9).log() / e_arb).log()
        )
        if (
            n0_got > 12
            or occ_got != occ_exp
            or i_got != i_exp
            or (13 + occ_exp * i_got) != f33_exp
            or f33_tot > f33_exp
            or sp31 != sp31_exp
        ):
            ok = False
        # Semistability (8.9): -1 + 2 w / (2 + eps) <= -eps / (2 + eps) < 0.
        for w_i in (t_w, s_w, r_w):
            if not (
                0 < w_i <= 1
                and (-1 + 2 * w_i / (2 + eps_val)) <= -eps_val / (2 + eps_val)
            ):
                ok = False

    # 4. EF 8.1 at U_0 = 2^20 for B = 9/4 and B = 12/5.
    ef81_specs = [
        (
            Fraction(9, 4),
            (Fraction(89566, 10**5), Fraction(71729, 10**5), Fraction(80083, 10**5)),
            18_547_882,
            18,
            765_577_270,
            52,
            1_730_067_152,
        ),
        (
            Fraction(12, 5),
            (Fraction(95537, 10**5), Fraction(87908, 10**5), Fraction(92013, 10**5)),
            6_873_179,
            16,
            247_194_208,
            46,
            563_360_458,
        ),
    ]
    for b_rat, w_exp, m2_exp, n0_exp, nc_exp, ni_exp, f81_exp in ef81_specs:
        w_got, l_h, u_h = single_profile_81(b_rat)
        eps_val = sum(w_got) - 2
        tot, m2, n0, nc, ni = count_ef81(b_rat, eps_val, l_h, u_h, profiles=1)
        if (w_got, m2, n0, nc, ni, tot) != (
            w_exp,
            m2_exp,
            n0_exp,
            nc_exp,
            ni_exp,
            f81_exp,
        ):
            ok = False

    chk.check(
        'Clause (a1) one-circuit LTE & EF 3.3 / 8.1 counts: F_(9/4)(1) <= 1,730,067,152 and F_(12/5)(1) <= 563,360,458',
        ok,
    )


def check_clause_a2_two_circuit(chk: Checker) -> None:
    """Verify Clause (a2): two-circuit 3^(2 mu) cancellation, 465 profiles, F_(12/5)(2) <= 19,571,569,585,630, and controls."""
    ok = True
    b_rat = Fraction(12, 5)
    eps_2 = Fraction(127, 2000)

    # 1. Exact rational verification of 2-of-3 run selection, height bounds, and 465 profiles.
    w0 = (b_rat - 1) / (HI_THETA - 1)
    k_coeff = Fraction(2, 1) / (HI_THETA + 2)
    gain = k_coeff * w0 - 1
    p_w0 = HI_THETA + HI_THETA * w0 / (LO_THETA + 2)
    hi_sq = HI_THETA * HI_THETA
    if not (
        p_w0 >= hi_sq
        and HI_THETA + hi_sq < Fraction(41, 10)
        and k_coeff * HI_THETA + HI_THETA / (LO_THETA + 2) > 0
        and gain - Fraction(1, CUT_81) > Fraction(1, 3)
        and gain / p_w0 - Fraction(3, CUT_81) > Fraction(126, 1000)
        and (w0 - 1) / HI_THETA > gain / p_w0
        and b_rat / HI_THETA - (HI_THETA - 1) * HI_THETA > Fraction(2, CUT_81)
        and b_rat / (HI_THETA**2) > Fraction(2, CUT_81)
        and Fraction(126, 1000) - Fraction(2, 32) == eps_2
    ):
        ok = False

    profiles = [
        (1 - Fraction(i, 32), eps_2 + Fraction(i + j, 32), 1 - Fraction(j, 32))
        for i in range(33)
        for j in range(33)
        if Fraction(i + j, 32) <= 1 - eps_2
    ]
    if len(profiles) != 465 or len(profiles) != math.comb(
        math.floor(32 * (1 - eps_2)) + 2, 2
    ):
        ok = False
    if not all(min(w) > 0 and max(w) <= 1 and sum(w) == 2 + eps_2 for w in profiles):
        ok = False

    # 2. Certified 160-dps EF 8.1 and EF 3.3 counts for F_(12/5)(2).
    f81_2, d_val, n0, nc, ni = count_ef81(
        b_rat, eps_2, Fraction(1, 3), Fraction(41, 10), profiles=465
    )
    if (d_val, n0, nc, ni, f81_2) != (
        688_861_061,
        16,
        32_025_590_349,
        61,
        19_571_569_585_630,
    ):
        ok = False
    if not (f81_2 < 19_600_000_000_000):
        ok = False

    # EF 3.3 comparison: I = 32,206,476,145,150,339, total = 16 + 465 * (3 + 9 * I).
    if not (
        Fraction(CUT_81, 3) > 2 / eps_2
        and (b_rat**3) / 3 > Fraction(41, 10) + Fraction(1, CUT_81)
    ):
        ok = False
    f33_2, i_2, n0_2, occ_2 = count_ef33(
        b_rat,
        eps_2,
        Fraction(1, 3),
        Fraction(41, 10),
        cut=CUT_81,
        profiles=465,
        lines_per_profile=3,
    )
    if (n0_2, occ_2, i_2, f33_2) != (
        16,
        9,
        32_206_476_145_150_339,
        134_784_102_667_454_170_126,
    ):
        ok = False

    # 3. Exact ternary carry cancellation witnesses (infinite family + 241->181->17 + L13737 1777->1333->125).
    for k_idx in range(1, 13):
        g1 = 2 * (3**k_idx) - 2
        if vp(3 + 4 * ((1 << g1) - 1), 3) != k_idx + 1 or vp((1 << g1) - 1, 3) != 1:
            ok = False

    def verify_two_arc(x_start: int, d_off: int) -> tuple[bool, int, int, int]:
        a_v, g0, x_mid, u_i, _, _ = circuit_data(x_start, d_off)
        e_v, g1, z_end, _, _, _ = circuit_data(x_mid, d_off)
        c_prime = vp(z_end + d_off, 2)
        big_a = (3 ** (a_v + e_v)) * u_i
        left_t = (3**e_v) * ((1 << g0) - 1)
        right_t = (1 << (g0 + e_v)) * ((1 << g1) - 1)
        big_v = left_t + right_t
        big_g = g0 + e_v + g1
        big_n = big_g + c_prime
        if big_a + d_off * big_v != ((z_end + d_off) << big_g):
            return False, 0, 0, 0
        if vp(big_a + d_off * big_v, 2) != big_n:
            return False, 0, 0, 0
        if big_v * (1 << e_v) > (1 << big_g) * (3**e_v):
            return False, 0, 0, 0
        common = math.gcd(big_a, abs(d_off * big_v))
        big_x, big_y = big_a // common, (d_off * big_v) // common
        mu = vp(common, 3)
        g_prime = common // (3**mu)
        lhs_p = Fraction(
            abs(big_x * big_y), (1 << big_n) * (3 ** (vp(big_x, 3) + vp(big_y, 3)))
        )
        rhs_p = Fraction(
            abs(u_i * d_off * big_v),
            (1 << big_n) * (3 ** (vp(u_i, 3) + vp(d_off * big_v, 3))) * (g_prime**2),
        )
        if lhs_p != rhs_p or common % 2 == 0 or vp(big_x + big_y, 2) != big_n:
            return False, 0, 0, 0
        return True, x_mid, z_end, big_v

    for x0, mid_exp, end_exp in ((241, 181, 17), (1777, 1333, 125)):
        arc_ok, mid_got, end_got, v_got = verify_two_arc(x0, 1)
        if not arc_ok or (mid_got, end_got, v_got) != (mid_exp, end_exp, 63):
            ok = False

    # 4. Exact 3^(2 mu) identity across all two-circuit arcs of 18 hostile controls.
    controls = (
        [(n, -1, False) for n in (5, 17)]
        + [(n, 5, False) for n in (1, 5, 19, 23, 187, 347)]
        + [
            (23, 5, False),
            (187, 5, False),
            (347, 5, False),
            (319, 13, False),
            (3811, 29, False),
        ]
        + [(n, 1, True) for n in (27, 6171, 77031, 837799, 34_098_946_047)]
    )
    for start_n, d_off, finite in controls:
        path = trace_orbit(start_n, d_off, finite)
        heads = [
            i
            for i, x in enumerate(path)
            if (x & 1) and ((finite and i == 0) or (path[i - 1] & 1) == 0)
        ]
        n_arcs = len(heads) - (1 if finite else 0)
        for idx in range(n_arcs):
            arc_ok, _, _, _ = verify_two_arc(path[heads[idx]], d_off)
            if not arc_ok:
                ok = False
                break

    # 5. Rational crossing controls: 67/61 -> 1063/61 (1 circuit) and 35/13 -> 115/13 -> 1087/13 (2 circuits).
    if circuit_data(67, 61)[2] != 1063:
        ok = False
    if circuit_data(35, 13)[2] != 115 or circuit_data(115, 13)[2] != 1087:
        ok = False

    chk.check(
        'Clause (a2) two-circuit count F_(12/5)(2) <= 19,571,569,585,630 (EF 8.1) / 134,784,102,667,454,170,126 (EF 3.3), exact 3^(2 mu) identity, and witnesses',
        ok,
    )


def check_clause_b_cycle_thresholds(chk: Checker) -> None:
    """Verify Clause (b): cycle threshold m >= 9,547,073,247 (ln m >= 23) across all r = 1..4 rows."""
    ok = True
    ln2 = arb(2).log()
    # L328 conversion: 120 / ln 2 + 1 < 175, 175^10 < 2^77, 22 / ln 2 < e^(7/2).
    if not (
        bool(arb(120) / ln2 + arb(1) < arb(175))
        and (175**10) < (1 << 77)
        and bool(arb(22) / ln2 < (arb(7) / arb(2)).exp())
    ):
        ok = False

    # Verify all EF 8.1 rows (r = 1, 2, 3, 4) and EF 3.3 row (r = 1).
    ef81_rows = [
        (
            1,
            Fraction(2348, 1000),
            Fraction(2348, 1000),
            Fraction(63816, 10**5),
            756_104_008,
            9_553_172_188,
        ),
        (
            2,
            Fraction(2338, 1000),
            Fraction(3_705_644, 10**6),
            Fraction(61557, 10**5),
            526_588_727,
            9_603_392_045,
        ),
        (
            3,
            Fraction(2338, 1000),
            Fraction(5_873_308, 10**6),
            Fraction(61557, 10**5),
            390_211_496,
            9_618_521_228,
        ),
        (
            4,
            Fraction(2342, 1000),
            Fraction(9_324_902, 10**6),
            Fraction(62461, 10**5),
            299_809_026,
            9_547_073_247,
        ),
    ]
    for r_step, gamma, grid_b, eps_exp, f8_exp, m8_exp in ef81_rows:
        w_got, l_h, u_h = single_profile_81(gamma)
        eps_val = sum(w_got) - 2
        if (
            eps_val != eps_exp
            or not (grid_b >= gamma * (HI_THETA ** (r_step - 1)))
            or not (grid_b > HI_THETA**r_step)
        ):
            ok = False
        f8_got, _, _, _, _ = count_ef81(grid_b, eps_val, l_h, u_h, profiles=1)
        m8_got = cycle_m_threshold(grid_b, r_step, f8_got)
        if f8_got != f8_exp or m8_got > m8_exp:
            ok = False

    if not (
        bool(arb(9_547_073_247).log() < arb(23))
        and bool(arb(9_553_172_188).log() < arb(23))
    ):
        ok = False

    # EF 3.3 r = 1 row (gamma = B = 2.370).
    gamma33 = Fraction(237, 100)
    w33, l33, u33 = single_profile_81(gamma33)
    eps33 = sum(w33) - 2
    f33_got, _, _, _ = count_ef33(gamma33, eps33, l33, u33, cut=CUT_81)
    m33_got = cycle_m_threshold(gamma33, 1, f33_got)
    if (
        eps33 != Fraction(68763, 10**5)
        or f33_got != 570_315_895_189_174
        or f33_got > 570_315_895_189_178
        or m33_got > 8_451_179_317_364_063
        or not bool(arb(8_451_179_317_364_063).log() < arb('36.68'))
    ):
        ok = False

    # Mixed 12/5 two-circuit cycle bound: 3 J <= m + F_(12/5)(1) + F_(12/5)(2).
    m_mix = cycle_m_threshold(Fraction(12, 5), 2, 563_360_458 + 19_571_569_585_630)
    if m_mix > 33_849_003_145_144 or not bool(arb(33_849_003_145_144).log() < arb(32)):
        ok = False

    chk.check(
        'Clause (b) cycle thresholds: EF 8.1 m >= 9,547,073,247 (r=4) & 9,553,172,188 (r=1, both ln m < 23); EF 3.3 m >= 8,451,179,317,364,063 (ln m < 36.68); mixed 12/5 m >= 33,849,003,145,144',
        ok,
    )


def check_clause_c_valley_rigidity(chk: Checker, quick: bool) -> None:
    """Verify Clause (c): double-spike valley rigidity (fixed gap, 3D lift, critical-line sharpness, unrestricted b)."""
    ok = True
    # 1. Fixed-gap EF 3.1 exact count at alpha = beta = 3/5 (n = 2, R = 4, eps = 1/5).
    e_val = arb(1) / arb(5)
    sp_35 = arb_floor_int(
        (arb(10**9 * (1 << 18)) / (e_val**3))
        * (arb(12) / e_val).log()
        * (arb(12).log() / e_val).log()
    )
    if sp_35 != 338_048_105_508_788_526:
        ok = False

    # Same-gap spacing witness (31, 2047) at b = 67 and different-gap counterexample (31, 47) at b = 1, 2.
    z1, w1, b_gap = 31, 2047, 67
    f2_z, f3_z = 1 << vp(z1 + 1, 2), 3 ** vp((z1 << b_gap) + 1, 3)
    f2_w, f3_w = 1 << vp(w1 + 1, 2), 3 ** vp((w1 << b_gap) + 1, 3)
    mod_gap = min(f2_z, f2_w) * min(f3_z, f3_w)
    if (
        (f2_z, f3_z, f2_w, f3_w) != (32, 9, 2048, 2187)
        or mod_gap != 288
        or (w1 - z1) % mod_gap != 0
        or (w1 - z1) ** 5 < z1**6
    ):
        ok = False
    if not (
        min(1 << vp(32, 2), 3 ** vp(63, 3)) ** 5 >= 31**3
        and min(1 << vp(48, 2), 3 ** vp(189, 3)) ** 5 >= 47**3
        and (47 - 31) ** 5 < 31**6
    ):
        ok = False

    # 2. 3D lift unimodular determinants: (X, Y, Z), (X+Y, Y, Z), (X+Z, Y, Z).
    def det3(m: tuple[tuple[int, int, int], ...]) -> int:
        return (
            m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
            - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
            + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0])
        )

    for mat in (
        ((1, 0, 0), (0, 1, 0), (0, 0, 1)),
        ((1, 1, 0), (0, 1, 0), (0, 0, 1)),
        ((1, 0, 1), (0, 1, 0), (0, 0, 1)),
    ):
        if det3(mat) != 1:
            ok = False

    # 3. Critical-line complement recurrence 2 l_(b+1) == l_b + 2 l_1 (mod 3^r) and finite witnesses.
    a_max = 8 if quick else 16
    r_max = 7 if quick else 12
    for a_val in range(1, a_max):
        for r_val in range(1, r_max):
            q_mod = 3**r_val
            comp: list[int] = []
            for b_val in range(1, 20):
                k_b = (
                    ((1 << b_val) - 1) * pow(1 << (a_val + b_val), -1, q_mod) - 1
                ) % q_mod + 1
                z_b = (1 << a_val) * k_b - 1
                if ((z_b << b_val) + 1) % q_mod != 0 or (z_b + 1) % (1 << a_val) != 0:
                    ok = False
                comp.append(q_mod - k_b)
            for idx in range(len(comp) - 1):
                if (2 * comp[idx + 1] - comp[idx] - 2 * comp[0]) % q_mod != 0:
                    ok = False

    for alpha, z_w, b_w in (
        (Fraction(1, 2), 362_495, 2),
        (Fraction(2, 5), 1_542_655, 3),
        (Fraction(4, 5), 1_572_863, 4),
    ):
        beta = 1 - alpha
        t_val = 1 << b_w
        if (t_val * z_w + 1) % 3 != 0 or t_val**4 > z_w:
            ok = False
        u_pred = (t_val * z_w + 1) // 3
        if u_pred % 2 == 0 or circuit_data(2 * u_pred - 1, 1)[:3] != (1, b_w, z_w):
            ok = False
        if (1 << vp(z_w + 1, 2)) ** alpha.denominator < z_w**alpha.numerator:
            ok = False
        if (3 ** vp(t_val * z_w + 1, 3)) ** beta.denominator < z_w**beta.numerator:
            ok = False

    # 4. Unrestricted b: 2 is a primitive root mod 3^r for 1 <= r <= 12.
    for r_val in range(1, 13):
        mod_3r = 3**r_val
        if pow(2, 2 * (3 ** (r_val - 1)), mod_3r) != 1:
            ok = False
        if pow(2, 3 ** (r_val - 1), mod_3r) != mod_3r - 1:
            ok = False
        if r_val > 1 and pow(2, 2 * (3 ** (r_val - 2)), mod_3r) == 1:
            ok = False

    chk.check(
        'Clause (c) double-spike valley rigidity: EF 3.1 count 338,048,105,508,788,526, 3D unimodular lift, critical-line recurrence & witnesses, and primitive-root check',
        ok,
    )


def main(argv: list[str] | None = None) -> int:
    """Run the L13750 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13750: one- and two-circuit crossing ceilings, ln m >= 23 cycle threshold, and double-spike valley rigidity.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    ctx.dps = 160
    chk = Checker()
    t0 = time.time()
    print(f'L13750 checks [{"quick" if quick else "full"}, arb dps={ctx.dps}]')

    check_clause_a1_one_circuit(chk)
    check_clause_a2_two_circuit(chk)
    check_clause_b_cycle_thresholds(chk)
    check_clause_c_valley_rigidity(chk, quick=quick)

    print(f'Completed in {time.time() - t0:.2f}s')
    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
