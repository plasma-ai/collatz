#!/usr/bin/env python3
"""Exact integer, Fraction, gmpy2, and 60-digit mpmath.iv verification for L13729.

Verifies:
  1. Clause (a): four-tag mutual nonoverlap (p = 7..11) and exact margin table
     (m = 22..255); exhaustive additive prefix-residue DFS proving H_0 > 3 M
     for ALL binary words of length M at m = 1..7; live two-tag cap-residue
     replay (m = 8..16 quick, m = 8..21 full); lossless all-cut Ford replay
     (m = 1..8); and table-free local rule single-cycle check (m = 6..9).
  2. Clause (b): m = 26 divisor-13 Lyndon obstruction, exact P-free interval
     ceiling DP (2^p - 1), Ford normal blocks (m = 15..17), m = 128 isolated-zero
     refutation, heavy-side 6-tag root check (m = 83, 90, 97), and 60-digit
     constants (3 alpha - 3/2, (3/4) H_2(1/3), rho < sqrt(2)).
  3. Clause (c): exhaustive exact Fraction check of the killed-Laplacian
     density det A on all 2 + 18 + 220 = 240 simple paths across all roots
     for m = 2, 3, 4.
  4. Clause (d): exact Fraction/integer drift ceilings and margins for
     Ford 29 and Split 26, plus optional self-contained C/gmpy2 full live
     product-tree replays (--split26, --ford29).
"""

from __future__ import annotations

import math
import os
import shutil
import subprocess
import sys
import tempfile
import time
from fractions import Fraction
from itertools import product
from typing import Any

import gmpy2  # type: ignore[import-untyped]
import mpmath as _mp  # type: ignore[import-untyped]

from tools import Checker, evidence_parser

mpz: Any = gmpy2.mpz
f_mod_2exp: Any = gmpy2.f_mod_2exp

iv: Any = _mp.iv
iv.dps = 60

LN2 = iv.log(2)


def is_lyndon(s: str) -> bool:
    """Return True iff binary string s is strictly smaller than all proper rotations."""
    n = len(s)
    return all(s < s[i:] + s[:i] for i in range(1, n))


def ford_debruijn(m: int) -> list[int]:
    """Generate Ford's order-m binary de Bruijn sequence via the FKM algorithm."""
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


def prod_tree_residue(
    bits: list[int] | bytearray, d: int, cap_t: int | None = None
) -> tuple[Any, int]:
    """Compute (-K(bits) D^(-len(bits))) mod 2^T and total exponent E via product tree."""
    d_pow = mpz(3) ** d
    c_val = d_pow - (mpz(1) << d)
    a_val = d_pow.bit_length() - 3
    n = len(bits)
    e_tot = a_val * n + sum(bits)
    t_mod = e_tot if cap_t is None else cap_t

    pow_d: dict[int, Any] = {0: mpz(1), 1: f_mod_2exp(d_pow, t_mod)}

    def get_p(length: int) -> Any:
        if length in pow_d:
            return pow_d[length]
        half = get_p(length >> 1)
        sq = f_mod_2exp(half * half, t_mod)
        val = f_mod_2exp(sq * d_pow, t_mod) if (length & 1) else sq
        pow_d[length] = val
        return val

    def eval_rng(start: int, length: int) -> tuple[Any, int]:
        if length <= 64:
            s_acc = mpz(0)
            e_acc = 0
            for idx in range(start, start + length):
                s_acc = s_acc * d_pow + (mpz(1) << e_acc)
                e_acc += a_val + bits[idx]
            return f_mod_2exp(s_acc, t_mod), e_acc
        mid = length >> 1
        rlen = length - mid
        s_l, e_l = eval_rng(start, mid)
        s_r, e_r = eval_rng(start + mid, rlen)
        term_l = f_mod_2exp(get_p(rlen) * s_l, t_mod)
        if e_l >= t_mod:
            s_val = term_l
        else:
            s_val = f_mod_2exp(term_l + (f_mod_2exp(s_r, t_mod - e_l) << e_l), t_mod)
        return s_val, e_l + e_r

    s_full, e_full = eval_rng(0, n)
    p_full = get_p(n)
    inv_p = mpz(1)
    prec = 1
    while prec < t_mod:
        prec = min(t_mod, prec << 1)
        inv_p = f_mod_2exp(inv_p * (2 - f_mod_2exp(p_full, prec) * inv_p), prec)
    if f_mod_2exp(p_full * inv_p, t_mod) != 1:
        raise RuntimeError('Newton inverse failed in prod_tree_residue')
    return f_mod_2exp(-c_val * s_full * inv_p, t_mod), e_full


def check_all_words_1_to_7() -> bool:
    """Exhaustive additive prefix-residue DFS proving H_0 > 3 M for ALL length-M words, m = 1..7."""
    expected_nodes = {1: 1, 2: 3, 3: 5, 4: 15, 5: 127, 6: 3402, 7: 2364812}
    for m in range(1, 8):
        m_len = 1 << m
        d = m + 6
        d_pow = 3**d
        c_val = d_pow - (1 << d)
        a_val = d_pow.bit_length() - 3
        lim = (1 << (3 * m_len)) - 2
        e_cap = 3 * m_len + 4 * a_val + 8
        mask_cap = (1 << e_cap) - 1
        inv_d = pow(d_pow, -1, 1 << e_cap)
        step: list[int] = []
        cur = (-c_val * inv_d) & mask_cap
        for _ in range(m_len + 2):
            step.append(cur)
            cur = (cur * inv_d) & mask_cap
        nodes = 0
        stack = [(0, 0, 0)]
        while stack:
            l_cur, e_cur, r_full = stack.pop()
            nodes += 1
            if l_cur == m_len:
                return False
            r_next = (r_full + (step[l_cur] << e_cur)) & mask_cap
            for b_bit in (0, 1):
                e_next = e_cur + a_val + b_bit
                if e_next > e_cap:
                    raise RuntimeError(f'E_cap exceeded at m={m}, l={l_cur}')
                if e_next < 3 * m_len:
                    stack.append((l_cur + 1, e_next, r_next))
                else:
                    r_mod = r_next & ((1 << e_next) - 1)
                    if 0 < r_mod <= lim:
                        stack.append((l_cur + 1, e_next, r_next))
        if nodes != expected_nodes[m]:
            return False
    return True


def check_ford_all_cuts_lossless() -> bool:
    """Lossless exact all-cut H_0 > 3 M replay of Ford's sequence for m = 1..8 via prefix/suffix K."""
    exp_ford_min = {1: 17, 2: 39, 3: 98, 4: 210, 5: 488, 6: 1116, 7: 2361}
    for m in range(1, 9):
        bits = ford_debruijn(m)
        m_len = 1 << m
        if len(bits) != m_len:
            return False
        d = m + 6
        d_pow = mpz(3) ** d
        c_val = d_pow - (mpz(1) << d)
        a_val = d_pow.bit_length() - 3
        e_tot = a_val * m_len + m_len // 2
        d_m = pow(d_pow, m_len, mpz(1) << e_tot)
        inv_dm = gmpy2.invert(d_m, mpz(1) << e_tot)

        # Precompute exact prefix K(bits[:c]) and E(bits[:c]) mod 2^(e_tot)
        pref_k = [mpz(0)] * (m_len + 1)
        pref_e = [0] * (m_len + 1)
        for idx, b in enumerate(bits):
            pref_k[idx + 1] = f_mod_2exp(
                d_pow * pref_k[idx] + (c_val << pref_e[idx]), e_tot
            )
            pref_e[idx + 1] = pref_e[idx] + a_val + b

        # Precompute exact suffix K(bits[c:]) mod 2^(e_tot) using K(b V) = D^|V| C + 2^(a+b) K(V)
        suf_k = [mpz(0)] * (m_len + 1)
        pow_d_cur = mpz(1)
        for idx in range(m_len - 1, -1, -1):
            step_e = a_val + bits[idx]
            suf_k[idx] = f_mod_2exp(
                pow_d_cur * c_val + (suf_k[idx + 1] << step_e), e_tot
            )
            pow_d_cur = f_mod_2exp(pow_d_cur * d_pow, e_tot)

        # For cut c, rotated word is V U with V = bits[c:] (len M-c, exp E-pref_e[c]) and U = bits[:c]
        # K(V U) = D^c K(V) + 2^(E - pref_e[c]) K(U) (exact mod 2^E, ZERO bit loss!)
        min_fl = 10**9
        pow_dc = mpz(1)
        for c_idx in range(m_len):
            e_v = e_tot - pref_e[c_idx]
            k_rot = f_mod_2exp(pow_dc * suf_k[c_idx] + (pref_k[c_idx] << e_v), e_tot)
            r_cut = f_mod_2exp(-k_rot * inv_dm, e_tot)
            if r_cut == 0:
                return False
            fl_val = (r_cut + 2).bit_length() - 1
            if fl_val <= 3 * m_len:
                return False
            if fl_val < min_fl:
                min_fl = fl_val
            pow_dc = f_mod_2exp(pow_dc * d_pow, e_tot)
        if m in exp_ford_min and min_fl != exp_ford_min[m]:
            return False
    return True


def check_two_tag_and_four_tag(quick: bool) -> bool:
    """Verify four-tag nonoverlap/margins (m=22..255) and two-tag cap residues (m=8..21)."""
    s7 = ('0001011', '0001101', '0010011', '0010101')
    s8 = ('00011011', '00101011', '00101101', '00110101')
    for p_v in range(7, 12):
        tags = s7 if p_v == 7 else tuple('0' * (p_v - 8) + u for u in s8)
        for u in tags:
            for v in tags:
                for k_i in range(1, p_v):
                    if u[p_v - k_i :] == v[:k_i]:
                        return False

    margins: list[tuple[int, int]] = []
    for m_v in range(22, 256):
        p_v = 7 if m_v <= 55 else 8 if m_v <= 96 else 9 if m_v <= 192 else 10
        l_v = m_v - p_v
        f_rec = [1]
        for j in range(1, l_v + 1):
            f_rec.append(2 * f_rec[-1] - (4 * f_rec[j - p_v] if j >= p_v else 0))
        s_v = m_v * (f_rec[l_v] - (l_v - p_v + 2) * (1 << (p_v - 1)))
        d_v, m_len = 3 ** (m_v + 6), 1 << m_v
        a_v, t_v = d_v.bit_length() - 3, (d_v**256).bit_length() - 1
        b_v = (2 * p_v * d_v**p_v).bit_length()
        margin = (
            (t_v * s_v - (t_v + 1 - 256 * a_v - 128) * m_len) // 256 - b_v - 3 * m_len
        )
        if not (s_v > b_v and margin >= 0):
            return False
        if m_v >= 23 and (t_v * s_v // 256 - (5 * m_len) // 2 - b_v < 3 * m_len):
            return False
        margins.append((margin, m_v))
    if min(margins) != (1447737, 23) or margins[0] != (1983222, 22):
        return False

    tags2 = ('00011', '00101')
    exp_tbl2 = {
        8: (8, 27, 1301, 981),
        9: (16, 63, 3086, 2256),
        10: (24, 100, 5617, 4176),
        11: (47, 223, 12627, 8918),
        12: (92, 492, 29193, 23175),
        13: (177, 1055, 65478, 56046),
        14: (334, 2196, 137797, 112144),
        15: (623, 4475, 294166, 252549),
        16: (1152, 8968, 598790, 487350),
        17: (2117, 17743, 1241366, 1055537),
        18: (3874, 34764, 2545113, 2248329),
        19: (7071, 67619, 5038529, 4209464),
        20: (12884, 130772, 10180288, 8825182),
        21: (23449, 251743, 19948902, 16257525),
    }
    max_two = 16 if quick else 21
    for m_v in range(8, max_two + 1):
        l_v = m_v - 5
        excl_masks = []
        for pos in range(l_v - 4):
            excl_masks.append(
                (1 << (l_v - 1 - (pos + 1))) | (1 << (l_v - 1 - (pos + 2)))
            )
            excl_masks.append(
                (1 << (l_v - 1 - (pos + 1))) | (1 << (l_v - 1 - (pos + 3)))
            )
        mask_l = (1 << l_v) - 1
        payloads = []
        for y in range(1 << l_v):
            ys = f'{y:0{l_v}b}'
            if '00011' in ys or '00101' in ys:
                continue
            zmask = (~y) & mask_l
            if any((zmask & em) == zmask for em in excl_masks):
                continue
            payloads.append(ys)
        n_v = len(payloads)
        fls = []
        w_v = 0
        for tg in tags2:
            sw: set[int] = set()
            for ys in payloads:
                w_str = tg + ys
                rot = 5 + ys.rfind('1') if '1' in ys else 4
                rw = w_str[rot:] + w_str[:rot]
                sw.add(int(rw[1:], 2))
            st = int('0' * l_v + tg, 2)
            maskm = (1 << m_v) - 1
            masku = (1 << (m_v - 1)) - 1
            bits = bytearray(m_v * n_v)
            for idx_b in range(m_v * n_v):
                u_st = st & masku
                b_bit = (st >> (m_v - 1)) ^ (1 if u_st in sw else 0)
                bits[idx_b] = b_bit
                st = ((u_st << 1) | b_bit) & maskm
            w_v = sum(bits)
            r_v, _ = prod_tree_residue(bits, m_v + 6)
            fls.append((r_v + 2).bit_length() - 1)
        d_v = 3 ** (m_v + 6)
        m_len = 1 << m_v
        a_v = d_v.bit_length() - 3
        t_v = (d_v**256).bit_length() - 1
        s_v = m_v * n_v
        num_p = (t_v + 1 - 256 * a_v) * (m_len - s_v) + 256 * w_v - 128 * m_len
        p_loss = (num_p + 255) // 256
        min_fl = min(fls)
        strict_fl = min_fl - p_loss
        if (n_v, w_v, min_fl, strict_fl) != exp_tbl2[m_v] or strict_fl <= 3 * m_len:
            return False
    return True


def check_local_rule_small() -> bool:
    """Verify the Clause (a3) table-free local rule produces a single cycle of osc m for m=6..9."""
    for m_v in (6, 7, 8, 9):
        m_len = 1 << m_v

        def t_comp(s: str) -> str:
            return s[1:] + ('1' if s[0] == '0' else '0')

        def alt_len(s: str, lim: int = m_v) -> int:
            k_a = 1
            while k_a < lim and s[k_a] != s[k_a - 1]:
                k_a += 1
            return k_a

        orbs: dict[str, str] = {}
        orb_mem: dict[str, list[str]] = {}
        for x in range(m_len):
            s = format(x, f'0{m_v}b')
            if s not in orbs:
                cur, mem = s, []
                while cur not in orbs:
                    orbs[cur] = ''
                    mem.append(cur)
                    cur = t_comp(cur)
                rep = min(mem)
                for u in mem:
                    orbs[u] = rep
                orb_mem[rep] = mem
        root = orbs[''.join(str(i & 1) for i in range(m_v))]
        par_map: dict[str, tuple[str, str, str]] = {}
        for rep, mem in orb_mem.items():
            if rep == root:
                continue
            bl = max(alt_len(x) for x in mem)
            bf = min(x for x in mem if alt_len(x) == bl)
            fl = bf[:bl] + ('1' if bf[bl] == '0' else '0') + bf[bl + 1 :]
            par_map[rep] = (orbs[fl], bf, fl)
        depth = {root: 0}

        def get_d(
            r: str,
            d_map: dict[str, int] = depth,
            p_map: dict[str, tuple[str, str, str]] = par_map,
        ) -> int:
            if r not in d_map:
                d_map[r] = 1 + get_d(p_map[r][0], d_map, p_map)
            return d_map[r]

        for r in orb_mem:
            get_d(r)
        mask: dict[str, int] = {}
        for _, bf, fl in par_map.values():
            u1, u2 = bf, fl
            for _ in range(alt_len(bf)):
                u1, u2 = t_comp(u1), t_comp(u2)
            v0, v1 = (u1, u2) if u1[0] == '0' else (u2, u1)
            if depth[orbs[v0]] % 2 != 1:
                v0 = ''.join('1' if ch == '0' else '0' for ch in v1)
            mask[v0[1:]] = 1
        cur_s = '0' * m_v
        seen: set[str] = set()
        ps = [0]
        acc_s = 0
        for _ in range(m_len):
            if cur_s in seen:
                return False
            seen.add(cur_s)
            b_v = int(cur_s[0])
            acc_s += 1 if b_v else -1
            ps.append(acc_s)
            cur_s = cur_s[1:] + str((1 - b_v) ^ mask.get(cur_s[1:], 0))
        if cur_s != '0' * m_v or max(ps) - min(ps) != m_v:
            return False
    return True


def p_free_max_run(p_pat: str, length: int) -> int:
    """Exact DP computing the maximum P-free raw-lex interval length on {0,1}^length."""
    p = len(p_pat)
    trans = [[0, 0] for _ in range(p + 1)]
    for st in range(p):
        for bit in (0, 1):
            s = p_pat[:st] + str(bit)
            nxt = 0
            for k in range(min(p, len(s)), 0, -1):
                if s.endswith(p_pat[:k]):
                    nxt = k
                    break
            trans[st][bit] = nxt
    trans[p] = [p, p]
    # State tuple: (init_good, final_good, best_good, total_len)
    dp = [(1, 1, 1, 1) if st < p else (0, 0, 0, 1) for st in range(p + 1)]
    for _ in range(length):
        ndp = []
        for st in range(p + 1):
            l_i, l_f, l_b, l_len = dp[trans[st][0]]
            r_i, r_f, r_b, r_len = dp[trans[st][1]]
            init_g = l_i + r_i if l_i == l_len else l_i
            fin_g = r_f + l_f if r_f == r_len else r_f
            best_g = max(l_b, r_b, l_f + r_i)
            ndp.append((init_g, fin_g, best_g, l_len + r_len))
        dp = ndp
    return dp[0][2]


def check_clause_b_structural(quick: bool) -> bool:
    """Verify Clause (b) Lyndon obstruction, P-free DP, Ford blocks, m=128 split, heavy root, and constants."""
    # 1. m = 26 divisor-13 Lyndon obstruction
    if [is_lyndon('001' + tag + '0011') for tag in ('011111', '101111', '110111')] != [
        True,
        False,
        False,
    ]:
        return False

    # 2. Exact P-free interval ceiling 2^p - 1 for Lyndon P starting '00'
    for p_pat in ('001', '0011', '00101'):
        exp_cap = (1 << len(p_pat)) - 1
        for l_len in range(len(p_pat) + 2, len(p_pat) + 5):
            if p_free_max_run(p_pat, l_len) != exp_cap:
                return False

    # 3. Ford normal blocks V_i and exact max gap |G_i| for m = 15, 16, 17
    for m_v, r_v, p_v, exp_maxg in [(15, 5, 3, 105), (16, 6, 2, 48), (17, 6, 3, 119)]:
        q_v = (1 << r_v) - (1 << p_v)
        l_v = m_v * q_v
        full = ''.join(str(b) for b in ford_debruijn(m_v))
        starts = []
        for i in range(1 << p_v):
            h_i = '0' * r_v + '1' + format(i, f'0{p_v}b')
            v_i = ''.join(
                h_i + format(y, f'0{r_v}b') + '1' for y in range(1 << p_v, 1 << r_v)
            )
            pos = full.find(v_i)
            if pos < 0:
                return False
            starts.append(pos)
        gaps = [starts[i + 1] - (starts[i] + l_v) for i in range(len(starts) - 1)]
        if max(gaps) != exp_maxg:
            return False

    # 4. m = 128 isolated-zero refutation
    def min_rot(s: str) -> str:
        return min(s[i:] + s[:i] for i in range(len(s)))

    def light_parent(s: str) -> str:
        r = min_rot(s)
        if r[-1] != '1':
            raise RuntimeError('light_parent expected trailing 1')
        return min_rot(r[:-1] + '0')

    c1, c2, c3 = '1' * 18 + '010111', '1' * 18 + '011011', '1' * 18 + '011101'
    w1, w3 = (
        min_rot('0' * 40 + c1 + '0' * 40 + c2),
        min_rot('0' * 40 + c3 + '0' * 40 + c2),
    )
    while w1.count('1') > 22:
        w1 = light_parent(w1)
    while w3.count('1') > 22:
        w3 = light_parent(w3)
    if not (w1.endswith(c1) and w3.endswith(c2) and not w3.endswith(c3)):
        return False

    # 5. Heavy-side 6-tag exponential root check at m = 83 (quick) or 83, 90, 97 (full)
    def max_rot(s: str) -> str:
        return max(s[i:] + s[:i] for i in range(len(s)))

    def heavy_comp_parent(s: str) -> str:
        r = max_rot(s)
        if r[0] != '1':
            raise RuntimeError('heavy_comp_parent expected leading 1')
        return max_rot('0' + r[1:])

    def z_blk(g_len: int, b_len: int) -> str:
        return '0' * g_len + '1' * b_len

    heavy_orders = (83,) if quick else (83, 90, 97)
    for m_v in heavy_orders:
        n_v = (m_v - 76) // 7
        p_big = m_v - 68 - 7 * n_v
        t_cap = (m_v // 2) - 33 - 2 * n_v
        base_g = [z_blk(2, 1) + z_blk(1, 2) + z_blk(2, 1) for _ in range(6)]
        pref = z_blk(2, 2) + z_blk(p_big, 1) + z_blk(3, 1)
        suf = z_blk(1, 2) + z_blk(1, 1)
        vecs = [x for x in product(range(5), repeat=n_v) if sum(x) <= t_cap]
        for i in range(6):
            gs = list(base_g)
            gs[i] = z_blk(1, 2) + z_blk(1, 2) + z_blk(2, 1)
            s0 = pref + ''.join(base_g) + suf + z_blk(5, 2) * n_v
            s1 = pref + ''.join(gs) + suf + z_blk(5, 2) * n_v
            s2 = (
                z_blk(1, 3)
                + z_blk(p_big, 1)
                + z_blk(3, 1)
                + ''.join(gs)
                + suf
                + z_blk(5, 2) * n_v
            )
            if len(s2) != m_v or s2.count('1') != 33 + 2 * n_v:
                return False
            if heavy_comp_parent(s1) != max_rot(s0) or heavy_comp_parent(s2) != max_rot(
                s1
            ):
                return False
            vec_set: dict[str, tuple[int, ...]] = {}
            for x in vecs:
                w_s = (
                    z_blk(1, 3)
                    + z_blk(p_big, 1)
                    + z_blk(3, 1)
                    + ''.join(gs)
                    + suf
                    + ''.join(z_blk(5 - xj, 2 + xj) for xj in x)
                )
                vec_set[max_rot(w_s)] = x
            for w_max, x in vec_set.items():
                if sum(x) > 0:
                    par = heavy_comp_parent(w_max)
                    if par not in vec_set or sum(vec_set[par]) != sum(x) - 1:
                        return False
            if i == 0:
                for w_max in vec_set:
                    if w_max.count('1') >= m_v // 2:
                        continue
                    for pos in range(m_v):
                        if w_max[pos] == '0':
                            c_max = max_rot(w_max[:pos] + '1' + w_max[pos + 1 :])
                            if (
                                c_max not in vec_set
                                and heavy_comp_parent(c_max) == w_max
                            ):
                                return False

    # 6. 60-digit constants: 3 alpha - 3/2, (3/4) H_2(1/3), and rho < sqrt(2)
    alpha = iv.log(3) / LN2
    h_floor = 3 * alpha - iv.mpf(3) / 2
    h2_13 = (
        -(iv.mpf(1) / 3 * iv.log(iv.mpf(1) / 3) + iv.mpf(2) / 3 * iv.log(iv.mpf(2) / 3))
        / LN2
    )
    split_exp = (iv.mpf(3) / 4) * h2_13
    rho_lo = iv.mpf('1.380277569097')
    rho_hi = iv.mpf('1.380277569098')
    return (
        bool(iv.mpf('3.254887502163') < h_floor < iv.mpf('3.254887502164'))
        and bool(iv.mpf('0.688721875540') < split_exp < iv.mpf('0.688721875541'))
        and bool(rho_lo**4 - rho_lo**3 - 1 < 0)
        and bool(rho_hi**4 - rho_hi**3 - 1 > 0)
        and bool(rho_hi < iv.sqrt(2))
    )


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
            if factor != 0:
                for j in range(col + 1, n):
                    a[row][j] -= factor * a[col][j]
    return det * sign


def check_killed_laplacian_240() -> bool:
    """Exhaustively verify det A == empirical density on ALL 2 + 18 + 220 = 240 simple paths (m=2..4)."""
    expected = {2: 2, 3: 18, 4: 220}
    total = 0
    for m_v, exp_count in expected.items():
        m_len = 1 << m_v
        ell_v = m_v - 1
        u_sz = 1 << ell_v
        mask_u = u_sz - 1
        cycles: list[list[int]] = []
        for mask_int in range(1 << u_sz):
            x, seen, bits = 0, 0, []
            for _ in range(m_len):
                b_v = x >> ell_v
                u_v = x & mask_u
                x = (u_v << 1) | (b_v ^ ((mask_int >> u_v) & 1))
                bits.append(b_v)
                seen += 1
                if x == 0:
                    break
            if seen == m_len and x == 0:
                cycles.append(bits)

        g_mat = [
            [
                sum(
                    (
                        Fraction(1, 1 << s)
                        for s in range(ell_v)
                        if (u & ((1 << (ell_v - s)) - 1)) == (v >> s)
                    ),
                    Fraction(0),
                )
                for v in range(u_sz)
            ]
            for u in range(u_sz)
        ]

        tested = 0
        for n_p in range(1, u_sz):
            counts: dict[tuple[int, ...], int] = {}
            for cyc in cycles:
                for start in range(m_len):
                    lbls = []
                    for step in range(n_p + 1):
                        val = 0
                        for k_i in range(ell_v):
                            val = (val << 1) | cyc[(start + step + k_i) % m_len]
                        lbls.append(val)
                    if len(set(lbls)) == n_p + 1:
                        tp = tuple(lbls)
                        counts[tp] = counts.get(tp, 0) + 1

            all_paths: list[tuple[int, ...]] = []

            def dfs(
                path: list[int],
                target_len: int = n_p + 1,
                out_paths: list[tuple[int, ...]] = all_paths,
                u_mask: int = mask_u,
            ) -> None:
                if len(path) == target_len:
                    out_paths.append(tuple(path))
                    return
                last = path[-1]
                for bit in (0, 1):
                    nxt = ((last << 1) | bit) & u_mask
                    if nxt not in path:
                        dfs([*path, nxt], target_len, out_paths, u_mask)

            for start_u in range(u_sz):
                dfs([start_u])

            for path in all_paths:
                r_lbl = path[0]
                a_mat = [
                    [
                        Fraction(2 if i == j else 0)
                        + g_mat[path[i + 1]][path[j]]
                        - g_mat[path[i]][path[j]]
                        - g_mat[path[i + 1]][r_lbl]
                        + g_mat[path[i]][r_lbl]
                        for j in range(1, n_p)
                    ]
                    for i in range(1, n_p)
                ]
                lhs = det_fraction(a_mat) * m_len * len(cycles)
                rhs = Fraction(counts.get(path, 0) * u_sz * (1 << n_p))
                if lhs != rhs:
                    return False
                tested += 1
        if tested != exp_count:
            return False
        total += tested
    return total == 240


def check_clause_d_margins() -> bool:
    """Verify exact Fraction/integer drift ceilings and margins for Ford 29 and Split 26."""

    def ln_bounds(x: int) -> tuple[Fraction, Fraction]:
        t = Fraction(x - 1, x + 1)
        t2, lo, pw = t * t, Fraction(0), t
        for j in range(30):
            lo += pw / (2 * j + 1)
            pw *= t2
        lo *= 2
        return lo, lo + 2 * pw / (61 * (1 - t2))

    l2, u2 = ln_bounds(2)
    l3, u3 = ln_bounds(3)
    m26 = 1 << 26
    drift26_lo = math.ceil(m26 * (32 * l3 / u2 - Fraction(97, 2)))
    drift26_hi = math.ceil(m26 * (32 * u3 / l2 - Fraction(97, 2)))
    if drift26_lo != 148901149 or drift26_hi != 148901149:
        return False

    bit_len_35 = ((mpz(3) ** 35) ** 65536).bit_length()
    drift29_hi = 4096 * bit_len_35 - (1 << 28) * 53 - 120097079
    ford29_ok = (
        bit_len_35 == 3635524
        and drift29_hi == 543930057
        and (2415919167 - drift29_hi == 1871989110)
        and (1871989110 > 3 * (1 << 29))
    )
    split26_ok = (
        (369098814 - 148901149 == 220197665)
        and (369098809 - 148901149 == 220197660)
        and (3 * m26 < 220197660)
    )
    return ford29_ok and split26_ok


def _product_tree_buf(
    buf: bytes,
    start: int,
    length: int,
    d_pow: Any,
    a_val: int,
    cap_t: int,
    pow_d: dict[int, Any],
    leaf: int,
) -> tuple[Any, int]:
    if length <= leaf:
        s_acc = mpz(0)
        e_acc = 0
        for idx in range(start, start + length):
            b = (buf[idx >> 3] >> (idx & 7)) & 1
            s_acc = s_acc * d_pow + (mpz(1) << e_acc)
            e_acc += a_val + b
        return f_mod_2exp(s_acc, cap_t), e_acc
    mid = length // 2
    rlen = length - mid
    s_l, e_l = _product_tree_buf(buf, start, mid, d_pow, a_val, cap_t, pow_d, leaf)
    s_r, e_r = _product_tree_buf(
        buf, start + mid, rlen, d_pow, a_val, cap_t, pow_d, leaf
    )
    term_l = f_mod_2exp(pow_d[rlen] * s_l, cap_t)
    del s_l
    if e_l >= cap_t:
        s_val = term_l
    else:
        term_r = f_mod_2exp(s_r, cap_t - e_l) << e_l
        s_val = f_mod_2exp(term_l + term_r, cap_t)
    del s_r
    return s_val, e_l + e_r


def _precompute_powd_and_inv(
    d_pow: Any, c_val: Any, j_len: int, cap_t: int, leaf: int
) -> tuple[dict[int, Any], Any]:
    right_lens: set[int] = set()

    def collect(n: int) -> None:
        if n <= leaf:
            return
        mid = n // 2
        right_lens.add(n - mid)
        collect(mid)
        collect(n - mid)

    collect(j_len)
    right_lens.add(j_len)
    pow_d: dict[int, Any] = {0: mpz(1), 1: f_mod_2exp(d_pow, cap_t)}

    def get_p(length: int) -> Any:
        if length in pow_d:
            return pow_d[length]
        half = get_p(length // 2)
        sq = f_mod_2exp(half * half, cap_t)
        val = f_mod_2exp(sq * d_pow, cap_t) if (length & 1) else sq
        pow_d[length] = val
        return val

    for length in sorted(right_lens):
        get_p(length)
    d_j = pow_d[j_len]
    inv_dj = mpz(1)
    prec = 1
    while prec < cap_t:
        nxt = min(cap_t, prec << 1)
        p_t = f_mod_2exp(d_j, nxt)
        inv_dj = f_mod_2exp(inv_dj * (2 - f_mod_2exp(p_t * inv_dj, nxt)), nxt)
        prec = nxt
    if f_mod_2exp(d_j * inv_dj, cap_t) != 1:
        raise RuntimeError('Newton inverse failed for D^J mod 2^T')
    return pow_d, f_mod_2exp(-c_val * inv_dj, cap_t)


def replay_split26() -> bool:
    """Self-contained C/gmpy2 live product-tree replay of Canonical Split order 26 (light & heavy)."""
    c_src = r"""
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
int main(int argc, char **argv) {
    const int m = 26;
    const uint32_t M = 1u << m, U = 1u << (m - 1), maskM = M - 1u, maskU = U - 1u;
    const int light_max = (m - 1) / 2;
    const uint32_t J3 = 3u * 7689559u;
    uint8_t *vis = calloc(M >> 3, 1), *lmask = calloc(U >> 3, 1), *hmask = calloc(U >> 3, 1);
    if (!vis || !lmask || !hmask) return 1;
    uint64_t l_sw = 0, h_sw = 0;
    for (uint32_t x = 0; x < M; x++) {
        if (vis[x >> 3] & (1u << (x & 7))) continue;
        int is_light = (__builtin_popcount(x) <= light_max);
        uint32_t cur = x, best = 0xFFFFFFFFu;
        for (int k = 0; k < m; k++) {
            vis[cur >> 3] |= (uint8_t)(1u << (cur & 7));
            uint32_t b = cur >> (m - 1), suf = cur & maskU;
            if (is_light) { if (b == 1 && suf < best) best = suf; }
            else { if (b == 0 && suf < best) best = suf; }
            cur = ((cur << 1) | b) & maskM;
            if (cur == x) break;
        }
        if (best != 0xFFFFFFFFu) {
            uint8_t *dst = is_light ? lmask : hmask;
            if (!(dst[best >> 3] & (1u << (best & 7)))) {
                dst[best >> 3] |= (uint8_t)(1u << (best & 7));
                if (is_light) l_sw++; else h_sw++;
            }
        }
    }
    free(vis);
    uint8_t *lbits = calloc((J3 + 7) >> 3, 1), *hbits = calloc((J3 + 7) >> 3, 1);
    uint64_t l_len = 0, h_len = 0;
    uint32_t x = 0;
    do {
        uint32_t b = x >> (m - 1), u = x & maskU;
        if (l_len < J3 && b) lbits[l_len >> 3] |= (uint8_t)(1u << (l_len & 7));
        x = (u << 1) | (b ^ ((lmask[u >> 3] >> (u & 7)) & 1u));
        l_len++;
    } while (x != 0);
    x = maskM;
    do {
        uint32_t b = x >> (m - 1), u = x & maskU;
        if (h_len < J3 && b) hbits[h_len >> 3] |= (uint8_t)(1u << (h_len & 7));
        x = (u << 1) | (b ^ ((hmask[u >> 3] >> (u & 7)) & 1u));
        h_len++;
    } while (x != maskM);
    printf("%llu %llu %llu %llu\n", l_sw, h_sw, l_len, h_len);
    FILE *fl = fopen(argv[1], "wb"); fwrite(lbits, 1, (J3 + 7) >> 3, fl); fclose(fl);
    FILE *fh = fopen(argv[2], "wb"); fwrite(hbits, 1, (J3 + 7) >> 3, fh); fclose(fh);
    free(lmask); free(hmask); free(lbits); free(hbits);
    return 0;
}
"""
    cc = shutil.which('cc') or '/usr/bin/cc'
    with tempfile.TemporaryDirectory() as td:
        cp, bp = os.path.join(td, 's26.c'), os.path.join(td, 's26')
        lp, hp = os.path.join(td, 'l.bin'), os.path.join(td, 'h.bin')
        with open(cp, 'w', encoding='utf-8') as f:
            f.write(c_src)
        subprocess.run([cc, '-O3', cp, '-o', bp], check=True)  # noqa: S603
        vals = [
            int(z)
            for z in subprocess.check_output([bp, lp, hp], text=True).split()  # noqa: S603
        ]
        if vals != [1090701, 1490725, 28354132, 38754732]:
            return False
        with open(lp, 'rb') as fl, open(hp, 'rb') as fh:
            lbytes, hbytes = fl.read(), fh.read()

    d_pow = mpz(3) ** 32
    c_val = d_pow - (mpz(1) << 32)
    a_val, j_len, cap_t = d_pow.bit_length() - 3, 7689559, 369098816
    pow_d, negc_inv = _precompute_powd_and_inv(d_pow, c_val, j_len, cap_t, leaf=64)
    exp_table = [
        (
            lbytes,
            [372328598, 372270228, 372232762],
            [369098815, 369098815, 369098814],
            [432446522, 322940920, 264619481],
            220197665,
        ),
        (
            hbytes,
            [373462042, 373461199, 373460223],
            [369098809, 369098815, 369098814],
            [687368421, 945374780, 286554485],
            220197660,
        ),
    ]
    for buf, e_exp, b_exp, m_exp, f_exp in exp_table:
        exps, bls, mods = [], [], []
        for k in range(3):
            s_val, e_val = _product_tree_buf(
                buf, k * j_len, j_len, d_pow, a_val, cap_t, pow_d, leaf=64
            )
            r_val = f_mod_2exp(negc_inv * s_val, cap_t)
            exps.append(e_val)
            bls.append((r_val + 2).bit_length() - 1)
            mods.append(int(r_val % 1000000007))
        if (
            exps != e_exp
            or bls != b_exp
            or mods != m_exp
            or min(bls) - 148901149 != f_exp
        ):
            return False
    return True


def replay_ford29() -> bool:
    """Self-contained C/gmpy2 live product-tree replay of Ford order 29 (M = 2^29)."""
    c_src = r"""
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
static int m_val = 29, a_arr[32];
static uint64_t pos = 0, w0 = 0, w1 = 0;
static const uint64_t HALF = 1ULL << 28, J = 46137344ULL;
static uint8_t *buf0, *buf1;
static void visit(int t, int p) {
    if (t > m_val) {
        if (m_val % p == 0) {
            for (int i = 1; i <= p; i++) {
                int b = a_arr[i];
                if (b) {
                    if (pos < HALF) w0++; else w1++;
                    if (pos < J) buf0[pos >> 3] |= (uint8_t)(1u << (pos & 7));
                    else if (pos >= HALF && pos < HALF + J) {
                        uint64_t idx = pos - HALF;
                        buf1[idx >> 3] |= (uint8_t)(1u << (idx & 7));
                    }
                }
                pos++;
            }
        }
        return;
    }
    a_arr[t] = a_arr[t - p];
    visit(t + 1, p);
    if (a_arr[t - p] == 0) { a_arr[t] = 1; visit(t + 1, t); }
}
int main(int argc, char **argv) {
    size_t nb = (size_t)((J + 7) >> 3);
    buf0 = calloc(nb, 1); buf1 = calloc(nb, 1);
    if (!buf0 || !buf1) return 1;
    visit(1, 1);
    printf("%llu %llu %llu\n", pos, w0, w1);
    FILE *f0 = fopen(argv[1], "wb"); fwrite(buf0, 1, nb, f0); fclose(f0);
    FILE *f1 = fopen(argv[2], "wb"); fwrite(buf1, 1, nb, f1); fclose(f1);
    free(buf0); free(buf1);
    return 0;
}
"""
    cc = shutil.which('cc') or '/usr/bin/cc'
    with tempfile.TemporaryDirectory() as td:
        cp, bp = os.path.join(td, 'f29.c'), os.path.join(td, 'f29')
        p0, p1 = os.path.join(td, 'a0.bin'), os.path.join(td, 'a1.bin')
        with open(cp, 'w', encoding='utf-8') as f:
            f.write(c_src)
        subprocess.run([cc, '-O3', cp, '-o', bp], check=True)  # noqa: S603
        vals = [
            int(z)
            for z in subprocess.check_output([bp, p0, p1], text=True).split()  # noqa: S603
        ]
        if vals != [1 << 29, 120097079, 148338377]:
            return False
        with open(p0, 'rb') as f0, open(p1, 'rb') as f1:
            b0, b1 = f0.read(), f1.read()

    d_pow = mpz(3) ** 35
    c_val = d_pow - (mpz(1) << 35)
    a_val, j_len, cap_t = d_pow.bit_length() - 3, 46137344, 2415919168
    pow_d, negc_inv = _precompute_powd_and_inv(d_pow, c_val, j_len, cap_t, leaf=128)
    exps, bls, mods = [], [], []
    for buf in (b0, b1):
        s_val, e_val = _product_tree_buf(
            buf, 0, j_len, d_pow, a_val, cap_t, pow_d, leaf=128
        )
        r_val = f_mod_2exp(negc_inv * s_val, cap_t)
        exps.append(e_val)
        bls.append((r_val + 2).bit_length() - 1)
        mods.append(int(r_val % 1000000007))
    return (
        exps == [2463138102, 2468602964]
        and bls == [2415919167, 2415919167]
        and mods == [194091859, 814629731]
        and min(bls) - 543930057 == 1871989110
    )


def main(argv: list[str] | None = None) -> int:
    """Run the L13729 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13729: full-entropy de Bruijn exclusions, Ford g_m, and birthday TV law.'
    )
    parser.add_argument(
        '--split26',
        action='store_true',
        help='Run full C/gmpy2 live product-tree replay of Canonical Split order 26 (~7.5 min).',
    )
    parser.add_argument(
        '--ford29',
        action='store_true',
        help='Run full C/gmpy2 live product-tree replay of Ford order 29 (~20 min).',
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13729 checks [{"quick" if quick else "full"}, iv dps={iv.dps}]')

    chk.check(
        'Clause (a2): exhaustive all-word H_0 > 3 M DFS (m=1..7) & lossless Ford all-cut replay (m=1..8)',
        check_all_words_1_to_7() and check_ford_all_cuts_lossless(),
    )

    chk.check(
        f'Clause (a2)-(a3): four-tag margins (m=22..255), two-tag exact caps (m=8..{16 if quick else 21}), & local rule (m=6..9)',
        check_two_tag_and_four_tag(quick=quick) and check_local_rule_small(),
    )

    chk.check(
        'Clause (b): m=26 Lyndon obstruction, P-free DP, Ford blocks, m=128 split, heavy root, & 60-dps constants',
        check_clause_b_structural(quick=quick),
    )

    chk.check(
        'Clause (c): exhaustive exact det A = empirical density on ALL 2+18+220=240 simple paths across all roots (m=2..4)',
        check_killed_laplacian_240(),
    )

    chk.check(
        'Clause (d): exact Fraction/integer drift ceilings and margins for Ford 29 and Split 26',
        check_clause_d_margins(),
    )

    if args.split26:
        chk.check(
            'Clause (d) LIVE REPLAY: Canonical Split order 26 (light & heavy)',
            replay_split26(),
        )
    if args.ford29:
        chk.check('Clause (d) LIVE REPLAY: Ford order 29 (M = 2^29)', replay_ford29())

    elapsed = time.time() - t0
    print(f'L13729 elapsed: {elapsed:.2f}s')
    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
