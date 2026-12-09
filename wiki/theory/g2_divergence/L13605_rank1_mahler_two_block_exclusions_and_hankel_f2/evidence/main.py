"""Evidence for L13605: rank-1 b-Mahler two-block exclusions and F_2 Hankel proof."""

from __future__ import annotations

import math
from fractions import Fraction

import flint
import sympy as sp

from tools import Checker, evidence_parser

flint.ctx.prec = 256

ALPHA_LO = Fraction(1054, 665)
ALPHA_HI = Fraction(485, 306)
X_SYM = sp.Symbol('x')
U_SYM = sp.Symbol('u')


def word_affine(word: str) -> tuple[int, int, int]:
    """Return (lam, o, J_w) for shortcut Collatz word in shifted coordinates z = x + 1."""
    ones = 0
    j_val = 0
    for idx, ch in enumerate(word):
        if ch == '1':
            ones += 1
            j_val = 3 * j_val
        elif ch == '0':
            j_val += 1 << idx
        else:
            raise ValueError(ch)
    return len(word), ones, j_val


def step_t(val: Fraction) -> Fraction:
    """Apply one shortcut Collatz step on Z_(2)."""
    if val.numerator % 2 == 0:
        return val / 2
    return (3 * val + 1) / 2


def pade_int(coeffs: list[int], deg: int) -> tuple[sp.Expr, sp.Expr, int]:
    """Build nonzero integer Padé pair (P0, A0) with A0(0) != 0 and P0 - F A0 = O(u^(2d+1-r))."""
    rows = [
        [
            sp.Integer(coeffs[m - j]) if m - j >= 0 else sp.Integer(0)
            for j in range(deg + 1)
        ]
        for m in range(deg + 1, 2 * deg + 1)
    ]
    ns = sp.Matrix(rows).nullspace()
    vec = ns[0]
    lcm_den = sp.ilcm(*[sp.fraction(sp.together(v))[1] for v in vec])
    a_coeffs = [int(v * lcm_den) for v in vec]
    shift = 0
    while shift <= deg and a_coeffs[shift] == 0:
        shift += 1
    a_coeffs = a_coeffs[shift:]
    max_ord = 2 * deg + 1 - shift
    p_full = [0] * max_ord
    for i in range(max_ord):
        total = 0
        for j, aj in enumerate(a_coeffs):
            if 0 <= i - j < len(coeffs):
                total += coeffs[i - j] * aj
        p_full[i] = total
    d_eff = deg - shift
    p_coeffs = p_full[: d_eff + 1]
    common = math.gcd(*[abs(c) for c in a_coeffs + p_coeffs])
    a_coeffs = [c // common for c in a_coeffs]
    p_coeffs = [c // common for c in p_coeffs]
    p0_expr = sum(c * U_SYM**i for i, c in enumerate(p_coeffs))
    a0_expr = sum(c * U_SYM**i for i, c in enumerate(a_coeffs))
    return sp.sympify(p0_expr), sp.sympify(a0_expr), d_eff


def check_word_identities(chk: Checker, quick: bool) -> None:
    """Check Clause (a): sharp J_W bound, injectivity, J_(AB) - J_(BA), and TM pairing."""
    max_lam = 6 if quick else 8
    bound_ok = True
    inj_ok = True
    for lam in range(1, max_lam + 1):
        seen_by_o: dict[int, set[int]] = {}
        for mask in range(1 << lam):
            word = format(mask, f'0{lam}b')
            w_len, ones, j_val = word_affine(word)
            hi = (3**ones) * ((1 << (lam - ones)) - 1)
            if w_len != lam or not (0 <= j_val <= hi):
                bound_ok = False
            if word == '0' * (lam - ones) + '1' * ones and j_val != hi:
                bound_ok = False
            bucket = seen_by_o.setdefault(ones, set())
            if j_val in bucket:
                inj_ok = False
            bucket.add(j_val)
    chk.check(f'sharp J_W bound for all words of length 1..{max_lam}', bound_ok)
    chk.check(f'per-(lam, o) injectivity of J_W for length 1..{max_lam}', inj_ok)

    max_ab = 3 if quick else 4
    words = [
        format(m, f'0{length}b')
        for length in range(1, max_ab + 1)
        for m in range(1 << length)
    ]
    comm_ok = True
    for word_a in words:
        la, oa, ja = word_affine(word_a)
        za = Fraction(ja, (1 << la) - 3**oa)
        for word_b in words:
            lb, ob, jb = word_affine(word_b)
            zb = Fraction(jb, (1 << lb) - 3**ob)
            _, _, jab = word_affine(word_a + word_b)
            _, _, jba = word_affine(word_b + word_a)
            rhs = ((1 << la) - 3**oa) * ((1 << lb) - 3**ob) * (zb - za)
            if jab - jba != rhs or (jab == jba) != (word_a + word_b == word_b + word_a):
                comm_ok = False
    chk.check(
        f'exact J_(AB) - J_(BA) identity and commutator equivalence (|A|,|B|<={max_ab})',
        comm_ok,
    )

    tm128 = [bin(m).count('1') % 2 for m in range(128)]
    tm_pair_ok = all(
        ''.join(wa if b == 0 else wb for b in tm128)
        == ''.join((wa + wb) if b == 0 else (wb + wa) for b in tm128[:64])
        for wa, wb in (('1', '0'), ('110', '10'), ('1110', '01'), ('10011', '0'))
    )
    chk.check('phi_(A,B)(TM) == phi_(AB,BA)(TM) on 128 bits', tm_pair_ok)


def check_general_mahler(chk: Checker) -> None:
    """Check Clause (b): 7 diverse rank-1 b-Mahler lifts + odd-constant necessity control."""
    cases: list[tuple[str, int, sp.Expr, sp.Expr, sp.Expr]] = [
        ('Thue-Morse (b=2)', 2, sp.Integer(1), sp.Integer(0), 1 - X_SYM),
        (
            '3-Complement w=001 (b=3)',
            3,
            sp.Integer(1),
            sp.Integer(0),
            1 + X_SYM - X_SYM**2,
        ),
        (
            '3-Complement w=011 (b=3)',
            3,
            sp.Integer(1),
            sp.Integer(0),
            1 - X_SYM - X_SYM**2,
        ),
        (
            '4-Balanced w=0011 (b=4)',
            4,
            sp.Integer(1),
            sp.Integer(0),
            1 + X_SYM - X_SYM**2 - X_SYM**3,
        ),
        (
            'Period-Doubling (b=2)',
            2,
            1 - X_SYM**2,
            sp.Integer(1),
            -X_SYM * (1 - X_SYM**2),
        ),
        (
            'Regular Paperfolding (b=2)',
            2,
            1 + X_SYM**2,
            sp.Integer(1),
            X_SYM * (1 + X_SYM**2),
        ),
        ('Fredholm Lacunary (b=2)', 2, sp.Integer(1), X_SYM, sp.Integer(1)),
    ]
    n_ser = 90
    all_ok = True
    for _, base_b, d_expr, n_expr, e_expr in cases:
        d_poly = sp.Poly(d_expr, X_SYM)
        e_poly = sp.Poly(e_expr, X_SYM)
        n_poly = sp.Poly(n_expr, X_SYM) if n_expr != 0 else None
        if int(d_poly.nth(0)) % 2 != 1:
            all_ok = False
        e0 = 0
        while e_poly.nth(e0) == 0:
            e0 += 1
        if int(e_poly.nth(e0)) % 2 != 1:
            all_ok = False
        r_d = int(d_poly.degree())
        r_e = int(e_poly.degree())
        r_n = int(n_poly.degree()) if n_poly is not None else -(10**9)
        r_star = max(r_d, r_e)
        rho = Fraction(r_star, base_b - 1) + Fraction(max(0, r_n - r_star), base_b)
        num_d = ALPHA_HI * rho - Fraction(e0, base_b - 1)
        deg_d = max(1, math.floor(num_d / (2 - ALPHA_HI)) + 1)

        d0 = int(d_poly.nth(0))
        f_seq = [0] * n_ser
        n0 = int(n_poly.nth(0)) if n_poly is not None else 0
        if e0 == 0 and int(e_poly.nth(0)) == d0 and n0 == 0:
            f_seq[0] = 1
        else:
            f_seq[0] = n0 // (d0 - (int(e_poly.nth(0)) if e0 == 0 else 0))
        for m in range(1, n_ser):
            rhs = int(n_poly.nth(m)) if (n_poly is not None and m <= r_n) else 0
            for j in range(r_e + 1):
                if m - j >= 0 and (m - j) % base_b == 0:
                    rhs += int(e_poly.nth(j)) * f_seq[(m - j) // base_b]
            for j in range(1, r_d + 1):
                if m - j >= 0:
                    rhs -= int(d_poly.nth(j)) * f_seq[m - j]
            if rhs % d0 != 0:
                all_ok = False
            f_seq[m] = rhs // d0

        p0, a0, d_eff = pade_int(f_seq, deg_d)
        trunc_lim = min(n_ser, 3 * deg_d + 15)
        f_trunc = sum(f_seq[m] * U_SYM**m for m in range(trunc_lim))
        rem0 = sp.Poly(sp.expand(p0 - f_trunc * a0), U_SYM)
        o_ord = 0
        while o_ord < trunc_lim and rem0.nth(o_ord) == 0:
            o_ord += 1
        o_star = Fraction(o_ord) + Fraction(e0, base_b - 1)
        d_star = Fraction(d_eff) + rho
        if not (2 * d_eff + 1 <= o_ord < trunc_lim and o_star > ALPHA_HI * d_star):
            all_ok = False

        du = d_expr.subs(X_SYM, U_SYM)
        nu = n_expr.subs(X_SYM, U_SYM)
        eu = e_expr.subs(X_SYM, U_SYM)
        delta_poly = sp.sympify(
            sp.expand(
                (du * p0 - nu * a0) * a0.subs(U_SYM, U_SYM**base_b)
                - eu * p0.subs(U_SYM, U_SYM**base_b) * a0
            )
        )
        if delta_poly == 0:
            all_ok = False

        pk1 = sp.expand(
            e_expr * p0.subs(U_SYM, X_SYM**base_b)
            + n_expr * a0.subs(U_SYM, X_SYM**base_b)
        )
        ak1 = sp.expand(d_expr * a0.subs(U_SYM, X_SYM**base_b))
        if (
            sp.Poly(pk1, X_SYM).degree() > d_star * base_b
            or sp.Poly(ak1, X_SYM).degree() > d_star * base_b
        ):
            all_ok = False
        w0 = sp.expand(p0.subs(U_SYM, X_SYM) * ak1 - pk1 * a0.subs(U_SYM, X_SYM))
        if sp.expand(w0 - sp.sympify(delta_poly).subs(U_SYM, X_SYM)) != 0:
            all_ok = False

        dk2 = sp.expand(d_expr * d_expr.subs(X_SYM, X_SYM**base_b))
        ek2 = sp.expand(e_expr * e_expr.subs(X_SYM, X_SYM**base_b))
        qk2 = sp.expand(
            n_expr * d_expr.subs(X_SYM, X_SYM**base_b)
            + e_expr * n_expr.subs(X_SYM, X_SYM**base_b)
        )
        pk2 = sp.expand(
            ek2 * p0.subs(U_SYM, X_SYM ** (base_b**2))
            + qk2 * a0.subs(U_SYM, X_SYM ** (base_b**2))
        )
        ak2 = sp.expand(dk2 * a0.subs(U_SYM, X_SYM ** (base_b**2)))
        w1 = sp.expand(pk1 * ak2 - pk2 * ak1)
        if (
            sp.expand(
                w1 - d_expr * e_expr * sp.sympify(delta_poly).subs(U_SYM, X_SYM**base_b)
            )
            != 0
        ):
            all_ok = False
    chk.check(
        '7 rank-1 b-Mahler families satisfy Padé order/degree, Delta != 0, and W_0/W_1',
        all_ok,
    )

    # Odd-constant necessity control: F(x) = 1 + x(2 - 3x) F(x^2) has 2 | tilde_E(0) and F(2/3) = 1.
    e_bad = X_SYM * (2 - 3 * X_SYM)
    fb = [0] * 32
    fb[0] = 1
    for m in range(1, 32):
        total = 0
        if (m - 1) % 2 == 0:
            total += 2 * fb[(m - 1) // 2]
        if m >= 2 and (m - 2) % 2 == 0:
            total -= 3 * fb[(m - 2) // 2]
        fb[m] = total
    val_num = sum(
        flint.arb(fb[m]) * ((flint.arb(2) / flint.arb(3)) ** m) for m in range(32)
    )
    chk.check(
        'necessity control: E_bad(2/3)=0 and F_bad(2/3) converges to 1',
        e_bad.subs(X_SYM, sp.Rational(2, 3)) == 0
        and max(abs(c) for c in fb) <= 32**3
        and bool(abs(val_num - flint.arb(1)) < flint.arb('1e-3')),
    )


def check_explicit_tm_pd_pf(chk: Checker) -> None:
    """Check Clause (c): exact TM/PD/PF lifted pairs, Wronskians, slopes, and Collatz replays."""
    m_check = 80
    tm = [(-1) ** (bin(m).count('1')) for m in range(m_check)]
    pd = [0] * m_check
    for m in range(m_check):
        pd[m] = 1 if m % 2 == 0 else -pd[m // 2]
    pf = [0] * m_check
    for m in range(m_check):
        pf[m] = (-1) ** (m // 2) if m % 2 == 0 else pf[m // 2]

    pd_ok = all(
        pd[m] == (-1) ** (((m + 1) & -(m + 1)).bit_length() - 1) for m in range(m_check)
    )
    pf_ok = all(
        pf[m]
        == (-1) ** ((((m + 1) >> (((m + 1) & -(m + 1)).bit_length() - 1)) - 1) // 2)
        for m in range(m_check)
    )
    chk.check('PD and PF closed-form bit formulas match recurrences', pd_ok and pf_ok)

    f_tm = sum(tm[m] * X_SYM**m for m in range(m_check))
    f_pd = sum(pd[m] * X_SYM**m for m in range(m_check))
    f_pf = sum(pf[m] * X_SYM**m for m in range(m_check))

    # TM symbolic check.
    tm_sym_ok = (
        sp.expand(
            (1 - 2 * U_SYM**2) * (1 + U_SYM**2)
            - (1 - U_SYM) * (1 - 2 * U_SYM**4) * (1 + U_SYM)
        )
        == -2 * U_SYM**6
    )
    for k in range(4):
        fk = sum(tm[m] * X_SYM**m for m in range(1 << k))
        pk = sp.expand(fk * (1 - 2 * X_SYM ** (2 << k)))
        ak = 1 + X_SYM ** (1 << k)
        rem = sp.Poly(sp.expand(pk - f_tm * ak), X_SYM)
        if (
            sp.Poly(pk, X_SYM).degree() != 3 * (1 << k) - 1
            or sum(abs(c) for c in sp.Poly(pk, X_SYM).all_coeffs()) != 3 * (1 << k)
            or any(rem.nth(m) != 0 for m in range(6 << k))
            or rem.nth(6 << k) != -2
        ):
            tm_sym_ok = False
    chk.check(
        'TM explicit Padé lifts, L^1 norms, vanishing orders, and Wronskian', tm_sym_ok
    )

    # PD symbolic check.
    sk_s, xm_s, qk_s = sp.symbols('sk xm Qk')
    pk_s = sk_s * xm_s * (1 - U_SYM) * (2 * U_SYM**4 + 2 * U_SYM**3 + 1) + qk_s * (
        1 + U_SYM
    )
    ak_s = 1 - U_SYM**2
    pk1_s = -sk_s * xm_s * U_SYM * (1 - U_SYM**2) * (
        2 * U_SYM**8 + 2 * U_SYM**6 + 1
    ) + ((1 + U_SYM) * qk_s + sk_s * xm_s) * (1 + U_SYM**2)
    ak1_s = 1 - U_SYM**4
    w_pd = sp.factor(sp.expand(pk_s * ak1_s - pk1_s * ak_s))
    pd_sym_ok = (
        qk_s not in w_pd.free_symbols
        and sp.cancel(w_pd / (sk_s * xm_s * (1 - U_SYM**2))) == -2 * U_SYM**11
    )
    for k in range(3):
        qk = sum(pd[m] * X_SYM**m for m in range((1 << k) - 1))
        qk_f = sp.expand(
            sum(
                ((-1) ** j)
                * X_SYM ** ((1 << j) - 1)
                * sp.quo(1 - X_SYM ** (1 << k), 1 - X_SYM ** (1 << (j + 1)), X_SYM)
                for j in range(k)
            )
        )
        uk = X_SYM ** (1 << k)
        pk = sp.expand(
            ((-1) ** k)
            * X_SYM ** ((1 << k) - 1)
            * (1 - uk)
            * (2 * uk**4 + 2 * uk**3 + 1)
            + qk * (1 + uk)
        )
        ak = 1 - uk**2
        rem = sp.Poly(sp.expand(pk - f_pd * ak), X_SYM)
        if (
            sp.expand(qk - qk_f) != 0
            or sp.Poly(pk, X_SYM).degree() != 6 * (1 << k) - 1
            or sum(abs(c) for c in sp.Poly(pk, X_SYM).all_coeffs()) > (2 << k) + 4
            or any(rem.nth(m) != 0 for m in range(12 * (1 << k) - 1))
            or rem.nth(12 * (1 << k) - 1) == 0
        ):
            pd_sym_ok = False
    chk.check(
        'PD explicit Padé lifts, L^1 norms, vanishing orders, and Wronskian', pd_sym_ok
    )

    # PF symbolic check.
    rk_s = sp.Symbol('Rk')
    pk_pf = xm_s * (1 - U_SYM**2) * (2 * U_SYM**3 + U_SYM + 1) + rk_s * (1 + U_SYM**2)
    ak_pf = 1 - U_SYM**4
    pk1_pf = xm_s * U_SYM * (1 - U_SYM**4) * (2 * U_SYM**6 + U_SYM**2 + 1) + (
        (1 + U_SYM**2) * rk_s + xm_s * (1 - U_SYM**2)
    ) * (1 + U_SYM**4)
    ak1_pf = 1 - U_SYM**8
    w_pf = sp.factor(sp.expand(pk_pf * ak1_pf - pk1_pf * ak_pf))
    pf_sym_ok = (
        rk_s not in w_pf.free_symbols
        and sp.cancel(w_pf / (xm_s * (1 - U_SYM**2) * (1 - U_SYM**4))) == -2 * U_SYM**9
    )
    for k in range(3):
        rk = sp.expand(
            sum(
                X_SYM ** ((1 << j) - 1)
                * sp.quo(
                    1 - X_SYM ** (1 << (k + 1)), 1 + X_SYM ** (1 << (j + 1)), X_SYM
                )
                for j in range(k)
            )
        )
        uk = X_SYM ** (1 << k)
        pk = sp.expand(
            X_SYM ** ((1 << k) - 1) * (1 - uk**2) * (2 * uk**3 + uk + 1)
            + rk * (1 + uk**2)
        )
        ak = 1 - uk**4
        rem = sp.Poly(sp.expand(pk - f_pf * ak), X_SYM)
        if (
            sum(abs(c) for c in sp.Poly(rk, X_SYM).all_coeffs())
            != (0 if k == 0 else (2 << k) - 2)
            or sp.Poly(pk, X_SYM).degree() != 6 * (1 << k) - 1
            or sum(abs(c) for c in sp.Poly(pk, X_SYM).all_coeffs()) > 4 * (1 << k) + 2
            or any(rem.nth(m) != 0 for m in range(10 * (1 << k) - 1))
            or rem.nth(10 * (1 << k) - 1) == 0
        ):
            pf_sym_ok = False
    chk.check(
        'PF explicit Padé lifts, L^1 norms, vanishing orders, and Wronskian', pf_sym_ok
    )

    # Certified rational slopes.
    s_tm_all = (6 - 3 * ALPHA_HI) / 24
    s_pf_all = (10 - 6 * ALPHA_HI) / 40
    slopes_ok = (
        Fraction(6 - 3, 24) == Fraction(1, 8)
        and s_tm_all > Fraction(5187, 100000)
        and Fraction(10 - 6, 40) == Fraction(1, 10)
        and s_pf_all > Fraction(1225, 100000)
        and (2 - Fraction(2, 3) * ALPHA_HI) / 8 > Fraction(11791, 100000)
        and (10 - Fraction(12, 3) * ALPHA_HI) / 40 > Fraction(9150, 100000)
        and (2 - Fraction(5, 7) * ALPHA_HI) / 8 > Fraction(10848, 100000)
        and (10 - Fraction(30, 7) * ALPHA_HI) / 40 > Fraction(8017, 100000)
        and (2 - Fraction(24, 37) * ALPHA_HI) / 8 > Fraction(12148, 100000)
    )
    chk.check(
        'all certified TM/PD/PF rational slopes (incl. L9960/L9400/L1206)', slopes_ok
    )

    # Collatz replay on pos/neg/rat starts and on L9960 / L1206 at M = 12.
    ln2 = flint.arb(2).log()
    alpha_arb = flint.arb(3).log() / ln2
    m_blocks = 24
    seqs = [
        (tm[:m_blocks], 3, 6, Fraction(m_blocks, 2)),
        (pd[:m_blocks], 6, 12, Fraction(m_blocks + 25, 6)),
        (pf[:m_blocks], 6, 10, Fraction(2 * m_blocks + 12, 5)),
    ]
    replay_ok = True
    for wa, wb in (('110', '10'), ('1110', '110'), ('100', '10')):
        u_w, v_w = wa + wb, wb + wa
        lam, ones, ju = word_affine(u_w)
        lam2, ones2, jv = word_affine(v_w)
        if lam != lam2 or ones != ones2 or ju == jv:
            replay_ok = False
        v_val = Fraction(1 << lam, 3**ones)
        n_bits = m_blocks * lam
        mod_val = 1 << n_bits
        for fseq, d_c, o_c, l1_bound in seqs:
            full_word = ''.join(u_w if fm == 1 else v_w for fm in fseq)
            s_exact = sum(
                (v_val**m) * Fraction(ju if fm == 1 else jv, 3**ones)
                for m, fm in enumerate(fseq)
            )
            z0_pos = (
                -s_exact.numerator * pow(s_exact.denominator, -1, mod_val)
            ) % mod_val or mod_val
            p_rat = ((z0_pos - 1) * 5) % mod_val or mod_val
            for x0 in (
                Fraction(z0_pos - 1, 1),
                Fraction(z0_pos - mod_val - 1, 1),
                Fraction(p_rat, 5),
            ):
                cur = x0
                out = []
                for _ in range(n_bits):
                    out.append('0' if cur.numerator % 2 == 0 else '1')
                    cur = step_t(cur)
                if ''.join(out) != full_word:
                    replay_ok = False
                p_num, s_den = x0.numerator, x0.denominator
                p_r = -(3**ones) * (
                    2 * (3**ones - (1 << lam)) * (p_num + s_den) + (ju + jv) * s_den
                )
                q_r = (ju - jv) * (3**ones - (1 << lam)) * s_den
                diff = q_r * sum(fseq[m] * (v_val**m) for m in range(m_blocks)) - p_r
                if diff.denominator % 2 != 1 or diff.numerator % mod_val != 0:
                    replay_ok = False
                slope = (o_c - d_c * flint.arb(1).max(alpha_arb * ones / lam)) / (
                    4 * o_c
                )
                l1_arb = flint.arb(l1_bound.numerator) / l1_bound.denominator
                lhs_bits = flint.arb(abs(p_r) + abs(q_r)).log() / ln2
                rhs_bits = slope * n_bits - l1_arb.log() / ln2
                if not bool(lhs_bits > rhs_bits):
                    replay_ok = False
    for u_c, v_c in (
        ('110', '101'),
        ('110' * 5 + '10' + '110' * 6 + '10', '110' * 6 + '10' + '110' * 5 + '10'),
    ):
        lam_c, o_c, ju_c = word_affine(u_c)
        lam_c2, o_c2, jv_c = word_affine(v_c)
        if lam_c != lam_c2 or o_c != o_c2 or ju_c == jv_c:
            replay_ok = False
        v_c_val = Fraction(1 << lam_c, 3**o_c)
        m_c = 12
        n_c = m_c * lam_c
        mod_c = 1 << n_c
        fseq_c = tm[:m_c]
        full_c = ''.join(u_c if fm == 1 else v_c for fm in fseq_c)
        s_c = sum(
            (v_c_val**m) * Fraction(ju_c if fm == 1 else jv_c, 3**o_c)
            for m, fm in enumerate(fseq_c)
        )
        z0_c = (-s_c.numerator * pow(s_c.denominator, -1, mod_c)) % mod_c or mod_c
        cur = Fraction(z0_c - 1, 1)
        out_c = []
        for _ in range(n_c):
            out_c.append('0' if cur.numerator % 2 == 0 else '1')
            cur = step_t(cur)
        p_r = -(3**o_c) * (2 * (3**o_c - (1 << lam_c)) * z0_c + (ju_c + jv_c))
        q_r = (ju_c - jv_c) * (3**o_c - (1 << lam_c))
        slope_c = (2 - Fraction(o_c, lam_c) * ALPHA_HI) / 8
        slope_c_arb = flint.arb(slope_c.numerator) / slope_c.denominator
        lhs_c = flint.arb(abs(p_r) + abs(q_r)).log() / ln2
        rhs_c = slope_c_arb * n_c - (flint.arb(m_c) / 2).log() / ln2
        if ''.join(out_c) != full_c or not bool(lhs_c > rhs_c):
            replay_ok = False
    chk.check(
        'exact Collatz replays on pos/neg/rat starts and L9960/L1206 at M=12', replay_ok
    )


def det_f2(mat: list[list[int]]) -> int:
    """Compute exact determinant over F_2 via Gaussian elimination."""
    n = len(mat)
    work = [row[:] for row in mat]
    for col in range(n):
        piv = next((r for r in range(col, n) if work[r][col]), None)
        if piv is None:
            return 0
        work[col], work[piv] = work[piv], work[col]
        for r in range(col + 1, n):
            if work[r][col]:
                for c in range(col, n):
                    work[r][c] ^= work[col][c]
    return 1


def check_hankel_and_barriers(chk: Checker, quick: bool) -> None:
    """Check Clause (d) F_2 Hankel nonvanishing and periodic / 5x+1 barrier controls."""
    n_int_max = 12 if quick else 20
    n_f2_max = 20 if quick else 32
    t_seq = [bin(m).count('1') % 2 for m in range(3 * n_f2_max)]
    f_seq = [1 - 2 * x_i for x_i in t_seq]
    u_seq = [t_seq[m + 1] ^ t_seq[m] for m in range(3 * n_f2_max - 1)]

    u_ok = all(
        u_seq[m] == ((1 + (((m + 1) & -(m + 1)).bit_length() - 1)) & 1)
        for m in range(2 * n_f2_max)
    ) and all(
        u_seq[2 * k] == 1 and u_seq[2 * k + 1] == (1 ^ u_seq[k])
        for k in range(n_f2_max)
    )
    chk.check(
        'Period-Doubling F_2 sequence u_m == (1 + v_2(m+1)) mod 2 and recurrences', u_ok
    )

    int_hankel_ok = True
    for n in range(1, n_int_max + 1):
        det_h = int(str(sp.Matrix(n, n, lambda i, j: f_seq[i + j]).det()))
        if det_h % (1 << (n - 1)) != 0 or ((det_h // (1 << (n - 1))) & 1) != 1:
            int_hankel_ok = False
    chk.check(
        f'exact integer det(H_n^TM)/2^(n-1) == 1 (mod 2) for n<= {n_int_max}',
        int_hankel_ok,
    )

    det_m: dict[int, int] = {}
    det_o: dict[int, int] = {}
    f2_ok = True
    for n in range(1, n_f2_max + 1):
        m_mat = [
            [1 if i == 0 else (t_seq[i + j] ^ t_seq[j]) for j in range(n)]
            for i in range(n)
        ]
        o_mat = [[u_seq[i + j] for j in range(n)] for i in range(n)]
        det_m[n] = det_f2(m_mat)
        det_o[n] = det_f2(o_mat)
        if det_m[n] != 1 or det_o[n] != 1:
            f2_ok = False
        if n >= 2:
            p_half, q_half = (n + 1) // 2, n // 2
            if det_m[n] != (det_m[p_half] & det_o[q_half]):
                f2_ok = False
            if n % 2 == 0:
                if det_o[n] != det_o[n // 2]:
                    f2_ok = False
            else:
                m_half = n // 2
                a_mat = [
                    [u_seq[b + c] if c < m_half else 1 for c in range(m_half + 1)]
                    for b in range(m_half + 1)
                ]
                if not (det_f2(a_mat) == det_m[m_half + 1] == det_o[n]):
                    f2_ok = False
    chk.check(f'F_2 block recurrences det(M_n)=det(O_n)=1 for n<= {n_f2_max}', f2_ok)

    # Periodic & 5x+1 barrier controls.
    delta_per = sp.expand(1 * (1 - U_SYM**2) - (1 + U_SYM) * (1 - U_SYM))
    delta_010 = sp.expand(1 * (1 + U_SYM**3) - (1 - U_SYM + U_SYM**2) * (1 + U_SYM))
    ln2 = flint.arb(2).log()
    alpha_3 = flint.arb(3).log() / ln2
    alpha_5 = flint.arb(5).log() / ln2
    chk.check(
        'barrier controls: periodic Delta=0, alpha_3 < 2 < alpha_5',
        delta_per == 0
        and delta_010 == 0
        and bool(alpha_3 < flint.arb(2))
        and bool(alpha_5 > flint.arb(2)),
    )


def main() -> int:
    """Run all L13605 verification checks."""
    args = evidence_parser(
        'L13605 rank-1 b-Mahler exclusions and F_2 Hankel proof'
    ).parse_args()
    chk = Checker()
    check_word_identities(chk, args.quick)
    check_general_mahler(chk)
    check_explicit_tm_pd_pf(chk)
    check_hankel_and_barriers(chk, args.quick)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
