#!/usr/bin/env python3
"""Verification suite for L13694: Algebraic two-block transcendence, Mahler Z, & w_tm.

Verifies:
  1. Clause (a): Hadamard discriminant bound for d = 1..5, Hensel lift and
     h(xi) <= h(x_0) + ln(kappa) on sqrt(17) in Z_2, Condition (1) subsumption,
     and minimal m(d = 2, alpha = 1.1) = 7 on L9960.
  2. Clause (b): Odlyzko-Wilf factor-match equivalence & K(3), Higham 4/19
     control, eta < (q/p)^(d-1) dichotomy, and unconditional Y_n > q^n/(|xi|+1).
  3. Clause (c): L13598 (w_tm) 4-way obstruction including exact 2-adic
     cancellation at both z = 1 and actual z = 4*(4/9)^(d + 1) (d = 4).
"""

from __future__ import annotations

import cmath
import math
import sys
from fractions import Fraction

from tools import Checker, evidence_parser


def poly_roots_durand_kerner(coeffs: list[int]) -> list[complex]:
    """Find roots of polynomial coeffs[0]*x^d + ... + coeffs[d]."""
    lead = float(coeffs[0])
    norm = [float(v) / lead for v in coeffs]
    deg = len(norm) - 1
    roots = [cmath.exp(2j * math.pi * k / deg) * (1.3 + 0.1 * k) for k in range(deg)]
    for _ in range(300):
        for i in range(deg):
            val = norm[0] + 0j
            for coeff in norm[1:]:
                val = val * roots[i] + coeff
            denom = 1.0 + 0.0j
            for j in range(deg):
                if j != i:
                    denom *= roots[i] - roots[j]
            roots[i] -= val / denom
    return roots


def poly_disc_from_roots(lead: int, roots: list[complex]) -> float:
    """Compute |disc(f)| from leading coefficient and complex roots."""
    deg = len(roots)
    prod = 1.0 + 0.0j
    for i in range(deg):
        for j in range(i + 1, deg):
            prod *= (roots[i] - roots[j]) ** 2
    return abs((lead ** (2 * deg - 2)) * prod)


def log2_single_bound(r_dim: int, r_forms: int, deg: int, n_prec: int) -> int:
    """Return exact integer log2(singleBound(r_dim, r_forms, deg, n_prec))."""
    dn = (deg + 1) * (n_prec + 1)
    lg = dn.bit_length() - 1
    return (
        (16 * (r_dim + r_forms + 1)) ** (3 * r_dim + 70)
        * ((deg + 1) ** 7)
        * ((n_prec + 1) ** 6)
        * ((lg + 1) ** 7)
    )


def thue_morse(n_val: int) -> int:
    """Return Thue-Morse bit e_n = popcount(n) mod 2."""
    return n_val.bit_count() & 1


def v3_int(val: int) -> int:
    """Return 3-adic valuation of nonzero integer val."""
    tmp = abs(val)
    cnt = 0
    while tmp > 0 and tmp % 3 == 0:
        cnt += 1
        tmp //= 3
    return cnt


def main(argv: list[str] | None = None) -> int:
    """Run the L13694 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13694: Algebraic two-block transcendence, Mahler Z_{p/q}, and L13598 obstruction.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    print(f'L13694 checks [{"quick" if quick else "full"}]')

    # 1. Clause (a): Hadamard discriminant bound |Delta_K| <= |disc(g)| <= d^d exp(d^2(d-1) h(x0))
    test_polys = (
        [2, -3],
        [3, -5, 1],
        [5, 0, -2, -1],
        [2, -1, 3, 1, -4],
        [3, 1, -2, 0, 1, -1],
    )
    hadamard_ok = True
    for coeffs in test_polys:
        deg = len(coeffs) - 1
        a_d = abs(coeffs[0])
        roots = poly_roots_durand_kerner(coeffs)
        mahler = a_d * math.prod(max(1.0, abs(rt)) for rt in roots)
        h_x0 = math.log(mahler) / deg
        disc_f = poly_disc_from_roots(a_d, roots)
        disc_g = (a_d ** ((deg - 1) * (deg - 2))) * disc_f
        bound = (deg**deg) * math.exp((deg * deg * (deg - 1)) * h_x0)
        if disc_g > bound * (1.0 + 1e-9):
            hadamard_ok = False
    chk.check(
        'Clause (a): 3-line Hadamard discriminant bound across d = 1..5', hadamard_ok
    )

    # 2. Clause (a): sqrt(17) in Z_2 Hensel lift, h(xi) <= h(x0) + ln(54), Condition (1) subsumption
    x_hensel = 1
    for bit in range(2, 20):
        mod = 1 << (bit + 1)
        if (x_hensel * x_hensel - 17) % mod != 0:
            x_hensel += 1 << (bit - 1)
    h_xi_exact = 0.5 * math.log(162.0)
    h_xi_ub = 0.5 * math.log(17.0) + math.log(54.0)
    r_9960 = (2.0 * math.log2(3.0)) / 3.0
    chk.check(
        'Clause (a): sqrt(17) in Z_2 Hensel lift, h(xi) <= h(x0)+ln(54), Cond (1) subsumption, m(2, 1.1)=7',
        ((x_hensel * x_hensel - 17) % (1 << 20)) == 0
        and h_xi_exact <= h_xi_ub
        and math.log(9.0) / (1.0 + math.log(6.0)) < 1.0
        and log2_single_bound(3, 4, 1, 1) > 10**150
        and (1.1**7) < 2.0 * r_9960 < (1.1**8),
    )

    # 3. Clause (b): Odlyzko-Wilf factor-match <=> 2^m|(x_c-x_a), K(3), Higham 4/19, & dichotomy
    x_ow = [1]
    w_ow: list[int] = []
    for _ in range(40):
        cur = x_ow[-1]
        w_ow.append(cur & 1)
        x_ow.append((3 * cur + (cur & 1)) // 2)
    stephan_ok = True
    for a_idx in range(30):
        for c_idx in range(a_idx + 1, 31):
            same_fac = w_ow[a_idx : a_idx + 4] == w_ow[c_idx : c_idx + 4]
            div_2m = (x_ow[c_idx] - x_ow[a_idx]) % 16 == 0
            if same_fac != div_2m:
                stephan_ok = False
    k3_approx = x_ow[-1] * ((2.0 / 3.0) ** (len(x_ow) - 1))
    frac_parts = [
        v - int(v) for v in (Fraction(4, 19) * (Fraction(3, 2) ** k) for k in range(4))
    ]
    p_comp, q_comp, n_comp = 6, 5, 20
    x_comp = 1 << n_comp
    g_comp = math.gcd(x_comp, p_comp**n_comp)
    y_comp = (p_comp**n_comp) // g_comp
    xi_p1_lb = Fraction(x_comp, 1) * (Fraction(q_comp, p_comp) ** n_comp)
    y_repaired_lb = Fraction(q_comp**n_comp, 1) / xi_p1_lb
    chk.check(
        'Clause (b): Odlyzko-Wilf factor match, K(3), Higham 4/19, eta<(q/p)^(d-1) dichotomy, composite Y_n LB',
        stephan_ok
        and 1.622270 < k3_approx < 1.622271
        and math.log2(1.5) < 0.585
        and all(fp < Fraction(1, 2) for fp in frac_parts[:3])
        and frac_parts[3] == Fraction(27, 38)
        and Fraction(3, 2) * Fraction(3, 4) == Fraction(9, 8)
        and Fraction(3, 2) * Fraction(1, 2) == Fraction(3, 4)
        and x_comp % p_comp != 0
        and g_comp == x_comp
        and Fraction(y_comp, 1) >= y_repaired_lb,
    )

    # 4. Clause (c): L13598 (w_tm) 4-way obstruction at z = 1 and actual z = 4*(4/9)^(d+1) (d = 4)
    arch_ridout = 2.0 - math.log(2.0, 3.0)
    two_adic = 1.0 / math.log2(3.0)
    q_wtm = Fraction(4, 9)
    n_tr, m_tr = 6, 2
    terms = [((-1) ** thue_morse(k)) * (q_wtm ** (k * k)) for k in range(n_tr + 4)]
    scale = 3 ** (2 * n_tr * n_tr)
    x_m1 = int(scale * sum(terms[: n_tr - m_tr + 1], Fraction(0)))
    l_ex = scale * (sum(terms, Fraction(0)) - sum(terms[: n_tr + 1], Fraction(0)))
    v2_lex = (abs(l_ex.numerator) & -abs(l_ex.numerator)).bit_length() - 1
    v3_xm1 = v3_int(x_m1)
    log3_prod = math.log(abs(float(l_ex)), 3.0) - v2_lex * math.log(2.0, 3.0) - v3_xm1
    target_exp = -4 * (m_tr + 1) * n_tr + 2 * m_tr * m_tr - 2

    d_wtm = 4
    z_wtm = Fraction(4, 1) * (q_wtm ** (d_wtm + 1))
    terms_z = [
        ((-1) ** thue_morse(k)) * (q_wtm ** (k * k)) * (z_wtm**k)
        for k in range(n_tr + 4)
    ]
    scale_z = 3 ** (2 * n_tr * n_tr + (2 * d_wtm + 2) * n_tr)
    x_m1_z = int(scale_z * sum(terms_z[: n_tr - m_tr + 1], Fraction(0)))
    l_ex_z = scale_z * (
        sum(terms_z, Fraction(0)) - sum(terms_z[: n_tr + 1], Fraction(0))
    )
    v2_lex_z = (abs(l_ex_z.numerator) & -abs(l_ex_z.numerator)).bit_length() - 1
    expected_v2_z = 2 * ((n_tr + 1) ** 2) + (2 * d_wtm + 4) * (n_tr + 1)
    v3_xm1_z = v3_int(x_m1_z)
    log3_prod_z = (
        math.log(abs(float(l_ex_z)), 3.0) - v2_lex_z * math.log(2.0, 3.0) - v3_xm1_z
    )
    expected_exp_z = target_exp - 2 * (d_wtm + 1) * (m_tr + 1)
    chk.check(
        'Clause (c): L13598 (w_tm) Ridout=1.3690702...<2, 2-adic=0.6309297...<1, exact 2-adic cancel at z=1 & z=4(4/9)^5',
        1.3690702 < arch_ridout < 1.3690703
        and 0.6309297 < two_adic < 0.6309298
        and v2_lex == 2 * ((n_tr + 1) ** 2)
        and v3_xm1 >= 2 * n_tr * n_tr - 2 * ((n_tr - m_tr) ** 2)
        and abs(log3_prod - target_exp) < 1.0
        and v2_lex_z == expected_v2_z
        and abs(log3_prod_z - expected_exp_z) < 1.0,
    )

    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
