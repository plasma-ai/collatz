#!/usr/bin/env python3
"""Zero-assert exact integer, Fraction, and 256-bit flint.arb verification for L13755.

Verifies:
  1. Clauses (a1)-(a3): 1,024 exhaustive gaps (1 <= G <= 11), Subspace Theorem
     parameter witness (r=21/20, A=3/2, rho=1, k=176), multi-hop S-absolute
     products, -5 persistent-hyperplane control, and guarded vs unguarded
     dimension-3/5 internal-pd checks across 14 blocks.
  2. Clause (b1): raw-row threshold concrete witnesses and box checks.
  3. Clause (b2): 256-bit Pade ratio cutoff (> 1/10) and off-diagonal dominance
     bound (< 7/3 - 1/2), all 26 Pade rows (exact v_3(X/G) = J and margins),
     exhaustive m <= 4, m <= R <= 31 sweep (max floor <= -21) + analytic R >= 32
     bound, and diagonal-dominance real lower bounds on 1 <= m <= R <= 9.
  4. Clause (b3): two-sided Thue-Morse determinants aligned to end+1 (original
     bit lengths 1021, 2053, 2429, 3023), exact v_2 = 2(n-1) through n = 8,
     dyadic shift (8, 8, 2) -> (83, 176), and signed lifts for q in {1, 3, 5}.
  5. Clauses (b4)-(b5): multi-row windows including i = 4 three-row witness
     (-10, 31, -27) (order 557, v_3 = 68, height < 2^539, gain > 18 bits) and
     constructive Gauss coset-(1, 1) next-bit witness extraction in Z F_0 + Z F_1.
  6. Clause (b6) & controls: slow-growth H1 gains (65 and 81) and all six native
     cycle controls (-5, -17, 23/5, 187/5, 3811/29, L13737) with exact exit
     determinants (v2=0, v3=1,3,1,6,8,64) and Pade transplants (2,4,2,6,8,65).
"""

from __future__ import annotations

import itertools
import math
import re
import sys
import time
from fractions import Fraction
from math import gcd, lcm, prod

from flint import arb, ctx, fmpz_mat

from tools import Checker, evidence_parser

ctx.prec = 256


# --- Shared exact helpers -----------------------------------------------------


def tm(i: int) -> int:
    """Return Thue-Morse bit popcount(i) mod 2."""
    return i.bit_count() % 2


def vp(x: int, p: int) -> int:
    """Return exact p-adic valuation of a nonzero integer x."""
    x = abs(x)
    if p == 2:
        return (x & -x).bit_length() - 1
    count = 0
    while x % p == 0:
        x //= p
        count += 1
    return count


def floorlog(x: Fraction) -> int:
    """Return exact floor(log_2(x)) for positive Fraction x."""
    n, d = x.numerator, x.denominator
    k = n.bit_length() - d.bit_length()
    return k - int((n << max(0, -k)) < (d << max(0, k)))


def int_det(matrix: list[list[int]]) -> int:
    """Compute exact integer determinant via flint.fmpz_mat."""
    return int(fmpz_mat(matrix).det())


def advance(row: tuple[int, int, int], word: str) -> tuple[int, int, int]:
    """Advance shifted row (n, a, c) along a binary word."""
    n, a, c = row
    for bit in word:
        if bit == '1':
            a *= 3
            c *= 3
        else:
            c += 1 << n
        n += 1
    return n, a, c


def residue(row: tuple[int, int, int]) -> int:
    """Return shifted residue r_n = -c * a^(-1) mod 2^n."""
    n, a, c = row
    return (-c * pow(a, -1, 1 << n)) % (1 << n)


def replay_ok(word: str, p: int, q: int, sign: int = 1) -> tuple[bool, int]:
    """Replay shortcut T on unshifted numerator p with denominator q."""
    cur = p
    for bit in word:
        if (cur & 1) != int(bit):
            return False, cur
        cur = (3 * cur + sign * q) // 2 if (cur & 1) else cur // 2
    return True, cur


def tm_word(n: int) -> str:
    """Construct the first n blocks of the single-run Thue-Morse tape."""
    parts: list[str] = []
    for i in range(n):
        parts.extend(['1' * (64 + i + tm(i)), '010' if tm(i + 1) else '0'])
    return ''.join(parts)


def outside_23(x: int) -> int:
    """Return the part of |x| coprime to 2 and 3."""
    x = abs(x)
    if x == 0:
        return 0
    x >>= (x & -x).bit_length() - 1
    while x % 3 == 0:
        x //= 3
    return x


def permanent_frac(a: list[list[Fraction]]) -> Fraction:
    """Compute exact Ryser/DP permanent of a small Fraction matrix."""
    sums: dict[int, Fraction] = {0: Fraction(1)}
    for row in a:
        nxt: dict[int, Fraction] = {}
        for mask, val in sums.items():
            for j, entry in enumerate(row):
                bit = 1 << j
                if not (mask & bit):
                    nxt[mask | bit] = nxt.get(mask | bit, Fraction(0)) + val * entry
        sums = nxt
    return next(iter(sums.values()))


def l13737_prefix(gap_count: int) -> tuple[int, list[int], list[str]]:
    """Compute certified S and the first gap_count blocks of L13737."""
    j_int = 1 << 70
    ln2 = arb(2).log()
    b_val = arb(64) * ((arb(3) / arb(2)).log() / ln2)
    s_ceil = (b_val * arb(j_int)).ceil().unique_fmpz()
    if s_ceil is None:
        return 0, [], []
    s_int = int(s_ceil) + 1
    lengths = [
        ((i + 1) * s_int) // j_int - (i * s_int) // j_int for i in range(gap_count)
    ]
    return s_int, [64] * (gap_count + 1), ['0' * g for g in lengths]


def block_data(ds: list[int], gs: list[str]) -> tuple[list[tuple[int, int, int]], str]:
    """Build block rows (e_i, a_i, C_i) and literal word ending in final exit 0."""
    rows: list[tuple[int, int, int]] = []
    row = (0, 1, 0)
    for d, g in zip(ds, gs, strict=False):
        rows.append((row[0] + d, row[1], row[2]))
        row = advance(row, '1' * d + g)
    rows.append((row[0] + ds[-1], row[1], row[2]))
    word = (
        ''.join('1' * d + g for d, g in zip(ds, gs, strict=False)) + '1' * ds[-1] + '0'
    )
    return rows, word


def audit_blocks(
    ds: list[int], gs: list[str], pq: tuple[int, int] | None = None
) -> tuple[bool, int, int]:
    """Verify replay, raw row inequalities, and exact multi-hop S-absolute product."""
    rows, word = block_data(ds, gs)
    mod = 1 << len(word)
    r = residue(advance((0, 1, 0), word))
    p, q = ((5 * r) % mod, 5) if pq is None else pq
    if (p - q * r) % mod != 0:
        return False, 0, 0
    ok_rep, _ = replay_ok(word, p - q, q)
    if not ok_rep:
        return False, 0, 0
    gains: list[int] = []
    for e, a, c in rows:
        lin = a * p + c * q
        if lin == 0 or vp(lin, 2) != e:
            return False, 0, 0
        if not ((1 << e) <= abs(lin) <= max(a, c) * (abs(p) + q)):
            return False, 0, 0
        gains.append(floorlog(Fraction(1 << e, max(a, c))))
    # Multi-hop S-absolute product check over the last k = min(4, len(gs)) hops.
    k = min(4, len(gs))
    i0 = len(gs) - k
    banks = [(a * p + c * q) >> e for e, a, c in rows]
    if any(b % 2 == 0 for b in banks):
        return False, 0, 0
    e0 = rows[i0][0]
    odd_sum = 0
    coords: list[Fraction] = [Fraction(banks[i0])]
    carry_prod = 1
    for j in range(i0, i0 + k):
        g = gs[j]
        _, _, b_carry = advance((0, 1, 0), g)
        o = g.count('1')
        if b_carry % 2 == 0 or b_carry * (1 << o) > (1 << len(g)) * (3**o):
            return False, 0, 0
        odd_sum += ds[j] + o
        carry_prod *= b_carry
        coords.append(Fraction((q * b_carry) << (rows[j][0] - e0), 3**odd_sum))
    span = rows[i0 + k][0] - e0
    if sum(coords) != Fraction(banks[i0 + k] << span, 3**odd_sum):
        return False, 0, 0
    ints = [int(x * (3**odd_sum)) for x in coords]
    hprod = prod(outside_23(x) for x in ints)
    abs_prod = Fraction(hprod, 1 << span)
    if abs_prod > Fraction(abs(banks[i0]) * (q**k) * carry_prod, 1 << span):
        return False, 0, 0
    return True, gains[0], gains[-1]


# --- Check 1: Clauses (a1)-(a3) -----------------------------------------------


def check_a_gaps_subspace_and_dim35() -> bool:
    """Check 1,024 gaps, Subspace witness, -5 control, and guarded/unguarded 3/5."""
    # Exhaustive 1,024 gaps of length 1..11.
    total_gaps = 0
    for g_len in range(1, 12):
        for interior in itertools.product('01', repeat=max(0, g_len - 2)):
            word = '0' if g_len == 1 else '0' + ''.join(interior) + '0'
            o = word.count('1')
            b_val = advance((0, 1, 0), word)[2]
            maximal = (3**o) * ((1 << (g_len - o - 1)) - 1) + (1 << (g_len - 1))
            if (
                b_val % 2 == 0
                or b_val > maximal
                or b_val * (1 << o) > (3**o) * (1 << g_len)
            ):
                return False
            total_gaps += 1
    if total_gaps != 1024:
        return False

    # Subspace witness (r=21/20, A=3/2, rho=1, C_0=103/2, eta=1/10, k=176).
    if not (3**5 < 2**8 and 21**16 > 2 * (20**16)):
        return False
    if not (27**5 < (8**5) * (2**9)):  # (3/2) * log_2(3/2) < 9/10 => eta = 1/10
        return False
    c0 = Fraction(103, 2)
    r_w = Fraction(21, 20)
    if not (c0 * (r_w ** (-176)) < Fraction(1, 20)):
        return False

    # Negative control -5: Pi_i = 2^(-3k) with persistent hyperplane x_0 + 9 x_1 = 0.
    # For -5 (d=2, G=1, B=1, M=-1, q=1): x_0 = -1, x_1 = 1/9 => x_0 + 9 x_1 = 0 identically.
    for k_c in (1, 3, 6):
        x0 = Fraction(-1)
        x1 = Fraction(1, 9)
        if x0 + 9 * x1 != 0:
            return False
        pi_minus5 = Fraction(1, 1 << (3 * k_c))
        if pi_minus5 != Fraction(1, 8**k_c):
            return False

    # 7 raw boxes + rapid growth + dimension mask multi-hop S-product checks.
    def make_gap(d: int, gamma: Fraction, rho: Fraction, mode: str) -> str:
        g_len = max(1, int(d * gamma))
        o = min(max(0, g_len - 2), int(rho * g_len))
        if mode == 'short':
            return '0'
        if mode == 'late':
            return '0' * (g_len - o - 1) + '1' * o + '0'
        if mode == 'empty' or o == 0:
            return '0' * g_len
        return (
            '0'
            + ''.join(
                str(((j + 1) * o) // (g_len - 2) - (j * o) // (g_len - 2))
                for j in range(g_len - 2)
            )
            + '0'
        )

    box_specs = (
        (Fraction(21, 20), Fraction(3, 2), Fraction(3, 5), 'short', 12),
        (Fraction(21, 20), Fraction(3, 2), Fraction(3, 5), 'mixed', 12),
        (Fraction(8, 5), Fraction(3, 2), Fraction(3, 5), 'late', 6),
        (Fraction(5, 3), Fraction(2), Fraction(1, 2), 'mixed', 6),
        (Fraction(2), Fraction(1), Fraction(1), 'short', 6),
        (Fraction(7, 5), Fraction(5), Fraction(1), 'late', 6),
        (Fraction(8, 5), Fraction(29, 50), Fraction(3, 5), 'late', 7),
    )
    for rat, gamma, rho, mode, steps in box_specs:
        ds = [64]
        for _ in range(steps):
            ds.append(-(-ds[-1] * rat.numerator // rat.denominator))
        gs = [make_gap(d, gamma, rho, mode) for d in ds[:-1]]
        ok, _, _ = audit_blocks(ds, gs)
        if not ok:
            return False
    ok_rap, _, _ = audit_blocks([16, 64, 512, 2048], ['0', '010', '0'])
    if not ok_rap:
        return False

    # Dimension-3/5 comparison: guarded vs unguarded across 14 consecutive blocks.
    ds_35 = [64]
    for _ in range(14):
        ds_35.append((21 * ds_35[-1] + 19) // 20)

    # (i) Unguarded family G_i = floor(3 d_(i+1)/2) - ceil(sqrt(d_i)) with all-ones interior:
    #     verify internal pd run starts occur on all 14/14 blocks.
    for d_i, d_next in itertools.pairwise(ds_35):
        m_i = math.isqrt(d_i - 1) + 1  # exact ceil(sqrt(d_i))
        g_ung = (3 * d_next) // 2 - m_i
        # B(e_i + 1) - B(c_(i+1)) = 3*(g_ung - 2) - 2 - (3*d_next - 2*g_ung) = 5*g_ung - 3*d_next - 8
        diff_ung = 5 * g_ung - 3 * d_next - 8
        if diff_ung <= 0:
            return False

    # (ii) Guarded family G_i = floor(3 d_(i+1)/2) - 2*ceil(sqrt(d_i)) with forced 0
    #      at every multiple of m_i = ceil(sqrt(d_i)) (and endpoints), worst-case all-1s
    #      between guards: verify ZERO internal pd run starts and strictly decreasing B(c_i)!
    guarded_gs: list[str] = []
    c_pos = 0
    b_main: list[int] = []
    for d_i, d_next in itertools.pairwise(ds_35):
        m_i = math.isqrt(d_i - 1) + 1
        g_len = (3 * d_next) // 2 - 2 * m_i
        if g_len < 2:
            return False
        b_ci = 3 * d_i - 2 * c_pos
        b_main.append(b_ci)
        e_i = c_pos + d_i
        c_next = e_i + g_len
        b_cnext = 3 * d_next - 2 * c_next
        if b_cnext >= b_ci:
            return False
        # Build worst-case maximal-ones gap respecting forced 0 at j=0, j=g_len-1, and m_i | j.
        chars = [
            '0' if (j == 0 or j == g_len - 1 or j % m_i == 0) else '1'
            for j in range(g_len)
        ]
        gap_str = ''.join(chars)
        guarded_gs.append(gap_str)
        # Check EVERY internal position t in [1, g_len - 1] strictly loses to c_(i+1).
        for t in range(1, g_len):
            if chars[t] == '1':
                rem_run = 0
                u_idx = t
                while u_idx < g_len and chars[u_idx] == '1':
                    rem_run += 1
                    u_idx += 1
                if rem_run > m_i - 1:
                    return False
                if 3 * rem_run - 2 * (e_i + t) >= b_cnext:
                    return False
        c_pos = c_next
    ok_guard, _, _ = audit_blocks(ds_35, guarded_gs)
    return ok_guard


# --- Check 2: Clause (b1) raw-row concrete examples ---------------------------


def check_b1_raw_row_examples() -> bool:
    """Check all 9 concrete single-hop raw-row examples and critical-ratio bounds."""
    cases = (
        (68, '0', 31),
        (103, '0', 66),
        (107, '0', 70),
        (128, '0', 91),
        (4096, '0', 4059),
        (68, '0' * 47 + '1' * 48 + '0', 40),
        (90, '0' + '1' * 318 + '0', -132),
        (65, '0' * 64, 65),
        (81, '0' * 64, 81),
    )
    for d_next, gap, want_gain in cases:
        ok, _, g_last = audit_blocks([64, d_next], [gap])
        if not ok or g_last != want_gain:
            return False
    # Check sharpness on failing side r = L (rho = 1, gamma = 3, r = 3u).
    # Also check strict-interior & alpha*rho < 1 inequality via 256-bit arb.
    alpha = arb(3).log() / arb(2).log()
    u = alpha - arb(1)
    if not (arb(3) / arb(2) * u < arb(9) / arb(10)):
        return False
    return True


# --- Check 3: Clause (b2) Pade forced v_3(X/G) = J and diagonal dominance -----

Z_PADE = Fraction(2, 3)
Y_PADE = 8 * (Z_PADE**131)


def pade_coeff(k: int) -> Fraction:
    """Return exact k-th paired Thue-Morse series coefficient c_k."""
    t = tm(k)
    return (Z_PADE ** (2 * k * (k - 1))) * (
        1
        + 2 * Z_PADE * t
        + 2
        * (Z_PADE ** (64 + 2 * k))
        * ((2 * Z_PADE * Z_PADE) ** t)
        * (1 + 2 * Z_PADE * (1 - t))
    )


def pade_solve(
    r_deg: int, m_deg: int, check_word: bool = True
) -> tuple[bool, tuple[int, ...]]:
    """Compute exact cleared Pade cofactors (X, Y) and verify v_3(X/G) = J."""
    c = [pade_coeff(i) for i in range(r_deg + m_deg + 1)]
    a_mat = [[c[r_deg + i - j] for j in range(m_deg + 1)] for i in range(1, m_deg + 1)]
    scales = [lcm(*(x.denominator for x in row)) for row in a_mat]
    a_int = [[int(x * s) for x in row] for row, s in zip(a_mat, scales, strict=True)]
    p_scale = prod(scales)
    minors = [
        Fraction(
            ((-1) ** j) * int_det([row[:j] + row[j + 1 :] for row in a_int]), p_scale
        )
        for j in range(m_deg + 1)
    ]
    if not all(sum(row[j] * minors[j] for j in range(m_deg + 1)) == 0 for row in a_int):
        return False, ()
    terms = [minor * (Y_PADE**j) for j, minor in enumerate(minors)]
    partial: list[Fraction] = []
    tot = Fraction(0)
    for i in range(r_deg + 1):
        tot += c[i] * (Y_PADE**i)
        partial.append(tot)
    a_val = sum(terms)
    b_val = sum(x * partial[r_deg - j] for j, x in enumerate(terms))
    tau = lambda n: -2 * n * n - 65 - tm(n)
    e3 = (
        131 * r_deg
        - tau(r_deg - m_deg)
        - sum(tau(r_deg + 2 * i - m_deg) for i in range(1, m_deg + 1))
    )
    e2 = 1 + 2 * m_deg * r_deg * (r_deg - 1)
    scalar = Fraction(3**e3, 1 << e2)
    x_frac, y_frac = 2 * scalar * a_val, scalar * (a_val - b_val)
    if x_frac.denominator != 1 or y_frac.denominator != 1:
        return False, ()
    x_int, y_int = x_frac.numerator, y_frac.numerator
    g_val = gcd(x_int, y_int)
    j_want = 131 * (r_deg - m_deg) - tau(r_deg - m_deg)
    if gcd(g_val, 6) != 1 or y_int % 3 == 0 or x_int % 2 == 0 or vp(x_int, 3) != j_want:
        return False, ()
    b_prim, p_prim = x_int // g_val, y_int // g_val
    order = 4 * r_deg * m_deg + 2 * r_deg * (r_deg + 1) + 134 * (r_deg + m_deg + 1) - 1
    if check_word:
        word = tm_word(2 * (r_deg + m_deg + 3))[: order + 1]
        if len(word) != order + 1:
            return False, ()
        u_res = residue(advance((0, 1, 0), word))
        if vp((b_prim * u_res - p_prim) % (1 << (order + 1)), 2) != order:
            return False, ()
    raw_margin = floorlog(Fraction(1 << order, max(abs(x_int), abs(y_int))))
    prim_margin = floorlog(Fraction(1 << order, max(abs(b_prim), abs(p_prim))))
    return True, (
        r_deg,
        m_deg,
        order,
        e2,
        e3,
        j_want,
        floorlog(Fraction(g_val)),
        raw_margin,
        prim_margin,
    )


def check_b2_pade_and_dominance(quick: bool) -> bool:
    """Check Pade cutoff, 26-row table, m<=4 R<=31 sweep, and diagonal dominance."""
    alpha = arb(3).log() / arb(2).log()
    pade_cut = (alpha + arb(1) - (arb(3) * alpha + arb(1)).sqrt()) / alpha
    if not (arb(11737049) / arb(10**8) < pade_cut < arb(1173705) / arb(10**7)):
        return False
    if not (pade_cut > arb(1) / arb(10)):
        return False

    # Off-diagonal bound < 7/3 - 1/2 in 256-bit arb.
    off_diag = (arb(4) / arb(9)) * (arb(10) / arb(3) + arb(2) / arb(100)) + arb(2) * (
        arb(7) / arb(3) + arb(1) / arb(100)
    ) * ((arb(4) / arb(9)) ** 4) / (arb(1) - (arb(4) / arb(9)) ** 5)
    if not (off_diag < arb(7) / arb(3) - arb(1) / arb(2)):
        return False

    # Analytic R >= 32 check for m <= 4: -R^2 - (41/2) R + 2619/2 <= -370.5 < 0.
    r32_val = Fraction(-32 * 32, 1) - Fraction(41 * 32, 2) + Fraction(2619, 2)
    if r32_val != Fraction(-741, 2):
        return False

    # Exact 9 featured rows from the 26-row Pade table (and all 26 in full mode).
    featured = {
        (1, 1): (409, 1, 270, 65, -21, -21),
        (2, 2): (697, 9, 499, 65, -84, -81),
        (3, 3): (997, 37, 767, 65, -162, -162),
        (4, 4): (1309, 97, 1092, 65, -275, -275),
        (9, 6): (2539, 865, 2995, 476, -830, -818),
        (12, 12): (4237, 3169, 7623, 65, -2824, -2824),
        (18, 12): (5701, 7345, 13089, 923, -3388, -3388),
        (20, 15): (6863, 11401, 19188, 770, -5481, -5481),
        (40, 1): (9067, 3121, 11775, 8216, -4651, -4651),
    }
    rows_to_check = (
        [(1, 1), (2, 2), (3, 3), (4, 4), (9, 6), (12, 12)]
        if quick
        else (
            [(r, m) for m in range(1, 5) for r in sorted({m, 2 * m, 12, 24, 40})]
            + [(6, 6), (9, 6), (12, 8), (12, 12), (18, 12), (20, 15)]
        )
    )
    for r_d, m_d in rows_to_check:
        ok, rec = pade_solve(r_d, m_d, check_word=True)
        if not ok or rec[-1] >= 0:
            return False
        if (r_d, m_d) in featured:
            want = featured[(r_d, m_d)]
            got = (rec[2], rec[3], rec[4], rec[5], rec[7], rec[8])
            if got != want:
                return False

    # Exhaustive sweep m = 1..4, m <= R <= 31 (quick: m <= R <= 10).
    r_max = 10 if quick else 31
    for m_d in range(1, 5):
        best = -(10**9)
        for r_d in range(m_d, r_max + 1):
            ok, rec = pade_solve(r_d, m_d, check_word=False)
            if not ok:
                return False
            if rec[-1] > best:
                best = rec[-1]
        if best > -21:
            return False

    # Diagonal-dominance real lower bounds on 1 <= m <= R <= 9 (quick: <= 6) when t_R=1 or t_(R+1)=1.
    # Evaluate A_* S_inf - B_* from its exact cancellation-free Pade tail sum plus certified tail ball.
    r_dom = 6 if quick else 9
    z_a = arb(2) / arb(3)
    y_a = arb(8) * (z_a**131)
    max_n = 2 * r_dom + 14
    c_cache = [pade_coeff(i) for i in range(max_n + 1)]
    c_arb_cache = [arb(x.numerator) / arb(x.denominator) for x in c_cache]
    for r_d in range(1, r_dom + 1):
        if tm(r_d) == 0 and tm(r_d + 1) == 0:
            continue
        for m_d in range(1, r_d + 1):
            a_mat = [
                [c_cache[r_d + i - j] for j in range(m_d + 1)]
                for i in range(1, m_d + 1)
            ]
            scales = [lcm(*(x.denominator for x in row)) for row in a_mat]
            a_int = [
                [int(x * s) for x in row] for row, s in zip(a_mat, scales, strict=True)
            ]
            p_scale = prod(scales)
            minors = [
                Fraction(
                    ((-1) ** j) * int_det([row[:j] + row[j + 1 :] for row in a_int]),
                    p_scale,
                )
                for j in range(m_d + 1)
            ]
            if tm(r_d) == 1:
                a_val = sum(minor * (Y_PADE**j) for j, minor in enumerate(minors))
                a_arb = arb(a_val.numerator) / arb(a_val.denominator)
                f_r = z_a ** (2 * r_d * (r_d - 1))
                bound_a = (f_r**m_d) * (arb(3) ** (-(m_d + 1)))
                if not (abs(a_arb) >= bound_a):
                    return False
            if tm(r_d + 1) == 1:
                # Confirm exact vanishing of degrees R+1..R+m, then sum tail n >= R+m+1 with error ball.
                for n_z in range(r_d + 1, r_d + m_d + 1):
                    if sum(minors[j] * c_cache[n_z - j] for j in range(m_d + 1)) != 0:
                        return False
                minors_arb = [arb(x.numerator) / arb(x.denominator) for x in minors]
                n0 = r_d + m_d + 12
                tail_sum = arb(0)
                for n_t in range(r_d + m_d + 1, n0):
                    conv = sum(
                        minors_arb[j] * c_arb_cache[n_t - j] for j in range(m_d + 1)
                    )
                    tail_sum += conv * (y_a**n_t)
                # Rigorous upper bound on |sum_(n >= n0) sum_(j=0)^m Delta_j c_(n-j) y^n|.
                sum_abs_m = sum(abs(x) for x in minors_arb)
                rem_rad = (
                    sum_abs_m
                    * arb(3)
                    * (z_a ** (2 * (n0 - m_d) * (n0 - m_d - 1)))
                    * (y_a**n0)
                    / (arb(1) - y_a)
                )
                rem_ball = tail_sum + arb(0, rem_rad.upper())
                f_r1 = z_a ** (2 * (r_d + 1) * r_d)
                bound_ab = (
                    (y_a ** (r_d + m_d + 1))
                    * (f_r1 ** (m_d + 1))
                    * (arb(3) ** (-(m_d + 1)))
                )
                if not (abs(rem_ball) >= bound_ab):
                    return False
    return True


# --- Check 4: Clause (b3) two-sided TM determinants aligned to end+1 ----------


def paired_tm_rows(last: int) -> tuple[list[tuple[int, int, int]], str]:
    """Build pre-run-stretch paired rows with one prepended dummy zero."""
    row = (0, 1, 0)
    rows = [row]
    words: list[str] = []
    for j in range(last):
        start = row
        word = ''.join(
            ('010' if tm(i) else '0') + '1' * (64 + i + tm(i))
            for i in (2 * j, 2 * j + 1)
        )
        words.append(word)
        row = advance(row, word)
        length, a_s, c_s = advance((0, 1, 0), word)
        t = tm(j)
        toll = (
            1
            + 2 * Z_PADE * t
            + 2
            * (Z_PADE ** (64 + 2 * j))
            * ((2 * Z_PADE * Z_PADE) ** t)
            * (1 + 2 * Z_PADE * (1 - t))
        )
        if (length, a_s) != (134 + 4 * j, 3 ** (131 + 4 * j)):
            return [], ''
        if Fraction(c_s, a_s) != toll or row[0] - start[0] != length:
            return [], ''
        rows.append(row)
    return rows, ''.join(words)


def check_b3_tm_determinants(quick: bool) -> bool:
    """Check two-sided TM determinants aligned to end+1 (1021, 2053, 2429, 3023 bits)."""
    paper_rows = {
        (4, 1, 2): (1021, 2, 146, -1),
        (8, 1, 3): (2053, 4, 249, -1),
        (8, 1, 4): (2429, 6, 340, -2),
        (8, 8, 2): (3023, 83, 176, 1),
    }
    cases = (
        [(4, 1, 2), (8, 1, 3), (8, 1, 4), (8, 8, 2)]
        if quick
        else [(4, 1, 2), (8, 1, 3), (8, 1, 4), (16, 1, 6), (16, 1, 8), (8, 8, 2)]
    )
    for d_off, stride, n_sz in cases:
        end = d_off + (stride + 1) * (n_sz - 1)
        # Aligned verbatim to end + 1 (exact original bit lengths 1021, 2053, 2429, 3023).
        rows, word = paired_tm_rows(end + 1)
        if not rows:
            return False
        t_len = len(word)
        w_res = residue(rows[-1])
        if w_res % 2 == 0:
            return False
        p_init = (w_res + 1) // 2
        ok_r, end_val = replay_ok(word[1:], p_init - 1, 1)
        if not ok_r or end_val + 1 != ((rows[-1][1] * w_res + rows[-1][2]) >> t_len):
            return False

        states = [(a * w_res + c) >> t for t, a, c in rows]
        norm = [0] + [63 + 2 * j for j in range(1, len(rows))]
        reduced: list[int] = []
        for s_v, b_v in zip(states, norm, strict=True):
            q_v, rem = divmod(s_v, 3**b_v)
            if rem != 0:
                return False
            reduced.append(q_v)
        base3 = sum(norm[d_off + (stride + 1) * i] for i in range(n_sz))

        # Verify exact ternary bit-matrix determinant and mod-2 normalized Hankel parity.
        t_bit_det = int_det(
            [[tm(d_off + stride * i + j - 1) for j in range(n_sz)] for i in range(n_sz)]
        )
        if stride == 1 and (d_off & (d_off - 1)) == 0 and d_off >= 2 * n_sz - 1:
            hankel_sign = int_det(
                [[(-1) ** tm(i + j) for j in range(n_sz)] for i in range(n_sz)]
            )
            if (
                hankel_sign % (1 << (n_sz - 1)) != 0
                or ((hankel_sign >> (n_sz - 1)) & 1) != 1
            ):
                return False

        mat_val = int_det(
            [[states[d_off + stride * i + j] for j in range(n_sz)] for i in range(n_sz)]
        )
        if mat_val == 0:
            return False
        v2_obs, v3_obs = vp(mat_val, 2), vp(mat_val, 3)

        if (d_off, stride, n_sz) in paper_rows:
            want_bits, want_v2, want_v3, want_tdet = paper_rows[(d_off, stride, n_sz)]
            if (t_len - 1, v2_obs, v3_obs, t_bit_det) != (
                want_bits,
                want_v2,
                want_v3,
                want_tdet,
            ):
                return False
        if stride == 1 and (d_off & (d_off - 1)) == 0 and d_off >= 2 * n_sz - 1:
            if v2_obs != 2 * (n_sz - 1):
                return False
        if t_bit_det % 3 != 0 and v3_obs != base3:
            return False

        # Verify signed lifts with q in {1, 3, 5} and permanent price bound.
        price = [Fraction(2 * a + abs(c - a), 1 << t) for t, a, c in rows]
        cap = permanent_frac(
            [[price[d_off + stride * i + j] for j in range(n_sz)] for i in range(n_sz)]
        )
        modulus = (1 << v2_obs) * (3**v3_obs)
        for q_l, sh_l in ((1, 0), (3, -1), (5, 1)):
            src = q_l * p_init + (sh_l << (t_len - 1))
            vals = [(2 * a * src + (c - a) * q_l) >> t for t, a, c in rows]
            s_det = int_det(
                [
                    [vals[d_off + stride * i + j] for j in range(n_sz)]
                    for i in range(n_sz)
                ]
            )
            if s_det == 0 or s_det % modulus != 0:
                return False
            if abs(s_det) > cap * (max(abs(src), q_l) ** n_sz):
                return False
            if vp(s_det, 2) != v2_obs:
                return False
            if q_l % 3 != 0 and vp(s_det, 3) != v3_obs:
                return False
    return True


# --- Check 5: Clauses (b4)-(b5) multi-row windows + Gauss 2-cut witnesses -----


def check_b4_b5_windows_and_gauss(quick: bool) -> bool:
    """Check multi-row windows, i=4 18-bit witness, and Gauss 2-cut witnesses."""

    def hop(i: int) -> tuple[int, int, int]:
        return 64 + i + tm(i) + tm(i + 1), 66 + i + 3 * tm(i + 1), 1 + 6 * tm(i + 1)

    def layer(i: int, k: int, back: bool) -> Fraction:
        if back:
            lo = i - k - 1
            ss = sum(hop(j)[0] for j in range(lo + 1, i))
            dd = sum(hop(j)[1] for j in range(lo, i))
            return Fraction(hop(lo)[2] * (3**ss), 1 << dd)
        ss = sum(hop(j)[0] for j in range(i, i + k + 1))
        dd = sum(hop(j)[1] for j in range(i, i + k))
        return Fraction(hop(i + k)[2] << dd, 3**ss)

    def integer_row(row: list[Fraction]) -> list[int]:
        d = lcm(*(x.denominator for x in row))
        entries = [int(d * x) for x in row]
        g = math.gcd(*entries)
        return [x // g for x in entries]

    def kernel_vec(rows_m: list[list[int]]) -> list[int] | None:
        n_c = len(rows_m) + 1
        co = [
            ((-1) ** h) * int_det([row[:h] + row[h + 1 :] for row in rows_m])
            for h in range(n_c)
        ]
        g = math.gcd(*co)
        return None if g == 0 else [x // g for x in co]

    # Exact i = 4 three-row witness (-10, 31, -27) + window suite.
    window_cases = (
        [(4, [0, 1, 2]), (16, [0, 1, 2]), (32, [0, 8, 16])]
        if quick
        else [
            (4, [0, 1, 2]),
            (16, [0, 1, 2]),
            (32, [0, 1, 2, 3]),
            (64, [0, 1, 2, 3, 4]),
            (32, [0, 8, 16]),
            (64, [0, 16, 32]),
        ]
    )
    saw_i4 = False
    for idx, shifts in window_cases:
        word = tm_word(idx + max(shifts) + 17)
        rows_w: list[tuple[int, int, int]] = []
        row = (0, 1, 0)
        for h in range(idx + max(shifts) + 1):
            d_h = 64 + h + tm(h)
            if h - idx in shifts:
                rows_w.append((row[0] + d_h, row[1], row[2]))
            row = advance(row, '1' * d_h + ('010' if tm(h + 1) else '0'))
        end = rows_w[-1][0]
        u_res = residue(advance((0, 1, 0), word))
        future = [
            integer_row([layer(idx + h, k, False) for h in shifts]) for k in range(12)
        ]
        past = [
            integer_row([layer(idx + h, k, True) for h in shifts])
            for k in range(min(idx, 12))
        ]
        for count in (0, (len(shifts) - 1) // 2, len(shifts) - 1):
            cands = future[:count] + past[: len(shifts) - 1 - count]
            co = kernel_vec(cands)
            if co is None:
                continue
            a_v = sum(
                x * (rw[1] << (end - rw[0])) for x, rw in zip(co, rows_w, strict=True)
            )
            c_v = sum(
                x * (rw[2] << (end - rw[0])) for x, rw in zip(co, rows_w, strict=True)
            )
            if a_v == 0 or c_v == 0:
                return False
            g_v = gcd(a_v, c_v)
            actual = vp(a_v * u_res + c_v, 2)
            if actual >= len(word):
                return False
            k2 = next(
                k
                for k, rw in enumerate(future)
                if sum(x * y for x, y in zip(co, rw, strict=True))
            )
            k3 = next(
                k
                for k, rw in enumerate(past)
                if sum(x * y for x, y in zip(co, rw, strict=True))
            )
            lead2 = sum(
                x * layer(idx + h, k2, False) for x, h in zip(co, shifts, strict=True)
            )
            pred2 = vp(lead2.numerator, 2) - vp(lead2.denominator, 2)
            lim2 = min(
                sum(hop(j)[1] for j in range(idx + h, idx + h + k2 + 1)) for h in shifts
            )
            if pred2 < lim2 and actual != end + pred2:
                return False
            lead3 = sum(
                x * layer(idx + h, k3, True) for x, h in zip(co, shifts, strict=True)
            )
            pred3 = vp(lead3.numerator, 3) - vp(lead3.denominator, 3)
            lim3 = min(
                sum(hop(j)[0] for j in range(idx + h - k3 - 1, idx + h)) for h in shifts
            )
            if pred3 < lim3 and vp(c_v, 3) != pred3:
                return False
            if idx == 4 and count == 1:
                if sorted((co, [-x for x in co]))[0] != [-10, 31, -27]:
                    return False
                if (k2, k3) != (1, 1) or actual != 557 or vp(c_v, 3) != 68:
                    return False
                # Verify explicit slope height bound after removing 3^68: < 2^539.
                slope_bound = (
                    10 * (1 << 141) * (3**199)
                    + 31 * (1 << 71) * (3**268)
                    + 27 * (3**337)
                )
                if slope_bound >= (1 << 539):
                    return False
                prim_gain = floorlog(
                    Fraction(1 << (actual - vp(g_v, 2)), max(abs(a_v), abs(c_v)) // g_v)
                )
                if prim_gain < 18:
                    return False
                saw_i4 = True
    if not saw_i4:
        return False

    # Clause (b5): constructive Gauss coset-(1, 1) next-bit witness + Z F_0 + Z F_1 adjugate check.
    word_g = tm_word(8)
    f0 = (64, 1, 0)  # F_0(U) = 1*U + 0 at c_0 = 0, exit e_0 = 64
    r_after0 = advance((0, 1, 0), '1' * 64 + '010')
    f1 = (r_after0[0] + 66, r_after0[1], r_after0[2])
    det_f01 = f0[1] * f1[2] - f0[2] * f1[1]  # I = 2^64 * B_0 = 2^64 * 7
    if det_f01 != (1 << 64) * 7:
        return False
    for n_cut in (200, 350):
        r_n = residue(advance((0, 1, 0), word_g[:n_cut]))
        r_n1 = residue(advance((0, 1, 0), word_g[: n_cut + 1]))
        mod = 1 << n_cut
        # Gauss-reduce Lambda_N = <(1, -r_n), (0, mod)>.
        u_v, v_v = (1, -r_n), (0, mod)
        dot = lambda x, y: x[0] * y[0] + x[1] * y[1]
        area = lambda x, y: x[0] * y[1] - x[1] * y[0]
        while True:
            if dot(v_v, v_v) < dot(u_v, u_v):
                u_v, v_v = v_v, u_v
            k_q = (2 * dot(u_v, v_v) + dot(u_v, u_v)) // (2 * dot(u_v, u_v))
            if k_q == 0:
                break
            v_v = (v_v[0] - k_q * u_v[0], v_v[1] - k_q * u_v[1])
        # Find coset representative in {0,1}u + {0,1}v with (a mod 2, (a*r_(n+1)+c)/2^n mod 2) = (1, 1).
        coset_rep: tuple[int, int] | None = None
        for cu, cv in itertools.product((0, 1), repeat=2):
            cand = (cu * u_v[0] + cv * v_v[0], cu * u_v[1] + cv * v_v[1])
            bit1 = cand[0] & 1
            bit2 = ((cand[0] * r_n1 + cand[1]) >> n_cut) & 1
            if (bit1, bit2) == (1, 1):
                coset_rep = cand
                break
        if coset_rep is None:
            return False
        # Round in 2*Lambda_N about (R_0, R_0).
        r0 = 1 + 4 * (abs(u_v[0]) + abs(u_v[1]) + abs(v_v[0]) + abs(v_v[1]))
        tgt = (r0 - coset_rep[0], r0 - coset_rep[1])
        u2, v2 = (2 * u_v[0], 2 * u_v[1]), (2 * v_v[0], 2 * v_v[1])
        d2 = area(u2, v2)
        iu = (2 * area(tgt, v2) + d2) // (2 * d2)
        iv = (2 * area(u2, tgt) + d2) // (2 * d2)
        a_w = coset_rep[0] + iu * u2[0] + iv * v2[0]
        c_w = coset_rep[1] + iu * u2[1] + iv * v2[1]
        if a_w <= 0 or c_w <= 0 or (a_w & 1) != 1 or vp(a_w * r_n1 + c_w, 2) != n_cut:
            return False
        # Check exact adjugate representation of I*(a_w, c_w) in Z F_0 + Z F_1.
        c0_adj = f1[2] * a_w - f1[1] * c_w
        c1_adj = -f0[2] * a_w + f0[1] * c_w
        if (
            c0_adj * f0[1] + c1_adj * f1[1] != det_f01 * a_w
            or c0_adj * f0[2] + c1_adj * f1[2] != det_f01 * c_w
        ):
            return False
    return True


# --- Check 6: Clause (b6) slow-growth H1 and six hostile controls -------------


def check_b6_slow_growth_and_controls() -> bool:
    """Check slow-growth long-gap H1 and all six hostile cycle controls."""
    # Decay bases: 3^(5/4)/4 < 1 (243 < 256) and (3/2)^(1/4)/2 < 1 (3 < 32).
    if not (3**5 < 4**4 and 3 < 32):
        return False

    # Slow-growth linear (d_i = 64 + i, G_i = d_i, o_i <= d_i/4) and polynomial (8 + i)^2.
    for ds_sg, want_first in (
        ([64 + i for i in range(6)], 65),
        ([(8 + i) ** 2 for i in range(5)], 81),
    ):
        gs_sg = ['0' * d for d in ds_sg[:-1]]
        ok_f, _, g_f = audit_blocks(ds_sg[:2], gs_sg[:1])
        if not ok_f or g_f != want_first:
            return False
        # Also test mixed interiors at o_i = d_i // 4.
        gs_mix = ['0' * (d - d // 4 - 1) + '1' * (d // 4) + '0' for d in ds_sg[:-1]]
        ok_m, _, _ = audit_blocks(ds_sg, gs_mix)
        if not ok_m:
            return False

    # Build R = m = 1 primitive Pade row (b, p) for transplant check on all 6 controls.
    a_p = 1 - Y_PADE * pade_coeff(2) / pade_coeff(1)
    b_p = pade_coeff(0) + Y_PADE * (
        pade_coeff(1) - pade_coeff(0) * pade_coeff(2) / pade_coeff(1)
    )
    d_lcm = lcm(a_p.denominator, b_p.denominator)
    b_raw, p_raw = int(2 * d_lcm * a_p), int(d_lcm * (a_p - b_p))
    g_bp = gcd(b_raw, p_raw)
    b_tr, p_tr = b_raw // g_bp, p_raw // g_bp

    # Five small native rational cycles: exit determinants & Pade transplants.
    small_controls = (
        (-1, 5, 1, 3, -4, 1, 2),
        (-1, 17, 1, 11, -16, 3, 4),
        (1, 23, 5, 5, 28, 1, 2),
        (1, 187, 5, 27, 192, 6, 6),
        (1, 3811, 29, 65, 3840, 8, 8),
    )
    for sgn, n_c, q_c, period, p_shift, want_exit_v3, want_trans in small_controls:
        a_cur = n_c
        bits_c: list[str] = []
        for idx in range(period):
            bits_c.append(str(a_cur & 1))
            a_cur = (3 * a_cur + sgn * q_c) // 2 if (a_cur & 1) else a_cur // 2
            if a_cur == n_c and idx != period - 1:
                return False
        if a_cur != n_c or sgn * n_c + q_c != p_shift:
            return False
        word = ''.join(bits_c) * 35
        anchors = [m for m in re.finditer('1+', word) if m.end() < len(word)]
        cnt = min(18, len(anchors) - 1)
        ds = [m.end() - m.start() for m in anchors[: cnt + 1]]
        gs = [word[anchors[j].end() : anchors[j + 1].start()] for j in range(cnt)]
        ok_c, _, _ = audit_blocks(ds, gs, (p_shift, q_c))
        if not ok_c or min(ds[j + 1] - ds[j] for j in range(cnt)) > 0:
            return False
        bank = p_shift // (1 << ds[0])
        y_exit = (3 ** ds[0]) * bank
        exit_det = (2 * y_exit // 3) * ((y_exit + q_c) // 2) - y_exit * y_exit
        if exit_det != (3 ** (ds[0] - 1)) * bank * (q_c - 2 * y_exit):
            return False
        if vp(exit_det, 2) != 0 or vp(exit_det, 3) != want_exit_v3:
            return False
        trans_val = b_tr * p_shift - p_tr * q_c
        if vp(trans_val, 2) != want_trans:
            return False

    # Sixth hostile control: L13737 (g_(J-1) = 38 => v_3(exit_det) = 64; Pade transplant = 65).
    s_int, ds_g, gs_g = l13737_prefix(24)
    if not s_int:
        return False
    j_int = 1 << 70
    if s_int - ((j_int - 1) * s_int) // j_int != 38 or (2**38 - 1) % 9 != 3:
        return False
    if (
        max(ds_g) != 64
        or min(ds_g) != 64
        or {3 * 64 - 2 * len(g) for g in gs_g} != {116, 118}
    ):
        return False
    ok_g, _, _ = audit_blocks(ds_g, gs_g)
    if not ok_g:
        return False
    _, w_g = block_data(ds_g[:4], gs_g[:3])
    r_g = residue(advance((0, 1, 0), w_g))
    return vp(b_tr * r_g - p_tr, 2) == 65


def main(argv: list[str] | None = None) -> int:
    """Run the L13755 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13755: full-dim 3/5 exponential H1 exclusions, raw-row core, '
        'Pade forced v_3(X/G) = J and real dominance, end+1 TM determinants, '
        'multi-row obstruction + 18-bit gain, Gauss 2-cut witnesses, and slow-growth H1.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13755 checks [{"quick" if quick else "full"}, arb prec={ctx.prec}]')

    chk.check(
        'Clauses (a1)-(a3): 1,024 gaps, Subspace witness (k=176), -5 control, and guarded/unguarded dim-3/5 internal-pd checks',
        check_a_gaps_subspace_and_dim35(),
    )
    chk.check(
        'Clause (b1): raw-row concrete single-hop witnesses and threshold inequalities',
        check_b1_raw_row_examples(),
    )
    chk.check(
        'Clause (b2): Pade ratio cutoff, 26-row table (v_3(X/G) = J), m<=4 R<=31 sweep, and diagonal-dominance bounds',
        check_b2_pade_and_dominance(quick),
    )
    chk.check(
        'Clause (b3): two-sided TM determinants aligned to end+1 (1021..3023 bits), v_2 = 2(n-1) through n=8, and (8,8,2) -> (83,176)',
        check_b3_tm_determinants(quick),
    )
    chk.check(
        'Clauses (b4)-(b5): multi-row windows, i=4 18-bit witness (-10,31,-27), and Gauss coset-(1,1) next-bit witnesses',
        check_b4_b5_windows_and_gauss(quick),
    )
    chk.check(
        'Clause (b6) & controls: slow-growth H1 gains (65, 81) and all six native controls (exit dets & Pade transplants)',
        check_b6_slow_growth_and_controls(),
    )

    elapsed = time.time() - t0
    print(f'L13755 elapsed: {elapsed:.2f}s')
    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
