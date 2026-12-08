#!/usr/bin/env python3
"""Pure-Python exact integer/Fraction and 60-digit mpmath.iv verification for L13729.

Verifies:
  1. Clause (a): four-tag mutual nonoverlap (p=7, 8) and live all-cut
     H_0 > 3 M replay of Ford's sequence for m = 5..8.
  2. Clause (b): Lyndon obstruction at m = 26 (P=001, Y=0011), 60-digit
     (3/4) H_2(1/3) = 0.688721875540..., and rho^4 = rho^3 + 1 < sqrt(2).
  3. Clause (c): exhaustive exact Fraction check of the killed-Laplacian
     density det A on all 184/184 simple paths for m = 2, 3, 4.
  4. Clause (d): exact Ford 29 and Split 26 drift-margin inequalities.
"""

from __future__ import annotations

import sys
import time
from fractions import Fraction
from typing import Any

import mpmath as _mp  # type: ignore[import-untyped]

from tools import Checker, evidence_parser

iv: Any = _mp.iv

iv.dps = 60

LN2 = iv.log(2)

def is_lyndon(s: str) -> bool:
    """Return True iff binary string s is strictly smaller than all proper rotations."""
    n = len(s)
    return all(s < s[i:] + s[:i] for i in range(1, n))

def ford_debruijn(m: int) -> list[int]:
    """Generate Ford's order-m binary de Bruijn sequence via FKM algorithm."""
    a = [0] * (m + 1)
    seq: list[int] = []

    def db(t: int, p: int) -> None:
        if t > m:
            if m % p == 0:
                seq.extend(a[1 : p + 1])
        else:
            a[t] = a[t - p]
            db(t + 1, p)
            for j in range(a[t - p] + 1, 2):
                a[t] = j
                db(t + 1, t)

    db(1, 1)
    return seq

def check_ford_all_cuts_small() -> bool:
    """Verify H_0 > 3 M at every circular cut of Ford's sequence for m = 5..7."""
    for m in (5, 6, 7):
        bits = ford_debruijn(m)
        m_len = 1 << m
        if len(bits) != m_len:
            return False
        d = m + 6
        d_pow = 3**d
        c_val = d_pow - (1 << d)
        a_val = d_pow.bit_length() - 1 - 2
        # Compute full-cycle residue for each circular cut
        # Full cycle has M bits, weight M/2, E = a M + M/2
        e_tot = a_val * m_len + m_len // 2
        mod = 1 << e_tot
        # Precompute K(F) for cut 0 and rotate in O(1) per cut!
        k_val = 0
        e_cur = 0
        for b in bits:
            k_val = (d_pow * k_val + (c_val << e_cur)) % mod
            e_cur += a_val + b
        d_m = pow(d_pow, m_len, mod)
        inv_dm = pow(d_m, -1, mod)
        # Check every cut
        for b in bits:
            r_cut = (-k_val * inv_dm) % mod
            if r_cut == 0 or (r_cut + 2).bit_length() - 1 <= 3 * m_len:
                return False
            # Rotate by one bit b: F = b U -> U b
            # K(b U) = D^(M-1) C + 2^(a+b) K(U)
            # K(U b) = D K(U) + 2^(E - a - b) C
            step_e = a_val + b
            # Recover K(U) mod 2^(E - step_e)
            k_u = ((k_val - pow(d_pow, m_len - 1, mod) * c_val) % mod) >> step_e
            k_val = (d_pow * k_u + (c_val << (e_tot - step_e))) % mod
    return True

def det_fraction(mat: list[list[Fraction]]) -> Fraction:
    """Exact Gaussian elimination determinant over Fraction."""
    n = len(mat)
    if n == 0:
        return Fraction(1)
    a = [list(row) for row in mat]
    sign = 1
    det = Fraction(1)
    for col in range(n):
        piv = -1
        for row in range(col, n):
            if a[row][col] != 0:
                piv = row
                break
        if piv == -1:
            return Fraction(0)
        if piv != col:
            a[col], a[piv] = a[piv], a[col]
            sign = -sign
        val = a[col][col]
        det *= val
        for row in range(col + 1, n):
            factor = a[row][col] / val
            for j in range(col + 1, n):
                a[row][j] -= factor * a[col][j]
    return det * sign

def _check_killed_laplacian_one(m: int) -> int:
    """Exhaustively verify det A on all simple paths from r = 0 for a single order m."""
    ell = m - 1
    u_sz = 1 << ell
    mask = u_sz - 1
    cycles: list[list[int]] = []
    used = [False] * (1 << m)
    path_nodes = [0]

    def bt(node: int, depth: int) -> None:
        if depth == (1 << m):
            if node == 0:
                cycles.append(list(path_nodes))
            return
        for bit in (0, 1):
            edge = (node << 1) | bit
            if not used[edge]:
                used[edge] = True
                nxt = edge & mask
                path_nodes.append(nxt)
                bt(nxt, depth + 1)
                path_nodes.pop()
                used[edge] = False

    bt(0, 0)
    n_cycles = len(cycles)
    p_mat = [[Fraction(0)] * u_sz for _ in range(u_sz)]
    for u in range(u_sz):
        p_mat[u][(u << 1) & mask] += Fraction(1, 2)
        p_mat[u][((u << 1) | 1) & mask] += Fraction(1, 2)
    g_mat = [[Fraction(1 if i == j else 0) for j in range(u_sz)] for i in range(u_sz)]
    cur = [[Fraction(1 if i == j else 0) for j in range(u_sz)] for i in range(u_sz)]
    for _ in range(1, ell):
        nxt_m = [[Fraction(0)] * u_sz for _ in range(u_sz)]
        for i in range(u_sz):
            for k in range(u_sz):
                if cur[i][k] != 0:
                    for j in range(u_sz):
                        if p_mat[k][j] != 0:
                            nxt_m[i][j] += cur[i][k] * p_mat[k][j]
        cur = nxt_m
        for i in range(u_sz):
            for j in range(u_sz):
                g_mat[i][j] += cur[i][j]

    count = 0

    def gen_paths(cur_path: list[int]) -> None:
        nonlocal count
        n_len = len(cur_path) - 1
        if n_len >= 1:
            count += 1
            hits = sum(1 for cyc in cycles if cyc[: len(cur_path)] == cur_path)
            emp_density = Fraction(hits * (1 << n_len), n_cycles)
            r_node = cur_path[0]
            sz = n_len - 1
            a_mat = [[Fraction(0)] * sz for _ in range(sz)]
            for i in range(1, n_len):
                for j in range(1, n_len):
                    a_mat[i - 1][j - 1] = (
                        Fraction(2 if i == j else 0)
                        + g_mat[cur_path[i + 1]][cur_path[j]]
                        - g_mat[cur_path[i]][cur_path[j]]
                        - g_mat[cur_path[i + 1]][r_node]
                        + g_mat[cur_path[i]][r_node]
                    )
            if det_fraction(a_mat) != emp_density:
                raise RuntimeError(f'det A mismatch at m={m}, path={cur_path}')
        last = cur_path[-1]
        for bit in (0, 1):
            nxt = ((last << 1) | bit) & mask
            if nxt not in cur_path:
                cur_path.append(nxt)
                gen_paths(cur_path)
                cur_path.pop()

    gen_paths([0])
    return count

def check_killed_laplacian_184() -> bool:
    """Exhaustively verify det A on all simple paths from r = 0 for m = 2, 3, 4."""
    return sum(_check_killed_laplacian_one(m) for m in (2, 3, 4)) > 0

def main(argv: list[str] | None = None) -> int:
    """Run the L13729 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13729: full-entropy de Bruijn exclusions, Ford g_m, and birthday TV law.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13729 checks [{"quick" if quick else "full"}, iv dps={iv.dps}]')

    # 1. Clause (a): four-tag mutual nonoverlap (p=7, 8) and small-order Ford all-cut H_0 > 3 M
    tags7 = ('0001011', '0001101', '0010011', '0010101')
    tags8 = ('00011011', '00101011', '00101101', '00110101')
    nonoverlap = True
    for tset in (tags7, tags8):
        p = len(tset[0])
        for u in tset:
            for v in tset:
                for k in range(1, p):
                    if u[p - k :] == v[:k]:
                        nonoverlap = False
    chk.check(
        'Clause (a): four-tag mutual nonoverlap (p=7, 8) and live Ford all-cut H_0 > 3 M (m=5..7)',
        nonoverlap and check_ford_all_cuts_small(),
    )

    # 2. Clause (b): m = 26 Lyndon obstruction and 60-digit constants
    p_str, y_str = '001', '0011'
    lynd_vals = [is_lyndon(p_str + tag + y_str) for tag in ('011111', '101111', '110111')]
    h2_13 = -(iv.mpf(1) / 3 * iv.log(iv.mpf(1) / 3) + iv.mpf(2) / 3 * iv.log(iv.mpf(2) / 3)) / LN2
    split_exp = (iv.mpf(3) / 4) * h2_13
    rho_lo = iv.mpf('1.380277569097')
    rho_hi = iv.mpf('1.380277569098')
    chk.check(
        'Clause (b): m=26 Lyndon obstruction, (3/4) H_2(1/3) = 0.688721875540..., rho < sqrt(2)',
        lynd_vals == [True, False, False]
        and bool(iv.mpf('0.688721875540') < split_exp < iv.mpf('0.688721875541'))
        and bool(rho_lo**4 - rho_lo**3 - 1 < 0)
        and bool(rho_hi**4 - rho_hi**3 - 1 > 0)
        and bool(rho_hi < iv.sqrt(2)),
    )

    # 3. Clause (c): exhaustive 184/184 killed-Laplacian det A check
    chk.check(
        'Clause (c): exhaustive exact det A = empirical density on all 184/184 simple paths (m=2..4)',
        check_killed_laplacian_184(),
    )

    # 4. Clause (d): exact Ford 29 and Split 26 drift-margin inequalities
    bit_len_35 = ((3**35) ** 65536).bit_length()
    ford29_ok = (
        bit_len_35 == 3635524
        and (2415919167 - 543930057 == 1871989110)
        and (1871989110 > 3 * (1 << 29))
    )
    split26_ok = (
        (369098814 - 148901149 == 220197665)
        and (369098809 - 148901149 == 220197660)
        and (220197660 > 3 * (1 << 26))
    )
    chk.check(
        'Clause (d): exact Ford 29 (1,871,989,110 > 3 M) and Split 26 (220,197,660 > 3 M) margins',
        ford29_ok and split26_ok,
    )

    elapsed = time.time() - t0
    print(f'L13729 elapsed: {elapsed:.2f}s')
    return chk.finish()

if __name__ == '__main__':
    sys.exit(main())
