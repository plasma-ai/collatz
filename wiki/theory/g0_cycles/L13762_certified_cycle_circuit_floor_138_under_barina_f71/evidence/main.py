#!/usr/bin/env python3
"""Exact integer, Fraction, and 2500-bit flint.arb verification suite for L13762.

Verifies conditional ONLY on Barina (2025) F_71 (x_min >= 2^71) together with
L3, L328, L13760, and L13761 (Pade-free and prime-free growth and exclusion;
zero Hercher Theorem 23, zero unrefereed preprints, no Chebyshev branch):
  1. Scalar guards, L13760 parameter cross-check, and five named Farey brackets
     (p35, p39, p41, p43, p49).
  2. Regeneration of all 40 natural rise rows (widths 2-5, up to 37,351 bits)
     from exact 2-adic congruences (fast subset in --quick mode).
  3. Clause (a): Root cascade K_0 -> R = 91 -> R = 81 -> K_2, explicit marked
     convolution superadditivity at B in {80, 85}, strict .upper()/.lower()
     exclusion of all 45 admissible cell/pair combinations (including 16
     non-primitive pairs, tightest clock margin > 0.53%) covering all
     1 <= m <= 137 simultaneously, plus small-m monotonicity spot checks.
  4. Clause (b): Exact first open relaxation at M = 138 in cell b = 73 with
     coprime pair (N, K) = (325919355854421968365, 205632218873398596256).
"""

from __future__ import annotations

import json
import math
import pathlib
import sys
import time
from fractions import Fraction
from functools import lru_cache

from flint import arb, ctx

from tools import Checker, evidence_parser

L13760_CERT = (
    pathlib.Path(__file__).resolve().parents[2]
    / 'L13760_four_trough_elementary_transport_1425_and_alternating_cut'
    / 'evidence'
    / 'transport1425.json'
)

S_SCALE = 1 << 48
S1 = Fraction(317, 200)
BLOCK = 4
RATE = Fraction(57, 40)
FLOOR = 20000
LOW_F71 = 71

GRID = (0, 25, 40, 50, 60, 70, 80, 90, 100)
WEIGHT_NUMS = (
    1000000,
    1147328,
    1234043,
    1242072,
    1297683,
    1351582,
    1385948,
    1385714,
    1416187,
)
WEIGHTS = tuple(Fraction(w, 10**6) for w in WEIGHT_NUMS)
PMAX = max(WEIGHTS)
PMIN = min(WEIGHTS)
DMAX = max(Fraction(g, 100) / w for g, w in zip(GRID, WEIGHTS))

NATIVE_ROWS: tuple[tuple[int, int, int], ...] = (
    (2, 76, 84),
    (2, 85, 91),
    (2, 220, 226),
    (2, 354, 362),
    (2, 570, 577),
    (3, 134, 144),
)
TWO_24_HEIGHTS: tuple[int, ...] = (
    104,
    179,
    298,
    487,
    786,
    1260,
    2012,
    3204,
    5093,
    8087,
    12832,
)
TWO_28_HEIGHTS: tuple[int, ...] = (2314, 3695, 5875, 9343, 14788, 23464, 37351)
THREE_24_HEIGHTS: tuple[int, ...] = (
    208,
    214,
    340,
    350,
    550,
    566,
    883,
    910,
    1411,
    1455,
    2247,
)
FOUR_ROWS: tuple[tuple[int, int, int], ...] = (
    (4, 80, 100),
    (4, 126, 146),
    (4, 129, 149),
)
FIVE_ROWS: tuple[tuple[int, int, int], ...] = (
    (5, 74, 97),
    (5, 76, 98),
)
ROWS: tuple[tuple[int, int, int], ...] = (
    NATIVE_ROWS
    + tuple((2, n, n + 24) for n in TWO_24_HEIGHTS)
    + tuple((2, n, n + 28) for n in TWO_28_HEIGHTS)
    + tuple((3, n, n + 24) for n in THREE_24_HEIGHTS)
    + FOUR_ROWS
    + FIVE_ROWS
)

ctx.prec = 2500
L2 = arb(2).log()
L3 = arb(3).log()


def require(condition: bool, message: object) -> None:
    """Explicit -O-safe guard raising AssertionError on violation."""
    if not condition:
        raise AssertionError(message)


def ceil_frac(q: Fraction) -> int:
    """Exact integer ceiling of a Fraction."""
    return -(-q.numerator // q.denominator)


def arb_min_upper(a: arb, b: arb) -> arb:
    """Return the strictly smaller upper endpoint of two certified arb upper bounds."""
    ua = a.upper()
    ub = b.upper()
    return ua if bool(ua < ub) else ub


def two_row(n_bits: int, budget: int) -> None:
    """Certify two-run rise row (2, n_bits, budget) via shifted bitmask intersection."""
    delta = budget + 1 - n_bits
    require(delta > 0, 'two-row precision')
    w_bits = 3 * n_bits + delta + 2
    modulus = 1 << w_bits
    adj = pow(modulus % 3, -1, 3)
    inv = 1
    for r in range(1, n_bits + 1):
        inv = (inv + ((-inv * adj) % 3) * modulus) // 3
        a_bits = n_bits - r
        limit = 1 << a_bits
        tail = inv >> a_bits
        high = inv >> max(1, a_bits)
        require(high > 0, 'two-row precision')
        emax = min(2 * n_bits, max(1, a_bits) + (high & -high).bit_length() - 1)
        tail &= (1 << (emax + delta)) - 1
        word = tail & ((1 << delta) - 1)
        for pattern in (word, word + 1):
            hits = (1 << (emax + 1)) - 2
            for bit in range(delta):
                shifted = tail >> bit
                hits &= shifted if ((pattern >> bit) & 1) else ~shifted
                if not hits:
                    break
            while hits:
                lowbit = hits & -hits
                e_val = lowbit.bit_length() - 1
                residue = (inv - (inv << e_val)) & ((1 << (a_bits + delta + e_val)) - 1)
                require(residue > limit, ('two-run failure', n_bits, budget, r, e_val))
                hits -= lowbit


def three_row_direct(n_bits: int, budget: int) -> int:
    """Certify three-run rise row (3, n_bits, budget) directly by iterated 2-adic congruences."""
    w_bits = n_bits + budget + 100
    mod = 1 << w_bits
    mask = mod - 1
    inverses = [1]
    inv3 = pow(3, -1, mod)
    for _ in range(2 * n_bits + 25):
        inverses.append((inverses[-1] * inv3) & mask)

    def high_bit(val: int, a_bits: int) -> int:
        shifted = val >> a_bits
        require(shifted != 0, 'three-row precision')
        return a_bits + (shifted & -shifted).bit_length() - 1

    count = 0
    for r in range(1, n_bits + 1):
        a_bits = max(1, n_bits - r)
        limit = 1 << a_bits
        inv = inverses[r]
        for e_val in range(1, 1 + high_bit(inv, a_bits)):
            x_val = (inv - (inv << e_val)) & mask
            for p_val in range(e_val + 1, 1 + high_bit(x_val, a_bits)):
                c_inv = inverses[r + p_val - e_val]
                y_val = (x_val + (c_inv << p_val)) & mask
                e_rem = max(1, budget + 1 - r - (p_val - e_val))
                qmax = high_bit(y_val, a_bits)
                require(qmax + e_rem <= w_bits, 'three-row word size')
                for q_val in range(p_val + 1, qmax + 1):
                    if (
                        (y_val - (c_inv << q_val)) & ((1 << (q_val + e_rem)) - 1)
                    ) < limit:
                        raise AssertionError(
                            (
                                'three-run failure',
                                n_bits,
                                budget,
                                r,
                                e_val,
                                p_val,
                                q_val,
                            )
                        )
                    count += 1
    return count


def three_row_mitm(n_bits: int, budget: int) -> int:
    """Certify three-run rise row (3, n_bits, budget) via meet-in-the-middle cyclic bucket join."""
    l_len = budget + 1
    size = 1 << 24
    sh = l_len - 24
    mask = (1 << l_len) - 1
    big = 1 << (l_len + n_bits + 2)
    inv = [1]
    adj = pow(big % 3, -1, 3)
    for _ in range(l_len):
        v = inv[-1]
        inv.append((v + ((-v * adj) % 3) * big) // 3)

    def replay(y_val: int) -> None:
        if not 2 <= y_val <= (1 << n_bits) or (y_val & 1):
            return
        x = y_val - 1
        total = 0
        for _ in range(3):
            r = ((x + 1) & (-x - 1)).bit_length() - 1
            total += r
            v = (3**r) * ((x + 1) >> r) - 1
            x = v // (v & -v)
        require(total <= budget, ('MITM three row', n_bits, budget, y_val, total))

    def lows():
        for a in range(1, n_bits + 1):
            z = inv[a] << a
            for e_val in range(1, max(1, n_bits - a)):
                rem = z & ((1 << e_val) - 1)
                lo = (z - (z >> e_val)) & mask
                yield a, e_val, lo, ((1 << n_bits) - rem) >> e_val, rem

    for a in range(1, n_bits + 1):
        e_val = max(1, n_bits - a)
        u_val = inv[a] & ((1 << e_val) - 1)
        replay(u_val << a)

    seen = bytearray(size)
    for _, _, lo, w_span, _ in lows():
        for j in range(lo >> sh, 1 + ((lo + w_span) >> sh)):
            seen[j & (size - 1)] = 1

    hits: dict[int, list[tuple[int, int]]] = {}

    def high(g_val: int, first: int) -> None:
        key = g_val >> sh
        if seen[key]:
            hits.setdefault(key, []).append((g_val, first))

    high(0, l_len)
    for s_idx in range(l_len):
        base_val = (inv[s_idx] << s_idx) & mask
        for e_val in range(1, l_len - s_idx + 1):
            high((base_val - (base_val << e_val)) & mask, s_idx)

    num = 0
    for a, e_val, lo, w_span, rem in lows():
        for j in range(lo >> sh, 1 + ((lo + w_span) >> sh)):
            for g_val, first in hits.get(j & (size - 1), ()):
                z_val = (g_val - lo) & mask
                if a <= first and z_val <= w_span:
                    replay((z_val << e_val) + rem)
                    num += 1
    return num


def four_rows_mitm(rows: list[tuple[int, int]]) -> tuple[int, int]:
    """Certify a batch of four-run rise rows via cyclic bucket join and direct replay."""
    n_max = max(n for n, _ in rows)
    l_len = min(b + 1 for _, b in rows)
    mod = 1 << l_len
    mask = mod - 1
    shift = l_len - 16
    require(l_len > n_max, 'four-row precision')
    inv = [pow(3, -a, 1 << (l_len + 2 * n_max)) for a in range(n_max + l_len + 1)]
    buckets: list[list[tuple[int, int, int, int, int]]] = [[] for _ in range(1 << 16)]
    for a in range(1, n_max + 1):
        for e_val in range(1, 2 * n_max + 1):
            m_mask = (1 << (l_len + e_val)) - 1
            c_val = ((1 << a) * (1 - (1 << e_val)) * inv[a]) & m_mask
            rem = c_val & ((1 << e_val) - 1)
            if rem > (1 << n_max):
                continue
            lo = (-(c_val >> e_val)) & mask
            width = ((1 << n_max) - rem) >> e_val
            for p_idx in range(lo >> shift, 1 + ((lo + width) >> shift)):
                buckets[p_idx & 65535].append((a, e_val, lo, width, rem))

    joins = 0
    keys = 0

    def lookup(g_val: int, first: int) -> None:
        nonlocal joins, keys
        keys += 1
        for a, e_val, lo, w_span, rem in buckets[g_val >> shift]:
            if a > first:
                continue
            z_val = (g_val - lo) & mask
            if z_val > w_span:
                continue
            y_val = (z_val << e_val) + rem
            if y_val < 2 or (y_val & 1):
                continue
            joins += 1
            x = y_val - 1
            total = 0
            for _ in range(4):
                r = ((x + 1) & (-x - 1)).bit_length() - 1
                total += r
                v = (3**r) * ((x + 1) >> r) - 1
                x = v // (v & -v)
            for n_i, b_i in rows:
                if y_val <= (1 << n_i):
                    require(total <= b_i, ('four-row witness', n_i, b_i, y_val, total))

    terms = [
        [(1 << s_i) - (1 << t_i) for t_i in range(l_len + 1)] for s_i in range(l_len)
    ]
    lookup(0, l_len)
    for s_i in range(l_len):
        for t_i in range(s_i + 1, l_len + 1):
            g_val = (terms[s_i][t_i] * inv[s_i]) & mask
            lookup(g_val, s_i)
            for u_i in range(t_i + 1, l_len):
                mult = inv[u_i - t_i + s_i]
                for v_i in range(u_i + 1, l_len + 1):
                    lookup((g_val + terms[u_i][v_i] * mult) & mask, s_i)
    return keys, joins


def five_rows_mitm(rows: list[tuple[int, int]]) -> int:
    """Certify a batch of five-run rise rows via two-gap deletion and cyclic bucket join."""
    n_max = max(n for n, _ in rows)
    l_len = min(b + 1 for _, b in rows)
    bound = 1 << n_max
    mask = (1 << l_len) - 1
    bits = 24
    size = 1 << bits
    sh = l_len - bits
    inv = [pow(3, -a, 1 << (l_len + n_max)) for a in range(n_max + l_len + 1)]

    def replay(y_val: int) -> None:
        if not 2 <= y_val <= bound or (y_val & 1):
            return
        x = y_val - 1
        total = 0
        for _ in range(5):
            r = ((x + 1) & (-x - 1)).bit_length() - 1
            total += r
            v = (3**r) * ((x + 1) >> r) - 1
            x = v // (v & -v)
        for n_i, b_i in rows:
            if y_val <= (1 << n_i):
                require(total <= b_i, ('five-row witness', n_i, b_i, y_val, total))

    def unique(c_val: int) -> None:
        y_val = c_val & (bound - 1)
        replay(y_val or bound)

    def lows(first: bool):
        if first:
            unique(0)
        for a in range(1, n_max):
            v = inv[a] << a
            if first:
                unique(v - (v << (n_max - a)))
            for e_val in range(1, n_max - a):
                c0 = v - (v << e_val)
                if first:
                    unique(c0)
                for s_i in range(a + 1, n_max - e_val):
                    v2 = inv[s_i] << (s_i + e_val)
                    z = c0 + v2
                    if first:
                        unique(z - (v2 << (n_max - e_val - s_i)))
                    for f_val in range(1, n_max - e_val - s_i):
                        gap = e_val + f_val
                        c_val = z - (v2 << f_val)
                        rem = c_val & ((1 << gap) - 1)
                        yield (
                            s_i,
                            gap,
                            (-(c_val >> gap)) & mask,
                            (bound - rem) >> gap,
                            rem,
                        )

    seen = bytearray(size)
    for _, _, lo, w_span, _ in lows(True):
        for p_idx in range(lo >> sh, 1 + ((lo + w_span) >> sh)):
            seen[p_idx & (size - 1)] = 1

    hits: dict[int, list[tuple[int, int]]] = {}

    def high(g_val: int, first: int) -> None:
        p_idx = g_val >> sh
        if seen[p_idx]:
            hits.setdefault(p_idx, []).append((g_val, first))

    high(0, l_len)
    for s_i in range(l_len):
        v1 = (inv[s_i] << s_i) & mask
        for t_i in range(s_i + 1, l_len + 1):
            g_val = (v1 - (v1 << (t_i - s_i))) & mask
            high(g_val, s_i)
            for u_i in range(t_i + 1, l_len):
                v2 = (inv[u_i - t_i + s_i] << u_i) & mask
                for f_i in range(1, l_len - u_i + 1):
                    high((g_val + v2 - (v2 << f_i)) & mask, s_i)

    joins = 0
    for a, gap, lo, w_span, rem in lows(False):
        for p_idx in range(lo >> sh, 1 + ((lo + w_span) >> sh)):
            for g_val, first in hits.get(p_idx & (size - 1), ()):
                z_val = (g_val - lo) & mask
                if a <= first and z_val <= w_span:
                    replay((z_val << gap) + rem)
                    joins += 1
    return joins


@lru_cache(None)
def profile(root: int, cap: int, low: int = LOW_F71) -> tuple[list[int], list[int]]:
    """Compute certified height (scale 2^-48) and odd-depth ceilings from H_0 <= root."""
    heights: list[int] = []
    pot: list[int] = []
    depth: list[int] = []
    for j in range(cap):
        h = root * S_SCALE if j == 0 else ceil_frac(S1 * heights[-1])
        for width, n_bits, budget in ROWS:
            if j >= width and heights[j - width] <= n_bits * S_SCALE:
                h = min(
                    h,
                    heights[j - width]
                    + ceil_frac((S1 - 1) * budget * S_SCALE)
                    - width * S_SCALE
                    + ceil_frac(Fraction(2 * width * S_SCALE, 1 << low)),
                )
        p_val = ceil_frac(PMAX * h)
        if j >= BLOCK:
            p_val = min(
                p_val, ceil_frac(RATE**BLOCK * max(pot[j - BLOCK], FLOOR * S_SCALE))
            )
            h = min(h, ceil_frac(p_val / PMIN))
        depth.append(min(h // S_SCALE, (Fraction(p_val, S_SCALE) * DMAX).__floor__()))
        pot.append(p_val)
        heights.append(h)
    return heights, depth


def gap_for(k_cap: int) -> tuple[arb, tuple[int, int]]:
    """Compute unimodular Farey neighbors of log_2 3 with denominators <= k_cap."""
    a, b, c, d = 1, 1, 2, 1
    while b + d <= k_cap:
        p, q = a + c, b + d
        delta = p * L2 - q * L3
        if bool(delta.lower() > arb(0)):
            c, d = p, q
        else:
            require(bool(delta.upper() < arb(0)), 'ambiguous Farey bracket')
            a, b = p, q
    require(
        c * b - a * d == 1
        and bool((a * L2 - b * L3).upper() < arb(0))
        and bool((c * L2 - d * L3).lower() > arb(0)),
        'Farey unimodular bracket',
    )
    return c * L2 - d * L3, (d, b)


@lru_cache(None)
def marked_convolution(mark_b: int, m_cap: int, low: int = LOW_F71) -> list[int]:
    """Compute certified superadditive marked-population ceiling C_B(0..M)."""
    ds = profile(mark_b, m_cap + 1, low)[1]
    d_pref = [0]
    for x in ds[1:]:
        d_pref.append(d_pref[-1] + x)
    c_conv = [0]
    for n_val in range(1, m_cap + 1):
        c_conv.append(max(d_pref[j] + c_conv[n_val - j] for j in range(1, n_val + 1)))
    require(
        all(c_conv[t + 1] - c_conv[t] >= mark_b for t in range(m_cap)),
        'marked monotonicity',
    )
    return c_conv


def actual_root_trace(
    m_cap: int, low: int = LOW_F71
) -> tuple[int, int, int, list[tuple[int, int]]]:
    """Cascade L328 + L13760 initial budget and return (K0, K_final, R_final, trace)."""
    require(
        m_cap <= 1850
        and 5 * FLOOR * (RATE**m_cap) < (1 << 1000)
        and FLOOR > 8 + 15 * 1000,
        'Rhin bootstrap',
    )
    k0 = ceil_frac(5 * FLOOR * (RATE**m_cap))
    k_val = k0
    r_val = 1060
    trace: list[tuple[int, int]] = []
    for _ in range(24):
        gap, _ = gap_for(k_val)
        r_val = next(
            i
            for i in range(low, 1060)
            if bool(((1 << i) - 1) * gap.lower() > arb(m_cap))
        )
        new_k = sum(profile(r_val, m_cap, low)[1])
        trace.append((r_val, new_k))
        if new_k >= k_val:
            break
        k_val = new_k
    return k0, k_val, r_val, trace


def lattice_pairs(k_cap: int, m_cap: int, b_cell: int):
    """Yield all (N, K, Lambda) lattice pairs with 1 <= K <= k_cap and 0 < Lambda < M / 2^b."""
    _, (qu, ql) = gap_for(k_cap)
    pu = int((qu * L3 / L2).ceil().unique_fmpz())
    pl = int((ql * L3 / L2).floor().unique_fmpz())
    require(pu * ql - pl * qu == 1, 'spectrum unimodular basis')
    amax = int(
        (ql * m_cap / ((1 << b_cell) * L2) + k_cap * (ql * L3 / L2 - pl))
        .upper()
        .floor()
        .unique_fmpz()
    )
    for a_idx in range(1, amax + 1):
        for t_idx in range(-((a_idx * qu - 1) // ql), 1 + (k_cap - a_idx * qu) // ql):
            n_val = a_idx * pu + t_idx * pl
            k_val = a_idx * qu + t_idx * ql
            lam = n_val * L2 - k_val * L3
            if bool(lam.lower() > arb(m_cap) / (1 << b_cell)) or bool(
                lam.upper() < arb(0)
            ):
                continue
            require(bool(lam.lower() > arb(0)), 'spectrum positive gap')
            yield n_val, k_val, lam


def spectrum_sweep_f71(
    m_cap: int, low: int = LOW_F71
) -> tuple[bool, dict[str, object]]:
    """Exclude all 1 <= m <= m_cap under F_71 using explicit .upper()/.lower() ball endpoints."""
    k0, k_val, r_val, trace = actual_root_trace(m_cap, low)
    stats = [0, 0, 0, 0]
    nonprim = 0
    min_rel_margin = arb(10**9)
    for b_cell in range(low, r_val):
        cap = min(k_val, sum(profile(b_cell + 1, m_cap, low)[1]))
        for n_pair, k_pair, gap in lattice_pairs(cap, m_cap, b_cell):
            stats[0] += 1
            if math.gcd(n_pair, k_pair) > 1:
                nonprim += 1
            mass = 1 - (arb(2) / 3) ** min(k_pair, 128)
            if bool((gap * (1 << (b_cell + 1))).upper() < mass.lower()):
                stats[1] += 1
                continue
            require(bool(mass.lower() > gap.upper()), 'positive reciprocal denominator')
            inv_ub = arb_min_upper(arb(1) / (1 << b_cell), gap / (mass - gap))
            eliminated = False
            qclock_ub = (arb(m_cap) * inv_ub).upper()
            last_ub = inv_ub
            for mark_b in range(b_cell + 1, b_cell + 38):
                weight = arb(1) / (1 << mark_b)
                if not bool(last_ub > weight.upper()):
                    continue
                cv = marked_convolution(mark_b, m_cap, low)
                if mark_b + cv[m_cap - 1] < k_pair:
                    eliminated = True
                else:
                    left = 0
                    right = m_cap - 1
                    while left < right:
                        mid = (left + right) // 2
                        if (m_cap - mid) * mark_b + cv[mid] >= k_pair:
                            right = mid
                        else:
                            left = mid + 1
                    qclock_ub = (qclock_ub - left * (last_ub - weight)).upper()
                    last_ub = weight.upper()
                    if bool(qclock_ub < gap.lower()):
                        rel_lo = ((gap.lower() - qclock_ub) / gap.lower()).lower()
                        if bool(rel_lo < min_rel_margin):
                            min_rel_margin = rel_lo
                        eliminated = True
                if eliminated:
                    stats[2] += 1
                    break
            if not eliminated:
                stats[3] += 1
                return False, {
                    'k0': k0,
                    'k_final': k_val,
                    'r_final': r_val,
                    'trace': trace,
                    'stats': stats,
                    'open': (b_cell, n_pair, k_pair),
                }
    return True, {
        'k0': k0,
        'k_final': k_val,
        'r_final': r_val,
        'trace': trace,
        'stats': stats,
        'nonprim': nonprim,
        'min_rel_margin': min_rel_margin,
    }


def check_scalars_and_brackets(chk: Checker) -> None:
    """Verify L328 conversion, L13760 consistency, and the five named Farey brackets."""
    theta = L3 / L2
    ok = True
    if not L13760_CERT.is_file():
        ok = False
    else:
        cert = json.loads(L13760_CERT.read_text(encoding='utf-8'))
        if (
            tuple(cert.get('grid', ())) != GRID
            or tuple(cert.get('w', ())) != WEIGHT_NUMS
        ):
            ok = False

    if not (
        bool(arb(79) / 50 < theta)
        and bool(theta < arb(8) / 5)
        and bool(theta - arb(79) / 50 > arb(1) / 205)
        and bool(arb(8) / 5 - theta > arb(1) / 205)
        and bool((arb(8) / 5) ** 133 * (L2**10) < arb(360) ** 10)
        and bool(120 / L2 + 1 < 256)
        and bool(15 / L2 < FLOOR)
        and PMAX * (S1 / RATE) ** 3 / (RATE - 1) < 5
    ):
        ok = False

    named = (
        ('p35', 4_640_282_259_296_926_456),
        ('p39', 77_692_117_359_936_589_403),
        ('p41', 205_632_218_873_398_596_256),
        ('p43', 7_941_964_418_702_608_664_581),
        (
            'p49',
            171_940_427_682_738_454_384_974_395 + 3_473_229_337_418_774_934_657_366,
        ),
    )
    for _, limit in named:
        gap, (qu, ql) = gap_for(limit - 1)
        if qu + ql != limit or not bool(gap.lower() > arb(0)):
            ok = False

    chk.check(
        'Scalar guards, L13760 parameter match, and five named Farey brackets (p35, p39, p41, p43, p49)',
        ok,
    )


def check_rise_rows(chk: Checker, quick: bool) -> None:
    """Regenerate and certify all 40 natural rise rows (fast subset in --quick mode)."""
    if quick:
        checked = 0
        for d, n_bits, budget in NATIVE_ROWS[:5]:
            require(d == 2, 'quick subset')
            two_row(n_bits, budget)
            checked += 1
        four_rows_mitm([(80, 100)])
        checked += 1
        chk.check(
            f'Rise-row congruence subset ({checked}/40 rows in --quick mode)',
            checked == 6,
        )
        return

    count = 0
    for d, n_bits, budget in ROWS:
        if d == 2:
            two_row(n_bits, budget)
            count += 1
        elif d == 3 and (n_bits, budget) == (134, 144):
            three_row_direct(n_bits, budget)
            count += 1
        elif d == 3:
            three_row_mitm(n_bits, budget)
            count += 1
        elif d == 4 and n_bits == 80:
            four_rows_mitm([(80, 100)])
            count += 1
        elif d == 4 and n_bits == 126:
            batch4 = [(a, b) for dd, a, b in ROWS if dd == 4 and a > 80]
            four_rows_mitm(batch4)
            count += len(batch4)
        elif d == 4 and n_bits == 129:
            continue
        elif d == 5 and n_bits == 74:
            batch5 = [(a, b) for dd, a, b in ROWS if dd == 5]
            five_rows_mitm(batch5)
            count += len(batch5)
        elif d == 5 and n_bits == 76:
            continue
        else:
            raise ValueError(('unsupported width', d))

    chk.check(
        f'All {count} natural rise rows (widths 2-5, up to 37,351 bits) regenerated from congruences',
        count == 40 and len(ROWS) == 40,
    )


def check_m138_and_frontier(chk: Checker) -> None:
    """Verify Clause (a) m >= 138 exclusion and Clause (b) M = 138 open frontier."""
    m_cap = 137

    # Explicit superadditivity verification for marked convolutions at B = 80 and B = 85.
    ok_conv = True
    for mark_b in (80, 85):
        cv = marked_convolution(mark_b, m_cap, LOW_F71)
        prefix = [0]
        for depth in profile(mark_b, m_cap + 1, LOW_F71)[1][1:]:
            prefix.append(prefix[-1] + depth)
        for n_idx in range(m_cap + 1):
            for a_idx in range(1, n_idx + 1):
                if prefix[a_idx] + cv[n_idx - a_idx] > cv[n_idx]:
                    ok_conv = False
                    break
            if not ok_conv:
                break
    chk.check(
        'Clause (a) marked-population convolution superadditivity at B in {80, 85}',
        ok_conv,
    )

    ok_137, info_137 = spectrum_sweep_f71(m_cap, LOW_F71)
    trace_137 = info_137['trace']
    ok_cascade = (
        ok_137
        and info_137['k0'] == 118_205_154_562_059_262_182_597_424
        and isinstance(trace_137, list)
        and [r for r, _ in trace_137[:2]] == [91, 81]
        and trace_137[0][1] == 1_135_071_822_937_691_499_741
        and info_137['k_final'] == 1_134_879_162_296_603_674_218
        and info_137['r_final'] == 81
        and info_137['stats'] == [45, 0, 45, 0]
        and info_137['nonprim'] == 16
        and bool(info_137['min_rel_margin'] > arb(53) / 10_000)
    )
    chk.check(
        'Clause (a) root cascade K_0 -> 91 -> 81 and strict exclusion of all 45 cell/pair combinations (16 non-primitive, margin > 0.53%) for 1 <= m <= 137',
        ok_cascade,
    )

    # Small-m monotonicity spot checks.
    ok_small = True
    for m_small in (1, 2, 10, 59, 100):
        passed_s, _ = spectrum_sweep_f71(m_small, LOW_F71)
        if not passed_s:
            ok_small = False
            break
    chk.check(
        'Clause (a) small-m explicit sweeps (m in {1, 2, 10, 59, 100} under F_71)',
        ok_small,
    )

    # Clause (b): M = 138 first open relaxation at (73, p41).
    ok_138, info_138 = spectrum_sweep_f71(m_cap + 1, LOW_F71)
    open_pair = info_138.get('open')
    ok_frontier = (
        not ok_138
        and open_pair == (73, 325_919_355_854_421_968_365, 205_632_218_873_398_596_256)
        and math.gcd(325_919_355_854_421_968_365, 205_632_218_873_398_596_256) == 1
    )
    chk.check(
        'Clause (b) exact M = 138 first open relaxation at b = 73, (N, K) = (325919355854421968365, 205632218873398596256) (p41, coprime)',
        ok_frontier,
    )


def main(argv: list[str] | None = None) -> int:
    """Run the L13762 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13762: certified m >= 138 under Barina F_71 + Rhin L328 alone, 40 rise rows, 45-pair exclusion, and M = 138 open frontier (73, p41).'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.monotonic()
    print(f'L13762 checks [{"quick" if quick else "full"}]')

    check_scalars_and_brackets(chk)
    check_rise_rows(chk, quick=quick)
    check_m138_and_frontier(chk)

    print(f'Completed in {time.monotonic() - t0:.2f}s')
    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
