#!/usr/bin/env python3
"""Exact integer, Fraction, and 256-bit flint.arb verification for L13743.

Verifies:
  1. 256-bit arb certification of all Clause (a) and Clause (b) analytic
     inversion and Vaananen-Wallisser window inequalities.
  2. Clause (a): 10,784 finite mixed stretches (927 with clearance 2G <= 3d')
     checking 2^(G+d') m' = 3^(d+o) m + C and E > 2Z/5, plus both m = 1
     boundary families (odd d with g = d' = 1; 9^e == -7 mod 2^n with g = 3).
  3. Clause (b1): 4,096 exact W-hop Evertse bridges (W = 1..4) with strictly
     interlacing dyadic valuations, and 12 rational equal-bank 1-hop cycles.
  4. Clause (b2): W1/W2/W4 theta second-difference identities and pairwise
     q_theta^Z-inequivalence, least positive 20-hop integer replays for W1-W4,
     and W3 plateau entry/origin bounds through j = 9.
"""

from __future__ import annotations

import sys
import time
from fractions import Fraction
from itertools import combinations

from flint import arb, ctx

from tools import Checker, evidence_parser

ctx.prec = 256


def val(x: int | Fraction, p: int) -> int:
    """Return exact p-adic valuation of a nonzero int or Fraction."""
    if isinstance(x, Fraction):
        return val(x.numerator, p) - val(x.denominator, p)
    if x == 0:
        raise ValueError('valuation of zero')
    x = abs(x)
    if p == 2:
        return (x & -x).bit_length() - 1
    k = 0
    while x % p == 0:
        k += 1
        x //= p
    return k


def floor_log2_frac(x: Fraction) -> int:
    """Return exact floor(log_2(x)) for a positive Fraction."""
    if x <= 0:
        raise ValueError('nonpositive fraction')
    a, z = x.numerator, x.denominator
    k = a.bit_length() - z.bit_length()
    return k - int((a << max(0, -k)) < (z << max(0, k)))


def shortcut_step(x: int, carry: int = 1) -> int:
    """One shortcut step on numerator x with carry q."""
    return (3 * x + carry) >> 1 if (x & 1) else x >> 1


def bank_step(m: int, d: int) -> tuple[int, int, int]:
    """Execute one ordinary hop from bank m and depth d -> (g, d', m')."""
    x_exit = (3**d) * m - 1
    g = val(x_exit, 2)
    y_next = (x_exit >> g) + 1
    dp = val(y_next, 2)
    return g, dp, y_next >> dp


def schedule(k: int, i: int) -> tuple[int, int]:
    """Return exact (d_i, g_i) for control word W_k (k in 1..4)."""
    d = 20 + i if k != 3 else 19 + (i + 1).bit_length()
    g = {1: d // 2, 2: (29 * d) // 50, 3: d // 2, 4: 1}[k]
    return d, g


def append_bits(row: tuple[int, int, int], bits: str) -> tuple[int, int, int]:
    """Compose affine numerator row (a, z, t) along parity bits."""
    a, z, t = row
    for bch in bits:
        if bch == '1':
            a, z = 3 * a, 3 * z + (1 << t)
        t += 1
    return a, z, t


def decode_bridge_bank(k: int, hops: int) -> tuple[int, int]:
    """Decode least positive starting bank m_0 and shift A for W_k over `hops` hops."""
    seq = [schedule(k, i) for i in range(hops + 1)]
    tape = ''.join('1' * d + '0' * g for d, g in seq[:-1]) + '1' * seq[-1][0] + '0'
    a, z, t = append_bits((1, 0, 0), tape)
    seed = (-z * pow(a, -1, 1 << t)) % (1 << t)
    return (seed + 1) >> seq[0][0], t - 1 - seq[0][0]


def check_analytic_constants() -> bool:
    """Certify all Clause (a) and Clause (b) inequalities in 256-bit arb."""
    ln2 = arb(2).log()
    ln3 = arb(3).log()
    sigma = ln3 / ln2
    beta0 = (arb(5) - arb(3) * sigma) / arb(2)

    # Clause (a) inequalities.
    if not (arb('1.584962500721') < sigma < arb('1.584962500722')):
        return False
    if not (arb('0.122556248918') < beta0 < arb('0.122556248919')):
        return False
    if not (beta0 > arb(3) / arb(25)):
        return False
    if not (arb(48) * ln3 / (ln2**4) < arb(300) and ln2 * ln3 < arb(1)):
        return False
    if not (
        arb(5) / (arb(2) * beta0) < arb(21)
        and arb(1) / sigma + arb(3) / (arb(2) * beta0) < arb(14)
    ):
        return False
    if not (arb(21) * ln2 < arb(24) and arb(14) * ln3 < arb(24)):
        return False

    # 48-bit clearance / Matveev inversion.
    if not (
        arb(2) ** 48
        > arb(5) * (arb(2) ** 38) * (arb(1) + (arb(24) * (arb(2) ** 48)).log())
    ):
        return False
    # 48-bit Bugeaud-Laurent gap inversion.
    if not (
        arb(300) * (arb(2) + arb(48) * ln2) ** 2 / (arb(2) ** 48) < arb(1) / arb(2)
    ):
        return False
    # 104-bit reduced-ratio inversion.
    rhs_104 = arb(1) / (arb(2) ** 104) + (arb(2) ** 38) * (
        arb(1) + (arb(24) * (arb(2) ** 104)).log()
    ) / ((arb(2) ** 104) * ln2)
    if not (rhs_104 < arb(1) / (arb(2) ** 55)):
        return False
    # 48-bit source-only d' >= d/2 inversion.
    if not (arb(180000) * (arb(2) + (arb(1) + arb(2) ** 48).log()) ** 4 < arb(2) ** 48):
        return False

    # Clause (b) inequalities: 4*sigma - 1 < 6 and VW windows.
    if not (arb(4) * sigma - arb(1) < arb(6)):
        return False
    if not (arb(19) / arb(12) < sigma < arb(317) / arb(200)):
        return False
    for p_val, k_val, ell, bound_q in (
        (2, 1, 4, Fraction(1, 18)),
        (50, 29, 100, Fraction(1, 300)),
        (1, 0, 1, Fraction(3, 8)),
    ):
        gamma_vw = arb(1) - arb(p_val + k_val) / (arb(p_val) * sigma)
        gamma_cap = (arb(2 * ell + 1) - (arb(1 + 4 * ell * ell)).sqrt()) / arb(2 * ell)
        if not (
            gamma_vw < arb(bound_q.numerator) / arb(bound_q.denominator) < gamma_cap
        ):
            return False
        # Also verify exact rational squaring certificate.
        lhs = 2 * ell + 1 - 2 * ell * bound_q
        if not (lhs > 0 and lhs * lhs > 1 + 4 * ell * ell):
            return False
    return True


def check_clause_a_stretches_and_controls(quick: bool) -> bool:
    """Check finite mixed stretches, clearance gap, and both m = 1 boundary families."""
    x_lim = 512 if quick else 2048
    cases = 0
    clear_cases = 0
    for x in range(1, x_lim, 2):
        z = x
        d = val(x + 1, 2)
        m = (x + 1) >> d
        for _ in range(d):
            z = shortcut_step(z)
        y_exit = z + 1
        o_steps = 0
        c_toll = 0
        for g_idx in range(35):
            odd = z & 1
            c_toll = 3 * c_toll if odd else c_toll + (1 << g_idx)
            o_steps += odd
            g_steps = g_idx + 1
            z = shortcut_step(z)
            if odd == 0 and (z & 1) == 1:
                dp = val(z + 1, 2)
                mp = (z + 1) >> dp
                if (mp << (g_steps + dp)) != (3 ** (d + o_steps)) * m + c_toll:
                    return False
                if not (
                    c_toll > 0
                    and (c_toll & 1) == 1
                    and c_toll * (1 << o_steps) <= (1 << g_steps) * (3**o_steps)
                ):
                    return False
                cases += 1
                if 2 * g_steps <= 3 * dp:
                    clear_cases += 1
                    # Exact fifth-power check for E > 2Z/5: (2^d' m' (2/3)^o)^5 > (3^d m)^2.
                    if not (
                        ((1 << dp) * mp * (1 << o_steps)) ** 5
                        > ((3**o_steps) ** 5) * (y_exit**2)
                    ):
                        return False

    if not quick and (cases != 10784 or clear_cases != 927):
        return False

    # Boundary family 1 (also sharp c = sigma family): m = 1, odd d => g = d' = 1.
    for d in range(1, 60, 2):
        if bank_step(1, d) != (1, 1, (3**d + 1) // 4):
            return False

    # Boundary family 2: m = 1, g = 3, large d' >= n - 3 via 9^e == -7 mod 2^n.
    for n in range(4, 21):
        mod_2n = 1 << n
        # Find odd e in [1, 2^(n-3)] with 9^e == -7 mod 2^n by lifting bit by bit.
        e = 1
        for k_bit in range(4, n + 1):
            if (pow(9, e, 1 << k_bit) + 7) % (1 << k_bit) != 0:
                e += 1 << (k_bit - 4)
        if (e & 1) != 1 or (pow(9, e, mod_2n) + 7) % mod_2n != 0:
            return False
        g, dp, _ = bank_step(1, 2 * e)
        if g != 3 or dp < n - 3:
            return False
    return True


def check_clause_b1_bridges_and_rationals(quick: bool) -> bool:
    """Check signed W-hop Evertse bridges (W = 1..4) and rational equal-bank cycles."""
    x_lim = 512 if quick else 2048
    for x0 in range(1, x_lim, 2):
        for w_hops in range(1, 5):
            z = x0
            a_sum = 0
            d_sum = 0
            terms: list[int] = []
            d0 = val(x0 + 1, 2)
            m0 = (x0 + 1) >> d0
            mp = m0
            for _ in range(w_hops):
                d = val(z + 1, 2)
                m = (z + 1) >> d
                g, dp, mp = bank_step(m, d)
                terms = [t_val * (3**d) for t_val in terms] + [
                    1 << a_sum,
                    -(1 << (a_sum + g)),
                ]
                a_sum += g + dp
                d_sum += d
                z = (mp << dp) - 1
            y_val = (1 << a_sum) * mp
            if y_val + sum(terms) != (3**d_sum) * m0:
                return False
            v2s = [val(t_val, 2) for t_val in terms] + [a_sum]
            if any(v2s[idx] >= v2s[idx + 1] for idx in range(len(v2s) - 1)):
                return False

    # Rational equal-bank 1-hop counterfamily m = (2^d - 1)/(4^d - 3^d).
    for d in range(1, 13):
        m_rat = Fraction((1 << d) - 1, (4**d) - (3**d))
        x_rat = (1 << d) * m_rat - 1
        if x_rat <= 0 or (x_rat.denominator & 1) == 0:
            return False
        num = x_rat.numerator
        den = x_rat.denominator
        for bch in '1' * d + '0' * d:
            if (num & 1) != int(bch):
                return False
            num = shortcut_step(num, den)
        if num != x_rat.numerator:
            return False
    return True


def check_clause_b2_controls_w1_to_w4(quick: bool) -> bool:
    """Check W1/W2/W4 theta relations, least 20-hop replays, and W3 plateaus."""

    # Exact theta second differences and pairwise q_theta^Z-inequivalence.
    def t_seq(k_w: int, idx: int) -> Fraction:
        a_i = sum(schedule(k_w, j)[1] + schedule(k_w, j + 1)[0] for j in range(idx))
        p_ip1 = sum(schedule(k_w, j)[0] for j in range(idx + 1))
        return Fraction(1 << a_i, 3**p_ip1)

    for k_word, period, jump in ((1, 2, 1), (2, 50, 29), (4, 1, 0)):
        q_th = Fraction(3 ** (period * period), 1 << (period * (period + jump)))
        zs: list[Fraction] = []
        for j in range(period):
            z_j = t_seq(k_word, j + period) / t_seq(k_word, j)
            if t_seq(k_word, j + 2 * period) != t_seq(k_word, j) * z_j * z_j / q_th:
                return False
            if jump > 0:
                zs.extend((z_j, z_j * (1 << jump)))
            else:
                zs.append(z_j)
        want_ell = 2 * period if jump > 0 else 1
        if len(zs) != want_ell:
            return False
        for z1, z2 in combinations(zs, 2):
            ratio = z1 / z2
            v3_rat = val(ratio, 3)
            if v3_rat % (period * period) == 0 and ratio == q_th ** (
                v3_rat // (period * period)
            ):
                return False

    # Decode and replay least positive 20-hop integer banks for all four words W1-W4.
    for k_word in range(1, 5):
        m_cur, _ = decode_bridge_bank(k_word, 20)
        if m_cur <= 0 or (m_cur & 1) == 0:
            return False
        for i in range(20):
            d_i, g_i = schedule(k_word, i)
            gg, dp, m_cur = bank_step(m_cur, d_i)
            if (gg, dp) != (g_i, schedule(k_word, i + 1)[0]):
                return False

    # W3 plateau divisibility and entry-to-origin transport bounds for j = 1..9 (quick: 1..6).
    j_max = 6 if quick else 9
    for j in range(1, j_max + 1):
        s_start = (1 << j) - 1
        d = 20 + j
        g = d // 2
        a_val = 3**d
        b_val = 1 << (d + g)
        c_val = (1 << g) - 1
        if not (a_val > b_val):
            return False
        # Exact ceil lower bound on m_s from B^s | (a - B) m_s + c.
        m_entry_min = (b_val**s_start - c_val + (a_val - b_val) - 1) // (a_val - b_val)
        # Transport back exactly through the s_start earlier hops.
        slope = Fraction(1)
        toll = Fraction(0)
        for i in range(s_start):
            di, gi = schedule(3, i)
            den = 1 << (gi + schedule(3, i + 1)[0])
            slope *= Fraction(3**di, den)
            toll = (3**di * toll + (1 << gi) - 1) / den
        m0_min = (Fraction(m_entry_min) - toll) / slope
        if m0_min <= 0:
            return False
        if j == 9 and floor_log2_frac(m0_min) < 20678:
            return False
    return True


def main(argv: list[str] | None = None) -> int:
    """Run the L13743 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13743: effective weighted Matveev headroom, Bugeaud-Laurent Thm 3 '
        'source-only floor, sharp W-hop return threshold, and W1-W4 exclusions.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13743 checks [{"quick" if quick else "full"}, arb prec={ctx.prec}]')

    chk.check(
        'Analytic inequalities: 256-bit arb Matveev, Bugeaud-Laurent Thm 3, Evertse, and VW window checks',
        check_analytic_constants(),
    )
    chk.check(
        'Clause (a): finite mixed stretches with clearance gap E > 2Z/5 and both m = 1 boundary families',
        check_clause_a_stretches_and_controls(quick),
    )
    chk.check(
        'Clause (b1): exact W-hop Evertse bridges (W = 1..4) with interlacing v_2 and 12 rational equal-bank cycles',
        check_clause_b1_bridges_and_rationals(quick),
    )
    chk.check(
        'Clause (b2): W1/W2/W4 theta identities and inequivalence, 20-hop replays for W1-W4, and W3 plateau bounds',
        check_clause_b2_controls_w1_to_w4(quick),
    )

    elapsed = time.time() - t0
    print(f'L13743 elapsed: {elapsed:.2f}s')
    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
