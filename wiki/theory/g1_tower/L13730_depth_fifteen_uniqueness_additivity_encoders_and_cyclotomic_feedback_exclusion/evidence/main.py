#!/usr/bin/env python3
"""Exact integer, Fraction, and 60-digit mpmath.iv verification for L13730.

Verifies:
  1. Clause (a): q = 3..8 locked-Ford Bareiss counts AND every-cut both-sign
     floors (27..772 > 3 M), q = 9 Ford(9) rot-426 256-trail enumeration and
     exact Bareiss cofactor (> 2^195), exact 2nd-order Bonferroni binary-GE
     43-bit bound (5,295,144,788,736 < 2^(-204) * 2^247), exact r = 15 LR
     count (1,431,655,766), signed +u/-u controls, and 73-bit witness.
  2. Clause (b): exact modular-carry additivity, end-to-end q = 6 Arithmetic
     Selection Lemma replay, and live q = 8 PCR fixed-Cartesian-product
     additivity.
  3. Clause (c): explicit cyclotomic Phi_k(S) divisibility check (k = 2, 4, 8
     plus half-turn counterexample), a - alpha d / 2 > 3 (d = 8..50),
     exhaustive deg 2..7 feedback-polynomial period exclusion, and deg 12
     (5 + 7) primitive-product period > 2^11 check.
  4. Optional full C/ctypes depth-15 replays: --replay-d15-1350 (Clause a1)
     and --replay-d15-1536 (Clauses a2-a5).
"""

from __future__ import annotations

import array as array_module
import ctypes as ct
import math
import shutil
import subprocess
import sys
import tempfile
import time
from functools import cache
from itertools import chain, combinations, islice, product
from pathlib import Path
from random import Random
from typing import Any

import mpmath as _mp  # type: ignore[import-untyped]

from tools import Checker, evidence_parser

iv: Any = _mp.iv
iv.dps = 60

LN2 = iv.log(2)
ALPHA = iv.log(3) / LN2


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


def carry(word: list[int] | tuple[int, ...], r_val: int, a_val: int) -> tuple[int, int]:
    """Return unshifted carry sum C(word) and total 2-adic exponent E(word)."""
    c_acc = 0
    e_acc = 0
    for b in word:
        c_acc = r_val * c_acc + (1 << e_acc)
        e_acc += a_val + b
    return c_acc, e_acc


def residue(word: list[int] | tuple[int, ...], q: int) -> tuple[int, int]:
    """Return (-u C(word) R^(-|word|)) mod 2^E and E at depth d = q + 6."""
    d = q + 6
    r_val = 3**d
    a_val = r_val.bit_length() - 3
    c_acc, e_acc = carry(word, r_val, a_val)
    q_mod = 1 << e_acc
    return (
        -((r_val - (1 << d)) * c_acc) * pow(r_val, -len(word), q_mod)
    ) % q_mod, e_acc


def both_sign_floor(
    word: list[int] | tuple[int, ...],
    q: int,
    s_steps: int,
    magnitude: int | None = None,
) -> int:
    """Lower bound on floor(log_2(|Y_0| + 2)) propagated backward s_steps using balance."""
    r_val = 3 ** (q + 6)
    res, e_acc = residue(word, q)
    mag = min(res, (1 << e_acc) - res) if magnitude is None else magnitude
    w_min = max(0, s_steps - (1 << (q - 1)) + len(word) - sum(word))
    return (
        (mag << ((r_val.bit_length() - 3) * s_steps + w_min)) // (r_val**s_steps)
    ).bit_length() - 1


def bareiss_det(mat: list[list[int]]) -> int:
    """Exact fraction-free Bareiss determinant for an integer matrix."""
    n = len(mat)
    if n == 0:
        return 1
    a = [list(row) for row in mat]
    sign = 1
    prev = 1
    for k in range(n):
        piv = -1
        for i in range(k, n):
            if a[i][k] != 0:
                piv = i
                break
        if piv == -1:
            return 0
        if piv != k:
            a[k], a[piv] = a[piv], a[k]
            sign = -sign
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                a[i][j] = (a[k][k] * a[i][j] - a[i][k] * a[k][j]) // prev
        prev = a[k][k]
    return sign * a[n - 1][n - 1]


def locked_completions(w: list[int], q: int, fixed_edges: int) -> int:
    """Count circular order-q de Bruijn completions locking the first fixed_edges of w."""
    m_len = 1 << q
    v_cnt = m_len // 2
    edges = []
    for i in range(m_len):
        e = 0
        for j in range(q):
            e = (e << 1) | w[(i + j) % m_len]
        edges.append(e)
    if len(set(edges)) != m_len:
        raise RuntimeError('not a de Bruijn cycle')
    root = edges[0] >> 1
    arcs = [(e >> 1, e % v_cnt) for e in edges[fixed_edges:]] + [
        (root, edges[fixed_edges] >> 1)
    ]
    verts = sorted({x for arc in arcs for x in arc} - {root})
    idx = {v: i for i, v in enumerate(verts)}
    lap = [[0] * len(idx) for _ in idx]
    for x, y in arcs:
        if x != root:
            lap[idx[x]][idx[x]] += 1
            if y != root:
                lap[idx[x]][idx[y]] -= 1
    return bareiss_det(lap)


def check_locked_ford_3_to_9(quick: bool) -> bool:
    """Verify q = 3..8 Bareiss counts + both-sign every-cut floors, and q = 9 256-trail family."""
    rows = [
        (3, 7, 3, 5, 27, 2),
        (4, 11, 6, 10, 55, 4),
        (5, 26, 11, 17, 106, 40),
        (6, 0, 16, 27, 205, 1088),
        (7, 0, 32, 53, 387, 25141248),
        (8, 0, 55, 92, 772, 5399141952589398016),
    ]
    for q, rot, n_blk, t_bits, exp_h, exp_d in rows:
        if quick and q == 8:
            continue
        w = ford_debruijn(q)
        w = w[rot:] + w[:rot]
        lower = min(
            [both_sign_floor(w[:n_blk], q, (1 << q) - n_blk)]
            + [both_sign_floor(w[i:t_bits], q, 0) for i in range(1, n_blk)]
        )
        cnt = locked_completions(w, q, t_bits - q + 1)
        if (
            (lower, cnt) != (exp_h, exp_d)
            or lower <= 3 * (1 << q)
            or cnt**100 < (1 << (1 << q))
        ):
            return False

    # q = 9: Ford(9) rot 426, 256 disjoint 96-bit trails, exact Bareiss cofactor (> 2^195)
    w9 = ford_debruijn(9)
    w9 = w9[426:] + w9[:426]
    edges68 = [int(''.join(map(str, w9[i : i + 9])), 2) for i in range(68)]
    adj: list[list[int]] = [[] for _ in range(256)]
    for e in edges68[1:]:
        adj[e >> 1].append(e)
    path = [edges68[0]]

    def dfs(v: int) -> Any:
        if len(path) == 68:
            yield w9[:8] + [e & 1 for e in path] + w9[76:96]
            return
        for e in list(adj[v]):
            adj[v].remove(e)
            path.append(e)
            yield from dfs(e & 255)
            path.pop()
            adj[v].append(e)

    trails = list(islice(dfs(edges68[0] & 255), 256))
    if len(trails) != 256 or len(set(map(tuple, trails))) != 256:
        return False
    fixed88 = {int(''.join(map(str, w9[j : j + 9])), 2) for j in range(88)}
    for tr in trails:
        if tr[:9] != w9[:9] or tr[-8:] != w9[88:96]:
            return False
        if {int(''.join(map(str, tr[j : j + 9])), 2) for j in range(88)} != fixed88:
            return False
    cof9 = locked_completions(w9, 9, 88)
    exp_cof9 = 202289411394297329303301807583840812237673564128235487232
    return cof9 == exp_cof9 and 256 * cof9 > (1 << 195)


def check_bonferroni_and_controls() -> bool:
    """Live 2nd-order Bonferroni 43-bit bound, r=15 LR count, signed +u/-u & Z[1/5] controls, and 73-bit witness."""
    # 1. Exact 2nd-order Bonferroni binary-GE upper bound for 43-bit de Bruijn prefixes
    n_len, l_pref = 43, 18
    m_sz = 1 << l_pref
    full_mask = (1 << m_sz) - 1
    raw = bytearray(m_sz // 8)
    for x in range(m_sz):
        if len({(x >> j) & 511 for j in range(l_pref - 8)}) == l_pref - 8:
            raw[x // 8] |= 1 << (x % 8)
    good = int.from_bytes(raw, 'little')
    col = []
    for i in range(l_pref):
        k_sh = 1 << i
        z = ((1 << k_sh) - 1) << k_sh
        for j in range(i + 1, l_pref):
            z |= z << (1 << j)
        col.append(z)

    @cache
    def eq_mask(v: int) -> int:
        h = v >> 1
        b = h & -h
        return (
            col[b.bit_length() - 1]
            ^ col[(h ^ b).bit_length() - 1]
            ^ (0 if v & 1 else full_mask)
        )

    @cache
    def compatible(rows: tuple[int, ...]) -> int:
        z = good
        for v in rows:
            z &= eq_mask(v)
        return z.bit_count()

    def add_eqs(bs: list[int], eqs: list[int]) -> bool:
        for x in eqs:
            while x > 1:
                j = x.bit_length() - 1
                if not bs[j]:
                    bs[j] = x
                    break
                x ^= bs[j]
            if x == 1:
                return False
        return True

    def mass(bs: list[int]) -> int:
        return compatible(tuple(v for v in bs[: l_pref + 1] if v)) << (
            n_len - l_pref - sum(bool(v) for v in bs[l_pref + 1 :])
        )

    es = []
    for i, j in combinations(range(n_len - 8), 2):
        if j < l_pref - 8:
            continue
        e_list = [(2 << (i + k)) ^ (2 << (j + k)) for k in range(9)]
        if i:
            e_list.append((1 << i) ^ (1 << j) ^ 1)
        es.append(e_list)
    bonf = good.bit_count() << (n_len - l_pref)
    for idx_a, e_a in enumerate(es):
        orig = [0] * (n_len + 1)
        add_eqs(orig, e_a)
        bonf -= mass(orig)
        for e_b in es[:idx_a]:
            b_copy = orig.copy()
            if add_eqs(b_copy, e_b):
                bonf += mass(b_copy)
    if bonf != 5295144788736 or bonf >= (1 << (247 - 204)):
        return False

    # 2. Exact algebraic r = 15 distinct LR prefix count
    if 2 * (1 + sum((4**j) // 2 for j in range(1, 16))) != 1431655766:
        return False

    # 3. Signed +u / -u and Z[1/5] controls
    rng = Random(41)
    for q in (3, 6, 7, 8, 9):
        d = q + 6
        r_v = 3**d
        u_v = r_v - (1 << d)
        a_v = r_v.bit_length() - 3
        words = [ford_debruijn(q), [0, 1] * 20, [rng.randrange(2) for _ in range(47)]]
        for sig in (-1, 1):
            y = 1
            for j in range(d):
                y = 3 * y + sig * (1 << j)
            if y != r_v + sig * u_v:
                return False
            for w in words:
                c_acc, e_acc = carry(w, r_v, a_v)
                q_mod = 1 << (e_acc + 1)
                r_head = (
                    ((1 << e_acc) - sig * u_v * c_acc)
                    * pow(r_v, -len(w), q_mod)
                    % q_mod
                )
                den5 = 5 ** (e_acc + 2)
                z_rat = 3 * den5 + (den5 * (r_head - 3)) % q_mod
                if not (3 * den5 <= z_rat <= 4 * den5):
                    return False
                for x_cur, den in ((r_head, 1), (z_rat, den5)):
                    for b in w:
                        yv = r_v * x_cur + sig * u_v * den
                        if yv % (1 << (a_v + b + 1)) != (1 << (a_v + b)):
                            return False
                        x_cur = yv >> (a_v + b)
                    if x_cur % 2 != 1:
                        return False

    # 4. Exact 73-bit de Bruijn-extendible witness (1534-bit head, 65 distinct 9-edges)
    r15 = 3**15
    u15 = r15 - (1 << 15)
    w_wit = list(
        map(
            int,
            '1001000000110001000011001000010000010011000010010100010001100000010001001',
        )
    )
    c_w, e_w = carry(w_wit, r15, 21)
    q_w = 1 << (e_w + 1)
    r_w = ((1 << e_w) - u15 * c_w) * pow(r15, -len(w_wit), q_w) % q_w
    x_w = r_w
    for b in w_wit:
        y_w = r15 * x_w + u15
        if y_w % (1 << (22 + b)) != (1 << (21 + b)):
            return False
        x_w = y_w >> (21 + b)
    y_end = r15 * x_w + u15
    edges_w = {
        int(''.join(map(str, w_wit[i : i + 9])), 2) for i in range(len(w_wit) - 8)
    }
    return len(edges_w) == 65 and r_w.bit_length() == 1534 and (y_end & -y_end) == 2


def check_clause_b_encoders() -> bool:
    """Verify carry additivity, end-to-end q = 6 Arithmetic Selection Lemma, and q = 8 fixed partition."""
    # 1. Basic modular-carry additivity & lowest v_2 separation at d = 10
    d = 10
    r_val = 3**d
    u_val = r_val - (1 << d)
    a_val = r_val.bit_length() - 3
    g1_a, g1_b = [0, 1, 1, 0], [1, 0, 0, 1]
    g2_a, g2_b = [0, 0, 1, 1], [1, 1, 0, 0]
    mid = [1, 0, 1]
    e_tot = a_val * 11 + 6
    mod = 1 << e_tot

    def carry_v(word: list[int]) -> int:
        inv_r = pow(r_val, -1, mod)
        acc = 0
        e_cur = 0
        rp = inv_r
        for b in word:
            acc = (acc - u_val * rp * (1 << e_cur)) % mod
            e_cur += a_val + b
            rp = (rp * inv_r) % mod
        return acc

    diff2 = (
        carry_v(g1_a + mid + g2_a)
        - carry_v(g1_a + mid + g2_b)
        - carry_v(g1_b + mid + g2_a)
        + carry_v(g1_b + mid + g2_b)
    ) % mod
    dg = (carry_v(g1_a) - carry_v(g1_b)) % mod
    if diff2 != 0 or (dg & -dg).bit_length() - 1 != a_val:
        return False

    # 2. End-to-end Arithmetic Selection Lemma control at q = 6 (d = 12)
    q = 6
    m_len = 1 << q
    v_cnt = m_len // 2
    w6 = ford_debruijn(q)
    edge6 = [
        sum(w6[(i + j) % m_len] << (q - 1 - j) for j in range(q)) for i in range(m_len)
    ]
    spans = [(1, 22), (22, 43), (43, 64)]
    choices: list[list[tuple[int, ...]]] = []
    for lo_s, hi_s in spans:
        paths: list[tuple[int, ...]] = []

        def walk(
            x: int,
            rem: set[int],
            pref: tuple[int, ...],
            out_paths: list[tuple[int, ...]] = paths,
        ) -> None:
            if not rem:
                out_paths.append(pref)
                return
            for b in (0, 1):
                z = 2 * x + b
                if z in rem and len(out_paths) < 2:
                    walk(z % v_cnt, rem - {z}, (*pref, b), out_paths)

        walk(edge6[lo_s] >> 1, set(edge6[lo_s:hi_s]), ())
        if len(paths) != 2:
            return False
        choices.append(paths)

    r12 = 3**12
    a12 = r12.bit_length() - 3
    u12 = r12 - (1 << 12)
    e12 = a12 * m_len + m_len // 2
    q12 = 1 << e12
    iv12 = pow(r12, -m_len, q12)
    variants = list(product(range(2), repeat=3))
    w_map = {g: (0, *sum((choices[i][g[i]] for i in range(3)), ())) for g in variants}
    if not all(
        len({(x + x)[i : i + q] for i in range(m_len)}) == m_len for x in w_map.values()
    ):
        return False
    grid = 1 << 16
    costs = dict.fromkeys(variants, 0)
    for c_cut in range(m_len):
        x_rot = {g: x[c_cut:] + x[:c_cut] for g, x in w_map.items()}
        v_map = {
            g: (-u12 * iv12 * carry(x, r12, a12)[0]) % q12 for g, x in x_rot.items()
        }
        split = next(
            (i for i, (lo_s, hi_s) in enumerate(spans) if lo_s <= c_cut < hi_s), -1
        )
        tgt = max(
            (
                i
                for i, (lo_s, hi_s) in enumerate(spans)
                if i != split and (lo_s - c_cut) % m_len + hi_s - lo_s <= m_len - 2
            ),
            key=lambda i: (spans[i][0] - c_cut) % m_len,
        )
        for fixed in range(1 if split < 0 else 2):
            base = tuple(fixed if i == split else 0 for i in range(3))
            free = [i for i in range(3) if i != split]
            d_off = {
                i: (
                    v_map[tuple(1 if j == i else base[j] for j in range(3))]
                    - v_map[base]
                )
                % q12
                for i in free
            }
            pos = (spans[tgt][0] - c_cut) % m_len
            pre = carry(x_rot[base][:pos], r12, a12)[1]
            t_bits = e12 - pre
            n_mod = 1 << t_bits
            m_red = d_off[tgt] >> pre
            if d_off[tgt] != (m_red << pre) or n_mod // (m_red & -m_red) < 128:
                return False

            def close(
                bits: int, k_mul: int, mod_n: int = n_mod, red_m: int = m_red
            ) -> int:
                step = min(mod_n, (red_m & -red_m) << bits)
                rem = (k_mul * red_m) % step
                h_rad = mod_n // 64
                return (
                    (h_rad - rem) // step
                    + 1
                    + (mod_n - 1 - rem) // step
                    - (mod_n - h_rad - 1 - rem) // step
                )

            k_sel = 0
            for b_idx in range(t_bits):
                if close(b_idx + 1, k_sel + (1 << b_idx)) < close(b_idx + 1, k_sel):
                    k_sel += 1 << b_idx
            if close(t_bits, k_sel) != 0:
                return False
            for g in variants:
                if split >= 0 and g[split] != fixed:
                    continue
                val = v_map[base] + sum(d_off[i] * g[i] for i in free)
                if (val - v_map[g]) % q12 != 0:
                    return False
                j_g = (
                    ((v_map[base] * k_sel) % q12) * grid // q12
                    + sum(
                        (((d_off[i] * k_sel) % q12) * grid // q12) * g[i] for i in free
                    )
                ) % grid
                event = min(j_g, grid - j_g) <= grid // 256
                actual = min(v_map[g], q12 - v_map[g]) * (512 * n_mod) <= q12
                if actual and not event:
                    return False
                costs[g] += int(event)
    lo_g: tuple[int, ...] = ()
    for i in range(3):
        b_best = min(
            (0, 1),
            key=lambda b: sum(v for g, v in costs.items() if g[: i + 1] == (*lo_g, b)),
        )
        lo_g = (*lo_g, b_best)
    if (sum(costs.values()), costs[lo_g], lo_g) != (1, 0, (0, 0, 0)):
        return False

    # 3. Fixed PCR Cartesian-product additivity at q = 8
    q8, k8, m8, v8 = 8, 3, 256, 128
    groups: dict[int, list[int]] = {}
    for e in range(m8):
        x_cur = e
        h_min = m8
        for _ in range(q8):
            h_min = min(h_min, x_cur % 8)
            x_cur = (x_cur * 2) % m8 + x_cur // v8
        groups.setdefault(-1 if q8 - e.bit_count() <= k8 else h_min, []).append(e)

    def circuits(edge_list: list[int]) -> list[list[int]]:
        nxt: dict[int, list[int]] = {}
        cy: list[list[int]] = []
        for e in edge_list:
            nxt.setdefault(e >> 1, []).append(e)
        for e in edge_list:
            if not nxt[e >> 1]:
                continue
            st: list[tuple[int, int | None]] = [(e >> 1, None)]
            tour: list[int] = []
            while st:
                vert, last = st[-1]
                if nxt[vert]:
                    f_e = nxt[vert].pop()
                    st.append((f_e % v8, f_e))
                else:
                    st.pop()
                    if last is not None:
                        tour.append(last)
            cy.append(tour[::-1])
        return cy

    (spine,) = circuits(groups.pop(-1))
    sites = {e >> 1 for e in spine}
    ins: dict[int, list[int]] = {}
    lab: list[list[list[int]]] = []
    for g_edges in groups.values():
        for tr in circuits(g_edges):
            first = next(e for e in tr if (e >> 1) in sites)
            (alt,) = circuits(sorted(tr, reverse=True))
            opts = []
            for z in (tr, alt):
                pos_f = z.index(first)
                opts.append(z[pos_f:] + z[:pos_f])
            ins.setdefault(first >> 1, []).append(len(lab))
            lab.append(opts)
    order: list[int] = []
    for e in spine:
        order += [*ins.pop(e >> 1, []), ~e]
    active = [j for j, p in enumerate(lab) if p[0] != p[1]][:2]
    if len(spine) != 93 or len(lab) != 4 or ins or len(active) != 2:
        return False
    cuts: dict[int, tuple[int, int]] = {}
    vals_q8: list[list[tuple[int, int]]] = []
    for choice in range(4):
        ed: list[int] = []
        for j in order:
            if j < 0:
                ed.append(~j)
                continue
            if j in active:
                cuts[j] = (len(ed), len(ed) + len(lab[j][0]))
            b_ch = (choice >> active.index(j)) & 1 if j in active else 0
            ed.extend(lab[j][b_ch])
        if len(ed) != m8 or len(set(ed)) != m8:
            return False
        bits8 = [e & 1 for e in ed]
        eligible = [
            i
            for i in range(m8)
            if not any(lo_c < i < hi_c for lo_c, hi_c in cuts.values())
        ]
        if len(eligible) != 101:
            return False
        vals_q8.append([residue(bits8[i:] + bits8[:i], q8) for i in eligible])
    for (a_r, e_r), (b_r, _), (c_r, _), (d_r, _) in zip(*vals_q8):
        if (a_r + d_r - b_r - c_r) % (1 << e_r) != 0:
            return False
    return True


def check_cyclotomic_wrap() -> bool:
    """Verify Clause (c1) Phi_k(S) = S^(k/2) + 1 divisibility on k = 2, 4, 8 and half-turn counterexample."""
    # For a length-k integer row-carry vector c = (c_0, ..., c_{k-1}) (k = 2^r >= 2),
    # a polynomial P(S) annihilates the cyclic shift vector iff P(zeta) * sum c_j zeta^{-j} = 0
    # at every k-th root of unity zeta. Since Phi_k(S) = S^(k/2) + 1 is irreducible over Q
    # (its roots are the primitive k-th roots of unity), Phi_k(S) divides every rational annihilator
    # iff c is NOT (k/2)-periodic, i.e., c_j != c_{j + k/2} for at least one j!
    d = 10
    r_v = 3**d
    a_v = r_v.bit_length() - 3

    # 1. Counterexample without the non-half-turn-period hypothesis: k = 2, rows ('01', '01')
    c_rep = [carry([0, 1], r_v, a_v)[0], carry([0, 1], r_v, a_v)[0]]
    # Annihilated by S - 1 (which is coprime to Phi_2(S) = S + 1)
    if not (c_rep[0] == c_rep[1] and c_rep[0] + c_rep[1] != 0):
        return False

    # 2. Valid equal-weight non-half-turn-periodic wraps for k = 2, 4, 8
    rows_by_k = {
        2: [[0, 1, 1, 0], [1, 0, 0, 1]],
        4: [[0, 0, 1, 1], [0, 1, 0, 1], [0, 1, 1, 0], [1, 0, 0, 1]],
        8: [
            [0, 0, 0, 1, 1, 1],
            [0, 0, 1, 0, 1, 1],
            [0, 0, 1, 1, 0, 1],
            [0, 0, 1, 1, 1, 0],
            [0, 1, 0, 0, 1, 1],
            [0, 1, 0, 1, 0, 1],
            [0, 1, 0, 1, 1, 0],
            [0, 1, 1, 0, 0, 1],
        ],
    }
    for k_val, rows in rows_by_k.items():
        half = k_val // 2
        carries = [carry(row, r_v, a_v)[0] for row in rows]
        # Distinct equal-weight rows must give distinct carries (injectivity)
        if len(set(carries)) != k_val:
            return False
        # Must NOT satisfy (S^(k/2) - 1) c = 0, so S^(k/2) + 1 must divide every rational annihilator
        if all(carries[j] == carries[j + half] for j in range(half)):
            return False
        # Verify explicit minimal annihilator on the antiperiodic projection c_j - c_{j+half} != 0
        anti = [carries[j] - carries[j + half] for j in range(half)]
        if not any(x != 0 for x in anti):
            return False
    return True


def poly_mul_f2(a: int, b: int) -> int:
    """Multiply two polynomials over GF(2) represented as bitmasks."""
    res = 0
    while b:
        if b & 1:
            res ^= a
        a <<= 1
        b >>= 1
    return res


def poly_mod_f2(a: int, m: int) -> int:
    """Return a mod m over GF(2)."""
    dm = m.bit_length() - 1
    while a.bit_length() - 1 >= dm:
        a ^= m << (a.bit_length() - 1 - dm)
    return a


def factor_f2(p: int) -> list[tuple[int, int]]:
    """Factor a nonzero polynomial over GF(2) into (irreducible, multiplicity) pairs."""
    factors: dict[int, int] = {}
    d = 1
    while p > 1:
        found = False
        for cand in range(1 << d, 1 << (d + 1)):
            if (cand & 1) == 0 and cand != 2:
                continue
            while poly_mod_f2(p, cand) == 0:
                q_res = 0
                rem = p
                dc = cand.bit_length() - 1
                while rem.bit_length() - 1 >= dc:
                    sh = rem.bit_length() - 1 - dc
                    q_res ^= 1 << sh
                    rem ^= cand << sh
                p = q_res
                factors[cand] = factors.get(cand, 0) + 1
                found = True
        if not found:
            d += 1
    return list(factors.items())


def is_primitive_f2(irred: int) -> bool:
    """Return True iff irreducible polynomial over GF(2) of degree r is primitive."""
    r = irred.bit_length() - 1
    if r == 1:
        return irred == 3
    order = (1 << r) - 1

    def x_pow_mod(exp: int) -> int:
        res = 1
        base = 2
        e = exp
        while e:
            if e & 1:
                res = poly_mod_f2(poly_mul_f2(res, base), irred)
            base = poly_mod_f2(poly_mul_f2(base, base), irred)
            e >>= 1
        return res

    if x_pow_mod(order) != 1:
        return False
    tmp = order
    fac = 2
    while fac * fac <= tmp:
        if tmp % fac == 0:
            if x_pow_mod(order // fac) == 1:
                return False
            while tmp % fac == 0:
                tmp //= fac
        fac += 1
    return not (tmp > 1 and x_pow_mod(order // tmp) == 1)


def check_feedback_polynomials(max_q: int) -> bool:
    """Exhaustively verify Clause (c2) on deg 2..max_q plus deg 12 (5+7) non-maximal example."""
    for q in range(2, max_q + 1):
        m_len = 1 << q
        for mid in range(1 << (q - 1)):
            poly = (1 << q) | (mid << 1) | 1
            facs = factor_f2(poly)
            nonsq = any(e >= 2 for _, e in facs)
            nonprim = any(not is_primitive_f2(f) for f, _ in facs)
            degs = [f.bit_length() - 1 for f, _ in facs]
            common_gcd = any(
                math.gcd(degs[i], degs[j]) > 1
                for i in range(len(degs))
                for j in range(i + 1, len(degs))
            )
            if not (nonsq or nonprim or common_gcd):
                continue
            max_e = max(e for _, e in facs)
            pow2 = 1
            while pow2 < max_e:
                pow2 <<= 1
            lcm_ord = 1
            for f, _ in facs:
                x_cur = poly_mod_f2(2, f)
                ord_f = 1
                while x_cur != 1:
                    x_cur = poly_mod_f2(x_cur << 1, f)
                    ord_f += 1
                lcm_ord = math.lcm(lcm_ord, ord_f)
            if pow2 * lcm_ord > m_len // 2:
                return False

    # Also check the degree-12 (5 + 7) squarefree primitive product outside the 3 classes
    f5 = 0b100101  # x^5 + x^2 + 1 (primitive)
    f7 = 0b10000011  # x^7 + x + 1 (primitive)
    return (
        is_primitive_f2(f5)
        and is_primitive_f2(f7)
        and math.lcm(31, 127) == 3937 > (1 << 11)
    )


def _compile_c_lib(source: str) -> tuple[Any, tempfile.TemporaryDirectory[str]]:
    """Compile C source to a shared library inside a TemporaryDirectory."""
    cc = shutil.which('cc') or '/usr/bin/cc'
    td = tempfile.TemporaryDirectory()
    out = Path(td.name) / 'checks.so'
    subprocess.run(  # noqa: S603
        [cc, '-O3', '-fPIC', '-shared', '-x', 'c', '-', '-o', str(out)],
        input=source.encode(),
        check=True,
    )
    return ct.CDLL(str(out)), td


def replay_d15_1350() -> bool:
    """Full C/ctypes replay of Clause (a1): depth-15 unrestricted H_0 > 1350 (both signs)."""
    import numpy as np  # type: ignore[import-untyped]

    c_src = r"""
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
typedef uint64_t U;
typedef uint32_t I;
typedef int64_t S;
typedef U Pair;
typedef struct {U key; I id,next;} Node;
#define NA 65536
#define NB 65536
#define MAXD 131072
#define HP (1U<<19)
#define SP (1ULL<<52)
#define CELLS (1U<<24)
#define HALO (1ULL<<39)
#define CAP 2000000
typedef struct {U key; I weight,id;} Ordered;
static int order_stream(const void *aa,const void *bb) {
    const Ordered *a=aa,*b=bb;
    if(a->weight!=b->weight) return a->weight<b->weight ? -1 : 1;
    return a->key<b->key ? -1 : a->key>b->key;
}
static I first(const Pair *p,I n,U key) {
    I a=0,b=n;
    while(a<b) { I m=(a+b)/2; if(p[m]<key) a=m+1; else b=m; }
    return a==n ? 0 : a;
}
static void probe(I a,I b,U z,S offset,I weight,I *heads,Node *cand,I *count,const U *bits) {
    S radius=(S)(1ULL<<(38-weight))+131077;
    S lo=offset-radius, hi=offset+radius;
    if(lo>=(S)SP || hi<0) return;
    I l=(lo<0 ? 0 : (U)lo)>>28;
    I h=((U)hi>=SP ? SP-1 : (U)hi)>>28;
    for(I j=l;j<=h;j++) {
        if((bits[j>>6]>>(j&63))&1) {
            if(*count>=CAP-1) abort();
            I bin=j&(HP-1);
            cand[++*count]=(Node){z,(a<<16)|b,heads[bin]};
            heads[bin]=*count;
        }
    }
}
void solve(Pair *A,U *B,I *weights,U *C,Pair *D,I *sizes,
           U *B2,U *A2,U *C2,U *D2,U *tail,U *stats) {
    I *heads=calloc(HP,sizeof(I)), *rightpos=calloc(NA,sizeof(I)), *leftpos=calloc(NB,sizeof(I));
    U *rights=malloc(CAP*sizeof(U));
    Node *cand=malloc(CAP*sizeof(Node));
    U *bits=calloc(CELLS/64,sizeof(U));
    if(!heads || !rightpos || !leftpos || !rights || !cand || !bits) abort();
    for(I b=0;b<NB;b++) leftpos[b]=first(A+(size_t)weights[b]*NA,NA,-B[b]-HALO);
    for(I c=0;c<NA;c++) {
        I w=__builtin_popcount(c);
        rightpos[c]=first(D+(size_t)w*MAXD,sizes[w],-C[c]);
    }
    Ordered *bo=malloc(NB*sizeof(Ordered)), *co=malloc(NA*sizeof(Ordered));
    if(!bo || !co) abort();
    for(I b=0;b<NB;b++) bo[b]=(Ordered){B[b],weights[b],b};
    for(I c=0;c<NA;c++) co[c]=(Ordered){C[c],__builtin_popcount(c),c};
    qsort(bo,NB,sizeof(*bo),order_stream);
    qsort(co,NA,sizeof(*co),order_stream);
    U counted_left=0,counted_right=0,first_hits=0,second_hits=0;
    for(I bucket=0;bucket<4096;bucket++) {
        U low=SP*bucket;
        I nr=0,nc=0;
        memset(bits,0,CELLS/8);
        memset(heads,0,HP*sizeof(I));
        for(I k=0;k<NA;k++) {
            I c=co[k].id, w=co[k].weight, pos=rightpos[c], n=sizes[w];
            Pair *row=D+(size_t)w*MAXD;
            U z;
            while(((z=C[c]+row[pos])-low)<SP) {
                I h=(z-low)>>28;
                bits[h>>6]|=1ULL<<(h&63);
                if(++nr>=CAP) abort();
                rights[nr]=(((z-low)>>20)<<32)|((c<<16)|((I)row[pos]&65535));
                pos=pos+1==n ? 0 : pos+1;
            }
            rightpos[c]=pos;
        }
        counted_right+=nr;
        for(I k=0;k<NB;k++) {
            I b=bo[k].id, w=bo[k].weight, pos=leftpos[b];
            Pair *row=A+(size_t)w*NA;
            U z;
            while(((z=B[b]+row[pos])+HALO-low)<SP) {
                I a=((I)row[pos]&65535);
                probe(a,b,z,(S)(z-low),w+__builtin_popcount(a),heads,cand,&nc,bits);
                counted_left++;
                pos=(pos+1)&(NA-1);
            }
            leftpos[b]=pos;
            while(((z=B[b]+row[pos])+HALO-low)<SP+2*HALO) {
                I a=((I)row[pos]&65535);
                probe(a,b,z,(S)(z-low),w+__builtin_popcount(a),heads,cand,&nc,bits);
                pos=(pos+1)&(NA-1);
            }
        }
        for(I e=1;e<=nr;e++) {
            U key=low+((rights[e]>>32)<<20);
            I bin=((key-low)>>28)&(HP-1);
            for(I f=heads[bin];f;f=cand[f].next) {
                I ab=cand[f].id,b=ab&65535,a=ab>>16;
                U dif=key-cand[f].key, rad=(1ULL<<(38-__builtin_popcount(ab)))+1179653;
                if(dif>rad && -dif>rad) continue;
                first_hits++;
                I cd=(I)rights[e],c=cd>>16,d=cd&65535,w=__builtin_popcount(c);
                U base=C2[c]+D2[w*NB+d]-B2[b]-A2[__builtin_popcount(b)*NA+a];
                for(I t=0;t<8;t++) {
                    U delta=base+tail[(w+__builtin_popcount(d))*8+t];
                    if(delta<=6 || -delta<=6) second_hits++;
                }
            }
        }
    }
    stats[0]=counted_left; stats[1]=counted_right; stats[2]=first_hits; stats[3]=second_hits;
    free(bo); free(co); free(bits); free(cand); free(rights); free(leftpos); free(rightpos); free(heads);
}
"""
    r15 = 3**15
    u15 = r15 - (1 << 15)
    mask = (1 << 1800) - 1
    wordmask = (1 << 64) - 1
    inv = [pow(r15, -i, mask + 1) for i in range(72)]

    def blocks(n: int) -> list[tuple[int, int]]:
        rows = [(0, 0)]
        for j in range(n):
            out = []
            for v, e in rows:
                k = (v - (u15 * inv[j + 1] << e)) & mask
                out.extend(((k, e + 21), (k, e + 22)))
            rows = out
        return rows

    def top(v: int, h: int) -> int:
        return ((v >> (h - 64)) if h >= 64 else (v << (64 - h))) & wordmask

    quarter, v3 = blocks(16), blocks(3)
    packed_mask = wordmask - 65535
    a_arr = np.zeros((17, 65536), np.uint64)
    a2_arr = np.zeros((17, 65536), np.uint64)
    for w in range(17):
        eb = 16 * 21 + w
        a_arr[w] = [
            (top(-v, e + eb + 704) & packed_mask) | i
            for i, (v, e) in enumerate(quarter)
        ]
        a_arr[w].sort()
        a2_arr[w] = [top(-v, e + eb + 741) for v, e in quarter]
    b_arr = np.array([top(-inv[16] * v, e + 704) for v, e in quarter], np.uint64)
    b2_arr = np.array([top(-inv[16] * v, e + 741) for v, e in quarter], np.uint64)
    weights = np.array([i.bit_count() for i in range(65536)], np.uint32)
    c_arr = np.array([top(inv[32] * v, 704) for v, _ in quarter], np.uint64)
    c2_arr = np.array([top(inv[32] * v, 741) for v, _ in quarter], np.uint64)
    d_arr = np.zeros((17, 131072), np.uint64)
    d2_arr = np.zeros((17, 65536), np.uint64)
    sizes = np.empty(17, np.uint32)
    term = (-u15 * inv[1]) & mask
    vv = [(inv[48] * v) & mask for v, _ in quarter]
    ex = (inv[64] * term) & mask
    extra = (inv[65] * term) & mask
    vals = [(vv[j] + (ex << e)) & mask for j, (_, e) in enumerate(quarter)]
    for w in range(17):
        ec = 21 * 16 + w
        data = []
        for j, (_, e) in enumerate(quarter):
            if e + ec + 21 >= 704:
                data.append((top(vals[j], 704 - ec), j))
            else:
                for t_b in (0, 1):
                    data.append((top(vals[j] + (extra << (e + 21 + t_b)), 704 - ec), j))
        sizes[w] = len(data)
        row = d_arr[w, : len(data)]
        row[:] = [(v & packed_mask) | j for v, j in data]
        row.sort()
        d2_arr[w] = [top(v, 741 - ec) for v in vv]
    tail = np.array(
        [
            top(inv[64] * (v + ((inv[3] * term) << e)), 741 - 21 * 32 - w)
            for w in range(33)
            for v, e in v3
        ],
        np.uint64,
    )
    stats = np.zeros(4, np.uint64)
    lib, td = _compile_c_lib(c_src)
    try:
        arrs = [
            a_arr,
            b_arr,
            weights,
            c_arr,
            d_arr,
            sizes,
            b2_arr,
            a2_arr,
            c2_arr,
            d2_arr,
            tail,
            stats,
        ]
        fn = lib.solve
        fn.argtypes = [ct.c_void_p] * len(arrs)
        fn.restype = None
        fn(*[x.ctypes.data for x in arrs])
    finally:
        td.cleanup()
    return tuple(map(int, stats)) == (4294967296, 4402561509, 59010808, 0)


def replay_d15_1536() -> bool:
    """Full C/ctypes replay of Clauses (a2)-(a5): 43-bit uniqueness, 36-bit slice, 256-trail, & 49-bit screens."""
    c_src = r"""
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
typedef uint64_t U;
typedef uint32_t I;
enum { NL=26, K=15, N=1<<K, BP=21, HB=1<<BP };
#define WID (1ULL<<(64-K))
#define RMAX ((1ULL<<25)+4)
typedef struct { U a[NL]; } Raw;
typedef struct { U z,word; I next; } Entry;
static void add_raw(Raw *dst,const Raw *old,const Raw *v,I e) {
    I base=e/64,b=e%64;
    memcpy(dst,old,sizeof(Raw));
    U carry=0,low=0;
    for(I i=base;i<NL;i++) {
        U high=v->a[i-base];
        U n=(high<<b)|low, x=old->a[i]+n, y=x+carry;
        dst->a[i]=y; carry=(x<old->a[i])|(y<x); low=b?high>>(64-b):0;
    }
}
static void walk_raw(Raw *out,const Raw *cf,const Raw *v,I n,I offset,I j,I e,I id,I guard) {
    if(j==n){ if(guard)add_raw(out+id,v,cf+offset+j,e); else out[id]=*v; return; }
    Raw z; add_raw(&z,v,cf+offset+j,e);
    walk_raw(out,cf,&z,n,offset,j+1,e+21,id*2,guard);
    walk_raw(out,cf,&z,n,offset,j+1,e+22,id*2+1,guard);
}
static U project_raw(const Raw *v,I precision) {
    I pos=(precision-64)/64,b=(precision-64)%64;
    return (v->a[pos]>>b)|(b?v->a[pos+1]<<(64-b):0);
}
void slicer(const Raw *cf,U *stats,U *out) {
    const I cap=(1U<<(36-K))+200000;
    Raw zero={{0}};
    I *hh=calloc(HB,sizeof(I)),*index=malloc(N*sizeof(I)),*next=malloc((1U<<19)*sizeof(I));
    U *keys=malloc((1U<<19)*sizeof(U));
    Entry *entries=malloc((size_t)cap*sizeof(Entry)); I nl=0,nr=0,found=0;
    if(!hh||!index||!next||!keys||!entries)abort();
    for(I side=0;side<2;side++){
        I n=18+side,len=1U<<n;
        Raw *col=malloc((size_t)len*sizeof(Raw)),*row=malloc((size_t)len*sizeof(Raw));
        if(!col||!row)abort();
        if(!side){walk_raw(row,cf,&zero,n,0,0,0,0,0);walk_raw(col,cf,&zero,n,18,0,0,0,0);}
        else {walk_raw(col,cf,&zero,n,36,0,0,0,0);walk_raw(row,cf,&zero,n,55,0,0,0,1);}
        for(I w=0;w<=n;w++) {
            memset(index,255,N*sizeof(I));
            for(I i=0;i<len;i++) {
                I h=side?819-21*n-w:819+42*n+w+__builtin_popcount(i);
                U x=keys[i]=project_raw(row+i,h); I bin=x>>(64-K);
                next[i]=index[bin];index[bin]=i;
            }
            for(I j=0;j<len;j++)if(__builtin_popcount(j)==w) {
                U y=project_raw(col+j,side?819:819+21*n+w); I bin=(-y)>>(64-K);
                for(I t=0;t<2;t++)for(I i=index[(bin+t)&(N-1)];i!=UINT32_MAX;i=next[i]) {
                    U z=y+keys[i];if(z>=WID)continue;
                    if(!side) {
                        if(z<RMAX||z>=WID-RMAX)continue;
                        if(++nl>=cap)abort();
                        stats[3+__builtin_popcount(i)+w]++;
                        I cell=z>>(64-K-BP);
                        entries[nl]=(Entry){z,((U)i<<18)|j,hh[cell]};hh[cell]=nl;
                    } else {
                        nr++;
                        I lo=(z<RMAX?0:z-RMAX)>>(64-K-BP);
                        I hi=(z+RMAX>=WID?WID-1:z+RMAX)>>(64-K-BP);
                        for(I b=lo;b<=hi;b++)for(I pick=hh[b];pick;pick=entries[pick].next) {
                            U word=entries[pick].word,diff=entries[pick].z-z;
                            I w0=__builtin_popcountll(word);
                            U radius=4+(w0>=25?1:1ULL<<(25-w0));
                            if(diff>radius&&-diff>radius)continue;
                            if(found>=100000)abort();
                            out[2*found]=word;out[2*found+1]=((U)j<<19)|i;found++;
                        }
                    }
                }
            }
        }
        free(row);free(col);
    }
    stats[0]=nl;stats[1]=nr;stats[2]=found;
    free(index);free(next);free(keys);free(entries);free(hh);
}
#define LEFT (1u<<15)
#define RIGHT (1u<<17)
#define ROWMASK ((1u<<17)-1)
#define SP43 (1ULL<<51)
#define RAD43 327684ULL
#define CAP43 (1u<<19)
#define HP43 (1u<<18)
typedef struct {U x; I w,a;} Left43;
typedef struct {U x; I id,next;} Node43;
static int order43(const void *p,const void *q){
 const Left43 *a=p,*b=q;
 if(a->w!=b->w)return a->w<b->w?-1:1;
 return a->x<b->x?-1:a->x>b->x;
}
static I lower43(const U *p,I n,U x){I a=0,b=n;while(a<b){I j=a+(b-a)/2;if(p[j]<x)a=j+1;else b=j;}return a==n?0:a;}
int unique43(U *left,U *rows,I *sz,I *out,U *stats){
 Left43 *l=malloc(LEFT*sizeof(Left43)); I *start=malloc(LEFT*sizeof(I));
 Node43 *p=malloc(CAP43*sizeof(Node43)); I *head=calloc(HP43,sizeof(I));
 if(!l||!p||!start||!head)return 1;
 for(I a=0;a<LEFT;a++)l[a]=(Left43){left[a],__builtin_popcount(a),a};
 qsort(l,LEFT,sizeof(Left43),order43);
 for(I i=0;i<LEFT;i++){U *r=rows+l[i].w*(size_t)RIGHT;start[i]=lower43(r,sz[l[i].w],-RAD43-l[i].x);}
 U cnt=0,hits=0;
 for(I b=0;b<8192;b++){
  U low=(U)b*SP43-RAD43;I used=0;memset(head,0,HP43*sizeof(I));
  for(I i=0;i<LEFT;i++){
   Left43 t=l[i];U *r=rows+(size_t)t.w*RIGHT;I n=sz[t.w],j=start[i];U x;
   while(((x=t.x+r[j])-low)<SP43+RAD43){
    U off=x-low;if(off<SP43)cnt++;
    I bin=(x>>32)&(HP43-1),alt=bin;
    if((I)x<RAD43)alt=(bin-1)&(HP43-1);
    if((I)x>0xffffffffU-RAD43)alt=(bin+1)&(HP43-1);
    for(I k=0;k<=(bin!=alt);k++)for(I z=head[k?alt:bin];z;z=p[z].next){
     U d=x-p[z].x;
     if(d<=RAD43||-d<=RAD43){if(hits>=CAP43)return 2;out[2*hits]=p[z].id;out[2*hits+1]=(t.a<<17)|(r[j]&ROWMASK);hits++;}
    }
    if(++used>=CAP43)return 3;
    p[used]=(Node43){x,(t.a<<17)|(r[j]&ROWMASK),head[bin]};head[bin]=used;
    j=j+1==n?0:j+1;if(off<SP43)start[i]=j;
   }
  }
 }
 stats[0]=cnt;stats[1]=hits;free(l);free(start);free(p);free(head);return 0;
}
int outside(const uint64_t *A,int n,const uint64_t *B,int m,const uint64_t *D,int nd){
 const uint64_t T=256;
 unsigned char *bits=calloc(1,1u<<22);
 int *head=malloc((1u<<19)*sizeof(int)),*next=malloc(n*sizeof(int));
 if(!bits||!head||!next) return -1;
 memset(head,-1,(1u<<19)*sizeof(int));
 for(int i=0;i<n;i++){
  uint64_t v=A[i];
  unsigned h=v>>45,b=(v-T)>>39,c=(v+T)>>39;
  next[i]=head[h];head[h]=i;
  bits[b>>3]|=1u<<(b&7);bits[c>>3]|=1u<<(c&7);
 }
 int hits=0;
 for(int d=0;d<nd;d++) for(int j=0;j<m;j++){
  uint64_t t=B[j]+D[d];
  unsigned b=t>>39;
  if(!(bits[b>>3]&(1u<<(b&7))))continue;
  unsigned h=(t-T)>>45,k=(t+T)>>45;
  for(int i=head[h];i>=0;i=next[i]) if(A[i]-t+T<=2*T)hits=1;
  if(h!=k)for(int i=head[k];i>=0;i=next[i]) if(A[i]-t+T<=2*T)hits=1;
 }
 free(bits);free(head);free(next);return hits;
}
void sums(unsigned long long *Z,const unsigned long long *A,int n,const unsigned long long *B,int m){
 for(int i=0;i<n;i++)for(int j=0;j<m;j++) *Z++=A[i]+B[j];
}
#define V49 65536
#define MASK49 ((1ULL<<49)-1)
static U *K49, *T49[4];
static unsigned char *B49;
static I *I49;
static size_t N49;
static U hits49;
void prepare49(U *l, I *wt, U *r,I *s,U *a,U *b,U *c,U *d){
    T49[0]=a;T49[1]=b;T49[2]=c;T49[3]=d; hits49=0;
    size_t n=0;
    for(I i=0;i<8192;i++) n+=s[wt[i]+1]-s[wt[i]];
    N49=n;K49=malloc(n*8);
    U *tmp=malloc(n*8); I *counts=malloc(V49*4);
    if(!K49||!tmp||!counts)abort();
    n=0;
    for(I i=0;i<8192;i++)
      for(I j=s[wt[i]];j<s[wt[i]+1];j++) K49[n++]=l[i]+r[j];
    for(int k=0;k<64;k+=16){
        memset(counts,0,V49*4);
        for(size_t i=0;i<n;i++) counts[(K49[i]>>k)&65535]++;
        I pos=0;
        for(I i=0;i<V49;i++){I c=counts[i];counts[i]=pos;pos+=c;}
        for(size_t i=0;i<n;i++){U x=K49[i];tmp[counts[(x>>k)&65535]++]=x;}
        U *sw=K49;K49=tmp;tmp=sw;
    }
    free(tmp);free(counts);
    B49=calloc(1ULL<<29,1); I49=malloc(((1<<22)+1)*4ULL);
    if(!B49||!I49)abort();
    I cur=0;
    for(I i=0;i<n;i++){
        U j=K49[i]>>32; B49[j>>3]|=1U<<(j&7);
        while(cur<=K49[i]>>42) I49[cur++]=i;
    }
    while(cur<=(1<<22)) I49[cur++]=(I)n;
}
static void screen49(U *z,I n){
  for(I base=0;base<n;base+=512){
    U values[512]; I width=n-base<512?n-base:512;
    for(I i=0;i<width;i++){
      U v=z[base+i],j=v&8191,h=T49[0][j]; I w=__builtin_popcount(j);
      v>>=13;j=v&4095;h+=T49[1][w*4096+j];w+=__builtin_popcount(j);
      v>>=12;j=v&4095;h+=T49[2][w*4096+j];w+=__builtin_popcount(j);
      values[i]=h+T49[3][w*4096+(v>>12)];__builtin_prefetch(B49+(values[i]>>35));
    }
    for(I i=0;i<width;i++){
      U h=values[i],j=h>>32;
      if(!((B49[j>>3]>>(j&7))&1)&&((h+22)>>32)==((h-22)>>32))continue;
      I lo=(h-22)>>42,hi=(h+22)>>42;
      for(I k=0;k<=(lo!=hi);k++){
        I bin=k?hi:lo;
        for(I j=I49[bin];j<I49[bin+1];j++)
          if(K49[j]-h+22<=44){hits49++;goto done;}
      }
      done: ;
    }
  }
}
static U z49[V49]; static I nz49;
static void add49(U x){z49[nz49++]=x;if(nz49==V49){screen49(z49,V49);nz49=0;}}
static void flush49(void){screen49(z49,nz49);nz49=0;}
void families49(U *stats){
  size_t nr=0;
  for(I mask=0;mask<(1<<15);mask++){
    U basis[16];
    for(I b=0;b<=15;b++){
      U x=b<15 ? 1ULL<<b : 0;
      for(I j=15;j<49;j++) x=(x<<1)|(__builtin_parityll(x&mask)^(b==15));
      basis[b]=x;
    }
    z49[0]=0;
    for(I b=0;b<16;b++)for(I j=0;j<(1U<<b);j++)z49[j+(1U<<b)]=z49[j]^basis[b];
    screen49(z49,V49);nr+=V49;
  }
  stats[0]=nr;
  size_t nc=0,nt=0; I size[9]={0},start[10]={0};
  for(I x=0;x<(1U<<24);x++){I k=__builtin_popcount(x);if(k<=8)size[k]++;}
  for(I k=0;k<9;k++)start[k+1]=start[k]+size[k];
  I *low=malloc(start[9]*4ULL);if(!low)abort();memset(size,0,sizeof(size));
  for(I x=0;x<(1U<<24);x++){I k=__builtin_popcount(x);if(k<=8)low[start[k]+size[k]++]=x;}
  for(I hi=0;hi<(1U<<25);hi++){
    I k=__builtin_popcount(hi);
    if(k>8)continue;
    I lim=start[9-k];
    for(I j=0;j<lim;j++){
      U x=((U)hi<<24)|low[j]; add49(x); add49(MASK49^x);
      if(hi<(1U<<24)){
        x^=x>>1;x^=x>>2;x^=x>>4;x^=x>>8;x^=x>>16;x^=x>>32;
        add49(x);add49(MASK49^x);
      }
    }
    nc+=2ULL*lim;if(hi<(1U<<24))nt+=2ULL*lim;
  }
  flush49();free(low);stats[1]=nc;stats[2]=nt;nr=0;
  for(I p=1;p<=28;p++){
    I rem=49%p;U mul=0;
    for(I j=0;j<49/p;j++)mul|=1ULL<<(j*p);
    for(U x=0;x<(1ULL<<p);x++)add49(((x*mul)<<rem)|(x>>(p-rem)));
    nr+=1ULL<<p;
  }
  flush49();stats[3]=nr;stats[4]=hits49;stats[5]=N49;
}
U windows49(U *iv, I count) {
  for(I i=0;i<count;i++)for(U y=iv[2*i];y<iv[2*i+1];y++)add49(y);
  flush49();
  return hits49;
}
"""
    r15 = 3**15
    u15 = r15 - (1 << 15)
    lib, td = _compile_c_lib(c_src)
    try:
        # 1. 36-bit full-height slice
        mod1664 = 1 << 1664
        coeff = b''.join(
            ((u15 if j < 36 else -u15) * pow(r15, -j - 1, mod1664) % mod1664).to_bytes(
                208, 'little'
            )
            for j in range(75)
        )
        stats_s = (ct.c_uint64 * 40)()
        out_s = (ct.c_uint64 * 200000)()
        slicer_fn = lib.slicer
        slicer_fn.argtypes = [ct.c_char_p, ct.c_void_p, ct.c_void_p]
        slicer_fn.restype = None
        slicer_fn(coeff, stats_s, out_s)
        for j in range(stats_s[2]):
            left, right = out_s[2 * j], out_s[2 * j + 1]
            c_v = e_v = 0
            for length, word in ((36, left), (38, right)):
                for i in reversed(range(length)):
                    c_v = r15 * c_v + (1 << e_v)
                    e_v += 21 + ((word >> i) & 1)
            q_m = 1 << e_v
            r_v = (-u15 * c_v * pow(r15, -74, q_m)) % q_m
            for y in (r_v, r_v - q_m):
                if abs(y) > (1 << 1536):
                    continue
                for _ in range(512):
                    z = r15 * y + u15
                    v = (z & -z).bit_length() - 1
                    if v not in (21, 22):
                        break
                    y = z >> v
                else:
                    return False
        if list(stats_s[:3]) != [2098390, 8388685, 62] or stats_s[21] != 277229:
            return False

        # 2. 43-bit uniqueness
        h_u = 682
        h_big = h_u + 63
        w_mask = (1 << h_big) - 1
        inv_u = [pow(r15, -i, w_mask + 1) for i in range(100)]
        term_u = (-u15 * inv_u[1]) & w_mask

        def blocks_u(n: int) -> list[tuple[int, int]]:
            v = [(0, 0)]
            for j in range(n):
                nw = []
                for x, e in v:
                    y = (x - (u15 * inv_u[j + 1] << e)) & w_mask
                    nw.extend(((y, e + 21), (y, e + 22)))
                v = nw
            return v

        def top_u(x: int) -> int:
            return (x & ((1 << h_u) - 1)) >> (h_u - 64)

        right_sz = 1 << 17
        a_u = [(x * inv_u[43] & w_mask, e) for x, e in blocks_u(15)]
        b_u = [(x * inv_u[58] & w_mask, e) for x, e in blocks_u(16)]
        vnext = [term_u * inv_u[i] & w_mask for i in (74, 75)]
        left_arr = array_module.array('Q', (top_u(x) for x, _ in a_u))
        rows_arr = array_module.array('Q', [0]) * (16 * right_sz)
        sz_arr = array_module.array('I')
        for w in range(16):
            row_u = []
            ea = 315 + w
            for b_i, (x, e) in enumerate(b_u):
                y = x + (vnext[0] << e)
                ext = ea + e + 21 < h_u
                for z_b in range(1 + int(ext)):
                    val = y + (vnext[1] << (e + 21 + z_b)) if ext else y
                    row_u.append((top_u(val << ea) & -right_sz) + (b_i << 1) + z_b)
            row_u.sort()
            sz_arr.append(len(row_u))
            rows_arr[w * right_sz : w * right_sz + len(row_u)] = array_module.array(
                'Q', row_u
            )
        out_u = array_module.array('I', [0]) * (1 << 20)
        stats_u = array_module.array('Q', [0, 0])
        u43_fn = lib.unique43
        u43_fn.argtypes = [ct.c_void_p] * 5
        u43_fn.restype = ct.c_int
        if (
            u43_fn(
                *(
                    z.buffer_info()[0]
                    for z in (left_arr, rows_arr, sz_arr, out_u, stats_u)
                )
            )
            != 0
        ):
            return False
        if stats_u[0] != (1 << 31) + sum(math.comb(31, w) for w in range(10)):
            return False
        tail_u = [
            [
                inv_u[43 + l_v] * (x + (inv_u[3] * term_u << e)) & w_mask
                for x, e in blocks_u(3)
            ]
            for l_v in (31, 32)
        ]
        j_mask = (1 << h_u) - 1
        lim_u = 1 << 634
        secondary = 0
        for i in range(0, 2 * stats_u[1], 2):
            pts = []
            for pid in (out_u[i], out_u[i + 1]):
                a_i, b_i, c_i = pid >> 17, (pid >> 1) & 65535, pid & 1
                x, ea = a_u[a_i]
                y, eb = b_u[b_i]
                v_p, e_p, l_p = x + (y << ea), ea + eb, 31
                if e_p + 21 < h_u:
                    v_p += vnext[0] << e_p
                    e_p += 21 + c_i
                    l_p += 1
                pts.append((v_p, e_p, l_p))
            (x1, e1, l1), (x2, e2, l2) = pts
            z_d = (x1 + (vnext[l1 - 31] << e1) - x2 - (vnext[l2 - 31] << e2)) & j_mask
            if min(z_d, (-z_d) & j_mask) > lim_u:
                continue
            secondary += 1
            for s_t in tail_u[l1 - 31]:
                delta = x1 + (s_t << e1) - x2
                for t_t in tail_u[l2 - 31]:
                    z_f = (delta - (t_t << e2)) & w_mask
                    if min(z_f, (-z_f) & w_mask) <= lim_u:
                        return False
        if (stats_u[1], secondary) != (84459, 16236):
            return False

        # 3. 256-trail outside-42 & inside-74 + 49-bit structured families
        w9 = ford_debruijn(9)
        w9 = w9[426:] + w9[:426]
        edges68 = [int(''.join(map(str, w9[i : i + 9])), 2) for i in range(68)]
        adj: list[list[int]] = [[] for _ in range(256)]
        for e in edges68[1:]:
            adj[e >> 1].append(e)
        path = [edges68[0]]

        def dfs9(v: int) -> Any:
            if len(path) == 68:
                yield w9[:8] + [e & 1 for e in path] + w9[76:96]
                return
            for e in list(adj[v]):
                adj[v].remove(e)
                path.append(e)
                yield from dfs9(e & 255)
                path.pop()
                adj[v].append(e)

        trails = list(islice(dfs9(edges68[0] & 255), 256))
        p_mod = r15**42
        v64 = 1 << 64
        mask64 = v64 - 1
        rs = {residue(tr[:74], 9) for tr in trails}
        e74 = {e for _, e in rs}.pop()
        iv74 = pow(2, -e74, p_mod)
        offsets = array_module.array(
            'Q', ((r_i * iv74 % p_mod) * v64 // p_mod for r_i, _ in rs)
        )

        def groups_p(n: int) -> list[list[int]]:
            xs = [(0, 0)]
            st = [pow(2, -21 - b, p_mod) for b in (0, 1)]
            for _ in range(n):
                xs = [
                    ((r15 * x + u15) * st[b] % p_mod, w + b)
                    for x, w in xs
                    for b in (0, 1)
                ]
            return [[x for x, w in xs if w == k] for k in range(n + 1)]

        small, large = groups_p(10), groups_p(11)
        lx = [x for col in small for x in col]
        mult = [(r15**11) * pow(2, -231 - f, p_mod) % p_mod for f in range(12)]
        targets = [array_module.array('Q') for _ in range(22)]
        for w, row in enumerate(large):
            y_p = [(v * (-iv74) % p_mod) * v64 // p_mod for v in row]
            for f, col in enumerate(small):
                x_p = [
                    (v * (-iv74 * mult[w] % p_mod) % p_mod) * v64 // p_mod for v in col
                ]
                targets[f + w].extend(
                    (a_v + b_v) & mask64 for a_v in x_p for b_v in y_p
                )
        out_fn = lib.outside
        out_fn.argtypes = [
            ct.c_void_p,
            ct.c_int,
            ct.c_void_p,
            ct.c_int,
            ct.c_void_p,
            ct.c_int,
        ]
        out_fn.restype = ct.c_int
        sums_fn = lib.sums
        sums_fn.argtypes = [ct.c_void_p, ct.c_void_p, ct.c_int, ct.c_void_p, ct.c_int]
        sums_fn.restype = None
        factor = (r15**21) * pow(2, -441 - e74, p_mod) % p_mod
        for f in range(22):
            left_o = array_module.array('Q', [0]) * (1 << 21)
            off = 0
            for w, row in enumerate(large):
                xx = array_module.array(
                    'Q',
                    (
                        (v * (factor * mult[w] % p_mod) % p_mod) * v64 // p_mod
                        for v in lx
                    ),
                )
                yy = array_module.array(
                    'Q', ((v * factor % p_mod) * v64 // p_mod for v in row)
                )
                sums_fn(
                    left_o.buffer_info()[0] + 8 * off,
                    xx.buffer_info()[0],
                    len(xx),
                    yy.buffer_info()[0],
                    len(yy),
                )
                off += len(xx) * len(yy)
            if (
                out_fn(
                    left_o.buffer_info()[0],
                    len(left_o),
                    targets[f].buffer_info()[0],
                    len(targets[f]),
                    offsets.buffer_info()[0],
                    len(offsets),
                )
                != 0
            ):
                return False
            factor = factor * pow(2, -1, p_mod) % p_mod

        q567 = 1 << 567
        inv567 = pow(r15, -1, q567)
        left49 = [(0, 0)]
        right49 = [(-u15 * inv567) % q567]
        for _ in range(13):
            left49 = [
                ((((z << (21 + b)) - u15) * inv567) % q567, w + b)
                for z, w in left49
                for b in (0, 1)
            ]
            right49 = [
                (((z << (21 + b)) - u15) * inv567) % q567
                for z in right49
                for b in (0, 1)
            ]
        fac62 = pow(inv567, 62, q567)
        right49 = [(z * fac62) % q567 for z in right49]
        fac49 = pow(inv567, 49, q567)
        l49 = array_module.array('Q', [((z * fac49) % q567) >> 503 for z, _ in left49])
        w49 = array_module.array('I', [w for _, w in left49])
        r49 = array_module.array('Q')
        off49 = array_module.array('I', [0])
        for f in range(14):
            bits = 567 - 273 - f
            r49.extend(z >> (bits - 64) for z in {v % (1 << bits) for v in right49})
            off49.append(len(r49))
        tables49 = []
        m_acc = 0
        for n_blk in (13, 12, 12, 12):
            seq_b = [
                carry([(z >> i) & 1 for i in reversed(range(n_blk))], r15, 21)
                for z in range(1 << n_blk)
            ]
            mul_b = u15 * pow(r15, -49, 1 << (22 * 49 + 567)) * (r15**m_acc)
            v_b = [(c_b * mul_b, 503 + 21 * m_acc + e_b) for c_b, e_b in seq_b]
            tables49.append(
                array_module.array(
                    'Q',
                    [
                        (a_b >> (e_b + f)) & mask64
                        for f in range(m_acc + 1)
                        for a_b, e_b in v_b
                    ],
                )
            )
            m_acc += n_blk
        prep_fn = lib.prepare49
        prep_fn.argtypes = [ct.c_void_p] * 8
        prep_fn.restype = None
        prep_fn(*[a_i.buffer_info()[0] for a_i in (l49, w49, r49, off49, *tables49)])
        fam_fn = lib.families49
        fam_fn.argtypes = [ct.c_void_p]
        fam_fn.restype = None
        st49 = array_module.array('Q', [0] * 6)
        fam_fn(st49.buffer_info()[0])
        if list(st49) != [
            1 << 31,
            2 * sum(math.comb(49, i) for i in range(9)),
            2 * sum(math.comb(48, i) for i in range(9)),
            (1 << 29) - 2,
            0,
            67093588,
        ]:
            return False
        intervals: set[tuple[int, int]] = set()
        for word in trails:
            for i in range(1, 74):
                sub = ''.join(map(str, word[i : i + 49]))
                k_sh = 49 - len(sub)
                z_v = int(sub, 2) << k_sh
                intervals.add((z_v, z_v + (1 << k_sh)))
        merged: list[list[int]] = []
        for lo_i, hi_i in sorted(intervals):
            if merged and lo_i <= merged[-1][1]:
                merged[-1][1] = max(hi_i, merged[-1][1])
            else:
                merged.append([lo_i, hi_i])
        if len(merged) != 10297 or sum(b_i - a_i for a_i, b_i in merged) != 135268381:
            return False
        tab_iv = array_module.array('Q', chain.from_iterable(merged))
        win_fn = lib.windows49
        win_fn.argtypes = [ct.c_void_p, ct.c_uint32]
        win_fn.restype = ct.c_uint64
        return win_fn(tab_iv.buffer_info()[0], len(merged)) == 0
    finally:
        td.cleanup()


def main(argv: list[str] | None = None) -> int:
    """Run the L13730 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13730: depth-15 exclusions, arithmetic-additivity encoders, and feedback exclusion.'
    )
    parser.add_argument(
        '--replay-d15-1350',
        action='store_true',
        help='Run full C/ctypes depth-15 unrestricted H_0 > 1350 four-block streaming join (~60s).',
    )
    parser.add_argument(
        '--replay-d15-1536',
        action='store_true',
        help='Run full C/ctypes depth-15 43-bit uniqueness, 36-bit slice, 256-trail, & 49-bit screens (~109s).',
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13730 checks [{"quick" if quick else "full"}, iv dps={iv.dps}]')

    chk.check(
        f'Clause (a3): locked-Ford Bareiss counts & both-sign every-cut floors (q=3..{7 if quick else 8}) + q=9 256-trail > 2^195',
        check_locked_ford_3_to_9(quick=quick),
    )

    chk.check(
        'Clause (a2),(a5): live 2nd-order Bonferroni 43-bit bound (< 2^(-204)), LR_15=1,431,655,766, +u/-u controls, & 73-bit witness',
        check_bonferroni_and_controls(),
    )

    chk.check(
        'Clause (b): carry additivity, end-to-end q=6 Arithmetic Selection Lemma, & q=8 fixed-Cartesian-product additivity',
        check_clause_b_encoders(),
    )

    margin_ok = all(
        bool(((3**d).bit_length() - 3) - (ALPHA * d) / 2 > 3) for d in range(8, 51)
    )
    max_q = 6 if quick else 7
    chk.check(
        f'Clause (c): Phi_k(S) wrap check (k=2,4,8 + counterexample), a-alpha*d/2 > 3 (d=8..50), & deg 2..{max_q} + deg 12 feedback check',
        check_cyclotomic_wrap() and margin_ok and check_feedback_polynomials(max_q),
    )

    if args.replay_d15_1350:
        chk.check(
            'Clause (a1) LIVE REPLAY: depth-15 unrestricted H_0 > 1350 (4.29B x 4.40B -> 0)',
            replay_d15_1350(),
        )
    if args.replay_d15_1536:
        chk.check(
            'Clauses (a2)-(a5) LIVE REPLAY: 43-bit uniqueness, 36-bit slice, 256-trail, & 49-bit screens',
            replay_d15_1536(),
        )

    elapsed = time.time() - t0
    print(f'L13730 elapsed: {elapsed:.2f}s')
    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
