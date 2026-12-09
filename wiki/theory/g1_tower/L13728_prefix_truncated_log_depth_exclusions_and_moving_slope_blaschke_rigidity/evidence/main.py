#!/usr/bin/env python3
"""Pure-Python 60-digit mpmath.iv and outward-directed exact Fraction verification for L13728.

Zero bare `assert` statements (safe under `python -O`).
Verifies:
  1. Clause (a): 60-digit prefix thresholds (49.41% / 42.02% / 46.95% < 1/alpha),
     q^2 - 1 < 3/C_chain, and exact rational DP for random-halves max-atom.
  2. Clause (b): U_1, U_2, U_3 at {3 alpha}^+, Piece-1 Mahler < 5/2, Piece-3
     < 64, all 7 jump rows, and complete 1,024-subinterval exact Fraction
     global phase enclosure U_i < min(c_i, 2 + t - rho_i - 1/6).
  3. Clause (c) moving-slope certificates: live exact Fraction enumerations
     for 3-piece 53/52, 3-piece high-phase 25/23, 23,418-leaf 6-piece 74/73,
     7-piece two-plateau 321/320, 1/2500 transfer < 1/10, and 9-cut 12-phase
     historical LP dual (< 13/200) & osc-1/100 DP.
  4. Clause (c) sharp 1/120 ten-cut threshold: complete outward-directed
     < 1/120 exclusion from base10 = 2033/8400 through {3 alpha}^+ greedy
     halt, complete 50-interval / 500-inequality sharp 1/120 equality witness
     (min slack = 4803835365011 / 78643200000000000 > 0), and 9/11/12-cut
     all-phase controls.
"""

from __future__ import annotations

import sys
import time
from fractions import Fraction as F
from functools import cache
from itertools import combinations, pairwise, product
from math import ceil, floor, lcm
from typing import Any

import mpmath as _mp  # type: ignore[import-untyped]

from tools import Checker, evidence_parser

iv: Any = _mp.iv
iv.dps = 60

LN2 = iv.log(2)
ALPHA = iv.log(3) / LN2
MU = 2 * ALPHA - 1
Q_VAL = (2 * ALPHA) / MU

# Verified exact rational brackets for alpha = log_2 3
L_AL, U_AL = F(15849625, 10**7), F(15849626, 10**7)
AL_FINE, AH_FINE = F(50508, 31867), F(125743, 79335)
A0 = F(31699, 10000)


def _box(j: int, s: F | int = 0, a: F = L_AL, b: F = U_AL) -> tuple[F, F]:
    x, y = sorted((j * a + s, j * b + s))
    if floor(x) != floor(y):
        raise ValueError(f'box floor mismatch at j={j}, s={s}')
    return x % 1, y % 1


def g_func_iv(t: Any, terms: int = 120, *, jump_n: int | None = None) -> Any:
    """Return certified interval enclosure for G(t) = 2 + sum_{n>=1} 2^{-n} {t - n alpha}."""
    total = iv.mpf(2)
    for n in range(1, terms + 1):
        val = t - n * ALPHA
        if n == jump_n:
            int_val = int(_mp.nint(val.mid))
            if not (val.a <= int_val <= val.b and val.b - val.a < _mp.mpf('1e-50')):
                msg = f'expected exact integer jump at n={n}, got {val}'
                raise ValueError(msg)
            frac = iv.mpf(0)
        else:
            fl_a = int(_mp.floor(val.a))
            fl_b = int(_mp.floor(val.b))
            if fl_a != fl_b:
                msg = f'ambiguous integer floor in g_func_iv at n={n}: {val}'
                raise ValueError(msg)
            frac = val - fl_a
        total += frac / iv.power(2, n)
    return total + iv.mpf([0, 1]) / iv.power(2, terms)


def check_clause_a(quick: bool) -> bool:
    """Verify 60-digit prefix thresholds (< 1/alpha), two-piece margin, & random-halves DP."""
    c_chain = g_func_iv(iv.mpf(0), terms=120)
    f_all = 2 / (2 * MU - (MU - 1) / 4)
    f_high = c_chain / (iv.mpf('2.75') * MU)
    f_stab = c_chain / (2 * MU + 1)
    q2_m1 = Q_VAL * Q_VAL - 1
    ratio_3 = 3 / c_chain
    inv_alpha = 1 / ALPHA
    if not (
        bool(iv.mpf('2.5074864759') < c_chain < iv.mpf('2.5074864760'))
        and bool(iv.mpf('0.4941482040') < f_all < iv.mpf('0.4941482041'))
        and bool(iv.mpf('0.4202049671') < f_high < iv.mpf('0.4202049672'))
        and bool(iv.mpf('0.4695799459') < f_stab < iv.mpf('0.4695799460'))
        and bool(f_all < inv_alpha and f_high < inv_alpha and f_stab < inv_alpha)
        and bool(iv.mpf('1.1340693429') < q2_m1 < iv.mpf('1.1340693430'))
        and bool(iv.mpf('1.1964172204') < ratio_3 < iv.mpf('1.1964172205'))
        and bool(q2_m1 < ratio_3)
    ):
        return False

    # Exact rational DP for random-halves max-atom < sqrt(pi / (3 l))
    pi_lo = F(314159265, 100000000)
    dist: dict[int, F] = {0: F(1)}
    step = ((-1, F(3, 16)), (0, F(10, 16)), (1, F(3, 16)))
    max_l = 10 if quick else 15
    for l_val in range(1, max_l + 1):
        nxt: dict[int, F] = {}
        for k, prob in dist.items():
            for dk, dp in step:
                nxt[k + dk] = nxt.get(k + dk, F(0)) + prob * dp
        dist = nxt
        max_p = max(dist.values())
        if max_p * max_p >= pi_lo / (3 * l_val):
            return False
    return True


def check_clause_b_phase_enclosures() -> bool:
    """Verify Cell 1: jump rows, 1,024-interval global enclosure, Mahler < 5/2, & algebraic controls."""
    if not (
        L_AL < AL_FINE < AH_FINE < U_AL
        and 2**AL_FINE.numerator < 3**AL_FINE.denominator
        and 3**AH_FINE.denominator < 2**AH_FINE.numerator
    ):
        return False

    # 60-digit {3 alpha}^+ check
    t3 = 3 * ALPHA - 4
    g_t3 = g_func_iv(t3, terms=120, jump_n=3)
    h1 = g_t3 - iv.mpf('0.5')
    rhos_iv = (iv.mpf(3) / 4, iv.mpf(1) / 2, iv.mpf(1) / 4)
    hs = [h1]
    us = []
    for rho in rhos_iv:
        w = (2 + t3 - rho) / 3
        u = (iv.mpf(3) / (2 * ALPHA)) * (hs[-1] - MU * w)
        us.append(u)
        hs.append(hs[-1] + w)
    u1, u2, u3 = us
    m1 = iv.power(2, 4 * u1)
    m3 = iv.power(2, 4 * u3)
    if not (
        bool(iv.mpf('0.3260207385') < u1 < iv.mpf('0.3260207386'))
        and bool(iv.mpf('0.7873585466') < u2 < iv.mpf('0.7873585467'))
        and bool(iv.mpf('1.3275625738') < u3 < iv.mpf('1.3275625739'))
        and bool(iv.mpf('2.4692671913') < m1 < iv.mpf('2.5'))
        and bool(iv.mpf('39.6775295152') < m3 < iv.mpf(64))
        and bool(4 * u1 < 11 and 2 * u2 < 5 and 4 * u3 < 9)
    ):
        return False

    # Exact Fraction jump table (j = 1, 2, 3, 5, 8, 10, 17)
    slopes = (F(3, 4), F(1, 2), F(1, 4))
    rows = {
        1: (403, 811, 1297),
        2: (844, 1121, 1476),
        3: (326, 787, 1327),
        5: (339, 854, 1448),
        8: (424, 862, 1378),
        10: (349, 841, 1411),
        17: (345, 866, 1466),
    }
    for j, row in rows.items():
        x, y = _box(j, a=AL_FINE, b=AH_FINE)
        lo, hi = F(3, 2), F(3, 2) + F(1, 2**30)
        for n in range(1, 31):
            v, w = _box(j - n, a=AL_FINE, b=AH_FINE)
            lo += v / (2**n)
            hi += w / (2**n)
        for r, k in zip(slopes, row):
            v, w = 2 + x - r, 2 + y - r
            if not (
                k < 1000 * (3 * lo - (2 * AH_FINE - 1) * w) / (2 * AH_FINE)
                and 1000 * (3 * hi - (2 * AL_FINE - 1) * v) / (2 * AL_FINE) < k + 1
            ):
                return False
            lo += v / 3
            hi += w / 3

    # Complete 1,024-subinterval exact Fraction global enclosure across all t in [0, 1]
    for i in range(1024):
        x, y = F(i, 1024), F(i + 1, 1024)
        h = F(3, 2) + F(1, 2**20)
        for n in range(1, 21):
            v, w = x - n * AH_FINE, y - n * AL_FINE
            h += (w % 1 if floor(v) == floor(w) else F(1)) / (2**n)
        for r, c in zip(slopes, (F(11, 10), F(7, 5), F(9, 5))):
            v = 2 + x - r
            if not (
                (3 * h - (2 * AL_FINE - 1) * v) / (2 * AL_FINE) < min(c, v - F(1, 6))
            ):
                return False
            h += (2 + y - r) / 3

    return bool(
        2 + sum(_box(-j)[1] / (2**j) for j in range(1, 33)) + F(1, 2**32)
        < F(250749, 100000)
        and F(8) / F(27, 4) ** 4 == F(2048, 531441)
        and F(2) / F(27, 4) == F(8, 27)
        and F(27, 4) ** 2 * F(128, 729) == 8
        and 729 * 64 + 128 == 46784 < 2**16
        and F(5, 2) ** 1000 > 2**1308
        and 4 * 1328 < 6000
        and all(pow(j, 4, 16) == 1 for j in range(1, 16, 2))
    )


def check_clause_c_moving_and_nine_cut(quick: bool) -> bool:
    """Verify Cells 2-4: 3/6/7-piece moving exclusions, 1/2500 transfer, and 9-cut LP/DP."""
    if not (A0 < 2 * L_AL):
        return False

    def strip(
        T: F, q: int, d: F, exit_cap: F, tail: int, grid: int, steps: int, g: F
    ) -> F:
        w = F(3)
        for _ in range(steps):
            B_v = min(exit_cap, T + w) / 3
            x = min(F(1), B_v)
            y = B_v - x
            if q == 1:
                v = 3 * d * min(2 * B_v, x + 3 * y)
            else:
                e = d + F(1, q)
                v = 3 / A0 * min(B_v * min(1, 2 * e), x * e + y * min(1, 3 * e))
                b_v = min(B_v, (T - g) * A0 * q / (3 * (A0 * q - 1)))
                S = b_v / (2 * (1 - q * d))
                if q < tail and S < 1:
                    u_v, rem = 1 - S, y / 2
                    sh, gr, j = x * min(1, e), x * min(1, q * d), 0
                    while rem > 0:
                        j += 1
                        k_v = min(rem, u_v)
                        rem -= k_v
                        sh += 2 * k_v * min(1, e + 2 * j * d)
                        gr += 2 * k_v * min(1, q * (1 + 2 * j) * d)
                    v = min(v, 3 * sh / A0)
                    if S * (1 + q * d) < 1:
                        v = min(v, 3 * gr)
            new = min(w, F(ceil(v * grid), grid))
            if new == w:
                break
            w = new
        return w

    def moving(k: int) -> tuple[F, int]:
        six = k == 6
        if six:
            d, H, E, ell_v, J, G, it = (
                F(1, 73),
                F(250749, 100000),
                F(551, 100),
                3,
                10,
                5000,
                25,
            )
        else:
            d, H, E, ell_v, J, G, it = F(1, 52), F(3), F(5), 2, 9, 10000, 8
        pool = [F(1, 2), F(1, 3), F(2, 3)] + ([F(1, 4), F(3, 4)] if six else [])

        @cache
        def weak(T: F, q: int, g: F) -> F:
            return strip(T, q, d, E, J, G, it, g)

        best_val, leaves = F(0), 0

        def visit(i: int, T: F, S: list[F], length: F) -> None:
            nonlocal best_val, leaves
            if i == k:
                best_val = max(best_val, length)
                leaves += 1
                return
            for j, r in enumerate(pool):
                new = (T - S[j]) / (A0 * r.denominator - 1)
                if six:
                    new = F(ceil(new * G), G)
                w = new - S[j]
                if w <= 0:
                    continue
                child = S[:]
                child[j] = new
                visit(i + 1, T + w, child, length + w / (ell_v - r))
            r = F(4, 5) if six else F(3, 4)
            w = T / (A0 * r.denominator - 1)
            if six:
                w = F(ceil(w * G), G)
            opts = [(w, w / (ell_v - r))]
            for q in range(1, J + 1):
                r = F(1) if q in (1, J) else F(q - 1, q)
                labels = [F(1, 3), r] if (not six and q == 3) else [r]
                for r in labels:
                    g = S[pool.index(r)] if (not six and r in pool) else F(0)
                    w = weak(T, q, g)
                    opts.append((w, w / (ell_v - r)))
            for j, (w, s) in enumerate(opts):
                if six and any(
                    v_o >= w and t_o >= s and (v_o > w or t_o > s or h_o < j)
                    for h_o, (v_o, t_o) in enumerate(opts)
                    if h_o != j
                ):
                    continue
                visit(i + 1, T + w, S, length + s)

        visit(0, H, [F(0)] * len(pool), F(0))
        return best_val, leaves

    v3, _ = moving(3)
    if not (v3 == F(45413547869857, 45440096060000) < F(19999, 20000)):
        return False
    if not quick:
        if moving(6) != (F(6297461, 6300000), 23418):
            return False

    # 3-piece high-phase 25/23
    d_hp = F(2, 23)
    opts_hp = [('g', 1, 2), ('f', 1, 2), ('e', 1, 1), ('t', 1, 1)] + [
        ('u', q - 1, q) for q in range(3, 7)
    ]
    best_hp = F(0)
    for slots in product(opts_hp, repeat=3):
        T, length, g = F(251, 100), F(0), F(0)
        for kind, p, q in slots:
            e = d_hp + (F(1, 7) if kind == 't' else F(1, q))
            w = max(e * T / (A0 - e), (T - 3 * (1 - e)) / (A0 - 1))
            if kind == 'g':
                w = min(w, (T - A0 * g) / (A0 - 1))
                g += w
            if kind == 'f':
                w = min(
                    w,
                    (e + d_hp) * T / (A0 - e - d_hp),
                    max(
                        e * T / (A0 - e),
                        ((e + 2 * d_hp) * T - 6 * d_hp) / (A0 - e - 2 * d_hp),
                    ),
                )
            if kind in ('e', 'f'):
                v_q = q * d_hp
                wc = min(
                    2 * v_q * T / (1 - 2 * v_q),
                    max(v_q * T / (1 - v_q), (3 * v_q * T - 6 * v_q) / (1 - 3 * v_q)),
                )
                w = wc if kind == 'e' else min(w, wc)
            length += w / (3 - F(p, q))
            T += w
        best_hp = max(best_hp, length)
    if not (best_hp == F(379748297852774, 380224744527375) < 1):
        return False

    # Cell 3: 7-piece two-plateau 321/320 & 1/2500 moving-to-ordinary transfer
    a1 = F(15849, 5000)
    O_set = sorted({F(p, q) for q in range(2, 26) for p in range(1, q)})

    def boxes(B_v: F, d_v: F):
        yield 2 * d_v, F(0), F(1)
        yield 2 * (d_v + F(1, 26)) / a1, F(0), F(1)
        for q in range(2, 26):
            e = d_v + F(1, q)
            x, y = min(F(1), B_v), max(F(0), B_v - 1)
            h = min(2 * e / a1, (x * e + y * min(1, 3 * e)) / (a1 * B_v))
            S = B_v / (2 * (1 - q * d_v))
            if S < 1:
                rem, J_v = y / 2, F(0)
                while rem > 0:
                    J_v += rem
                    rem -= 1 - S
                h = min(h, (e + 4 * d_v * J_v / B_v) / a1)
                if S * (1 + q * d_v) < 1:
                    h = min(h, q * d_v * (2 + 4 * J_v / B_v))
            yield h, F(1, q), F(q - 1, q)

    def zfloor(Z: F, l_v: F, t_v: F, k_v: int) -> F:
        d_v = F(1, 320)
        scores = [
            Z * max(F(0), t_v - r) / (a1 * r.denominator * (l_v - r)) for r in O_set
        ]
        weak_v = max(
            [t_v / (26 * a1 * l_v)]
            + [h * max(F(0), t_v - r) / (l_v - r) for h, r, _ in boxes(Z / 3, d_v)]
        )
        return t_v - sum(sorted(scores + [Z * weak_v] * k_v, reverse=True)[:k_v])

    H7 = F(251, 100) - F(169, 2000)
    if not (
        zfloor(F(251, 50), F(12, 5), F(2, 5), 8)
        == F(848414347, 5001468930)
        > F(169, 1000)
        and zfloor(H7 + 3, F(3), F(27, 50), 7)
        == F(75743435441, 328036262400)
        > F(23, 100)
    ):
        return False
    Z7 = H7 + 3 - F(23, 100)

    def dominators(c_v: F, r: F, labels: list[F]) -> int:
        return sum(
            c_v * (a1 * s.denominator - 1) <= 1
            and c_v * (a1 * s.denominator - 1) * (3 - s) <= 3 - r
            for s in labels
        )

    P7 = [F(s) for s in ['1/2', '2/3', '1/3', '3/4', '1/4', '4/5', '3/5']]
    if not (
        min(dominators(h / (1 - h), r, O_set) for h, _, r in boxes(Z7 / 3, F(1, 320)))
        >= 7
        and all(
            dominators(1 / (a1 * r.denominator - 1), r, P7) >= 7
            for r in O_set
            if r not in P7
        )
        and dominators(1 / (26 * a1 - 1), F(1), P7) >= 7
    ):
        return False

    den7 = [15849 * r.denominator - 5000 for r in P7]
    D0 = lcm(*den7) ** 7
    K0 = lcm(*(3 * r.denominator - r.numerator for r in P7))
    score7 = [K0 * r.denominator // (3 * r.denominator - r.numerator) for r in P7]
    best7 = 0

    def ordinary7(i: int, T: int, g: list[int], v_acc: int) -> None:
        nonlocal best7
        if i == 7:
            best7 = max(best7, v_acc)
            return
        for j in range(7):
            n_v, rem = divmod(5000 * (T - g[j]), den7[j])
            if rem != 0:
                raise ValueError('ordinary7 non-exact divmod')
            w = n_v - g[j]
            if w > 0:
                child = g[:]
                child[j] = n_v
                ordinary7(i + 1, T + w, child, v_acc + w * score7[j])

    ordinary7(0, D0, [0] * 7, 0)
    if not (
        H7 * F(best7, D0 * K0)
        == F(2582450058223260987639163989741, 2595668303858472488813085349808)
        < 1
    ):
        return False

    # 8-interval 1/2500 moving-to-ordinary transfer
    d_tr, a_tr = F(1, 2500), F(19, 6)
    bounds_tr: list[F] = []
    for i in range(8):
        l_tr = 2 + F(i, 8)
        B_tr = min(F(48, 25), (F(571, 200) + l_tr + F(1, 8)) / 3)
        bounds_tr += [
            3 * B_tr * (2 * d_tr + F(2, 37)) / (a_tr * (l_tr - 1)),
            6 * d_tr * B_tr / (l_tr - 1),
        ]
        for q in range(2, 37):
            S = B_tr / (2 * (1 - q * d_tr))
            if not (S * (1 + q * d_tr) < 1 and (B_tr - 1) / 2 <= 32 * (1 - S)):
                return False
            J_tr = sum(max(F(0), (B_tr - 1) / 2 - j * (1 - S)) for j in range(32))
            w_tr = min(
                3 * q * d_tr * (2 * B_tr + 4 * J_tr),
                3 * ((d_tr + F(1, q)) * B_tr + 4 * d_tr * J_tr) / a_tr,
            )
            bounds_tr.append(w_tr / (l_tr - 1 + F(1, q)))
    if not (max(bounds_tr) == F(184167, 1919375) < F(1, 10)):
        return False

    if quick:
        return True

    # Cell 4: 9-cut 12-phase historical propagation + LP dual (< 13/200) & osc-1/100 DP
    l9, u9 = F(1054, 665), F(7863, 4961)
    if not (
        2**l9.numerator < 3**l9.denominator and 3**u9.denominator < 2**u9.numerator
    ):
        return False
    R9 = sorted({F(p, q) for q in range(2, 16) for p in range(1, q) if 2 * q - p <= 15})

    def ph9(j: int, P_v: int) -> tuple[int, F]:
        x, y = _box(-j, a=l9, b=u9)
        l_v = 2 * P_v + floor(P_v * x)
        G_v = (
            2
            + sum(_box(-(j + h), a=l9, b=u9)[1] / (2**h) for h in range(1, 21))
            + F(1, 2**20)
        )
        return l_v, G_v + 2 + y - F(l_v, P_v)

    def row9(
        l_v: int, h_v: int, a_v: int, b_v: int, P_v: int, N_v: int
    ) -> tuple[int, int]:
        ell_v = F(l_v, P_v)
        states: dict[tuple[F, ...], dict[F, int]] = {(): {}}
        gain = {s: ell_v - s for s in R9}
        for i in range(9):
            children: dict[tuple[F, ...], dict[F, int]] = {}
            for t_v, x_v in states.items():
                T_v = N_v * F(h_v, P_v) + sum(gain[s] * n_v for s, n_v in x_v.items())
                mass = sum(x_v.values())
                for s in R9:
                    old = x_v.get(s, 0)
                    cap = min(
                        old + b_v,
                        ceil(
                            (T_v - gain[s] * old) / ((A0 * s.denominator - 1) * gain[s])
                        ),
                    )
                    if (
                        cap < a_v * (t_v.count(s) + 1)
                        or mass - old + cap + (8 - i) * b_v < N_v
                    ):
                        continue
                    key = tuple(sorted((*t_v, s)))
                    v_map = children.setdefault(key, {})
                    for z_k, n_k in x_v.items():
                        if s != z_k:
                            v_map[z_k] = max(v_map.get(z_k, 0), n_k)
                    v_map[s] = max(v_map.get(s, 0), cap)
            states = children
        values: list[int] = []
        for t_v, x_v in states.items():
            rem, acc = N_v - 9 * a_v, a_v * sum(t_v)
            for s in sorted(x_v):
                inc = min(rem, x_v[s] - a_v * t_v.count(s))
                rem -= inc
                acc += inc * s
            if rem != 0:
                raise ValueError('row9 fill mismatch')
            values.append(floor(P_v * acc / N_v))
        return len(states), min(values, default=0)

    P9 = 10**6
    history: dict[int, F] = {}
    zb = F(6, 25)
    l_f9 = h_f9 = 0
    for j in range(7, -6, -1):
        l_f9, G_f9 = ph9(j, P9)
        h_f9 = ceil(
            P9
            * (
                G_f9
                - zb
                - sum((v_h - zb) / (2 ** (k_h - j)) for k_h, v_h in history.items())
            )
        )
        if j == -5:
            break
        _, v_h = row9(l_f9, h_f9, 9350, 10650, P9, 90000)
        history[j] = F(v_h, P9)
    if (l_f9, h_f9) != (2924812, 1988867):
        return False

    lo9, hi9, H9 = F(l_f9, P9), F(l_f9 + 1, P9), F(h_f9, P9)
    eta9 = F(13, 200)
    base9, u_b9 = (1 - eta9) / 9, 2 * eta9 / 9

    def inequalities9(t_v: tuple[F, ...]) -> list[tuple[list[F], F]]:
        res = []
        for i, r in enumerate(t_v):
            a_row = [
                (A0 * r.denominator * (lo9 - r) * (s == r) - (hi9 - s))
                if k_i <= i
                else F(0)
                for k_i, s in enumerate(t_v)
            ]
            res.append((a_row, H9 - base9 * sum(a_row)))
        return res

    def possible9(t_v: tuple[F, ...]) -> bool:
        low, up = [F(0)] * len(t_v), [u_b9] * len(t_v)
        for a_row, b_rhs in inequalities9(t_v):
            slack = b_rhs - sum(
                min(q_c * x_c, q_c * y_c) for q_c, x_c, y_c in zip(a_row, low, up)
            )
            if slack < 0:
                return False
            for k_i, q_c in enumerate(a_row):
                if q_c > 0:
                    up[k_i] = min(up[k_i], low[k_i] + slack / q_c)
                if q_c < 0:
                    low[k_i] = max(low[k_i], up[k_i] + slack / q_c)
        return True

    words9: list[tuple[F, ...]] = [()]
    for _ in range(9):
        words9 = [(*t_v, r) for t_v in words9 for r in R9 if possible9((*t_v, r))]
    if len(words9) != 6:
        return False
    Y_dual = (
        (0, 1028, 860, 635, 1494, 400, 356, 308, 267),
        (0, 958, 797, 593, 1389, 369, 308, 0, 267),
    )

    def dual9(t_v: tuple[F, ...], y_v: tuple[int, ...]) -> F:
        rows_i = inequalities9(t_v)
        yv = [F(z_c, 10000) for z_c in y_v]
        return sum(z_c * b_r for z_c, (_, b_r) in zip(yv, rows_i)) + u_b9 * sum(
            max(F(0), 1 - sum(z_c * a_r[k_i] for z_c, (a_r, _) in zip(yv, rows_i)))
            for k_i in range(9)
        )

    if max(min(dual9(t_v, y_v) for y_v in Y_dual) for t_v in words9) != F(
        973400796426737, 15000000000000000
    ):
        return False

    z_osc = 200
    out_osc = []
    for j in (-5, -3, -10, -17, -5, -3, -17):
        l_o, G_o = ph9(j, 1000)
        h_o = ceil(1000 * G_o) - z_osc
        n_o, v_o = row9(l_o, h_o, 1800, 2200, 1000, 18000)
        out_osc.append((n_o, v_o))
        z_osc = max(z_osc, v_o - 10)
    return out_osc == [
        (138, 454),
        (14, 482),
        (8, 490),
        (3, 511),
        (3, 514),
        (2, 532),
        (0, 0),
    ]


def check_clause_c_sharp_120_and_controls() -> bool:
    """Verify Cells 5-6: full outward-directed < 1/120 exclusion, 500-ineq 1/120 witness, & controls."""
    R9 = sorted({F(p, q) for q in range(2, 16) for p in range(1, q) if 2 * q - p <= 15})

    def phase10(j: int) -> tuple[F, F, F]:
        G_v = 2 + sum(_box(j - h)[1] / (2**h) for h in range(1, 25)) + F(1, 2**24)
        k_v = 10**5
        return (
            2 + F(floor(k_v * _box(j)[0]), k_v),
            2 + F(ceil(k_v * _box(j)[1]), k_v),
            F(ceil(k_v * G_v), k_v),
        )

    def greedy10(H_v: F, l_v: F, u_v: F) -> F | None:
        """Outward-directed greedy test: lower ell (l_v) in cost, upper ell (u_v) in gain."""
        used: list[F] = []
        credit = 10 * H_v
        for _ in range(10):
            for r in R9:
                if (
                    2 * L_AL * r.denominator * (1 + used.count(r)) * (l_v - r)
                    <= credit + u_v - r
                ):
                    used.append(r)
                    credit += u_v - r
                    break
            else:
                return None
        return sum(used) / 10

    bag10 = sorted(
        r for r in R9 for _ in range(15 // (2 * r.denominator - r.numerator))
    )
    base10 = sum(bag10[:10]) / 10
    half, b10 = F(1, 2), F(59, 120)
    if not (
        base10 == F(2033, 8400)
        and greedy10(F(251, 100) - base10, F(3), F(3)) == F(47, 100)
        and greedy10(F(251, 100) - F(47, 100) + F(1, 120), F(3), F(3)) == half
    ):
        return False
    for j in (-4, -2, 1):
        l_p, u_p, G_p = phase10(j)
        if greedy10(G_p - b10, l_p, u_p) != half:
            return False
    l_p, u_p, G_p = phase10(2)
    bag2 = [
        r
        for r in R9
        for _ in range(
            floor(10 * (G_p - 2 * b10 + u_p) / (2 * L_AL * r.denominator * (l_p - r)))
        )
    ]
    v2_min = min(x_s for S_c in combinations(bag2, 10) if (x_s := sum(S_c) / 10) > b10)
    hist10 = b10 + (F(1, 4) + F(1, 32) + F(1, 128)) * (half - b10) + (v2_min - b10) / 2
    l_p, u_p, G_p = phase10(3)
    if not (
        v2_min == F(1033, 2100)
        and hist10 == F(265679, 537600)
        and G_p - hist10 == F(120989933, 67200000)
        and greedy10(G_p - hist10, l_p, u_p) is None
    ):
        return False

    # Complete 50-interval, 500-inequality sharp 1/120 equality witness
    cuts10 = sorted(
        [(F(0), F(0)), (half, half), (F(1), F(1))]
        + [_box(j, s) for j in range(1, 25) for s in (0, half)]
    )
    sl10 = [
        F(s)
        for s in ['1/5', '1/4', '1/3', '2/5', '1/2', '1/2', '3/5', '2/3', '3/4', '4/5']
    ]
    Clo10 = 2 + sum((1 + floor(j * L_AL) - j * U_AL) / (2**j) for j in range(1, 25))
    slacks10: list[F] = []
    for (x, X_e), (Y_e, y) in pairwise(cuts10):
        if not (X_e < Y_e):
            return False
        t_m = (X_e + Y_e) / 2
        h_m = Clo10 - F(1, 2**24) - half
        for j in range(1, 25):
            if floor(2 * (t_m - j * U_AL)) != floor(2 * (t_m - j * L_AL)):
                return False
            if _box(j)[1] < t_m:
                h_m -= F(1, 2**j)
            if (t_m - j * U_AL) % 1 < half:
                h_m += F(1, 120 * 2**j)
        pending, used, V_m = sl10[:], [], 10 * h_m
        if t_m < half:
            pending.remove(F(3, 4))
            pending.append(F(2, 3))
        for i in range(1, 11):
            for r in sorted(pending):
                c_m = 2 * U_AL * r.denominator * (used.count(r) + 1)
                v_m = (
                    V_m
                    + (1 - c_m) * (2 - r)
                    + min((10 + i - c_m) * x, (10 + i - c_m) * y)
                )
                if v_m >= 0:
                    used.append(r)
                    pending.remove(r)
                    V_m += 2 - r
                    slacks10.append(v_m / 10)
                    break
            else:
                return False
    if not (
        len(slacks10) == 500
        and min(slacks10) == F(4803835365011, 78643200000000000) > 0
    ):
        return False

    # All-phase controls for 9, 11, 12 cuts
    l9, u9 = F(1054, 665), F(7863, 4961)
    K_c = 26
    xs_c = [(j * l9) % 1 for j in range(1, K_c + 1)]
    if not all(floor(j * l9) == floor(j * u9) for j in range(1, K_c + 1)):
        return False
    Clo_c = 2 + sum((1 + floor(j * l9) - j * u9) / (2**j) for j in range(1, K_c + 1))

    def witness_all(weights: list[int], labels: str) -> tuple[F, F]:
        ns = [F(n_w, sum(weights)) for n_w in weights]
        rs = [F(s) for s in labels.split()]
        z_w = sum(n_w * r for n_w, r in zip(ns, rs))
        best_s = F(100)
        for t_w in [F(0), F(1), *xs_c]:
            H_w = (
                Clo_c
                + t_w
                - sum(F(1, 2**j) for j, x_j in enumerate(xs_c, 1) if x_j <= t_w)
            )
            H_w -= F(1, 2**K_c) + z_w
            mass: dict[F, F] = {}
            for n_w, r in zip(ns, rs):
                w_v = n_w * (2 + t_w - r)
                H_w += w_v
                mass[r] = mass.get(r, F(0)) + w_v
                best_s = min(best_s, H_w - 2 * u9 * r.denominator * mass[r])
        return z_w, best_s

    ns9 = [129626, 99337, 128232, 108409, 94773, 93938, 109701, 129626, 106358]
    return bool(
        max(abs(F(9 * n_w, sum(ns9)) - 1) for n_w in ns9) == F(83317, 500000) < F(1, 6)
        and witness_all(ns9, '1/2 1/3 2/3 3/4 1/4 3/5 4/5 1/2 2/5')
        == (F(8098397, 15000000), F(618171713861, 741282938880000000))
        and witness_all([1] * 11, '1/2 1/3 2/3 3/4 1/2 1/4 3/5 2/5 4/5 2/3 1/5')
        == (F(17, 33), F(96097346899193, 3653042322800640))
        and witness_all([1] * 12, '1/2 1/3 2/3 1/2 1/4 3/4 3/5 2/5 2/3 1/2 1/5 1/3')
        == (F(19, 40), F(110497747968161, 996284269854720))
    )


def main(argv: list[str] | None = None) -> int:
    """Run the L13728 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13728: prefix-truncated log_depth exclusions, Blaschke rigidity, and moving cuts.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13728 checks [{"quick" if quick else "full"}, iv dps={iv.dps}]')

    chk.check(
        'Clause (a): 49.41%/42.02%/46.95% thresholds (< 1/alpha), q^2 - 1 < 3/C_chain, & random-halves DP',
        check_clause_a(quick=quick),
    )
    chk.check(
        'Clause (b): {3a}+ U_1/U_2/U_3, Mahler < 5/2, 7 jump rows, & complete 1,024-interval global enclosure',
        check_clause_b_phase_enclosures(),
    )
    chk.check(
        'Clause (c1-c2): live 3/6/7-piece moving exclusions (53/52, 25/23, 74/73, 321/320), 1/2500 transfer, & 9-cut LP/DP',
        check_clause_c_moving_and_nine_cut(quick=quick),
    )
    chk.check(
        'Clause (c3): full outward-directed < 1/120 exclusion, 50-interval / 500-ineq 1/120 witness, & 9/11/12-cut controls',
        check_clause_c_sharp_120_and_controls(),
    )

    elapsed = time.time() - t0
    print(f'L13728 elapsed: {elapsed:.2f}s')
    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
