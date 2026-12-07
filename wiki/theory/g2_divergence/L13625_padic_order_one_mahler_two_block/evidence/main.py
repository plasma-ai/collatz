#!/usr/bin/env python3
"""Exact integer and Fraction verification for L13625.

Verifies:
  1. Order-1 k-Mahler functional equations through degree 200 (100 in
     --quick) and Q(q^(k^t)) != 0 for Cantor missing-digit languages,
     even-base digit-sum parities (k = 2, 4, 6), Paperfolding,
     Period-Doubling, and Fredholm (k = 2, 3).
  2. Exact 2-adic balanced-pair collapse of Thue-Morse on L1206 modulo
     2^250 (2^120 in --quick) against direct backward block composition.
  3. Explicit auxiliary polynomial E(z) = sum_(j=0)^m A_j(z) f(z)^j and
     exact 2-adic valuation v_2(E(q^(k^h))) = v_2(c_r) + L r k^h on
     Thue-Morse and Cantor (3, {0, 2}).
"""

from __future__ import annotations

import math
import sys
import time
from fractions import Fraction

from tools import Checker, evidence_parser


def v2_int(n: int) -> int:
    """Return the 2-adic valuation of a nonzero integer."""
    if n == 0:
        raise ValueError('v2_int requires a nonzero integer')
    n = abs(n)
    return (n & -n).bit_length() - 1


def apply_word_affine(word: list[int]) -> tuple[int, int, int]:
    """Return (O, L, C) such that T^L(x) = (3^O x + C) / 2^L."""
    a, c, d = 1, 0, 1
    for bit in word:
        if bit == 1:
            a, c, d = 3 * a, 3 * c + d, 2 * d
        else:
            d *= 2
    odd_cnt = sum(word)
    length = len(word)
    if a != 3**odd_cnt or d != (1 << length):
        raise ValueError('Affine invariant mismatch')
    return odd_cnt, length, c


def frac_mod(fr: Fraction, mod: int) -> int:
    """Reduce a 2-adic rational fr modulo a power of two mod."""
    return (fr.numerator * pow(fr.denominator, -1, mod)) % mod


def poly_mul_trunc(a_poly: list[int], b_poly: list[int], lim: int) -> list[int]:
    """Return the truncated polynomial product a_poly * b_poly mod z^lim."""
    res = [0] * lim
    for i, ai in enumerate(a_poly):
        if ai == 0 or i >= lim:
            continue
        for j in range(min(len(b_poly), lim - i)):
            res[i + j] += ai * b_poly[j]
    return res


def check_mahler_eq(
    k: int,
    seq: list[int],
    p_poly: list[int],
    q_poly: list[int],
    t_poly: list[int],
) -> bool:
    """Check P(z) f(z) == Q(z) f(z^k) + T(z) mod z^len(seq) and Q(q^(k^t)) != 0."""
    n_deg = len(seq)
    f_zk = [0] * n_deg
    for n in range(n_deg):
        if n * k < n_deg:
            f_zk[n * k] = seq[n]
    lhs = poly_mul_trunc(p_poly, seq, n_deg)
    rhs = poly_mul_trunc(q_poly, f_zk, n_deg)
    for i, ti in enumerate(t_poly):
        if i < n_deg:
            rhs[i] += ti
    if lhs != rhs:
        return False
    for q_val in (Fraction(8, 9), Fraction(128, 243)):
        for t in range(5):
            qt = q_val ** (k**t)
            val = sum((q_poly[i] * (qt**i) for i in range(len(q_poly))), Fraction(0))
            if val == 0:
                return False
    return True


def cantor_seq(k: int, allowed: set[int], length: int) -> list[int]:
    """Return the indicator sequence of integers whose base-k digits lie in allowed."""
    out: list[int] = []
    for n in range(length):
        m = n
        ok = 1
        while m > 0:
            if (m % k) not in allowed:
                ok = 0
                break
            m //= k
        out.append(ok)
    return out


def check_auxiliary_e(
    seq_small: list[int], k_base: int, d_t: int, m_t: int
) -> tuple[bool, int]:
    """Build E(z) = sum A_j(z) f(z)^j and check exact 2-adic leading valuation at q = 8/9."""
    r_t = (m_t + 1) * (d_t + 1) - 1
    n_aux = len(seq_small)
    f_pows: list[list[int]] = [[1] + [0] * (n_aux - 1)]
    for _ in range(1, m_t + 1):
        prev = f_pows[-1]
        cur = [0] * n_aux
        for a in range(n_aux):
            if prev[a]:
                for b in range(n_aux - a):
                    cur[a + b] += prev[a] * seq_small[b]
        f_pows.append(cur)

    cols = r_t + 1
    mat = [[Fraction(0) for _ in range(cols)] for _ in range(r_t)]
    for row in range(r_t):
        col_idx = 0
        for j in range(m_t + 1):
            for d in range(d_t + 1):
                if row >= d:
                    mat[row][col_idx] = Fraction(f_pows[j][row - d])
                col_idx += 1

    pivots: list[tuple[int, int]] = []
    r_idx = 0
    for c_idx in range(cols):
        piv = None
        for rr in range(r_idx, r_t):
            if mat[rr][c_idx] != 0:
                piv = rr
                break
        if piv is None:
            continue
        mat[r_idx], mat[piv] = mat[piv], mat[r_idx]
        pv = mat[r_idx][c_idx]
        mat[r_idx] = [v / pv for v in mat[r_idx]]
        for rr in range(r_t):
            if rr != r_idx and mat[rr][c_idx] != 0:
                fac = mat[rr][c_idx]
                mat[rr] = [mat[rr][cc] - fac * mat[r_idx][cc] for cc in range(cols)]
        pivots.append((r_idx, c_idx))
        r_idx += 1

    piv_cols = {c for _, c in pivots}
    free_col = next(c for c in range(cols) if c not in piv_cols)
    sol = [Fraction(0)] * cols
    sol[free_col] = Fraction(1)
    for rr, pc in pivots:
        sol[pc] = -mat[rr][free_col]

    lcm_den = 1
    for v in sol:
        lcm_den = math.lcm(lcm_den, v.denominator)
    sol_int = [int(v * lcm_den) for v in sol]

    e_coeffs = [0] * n_aux
    col_idx = 0
    for j in range(m_t + 1):
        for d in range(d_t + 1):
            coeff = sol_int[col_idx]
            col_idx += 1
            for n in range(d, n_aux):
                e_coeffs[n] += coeff * f_pows[j][n - d]

    if any(e_coeffs[n] != 0 for n in range(r_t)):
        return False, -1
    r_lead = next((n for n in range(r_t, n_aux) if e_coeffs[n] != 0), -1)
    if r_lead < r_t:
        return False, -1
    c_r = e_coeffs[r_lead]
    vc = v2_int(c_r)
    for h in (2, 3):
        kh = k_base**h
        qh = Fraction(8, 9) ** kh
        if 3 * kh <= vc:
            return False, r_lead
        e_val = sum(
            (e_coeffs[n] * (qh**n) for n in range(r_lead, min(n_aux, r_lead + 6))),
            Fraction(0),
        )
        v_obs = v2_int(e_val.numerator) - v2_int(e_val.denominator)
        if v_obs != vc + 3 * r_lead * kh:
            return False, r_lead
    return True, r_lead


def main(argv: list[str] | None = None) -> int:
    """Run the L13625 verification suite and return the process exit code."""
    parser = evidence_parser(
        'Check L13625: 2-adic order-1 k-Mahler equations, L1206 collapse, and E(q^(k^h)).'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    n_deg = 100 if quick else 200
    mod_bits = 120 if quick else 250
    print(
        f'L13625 checks [{"quick" if quick else "full"}, deg={n_deg}, mod 2^{mod_bits}]'
    )

    cantor_ok = check_mahler_eq(
        3, cantor_seq(3, {0, 2}, n_deg), [1], [1, 0, 1], [0]
    ) and check_mahler_eq(10, cantor_seq(10, set(range(9)), n_deg), [1], [1] * 9, [0])

    parity_ok = True
    for k in (2, 4, 6):
        seq: list[int] = []
        for n in range(n_deg):
            m, s = n, 0
            while m > 0:
                s += m % k
                m //= k
            seq.append(s & 1)
        p_p = [1, 0, -1]
        q0 = [1 if (r % 2 == 0) else -1 for r in range(k)]
        q_p = [0] * (k + 2)
        for i, c in enumerate(q0):
            q_p[i] += c
            q_p[i + 2] -= c
        if not check_mahler_eq(k, seq, p_p, q_p, [0, 1]):
            parity_ok = False

    pf = [0] * n_deg
    for n in range(n_deg):
        m = n
        while m & 1:
            m >>= 1
        pf[n] = 1 if ((m >> 1) & 1) == 0 else 0
    pf_ok = (
        all(pf[4 * n] == 1 for n in range(n_deg) if 4 * n < n_deg)
        and all(pf[4 * n + 2] == 0 for n in range(n_deg) if 4 * n + 2 < n_deg)
        and all(pf[2 * n + 1] == pf[n] for n in range(n_deg) if 2 * n + 1 < n_deg)
        and check_mahler_eq(2, pf, [1, 0, 0, 0, -1], [0, 1, 0, 0, 0, -1], [1])
    )

    pd_seq = [(v2_int(n + 1) + 1) & 1 for n in range(n_deg)]
    pd_ok = (
        all(pd_seq[2 * n] == 1 for n in range(n_deg) if 2 * n < n_deg)
        and all(
            pd_seq[2 * n + 1] == 1 - pd_seq[n]
            for n in range(n_deg)
            if 2 * n + 1 < n_deg
        )
        and check_mahler_eq(2, pd_seq, [1, -1], [0, -1, 1], [1])
    )

    fred_ok = all(
        check_mahler_eq(
            k,
            [1 if n in {k**m for m in range(10)} else 0 for n in range(n_deg)],
            [1],
            [1],
            [0, 1],
        )
        for k in (2, 3)
    )
    chk.check(
        f'Order-1 k-Mahler equations through deg {n_deg} and Q(q^(k^t)) != 0 across all families',
        cantor_ok and parity_ok and pf_ok and pd_ok and fred_ok,
    )

    w0 = [1, 1, 0] * 5 + [1, 0]
    w1 = [1, 1, 0] * 6 + [1, 0]
    o0, l0, c0 = apply_word_affine(w0)
    o1, l1, c1 = apply_word_affine(w1)
    d0 = 3**o0 - (1 << l0)
    d1 = 3**o1 - (1 << l1)
    xstar0 = Fraction(-c0, d0)
    xstar1 = Fraction(-c1, d1)
    r0 = Fraction(1 << l0, 3**o0)
    r1 = Fraction(1 << l1, 3**o1)
    q_bal = r0 * r1

    mod = 1 << mod_bits
    m_blk = 2 * (mod_bits // min(l0, l1) + 6)
    tm = [bin(n).count('1') & 1 for n in range(m_blk)]
    bal_ok = q_bal == Fraction(1 << 37, 3**24) and all(
        tm[2 * m] + tm[2 * m + 1] == 1 for m in range(m_blk // 2)
    )
    x_back = 0
    for i in range(m_blk - 1, -1, -1):
        oi, li, ci = (o1, l1, c1) if tm[i] == 1 else (o0, l0, c0)
        x_back = ((x_back << li) - ci) * pow(3**oi, -1, mod) % mod
    f_bal_mod = 0
    for m in range(m_blk // 2):
        if 37 * m >= mod_bits:
            break
        if tm[2 * m]:
            term = ((1 << (37 * m)) * pow(3 ** (24 * m), -1, mod)) % mod
            f_bal_mod = (f_bal_mod + term) % mod
    s_mod = (frac_mod(r0 / (1 - q_bal), mod) + frac_mod(1 - r0, mod) * f_bal_mod) % mod
    pref = -(1 - r1) * (xstar0 - xstar1)
    x_coll = (frac_mod(xstar0, mod) + frac_mod(pref, mod) * s_mod) % mod
    chk.check(
        f'L1206 Thue-Morse balanced-pair collapse mod 2^{mod_bits}',
        bal_ok and x_back == x_coll,
    )

    ok_tm, r_tm = check_auxiliary_e([bin(n).count('1') & 1 for n in range(40)], 2, 2, 2)
    ok_cantor, r_cantor = check_auxiliary_e(cantor_seq(3, {0, 2}, 40), 3, 2, 2)
    chk.check(
        f'Auxiliary E(q^(k^h)) exact 2-adic leading valuation (TM r={r_tm}, Cantor r={r_cantor})',
        ok_tm and ok_cantor,
    )

    print(f'elapsed = {time.time() - t0:.2f}s')
    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
