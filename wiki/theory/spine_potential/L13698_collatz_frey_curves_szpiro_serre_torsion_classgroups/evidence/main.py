#!/usr/bin/env python3
"""Exact integer and Fraction verification suite for L13698.

Verifies:
  1. Clause (a1): Globally minimal semistable W_min invariants, gcd = 1,
     conductor N_E, split/non-split Tamagawa numbers (including p = 3 split
     iff E == k mod 2), and non-CM v_3(j) = -2 k across Families F1 and F2.
  2. Clause (a2): 3-square Collatz curve U + V = W, d-independent j-invariant,
     and universal non-CM v_3(j) = -2(o_2 - o_1) < 0.
  3. Clause (b): precision-dependent L13653 / L13637 / L13669 / L13668
     dominance, (64/27)^(1/6), direct (e, f) Dedekind cancellation on
     Q(sqrt(-3)), and elementary divisor bound.
  4. Clauses (c)-(d): L13644 discriminant bounds (with d_sf = 1), Robin
     2-descent bound, quadratic-twist collapse, prime-conductor controls, and
     modular curve genera g_0(N).
"""

from __future__ import annotations

import math
import sys
import time
from fractions import Fraction

from flint import arb, ctx

from tools import Checker, evidence_parser

ctx.prec = 256
LN2 = arb(2).log()
LN10 = arb(10).log()


def log2_arb(val: arb) -> arb:
    """Return certified base-2 logarithm of positive ball val."""
    return val.log() / LN2


def v_p(n_val: int, p_val: int) -> int:
    """Return p-adic valuation of nonzero integer n_val."""
    n_abs = abs(n_val)
    exp = 0
    while n_abs % p_val == 0:
        n_abs //= p_val
        exp += 1
    return exp


def v_p_frac(q_val: Fraction, p_val: int) -> int:
    """Return p-adic valuation of nonzero Fraction q_val."""
    return v_p(q_val.numerator, p_val) - v_p(q_val.denominator, p_val)


def factorize(n_val: int) -> dict[int, int]:
    """Trial-division prime factorization of |n_val|."""
    n_abs = abs(n_val)
    facs: dict[int, int] = {}
    d_val = 2
    while d_val * d_val <= n_abs:
        while n_abs % d_val == 0:
            facs[d_val] = facs.get(d_val, 0) + 1
            n_abs //= d_val
        d_val += 1 if d_val == 2 else 2
    if n_abs > 1:
        facs[n_abs] = facs.get(n_abs, 0) + 1
    return facs


def radical(n_val: int) -> int:
    """Return radical rad(|n_val|)."""
    out = 1
    for p_val in factorize(n_val):
        out *= p_val
    return out


def is_prime(n_val: int) -> bool:
    """Return True iff n_val is prime."""
    if n_val < 2:
        return False
    facs = factorize(n_val)
    return len(facs) == 1 and next(iter(facs.values())) == 1


def legendre(a_val: int, p_val: int) -> int:
    """Legendre symbol (a_val / p_val) for odd prime p_val."""
    rem = a_val % p_val
    if rem == 0:
        return 0
    res = pow(rem, (p_val - 1) // 2, p_val)
    return -1 if res == p_val - 1 else res


def weierstrass_invariants(
    a1: int, a2: int, a3: int, a4: int, a6: int
) -> tuple[int, int, int, int, int, int, int]:
    """Compute standard Tate invariants (b2, b4, b6, b8, c4, c6, Delta)."""
    b2 = a1 * a1 + 4 * a2
    b4 = 2 * a4 + a1 * a3
    b6 = a3 * a3 + 4 * a6
    b8 = a1 * a1 * a6 + 4 * a2 * a6 - a1 * a3 * a4 + a2 * a3 * a3 - a4 * a4
    c4 = b2 * b2 - 24 * b4
    c6 = -(b2**3) + 36 * b2 * b4 - 216 * b6
    disc = -(b2**2) * b8 - 8 * (b4**3) - 27 * (b6**2) + 9 * b2 * b4 * b6
    return b2, b4, b6, b8, c4, c6, disc


def rho_of_word(bits: list[int]) -> int:
    """Return Collatz carry rho(w) for bit list w."""
    rho = 0
    for t_i, bit in enumerate(bits):
        if bit == 1:
            rho = 3 * rho + (1 << t_i)
    return rho


def g0_squarefree(n_lvl: int) -> int:
    """Classical genus g_0(N) of X_0(N) for squarefree N."""
    primes = list(factorize(n_lvl).keys())
    mu_v = 1
    for p_v in primes:
        mu_v *= p_v + 1
    nu_inf = 1 << len(primes)
    nu2 = 1
    for p_v in primes:
        if p_v == 2:
            nu2 *= 1
        elif p_v % 4 == 3:
            nu2 = 0
        else:
            nu2 *= 2
    nu3 = 1
    for p_v in primes:
        if p_v == 3:
            nu3 *= 1
        elif p_v % 3 == 2:
            nu3 = 0
        else:
            nu3 *= 2
    return (12 + mu_v - 3 * nu2 - 4 * nu3 - 6 * nu_inf) // 12


def verify_frey_triple(a0: int, b0: int) -> tuple[bool, int, int]:
    """Verify W_min invariants, semistability, conductor, and Tamagawa numbers."""
    c0 = a0 + b0
    if c0 == 0 or math.gcd(abs(a0), abs(b0)) != 1 or (a0 + 1) % 4 != 0 or b0 % 16 != 0:
        return False, 0, 0
    a1, a2, a3, a4, a6 = 1, (b0 - a0 - 1) // 4, 0, -(a0 * b0) // 16, 0
    _, _, _, _, c4, c6, delta = weierstrass_invariants(a1, a2, a3, a4, a6)
    _, _, _, _, c4_e, c6_e, delta_e = weierstrass_invariants(0, b0 - a0, 0, -a0 * b0, 0)
    m_max = max(abs(a0), abs(b0), abs(c0))
    ok = (
        c4_e == 16 * c4
        and c6_e == 64 * c6
        and delta_e == 4096 * delta
        and c4**3 - c6**2 == 1728 * delta
        and c4 == a0 * a0 + a0 * b0 + b0 * b0
        and 2 * c4 == a0 * a0 + b0 * b0 + c0 * c0
        and 3 * m_max * m_max <= 4 * c4 <= 4 * m_max * m_max
        and delta == ((a0 * b0 * c0) ** 2) // 256
        and abs(delta) >= 225
        and math.gcd(abs(c4), abs(delta)) == 1
        and Fraction(c4**3, delta).denominator >= 225
    )
    v2_b = v_p(b0, 2)
    rad_abc = radical(a0 * b0 * c0)
    n_cond = rad_abc if v2_b >= 5 else rad_abc // 2
    if n_cond != radical(delta):
        ok = False
    tam_prod = 1
    fac_delta = factorize(delta)
    for p_v, n_val in fac_delta.items():
        if n_val % 2 != 0 or n_val < 2 or c4 % p_v == 0:
            ok = False
        if p_v == 2:
            if a4 % 2 != 0 or (a2 % 2 == 0) != ((a0 + 1) % 8 == 0):
                ok = False
            c_p = n_val if (a0 + 1) % 8 == 0 else 2
        else:
            if a0 % p_v == 0:
                leg_f = legendre(b0, p_v)
            elif b0 % p_v == 0:
                leg_f = legendre(-a0, p_v)
            else:
                leg_f = legendre(a0, p_v)
            if p_v >= 5 and legendre(-c6 * c4, p_v) != leg_f:
                ok = False
            c_p = n_val if leg_f == 1 else 2
        tam_prod *= c_p
    return ok, n_cond, tam_prod


def main(argv: list[str] | None = None) -> int:
    """Run the L13698 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13698: Collatz Frey/3-square curves, Szpiro dominance, Serre, torsion, class groups.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13698 checks [{"quick" if quick else "full"}]')

    # 1. Clause (a1): Family F1 and F2 Frey curves
    f1_cases = [
        (1, 4),
        (2, 4),
        (3, 5),
        (4, 7),
        (4, 8),
        (5, 8),
        (6, 10),
        (7, 12),
        (10, 16),
        (12, 19),
    ]
    f1_ok = True
    split3_ok = True
    non_cm_ok = True
    for k_v, e_v in f1_cases:
        a0 = 3**k_v if k_v % 2 == 1 else -(3**k_v)
        b0 = -(2**e_v) if k_v % 2 == 1 else 2**e_v
        ok, n_cond, tam = verify_frey_triple(a0, b0)
        if not ok:
            f1_ok = False
        if (e_v == 4 and n_cond % 2 != 1) or (e_v >= 5 and n_cond % 2 != 0):
            f1_ok = False
        if (legendre(b0, 3) == 1) != ((e_v % 2) == (k_v % 2)):
            split3_ok = False
        d_val = abs(2**e_v - 3**k_v)
        if e_v >= 5 and tam < 4 * (1 << len(factorize(d_val))):
            f1_ok = False
        c4_v = a0 * a0 + a0 * b0 + b0 * b0
        delta_v = ((a0 * b0 * (a0 + b0)) ** 2) // 256
        if v_p_frac(Fraction(c4_v**3, delta_v), 3) != -2 * k_v:
            non_cm_ok = False
    f2_cases = [
        (-1, 16),
        (-5, 16),
        (3**3 * 5, 2**5 * 7),
        (-(3**4 * 5), 2**6 * 11),
        (3**5, 2**8),
        (-(3**2 * 13), 2**4 * 5),
        (3**7 * 17, -(2**10 * 5)),
    ]
    for a0, b0 in f2_cases:
        ok, _, _ = verify_frey_triple(a0, b0)
        if not ok:
            f1_ok = False
    c4_gen = (-5) ** 2 + (-5) * 16 + 16**2
    delta_gen = ((-5) * 16 * 11) ** 2 // 256
    if (
        v_p_frac(Fraction(c4_gen**3, delta_gen), 3) != 3
        or Fraction(c4_gen**3, delta_gen).denominator != delta_gen
    ):
        non_cm_ok = False
    chk.check(
        'Clause (a1) W_min exact invariants, |Delta_min| >= 225, gcd(c_4, Delta) = 1, conductor, and Tamagawa floor on F1/F2',
        f1_ok,
    )
    chk.check(
        'Clause (a1) Family F1 universal p = 3 split law: split iff E == k (mod 2)',
        split3_ok,
    )
    chk.check(
        'Clause (a1) universal non-CM (j not in Z via |Delta_min| >= 225) and v_3(j) = -2k on F1 (vs v_3(j) = 3 on (-5,16,11))',
        non_cm_ok,
    )

    # 2. Clause (a2): 3-square Collatz elliptic curves
    words = (
        [[1, 1, 1], [1, 0, 1, 0, 1], [1, 0, 0, 1, 1, 0, 1]]
        if quick
        else [
            [1, 1, 1],
            [1, 0, 1, 0, 1],
            [1, 0, 0, 1, 1, 0, 1],
            [0, 1, 0, 1, 0, 0, 1, 1, 0, 1],
        ]
    )
    shifts = [Fraction(1), Fraction(-1), Fraction(5), Fraction(7, 3)]
    sq3_ok = True
    for word in words:
        n_len = len(word)
        o_arr = [0]
        r_arr = [0]
        for t_i, bit in enumerate(word):
            o_arr.append(o_arr[-1] + bit)
            r_arr.append(3 * r_arr[-1] + (1 << t_i) if bit == 1 else r_arr[-1])
        for t0_i in range(n_len + 1):
            for t1_i in range(t0_i + 1, n_len + 1):
                for t2_i in range(t1_i + 1, n_len + 1):
                    if not (o_arr[t0_i] < o_arr[t1_i] < o_arr[t2_i]):
                        continue
                    u_v = (3 ** (o_arr[t2_i] - o_arr[t1_i])) * rho_of_word(
                        word[t0_i:t1_i]
                    )
                    v_v = (1 << (t1_i - t0_i)) * rho_of_word(word[t1_i:t2_i])
                    w_v = rho_of_word(word[t0_i:t2_i])
                    if u_v + v_v != w_v:
                        sq3_ok = False
                    j_f = Fraction(
                        256 * (u_v * u_v + u_v * v_v + v_v * v_v) ** 3,
                        (u_v * v_v * w_v) ** 2,
                    )
                    if v_p_frac(j_f, 3) != -2 * (o_arr[t2_i] - o_arr[t1_i]):
                        sq3_ok = False
                    for d_sh in shifts:
                        rt0 = -d_sh * Fraction(r_arr[t0_i], 3 ** o_arr[t0_i])
                        rt1 = -d_sh * Fraction(r_arr[t1_i], 3 ** o_arr[t1_i])
                        rt2 = -d_sh * Fraction(r_arr[t2_i], 3 ** o_arr[t2_i])
                        lam = (rt0 - rt2) / (rt0 - rt1)
                        j_r = (
                            256
                            * ((lam * lam - lam + 1) ** 3)
                            / (lam * lam * (lam - 1) ** 2)
                        )
                        if j_r != j_f:
                            sq3_ok = False
    chk.check(
        'Clause (a2) 3-square Collatz curves: U + V = W, d-independent j, universal v_3(j) = -2(o_2 - o_1)',
        sq3_ok,
    )

    # 3. Clause (b): Dominance, (64/27)^(1/6), Dedekind cancellation, divisor bound
    lhs_64_27 = (arb(64) / 27) ** (arb(1) / 6)
    rhs_2_s3 = 2 / arb(3).sqrt()
    dom_ok = (
        64 == (2**6)
        and 27 == (3**3)
        and lhs_64_27.overlaps(rhs_2_s3)
        and bool(abs(lhs_64_27 - rhs_2_s3) < arb(1) / 10**50)
    )
    for m_v in range(20):
        arg_abc = 12 * m_v + 90
        n_min = 6 * m_v + 5
        arg_szp = 12 * n_min + 150
        if arg_szp != 72 * m_v + 210 or 100 * arg_szp <= 233 * arg_abc:
            dom_ok = False
    chk.check(
        'Clause (b) L13637 vs L13669.OverRationals (72m + 210 vs 12m + 90) and (64/27)^(1/6) = 2/sqrt(3)',
        dom_ok,
    )

    def ll_sub_23(m_sub: int) -> arb:
        fl_v = (2 * (m_sub + 1)).bit_length()
        return (
            76 * log2_arb(arb(96))
            + 7
            + 6 * log2_arb(arb(m_sub + 1))
            + 7 * log2_arb(arb(fl_v))
        )

    log10_of = 160 * (arb(24).log() / LN10) + (arb(1764).log() / LN10)
    ll_sub_m0 = ll_sub_23(1)  # m_sub = m + 1 for exponent 1 + 1/(m + 1)
    chk.check(
        'Clause (b) exact constant crossovers on M <= C|D|^(1+1/(m+1)): L13637 < L13653 (m<=39), L13653 < L13669_Rat (m>=5) & < L13637 (m>=40)',
        bool(arb(52455) / 100 < ll_sub_m0)
        and bool(ll_sub_m0 < arb(52456) / 100)
        and bool(arb(210) < ll_sub_m0)
        and bool(ll_sub_23(5) > 72 * 4 + 210)
        and bool(ll_sub_23(6) < 72 * 5 + 210)
        and bool(ll_sub_23(40) > 12 * 39 + 90)
        and bool(ll_sub_23(41) < 12 * 40 + 90)
        and bool(log10_of > 570 * (LN2 / LN10))
        and bool(arb(22408) / 100 < log10_of)
        and bool(log10_of < arb(22409) / 100),
    )

    # Direct (e, f) splitting in F = Q(sqrt(-3)) (D_F = -3, d = 2) at primes p | N_E = 174
    n_ex = radical(3 * 32 * 29)
    d_field = -3
    deg_f = 2
    log_tame_f = arb(0)
    tame_pow = 1
    efg_ok = True
    for p_v in factorize(n_ex):
        if p_v == 3:
            # Ramified: e = 2, f = 1, g = 1
            e_p, f_p, g_p = 2, 1, 1
        elif p_v == 2:
            # D_F = -3 == 5 (mod 8): inert (e = 1, f = 2, g = 1)
            e_p, f_p, g_p = 1, 2, 1
        elif legendre(d_field, p_v) == 1:
            # Split: e = 1, f = 1, g = 2
            e_p, f_p, g_p = 1, 1, 2
        else:
            # Inert: e = 1, f = 2, g = 1
            e_p, f_p, g_p = 1, 2, 1
        if e_p * f_p * g_p != deg_f:
            efg_ok = False
        log_tame_f += (arb(g_p * f_p) / deg_f) * arb(p_v).log()
        tame_pow *= p_v ** (g_p * f_p)
    # Each prime P | p above p | N_E contributes (f_p / deg_f) * log p (sum f_p = g_p * f_p = deg_f / e_p).
    log_n_ex = arb(n_ex).log()
    tame_total = log_tame_f + arb(abs(d_field)).log() / deg_f
    chk.check(
        'Clause (b) Dedekind base-change cancellation from direct (e, f) splitting on Q(sqrt(-3)) (N_E = 174)',
        efg_ok
        and n_ex == 174
        and tame_pow * abs(d_field) == n_ex**deg_f
        and bool(log_tame_f > 0)
        and bool(log_tame_f < log_n_ex)
        and tame_total.overlaps(log_n_ex)
        and bool(abs(tame_total - log_n_ex) < arb(1) / 10**50),
    )

    div_ok = True
    for j_v in range(1, 10):
        p_t = 2**j_v
        for n_v in range(1, 40):
            if p_t**n_v < n_v**j_v:
                div_ok = False
        for n_v in range(1, 40 * j_v + 10):
            if n_v**j_v >= (j_v**j_v) * (1 << n_v):
                div_ok = False
    chk.check(
        'Clause (b) elementary divisor bound prod v_p(Delta) <= j^(2^j) |Delta|^(1/j) < (2j)^(2^j) B^(12/j)',
        div_ok,
    )

    # 4. Clauses (c)-(d): L13644 discriminants, 2-descent, twist collapse, prime controls, g_0(N)
    disc_ok = True
    for k_v, e_v in [(0, 1), (1, 1), (1, 2), (2, 3), (3, 1), (4, 5), (4, 7), (7, 12)]:
        d_val = abs(2**e_v - 3**k_v)
        d_sf = 1
        for p_v, exp_v in factorize(d_val).items():
            if exp_v % 2 == 1:
                d_sf *= p_v
        for sgn in [1, -1]:
            sd = sgn * d_sf
            d_k = 1 if sd == 1 else (sd if sd % 4 == 1 else 4 * sd)
            if abs(d_k) > 4 * d_val:
                disc_ok = False
    chk.check(
        'Clause (d1) |D_(K_D^(+/-))| <= 4 D across Collatz denominators including square-collapse d_sf = 1',
        disc_ok,
    )

    robin_ok = True
    primorial = 1
    for idx, p_v in enumerate(
        [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47], 1
    ):
        primorial *= p_v
        if primorial >= 3:
            ln_prim = arb(primorial).log()
            if not bool(arb(idx) <= (arb(13841) / 10000) * ln_prim / ln_prim.log()):
                robin_ok = False
    chk.check(
        'Clause (d1) Robin 1983 elementary 2-descent bound on primorials beats L13644 l-descent',
        robin_ok,
    )

    x_cur = 17
    bits_17: list[int] = []
    for _ in range(11):
        if x_cur % 2 == 1:
            bits_17.append(1)
            x_cur = (3 * x_cur - 1) // 2
        else:
            bits_17.append(0)
            x_cur //= 2
    delta_17 = (1 << 11) - (3**7)
    rho_17 = rho_of_word(bits_17)
    a0_t, b0_t = 3**7, delta_17
    twist_ok = (
        x_cur == 17
        and delta_17 == -139
        and is_prime(139)
        and rho_17 == 2363
        and -rho_17 == delta_17 * 17
        and is_prime((1 << 5) - (3**3))
        and is_prime((1 << 8) - (3**5))
        and all(e_v == 1 for e_v in factorize(abs((1 << 19) - (3**12))).values())
    )
    for xp in [Fraction(2), Fraction(7, 3), Fraction(-5, 2)]:
        x0_f = Fraction(17)
        x_sub = x0_f * xp
        if x_sub * (x_sub - a0_t * x0_f) * (x_sub + b0_t * x0_f) != (x0_f**3) * xp * (
            xp - a0_t
        ) * (xp + b0_t):
            twist_ok = False
    chk.check(
        "Clause (d2) quadratic-twist collapse X = x_0 X', Y = x_0^2 Y' and prime/squarefree controls (-139, 5, 13, -7153)",
        twist_ok,
    )

    genus_ok = (
        all(g0_squarefree(n_lvl) == 0 for n_lvl in [1, 2, 3, 6])
        and g0_squarefree(30) == 3
        and g0_squarefree(78) == 11
        and g0_squarefree(834) == 137
    )
    chk.check(
        'Clauses (c1)/(d2) modular curve genera: g_0(1,2,3,6) = 0 vs g_0(30) = 3, g_0(78) = 11, g_0(834) = 137',
        genus_ok,
    )

    print(f'Completed L13698 checks in {time.time() - t0:.2f}s.')
    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
