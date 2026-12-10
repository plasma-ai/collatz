#!/usr/bin/env python3
"""Zero-assert 256-bit flint.arb, exact int/Fraction, and fmpq_mat verification for L13770.

Verifies:
  1. Tight 256-bit flint.arb enclosures for every printed constant in L13770:
     - alpha, delta, gamma_14, gamma_30 (AL Table 2.2 sum = 9788).
     - Ballot entrance powers & log savings for g in {gamma_14, gamma_30, 1}.
     - Deep-arrival cutoff 0.863/gamma_30 + 1/(sigma*(sigma-1)) = 3.0315417658....
     - Clocked o(X^1.04) endpoints 0.0873107904... (depth-14) and 0.10188486336... (depth-30).
     - L13741 AP moment floors 0.2118046588..., 0.1495763773..., 4.9374418990....
  2. Physical entrance alignment, source-AP partitions, fixed-clock shrink,
     exact depth-14 width B_14 = 149 (3^14 = 4,782,969 residues; depth-10 +
     direct recursion in --quick), and 131,072 stopped prefixes injecting into
     the full-horizon ballot language.
  3. Strict AP sink partitions, sterile exit load = 1, moment sandwich,
     all-carry early localization, exact >= k-shortcut completed-run cover
     implying full-horizon liveness, and all three physical Cheeger bridges.
  4. Odd-level Dirichlet bijection & 3x+5 (1,1)->-1 hole, full row rank of
     Q - P_N(1) (ternary and quinary), exact rational verification of coherent
     lifting P_N(ker Q_N) = ker Q_(N/3) (3 | N) / R^N (3 nmid N) across 24
     (N, d) pairs, finite chain mixing, CRT phase splitting, trace 13/15
     non-reset obstruction, mod-5 Gauss floor 1/sqrt(5), and dyadic gap balance.
  5. AP-restricted L13741 tilted-moment transport into 2 mod 5 and 840 CRT
     own-length escaping singletons across composite moduli.
"""

from __future__ import annotations

import math
import sys
from collections import Counter
from fractions import Fraction
from itertools import product

import flint

from tools.core.harness import Checker, evidence_parser

flint.ctx.dps = 80

AL_W_PLUS_30: tuple[int, ...] = (
    1,
    10,
    53,
    174,
    408,
    708,
    1053,
    1310,
    1382,
    1279,
    1025,
    749,
    517,
    359,
    251,
    174,
    111,
    70,
    50,
    35,
    24,
    14,
    10,
    6,
    5,
    3,
    2,
    2,
    1,
    1,
    1,
)


# ---------------------------------------------------------------------------
# Shared maps and compact L13769 ternary transport helper
# ---------------------------------------------------------------------------


def step_d(x: int, d: int) -> int:
    """Ternary shortcut step T_d(x)."""
    return (3 * x + d) >> 1 if (x & 1) else x >> 1


def odd_part(n: int) -> int:
    """Strip all factors of 2 from positive integer n."""
    return n >> ((n & -n).bit_length() - 1)


def run_step_d(n: int, d: int) -> tuple[int, int]:
    """Compressed run map F(n) returning (next_odd, shortcuts_spent)."""
    if n == 1 and d == -1:
        return 1, 1
    steps = 0
    x = n
    while x & 1:
        x = (3 * x + d) >> 1
        steps += 1
    g = (x & -x).bit_length() - 1
    return x >> g, steps + g


def ord2(m: int) -> int:
    """Multiplicative order of 2 modulo odd m >= 1."""
    if m == 1:
        return 1
    t, z = 1, 2 % m
    while z != 1:
        t += 1
        z = (2 * z) % m
    return t


def split_p(n: int, p: int) -> tuple[int, int]:
    """Return (v_p(n), n / p^v_p(n))."""
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v, n


DIGITS: tuple[int, ...] = tuple(1 << j for j in range(6))
BASE_DIGITS: dict[int, tuple[int, int, int]] = {
    a + 3 * b + 9 * c: (a, b, c) for a, b, c in product(DIGITS, repeat=3)
}


def transport_predecessor(
    modulus: int, residue: int, carry: int, x: int
) -> tuple[int, int]:
    """Construct AP ancestor n == residue mod modulus reaching fertile x via L13769(b1)."""
    a, odd = split_p(modulus, 2)
    b, m = split_p(odd, 3)
    rep = 1 + (residue - 1) % modulus
    u, w = rep, 0
    for _ in range(a):
        w += u & 1
        u = step_d(u, carry)
    ell = ord2(m)
    period_l = math.lcm(ell, 2 * (3 ** max(0, b + w - 1)))
    s = 1 + split_p(period_l, 3)[0]
    rows = [(12, 94)]
    while rows[-1][1] - rows[-1][0] < 2 * m:
        lo, hi = rows[-1]
        rows.append((3 * lo + 32, 3 * hi + 1))
    h = 2 + len(rows)
    mod3 = 3**s
    j = max(1, (2 * u + 2).bit_length())
    while (pow(2, j, mod3) * x + carry) % mod3 != 0:
        j += 1
    z = x << j
    start = z % m
    inv3_m = pow(3, -1, m) if m > 1 else 0
    for _ in range(s):
        start = ((2 * start - carry) * inv3_m) % m if m > 1 else 0
    target_m = ((start - pow(3, h, m) * u) * pow(carry, -1, m)) % m if m > 1 else 0
    lo_top = rows[-1][0]
    nv = lo_top + (target_m - lo_top) % m
    if nv % 3 == 0:
        nv += m
    digits: list[int] = []
    for prev_lo, prev_hi in reversed(rows[:-1]):
        dig = next(
            d_val
            for d_val in DIGITS
            if (nv - d_val) % 3 == 0
            and (nv - d_val) % 9 != 0
            and prev_lo <= (nv - d_val) // 3 <= prev_hi
        )
        digits.append(dig)
        nv = (nv - dig) // 3
    ds = digits + list(BASE_DIGITS[nv])
    exps = [v.bit_length() - 1 for v in ds]
    f = exps[-1] % ell
    gaps = [1] * s + [(old - new) % ell for old, new in zip([0, *exps], exps)]
    gaps = [4 + (g - 4) % period_l for g in gaps]
    wanted = (u * pow(2, -f, mod3)) % mod3
    targets: list[int] = []
    for g in reversed(gaps):
        targets.append(wanted)
        wanted = ((3 * wanted + carry) * pow(2, -g, mod3)) % mod3
    mod3_next = 3 * mod3
    for g, r_next in zip(gaps, reversed(targets)):
        e = next(
            g + i * period_l
            for i in range(3)
            if (
                pow(2, g + i * period_l, mod3_next) * (z % mod3_next)
                - carry
                - 3 * r_next
            )
            % mod3_next
            == 0
        )
        z = ((z << e) - carry) // 3
        j += e
    z <<= f
    j += f
    offset = (z - u) // (3**w)
    return rep + (offset << a), j + a


# ---------------------------------------------------------------------------
# 1. Tight 256-bit flint.arb exponents
# ---------------------------------------------------------------------------


def check_tight_exponents(chk: Checker) -> None:
    """Certify all printed constants in L13770 with tight digit-covering arb brackets."""
    ln2 = flint.arb(2).log()
    ln3 = flint.arb(3).log()
    sigma = ln3 / ln2
    p = ln2 / ln3
    q = flint.arb(1) - p
    alpha = -(p * p.log() + q * q.log()) / ln2
    delta = flint.arb(1) - alpha
    gamma_14 = flint.arb(149).log() / (flint.arb(14) * ln2)
    gamma_30 = flint.arb(9788).log() / (flint.arb(30) * ln2)

    chk.check(
        'AL Table 2.2 sum(w^+(30)) == 9788 and gamma_14, gamma_30 tight arb brackets',
        len(AL_W_PLUS_30) == 31
        and sum(AL_W_PLUS_30) == 9788
        and bool(flint.arb('0.5156548943') < gamma_14 < flint.arb('0.5156548944'))
        and bool(flint.arb('0.4418932795') < gamma_30 < flint.arb('0.4418932796')),
    )

    pow_14 = delta / (gamma_14 + delta)
    log_14 = flint.arb(3) * gamma_14 / (flint.arb(2) * (gamma_14 + delta))
    pow_30 = delta / (gamma_30 + delta)
    log_30 = flint.arb(3) * gamma_30 / (flint.arb(2) * (gamma_30 + delta))
    pow_1 = delta / (flint.arb(1) + delta)
    log_1 = flint.arb(3) / (flint.arb(2) * (flint.arb(1) + delta))

    chk.check(
        'Clause (b) entrance exponents & log savings (depth-14, depth-30, cutoff g=1)',
        bool(flint.arb('0.0884647848') < pow_14 < flint.arb('0.0884647849'))
        and bool(flint.arb('1.3673028227') < log_14 < flint.arb('1.3673028228'))
        and bool(flint.arb('0.1017292789') < pow_30 < flint.arb('0.1017292790'))
        and bool(flint.arb('1.3474060816') < log_30 < flint.arb('1.3474060817'))
        and bool(flint.arb('0.0476593840') < pow_1 < flint.arb('0.0476593841'))
        and bool(flint.arb('1.4285109239') < log_1 < flint.arb('1.4285109240')),
    )

    deep_863 = flint.arb('0.863') / gamma_30 + flint.arb(1) / (
        sigma * (sigma - flint.arb(1))
    )
    clk_14 = (flint.arb('1.04') - alpha) / (flint.arb(2) * gamma_14)
    clk_30 = (flint.arb('1.04') - alpha) / (flint.arb(2) * gamma_30)
    chk.check(
        'Clause (c) deep-arrival cutoff (3.0315417658...) and clocked endpoints (0.0873107904..., 0.10188486336...)',
        bool(flint.arb('3.0315417658') < deep_863 < flint.arb('3.0315417659'))
        and bool(flint.arb('0.0873107904') < clk_14 < flint.arb('0.0873107905'))
        and bool(flint.arb('0.10188486336') < clk_30 < flint.arb('0.10188486337')),
    )

    k_star = flint.arb(2) / (flint.arb(2) - sigma)

    def f_tilt(rho: flint.arb) -> flint.arb:
        return (
            rho * (flint.arb(2) * p).log()
            + (flint.arb(1) - rho) * (flint.arb(2) * q).log()
        ) / ln2

    m_c1 = k_star * f_tilt(flint.arb(1) / flint.arb(2)) + (
        flint.arb(20) - k_star
    ) * f_tilt(ln2 / (flint.arb(22) / flint.arb(7)).log())
    m_c5 = k_star * f_tilt(flint.arb(1) / flint.arb(2)) + (
        flint.arb(20) - k_star
    ) * f_tilt(flint.arb(3) / flint.arb(5))
    m_cm1 = (q.log() + flint.arb(19) * (flint.arb(2) * p).log()) / ln2
    chk.check(
        'Clause (e) L13741 AP moment floors (0.2118046588..., 0.1495763773..., 4.9374418990...)',
        bool(flint.arb('0.2118046588') < m_c1 < flint.arb('0.2118046589'))
        and bool(flint.arb('0.1495763773') < m_c5 < flint.arb('0.1495763774'))
        and bool(flint.arb('4.9374418990') < m_cm1 < flint.arb('4.9374418991')),
    )


# ---------------------------------------------------------------------------
# 2. Physical entrance alignment, depth-14 width, and ballot stopping
# ---------------------------------------------------------------------------


def stop_entrance(n: int, pool_m: int, d: int, horizon: int) -> tuple[int, int] | None:
    """First entrance <= pool_m within horizon steps."""
    for j in range(horizon + 1):
        if n <= pool_m:
            return j, n
        n = step_d(n, d)
    return None


def exact_b_depth(v: int, depth: int) -> int:
    """Exact recursive count b_depth(v)."""
    if depth == 0:
        return 1
    ans = exact_b_depth(2 * v, depth - 1)
    if v % 3 == 2:
        ans += exact_b_depth((2 * v - 1) // 3, depth - 1)
    return ans


def check_entrance_and_widths(chk: Checker, quick: bool) -> None:
    """Verify Clause (b) entrance alignment, AP partition, depth-14 width, ballot injection."""
    ent_ok = True
    for d_carry in (1, -1, 5):
        for n in (101, 311, 1001, 8201):
            a_val, j_steps = transport_predecessor(7, 3, d_carry, n)
            for pool_m in (20, 60):
                v = stop_entrance(n, pool_m, d_carry, 400)
                w = stop_entrance(a_val, pool_m, d_carry, 400 + j_steps)
                if w != (None if v is None else (v[0] + j_steps, v[1])):
                    ent_ok = False
            z = a_val
            for _ in range(j_steps + 1):
                if z == n:
                    break
                z, _ = run_step_d(z, d_carry)
            if z != n:
                ent_ok = False
        r_lim = 4096
        for pool_m in (64, 256):
            rows = [Counter() for _ in range(7)]
            full: Counter[int] = Counter()
            for n in range(pool_m + 1, r_lim):
                out = stop_entrance(n, pool_m, d_carry, 60)
                if out:
                    rows[n % 7][out[1]] += 1
                    full[out[1]] += 1
            if sum(rows, Counter()) != full or not all(
                pool_m // 2 < z <= pool_m for z in full
            ):
                ent_ok = False
    tail = sum(math.comb(256, k) for k in range(144, 257))
    if not (Fraction(tail, 1 << 256) < Fraction(1, 25) and (3**143) * 16 < (1 << 256)):
        ent_ok = False
    chk.check(
        'physical entrance alignment, terminal run boundary, source-AP partition, and J=256 shrink',
        ent_ok,
    )

    if quick:
        w14 = exact_b_depth(996452, 14)
        chk.check(
            'exact depth-14 width spot-check b_14(996452) == 149 (quick)', w14 == 149
        )
    else:
        levels = bytearray([1])
        for _ in range(14):
            n_len = len(levels)
            levels = bytearray(
                levels[(2 * x) % n_len]
                + (levels[((2 * x - 1) // 3) % n_len] if x % 3 == 2 else 0)
                for x in range(3 * n_len)
            )
        chk.check(
            'full depth-14 inverse-tree enumeration (4,782,969 residues): max B_14 = 149 at 996452',
            len(levels) == 3**14 and max(levels) == 149 and levels[996452] == 149,
        )

    # Exhaustive stopped-prefix ballot injection check
    j_len = 13 if quick else 15
    ballot_ok = True
    for d_dil in (1, 3, 16, 37):
        k_min = (6 * d_dil).bit_length()
        b_pad = 0
        while 3**b_pad <= (1 << b_pad) * max(1 << k_min, 2 * d_dil):
            b_pad += 1
        misses = 0
        for mask in range(1 << j_len):
            power3 = 1
            never_joins = True
            buffered = True
            for i in range(1, j_len + 1):
                if (mask >> (i - 1)) & 1:
                    power3 *= 3
                if i >= k_min and power3 > 1 and 2 * d_dil * power3 <= (1 << i):
                    never_joins = False
                    break
                if (3**b_pad) * power3 < (1 << (b_pad + i)):
                    buffered = False
            if never_joins:
                misses += 1
                if mask != 0 and not buffered:
                    ballot_ok = False
        if not (1 < misses < (1 << j_len)):
            ballot_ok = False
    chk.check(
        f'ballot stopping injection verified across {4 * (1 << j_len)} prefixes (D in {{1,3,16,37}})',
        ballot_ok,
    )


# ---------------------------------------------------------------------------
# 3. Strict/clocked AP sink loads (with exact >= k-shortcut run cover) & Cheeger
# ---------------------------------------------------------------------------


def check_sinks_and_cheeger(chk: Checker, quick: bool) -> None:
    """Verify Clause (c) sink partitions, sterile exits, exact >= k-shortcut cover, Cheeger bridges."""
    k_list = (7, 9) if quick else (7, 9, 11)
    sink_ok = True
    clocked_active = 0
    for d_carry in (1, -1, 5):
        for k in k_list:
            x_lim = 1 << k
            rows = [Counter() for _ in range(7)]
            full: Counter[int] = Counter()
            for n in range(1, x_lim, 2):
                v = n
                seen: set[int] = set()
                while v not in seen:
                    seen.add(v)
                    nxt, _ = run_step_d(v, d_carry)
                    if nxt >= x_lim:
                        full[v] += 1
                        rows[n % 7][v] += 1
                        break
                    v = nxt
            if sum(rows, Counter()) != full:
                sink_ok = False
            if not all(cnt == 1 for e, cnt in full.items() if e % 3 == 0):
                sink_ok = False
            for row in [*rows, full]:
                m_val = max(row.values(), default=0)
                p_val = sum(v * v for v in row.values())
                if not (m_val * m_val <= p_val <= (x_lim >> 1) * m_val):
                    sink_ok = False
            for n in range(1, x_lim, 2):
                # Early localization deterministic step on all three carries
                if n > (1 << (k // 2)):
                    z = n
                    last_bd = 0
                    exit_t = None
                    tail_in = True
                    for t in range(1, 12 * k + 1):
                        prev = z
                        z = step_d(z, d_carry)
                        if t >= k // 4 and z >= x_lim:
                            tail_in = False
                        if (prev & 1) or (z & 1) == 0:
                            continue
                        if exit_t is None and z >= x_lim:
                            exit_t = last_bd
                        if z <= (1 << (k // 2)):
                            if tail_in and exit_t is not None and exit_t >= k // 4:
                                sink_ok = False
                            break
                        last_bd = t
                # Exact >= k-shortcut completed-run cover => full-horizon liveness
                f_cur = n
                spent = 0
                stays_out = True
                while spent < k:
                    f_cur, st = run_step_d(f_cur, d_carry)
                    spent += st
                    if f_cur < x_lim:
                        stays_out = False
                        break
                if stays_out:
                    clocked_active += 1
                    z = n
                    for _ in range(n.bit_length()):
                        z = step_d(z, d_carry)
                        if z < n:
                            sink_ok = False
    chk.check(
        f'strict/clocked AP sink partitions, sterile load=1, all-carry localization, and exact >=k-shortcut run cover ({clocked_active} active exits)',
        sink_ok and clocked_active > 0,
    )

    bridge_ok = True
    x_br = 1 << 14
    for d_carry, u, v, w, root in (
        (1, 13, 5, 85, 1),
        (-1, 11, 1, 43, 1),
        (5, 65, 25, 425, 5),
    ):
        if run_step_d(u, d_carry)[0] != v or run_step_d(w, d_carry)[0] != root:
            bridge_ok = False
        sets: list[set[int]] = [set(), set()]
        for n in range(1, x_br, 2):
            z = n
            seen_s: set[int] = set()
            while z < x_br and z not in seen_s:
                if z in (u, w):
                    sets[int(z == w)].add(n % 7)
                    break
                seen_s.add(z)
                z, _ = run_step_d(z, d_carry)
        if not all(len(s_set) == 7 for s_set in sets):
            bridge_ok = False
    chk.check(
        f'all three Cheeger bridges (13->5, 11->1, 65->25->5) hit all 7 mod-7 APs on both sides (X={x_br})',
        bridge_ok,
    )


# ---------------------------------------------------------------------------
# 4. Odd-level Dirichlet transfer, coherent lifting P_N(ker Q_N), mixed phases
# ---------------------------------------------------------------------------


def check_dirichlet_and_phases(chk: Checker, quick: bool) -> None:
    """Verify Clause (d) exact odd transfer, ranks, P_N(ker Q_N), mixing, phases, obstructions."""
    levels = (
        (1, 3, 5, 7, 9, 15, 21, 25) if quick else (1, 3, 5, 7, 9, 15, 21, 25, 35, 77)
    )
    dir_ok = True
    lift_ok = True
    lift_pairs = 0
    for n_lvl in levels:
        n3 = 3 * n_lvl
        h = ord2(n3)
        for d_carry in (1, -1, 5):
            weights = [[Fraction(0) for _ in range(n3)] for _ in range(n_lvl)]
            for r in range(n_lvl):
                for j in range(1, h + 1):
                    b = ((3 * r + d_carry) * pow(2, -j, n3)) % n3
                    weights[r][b] += Fraction(3 * (1 << (h - j)), (1 << h) - 1)
            q_mat_rows = [
                [Fraction(int(b % n_lvl == r)) for b in range(n3)] for r in range(n_lvl)
            ]
            diff_rows = [
                [q_mat_rows[r][b] - weights[r][b] for b in range(n3)]
                for r in range(n_lvl)
            ]
            if not all(sum(row) == 0 for row in diff_rows):
                dir_ok = False
            if (
                flint.fmpq_mat([[str(v) for v in row] for row in diff_rows]).rank()
                != n_lvl
            ):
                dir_ok = False

            # Verify P_N(ker Q_N) = ker Q_(N/3) (3 | N) or R^N (3 nmid N) on all 24 pairs N <= 25
            if n_lvl <= 25:
                # Basis of ker Q_N: e_(r + N) - e_r and e_(r + 2N) - e_r (dimension 2 N)
                # Columns of P_N * B_ker have dimension N if 3 nmid N, else rank(P_N * B_ker) = 2*(N/3)
                # and Q_(N/3) * (P_N * B_ker) == 0!
                p_ker_cols: list[list[Fraction]] = []
                for r in range(n_lvl):
                    for shift in (n_lvl, 2 * n_lvl):
                        col = [
                            weights[row_i][r + shift] - weights[row_i][r]
                            for row_i in range(n_lvl)
                        ]
                        p_ker_cols.append(col)
                mat_pk = flint.fmpq_mat(
                    [
                        [str(p_ker_cols[c][r]) for c in range(2 * n_lvl)]
                        for r in range(n_lvl)
                    ]
                )
                rk_pk = mat_pk.rank()
                if n_lvl % 3 != 0:
                    if rk_pk != n_lvl:
                        lift_ok = False
                else:
                    n_sub = n_lvl // 3
                    if rk_pk != 2 * n_sub:
                        lift_ok = False
                    # Check Q_(N/3) * col == 0 for every column in P_N(ker Q_N)
                    for col in p_ker_cols:
                        for sub_r in range(n_sub):
                            if (
                                col[sub_r] + col[sub_r + n_sub] + col[sub_r + 2 * n_sub]
                                != 0
                            ):
                                lift_ok = False
                lift_pairs += 1

            # Exact bounded odd-pair bijection & unique (1, 1) -> -1 hole on d = 5
            if n_lvl <= 25:
                h_lim = 201 if quick else 351
                lhs = {
                    (
                        x,
                        odd_part(3 * x + d_carry),
                        ((3 * x + d_carry) & -(3 * x + d_carry)).bit_length() - 1,
                    )
                    for x in range(1, h_lim + 1, 2)
                }
                rhs: set[tuple[int, int, int]] = set()
                holes: list[tuple[int, int, int]] = []
                for j in range(1, (3 * h_lim + abs(d_carry)).bit_length() + 1):
                    for y in range(1, (3 * h_lim + d_carry) // (1 << j) + 1, 2):
                        v_val = (y << j) - d_carry
                        if v_val % 3 != 0:
                            continue
                        x = v_val // 3
                        if x <= 0:
                            holes.append((y, j, x))
                        elif x <= h_lim:
                            rhs.add((x, y, j))
                            if (
                                y % n3
                                != ((3 * (x % n_lvl) + d_carry) * pow(2, -j, n3)) % n3
                            ):
                                dir_ok = False
                if lhs != rhs or holes != ([(1, 1, -1)] if d_carry == 5 else []):
                    dir_ok = False

            if math.gcd(n_lvl, 3 * d_carry) == 1:
                reached = {0}
                for _ in range(n_lvl):
                    reached |= {
                        ((3 * r + d_carry) * pow(2, -j, n_lvl)) % n_lvl
                        for r in reached
                        for j in (1, 2)
                    }
                if (
                    len(reached) != n_lvl
                    or ((3 * (-d_carry) + d_carry) * pow(2, -1, n_lvl)) % n_lvl
                    != (-d_carry) % n_lvl
                ):
                    dir_ok = False

    chk.check(
        f'odd-level Dirichlet transfer, full row rank, +5 hole, and finite chain mixing on {len(levels)} levels',
        dir_ok,
    )
    chk.check(
        f'coherent lifting P_N(ker Q_N) = ker Q_(N/3) (3|N) / R^N (3 nmid N) verified across {lift_pairs} (N, d) pairs',
        lift_ok and lift_pairs == 24,
    )

    # Quinary transfer rank & mixed phase splitting
    q5_ok = True
    for n_lvl in (1, 3, 5, 7, 15) if quick else (1, 3, 5, 7, 15, 25, 35):
        per = ord2(5 * n_lvl)
        rows_q5 = [
            [Fraction(int(b % n_lvl == r)) for b in range(5 * n_lvl)]
            for r in range(n_lvl)
        ]
        for r, row in enumerate(rows_q5):
            for j in range(1, per + 1):
                row[((5 * r + 1) * pow(2, -j, 5 * n_lvl)) % (5 * n_lvl)] -= Fraction(
                    5 * (1 << (per - j)), (1 << per) - 1
                )
        if flint.fmpq_mat([[str(v) for v in row] for row in rows_q5]).rank() != n_lvl:
            q5_ok = False

    def zh_gen(
        gs: tuple[int, ...], p_base: int, mod: int, d_carry: int
    ) -> tuple[int, int]:
        total = z = 0
        for j, g in enumerate(gs):
            total += g
            z = (z + d_carry * (p_base**j) * pow(2, -total, mod)) % mod
        return z, total

    phase_ok = True
    for d_carry in (1, -1, 5):
        for m_aux in (5, 7):
            n_pow = 3**4
            for v in product(range(1, 5), repeat=4):
                z, h_tot = zh_gen(v, 3, n_pow * m_aux, d_carry)
                x, k_tot = zh_gen(v[:2], 3, n_pow * m_aux, d_carry)
                y, j_tot = zh_gen(v[2:], 3, n_pow * m_aux, d_carry)
                coef = 9 * pow(2, -k_tot, n_pow * m_aux)
                if not (
                    z == (x + coef * y) % (n_pow * m_aux)
                    and h_tot == j_tot + k_tot
                    and (z * z + 2 * z - x * x - 2 * x - coef * (2 * x + 2) * y) % n_pow
                    == 0
                    and ((z * pow(x, -1, n_pow) - 1) - coef * y * pow(x, -1, n_pow))
                    % n_pow
                    == 0
                ):
                    phase_ok = False
    # Quinary mixed phase split
    n5 = 5**4
    for gs in product((1, 2, 3, 4), repeat=4):
        x, h_k = zh_gen(gs[:2], 5, n5 * 7, 1)
        y, _ = zh_gen(gs[2:], 5, n5 * 7, 1)
        z, _ = zh_gen(gs, 5, n5 * 7, 1)
        v_coef = 25 * pow(2, -h_k, n5 * 7)
        if not (
            (z - x - v_coef * y) % (n5 * 7) == 0
            and (z * z - x * x - 2 * v_coef * x * y) % n5 == 0
            and (z * pow(x, -1, n5) - 1 - v_coef * y * pow(x, -1, n5)) % n5 == 0
        ):
            q5_ok = False

    # Obstructions: trace 13/15, mod-5 Gauss sum squared magnitude 1/5, odd-dyadic gap balance
    w_tr = [Fraction(1 << (4 - j), 15) for j in range(1, 5)]
    tr_val = sum(
        w_val
        for j, w_val in enumerate(w_tr, 1)
        for x in range(5)
        if ((3 * x + 1) * pow(2, -j, 5)) % 5 == x
    )
    hist5 = Counter((a * a - b * b) % 5 for a in range(5) for b in range(5))
    dyad_ok = True
    for d_carry in (1, -1, 5):
        mass: Counter[int] = Counter()
        for gs in product(range(1, 10), repeat=3):
            p_acc, a_acc, h_acc = 1, 0, 0
            for e in gs:
                p_acc, a_acc, h_acc = (
                    3 * p_acc,
                    3 * a_acc + d_carry * (1 << h_acc),
                    h_acc + e,
                )
            r_res = (((1 << h_acc) - a_acc) * pow(p_acc, -1, 1 << (h_acc + 1))) % (
                1 << (h_acc + 1)
            )
            mass[r_res % 8] += Fraction(1, 1 << h_acc)
        loss = 1 - (1 - Fraction(1, 512)) ** 3
        if not all(0 <= Fraction(1, 4) - mass[r] <= loss for r in (1, 3, 5, 7)):
            dyad_ok = False

    chk.check(
        'mixed-conductor CRT phase splitting (ternary & quinary), quinary rank, trace 13/15, Gauss 1/sqrt(5), dyadic gap balance',
        phase_ok
        and q5_ok
        and tr_val == Fraction(13, 15)
        and hist5[0] == 9
        and all(hist5[r] == 4 for r in (1, 2, 3, 4))
        and dyad_ok,
    )


# ---------------------------------------------------------------------------
# 5. Clause (e): AP-restricted L13741 moment transfer & 840 CRT escapes
# ---------------------------------------------------------------------------


def check_l13741_ap_and_crt(chk: Checker) -> None:
    """Verify Clause (e) AP tilted-moment transfer and 840 CRT own-length escaping singletons."""

    def weight_32(x: int, steps: int) -> Fraction:
        v = Fraction(1)
        for _ in range(steps):
            v *= Fraction(3 if (x & 1) else 1, 2)
            x = step_d(x, 1)
        return v

    mom_ok = True
    pairs: set[tuple[int, int]] = set()
    for x in range(32, 64):
        if x % 3 == 0:
            continue
        a_val, j_steps = transport_predecessor(5, 2, 1, x)
        y = a_val
        for _ in range(j_steps):
            y = step_d(y, 1)
        if y != x or a_val % 5 != 2:
            mom_ok = False
        shell_l = a_val.bit_length() - 1
        k_mult = 3
        diff = abs(k_mult * shell_l - 15 - j_steps)
        if weight_32(a_val, k_mult * shell_l) < weight_32(x, 15) * (
            Fraction(1, 2) ** (j_steps + diff)
        ) / (Fraction(3, 2) ** diff):
            mom_ok = False
        pairs.add((a_val, j_steps))
    if len(pairs) != sum(1 for x in range(32, 64) if x % 3 != 0):
        mom_ok = False
    chk.check(
        'Clause (e1) AP tilted-moment transport into 2 mod 5 on fertile shell [32, 64) with bounded multiplicity',
        mom_ok,
    )

    # 840 CRT own-length escaping singletons across composite moduli
    def prefix_affine(x_start: int, steps: int) -> tuple[int, int]:
        z, c_val, ones = x_start, 0, 0
        for j in range(steps):
            if z & 1:
                ones += 1
                c_val = 3 * c_val + (1 << j)
            z = step_d(z, 1)
        return ones, c_val

    crt_ok = True
    tested = 0
    for modulus in (1, 2, 5, 12, 21, 32, 65, 72):
        d_pow = (modulus & -modulus).bit_length() - 1
        v_odd = modulus >> d_pow
        for res_a in range(modulus):
            ones, c_val = prefix_affine(res_a or modulus, d_pow)
            for k in (4, 9, 16, 32):
                h = 0
                while 3**h < (1 << (3 * k)):
                    h += 1
                period = 1 << (h + d_pow)
                r = ((-(1 << d_pow) - c_val) * pow(3, -ones, period)) % period
                if v_odd > 1:
                    t_crt = ((res_a - r - period) * pow(period, -1, v_odd)) % v_odd
                else:
                    t_crt = 0
                z = period + r + period * t_crt
                if not (z % modulus == res_a and period <= z < (v_odd + 1) * period):
                    crt_ok = False
                cur = z
                for j in range(d_pow + h):
                    if j >= d_pow and (cur & 1) == 0:
                        crt_ok = False
                    cur = step_d(cur, 1)
                if not (cur >= (1 << (3 * k)) and d_pow + h <= z.bit_length() - 1):
                    crt_ok = False
                tested += 1
    chk.check(
        f'Clause (e2) unconditional CRT own-length escaping singletons verified across {tested} (B, A, k) tuples',
        crt_ok and tested == 840,
    )


def main() -> int:
    """Run all L13770 evidence checks."""
    parser = evidence_parser(
        'Verify L13770 all-moduli L529 synthesis: UAC, sink loads, Dirichlet transfer, and L13741 AP escapes.'
    )
    args = parser.parse_args()

    chk = Checker()
    check_tight_exponents(chk)
    check_entrance_and_widths(chk, quick=args.quick)
    check_sinks_and_cheeger(chk, quick=args.quick)
    check_dirichlet_and_phases(chk, quick=args.quick)
    check_l13741_ap_and_crt(chk)
    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
