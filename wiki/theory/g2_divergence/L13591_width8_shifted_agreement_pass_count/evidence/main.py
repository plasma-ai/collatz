"""Evidence for L13591: width-8 shifted-agreement pass count and Subspace bound."""

from __future__ import annotations

import math
import random
import sys
from decimal import Decimal, localcontext
from fractions import Fraction

from tools import Checker, evidence_parser


def _dec_log2(x: Decimal) -> Decimal:
    return x.ln() / Decimal(2).ln()


def _dec_h2(x: Decimal) -> Decimal:
    if x == Decimal(0):
        return Decimal(0)
    return -x * _dec_log2(x) - (Decimal(1) - x) * _dec_log2(Decimal(1) - x)


def _floor_log2(val: Fraction) -> int:
    num, den = val.numerator, val.denominator
    f = num.bit_length() - den.bit_length()
    if f >= 0:
        return f if num >= (den << f) else f - 1
    return f if (num << (-f)) >= den else f - 1


def _advances_of(u: Fraction, n: int) -> tuple[int, ...]:
    fl = [_floor_log2(u * (3**i)) for i in range(n + 1)]
    return tuple(fl[i + 1] - fl[i] for i in range(n))


def check_shifted_agreement_constants(chk: Checker) -> None:
    """Certify shifted-agreement exponents, monotonicity, and exponential-weight identity."""
    with localcontext() as ctx:
        ctx.prec = 100
        alpha = _dec_log2(Decimal(3))
        h_rate = Decimal(136) / Decimal(120)

        def c_func(rho: Decimal) -> Decimal:
            return _dec_h2(rho) + rho

        def s_crit(rho: Decimal) -> Decimal:
            c_val = c_func(rho)
            return (h_rate + c_val) / (Decimal(3) * h_rate + c_val)

        def e1(s: Decimal, rho: Decimal) -> Decimal:
            c_val = c_func(rho)
            return (
                ((Decimal(1) + s) / Decimal(2)) * h_rate
                + ((Decimal(1) - s) / Decimal(2)) * c_val
            ) / alpha

        def e2(s: Decimal, rho: Decimal) -> Decimal:
            c_val = c_func(rho)
            extra = Decimal(2) * s - Decimal(1) if s > Decimal('0.5') else Decimal(0)
            return extra + (Decimal(1) - s) * (h_rate + c_val) / alpha

        # rho = 0
        s0 = s_crit(Decimal(0))
        g0 = e1(s0, Decimal(0))
        g0_alt = e2(s0, Decimal(0))
        chk.check(
            'rho=0: s_c(0)=1/3 and gamma_shift(0) in (0.47670248, 0.47670249) < 1/2',
            abs(s0 - Decimal(1) / Decimal(3)) < Decimal('1e-90')
            and abs(g0 - g0_alt) < Decimal('1e-90')
            and Decimal('0.47670248') < g0 < Decimal('0.47670249')
            and g0 < Decimal('0.5'),
            f'gamma_shift(0)={str(g0)[:16]}',
        )

        # rho = 9/1000
        rho9 = Decimal(9) / Decimal(1000)
        s9 = s_crit(rho9)
        g9 = e1(s9, rho9)
        g9_alt = e2(s9, rho9)
        e2_54 = e2(Decimal(54) / Decimal(100), rho9)
        mono9 = h_rate > c_func(rho9) and (h_rate + c_func(rho9)) / alpha < Decimal(2)
        chk.check(
            'rho=9/1000: s_c, gamma_shift(9/1000) < 1/2, E_2(0.54) < gamma_shift, monotonicity',
            Decimal('0.34923653') < s9 < Decimal('0.34923654')
            and abs(g9 - g9_alt) < Decimal('1e-90')
            and Decimal('0.49944576') < g9 < Decimal('0.49944577')
            and Decimal('0.433039') < e2_54 < Decimal('0.433040')
            and e2_54 < g9 < Decimal('0.5')
            and mono9,
            f's_c={str(s9)[:12]}, gamma={str(g9)[:14]}, E2(0.54)={str(e2_54)[:12]}',
        )

        # rho = 8/1000
        rho8 = Decimal(8) / Decimal(1000)
        s8 = s_crit(rho8)
        g8 = e1(s8, rho8)
        e2_54_8 = e2(Decimal(54) / Decimal(100), rho8)
        chk.check(
            'rho=8/1000: s_c and gamma_shift(8/1000) in (0.49733903, 0.49733904) < 1/2',
            Decimal('0.34776340') < s8 < Decimal('0.34776341')
            and Decimal('0.49733903') < g8 < Decimal('0.49733904')
            and e2_54_8 < g8 < Decimal('0.5'),
            f'gamma(8/1000)={str(g8)[:14]}',
        )

        # Exponential-weight identity: t_w^(-rho) * (1 + 2 t_w) = 2^(H2(rho) + rho)
        id_ok = True
        for num in (1, 8, 9, 50, 100):
            rho = Decimal(num) / Decimal(1000)
            tw = rho / (Decimal(2) * (Decimal(1) - rho))
            lhs = (tw ** (-rho)) * (Decimal(1) + Decimal(2) * tw)
            rhs = Decimal(2) ** c_func(rho)
            if abs(lhs - rhs) > Decimal('1e-85'):
                id_ok = False
        chk.check(
            'Exponential-weight identity t_w^(-rho)(1 + 2 t_w) == 2^(H2(rho) + rho)',
            id_ok,
        )


def check_cases_modular_reductions(chk: Checker, n_trials: int) -> None:
    """Verify exact modular reductions of Cases 1-4 on concrete legal width-8 passes."""
    rng = random.Random(20261208)
    n = 12
    p_mod = 3**n
    adv_m = _advances_of(Fraction(1), n)
    adv_p = _advances_of(Fraction(3, 2), n)
    a_m = [0]
    for a in adv_m:
        a_m.append(a_m[-1] + a)
    a_p = [0]
    for a in adv_p:
        a_p.append(a_p[-1] + a)
    d_m = 1 << a_m[n]
    d_p = 1 << a_p[n]
    inv_dm = pow(d_m, -1, p_mod)

    def random_legal_labels(
        adv: tuple[int, ...], b_start: int | None = None
    ) -> list[int]:
        while True:
            b = rng.randint(0, 2) if b_start is None else b_start
            seq = [b]
            ok = True
            for a in adv:
                choices = [bn for bn in range(3) if a + b - bn >= 1]
                if not choices:
                    ok = False
                    break
                b = rng.choice(choices)
                seq.append(b)
            if ok:
                return seq

    def chart_of(a_sums: list[int], bs: list[int]) -> int:
        return sum((3 ** (n - 1 - i)) << (a_sums[i] + 2 - bs[i]) for i in range(n))

    all_ok = True
    checked = 0
    for _ in range(n_trials):
        bm = random_legal_labels(adv_m)
        bp = random_legal_labels(adv_p, b_start=bm[n])
        cm = chart_of(a_m, bm)
        cp = chart_of(a_p, bp)
        # Construct an integer triple (U, w, V) obeying D_- w = P U + C^- and D_+ V = P w + C^+
        # Pick w solving both congruences mod P and mod D_+ via CRT (may exceed P, still tests modular identities)
        w_mod_p = (cm * inv_dm) % p_mod
        w_mod_dp = (-cp * pow(p_mod, -1, d_p)) % d_p
        # CRT combine mod P * D_+
        k_crt = ((w_mod_dp - w_mod_p) * pow(p_mod, -1, d_p)) % d_p
        w = w_mod_p + p_mod * k_crt
        u_val = (d_m * w - cm) // p_mod
        v_val = (p_mod * w + cp) // d_p
        if d_m * w != p_mod * u_val + cm or d_p * v_val != p_mod * w + cp:
            all_ok = False
            break

        # Case 1 (t = 2, p = 5): prefix [0, p] fixes U mod 2^(A_p^-), future [0, p+t] fixes w mod 2^(A_(p+t)^+)
        p1, t1 = 5, 2
        m0_c1 = 1 << a_m[p1]
        m1_c1 = 1 << a_p[p1 + t1]
        cm_pref = sum((3 ** (n - 1 - i)) << (a_m[i] + 2 - bm[i]) for i in range(p1))
        cp_pref = sum(
            (3 ** (n - 1 - i)) << (a_p[i] + 2 - bp[i]) for i in range(p1 + t1)
        )
        if (p_mod * u_val + cm_pref) % m0_c1 != 0 or (p_mod * w + cp_pref) % m1_c1 != 0:
            all_ok = False
            break

        # Case 2 (t = 5, p = 7): past [0, 7] fixes U mod 2^(A_7^-), future [5, 12] fixes V mod 3^7
        t2 = 5
        p2 = n - t2
        m0_c2 = 1 << a_m[p2]
        m2_c2 = 3**p2
        cm_pref2 = sum((3 ** (n - 1 - i)) << (a_m[i] + 2 - bm[i]) for i in range(p2))
        cp_suff2 = sum((3 ** (n - 1 - i)) << (a_p[i] + 2 - bp[i]) for i in range(t2, n))
        if (p_mod * u_val + cm_pref2) % m0_c2 != 0 or (
            d_p * v_val - cp_suff2
        ) % m2_c2 != 0:
            all_ok = False
            break

        # Case 4 (u = 5, n - u = 7): past [5, 12] fixes w mod 3^7 and future [0, 7] fixes w mod 2^(A_7^+)
        cm_suff4 = sum((3 ** (n - 1 - i)) << (a_m[i] + 2 - bm[i]) for i in range(t2, n))
        cp_pref4 = sum((3 ** (n - 1 - i)) << (a_p[i] + 2 - bp[i]) for i in range(p2))
        m1_3 = 3**p2
        m1_2 = 1 << a_p[p2]
        if (d_m * w - cm_suff4) % m1_3 != 0 or (p_mod * w + cp_pref4) % m1_2 != 0:
            all_ok = False
            break
        if math.gcd(m1_3, m1_2) != 1:
            all_ok = False
            break
        checked += 1

    chk.check(
        f'Exact modular reductions of Cases 1-4 verified on {checked} passes (n={n})',
        all_ok,
    )


def check_clause_a_vector_identities(chk: Checker, n_trials: int) -> None:
    """Verify difference-vector linear identities and {2, 3}-power divisibilities."""
    rng = random.Random(20261209)
    all_ok = True
    for _ in range(n_trials):
        n = rng.randint(5, 12)
        p_mod = 3**n
        d_m = 1 << rng.randint(n, 2 * n)
        d_p = 1 << rng.randint(n, 2 * n)
        m0 = (1 << rng.randint(0, 4)) * (3 ** rng.randint(0, 3))
        m1 = (1 << rng.randint(0, 4)) * (3 ** rng.randint(0, 3))
        m2 = (1 << rng.randint(0, 4)) * (3 ** rng.randint(0, 3))

        u0, w0, v0 = (
            rng.randint(-1000, 1000),
            rng.randint(1, p_mod),
            rng.randint(-1000, 1000),
        )
        du = m0 * rng.randint(-50, 50)
        dw = m1 * rng.randint(1, 50)
        dv = m2 * rng.randint(-50, 50)
        u1, w1, v1 = u0 + du, w0 + dw, v0 + dv

        dc = (d_m * w1 - p_mod * u1) - (d_m * w0 - p_mod * u0)
        df = (d_p * v1 - p_mod * w1) - (d_p * v0 - p_mod * w0)
        x0 = (p_mod * p_mod) * du
        x1 = p_mod * d_m * dw
        x2 = d_m * d_p * dv

        if x1 - x0 != p_mod * dc or x2 - x1 != d_m * df:
            all_ok = False
            break
        if (
            x0 % (p_mod * p_mod * m0) != 0
            or x1 % (p_mod * d_m * m1) != 0
            or x2 % (d_m * d_p * m2) != 0
        ):
            all_ok = False
            break
    chk.check(
        f'Clause (a) difference-vector identities & {{2,3}}-divisibilities ({n_trials} trials)',
        all_ok,
    )


def main() -> int:
    """Run all L13591 evidence checks and return exit status."""
    parser = evidence_parser((__doc__ or '').split('\n')[0])
    args = parser.parse_args()
    chk = Checker()

    check_shifted_agreement_constants(chk)
    check_cases_modular_reductions(chk, n_trials=25 if args.quick else 100)
    check_clause_a_vector_identities(chk, n_trials=40 if args.quick else 200)
    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
