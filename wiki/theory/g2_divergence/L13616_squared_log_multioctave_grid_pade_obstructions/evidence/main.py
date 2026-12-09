#!/usr/bin/env python3
"""Exact int, Fraction, and sympy verification for L13616.

Checks:

1. Clause (a): explicit singleton-gap word up to 2^18 for c_1 in {1/10, 1/1000}
   verifying length-1 gaps and rho([a, b)) >= (c_1/2) log2(L) across all
   tested windows [a, b) with b >= 2^12 and L = b - a >= b/2.
2. Clause (b): exact brute-force verification of
   |S_m(N, w)| = g (1 + 2 floor(w (N/g))) <= 2 w N + g across 6,560 (N, m, w)
   triples, plus an explicit non-alignable 5-subset witness at N = 251,
   M_max = 30, w = 1/12.
3. Clause (c): exact sympy rational nullspace verification of
   (3X - 2) K_(D-1)(M_0) subset K_0(D) with codimension <= 2 on real Collatz
   orbits n in {27, 31, 63, 97}, persistent q_0 = 2 multi-octave double
   resonance, and exact O^K E^G rational-twin telescoping congruence.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13616_squared_log_multioctave_grid_pade_obstructions/evidence/main.py
"""

from __future__ import annotations

import bisect
import math
import sys
from fractions import Fraction
from itertools import combinations
from typing import Any

import flint
import sympy as sp

from tools import Checker, evidence_parser

flint.ctx.prec = 256
LN2 = flint.arb(2).log()
DELTA_ARB = flint.arb(3).log() / LN2 - 1


def floor_arb(val: flint.arb) -> int:
    """Return certified floor of ball val, raising if val straddles an integer."""
    m = math.floor(float(val.mid()))
    while bool(val < m):
        m -= 1
    while bool(val >= m + 1):
        m += 1
    if not (bool(flint.arb(m) <= val) and bool(val < m + 1)):
        msg = f'ambiguous integer floor for {val}'
        raise ValueError(msg)
    return m


def shortcut_step(x: int) -> int:
    """Apply one step of the shortcut Collatz map T."""
    return x // 2 if x % 2 == 0 else (3 * x + 1) // 2


def check_singleton_gap_model(chk: Checker, quick: bool) -> None:
    """Verify clause (a) singleton-gap model and subwindow lower bounds."""
    j_max = 15 if quick else 18
    model_ok = True

    for c1 in (Fraction(1, 10), Fraction(1, 1000)):
        zero_positions: list[int] = []
        for j_shell in range(10, j_max):
            cnt = max(4, math.ceil(4 * c1 * (j_shell + 1)))
            shell_len = 1 << j_shell
            step = shell_len // (cnt + 1)
            if step < 2:
                model_ok = False
                break
            for r_idx in range(1, cnt + 1):
                pos = (1 << j_shell) + r_idx * step
                if not ((1 << j_shell) <= pos < (1 << (j_shell + 1))):
                    model_ok = False
                    break
                zero_positions.append(pos)
        if not all(
            zero_positions[i + 1] - zero_positions[i] >= 2
            for i in range(len(zero_positions) - 1)
        ):
            model_ok = False
            break
        for j_shell in range(12, j_max):
            for frac_b in (
                Fraction(1, 1),
                Fraction(5, 4),
                Fraction(3, 2),
                Fraction(7, 4),
            ):
                b_end = int((1 << j_shell) * frac_b)
                if b_end > (1 << j_max):
                    continue
                for frac_a in (Fraction(0, 1), Fraction(1, 4), Fraction(1, 2)):
                    a_start = int(b_end * frac_a)
                    win_len = b_end - a_start
                    if win_len < (1 << 12):
                        continue
                    cnt_ab = bisect.bisect_left(
                        zero_positions, b_end
                    ) - bisect.bisect_left(zero_positions, a_start)
                    c1_half = flint.arb(c1.numerator) / (2 * c1.denominator)
                    if not bool(
                        flint.arb(cnt_ab) >= c1_half * flint.arb(win_len).log() / LN2
                    ):
                        model_ok = False
                        break
        expected_e = sum(max(4, math.ceil(4 * c1 * (j + 1))) for j in range(10, j_max))
        if len(zero_positions) != expected_e:
            model_ok = False
            break

    chk.check(
        f'Clause (a) singleton-gap model up to 2^{j_max} (c1 = 1/10, 1/1000)', model_ok
    )
    chk.check(
        'Clause (a) all-good-octaves scale exponent sanity', Fraction(5, 4) * 134 < 200
    )


def check_dirichlet_grid_barrier(chk: Checker, quick: bool) -> None:
    """Verify clause (b) exact |S_m(N, w)| identity and non-alignable witness."""
    n_hi = 35 if quick else 60
    grid_ok = True
    triples_checked = 0

    for w_frac in (Fraction(1, 5), Fraction(1, 8), Fraction(1, 13), Fraction(1, 20)):
        for n_val in range(20, n_hi + 1):
            for m_mult in range(1, n_val + 1):
                g_val = math.gcd(m_mult, n_val)
                n0_val = n_val // g_val
                cnt = 0
                for o_pos in range(n_val):
                    rem = (m_mult * o_pos) % n_val
                    dist = min(rem, n_val - rem)
                    if dist * w_frac.denominator <= n_val * w_frac.numerator:
                        cnt += 1
                exact_formula = g_val * (
                    1 + 2 * ((w_frac.numerator * n0_val) // w_frac.denominator)
                )
                if cnt != exact_formula or cnt > Fraction(2 * w_frac * n_val + g_val):
                    grid_ok = False
                    break
                triples_checked += 1
            if not grid_ok:
                break
        if not grid_ok:
            break
    chk.check(
        f'Clause (b) exact |S_m(N, w)| on {triples_checked} (N, m, w) triples', grid_ok
    )

    # Concrete witness (N = 251, M_max = 30, w = 1/12, E = 5) with 0 aligning multipliers.
    n_wit, m_wit, w_wit, e_wit = 251, 30, Fraction(1, 12), 5
    theta_wit = 2 * w_wit + Fraction(m_wit, n_wit)
    chk.check(
        'Clause (b) M_max * theta^E < 1 at N=251, M=30, w=1/12, E=5',
        m_wit * (theta_wit**e_wit) < 1,
    )

    cand_pool = [17, 43, 89, 131, 197, 223, 31, 67, 113, 157, 211]
    witness: tuple[int, ...] | None = None
    for tup in combinations(sorted(cand_pool), e_wit):
        aligned = False
        for m_mult in range(1, m_wit + 1):
            if all(
                min((m_mult * o) % n_wit, n_wit - ((m_mult * o) % n_wit))
                * w_wit.denominator
                <= n_wit * w_wit.numerator
                for o in tup
            ):
                aligned = True
                break
        if not aligned:
            witness = tup
            break

    witness_ok = witness is not None and all(
        max(min((m_mult * o) % n_wit, n_wit - ((m_mult * o) % n_wit)) for o in witness)
        * w_wit.denominator
        > n_wit * w_wit.numerator
        for m_mult in range(1, m_wit + 1)
    )
    chk.check(
        'Clause (b) explicit non-alignable 5-subset witness for all m in [1, 30]',
        witness_ok,
    )


def check_pade_flooding_and_twins(chk: Checker, quick: bool) -> None:
    """Verify clause (c) d=1 (3X-2) kernel flooding, double resonance, and rational twins."""
    starts = (27, 31) if quick else (27, 31, 63, 97)
    pade_ok = True

    for n0 in starts:
        n_len = 26
        cur = n0
        e_cnt, o_cnt = 0, 0
        s_coeffs = [0] * (n_len + 1)
        for _ in range(n_len):
            if cur % 2 == 0:
                s_coeffs[o_cnt] += 1 << e_cnt
                e_cnt += 1
            else:
                o_cnt += 1
            cur = shortcut_step(cur)

        q_val = Fraction(2, 3)
        s_at_q = sum(Fraction(s_coeffs[k], 1) * (q_val**k) for k in range(o_cnt + 1))
        rhs = Fraction(1 << n_len, 3**o_cnt) * (cur + 1)
        if Fraction(n0 + 1, 1) + s_at_q != rhs:
            pade_ok = False
            break

        d_deg = 7
        m0_mod = 11

        def pade_nullspace(
            deg_d: int,
            coeffs: list[int] = s_coeffs,
            mod_len: int = m0_mod,
        ) -> list[Any]:
            n_vars = 2 * (deg_d + 1)
            rows: list[list[int]] = []
            for r_idx in range(mod_len):
                row = [0] * n_vars
                if r_idx <= deg_d:
                    row[r_idx] = 1
                for j_idx in range(min(r_idx, deg_d) + 1):
                    row[(deg_d + 1) + j_idx] -= coeffs[r_idx - j_idx]
                rows.append(row)
            return list(sp.Matrix(rows).nullspace())

        ns_prev = pade_nullspace(d_deg - 1)
        ns_cur = pade_nullspace(d_deg)
        dim_prev = len(ns_prev)
        dim_cur = len(ns_cur)
        if dim_prev < 2 * d_deg - m0_mod or dim_cur > dim_prev + 2:
            pade_ok = False
            break

        eval_vec: list[Any] = [sp.Rational(2, 3) ** j for j in range(d_deg + 1)] + [
            (n0 + 1) * (sp.Rational(2, 3) ** j) for j in range(d_deg + 1)
        ]
        flooded_vecs: list[Any] = []
        for vec in ns_prev:
            p_prev = list(vec[:d_deg])
            a_prev = list(vec[d_deg:])
            p_new: list[Any] = [sp.Integer(0)] * (d_deg + 1)
            a_new: list[Any] = [sp.Integer(0)] * (d_deg + 1)
            for j_idx in range(d_deg):
                p_new[j_idx] += -2 * p_prev[j_idx]
                p_new[j_idx + 1] += 3 * p_prev[j_idx]
                a_new[j_idx] += -2 * a_prev[j_idx]
                a_new[j_idx + 1] += 3 * a_prev[j_idx]
            full_v = sp.Matrix(p_new + a_new)
            for r_idx in range(m0_mod):
                val_r = (p_new[r_idx] if r_idx <= d_deg else 0) - sum(
                    s_coeffs[r_idx - j] * a_new[j] for j in range(min(r_idx, d_deg) + 1)
                )
                if val_r != 0:
                    pade_ok = False
                    break
            ann_val = sum(eval_vec[i] * full_v[i] for i in range(2 * (d_deg + 1)))
            if ann_val != 0:
                pade_ok = False
                break
            flooded_vecs.append(full_v)
        if not pade_ok:
            break

        m_flood = sp.Matrix.hstack(*flooded_vecs)
        ann_vals = [
            sum(eval_vec[i] * v[i] for i in range(2 * (d_deg + 1))) for v in ns_cur
        ]
        dim_k0 = dim_cur - (1 if any(x != 0 for x in ann_vals) else 0)
        if not (
            m_flood.rank() == dim_prev
            and dim_cur - m_flood.rank() <= 2
            and dim_k0 >= dim_prev >= dim_cur - 2
        ):
            pade_ok = False
            break
    chk.check(f'Clause (c)(1) exact (3X - 2) kernel flooding on n in {starts}', pade_ok)

    # Multi-octave persistent q_0 = 2 double resonance across 5 octaves.
    q_res = 200
    res_ok = True
    for oct_idx in range(1, 6):
        n_oct = 100000 * (4**oct_idx)
        for m_grid in (25, 50, 100):
            d_oct = n_oct // m_grid
            l1, l2 = m_grid // 5, (3 * m_grid) // 5
            o1 = d_oct * l1 + (d_oct // (2 * q_res))
            o2 = d_oct * l2 - (d_oct // (2 * q_res))
            g1 = floor_arb(DELTA_ARB * o1 / 2)
            g2 = floor_arb(DELTA_ARB * o2 / 2)
            x1 = 2 * flint.arb(g1) / (DELTA_ARB * d_oct)
            x2 = 2 * flint.arb(g1 + g2) / (DELTA_ARB * d_oct)
            err1 = abs(x1 - round(float(x1.mid())))
            err2 = abs(x2 - round(float(x2.mid())))
            bound1 = flint.arb(1) / q_res + flint.arb(2) / (DELTA_ARB * d_oct)
            bound2 = flint.arb(2) / q_res + flint.arb(4) / (DELTA_ARB * d_oct)
            if not (bool(err1 <= bound1) and bool(err2 <= bound2)):
                res_ok = False
                break
        if not res_ok:
            break
    chk.check('Clause (c)(2) multi-octave persistent q_0 = 2 double resonance', res_ok)

    # Local-height periodic rational twin O^K E^G check (k = 3 gaps, E' = 0).
    k_twin = 12
    g_twin = 1
    while (1 << (k_twin + g_twin)) <= 3**k_twin:
        g_twin += 1
    p_twin = k_twin + g_twin
    denom_twin = (1 << p_twin) - 3**k_twin
    z_rat = Fraction((1 << k_twin) * ((1 << g_twin) - 1), denom_twin)
    k_gaps = 3
    s_rat = sum(
        Fraction(1, 3 ** (g * k_twin))
        * ((1 << (g * p_twin)) - (1 << (g * p_twin - g_twin)))
        for g in range(1, k_gaps + 1)
    )
    res_rat = z_rat + s_rat
    chk.check(
        'Clause (c)(2) exact O^12 E^8 periodic rational-twin telescoping identity',
        denom_twin > 0
        and res_rat == z_rat * (Fraction(1 << p_twin, 3**k_twin) ** k_gaps)
        and res_rat.denominator % 2 == 1
        and res_rat.numerator % (1 << (k_gaps * p_twin + k_twin)) == 0,
    )


def main() -> int:
    """Run all L13616 checks and return process exit code."""
    parser = evidence_parser(
        'L13616 squared-log multi-octave/grid/Pade obstruction checks'
    )
    args = parser.parse_args()
    chk = Checker()

    check_singleton_gap_model(chk, quick=args.quick)
    check_dirichlet_grid_barrier(chk, quick=args.quick)
    check_pade_flooding_and_twins(chk, quick=args.quick)

    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
