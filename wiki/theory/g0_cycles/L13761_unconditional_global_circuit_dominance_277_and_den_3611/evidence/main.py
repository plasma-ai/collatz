#!/usr/bin/env python3
"""Exact integer, Fraction, and 2500-bit flint.arb verification suite for L13761.

Verifies unconditionally from L3, L328, and L13760 alone:
  1. Scalar guards: L328 conversion bounds, 3 ln 2 > 2, 720 / ln 2 < 2^11,
     theta + 1/(3 W ln 2) < 2, geometric sum constant < 5, 1/ln(57/40) > 2.82348,
     2.77 ln(theta) > 1, and L13760 transport grid/weight consistency.
  2. Clause (a): Mod-2^15 affine descent sieve through W = 1,450,000,000
     (1,296 surviving odd residues, 57,348,629 seeds in [3, W]).
  3. Clause (b): Exhaustive scan 1 <= k < 2,000,000 yielding 403 coprime cells,
     first and tightest (125743, 79335) with packing multiplicity g <= 120,686,
     linear DEN > 3,611 (tail > 9,408) and conductor F_1 > (2N)^3610 (tail > 9,300).
  4. Clause (c): All 40 natural rise rows (widths 2-5, heights through 37,351 bits)
     regenerated from exact 2-adic congruences.
  5. Clause (d): Unconditional m >= 60 (via W > 2^30), universal m > 2.77 ln K
     over [60, 1850] (tightest 2.774174... at m = 395) and infinite tail m >= 1851,
     implying ln K < m ln(log_2 3) universally, plus m > 2.82 ln K - O(1).
  6. Clause (e): Bounded even gaps (b_i in {1, 2}) forcing max d_i / K < 0.261395
     using explicit .upper() ball comparisons across all 14 dyadic intervals + tail.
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
W_FLOOR = 1_450_000_000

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
    """Return the smaller upper endpoint of two certified arb upper bounds."""
    ua = a.upper()
    ub = b.upper()
    return ua if bool(ua < ub) else ub


def arb_max_upper(a: arb, b: arb) -> arb:
    """Return a certified upper bound on max(a, b) via explicit upper endpoints."""
    ua = a.upper()
    ub = b.upper()
    return ua if bool(ua >= ub) else ub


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
def profile(root: int, cap: int, low: int) -> tuple[list[int], list[int]]:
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
def marked_convolution(mark_b: int, m_cap: int, low: int) -> list[int]:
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


def actual_root(m_cap: int, low: int) -> tuple[int, int]:
    """Cascade L328 + L13760 initial odd-step budget via Farey gaps and profiles."""
    require(
        m_cap <= 1850
        and 5 * FLOOR * (RATE**m_cap) < (1 << 1000)
        and FLOOR > 8 + 15 * 1000,
        'Rhin bootstrap',
    )
    k_val = ceil_frac(5 * FLOOR * (RATE**m_cap))
    r_val = 1060
    for _ in range(24):
        gap, _ = gap_for(k_val)
        r_val = next(
            i
            for i in range(low, 1060)
            if bool(((1 << i) - 1) * gap.lower() > arb(m_cap))
        )
        new_k = sum(profile(r_val, m_cap, low)[1])
        if new_k >= k_val:
            break
        k_val = new_k
    return k_val, r_val


def lattice_pairs(k_cap: int, m_cap: int, b_cell: int):
    """Yield all (K, Lambda) integer lattice pairs with 1 <= K <= k_cap and 0 < Lambda < M / 2^b."""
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
            k_val = a_idx * qu + t_idx * ql
            lam = (a_idx * pu + t_idx * pl) * L2 - k_val * L3
            if bool(lam.lower() > arb(m_cap) / (1 << b_cell)) or bool(
                lam.upper() < arb(0)
            ):
                continue
            require(bool(lam.lower() > arb(0)), 'spectrum positive gap')
            yield k_val, lam


def spectrum_sweep_unconditional(m_cap: int, low: int = 30) -> tuple[bool, list[int]]:
    """Exclude all 1 <= m <= m_cap using explicit .upper()/.lower() ball endpoints."""
    k_val, r_val = actual_root(m_cap, low)
    stats = [0, 0, 0, 0]
    for b_cell in range(low, r_val):
        cap = min(k_val, sum(profile(b_cell + 1, m_cap, low)[1]))
        for k_pair, gap in lattice_pairs(cap, m_cap, b_cell):
            stats[0] += 1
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
                        eliminated = True
                if eliminated:
                    stats[2] += 1
                    break
            if not eliminated:
                stats[3] += 1
                return False, stats
    return True, stats


def check_scalars_and_consistency(chk: Checker) -> None:
    """Verify explicit scalar guards (including hostile-audit additions) and L13760 consistency."""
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
        and bool((arb(1) / (arb(57) / 40).log()).lower() > arb(282348) / 100000)
        and bool((arb(277) / 100 * theta.log()).lower() > arb(1))
        # Explicit hostile-audit guards:
        and bool((3 * L2).lower() > arb(2))
        and bool((720 / L2).upper() < arb(1 << 11))
        and bool((theta + arb(1) / (3 * W_FLOOR * L2)).upper() < arb(2))
        and W_FLOOR > (1 << 30)
    ):
        ok = False

    chk.check(
        'Scalar guards (L328 conversion, 3 ln 2 > 2, 720/ln 2 < 2^11, theta + 1/(3 W ln 2) < 2, L13760 parameter match)',
        ok,
    )


def check_clause_a_descent(chk: Checker, quick: bool) -> None:
    """Verify Clause (a): mod-2^15 affine descent through W = 1,450,000,000."""
    s_bits = 15
    modulus = 1 << s_bits
    mask = modulus - 1
    table: list[tuple[int, int]] = []
    survivors: list[int] = []
    for t in range(modulus):
        v = t
        a_pow = 1
        covered = False
        for j in range(1, s_bits + 1):
            if v & 1:
                v = (3 * v + 1) // 2
                a_pow *= 3
            else:
                v //= 2
            if a_pow <= (1 << j) and v < t:
                covered = True
        table.append((a_pow, v))
        if (t & 1) and not covered:
            survivors.append(t)

    expected_seeds = sum(1 + (W_FLOOR - t) // modulus - int(t == 1) for t in survivors)
    ok = len(survivors) == 1296 and expected_seeds == 57_348_629

    if ok and not quick:
        count = 0
        for t in survivors:
            a_pow, v = table[t]
            for q in range(int(t == 1), 1 + (W_FLOOR - t) // modulus):
                x = q * modulus + t
                y = a_pow * q + v
                while y >= x:
                    a_step, d_step = table[y & mask]
                    y = a_step * (y >> s_bits) + d_step
                if not (1 <= y < x):
                    ok = False
                    break
                count += 1
            if not ok:
                break
        if count != 57_348_629:
            ok = False
    elif ok:
        # Quick mode: verify boundary seeds directly across the range.
        for x_edge in (
            3,
            5,
            7,
            27,
            32767,
            32769,
            W_FLOOR - 5,
            W_FLOOR - 3,
            W_FLOOR - 1,
        ):
            y = x_edge
            while y >= x_edge:
                a_step, d_step = table[y & mask]
                y = a_step * (y >> s_bits) + d_step
            if not (1 <= y < x_edge):
                ok = False
                break

    mode_str = (
        'all 57,348,629 seeds iterated'
        if not quick
        else 'table + counts + boundary seeds'
    )
    chk.check(
        f'Clause (a) mod-2^15 descent to W = 1,450,000,000 (1,296 survivors, 57,348,629 seeds; {mode_str})',
        ok,
    )


def check_clause_b_den_and_conductor(chk: Checker) -> None:
    """Verify Clause (b): all 403 reduced cells, DEN > 3,611, conductor > 3,610, and tail > 9,408."""
    limit = 2_000_000
    s128 = 1 << 128
    th = int((s128 * L3 / L2).floor().unique_fmpz())
    cells = 0
    best_den = 10**9
    best_cond = 10**9
    first_cell: tuple[int, int] | None = None
    tight_cell: tuple[int, int, int] | None = None
    ok = True

    for k_val in range(1, limit):
        p_val = (k_val * th) // s128 + 1
        if not (k_val * (th + 1) < p_val * s128):
            ok = False
            break
        if (p_val * s128 - k_val * (th + 1)) * 2 * W_FLOOR >= k_val * s128:
            continue
        if math.gcd(p_val, k_val) > 1:
            continue
        dl = p_val * L2 - k_val * L3
        if bool((3 * W_FLOOR * dl).lower() >= arb(k_val)):
            continue
        require(bool(dl.lower() > arb(0)), 'positive phase gap')
        cells += 1
        if first_cell is None:
            first_cell = (p_val, k_val)

        def excluded(g_val: int, dl_cur: arb = dl, k_cur: int = k_val) -> bool:
            lhs = (g_val * dl_cur).lower()
            rhs = (
                arb(1) / (3 * W_FLOOR)
                + (1 + arb(2 * g_val * k_cur) / W_FLOOR).log() / 6
            ).upper()
            return bool(lhs > rhs)

        g_hi = 1
        while not excluded(g_hi):
            g_hi *= 2
        g_lo = 0
        while g_hi - g_lo > 1:
            mid = (g_lo + g_hi) // 2
            if excluded(mid):
                g_hi = mid
            else:
                g_lo = mid
        g_ub = g_hi - 1
        if g_ub < 1:
            ok = False
            break

        ratio_lo = (arb(p_val) * L2 / arb(2 * g_ub * p_val).log()).lower()
        fratio_lo = (
            (p_val * L2 + (1 - (-dl).exp()).log()) / arb(2 * g_ub * p_val).log()
        ).lower()
        if not (bool(ratio_lo > arb(3611)) and bool(fratio_lo > arb(3610))):
            ok = False
            break
        floor_den = int(ratio_lo.floor().unique_fmpz())
        floor_cond = int(fratio_lo.floor().unique_fmpz())
        best_cond = min(best_cond, floor_cond)
        if floor_den < best_den:
            best_den = floor_den
            tight_cell = (p_val, k_val, g_ub)

    tail_den = (arb(limit) * L3 / L2 / (2 + 16 * arb(limit).log() / L2)).lower()
    tail_cond = (
        (arb(limit) * L3 / L2 - 11 - 14 * arb(limit).log() / L2)
        / (2 + 16 * arb(limit).log() / L2)
    ).lower()
    tail_mult_ok = bool(
        (arb(limit) ** (arb(17) / 10)).lower()
        > (360 / L2 * (arb(2).log() + 16 * arb(limit).log())).upper()
    )

    if not (
        ok
        and cells == 403
        and first_cell == (125743, 79335)
        and tight_cell == (125743, 79335, 120686)
        and best_den == 3611
        and best_cond == 3610
        and tail_mult_ok
        and bool(tail_den > arb(9408))
        and bool(tail_cond > arb(9300))
    ):
        ok = False

    chk.check(
        f'Clause (b) 403 reduced cells, first/tight {tight_cell}, DEN > 3611 (tail > 9408), conductor > 3610 (tail > 9300)',
        ok,
    )


def check_clause_c_rise_rows(chk: Checker, quick: bool) -> None:
    """Verify Clause (c): all 40 natural rise rows regenerated from congruences."""
    if quick:
        checked = 0
        for d, n_bits, budget in NATIVE_ROWS[:5]:
            require(d == 2, 'quick subset')
            two_row(n_bits, budget)
            checked += 1
        four_rows_mitm([(80, 100)])
        checked += 1
        chk.check(
            f'Clause (c) rise-row congruence subset ({checked}/40 rows in --quick mode)',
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
        f'Clause (c) all {count} natural rise rows (widths 2-5, up to 37,351 bits) regenerated from congruences',
        count == 40 and len(ROWS) == 40,
    )


def check_clause_d_global_dominance(chk: Checker) -> None:
    """Verify Clause (d): unconditional m >= 60, universal m > 2.77 ln K, and tail m >= 1851."""
    ok_m60, stats_59 = spectrum_sweep_unconditional(59, low=30)
    chk.check(
        f'Clause (d1) unconditional circuit floor m >= 60 via W > 2^30 (spectrum counts {stats_59})',
        ok_m60 and stats_59[3] == 0,
    )

    c_val = arb(277) / 100
    start = 60
    min_scaled = 10**9
    min_m = -1
    ok_dom = True
    while start <= 1850:
        hi = min(1850, start + max(1, start // 40))
        k_blk, r_blk = actual_root(hi, 30)
        ds = profile(r_blk, hi, 30)[1]
        for m_val in range(start, hi + 1):
            k_ub = min(k_blk, sum(ds[:m_val]))
            ratio_lo = (arb(m_val) / arb(k_ub).log()).lower()
            if not bool(ratio_lo > c_val.upper()):
                ok_dom = False
                break
            scaled = int((10**6 * ratio_lo).floor().unique_fmpz())
            if scaled < min_scaled:
                min_scaled = scaled
                min_m = m_val
        if not ok_dom:
            break
        start = hi + 1

    s_tail = arb(1) / c_val - (arb(57) / 40).log()
    ok_tail = (
        bool(s_tail.lower() > arb(0))
        and bool((s_tail * 1850).lower() > arb(1))
        and bool((s_tail * 1850).exp().lower() > (5 * arb(FLOOR)).upper())
        and bool(
            (s_tail * 1850).exp().lower()
            > (5 * (8 + 15 * arb(1850) / (c_val * L2))).upper()
        )
    )
    chk.check(
        f'Clause (d2)-(d3) universal m > 2.77 ln K (min {min_scaled / 10**6:.6f} at m={min_m}, tail m >= 1851, ln K < m ln(log_2 3))',
        ok_dom and ok_tail and min_m == 395 and min_scaled == 2_774_174,
    )


def check_clause_e_bounded_even_gaps(chk: Checker) -> None:
    """Verify Clause (e): max d_i / K < 0.261395 under b_i in {1, 2} with explicit .upper()."""
    hratio_ub = ((8 + 15 * 30) / arb(1 << 30)).upper()
    low_k = 79335
    for b_exp in range(17, 31):
        upper_k = 1 << b_exp
        gap, _ = gap_for(upper_k)
        piece_ub = ((1 + arb(upper_k) / (3 * gap)).log() / (L2 * low_k)).upper()
        hratio_ub = arb_max_upper(hratio_ub, piece_ub)
        low_k = upper_k
    theta = L3 / L2
    beta = theta - 1
    frac_ub = (
        (beta / theta) * (1 - beta / 2 + arb(1) / 79335) + hratio_ub / theta
    ).upper()
    ok = bool(frac_ub < (arb(261395) / 1_000_000).lower())
    chk.check(
        'Clause (e) bounded even gaps (b_i in {1, 2}): max d_i / K < 0.261395 (explicit .upper() across 14 dyadic bands + tail)',
        ok,
    )


def main(argv: list[str] | None = None) -> int:
    """Run the L13761 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13761: unconditional state floor 1.45e9, reduced cell (125743, 79335), DEN > 3,611, conductor > 3,610, 40 rise rows, universal m > 2.77 ln K, and bounded-even-gap < 0.261395.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.monotonic()
    print(f'L13761 checks [{"quick" if quick else "full"}]')

    check_scalars_and_consistency(chk)
    check_clause_a_descent(chk, quick=quick)
    check_clause_b_den_and_conductor(chk)
    check_clause_c_rise_rows(chk, quick=quick)
    check_clause_d_global_dominance(chk)
    check_clause_e_bounded_even_gaps(chk)

    print(f'Completed in {time.monotonic() - t0:.2f}s')
    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
