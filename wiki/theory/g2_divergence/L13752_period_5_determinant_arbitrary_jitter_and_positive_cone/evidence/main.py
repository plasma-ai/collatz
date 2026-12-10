#!/usr/bin/env python3
"""256-bit flint.arb and exact integer/Fraction verification for L13752.

Verifies:
  1. Clause (a1)-(a2): 256-bit arb certification of alpha, K(5, 1, 1/2),
     K(5, 1, x_*), kappa_5 > 3491/14850 > 1/5, period-6 deficit, R_0 >= 7
     upper bound, 3 alpha > A, I_e bounds, and exact three-color cyclotomic
     summation identity.
  2. Clause (a3)-(a4): exact Bareiss determinants, 2-adic/3-adic unit
     lower-triangular bounds, formal-history bounds, C_(n,5) divisibility,
     real sign bounds, 4-cut positive forms, shifted 6-column Pade det = 0,
     first-pair filter (128, -360, 243), direct X_6 - X_5 certificate,
     internal rung identities, and mod-11 half-rung counterexample.
  3. Clause (b1)-(b3): wide-window aperiodic parameter and depth-1 pd
     divergence from S_0 = 100, extra-zero periodic affine family,
     repeated-block lift, exact positive-cone HNF threshold (Eq. (10)) for
     v_2(r_N) = 0 and v_2(r_N) >= 1, golden phase-0 exact small minima,
     Fibonacci stride defects, moving-anchor Gauss reductions, and five
     native cycle controls.
"""

from __future__ import annotations

import sys
import time
from collections.abc import Callable
from fractions import Fraction as Q
from itertools import accumulate, pairwise
from math import factorial, gcd, isqrt, lcm, prod

from flint import arb, ctx

from tools import Checker, evidence_parser

ctx.prec = 256


def word(e: int) -> str:
    """Return excursion parity word W_e = 10 (110)^e 1^e 0."""
    return '10' + '110' * e + '1' * e + '0'


def affine(bits: str) -> tuple[int, int, int]:
    """Return exact (3^k, C, L) for shortcut parity word bits."""
    a, c = 1, 0
    for j, bit in enumerate(bits):
        if bit == '1':
            a, c = 3 * a, 3 * c + (1 << j)
    return a, c, len(bits)


def combine(
    left: tuple[int, int, int], right: tuple[int, int, int]
) -> tuple[int, int, int]:
    """Compose two shortcut affine rows."""
    a, c, t = left
    b, f, ell = right
    return a * b, b * c + (f << t), t + ell


def rows(blocks: list[str]) -> list[tuple[int, int, int]]:
    """Accumulate shortcut affine rows across blocks."""
    return list(accumulate(map(affine, blocks), combine, initial=(1, 0, 0)))


def residue(row: tuple[int, int, int]) -> int:
    """Return the unique binary start residue mod 2^t for an affine row."""
    a, c, t = row
    return (-c * pow(a, -1, 1 << t)) % (1 << t)


def replay(
    blocks: list[str], u: int, q: int, internal: bool = False
) -> tuple[bool, list[int], list[int]]:
    """Replay blocks on numerator u with odd denominator q, checking rung identities."""
    states, middles = [u], []
    for bits in blocks:
        e = (len(bits) - 3) // 4
        y = u + 7 * q
        for j, bit in enumerate(bits, 1):
            if u % 2 != int(bit):
                return False, [], []
            u = (3 * u + q if bit == '1' else u) // 2
            if internal and j == 2 + 3 * (e // 2):
                if Q(u + 5 * q) != Q(3, 4) * Q(9, 8) ** (e // 2) * y:
                    return False, [], []
                middles.append(u + 5 * q)
            if internal and j == 2 + 3 * e:
                if Q(u + 5 * q) != Q(3, 4) * Q(9, 8) ** e * y:
                    return False, [], []
            if internal and j == 2 + 3 * e + e // 2 and e // 2:
                if Q(u + q) != Q(3, 2) ** (e // 2) * (
                    Q(3, 4) * Q(9, 8) ** e * y - 4 * q
                ):
                    return False, [], []
        states.append(u)
    return True, states, middles


def bareiss_det(matrix: list[list[int]]) -> tuple[bool, int]:
    """Exact fraction-free Bareiss integer determinant."""
    a = [row[:] for row in matrix]
    n = len(a)
    if n == 0:
        return True, 1
    sign, prev = 1, 1
    for k in range(n - 1):
        if a[k][k] == 0:
            s = next((idx for idx in range(k + 1, n) if a[idx][k] != 0), None)
            if s is None:
                return True, 0
            a[s], a[k] = a[k], a[s]
            sign = -sign
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                val, rem = divmod(a[i][j] * a[k][k] - a[i][k] * a[k][j], prev)
                if rem != 0:
                    return False, 0
                a[i][j] = val
        prev = a[k][k]
    return True, sign * a[-1][-1]


def valuation(x: int, p: int) -> int:
    """Return exact p-adic valuation of nonzero integer x."""
    if p == 2:
        return (x & -x).bit_length() - 1
    cnt = 0
    while x % p == 0:
        x //= p
        cnt += 1
    return cnt


def assignment(a: list[list[int]], choose: Callable[[int, int], int]) -> int:
    """Exact bitmask DP minimum or maximum assignment over an n x n matrix."""
    current = {0: 0}
    for row in a:
        nxt: dict[int, int] = {}
        for mask, total in current.items():
            for j, v in enumerate(row):
                flag = 1 << j
                if not (mask & flag):
                    key = mask | flag
                    cand = total + v
                    nxt[key] = choose(cand, nxt[key]) if key in nxt else cand
        current = nxt
    return current[(1 << len(a)) - 1]


def cell_valuation_lb(
    prime: int,
    depth: Callable[[int], int],
    t: int,
    i: int,
    stride: int,
    horizon: int,
    formal: bool = False,
) -> int:
    """Exact lower bound on transformed (i, j) entry valuation under unit row op."""
    m = min(i, 2 * horizon)
    t += stride * (i - m)
    h = horizon
    if prime == 2:
        levels = [v for k in range(1, h + 1) for v in (4 * k - 1, 4 * k)]
        bases = [
            3 * k + 4 * sum(depth(t + a) for a in range(k)) for k in range(1, h + 1)
        ]
        modes = [
            v
            for k, b_val in enumerate(bases, 1)
            for v in (b_val + 1 - depth(t + k - 1), b_val - 1)
        ]

        def tail(s: int) -> int:
            return 3 * h + 4 * sum(depth(s + a) for a in range(h))

    else:
        levels = [v for k in range(h) for v in (3 * k, 3 * k + 1)]
        bases = [k + 3 * sum(depth(t - a) for a in range(1, k + 1)) for k in range(h)]
        modes = [
            v
            for k, b_val in enumerate(bases)
            for v in (b_val, b_val + depth(t - k - 1))
        ]

        def tail(s: int) -> int:
            bound = 0
            if formal:
                for z in range(3, s - h - 1, -1):
                    e = depth(z)
                    bound = min(bound - 1 - 3 * e, -1 - 3 * e, -1 - 2 * e)
            return h + 3 * sum(depth(s - a) for a in range(1, h + 1)) + bound

    weights = list(accumulate((stride * v for v in levels[:m]), initial=0))
    cands = [weights[m - j] + tail(t + stride * j) for j in range(m + 1)]
    cands.extend(weights[m] + v for v in modes[m:])
    return min(cands)


def gauss_reduce(mod: int, rho: int) -> tuple[bool, tuple[int, int], tuple[int, int]]:
    """Exact 2D Gauss reduction of {(v, q) : v == rho q (mod mod)}."""
    a, b = (mod, 0), (rho, 1)

    def dot(x: tuple[int, int], y: tuple[int, int]) -> int:
        return x[0] * y[0] + x[1] * y[1]

    while True:
        if dot(b, b) < dot(a, a):
            a, b = b, a
        k = (2 * dot(a, b) + dot(a, a)) // (2 * dot(a, a))
        if k == 0:
            break
        b = (b[0] - k * a[0], b[1] - k * a[1])
    ok = (
        abs(a[0] * b[1] - a[1] * b[0]) == mod
        and 2 * abs(dot(a, b)) <= dot(a, a) <= dot(b, b)
        and all((v - rho * q) % mod == 0 for v, q in (a, b))
    )
    return ok, a, b


def crt_row(
    past: tuple[int, int, int], future: tuple[int, int, int]
) -> tuple[int, int]:
    """Combine ternary past row and binary future row into (M, rho)."""
    a, c, t = past
    two_l = 1 << future[2]
    r = residue(future)
    hist = (c * pow(2, -t, a)) % a
    rho = r + two_l * (((hist - r) * pow(two_l, -1, a)) % a)
    return two_l * a, rho


def positive_form(
    past: tuple[int, int, int], future: tuple[int, int, int]
) -> tuple[bool, int, int, int, Q]:
    """Construct strictly positive (A, B) with A == 1 (mod 6) and M | (A rho + B)."""
    mod, rho = crt_row(past, future)
    ok, (s, t), (v, w) = gauss_reduce(mod, rho)
    if not ok:
        return False, 0, 0, 0, Q(0)
    a, b, c, d = t, -s, w, -v
    rad = 1 + 3 * (abs(a) + abs(b) + abs(c) + abs(d))
    den = 6 * (a * d - b * c)

    def nearest(num: int) -> int:
        if den > 0:
            return (2 * num + den) // (2 * den)
        return (2 * (-num) + (-den)) // (2 * (-den))

    i = nearest((rad - 1) * d - (rad + rho) * c)
    j = nearest(a * (rad + rho) - b * (rad - 1))
    a_coef = 1 + 6 * (i * a + j * c)
    b_coef = -rho + 6 * (i * b + j * d)
    if not (
        a_coef > 0
        and b_coef > 0
        and a_coef % 6 == 1
        and (a_coef * rho + b_coef) % mod == 0
    ):
        return False, 0, 0, 0, Q(0)
    ps, pc, pt = past
    price = Q(a_coef * (ps + pc), 1 << pt) + b_coef
    return True, a_coef, b_coef, mod, price


def variable_lift(
    row: tuple[int, int, int], power_offset: int = 0
) -> tuple[bool, int, int, int]:
    """Construct reduced Z[1/5] lift (u, q) with q <= u <= 2 q."""
    t = row[2]
    k, q = 0, 1
    while q < (2 << t):
        q *= 5
        k += 1
    q *= 5**power_offset
    u = q + (q * residue(row) - q) % (1 << t)
    if u % 5 == 0:
        u += 1 << t
    ok = q <= u <= 2 * q and gcd(u, q) == 1
    return ok, u, q, k + power_offset


def cyclo(n: int, r: int) -> int:
    """Compute C_(n, r) = prod_{m=1}^{floor((n-1)/3)} (27^(rm) - 16^(rm))^(n - 3m)."""
    return prod(
        (27 ** (r * m) - 16 ** (r * m)) ** (n - 3 * m)
        for m in range(1, (n - 1) // 3 + 1)
    )


def shifted_pade_check(states: list[int], d_start: int, p: int, q: int) -> bool:
    """Verify the shifted 6-column Pade matrix has exact determinant 0."""
    b = Q(27, 16)
    matrix: list[list[int]] = []
    for i in range(6):
        t = d_start + p * i
        row: list[Q] = []
        for j in range(3):
            x = states[t + j - 4] + 7 * q
            z = states[t + j + 1 - 4] + 7 * q
            e_val = t + j + int((t + j) % 5 == 0)
            slope = Q(3, 8) * b**e_val
            if z - slope * x != (Q(13, 2) - 2 * Q(3, 2) ** e_val) * q:
                return False
            row.extend([slope * x, Q(z)])
        den = lcm(*(v.denominator for v in row))
        matrix.append([int(v * den) for v in row])
    ok, d_val = bareiss_det(matrix)
    return ok and d_val == 0


def binary_filter_check(states: list[int], q: int) -> bool:
    """Verify first-pair filter (128, -360, 243) on stages 6, 7, 8."""
    coeff = (128, -360, 243)
    for lam in (Q(16, 27), Q(8, 9)):
        if sum(v * lam**i for i, v in enumerate(coeff)) != 0:
            return False
    val = sum(v * (states[2 + i] + 7 * q) for i, v in enumerate(coeff))
    return val > 0 and val % (1 << 27) == 0


def check_analytic_margins_and_counting() -> bool:
    """Verify Clause (a1)-(a2) constants in 256-bit arb and exact integer identities."""
    if not (2**3 * 16**4 < 27**4 and 27**25 < 2**19 * 16**25):
        return False
    ln2 = arb(2).log()
    alpha = (arb(27) / arb(16)).log() / ln2
    beta = arb(4) + alpha
    a_const = arb(1) + beta / arb(4)

    if not (arb(3) / arb(4) < alpha < arb(19) / arb(25)):
        return False
    if not (arb(3) * alpha > a_const):
        return False

    k_half = (arb(1160) - arb(1501) * alpha) / arb(216)
    k_half_alt = arb(145) / arb(27) - arb(1501) * alpha / arb(216)
    if not (
        abs(k_half - k_half_alt) < arb(10) ** (-50)
        and arb('0.124601200243674') < k_half < arb('0.124601200243675')
        and k_half > arb(481) / arb(5400)
    ):
        return False

    b_quad = arb(11) * beta
    c_quad = arb(7) * alpha / arb(2) - a_const
    y_star = ((alpha**2 + arb(4) * b_quad * c_quad).sqrt() - alpha) / b_quad
    x_star = (arb(1) - y_star) / arb(2)
    k_xstar = (
        a_const * (x_star + arb(2))
        + arb(1) / arb(6)
        - beta / arb(24)
        + arb(5) * beta / arb(54)
        - alpha / arb(2) * (x_star**2 + arb(6) * x_star + arb(12))
        - arb(11) * beta / arb(24) * y_star**3
    )
    if not (
        arb('0.172333085032227') < y_star < arb('0.172333085032228')
        and arb('0.413833457483886') < x_star < arb('0.413833457483887')
        and arb('0.149711444515221') < k_xstar < arb('0.149711444515222')
    ):
        return False

    kappa5 = (arb(2599) - arb(3236) * alpha) / arb(594)
    # Also compute K_v(5, 1, 0) from its defining formula to cross-check algebra.
    kv_510 = (
        a_const * arb(2)
        + arb(1) / arb(6)
        - beta / arb(24)
        + arb(5) * beta / arb(54)
        - alpha / arb(2) * arb(12)
        + beta / arb(24 * 11 * 3)
    )
    if not (
        abs(kappa5 - kv_510) < arb(10) ** (-50)
        and arb('0.262936099324942') < kappa5 < arb('0.262936099324943')
        and kappa5 > arb(3491) / arb(14850) > arb(1) / arb(5)
    ):
        return False

    # Period-6 deficit and R_0 >= 7 upper bound.
    kv_610 = (
        a_const * (arb(7) / arb(3))
        + arb(1) / arb(6)
        - beta / arb(24)
        + arb(6) * beta / arb(54)
        - alpha / arb(2) * (arb(49) / arb(3))
        + beta / arb(24 * 13 * 3)
    )
    p6_def = (arb(586) * alpha - arb(399)) / arb(78)
    if not (
        abs(kv_610 + p6_def) < arb(10) ** (-50)
        and arb('0.555949695740930') < p6_def < arb('0.555949695740931')
    ):
        return False

    r0_7_ub = arb(1013) / arb(198) - arb(2975) * alpha / arb(396)
    if not (r0_7_ub < -arb(821) / arb(1584) < arb(0)):
        return False
    for r in range(5, 15):
        for s in range(1, 10):
            if r + s >= 7 and 24 * (1 + 2 * r) * (1 + 2 * s) < 936:
                return False

    # Check I_e > 0, gcd(I_e, 6) == 1, 1 < I_e / 3^(3e+1) < 7 for 1 <= e <= 20.
    for e in range(1, 21):
        ie = 7 * 3 ** (3 * e + 1) - (1 << (3 * e + 4)) * (3**e) - (1 << (4 * e + 2))
        if e == 1 and ie != 119:
            return False
        if not (
            ie > 0 and gcd(ie, 6) == 1 and 3 ** (3 * e + 1) < ie < 7 * 3 ** (3 * e + 1)
        ):
            return False
    if not (Q(3, 8) * Q(27, 16) ** 3 < 3 < Q(3, 8) * Q(27, 16) ** 4):
        return False

    # Exact three-color cyclotomic counting identity for 1 <= n <= 40, 1 <= d <= 20.
    for n in range(1, 41):
        for d in range(1, 21):
            lhs = 0
            for nu in range(d):
                class_len = (n - 1 - nu) // d + 1 if nu < n else 0
                a_idx = 1
                while class_len > 3 * a_idx:
                    lhs += class_len - 3 * a_idx
                    a_idx += 1
            rhs = 0
            a_idx = 1
            while n > 3 * a_idx * d:
                rhs += n - 3 * a_idx * d
                a_idx += 1
            if lhs != rhs:
                return False
    return True


def verify_period5_case(
    n: int,
    d_start: int,
    h2: int,
    h3: int,
    do_lift: bool,
    expect_floor: int | None = None,
) -> bool:
    """Verify one period-5 determinant certificate, 4-cut form, and optional Z[1/5] lift."""
    p = 5

    def depth(t: int) -> int:
        return t + int(t % p == 0)

    last = d_start + (p + 1) * (n - 1) + h2
    blocks = [word(depth(t)) for t in range(4, last)]
    paths = rows(blocks)
    q, u = 1, residue(paths[-1])
    times = [[d_start + p * i + j for j in range(n)] for i in range(n)]

    def sample(st: list[int], offset: int) -> list[list[int]]:
        return [[st[t - 4] + offset for t in line] for line in times]

    ok, states, middle = replay(blocks, u, q, internal=True)
    if not ok:
        return False
    ok_det, t_det = bareiss_det(sample(states, 7 * q))
    if not (ok_det and t_det > 0):
        return False

    nodes = [Q(27, 16) ** (p * j) for j in range(n)]
    k_inv = sum(prod((1 + y) / abs(x - y) for y in nodes if x != y) for x in nodes)
    s_d, _, bits_d = paths[d_start - 4]
    # Use the sharpened geometric sum bound (or 18*n*K when D >= 9).
    if d_start >= 9:
        if not (18 * n * k_inv < Q(s_d, 1 << bits_d)):
            return False
    else:
        if not (27 * k_inv < Q(s_d, 1 << bits_d)):
            return False

    c_div = cyclo(n, p)
    if not (gcd(c_div, 6) == 1 and t_det % c_div == 0):
        return False

    v2_lb = assignment(
        [
            [cell_valuation_lb(2, depth, d_start + j, i, p, h2) for j in range(n)]
            for i in range(n)
        ],
        min,
    )
    obs_v2, obs_v3 = valuation(t_det, 2), valuation(t_det, 3)
    if v2_lb > obs_v2:
        return False

    if d_start >= 4 + h3:
        v3_lb = assignment(
            [
                [cell_valuation_lb(3, depth, d_start + j, i, p, h3) for j in range(n)]
                for i in range(n)
            ],
            min,
        )
        if v3_lb > obs_v3:
            return False
    else:
        v3_lb = None

    virtual_h = [
        min(i, (2 * p * i + 2 * (d_start + n - 1 - i)) // (1 + 2 * p)) // 2
        for i in range(n)
    ]
    v3_virt = assignment(
        [
            [
                cell_valuation_lb(
                    3, depth, d_start + j, i, p, virtual_h[i], formal=True
                )
                for j in range(n)
            ]
            for i in range(n)
        ],
        min,
    )
    if v3_virt > obs_v3:
        return False

    def cost(t: int) -> int:
        a_r, c_r, l_r = paths[t - 4]
        return (a_r + c_r + (7 << l_r) - 1).bit_length() - l_r

    price = (
        assignment([[cost(t) for t in line] for line in times], max)
        + (factorial(n) - 1).bit_length()
    )
    used_v3 = v3_lb if v3_lb is not None else v3_virt
    mod_total = (c_div * (3**used_v3)) << v2_lb
    gain = (mod_total.bit_length() - 1 - price) // n
    if not (mod_total <= t_det <= (max(u, q) ** n) << price):
        return False
    if expect_floor is not None and gain != expect_floor:
        return False
    if (n, d_start) == (12, 16):
        if not (
            paths[-1][2] == 15963
            and v2_lb == 6662
            and obs_v2 == 6662
            and v3_lb == 3245
            and obs_v3 == 3255
            and price == 11927
            and gain == 49
        ):
            return False

    if not shifted_pade_check(states, d_start, p, q):
        return False
    if not binary_filter_check(states, q):
        return False

    ok_h, half_det = bareiss_det(sample(middle, 0))
    if not (ok_h and half_det % c_div != 0):
        return False

    # Four-cut positive linear form check.
    past = paths[3]
    future = rows(blocks[3:])[-1]
    ok_pf, a_c, b_c, loc_mod, price1 = positive_form(past, future)
    if not ok_pf:
        return False
    z_val = a_c * states[3] + b_c * q
    if not (z_val > 0 and z_val % loc_mod == 0 and z_val <= max(u, q) * price1):
        return False
    stage = [affine(v) for v in blocks[:3]]
    i_lcm = lcm(*(v[1] for v in stage))
    weights = [3, 1, 1]
    scale = i_lcm * sum(weights)
    coeff = [0, 0, 0, 0]
    for j, ((s_j, f_j, l_j), w_j) in enumerate(zip(stage, weights)):
        k_j = b_c * w_j * (i_lcm // f_j)
        coeff[j] -= k_j * s_j
        coeff[j + 1] += k_j << l_j
    coeff[-1] += scale * a_c
    if not (
        all(coeff)
        and gcd(scale, 6) == 1
        and sum(c_i * x_i for c_i, x_i in zip(coeff, states)) == scale * z_val
    ):
        return False

    if do_lift:
        ok_vl, u_l, q_l, _ = variable_lift(paths[-1])
        if not ok_vl:
            return False
        ok_rl, pos_st, pos_mid = replay(blocks, u_l, q_l, internal=True)
        if not ok_rl:
            return False
        ok_vd, v_det = bareiss_det(sample(pos_st, 7 * q_l))
        if not (
            ok_vd
            and v_det > 0
            and v_det % mod_total == 0
            and v_det <= (u_l**n) << price
        ):
            return False
        ratio = Q(loc_mod, 1) / (scale * price1)
        if not ((a_c * pos_st[3] + b_c * q_l) % loc_mod == 0 and ratio <= u_l):
            return False
        if not (
            shifted_pade_check(pos_st, d_start, p, q_l)
            and binary_filter_check(pos_st, q_l)
        ):
            return False
        ok_md, mid_det = bareiss_det(sample(pos_mid, 0))
        if not (ok_md and mid_det != 0):
            return False
    return True


def check_period5_certificates(quick: bool) -> bool:
    """Run period-5 determinant certificates (n = 6, 9 in quick; also n = 12 in full)."""
    if not (2**84 < 3**53 and 3**41 < 2**65):
        return False
    cases: list[tuple[int, int, int, int, bool, int | None]] = [
        (6, 9, 4, 3, True, None),
        (9, 9, 5, 4, True, None),
    ]
    if not quick:
        cases.extend(
            [
                (12, 10, 7, 6, True, None),
                (12, 16, 7, 7, False, 49),
                (12, 7, 7, 6, False, 92),
            ]
        )
    for n, d_start, h2, h3, do_lift, exp_fl in cases:
        if not verify_period5_case(n, d_start, h2, h3, do_lift, exp_fl):
            return False
    return True


def check_direct_x6_minus_x5_and_mod11_half_rung() -> bool:
    """Verify X_6 - X_5 certificate and mod-11 half-rung counterexample."""
    ds = [word(t + int(t % 5 == 0)) for t in range(4, 7)]
    rr = rows(ds)
    past, six = rr[1], rr[2]
    slope = Q(six[0], 1 << six[2]) - Q(past[0], 1 << past[2])
    intercept = Q(six[1], 1 << six[2]) - Q(past[1], 1 << past[2])
    if not (slope > 0 and intercept > 0 and slope + intercept < 351):
        return False
    if not (Q(2**22 * 3**4, 1) / (slope + intercept) > 2**19):
        return False
    ok_vl, u_v, q_v, _ = variable_lift(rr[-1])
    if not ok_vl:
        return False
    for u, q in ((residue(rr[-1]), 1), (u_v, q_v)):
        ok_r, x_st, _ = replay(ds, u, q)
        if not ok_r:
            return False
        diff = x_st[2] - x_st[1]
        if not (diff == slope * u + intercept * q and diff % (2**22 * 3**4) == 0):
            return False

    # Mod-11 half-rung counterexample on D = 4, n = 4, r = 5, s = 1 through stage 22.
    blocks = [word(t + int(t % 5 == 0)) for t in range(4, 23)]
    row = rows(blocks)[-1]
    two = 1 << row[2]
    expected_stage = [[1, 5, 10, 5], [10, 8, 1, 8], [3, 3, 1, 3], [8, 10, 10, 10]]
    expected_half_no34 = [[9, 8, 5, 8], [7, 3, 10, 2], [6, 4, 5, 4], [1, 10, 10, 3]]
    for q in (1, 5 ** (5 * (row[2] + 1))):
        v = (q * residue(row)) % two
        v += two * (((1 - 7 * q - v) * pow(two, -1, 11)) % 11)
        u = q + (v - q) % (11 * two)
        if q > 1 and u % 5 == 0:
            u += 11 * two
        if not (gcd(u, q) == 1 and (q == 1 or u <= 2 * q)):
            return False
        ok_r, x_st, mid = replay(blocks, u, q, internal=True)
        if not ok_r:
            return False
        stage_mat = [
            [(x_st[5 * i + j] + 7 * q) % 11 for j in range(4)] for i in range(4)
        ]
        rung_mat = [[mid[5 * i + j] % 11 for j in range(4)] for i in range(4)]
        # Multiplying by (3/4)^(-1) = 4/3 == 5 (mod 11) recovers matrix without 3/4.
        inv34 = (4 * pow(3, -1, 11)) % 11
        rung_no34 = [[(inv34 * val) % 11 for val in line] for line in rung_mat]
        if stage_mat != expected_stage or rung_no34 != expected_half_no34:
            return False
        ok_s, det_s = bareiss_det(stage_mat)
        ok_m, det_m = bareiss_det(rung_mat)
        ok_n, det_n = bareiss_det(rung_no34)
        if not (
            ok_s
            and ok_m
            and ok_n
            and det_s % 11 == 0
            and det_m % 11 == 1
            and det_n % 11 == 9
        ):
            return False
    return True


def check_aperiodic_extra_zero_and_repeat() -> bool:
    """Verify wide-window aperiodic parameters, extra-zero affine family, and repeated-block lift."""
    ln2 = arb(2).log()
    alpha = (arb(27) / arb(16)).log() / ln2
    beta = arb(4) + alpha
    # One-sided [d, d + floor(sqrt(d))] bound: gamma < 3 alpha / (8 beta).
    gamma_bound = arb(3) * alpha / (arb(8) * beta)
    if not (arb(59) / arb(1000) < gamma_bound < arb(60) / arb(1000)):
        return False
    # Check aperiodic depth sum recurrence from S_0 = 100.
    s_sum = 100
    for _ in range(8):
        d = int(s_sum**4)
        # Exact floor(S^(4/5)): largest d with d^5 <= S^4.
        lo, hi = 1, s_sum
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if mid**5 <= d:
                lo = mid
            else:
                hi = mid - 1
        d_val = lo
        if d_val < 39:
            return False
        win = isqrt(4 * d_val)
        if win * win < 4 * d_val:
            win += 1
        m_val = 3 * ((59 * isqrt(d_val)) // 3000)
        if not (m_val + m_val // 3 < win):
            return False
        s_sum += win * d_val

    # Extra-zero periodic affine family z_sigma = 1: C_(5, 5) | det > 0.
    blocks = [word(t + int(t % 5 == 0)) + '0' for t in range(4, 36)]
    r_end = rows(blocks)[-1]
    ok_vl, u_v, q_v, _ = variable_lift(r_end)
    if not ok_vl:
        return False
    for u, q in ((residue(r_end), 1), (u_v, q_v)):
        ok_r, st, _ = replay(blocks, u, q)
        if not ok_r:
            return False
        for t, (a_st, b_st) in enumerate(pairwise(st), 4):
            e = t + int(t % 5 == 0)
            if (
                Q(b_st + 7 * q)
                != Q(3, 16) * Q(27, 16) ** e * (a_st + 7 * q)
                + (Q(27, 4) - Q(3, 2) ** e) * q
            ):
                return False
        table = [[st[9 + 5 * i + j - 4] + 7 * q for j in range(5)] for i in range(5)]
        ok_d, d_val = bareiss_det(table)
        if not (ok_d and d_val > 0 and d_val % cyclo(5, 5) == 0):
            return False

    # Repeated-block lift: 10, 110, 10, (110)^96.
    rep_bits = ['10', '110', '10', '110' * 96]
    rep_path = rows(rep_bits)
    ok_rv, u_r, q_r, _ = variable_lift(rep_path[-1])
    if not ok_rv:
        return False
    ok_rr, rep_st, _ = replay(rep_bits, u_r, q_r)
    if not ok_rr:
        return False
    x_cut = rep_st[-2]
    a_p, c_p, l_p = rep_path[-2]
    if not (
        x_cut + 5 * q_r > 0
        and (x_cut + 5 * q_r) % (8**96) == 0
        and (Q(a_p + c_p, 1 << l_p) + 5) * max(u_r, q_r) >= 8**96
    ):
        return False
    return True


def hnf_2d(v1: tuple[int, int], v2: tuple[int, int]) -> tuple[int, int, int]:
    """Compute HNF Z(g, v) + Z(0, h) with g, h > 0, 0 <= v < h for rank-2 Z^2 lattice."""
    a1, b1 = v1
    a2, b2 = v2
    while a2 != 0:
        q = a1 // a2
        a1, b1, a2, b2 = a2, b2, a1 - q * a2, b1 - q * b2
    if a1 < 0:
        a1, b1 = -a1, -b1
    h = abs(b2)
    g = a1
    v = b1 % h
    return g, v, h


def check_positive_cone_hnf() -> bool:
    """Verify exact positive-cone HNF threshold (Eq. (10)) on odd and even r_N lattices."""
    test_cases = [
        (17, 1 << 9),  # odd r_N (v_2(r_N) = 0)
        (24, 1 << 9),  # even r_N (v_2(r_N) = 3 >= 1)
        (114, 1 << 10),  # even r_N (v_2(r_N) = 1)
        (313, 1 << 10),  # odd r_N
    ]
    for r_n, mod in test_cases:
        # Lattice D = {(a, z) : a r_N + z == 0 (mod mod)} generated by (1, -r_N), (0, mod).
        # Coordinates (s, x) = (a + z, a): basis (1 - r_N, 1), (mod, 0).
        g, v, h = hnf_2d((1 - r_n, 1), (mod, 0))
        if not (g > 0 and h > 0 and 0 <= v < h and g * h == mod):
            return False
        # Find k_* directly by definition: min k >= 1 with (v k mod h) <= g k.
        k_star = 1
        while (v * k_star) % h > g * k_star:
            k_star += 1

        # Check floor-count sum vanishes at k_* - 1 and is >= 1 at k_*.
        def count_sum(limit: int, g_v: int = g, v_v: int = v, h_v: int = h) -> int:
            return sum(
                1 + ((g_v - v_v) * k) // h_v + (v_v * k) // h_v
                for k in range(1, limit + 1)
            )

        if count_sum(k_star - 1) != 0 or count_sum(k_star) < 1:
            return False
        # Check equivalence with brute-force minimum a + z > 0, a, z >= 0 in D.
        x_opt = (v * k_star) % h
        s_opt = g * k_star
        z_opt = s_opt - x_opt
        if not (x_opt >= 0 and z_opt >= 0 and (x_opt * r_n + z_opt) % mod == 0):
            return False
        best_brute = min(
            a + ((-a * r_n) % mod) for a in range(mod) if a + ((-a * r_n) % mod) > 0
        )
        if best_brute != s_opt:
            return False
        # Verify v_2(r_N) >= 1 reduction: in rotated lattice u == r_N q (mod mod),
        # dividing any positive (u, q) with q < mod by 2^v_2(q) keeps u' integral and q' odd.
        ok_g, u1, _ = gauss_reduce(mod, r_n)
        if not ok_g:
            return False
        u_v, q_v = u1
        if u_v * q_v > 0:
            u_v, q_v = abs(u_v), abs(q_v)
            k2 = valuation(q_v, 2)
            if u_v % (1 << k2) != 0:
                return False
            u_p, q_p = u_v >> k2, q_v >> k2
            if not (q_p % 2 == 1 and (u_p - r_n * q_p) % (mod >> k2) == 0):
                return False
    return True


def golden(t: int) -> int:
    """Exact floor(t * (sqrt(5) - 1) / 2) = (isqrt(5 t^2) - t) // 2."""
    return (isqrt(5 * t * t) - t) // 2


def check_golden_and_native_controls(quick: bool) -> bool:
    """Verify golden phase-0 exact minima, defects, moving-anchor bounds, and 5 native cycles."""
    # Exact small Euclidean minima.
    hand = [
        (4, 1, 23, 0, (-112, 16)),
        (4, 2, 46, 0, (8239456, 1219680)),
        (4, 3, 77, 0, (-19393463883, 221324816029)),
        (5, 1, 23, 16, (-5115905, 5299639)),
    ]
    for d, j_cnt, exp_l, exp_b, expected_vec in hand:
        blocks = [word(t + golden(t + 1) - golden(t)) for t in range(4, d + j_cnt)]
        past, future = rows(blocks[: d - 4])[-1], rows(blocks[d - 4 :])[-1]
        mod, rho = crt_row(past, future)
        if not (future[2] == exp_l and valuation(past[0], 3) == exp_b):
            return False
        ok_g, lo, _ = gauss_reduce(mod, rho)
        if not ok_g:
            return False
        if lo != expected_vec and lo != (-expected_vec[0], -expected_vec[1]):
            return False
        if lo[0] ** 2 + lo[1] ** 2 >= mod:
            return False

    # Fibonacci stride defects and moving-anchor Gauss reductions.
    expected_defects = {5: [7, 8], 8: [12, 13], 13: [20, 21]}
    j_list = (5, 8, 13, 21, 34) if quick else (5, 8, 13, 21, 34, 55, 89)
    for j_cnt in j_list:
        ell = j_cnt.bit_length() - 1
        a = 0
        while (a + 1) ** 3 <= ell:
            a += 1
        d = 4 + a

        def eps(t: int) -> int:
            return golden(t + 1) - golden(t)

        words_g = [word(t + eps(t)) for t in range(4, d + j_cnt)]
        past, future = rows(words_g[: d - 4])[-1], rows(words_g[d - 4 :])[-1]
        mod, rho = crt_row(past, future)
        ok_g, lo, _ = gauss_reduce(mod, rho)
        if not ok_g:
            return False
        norm_sq = lo[0] ** 2 + lo[1] ** 2
        e_d = d + eps(d)
        # Moving-anchor signed lower bound: 50 * ||(v, q)||^2 >= 2^(6 e_d + 8).
        if not (50 * norm_sq >= (1 << (6 * e_d + 8))):
            return False
        ok_vl, u_l, q_l, _ = variable_lift(combine(past, future))
        if not ok_vl:
            return False
        ok_rl, st_l, _ = replay(words_g, u_l, q_l)
        if not ok_rl:
            return False
        v_d = st_l[d - 4]
        if not ((v_d - rho * q_l) % mod == 0 and norm_sq <= v_d * v_d + q_l * q_l):
            return False
        if j_cnt in expected_defects:
            flips = [j for j in range(d, d + 3 * j_cnt) if eps(j) != eps(j + j_cnt)]
            if flips != expected_defects[j_cnt]:
                return False

    # Five native cycle controls.
    controls = [
        (5, -1, 3, 26, -22, 0),
        (17, -1, 11, 290, 110, 0),
        (23, 5, 5, 554, 638, 0),
        (187, 5, 27, 34994, 2442, 7),
        (3811, 29, 65, 14524562, 44154, 1),
    ]
    for u, q, exp_per, exp_l1sq, exp_trans, exp_mod11 in controls:
        x, cyc = u, []
        while x not in cyc:
            cyc.append(x)
            x = (3 * x + q if x % 2 else x) // 2
        if x != u or len(cyc) != exp_per:
            return False
        per = len(cyc)
        bits = ''.join(str(val % 2) for val in cyc)
        depths = [valuation(val + q, 2) for val in cyc]
        pd = [
            i
            for i in range(per)
            if all(3 * (depths[(i + j) % per] - depths[i]) <= 2 * j for j in range(per))
        ]
        if not pd:
            return False
        idx = pd[0]
        rot = bits[idx:] + bits[:idx]
        s_cut = cyc[idx]
        r_aff = affine(rot)
        if (r_aff[0] - (1 << per)) * s_cut + r_aff[1] * q != 0:
            return False
        past, future = affine(rot * 2), affine(rot * 3)
        mod, rho = crt_row(past, future)
        ok_g, v_vec, _ = gauss_reduce(mod, rho)
        if not ok_g:
            return False
        l1_sq = v_vec[0] ** 2 + v_vec[1] ** 2
        if not (
            (s_cut - rho * q) % mod == 0 and l1_sq == s_cut * s_cut + q * q == exp_l1sq
        ):
            return False
        table = [
            [cyc[(idx + k * per + j) % per] + 7 * q for j in range(6)] for k in range(6)
        ]
        ok_td, td_val = bareiss_det(table)
        if not (ok_td and td_val == 0):
            return False
        phys = [
            [(cyc[(5 * k + j) % per] + 7 * q) % 11 for j in range(4)] for k in range(4)
        ]
        ok_pd, pd_val = bareiss_det(phys)
        if not (ok_pd and pd_val % 11 == exp_mod11):
            return False
        trans = 11 * (s_cut + 7 * q)
        if not (trans == exp_trans and trans % (1 << 27) != 0):
            return False
    return True


def main(argv: list[str] | None = None) -> int:
    """Run the L13752 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13752: period-5 cyclotomic determinant exclusion, arbitrary-jitter '
        'local bound, periodic affine theorem, exact positive-cone threshold, and '
        'golden phase-0 bounds.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13752 checks [{"quick" if quick else "full"}, arb prec={ctx.prec}]')

    chk.check(
        'Clause (a1)-(a2): 256-bit arb margins (kappa_5 > 3491/14850 > 1/5, K(5,1,1/2), K(5,1,x_*), period-6 barrier) and exact cyclotomic counting',
        check_analytic_margins_and_counting(),
    )
    chk.check(
        'Clause (a3)-(a4): exact period-5 Bareiss determinants, 2/3-adic + formal-history bounds, C_(n,5), 4-cut forms, 6-col Pade, Siegel filter, Z[1/5] lifts',
        check_period5_certificates(quick),
    )
    chk.check(
        'Clause (a3)-(a4): direct X_6 - X_5 certificate (2^22 3^4 | Z, G < 351) and mod-11 half-rung counterexample (q = 1 and Z[1/5])',
        check_direct_x6_minus_x5_and_mod11_half_rung(),
    )
    chk.check(
        'Clause (b1)-(b2): wide-window aperiodic bound (gamma <= 0.059, S_0 = 100), extra-zero affine lift (C_(5,5) | det > 0), repeated-block lift',
        check_aperiodic_extra_zero_and_repeat(),
    )
    chk.check(
        'Clause (b2): exact positive-cone HNF threshold (Eq. (10)), floor-count certification, and v_2(r_N) >= 1 odd-q reduction',
        check_positive_cone_hnf(),
    )
    chk.check(
        'Clause (b3): golden phase-0 exact small minima, Fibonacci stride defects, moving-anchor bounds, and 5 native cycle controls',
        check_golden_and_native_controls(quick),
    )

    elapsed = time.time() - t0
    print(f'L13752 elapsed: {elapsed:.2f}s')
    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
