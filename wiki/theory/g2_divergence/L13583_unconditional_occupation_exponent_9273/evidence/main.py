#!/usr/bin/env python3
"""Certified unconditional occupation-exponent bound for L13583.

Applies L13533 clauses (b) and (c) with:
  - block length b = 80 = lcm(8, 16, 20),
  - finite orders K = (2, 3, 4, 5, 6, 8, 10, 12, 16, 20, 24, 32),
  - horizon L = 87/50 = 1.74 (budget g_L = 2*(1 - 1/L) = 74/87),
  - threshold density p_0 = 63092/100000 = 15773/25000 (alpha * p_0 < 1),
  - tilt menu Z = Z_8 U Z_16 U Z_20 (329 + 61 + 6 tilts).

Every step of the numerical certification is exact or rigorously enclosed:
  1. Correlation polynomials T_{b'}[d, m] = #{x mod 2^{b'} : a(x) + a(x+d) = m}
     are computed in exact integer arithmetic via flint.nmod_poly modulo the
     prime P = 998244353 > 2^20 (zero rounding error), and cross-checked
     against direct counting, symmetry T[d] == T[-d], binomial column sums,
     and L13533 clause (b) lifting A_{k,16}(z) <= A_{k,8}(z)^2.
  2. Moments v^{2kb'} A_{k,b'}(u/v) are computed in exact Python
     arbitrary-precision integers (using verified symmetry T[d] == T[-d]).
  3. Transcendental quantities (log2(3), log2(z), F_{k,b'}(z), H_2(p)) are
     evaluated in 256-bit flint.arb ball arithmetic and rounded strictly
     outward into integer multiples of 1/UNIT (UNIT = 10^12).
  4. The dual upper bound R_L(p_0) = sup_{0 <= l <= 1/g_L} [Psi_l(p_0) - l g_L]
     is certified in exact 64-bit integer arithmetic (zero float64 in the
     verification step) over a 5-zone partition covering [0, 6/5] superset
     [0, 1/g_L] and 4000 density cells, using Lagrangian duality with a
     nonnegative slope mu >= 0 per multiplier interval and exact convexity on
     [8/25, 1] (where omega(p) = 1 identically).

Pass --quick to recompute b = 8 live, read the retained b = 16 and b = 20
moment-rate tables, and run the complete 2765-interval x 4000-cell exact
integer dual certificate (~8 s). The default run recomputes b = 8, 16, 20
from scratch (~100 s).
"""

from __future__ import annotations

import itertools
import json
import math
import random
import sys
import time
from fractions import Fraction
from pathlib import Path

import numpy as np
from flint import arb, ctx, nmod_poly

from tools import Checker, evidence_parser

ctx.prec = 256  # 256-bit precision (~77 decimal digits) for all arb balls

HERE = Path(__file__).resolve().parent
ASSETS = HERE / 'assets'
OUTPUT = HERE / 'output'
REPO_ROOT = HERE.parents[4]
L13537_ASSET_16 = (
    REPO_ROOT
    / 'wiki'
    / 'theory'
    / 'spine_potential'
    / 'L13537_guarded_count_horizon_171'
    / 'evidence'
    / 'assets'
    / 'moment_rates_16.txt'
)

UNIT = 10**12
MOD_PRIME = 998244353  # > 2^20 = 1,048,576, so counts mod P are exact integers
BLOCK = 80  # lcm(8, 16, 20)
FINITE_ORDERS = (2, 3, 4, 5, 6, 8, 10, 12, 16, 20, 24, 32)
ORDERS_16 = (2, 3, 4, 5, 6, 8, 10, 12, 16, 24)

HORIZON = Fraction(87, 50)  # L = 1.74
BUDGET = 2 * (1 - 1 / HORIZON)  # g_L = 74/87
P0 = Fraction(63092, 100000)  # 0.63092 < 1 / log2(3) = 0.63092975357...
RESERVE = Fraction(1, 10**6)  # e = 10^-6 in L13533 clause (c)
TARGET_BETA = Fraction(9273, 10000)  # beta = 0.9273 (eta = 0.0727)

ALPHA_LOW = Fraction(1584962500721, 10**12)
ALPHA_UP = Fraction(1584962500722, 10**12)

CELLS = 4000
SPLIT_NUM = 8
SPLIT_DEN = 25  # 8/25 = 0.32; 2 * ALPHA_LOW * 8/25 > 1.014 > 1
SPLIT_CELL = CELLS * SPLIT_NUM // SPLIT_DEN  # exact integer 1280

EXPECTED_R_BAR_UNITS = 532916705751
EXPECTED_NU = Fraction(46363840400337, 50000000000000)
EXPECTED_WORST_INTERVAL = (Fraction(1851, 4000), Fraction(18511, 40000))
EXPECTED_WORST_MU = Fraction(39787, 100000)


def log2_ball(x: arb) -> arb:
    """Return log2(x) in flint.arb ball arithmetic."""
    return x.log() / arb(2).log()


def round_up(x: arb) -> int:
    """Return the least integer n for which x < n / UNIT is rigorously certified."""
    y = x * UNIT
    n = int(float(y.mid())) - 2
    while not bool(y < n):
        n += 1
    return n


def round_down(x: arb) -> int:
    """Return the largest integer n for which n / UNIT < x is rigorously certified."""
    y = x * UNIT
    n = int(float(y.mid())) + 2
    while not bool(y > n):
        n -= 1
    return n


def ceil_div(a: int, b: int) -> int:
    """Exact ceiling of a / b for any integer a and integer b > 0."""
    if b <= 0:
        raise ValueError(f'denominator must be positive, got {b}')
    return -((-a) // b)


def ceil_fraction(x: Fraction) -> int:
    """Exact ceiling of a Fraction."""
    return ceil_div(x.numerator, x.denominator)


def floor_fraction(x: Fraction) -> int:
    """Exact floor of a Fraction."""
    return x.numerator // x.denominator


def odd_counts(bits: int) -> np.ndarray:
    """Return a_{bits}(x) for every residue 0 <= x < 2^{bits}."""
    n = np.arange(1 << bits, dtype=np.int64)
    odd = np.zeros_like(n)
    for _ in range(bits):
        parity = n & 1
        odd += parity
        n = np.where(parity, (3 * n + 1) >> 1, n >> 1)
    return odd


def direct_row(counts: np.ndarray, bits: int, d: int) -> np.ndarray:
    """Direct O(2^bits) computation of T[d, m] = #{x : a(x) + a((x+d) mod N) = m}."""
    sums = counts + np.roll(counts, -d)
    return np.bincount(sums, minlength=2 * bits + 1)


def exact_correlation_table(counts: np.ndarray, bits: int) -> np.ndarray:
    """Compute exact integer correlation table T[d, m] via flint.nmod_poly mod MOD_PRIME.

    Since 0 <= T[d, m] <= 2^bits <= 2^20 < MOD_PRIME = 998244353, every
    coefficient computed modulo MOD_PRIME equals the exact integer count with
    zero rounding error.
    """
    n = 1 << bits
    if n >= MOD_PRIME:
        raise ValueError(f'2^{bits} = {n} must be strictly below MOD_PRIME = {MOD_PRIME}')
    polys = []
    rpolys = []
    for lvl in range(bits + 1):
        arr = (counts == lvl).astype(np.int64)
        polys.append(nmod_poly(arr.tolist(), MOD_PRIME))
        rpolys.append(nmod_poly(arr[::-1].tolist(), MOD_PRIME))

    acc_sym = [nmod_poly([], MOD_PRIME) for _ in range(2 * bits + 1)]
    acc_asym = [nmod_poly([], MOD_PRIME) for _ in range(2 * bits + 1)]
    for i in range(bits + 1):
        for j in range(i, bits + 1):
            prod = polys[i] * rpolys[j]
            if i == j:
                acc_sym[i + j] += prod
            else:
                acc_asym[i + j] += prod

    def extract(poly: nmod_poly) -> np.ndarray:
        raw = [int(c) for c in poly.coeffs()]
        if not raw:
            return np.zeros(n, dtype=np.int64)
        coeffs = np.array(raw, dtype=np.int64)
        if len(coeffs) < 2 * n - 1:
            coeffs = np.pad(coeffs, (0, 2 * n - 1 - len(coeffs)))
        col = np.empty(n, dtype=np.int64)
        col[0] = coeffs[n - 1]
        col[1:] = coeffs[n - 2 :: -1] + coeffs[2 * n - 2 : n - 1 : -1]
        col %= MOD_PRIME
        return col

    table = np.zeros((n, 2 * bits + 1), dtype=np.int64)
    for tot in range(2 * bits + 1):
        col_sym = extract(acc_sym[tot])
        col_asym = extract(acc_asym[tot])
        table[:, tot] = col_sym + col_asym
        table[0, tot] += col_asym[0]
        table[1:, tot] += col_asym[:0:-1]
    return table


def menu_8() -> list[Fraction]:
    """The 329 tilts of L13533 at block length 8."""
    tilts = [Fraction(t, 128) for t in range(64, 385)]
    tilts += [Fraction(1, 8), Fraction(1, 4), Fraction(3, 8)]
    tilts += [Fraction(n) for n in (4, 6, 8, 12, 16)]
    return sorted(set(tilts))


def menu_16() -> list[Fraction]:
    """The 61 tilts of L13537 at block length 16."""
    base = [Fraction(i, 16) for i in range(3, 56, 2)] + [Fraction(n) for n in (1, 4, 5, 7)]
    return sorted(set(base + [1 / z for z in base]))


def menu_20() -> list[Fraction]:
    """Six targeted small-denominator tilts at block length 20."""
    return [
        Fraction(13, 10),
        Fraction(4, 3),
        Fraction(27, 20),
        Fraction(19, 10),
        Fraction(31, 16),
        Fraction(2, 1),
    ]


def exact_moments_half(
    table: np.ndarray,
    bits: int,
    z: Fraction,
    orders: tuple[int, ...] = FINITE_ORDERS,
) -> dict[int, int]:
    """Return exact integers v^{2*k*bits} * A_{k,bits}(u/v) for all k in orders.

    Uses verified symmetry table[d] == table[N - d] for 1 <= d < N/2.
    """
    n = 1 << bits
    half_rows = table[: n // 2 + 1].tolist()
    nrows = len(half_rows)
    deg = 2 * bits
    u, v = z.numerator, z.denominator
    weights = [u**m * v ** (deg - m) for m in range(deg + 1)]
    need_20 = 20 in orders
    need_32 = 32 in orders
    s2 = s3 = s4 = s5 = s6 = s8 = s10 = s12 = s16 = s20 = s24 = s32 = 0
    for idx, row in enumerate(half_rows):
        val = 0
        for c, w in zip(row, weights, strict=True):
            if c:
                val += c * w
        mult = 1 if (idx == 0 or idx == nrows - 1) else 2
        v2 = val * val
        v3 = v2 * val
        v4 = v2 * v2
        v5 = v4 * val
        v6 = v4 * v2
        v8 = v4 * v4
        v10 = v8 * v2
        v12 = v8 * v4
        v16 = v8 * v8
        v24 = v16 * v8
        s2 += mult * v2
        s3 += mult * v3
        s4 += mult * v4
        s5 += mult * v5
        s6 += mult * v6
        s8 += mult * v8
        s10 += mult * v10
        s12 += mult * v12
        s16 += mult * v16
        s24 += mult * v24
        if need_20:
            s20 += mult * (v16 * v4)
        if need_32:
            s32 += mult * (v16 * v16)
    full = {
        2: s2,
        3: s3,
        4: s4,
        5: s5,
        6: s6,
        8: s8,
        10: s10,
        12: s12,
        16: s16,
        20: s20,
        24: s24,
        32: s32,
    }
    return {k: full[k] for k in orders}


def certified_moment_rates(
    table: np.ndarray,
    bits: int,
    tilts: list[Fraction],
    orders: tuple[int, ...] = FINITE_ORDERS,
) -> dict[int, list[int]]:
    """Return certified upper bounds F_bar (in units of 1/UNIT) on F_{k,bits}(z)."""
    rates: dict[int, list[int]] = {k: [] for k in orders}
    for z in tilts:
        totals = exact_moments_half(table, bits, z, orders)
        log2_v = log2_ball(arb(z.denominator))
        for k in orders:
            exp = 2 * bits * k
            bound = (log2_ball(arb(totals[k])) - exp * log2_v) / exp
            rates[k].append(round_up(bound))
    return rates


def load_rate_table(
    path: Path,
    tilts: list[Fraction],
    orders: tuple[int, ...],
) -> tuple[dict[int, list[int]], int]:
    """Read a retained `z k bound_units` file aligned to `tilts` and `orders`."""
    entries: dict[tuple[Fraction, int], int] = {}
    for line in path.read_text(encoding='utf-8').splitlines():
        if not line.strip():
            continue
        zf, ks, vs = line.split()
        entries[(Fraction(zf), int(ks))] = int(vs)
    rates: dict[int, list[int]] = {k: [] for k in orders}
    for z in tilts:
        for k in orders:
            rates[k].append(entries[(z, k)])
    return rates, len(entries)


def format_rate_table(
    tilts: list[Fraction],
    orders: tuple[int, ...],
    rates: dict[int, list[int]],
) -> str:
    """Format a rate table as `z k bound_units` lines."""
    lines = []
    for idx, z in enumerate(tilts):
        for k in orders:
            lines.append(f'{z} {k} {rates[k][idx]}')
    return '\n'.join(lines) + '\n'


def H2_ball(p_frac: Fraction) -> arb:
    """Return H_2(p) in flint.arb ball arithmetic for 0 <= p <= 1."""
    if p_frac == 0 or p_frac == 1:
        return arb(0)
    p = arb(p_frac.numerator) / p_frac.denominator
    return -(p * log2_ball(p) + (1 - p) * log2_ball(1 - p))


def entropy_cell_up(i: int) -> int:
    """Certified upper bound (in units of 1/UNIT) on max_{p in [i/CELLS, (i+1)/CELLS]} H_2(p)."""
    if i in (CELLS // 2 - 1, CELLS // 2):
        return UNIT
    nearest = Fraction(i + 1, CELLS) if i + 1 < CELLS // 2 else Fraction(i, CELLS)
    return round_up(H2_ball(nearest))


def build_multiplier_partition() -> list[tuple[Fraction, Fraction]]:
    """Return a 5-zone exact rational partition covering [0, 6/5] superset [0, 1/g_L]."""
    intervals: list[tuple[Fraction, Fraction]] = []
    # Zone 1: [0, 35/100] at width 1/500 (175 intervals)
    for j in range(175):
        intervals.append((Fraction(j, 500), Fraction(j + 1, 500)))
    # Zone 2: [35/100, 44/100] at width 1/5000 (450 intervals)
    for j in range(450):
        intervals.append(
            (Fraction(35, 100) + Fraction(j, 5000), Fraction(35, 100) + Fraction(j + 1, 5000))
        )
    # Zone 3: [44/100, 48/100] at width 1/40000 (1600 intervals)
    for j in range(1600):
        intervals.append(
            (Fraction(44, 100) + Fraction(j, 40000), Fraction(44, 100) + Fraction(j + 1, 40000))
        )
    # Zone 4: [48/100, 52/100] at width 1/5000 (200 intervals)
    for j in range(200):
        intervals.append(
            (Fraction(48, 100) + Fraction(j, 5000), Fraction(48, 100) + Fraction(j + 1, 5000))
        )
    # Zone 5: [52/100, 120/100] at width 1/500 (340 intervals)
    for j in range(340):
        intervals.append(
            (Fraction(52, 100) + Fraction(j, 500), Fraction(52, 100) + Fraction(j + 1, 500))
        )
    return intervals


def main(argv: list[str] | None = None) -> int:
    """Run the L13583 certification suite and return the process exit code."""
    parser = evidence_parser(
        'Certify L13583: unconditional occupation exponent beta = 9273/10000 via L13533.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    checker = Checker()
    t_start = time.time()
    mode = 'quick (b=8 live, retained b=16/20 tables, full 2765x4000 dual)' if quick else 'full'
    print(f'L13583 certificate [{mode}]')
    OUTPUT.mkdir(parents=True, exist_ok=True)

    # ------------------------------------------------------------------
    # 1. Fundamental constants and elementary inequalities (256-bit arb)
    # ------------------------------------------------------------------
    alpha_ball = log2_ball(arb(3))
    checker.check(
        'log2(3) enclosed by [ALPHA_LOW, ALPHA_UP]',
        bool(alpha_ball > arb(ALPHA_LOW.numerator) / ALPHA_LOW.denominator)
        and bool(alpha_ball < arb(ALPHA_UP.numerator) / ALPHA_UP.denominator),
    )
    rho0 = 1 - HORIZON * (1 - ALPHA_UP * P0)
    checker.check(
        'alpha_up * p_0 < 1 and 9/10 < rho_0 < 1',
        ALPHA_UP * P0 < 1 and Fraction(9, 10) < rho0 < 1,
    )
    checker.check(
        '8/25 split certifies omega = 1 on [8/25, 1] and c = 1 on [0, 8/25]',
        2 * ALPHA_LOW * Fraction(SPLIT_NUM, SPLIT_DEN) > 1
        and ALPHA_UP * Fraction(SPLIT_NUM, SPLIT_DEN) < 1,
    )
    checker.check(
        'step-2 elementary bounds (2^9>1, 2^18>2^10, 2^19>3^10, e^2<8)',
        (1 << 9) > 1
        and (1 << 18) > (1 << 10)
        and (1 << 19) > 3**10
        and bool(arb(2).exp() < 8),
    )
    checker.check(
        'corollary rational comparisons (10000/9273 > 14/13, 13/14 > 9273/10000, 727/9273 > 1/13)',
        Fraction(14, 13) < 1 / TARGET_BETA
        and Fraction(13, 14) > TARGET_BETA
        and Fraction(1, 13) < (1 - TARGET_BETA) / TARGET_BETA,
    )
    checker.check(
        'NumPy signed floor division semantics for exact ceiling division',
        int((-np.array([-5], dtype=np.int64) // 2)[0]) == 2
        and int((-((-np.array([-5], dtype=np.int64)) // 2))[0]) == -2
        and int((-((-np.array([5], dtype=np.int64)) // 2))[0]) == 3,
    )

    m8_tilts = menu_8()
    m16_tilts = menu_16()
    m20_tilts = menu_20()
    checker.check(
        'tilt menu sizes (329 at b=8, 61 at b=16, 6 at b=20)',
        len(m8_tilts) == 329 and len(m16_tilts) == 61 and len(m20_tilts) == 6,
    )

    # ------------------------------------------------------------------
    # 2. Exact correlation polynomials and moments
    # ------------------------------------------------------------------
    rng = random.Random(20261207)
    live_blocks = (8,) if quick else (8, 16, 20)
    tables: dict[int, np.ndarray] = {}
    for bits in live_blocks:
        counts = odd_counts(bits)
        tab = exact_correlation_table(counts, bits)
        n = 1 << bits
        nonneg = bool((tab >= 0).all())
        sym = bool((tab[1:] == tab[:0:-1]).all())
        col_sums = tab.sum(axis=0).tolist() == [
            math.comb(2 * bits, m) for m in range(2 * bits + 1)
        ]
        check_ds = (
            list(range(n))
            if bits == 8
            else [0, 1, n // 2] + [rng.randrange(n) for _ in range(50)]
        )
        direct_ok = all(np.array_equal(tab[d], direct_row(counts, bits, d)) for d in check_ds)
        checker.check(
            f'b={bits} exact nmod_poly table (nonneg, sym, binomial sums, {len(check_ds)} direct rows)',
            nonneg and sym and col_sums and direct_ok,
        )
        tables[bits] = tab

    r8 = certified_moment_rates(tables[8], 8, m8_tilts, FINITE_ORDERS)
    checker.check(
        'b=8 exact integer moments and 256-bit arb rates computed (329 tilts x 12 orders)',
        all(len(r8[k]) == len(m8_tilts) for k in FINITE_ORDERS),
    )

    asset_16_exists = L13537_ASSET_16.is_file()
    checker.check('L13537 retained b=16 asset exists', asset_16_exists)
    asset_20_path = ASSETS / 'moment_rates_20.txt'
    asset_20_exists = asset_20_path.is_file()
    checker.check('L13583 retained b=20 asset exists', asset_20_exists)

    if not quick:
        # Check L13533 clause (b) in exact integers: A_{k,16}(z) <= A_{k,8}(z)^2
        clause_b_ok = True
        for z in (Fraction(1), Fraction(4), Fraction(1, 4)):
            m8_vals = exact_moments_half(tables[8], 8, z)
            m16_vals = exact_moments_half(tables[16], 16, z)
            for k in FINITE_ORDERS:
                if m16_vals[k] > m8_vals[k] ** 2:
                    clause_b_ok = False
        checker.check(
            'L13533 clause (b) exact-integer lift A_{k,16}(z) <= A_{k,8}(z)^2 at z=1,4,1/4',
            clause_b_ok,
        )

        r16 = certified_moment_rates(tables[16], 16, m16_tilts, ORDERS_16)
        expected_16, n_entries_16 = load_rate_table(L13537_ASSET_16, m16_tilts, ORDERS_16)
        r16_match = n_entries_16 == len(m16_tilts) * len(ORDERS_16) and all(
            r16[k] == expected_16[k] for k in ORDERS_16
        )
        checker.check(
            'b=16 recomputed rates match L13537 retained moment_rates_16.txt (610 entries)',
            r16_match,
        )

        r20 = certified_moment_rates(tables[20], 20, m20_tilts, FINITE_ORDERS)
        out_20_text = format_rate_table(m20_tilts, FINITE_ORDERS, r20)
        out_20_path = OUTPUT / 'moment_rates_20.txt'
        out_20_path.write_text(out_20_text, encoding='utf-8')
        checker.check(
            'b=20 recomputed rates match retained assets/moment_rates_20.txt byte-for-byte',
            asset_20_exists and out_20_text == asset_20_path.read_text(encoding='utf-8'),
        )
    else:
        r16, n_entries_16 = load_rate_table(L13537_ASSET_16, m16_tilts, ORDERS_16)
        checker.check(
            'quick: loaded 610 retained b=16 rates from L13537 asset',
            n_entries_16 == len(m16_tilts) * len(ORDERS_16),
        )
        r20, n_entries_20 = load_rate_table(asset_20_path, m20_tilts, FINITE_ORDERS)
        checker.check(
            'quick: loaded 72 retained b=20 rates from assets/moment_rates_20.txt',
            n_entries_20 == len(m20_tilts) * len(FINITE_ORDERS),
        )

    # Combine per-order (b', z) upper bounds on F_{k, 80}(z)
    logs_low_8 = np.array(
        [round_down(log2_ball(arb(z.numerator) / z.denominator)) for z in m8_tilts],
        dtype=np.int64,
    )
    logs_low_16 = np.array(
        [round_down(log2_ball(arb(z.numerator) / z.denominator)) for z in m16_tilts],
        dtype=np.int64,
    )
    logs_low_20 = np.array(
        [round_down(log2_ball(arb(z.numerator) / z.denominator)) for z in m20_tilts],
        dtype=np.int64,
    )
    all_rates: dict[int, np.ndarray] = {}
    all_logs_low: dict[int, np.ndarray] = {}
    for k in FINITE_ORDERS:
        if k in r16:
            all_rates[k] = np.array(r8[k] + r16[k] + r20[k], dtype=np.int64)
            all_logs_low[k] = np.concatenate([logs_low_8, logs_low_16, logs_low_20])
        else:
            all_rates[k] = np.array(r8[k] + r20[k], dtype=np.int64)
            all_logs_low[k] = np.concatenate([logs_low_8, logs_low_20])

    # ------------------------------------------------------------------
    # 3. Exact integer cell tables and heuristic slope selector
    # ------------------------------------------------------------------
    H2_cell_up = np.array([entropy_cell_up(i) for i in range(CELLS)], dtype=np.int64)

    r1_v_inf_U = np.zeros(SPLIT_CELL, dtype=np.int64)
    r1_w_inf_U = np.zeros(SPLIT_CELL, dtype=np.int64)
    for i in range(SPLIT_CELL):
        a_i = Fraction(i, CELLS)
        b_i = Fraction(i + 1, CELLS)
        om_low = min(Fraction(1), 2 * ALPHA_LOW * a_i)
        om_top = min(Fraction(1), 2 * ALPHA_UP * b_i)
        r1_v_inf_U[i] = ceil_fraction(Fraction(int(H2_cell_up[i]), 1) * (1 - om_low / 2))
        r1_w_inf_U[i] = ceil_fraction(om_top * UNIT)

    c_bar_U = np.zeros(CELLS + 1, dtype=np.int64)
    for idx in range(SPLIT_CELL, CELLS + 1):
        p_idx = Fraction(idx, CELLS)
        c_bar_U[idx] = ceil_fraction(max(Fraction(1), ALPHA_UP * p_idx) * UNIT)

    w_k_U: dict[int, np.ndarray] = {}
    for k in FINITE_ORDERS:
        arr = np.zeros(CELLS + 1, dtype=np.int64)
        for idx in range(SPLIT_CELL, CELLS + 1):
            arr[idx] = ceil_div(int(c_bar_U[idx]) * (k - 1), k)
        w_k_U[k] = arr

    mids = (np.arange(SPLIT_CELL, CELLS) + 0.5) / CELLS
    chosen_F: dict[int, np.ndarray] = {}
    chosen_l: dict[int, np.ndarray] = {}
    for k in FINITE_ORDERS:
        rates_f = all_rates[k].astype(np.float64) / UNIT
        logs_f = all_logs_low[k].astype(np.float64) / UNIT
        best_idx = np.zeros(CELLS - SPLIT_CELL, dtype=np.int64)
        best_val = np.full(CELLS - SPLIT_CELL, 1e9)
        for zi in range(len(rates_f)):
            cand = rates_f[zi] - mids * logs_f[zi]
            mask = cand < best_val
            best_val[mask] = cand[mask]
            best_idx[mask] = zi
        chosen_F[k] = all_rates[k][best_idx]
        chosen_l[k] = all_logs_low[k][best_idx]

    # Coarse float64 table used ONLY to propose initial candidate slopes mu >= 0.
    xc = np.linspace(0.0, 1.0, 1001)
    Hxc = np.array(
        [
            0.0 if (x <= 0 or x >= 1) else -(x * math.log2(x) + (1 - x) * math.log2(1 - x))
            for x in xc
        ]
    )
    alpha_f = math.log2(3)
    cxc = np.maximum(1.0, alpha_f * xc)
    omxc = np.minimum(1.0, 2 * alpha_f * xc)
    V_pts = [Hxc, Hxc * (1.0 - 0.5 * omxc)]
    W_pts = [np.zeros_like(xc), cxc * omxc]
    for k in FINITE_ORDERS:
        rates_f = all_rates[k].astype(np.float64) / UNIT
        logs_f = all_logs_low[k].astype(np.float64) / UNIT
        bs = (k + 1) * Hxc / (2 * k)
        for zi in range(len(rates_f)):
            bs = np.minimum(bs, rates_f[zi] - xc * logs_f[zi])
        bs = np.maximum(0.0, bs)
        V_pts.append(Hxc - omxc * (Hxc - bs))
        W_pts.append(cxc * omxc * (1.0 - 1.0 / k))
    V_mat = np.stack(V_pts, axis=0)
    W_mat = np.stack(W_pts, axis=0)

    # ------------------------------------------------------------------
    # 4. Exact integer dual certification over the 5-zone multiplier partition
    # ------------------------------------------------------------------
    intervals = build_multiplier_partition()
    partition_ok = (
        Fraction(6, 5) > 1 / BUDGET
        and len(intervals) == 2765
        and intervals[0][0] == 0
        and intervals[-1][1] == Fraction(6, 5)
        and all(b1 == a2 for (_, b1), (a2, _) in itertools.pairwise(intervals))
    )
    checker.check('5-zone multiplier partition covers [0, 6/5] superset [0, 1/g_L] contiguously', partition_ok)

    idx_a_r1 = np.arange(0, SPLIT_CELL, dtype=np.int64)
    idx_b_r1 = idx_a_r1 + 1
    idx_a_r2 = np.arange(SPLIT_CELL, CELLS, dtype=np.int64)
    idx_b_r2 = idx_a_r2 + 1
    H2_r1 = H2_cell_up[:SPLIT_CELL]
    H2_r2 = H2_cell_up[SPLIT_CELL:]
    H2_r2_half = -((-H2_r2) // 2)
    ca_r2 = c_bar_U[SPLIT_CELL:CELLS]
    cb_r2 = c_bar_U[SPLIT_CELL + 1 : CELLS + 1]
    wa_r2 = {k: w_k_U[k][SPLIT_CELL:CELLS] for k in FINITE_ORDERS}
    wb_r2 = {k: w_k_U[k][SPLIT_CELL + 1 : CELLS + 1] for k in FINITE_ORDERS}

    pre_bounds_ok = (
        int(c_bar_U.max()) <= 2 * 10**12
        and int(r1_w_inf_U.max()) <= 2 * 10**12
        and all(int(np.abs(chosen_l[k]).max()) <= 10**13 for k in FINITE_ORDERS)
        and all(int(w_k_U[k].max()) <= 2 * 10**12 for k in FINITE_ORDERS)
    )
    checker.check('pre-loop int64 overflow bounds hold on all cell arrays', pre_bounds_ok)

    p0_f = float(P0)
    worst_R_U = -(10**18)
    worst_interval = (Fraction(0), Fraction(0))
    worst_mu = Fraction(0)
    max_intermediate = 0
    step_guards_ok = True

    def cert_R_for_mu(l_lo: Fraction, l_hi: Fraction, mu_num: int) -> tuple[int, int, bool]:
        """Exact integer upper bound on sup_{l in [l_lo, l_hi]} [Psi_l(p_0) - l*g_L]."""
        mu_frac = Fraction(mu_num, 100000)
        mu_U = mu_num * (UNIT // 100000)
        l_num, l_den = l_hi.numerator, l_hi.denominator
        guard_ok = (0 <= mu_U <= 10**14) and (0 < l_num <= 10**5)
        local_max_int = mu_U * CELLS

        # Region 1: [0, 8/25]
        mu_b_r1 = -((-(mu_U * idx_b_r1)) // CELLS)
        r1_k1 = H2_r1 + mu_b_r1
        prod_r1 = l_num * r1_w_inf_U
        local_max_int = max(local_max_int, int(prod_r1.max()))
        r1_kinf = r1_v_inf_U + (-((-prod_r1) // l_den)) + mu_b_r1
        reg1_max = int(np.minimum(r1_k1, r1_kinf).max())

        # Region 2: [8/25, 1] (omega(p) = 1 identically)
        mu_a_r2 = -((-(mu_U * idx_a_r2)) // CELLS)
        mu_b_r2 = -((-(mu_U * idx_b_r2)) // CELLS)
        cell_min = H2_r2 + mu_b_r2
        prod_ca = l_num * ca_r2
        prod_cb = l_num * cb_r2
        local_max_int = max(local_max_int, int(prod_cb.max()))
        inf_a = -((-prod_ca) // l_den) + mu_a_r2
        inf_b = -((-prod_cb) // l_den) + mu_b_r2
        cell_min = np.minimum(cell_min, H2_r2_half + np.maximum(inf_a, inf_b))

        # Finite orders k in K: convex on [a_i, b_i], exact maximum at endpoints
        for k in FINITE_ORDERS:
            diff_U = mu_U - chosen_l[k]
            t_a = diff_U * idx_a_r2
            t_b = diff_U * idx_b_r2
            local_max_int = max(local_max_int, int(np.abs(t_b).max()))
            lin_a = -((-t_a) // CELLS)
            lin_b = -((-t_b) // CELLS)
            w_a = -((-(l_num * wa_r2[k])) // l_den)
            w_b = -((-(l_num * wb_r2[k])) // l_den)
            va = chosen_F[k] + lin_a + w_a
            vb = chosen_F[k] + lin_b + w_b
            cell_min = np.minimum(cell_min, np.maximum(va, vb))

        reg2_max = int(cell_min.max())
        sub_U = floor_fraction((mu_frac * P0 + l_lo * BUDGET) * UNIT)
        return max(reg1_max, reg2_max) - sub_U, local_max_int, guard_ok

    for l_lo, l_hi in intervals:
        l_hi_f = float(l_hi)
        psi_c = (V_mat + l_hi_f * W_mat).min(axis=0)
        hull: list[tuple[float, float]] = []
        for idx in range(len(xc)):
            x, y = float(xc[idx]), float(psi_c[idx])
            while len(hull) >= 2:
                x1, y1 = hull[-2]
                x2, y2 = hull[-1]
                if (y2 - y1) * (x - x1) <= (y - y1) * (x2 - x1):
                    hull.pop()
                else:
                    break
            hull.append((x, y))
        mu_f = 0.0
        for (x1, y1), (x2, y2) in itertools.pairwise(hull):
            if x1 <= p0_f <= x2:
                mu_f = max(0.0, -(y2 - y1) / (x2 - x1))
                break
        mu_num = max(0, round(mu_f * 100000))
        R_j_U, loc_max, g_ok = cert_R_for_mu(l_lo, l_hi, mu_num)
        max_intermediate = max(max_intermediate, loc_max)
        step_guards_ok = step_guards_ok and g_ok
        best_mu_num = mu_num

        if R_j_U > 532800000000:
            for step in (200, 50, 10, 2):
                improved = True
                while improved:
                    improved = False
                    for cand_mu in (best_mu_num - step, best_mu_num + step):
                        if cand_mu < 0:
                            continue
                        cand_R, loc_max, g_ok = cert_R_for_mu(l_lo, l_hi, cand_mu)
                        max_intermediate = max(max_intermediate, loc_max)
                        step_guards_ok = step_guards_ok and g_ok
                        if cand_R < R_j_U:
                            R_j_U = cand_R
                            best_mu_num = cand_mu
                            improved = True

        if R_j_U > worst_R_U:
            worst_R_U = R_j_U
            worst_interval = (l_lo, l_hi)
            worst_mu = Fraction(best_mu_num, 100000)

    checker.check(
        'all int64 step guards pass and max intermediate < 10^18',
        step_guards_ok and max_intermediate < 10**18,
        f'step_guards_ok={step_guards_ok}, max_intermediate={max_intermediate}',
    )

    R_bar = Fraction(worst_R_U, UNIT)
    nu = HORIZON * (R_bar + RESERVE)

    checker.check(
        f'certified R_bar = {EXPECTED_R_BAR_UNITS}/10^12 at worst interval and slope',
        worst_R_U == EXPECTED_R_BAR_UNITS
        and worst_interval == EXPECTED_WORST_INTERVAL
        and worst_mu == EXPECTED_WORST_MU,
        f'got R_bar_U={worst_R_U}, interval={worst_interval}, mu={worst_mu}',
    )
    checker.check(
        'certified nu = 46363840400337/50000000000000 < 9273/10000',
        nu == EXPECTED_NU and nu < TARGET_BETA,
        f'nu={nu}',
    )

    summary = {
        'block_length': BLOCK,
        'component_blocks': [8, 16, 20],
        'finite_orders': list(FINITE_ORDERS),
        'horizon_L': str(HORIZON),
        'budget_gL': str(BUDGET),
        'p0': str(P0),
        'reserve_e': str(RESERVE),
        'alpha_low': str(ALPHA_LOW),
        'alpha_up': str(ALPHA_UP),
        'rho0_upper': str(rho0),
        'cells': CELLS,
        'multiplier_intervals': len(intervals),
        'unit': UNIT,
        'R_bar_units': worst_R_U,
        'R_bar_float': float(R_bar),
        'nu_exact': str(nu),
        'nu_float': float(nu),
        'target_beta': str(TARGET_BETA),
        'target_eta': str(1 - TARGET_BETA),
        'margin_beta_minus_nu': float(TARGET_BETA - nu),
        'worst_multiplier_interval': [str(worst_interval[0]), str(worst_interval[1])],
        'worst_mu': str(worst_mu),
        'max_int64_intermediate': max_intermediate,
        'menu_sizes': {'b8': len(m8_tilts), 'b16': len(m16_tilts), 'b20': len(m20_tilts)},
        'menu_20_tilts': [str(z) for z in m20_tilts],
        'b20_certified_rates_units': {
            str(k): {str(z): r20[k][i] for i, z in enumerate(m20_tilts)} for k in FINITE_ORDERS
        },
    }
    summary_text = json.dumps(summary, indent=2) + '\n'
    out_summary_path = OUTPUT / 'certificate_summary.json'
    out_summary_path.write_text(summary_text, encoding='utf-8')
    asset_summary_path = ASSETS / 'certificate_summary.json'
    checker.check(
        'certificate summary matches retained assets/certificate_summary.json byte-for-byte',
        asset_summary_path.is_file()
        and summary_text == asset_summary_path.read_text(encoding='utf-8'),
    )

    print(
        f'R_bar = {worst_R_U}/10^12, nu = {nu} < {TARGET_BETA}, '
        f'max_int64 = {max_intermediate}, elapsed = {time.time() - t_start:.2f}s'
    )
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
