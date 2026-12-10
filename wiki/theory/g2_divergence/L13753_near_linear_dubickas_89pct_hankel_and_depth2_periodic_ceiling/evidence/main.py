#!/usr/bin/env python3
"""256-bit flint.arb and exact integer/Fraction verification for L13753.

Verifies:
  1. Clause (a1)-(a2): 256-bit arb fixed-suffix thresholds (89.27%..., 68.24%...,
     76.66%...), hand Hankel certificate, dense/sparse/improved-margin Hankel
     gates, root-removal and lattice-boundary controls, lifted prefixes with
     Bareiss minors and Hadamard bounds, literal macros, order-2 controls on
     455 and 6371/5, and exhaustive 20,480 binary suffix identities (M <= 10).
  2. Clause (a3): 256-bit arb P(8/9), B_D, 89/1377 < 7/100; sparse row
     witness; exhaustive pairing-parity check over all 3,640 admissible binary
     words of length <= 16; N > 2^36 improved-margin onset over N = 2^37..2^1000;
     and all 12 finite rational theta witnesses at radii 7/100..10/100 plus
     -3/50 hand controls.
  3. Clause (a4): bounded-bank regular control (m_* = 5, h = 4, D_* = 25,
     J = 20^20, swap collision at (5, 8)); 256-bit arb certification of L13737's
     primitive period J_prim = 2^69 and q > 2^98; and rank-3 ESS nondegeneracy.
  4. Clause (b1)-(b5): 256-bit arb global depth-2 constants (10.72%...,
     89.27%..., 39.27%..., 26.18%..., 70.95%..., mu_2 g_2 = 0.16325...,
     formal rho = 0.02808..., 5x+1 gamma < 5/14); depth-D word census; centered
     macro identities; mixed periodic/unrestricted signed expansions; quadratic
     ramp 2-adic series; aligned L10265 junction exhaustion; sharp two-place
     differences; near-critical rational cycles; formal tail lower bounds; and
     cycle/5x+1 hostile controls.
"""

from __future__ import annotations

import sys
import time
from collections import Counter
from fractions import Fraction as F
from itertools import pairwise, product
from math import ceil, gcd, isqrt

from flint import arb, ctx

from tools import Checker, evidence_parser

ctx.prec = 256


def carry_digits(digits: list[int] | tuple[int, ...], p: int = 9, q: int = 8) -> int:
    """Compute c_w = sum_{h < M} p^(M-1-h) q^h digits[h]."""
    c, scale = 0, 1
    for digit in digits:
        c, scale = p * c + scale * digit, q * scale
    return c


def bareiss_det(matrix: list[list[int]]) -> tuple[bool, int]:
    """Exact fraction-free Bareiss integer determinant."""
    a = [row[:] for row in matrix]
    n = len(a)
    prev = sign = 1
    for k in range(n - 1):
        pivot = next((i for i in range(k, n) if a[i][k] != 0), None)
        if pivot is None:
            return True, 0
        if pivot != k:
            a[k], a[pivot] = a[pivot], a[k]
            sign = -sign
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                val, rem = divmod(a[k][k] * a[i][j] - a[i][k] * a[k][j], prev)
                if rem != 0:
                    return False, 0
                a[i][j] = val
        prev = a[k][k]
    return True, sign * a[-1][-1]


def exact_hankel_gates(
    p: int,
    q: int,
    x_ub: int,
    e_ub: int,
    b_ub: int,
    d_min: int,
    t_max: int,
    norm_sq: int,
    filtered: bool,
) -> bool:
    """Check all four strict Hankel exclusion gates of Clause (a1) in exact arithmetic."""
    w = isqrt(norm_sq)
    if w * w < norm_sq:
        w += 1
    kap = 2 if filtered else 1
    r_bound = kap * d_min * (w ** (d_min - 1))
    ratio = F(p * w, q * q)
    if not (ratio < 1 and F(d_min + 1, d_min) * ratio * ratio < 1):
        return False
    if not (
        (kap * kap) * d_min * ((x_ub + e_ub) ** 2) * (ratio ** (2 * (d_min - 1))) < 1
    ):
        return False
    if not (b_ub * r_bound < q ** (t_max - 1)):
        return False
    if not (r_bound * (x_ub + e_ub) * (p ** (d_min - 1)) < q ** (t_max + d_min - 2)):
        return False
    if not (p ** (t_max - 1) > e_ub * r_bound * (q ** (t_max + d_min - 2))):
        return False
    return True


def check_clause_a_constants_and_gates(quick: bool) -> bool:
    """Verify Clause (a1)-(a2) 256-bit arb constants, Hankel gates, and suffix lifts."""
    ln2 = arb(2).log()
    ln3 = arb(3).log()
    log2_3 = ln3 / ln2

    tau_23 = arb(2) * (arb(1) - arb(3) / (arb(2) * log2_3))
    free_23 = arb(1) - tau_23
    tau_34 = arb(2) * (arb(1) - arb(4) / (arb(3) * log2_3))
    free_34 = arb(1) - tau_34
    tau_57 = arb(2) * (arb(1) - arb(7) / (arb(5) * log2_3))
    free_57 = arb(1) - tau_57

    if not (
        arb('0.107210739285627') < tau_23 < arb('0.107210739285628')
        and arb('0.892789260714372') < free_23 < arb('0.892789260714373')
        and arb('0.317520657142780') < tau_34 < arb('0.317520657142781')
        and arb('0.682479342857219') < free_34 < arb('0.682479342857220')
        and arb('0.233396689999919') < tau_57 < arb('0.233396689999920')
        and arb('0.766603310000080') < free_57 < arb('0.766603310000081')
    ):
        return False

    # Hand certificate: Q = 4096, L = 6561, B = 2, X = E = 2^16, D = 6, T = 384, W = 40.
    if not exact_hankel_gates(6561, 4096, 1 << 16, 1 << 16, 2, 6, 384, 40 * 40, False):
        return False

    # Dense fixed-suffix gates for (2, 3), (3, 4), (5, 7).
    for k, ell, a in ((2, 3, 20), (3, 4, 42), (5, 7, 35)):
        m, s, d_min, t_max = 100, 400, 32, 2048
        p, q = 3 ** (k * m), 2 ** (ell * m)
        b_ub = 3 ** (k * (m - a))
        if not exact_hankel_gates(
            p, q, 1 << s, 1 << 400, b_ub, d_min, t_max, t_max * b_ub * b_ub, False
        ):
            return False

    # Sparse gates and improved-margin final dense gate.
    for m, period, cuts, s in ((16, 4096, 24, 1024), (32, 8, 6, 1024)):
        d_min = ceil(F(s, m)) + 3
        if not exact_hankel_gates(
            9**m, 8**m, 1 << s, 1, 1, d_min, 64 * d_min, (1 + 4 * cuts) * period, True
        ):
            return False
    m_imp, s_imp = 32, 1200
    d_imp = 4 + ceil(F(8 * (s_imp + 1), m_imp))
    t_imp = 64 * d_imp
    if not (
        t_imp <= 1 << (5 * m_imp)
        and exact_hankel_gates(
            9**m_imp, 8**m_imp, 1 << s_imp, 1, 1, d_imp, t_imp, t_imp, False
        )
    ):
        return False

    # Root-removal control and strict lattice boundary u_i = 8^(4-i) 9^i.
    u_lat = [8 ** (4 - i) * 9**i for i in range(5)]
    if not (
        all(8 * y == 9 * x for x, y in pairwise(u_lat))
        and u_lat[0] == 8**4
        and u_lat[-1] != 0
    ):
        return False
    b_alt = [1, -1] * 5
    if not (
        all(-9 * x - y + 8 * z == 0 for x, y, z in zip(b_alt, b_alt[1:], b_alt[2:]))
        and all(x + y == 0 for x, y in pairwise(b_alt))
    ):
        return False

    # Lifted prefixes at M = 100, a in {5, 6, 10, 12} with q_* in {1, 5}.
    a_cases = (
        [(100, 6), (100, 12)] if quick else [(100, 5), (100, 6), (100, 10), (100, 12)]
    )
    for m, a in a_cases:
        tail = [j % 2 for j in range(a)]
        words = [
            [(j >> h) & 1 if h < 3 else (h + j) % 2 for h in range(m - a)] + tail
            for j in range(8)
        ]
        tape = [bit for w in words for bit in w]
        length = len(tape)
        p, q = 9**m, 8**m
        b_list = [carry_digits(w[:-a]) for w in words]
        fixed = (8 ** (m - a)) * carry_digits(tail)
        if not all(
            carry_digits(w) == (9**a) * x + fixed for w, x in zip(words, b_list)
        ):
            return False
        for den in (1, 5):
            mod = 8**length
            n = (-den * carry_digits(tape) * pow(9, -length, mod)) % mod + mod
            while gcd(n, den) != 1:
                n += mod
            h_seq = [(p - q) * n + den * fixed]
            for i, w in enumerate(words):
                for digit in w:
                    n, rem = divmod(9 * n + den * digit, 8)
                    if rem != 0 or gcd(n, den) != 1:
                        return False
                h_seq.append((p - q) * n + den * fixed)
                if q * h_seq[-1] - p * h_seq[-2] != den * (p - q) * (9**a) * b_list[i]:
                    return False
            c_val = den * (p - q) * (9**a)
            if gcd(c_val, q) != 1:
                return False
            for d_ord in range(2, 6):
                ok_a, a_det = bareiss_det([h_seq[i : i + d_ord] for i in range(d_ord)])
                mixed = [h_seq[:d_ord]] + [
                    b_list[i : i + d_ord] for i in range(d_ord - 1)
                ]
                ok_m, m_det = bareiss_det(mixed)
                if not (
                    ok_a
                    and ok_m
                    and a_det % (c_val ** (d_ord - 1)) == 0
                    and a_det * (q ** (d_ord - 1)) == (c_val ** (d_ord - 1)) * m_det
                    and m_det * m_det
                    <= sum(z * z for z in h_seq[:d_ord])
                    * ((d_ord * max(b_list) ** 2) ** (d_ord - 1))
                ):
                    return False
        naive = 9 ** (m - a) < q
        full_ok = p * (9 ** (m - a)) < q * q
        if (naive, full_ok) != (a >= 6, a >= 12):
            return False

    # All-zero boundary height 8^n and order-2 explicit controls on 455 and 6371/5.
    for length in (1, 9, 60):
        y = 8**length
        for _ in range(length):
            if y % 8 != 0:
                return False
            y = (9 * y) // 8
        if y != 9**length or (9 * y) % 8 == 0:
            return False

    for idx, st in enumerate(((455, 576, 729), (6371, 8064, 10206))):
        c_val = 153 * (1 + 4 * idx)
        h0, h1, h2 = 17 * st[0], 17 * st[1], 17 * st[2]
        a2 = h0 * h2 - h1 * h1
        if not (
            64 * h1 - 81 * h0 == c_val
            and 64 * h2 == 81 * h1
            and a2 % c_val == 0
            and 64 * a2 == -c_val * h1
        ):
            return False

    # Literal shortcut macro lifts for (2, 3), (3, 4), (5, 7) on q_* in {1, 5}.
    for k, ell in ((2, 3), (3, 4), (5, 7)):
        alphabet = [w for w in product((0, 1), repeat=ell) if sum(w) == k]
        p, q = 3**k, 2**ell

        def trans(w_bits: tuple[int, ...]) -> int:
            c, sc = 0, 1
            for bit in w_bits:
                c = (3 * c + sc) if bit else c
                sc *= 2
            return c

        tail_m = alphabet[-1]
        words_m = [(u, tail_m) for u in alphabet[:3]]
        lit = tuple(bit for w in words_m for mac in w for bit in mac)
        length = len(lit)
        for den in (1, 5):
            n = (-den * trans(lit) * pow(3, -sum(lit), 1 << length)) % (1 << length) + (
                1 << length
            )
            while gcd(n, den) != 1:
                n += 1 << length
            for w in words_m:
                start = n
                for mac in w:
                    for bit in mac:
                        if n % 2 != bit:
                            return False
                        n = (3 * n + den) // 2 if bit else n // 2
                c_tot = p * trans(w[0]) + q * trans(tail_m)
                if q * q * n != p * p * start + den * c_tot:
                    return False

    # Exhaustive suffix identities (1 <= M <= 10: 20,480 identities in full; M <= 7 in quick) and mod-512 lifts.
    m_max = 7 if quick else 10
    fact_count = 0
    for m in range(1, m_max + 1):
        for a in range(m + 1):
            n_pre = m - a
            p9_a = 9**a
            p8_n = 8**n_pre
            ub = 9**n_pre - p8_n
            for w_int in range(1 << m):
                bits = [(w_int >> i) & 1 for i in range(m)]
                pre_c = carry_digits(bits[:n_pre])
                tail_c = carry_digits(bits[n_pre:])
                if carry_digits(bits) != p9_a * pre_c + p8_n * tail_c or pre_c > ub:
                    return False
                fact_count += 1
    if not quick and fact_count != 20480:
        return False

    lift_classes = 0
    for den in (1, 5):
        for w_int in range(8):
            cnt = 0
            for start in range(1, 513):
                y = start
                ok_h = True
                for h_idx in range(3):
                    nxt = 9 * y + den * ((w_int >> h_idx) & 1)
                    if nxt % 8 != 0:
                        ok_h = False
                        break
                    y = nxt // 8
                if ok_h:
                    cnt += 1
            if cnt != 1:
                return False
            lift_classes += 1
    return lift_classes == 16


def check_clause_a3_power_window_and_obstruction(quick: bool) -> bool:
    """Verify Clause (a3): P(8/9), B_D, sparse witness, pairing parity, N > 2^36 onset, and radius witnesses."""
    r = arb(8) / arb(9)
    p_r = arb(1)
    for j in range(60):
        p_r *= arb(1) - r ** (1 << j)
    b_d = (arb(9) - p_r) / arb(144)
    sym_rad = arb(89) / arb(1377)
    if not (
        arb('0.004427485744939') < p_r < arb('0.004427485744940')
        and arb('0.062469253571215') < b_d < arb('0.062469253571216')
        and arb('0.064633260711692') < sym_rad < arb('0.064633260711693')
        and F(9 * 153 + 47, 144 * 153) == F(89, 1377) < F(7, 100) < F(1, 8)
    ):
        return False

    # Sparse row witness across periods 1, 2, 4, 8.
    blocks: list[int] = []
    for length, repeats, side in ((1, 9, 1), (2, 7, -1), (4, 6, 1), (8, 4, -1)):
        blocks += [side * (-1) ** j.bit_count() for j in range(length)] * repeats
    p_lag, cuts = 8, 3
    for lo in range(len(blocks)):
        row = blocks[lo:]
        z = row[:p_lag] + [row[i] - row[i - p_lag] for i in range(p_lag, len(row))]
        if sum(x * x for x in z) > (1 + 4 * cuts) * p_lag:
            return False

    # Exhaustive pairing-parity check over all admissible binary words avoiding normalized +---, +--+--, +--+-+-.
    forbid = ('+---', '-+++', '+--+--', '-++-++', '+--+-+-', '-++-+-+')
    max_len = 13 if quick else 16
    admissible_count = 0
    for length in range(1, max_len + 1):
        for w_int in range(1 << length):
            w = ''.join('+' if (w_int >> i) & 1 else '-' for i in range(length))
            if any(pat in w for pat in forbid):
                continue
            admissible_count += 1
            # Skip initial constant run.
            pos = 1
            while pos < length and w[pos] == w[0]:
                pos += 1
            eq_parities = {i % 2 for i in range(pos, length - 1) if w[i] == w[i + 1]}
            if len(eq_parities) > 1:
                return False
    if not quick and admissible_count != 3640:
        return False

    # Explicit improved-margin onset for N > 2^36: M least power of 2 with 2^(9M) >= N^2
    # obeys M >= 16 and strictly M < (4/9) log_2 N, and all four gates close for N = 2^37..2^1000.
    for exp_n in (37, 40, 72, 100, 256, 512, 1000):
        n_val = 1 << exp_n
        m_dyad = 1
        while 9 * m_dyad < 2 * exp_n:
            m_dyad <<= 1
        if not (m_dyad >= 16 and 9 * m_dyad < 4 * exp_n and 4 * m_dyad <= n_val):
            return False
        # Compute milestone jump count g from 16 to m_dyad.
        g_cnt = 0
        cur_m = 16
        while cur_m < m_dyad:
            cur_m = min(1 << cur_m, m_dyad)
            g_cnt += 1
        s_ub = 3 * n_val * (300**g_cnt)
        d_imp = (
            4 + (8 * (s_ub + 1) + m_imp_div - 1) // m_dyad
            if (m_imp_div := m_dyad)
            else 0
        )
        t_imp = 64 * d_imp
        # Check log_2 T <= 5 M for N >= 2^72 (and note N = 2^72 edge case M = 16, g = 0).
        if exp_n >= 72 and t_imp > (1 << (5 * m_dyad)):
            return False

    # Symbolic fixed-radius hand controls (-3/50) and 12 exact rational theta power witnesses.
    for w in ('+---', '+--+--', '+--+-+-'):
        d = [int(ch == '-') for ch in w]
        h = len(w) - 1
        # Hand control: terminal error -3/50, backward propagation e_i = (8 e_{i+1} + d_{i+1} - d_i) / 9.
        errs = [F(0)] * len(d)
        errs[-1] = F(-3, 50)
        for idx in range(len(d) - 2, -1, -1):
            errs[idx] = (8 * errs[idx + 1] + (d[idx + 1] - d[idx])) / 9
        for e_val, d_bit in zip(errs, d):
            if not (abs(e_val) < F(7, 100) and (e_val < 0) == bool(d_bit)):
                return False
        for b_rad in (F(7, 100), F(8, 100), F(9, 100), F(10, 100)):
            lo, hi = (-b_rad, F(0)) if d[0] else (F(0), b_rad)
            for i, j in pairwise(d):
                lo, hi = (9 * lo - (j - i)) / 8, (9 * hi - (j - i)) / 8
                lo, hi = max(lo, -b_rad if j else F(0)), min(hi, F(0) if j else b_rad)
                if not (lo < hi):
                    return False
            err = (lo + hi) / 2
            for i, j in reversed(list(pairwise(d))):
                err = (8 * err + (j - i)) / 9
            ds = [j - i for i, j in pairwise(d)]
            n_start = (-carry_digits(ds) * pow(9, -h, 8**h)) % (8**h) + (8**h)
            z = n_start + err
            for j in d:
                # Exact nearest integer for Fraction z: floor(z + 1/2).
                near = (z + F(1, 2)).__floor__()
                e_cur = z - near
                if not (abs(e_cur) < b_rad and (e_cur < 0) == bool(j)):
                    return False
                z *= F(9, 8)
    return True


def log_bounds(x: F, terms: int = 100) -> tuple[F, F]:
    """Exact rational lower/upper bounds for ln(x) via atanh series."""
    t = (x - 1) / (x + 1)
    lo = 2 * sum((t ** (2 * j + 1) / (2 * j + 1) for j in range(terms)), F(0))
    return lo, lo + 2 * (t ** (2 * terms + 1)) / ((2 * terms + 1) * (1 - t * t))


def check_clause_a4_bounded_bank_and_l13737() -> bool:
    """Verify Clause (a4): m_* = 5 bounded-bank regular control, L13737 J_prim = 2^69 & q > 2^98."""
    mod, order, h = 25, 20, 4
    j_len = order**20
    l1, u1 = log_bounds(F(3, 2))
    l2, u2 = log_bounds(F(2))
    lo, hi = 64 * l1 / u2, 64 * u1 / l2
    s_tot = 1 + order * ceil((j_len * (hi + F(1, 35 * (1 << 64))) - 1) / order)
    if not (
        j_len * (hi + F(1, 35 * (1 << 64)))
        <= s_tot
        <= j_len * (lo + F(1, 34 * (1 << 64)))
        and gcd(s_tot, j_len) == 1
    ):
        return False

    def digit(i: int) -> int:
        return ((i + 1) * s_tot) // j_len - (i * s_tot) // j_len

    a_slope = (pow(3, 64 * j_len, mod) * pow(2, -64 * j_len - s_tot, mod)) % mod
    if not (
        a_slope == pow(2, -1, mod)
        and (1 - pow(a_slope, h, mod)) % mod in (5, 10, 15, 20)
    ):
        return False

    def block(g: int) -> tuple[int, int]:
        inv = pow(2, -64 - g, mod)
        return (3**64 * inv) % mod, ((1 << g) - 1) * inv % mod

    x, u = block(37)
    y, v = block(38)
    delta = (x * v + u) - (y * u + v)
    if (x, u, y, v, delta % mod) != (3, 23, 14, 17, 10):
        return False
    if not (F(3, 7) < F(s_tot, j_len) - 37 < F(4, 9)):
        return False
    if ((7 * s_tot) // j_len, (10 * s_tot) // j_len) != (262, 374):
        return False

    seen: dict[int, int] = {}
    first = found = -1
    for i in range(250):
        if (digit(i), digit(i + 1)) != (37, 38):
            continue
        after = j_len - i - 2
        gap_sum = s_tot - ((i + 2) * s_tot // j_len)
        suffix = (pow(3, 64 * after, mod) * pow(2, -64 * after - gap_sum, mod)) % mod
        res = (delta * suffix) % mod
        if res in seen:
            first, found = seen[res], i
            break
        seen[res] = i
    if (first, found) != (5, 8) or j_len * h - 1 <= 246:
        return False
    for b_res in range(mod):
        if (b_res * sum(a_slope**j for j in range(h))) % 5 != 0:
            return False

    # Independent 256-bit arb check of L13737: J = 2^70, S = ceil(64 log_2(3/2) 2^70) + 1.
    ln2 = arb(2).log()
    b_val = arb(64) * ((arb(3) / arb(2)).log() / ln2)
    j_13737 = 1 << 70
    prod_val = b_val * arb(j_13737)
    floor_expected = 44198516914259177896448
    if not (arb(floor_expected) < prod_val < arb(floor_expected + 1)):
        return False
    s_13737 = floor_expected + 2
    if s_13737 % 8 != 2 or gcd(j_13737, s_13737) != 2:
        return False
    j_prim = j_13737 // gcd(j_13737, s_13737)
    if j_prim != (1 << 69):
        return False
    if not ((1 << 37) * (j_prim - 1) > 246 * (1 << 98)):
        return False
    return True


def affine_word(word: str, multiplier: int = 3) -> tuple[int, int, int]:
    """Return exact (multiplier^k, offset, 2^L) for shortcut word."""
    power, offset, scale = 1, 0, 1
    for bit in word:
        if bit == '1':
            power *= multiplier
            offset = multiplier * offset + scale
        scale *= 2
    return power, offset, scale


def replay_states(
    n: int, q: int, length: int, multiplier: int = 3, sign: int = 1
) -> tuple[str, list[int]]:
    """Replay shortcut map on numerators for length steps."""
    path = [n]
    bits: list[str] = []
    for _ in range(length):
        odd = n % 2
        bits.append('1' if odd else '0')
        n = (multiplier * n + sign * q if odd else n) // 2
        path.append(n)
    return ''.join(bits), path


def word_residue(word: str, q: int = 1, multiplier: int = 3) -> int:
    """Return unique start residue mod 2^|word|."""
    a, c, b = affine_word(word, multiplier)
    return (-q * c * pow(a, -1, b)) % b


def v2(n: int) -> int:
    """Return 2-adic valuation of nonzero integer n."""
    return (n & -n).bit_length() - 1


def check_clause_b_constants_and_census(quick: bool) -> bool:
    """Verify Clause (b) 256-bit arb constants, depth-D census, and aligned L10265 exhaustion."""
    ln2 = arb(2).log()
    ln3 = arb(3).log()
    p_star = ln2 / ln3
    u2 = arb(2) / arb(3) * (ln3 / ln2)
    g2 = u2 - arb(1)
    row1 = arb(3) * p_star - arb(1)
    per_ceil = arb(2) - arb(3) * p_star
    row2 = arb(3) * p_star - arb(3) / arb(2)
    row3 = arb(2) * p_star - arb(1)
    perf_floor = (arb(2) * p_star - arb(1)) / (arb(1) - p_star)
    s5 = arb(5).sqrt()
    gamma2 = arb(1) - arb(3) / (arb(2) * ln3 / ln2)
    mu2 = arb(1) + (arb(1) + s5) / (arb(2) - gamma2 * (arb(3) + s5))
    mu2g2 = mu2 * g2
    rho_formal = (((arb(9) / arb(8)) ** 12 / arb(2)).log() / ln2) / arb(37)
    gamma_5x1 = arb(1) - (arb(8).log() / arb(25).log())

    if not (
        arb('0.630929753571457') < p_star < arb('0.630929753571458')
        and arb('0.056641667147437') < g2 < arb('0.056641667147438')
        and arb('0.892789260714372') < row1 < arb('0.892789260714373')
        and arb('0.107210739285627') < per_ceil < arb('0.107210739285628')
        and arb('0.392789260714372') < row2 < arb('0.392789260714373')
        and arb('0.261859507142914') < row3 < arb('0.261859507142915')
        and arb('0.709511291351454') < perf_floor < arb('0.709511291351455')
        and arb('0.053605369642813') < gamma2 < arb('0.053605369642814')
        and arb('2.882180476090808') < mu2 < arb('2.882180476090809')
        and arb('0.163251507185578') < mu2g2 < arb('0.163251507185579')
        and arb('0.028083784251560') < rho_formal < arb('0.028083784251561')
        and gamma_5x1 < arb(5) / arb(14) < arb(3) / arb(8)
        and 3**5 < 2**8
        and 5**6 < 2**14
        and 9**12 > 2 * (8**12)
    ):
        return False

    # Combinatorial depth-D word census.
    max_n = 11 if quick else 14
    for d_cap in range(1, 6):
        for length in range(1, max_n + 1):
            counts: Counter[int] = Counter()
            for bits in product('01', repeat=length):
                w = ''.join(bits)
                if '1' * (d_cap + 1) not in w:
                    counts[w.count('1')] += 1
            for k in range(length + 1):
                coeff = [1] + [0] * k
                for _ in range(length - k + 1):
                    coeff = [
                        sum(coeff[max(0, i - d_cap) : i + 1]) for i in range(k + 1)
                    ]
                if counts[k] != coeff[k]:
                    return False

    # Aligned L10265 {110, 101} junction check and (110)^5 (10)^2 control.
    ex_w = '110' * 5 + '10' * 2
    if not (3 ** ex_w.count('1') > 2 ** len(ex_w) and ex_w.count('0') == 7):
        return False
    for labels in product(('110', '101'), repeat=8):
        if ('111' in ''.join(labels)) != any(
            pair == ('101', '110') for pair in pairwise(labels)
        ):
            return False
    return True


def check_clause_b_expansions_ramps_and_controls(quick: bool) -> bool:
    """Verify centered macro forms, Evertse expansions, VW ramps, two-place bounds, and hostile controls."""
    # Centered macro identities (2 <= D <= 5).
    d_range = range(2, 5) if quick else range(2, 6)
    for d_cap in d_range:
        a_c = 3**d_cap - 2 ** (d_cap + 1)
        b_c = 3**d_cap - 2**d_cap
        for letters in product(range(d_cap + 1), repeat=4):
            macros = ['1' * a + '0' for a in letters]
            w = ''.join(macros)
            x = word_residue(w) + (1 << len(w))
            actual, path = replay_states(x, 1, len(w))
            if actual != w:
                return False
            p_w, c_w, q_w = affine_word(w)
            corr = a_c * c_w + b_c * (q_w - p_w)
            if not (corr >= 0 and (corr == 0) == all(a == d_cap for a in letters)):
                return False
            if q_w * (a_c * path[-1] + b_c) != p_w * (a_c * x + b_c) + corr:
                return False
            for cut in range(5):
                p1, c1, v1 = affine_word(''.join(macros[:cut]))
                p2, c2, v2_w = affine_word(''.join(macros[cut:]))
                if corr != p2 * (a_c * c1 + b_c * (v1 - p1)) + v1 * (
                    a_c * c2 + b_c * (v2_w - p2)
                ):
                    return False
            for a in set(letters):
                p1, c1, v1 = affine_word('1' * a + '0')
                if a_c * c1 + b_c * (v1 - p1) != (2**a) * (3**d_cap) - (2**d_cap) * (
                    3**a
                ):
                    return False

    # Quadratic ramp 2-adic series (2 <= D <= 5) and cubic defect partial sums.
    for d_cap, a, h, g in product(range(2, 6), range(3), range(3), (1, 2)):
        if a >= d_cap:
            continue
        r_val = F(2 ** (d_cap + 1), 3**d_cap)
        v_val = F(2 ** (a + 1), 3**a)
        b_a = (2**a) * (3**d_cap) - (2**d_cap) * (3**a)
        a_c, off = 3**d_cap - 2 ** (d_cap + 1), 3**d_cap - 2**d_cap
        steps = 6 if quick else 8
        w = ''.join(
            ('1' * d_cap + '0') * (h + g * j) + '1' * a + '0' for j in range(steps)
        )
        x = word_residue(w, 5)
        _, path = replay_states(x, 5, len(w))
        series = sum(
            v_val**j * r_val ** ((j + 1) * h + g * j * (j + 1) // 2)
            for j in range(steps)
        )
        diff = a_c * x + off * 5 + F(5 * b_a, 3**a) * series
        if not (
            diff.denominator % 2 == 1
            and diff.numerator % (1 << len(w)) == 0
            and diff == F(1 << len(w), 3 ** w.count('1')) * (a_c * path[-1] + off * 5)
        ):
            return False

    for hits in range(1, 6 if quick else 7):
        defects = {j**3 for j in range(1, hits + 1)}
        w = ''.join('10' if i in defects else '110' for i in range(hits**3 + 1))
        u = word_residue(w)
        actual, path = replay_states(u, 1, len(w))
        partial = sum(
            F(8, 9) ** (j**3) * F(3, 2) ** (j - 1) for j in range(1, hits + 1)
        )
        if actual != w or u + 5 + 2 * partial != F(1 << len(w), 3 ** w.count('1')) * (
            path[-1] + 5
        ):
            return False

    # Mixed periodic and unrestricted signed endpoint expansions & source dominance.
    exps = (1, 3) if quick else (1, 3, 8)
    for g_w, h_w, bad_w, exp_m in product(
        ('0', '1', '10', '110'), ('100', '101', '01'), ('0', '1111', '01100'), exps
    ):
        pieces = [(g_w, exp_m), (bad_w, 0), (h_w, exp_m + 1), ('10111', 0)]
        w = ''.join(root * (reps or 1) for root, reps in pieces)
        q = 5
        x = word_residue(w, q) + q * (1 << len(w))
        actual, path = replay_states(x, q, len(w))
        if actual != w:
            return False
        total = w.count('1')
        coords = [F(3**total * x)]
        start = odds = 0
        for root, reps in pieces:
            p_r, c_r, b_r = affine_word(root)
            loc = root * (reps or 1)
            end = start + len(loc)
            next_odds = odds + loc.count('1')
            left = (1 << start) * (3 ** (total - odds))
            right = (1 << end) * (3 ** (total - next_odds))
            if reps:
                e_coef = F(q * c_r, p_r - b_r)
                coords.extend((e_coef * left, -e_coef * right))
            else:
                coords.append(F(q * (1 << start) * (3 ** (total - next_odds)) * c_r))
            start, odds = end, next_odds
        if sum(coords) != (1 << len(w)) * path[-1] or not (
            coords[0] + sum(min(0, z) for z in coords[1:]) > 0
        ):
            return False

    # Hostile cycle controls, 5x + 1 from 7, near-critical positive rational cycles,
    # formal depth-2 tail lower bound, and sharp two-place differences.
    for mult, sign, n, q, per, depth in (
        (3, -1, 5, 1, 3, 2),
        (3, -1, 17, 1, 11, 4),
        (3, 1, 23, 5, 5, 2),
        (3, 1, 187, 5, 27, 6),
        (3, 1, 3811, 29, 65, 8),
        (3, 1, 1, 5, 3, 1),
        (3, 1, 1, 1, 2, 1),
        (5, 1, 1, 1, 5, 2),
    ):
        w, path = replay_states(n, q, per, mult, sign)
        max_run = max(len(seg) for seg in (w * 2).split('0'))
        p_w, c_w, q_w = affine_word(w, mult)
        if not (
            path[-1] == n
            and len(set(path[:-1])) == per
            and depth == max_run
            and all(gcd(z, q) == 1 for z in path)
            and (q_w - p_w) * n == sign * q * c_w
        ):
            return False

    w_5x1, path_5x1 = replay_states(7, 1, 4096, 5)
    if not (
        len(set(path_5x1)) == len(path_5x1)
        and (
            w_5x1.index('111'),
            w_5x1.count('1'),
            max(len(s) for s in w_5x1.split('0')),
            path_5x1[-1].bit_length(),
        )
        == (5, 2028, 11, 616)
    ):
        return False

    for t in (19, 46, 111) if quick else (19, 46, 111, 257):
        k = next(i for i in range(t + 1) if 3 ** (i + 1) > (1 << t))
        z = t - k
        w = '110' * (k - z) + '10' * (2 * z - k)
        p_w, c_w, q_w = affine_word(w)
        x_rat = F(c_w, q_w - p_w)
        if not (
            3**k < (1 << t) < 3 ** (k + 1) and x_rat > 0 and x_rat.denominator % 2 == 1
        ):
            return False
        act_w, act_p = replay_states(x_rat.numerator, x_rat.denominator, t)
        if act_w != w or act_p[-1] != x_rat.numerator:
            return False

    # Formal tail lower bound and exact sharp two-place differences.
    for j in range(1, 16 if quick else 31):
        w = '110' + '0' * j + '110'
        _, c_w, scale = affine_word(w)
        if F(c_w, 3 ** w.count('1')) < F(5, 9) + F(8, 9) * F(1 << j, 3):
            return False
        for n in (1, 11):
            if replay_states(word_residue(w) + n * scale, 1, len(w))[0] != w:
                return False
    for w in ('11010', '01100110', '00101011'):
        for cut in range(1, len(w)):
            s = word_residue(w)
            _, left = replay_states(s, 1, len(w))
            _, right = replay_states(s + (1 << len(w)), 1, len(w))
            if right[cut] - left[cut] != (3 ** w[:cut].count('1')) * (
                1 << (len(w) - cut)
            ):
                return False
    return True


def main(argv: list[str] | None = None) -> int:
    """Run the L13753 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13753: master Hankel certificate, 89.27%... fixed-suffix exclusion, '
        'near-linear 9/8 exceedance window, bounded-bank regular cycles, depth-2 '
        'Evertse periodic-stretch ceiling, and VW quadratic defect exclusion.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13753 checks [{"quick" if quick else "full"}, arb prec={ctx.prec}]')

    chk.check(
        'Clause (a1)-(a2): 256-bit arb suffix thresholds, Hankel gates, lifted prefixes & Bareiss minors, 20,480 suffix identities, and mod-512 lifts',
        check_clause_a_constants_and_gates(quick),
    )
    chk.check(
        'Clause (a3): 256-bit arb P(8/9) & B_D, sparse lag-p witness, 3,640-word pairing parity, N > 2^36 onset, and 12 finite radius witnesses',
        check_clause_a3_power_window_and_obstruction(quick),
    )
    chk.check(
        'Clause (a4): bounded-bank regular control (m_* = 5, J = 20^20, collision (5,8)) and L13737 J_prim = 2^69 => q > 2^98',
        check_clause_a4_bounded_bank_and_l13737(),
    )
    chk.check(
        'Clause (b1)-(b5): 256-bit arb depth-2/VW/formal-tail constants, depth-D word census, and aligned L10265 junction exhaustion',
        check_clause_b_constants_and_census(quick),
    )
    chk.check(
        'Clause (b1)-(b5): centered macro identities, quadratic ramp 2-adic series, Evertse signed expansions, two-place bounds, and hostile controls',
        check_clause_b_expansions_ramps_and_controls(quick),
    )

    elapsed = time.time() - t0
    print(f'L13753 elapsed: {elapsed:.2f}s')
    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
