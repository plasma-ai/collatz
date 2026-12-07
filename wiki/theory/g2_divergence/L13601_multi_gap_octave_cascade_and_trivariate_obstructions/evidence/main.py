"""Exact, symbolic, and 256-bit arb verification for L13601 (cascade and trivariate obstructions)."""

from __future__ import annotations

import math
import sys
from fractions import Fraction

import flint
import sympy as sp

from tools import Checker, evidence_parser


def main() -> int:
    """Run certified checks for L13601."""
    parser = evidence_parser(
        'Exact and arb checks for L13601 (cascade and trivariate obstructions)'
    )
    args = parser.parse_args()
    checker = Checker()

    flint.ctx.prec = 256
    ln2 = flint.arb(2).log()
    ln3 = flint.arb(3).log()
    alpha = ln3 / ln2
    delta = alpha - 1
    alpha_hi = Fraction(485, 306)
    delta_hi = Fraction(179, 306)

    # 1. Clauses (a)-(b) octave ratios, cycle constant, bad-octave constants
    cascade_ok = bool(flint.arb(120) / ln2 < 256)
    c_prod = flint.arb('2.25e-8') * (flint.arb(10) ** (flint.arb(1) / flint.arb(5)))
    cascade_ok = cascade_ok and bool(c_prod > flint.arb('3.56e-8'))
    for c_val in (5, 10, 25, 102, 404):
        lam = int(Fraction(2) + c_val * delta_hi) + 1
        if lam - 1 <= 1 + c_val * delta_hi or (lam - alpha_hi) * lam <= 1:
            cascade_ok = False
        if not bool(flint.arb(lam).log() / ln2 / 400 < flint.arb('4.5')):
            cascade_ok = False
    checker.check(
        'clauses (a)-(b) octave ratios, cycle constant, and bad-octave constants',
        cascade_ok,
    )

    # 2. Clause (c)(3) exact Kronecker-defect 15-dimensional nullspace with A_(0,0,0) = 0
    m_val, d_deg, j_deg, d_step, g1, g2 = 16, 9, 2, 100, 10, 10
    g12 = g1 + g2
    m_tot = m_val * d_step
    a1 = 1.72 * (g1 / m_tot)
    a2 = 1.72 * (g12 / m_tot)
    monoms: list[tuple[int, int, int]] = []
    for j1 in range(j_deg + 1):
        for j2 in range(j_deg + 1 - j1):
            i_lo = math.ceil((j1 * a1 + j2 * a2) * m_val)
            for i in range(i_lo, d_deg + 1):
                monoms.append((i, j1, j2))
    idx_p = {mon: idx for idx, mon in enumerate(monoms)}
    n_mon = len(monoms)
    idx_a = {mon: n_mon + idx for idx, mon in enumerate(monoms)}
    s0 = {3: -1}
    s1 = {3: 1, 14: 1}
    s2 = {14: 1}
    eq_map: dict[tuple[int, int, int], dict[int, int]] = {}

    def add_c(key: tuple[int, int, int], col: int, val: int) -> None:
        """Accumulate a linear equation coefficient when weight < M."""
        if key[0] * d_step + key[1] * g1 + key[2] * g12 >= m_tot:
            return
        row = eq_map.setdefault(key, {})
        row[col] = row.get(col, 0) + val

    for mon in monoms:
        add_c(mon, idx_p[mon], 1)
        i, j1, j2 = mon
        ca = idx_a[mon]
        for deg, coeff in s0.items():
            add_c((i + deg, j1, j2), ca, -coeff)
        for deg, coeff in s1.items():
            add_c((i + deg, j1 + 1, j2), ca, -coeff)
        for deg, coeff in s2.items():
            add_c((i + deg, j1, j2 + 1), ca, -coeff)
    eq_keys = sorted(eq_map.keys())
    mat = sp.zeros(len(eq_keys), 2 * n_mon)
    for r_idx, key in enumerate(eq_keys):
        for col, val in eq_map[key].items():
            mat[r_idx, col] = val
    ns = mat.nullspace()
    kron_ok = len(ns) == 15 and all(vec[idx_a[(0, 0, 0)]] == 0 for vec in ns)
    checker.check(
        'clause (c)(3) Kronecker-defect kernel dim = 15 with A_(0,0,0) = 0 identically',
        kron_ok,
    )

    # 3. Clause (c)(2) Sylvester resultant and L591(A.1) constants
    syl_const = math.factorial(8) * (5**8)
    res_ok = (
        syl_const < (1 << 34)
        and bool(flint.arb(12) > 16 * ln2)
        and bool(flint.arb(18) > 16 * ln3)
        and bool(flint.arb(17).sqrt().log() < flint.arb('1.5'))
    )
    h_lim = 60 if args.quick else 200
    for hr_val in range(1, h_lim):
        a3_r = math.ceil(1.5 + math.log(hr_val))
        if (
            a3_r <= 0.5 * math.log(17.0) + math.log(hr_val)
            or a3_r <= math.log(hr_val + 1)
            or a3_r > 2.0 * (1.0 + math.log2(hr_val))
        ):
            res_ok = False
    c_res_root = (
        flint.arb('1.4')
        * (flint.arb(30) ** 6)
        * (flint.arb(3) ** flint.arb('4.5'))
        * 256
        * (1 + flint.arb(16).log())
        * 12
        * 18
        * 2
        / ln2
    )
    c_res_all = 16 * c_res_root
    res_ok = (
        res_ok
        and bool(c_res_all < flint.arb(2) ** 64)
        and bool(
            (9 * (flint.arb(2) ** 64) + 10) / (flint.arb(2) ** 80)
            < flint.arb(1) / flint.arb(4000)
        )
    )
    checker.check(
        'clause (c)(2) Sylvester height < 2^34 and L591 resultant constant < 2^64',
        res_ok,
    )

    # 4. Clause (c)(4) periodic rational twin barrier O^K E^G
    barrier_ok = True
    ks = (12, 19) if args.quick else (12, 19, 41)
    for k_odd in ks:
        g_pos = math.ceil(float(delta) * k_odd)
        period = k_odd + g_pos
        den = (1 << period) - (3**k_odd)
        num = (1 << k_odd) * ((1 << g_pos) - 1)
        if den <= 0:
            barrier_ok = False
            continue
        z_rat = Fraction(num, den)
        for k_rep in (2, 5, 10):
            n_win = k_rep * period
            s_tot = sum(
                Fraction(
                    (1 << (g * period)) - (1 << (g * period - g_pos)), 3 ** (g * k_odd)
                )
                for g in range(1, k_rep + 1)
            )
            val = z_rat + s_tot
            if val != z_rat * Fraction(1 << (k_rep * period), 3 ** (k_rep * k_odd)):
                barrier_ok = False
            if val.numerator % (1 << (n_win + k_odd)) != 0:
                barrier_ok = False
    checker.check(
        'clause (c)(4) periodic rational twin O^K E^G exact telescoping barrier',
        barrier_ok,
    )

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
