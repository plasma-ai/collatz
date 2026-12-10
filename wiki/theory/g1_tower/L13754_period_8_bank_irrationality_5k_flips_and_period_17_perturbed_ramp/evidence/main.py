#!/usr/bin/env python3
"""Zero-assert exact integer, Fraction, and 256-bit flint.arb verification for L13754.

Verifies:
  1. Clauses (a1)-(a2): complementary-pair projection, shift valuations,
     mod-Q^(p^2 Z) inequivalence (p = 1..8), and 256-bit VW arity cutoff (m <= 9).
  2. Clause (a3): 256-bit period 1..8 margins F_p(1/4) > 1/40, F_8(1/4) > 127/4800,
     F_9(1/4) < 0, F'_9(1/4) < 0; exact n = 4 cylinder determinants (p = 1..9),
     hostile non-indicator / signed / odd-denominator checks, short Hankels,
     and exact one-cut v_3(N_n) obstruction.
  3. Clauses (a4)-(a6): exact G_Q coefficient Hankel valuations (e = 0..3, r = 1..5),
     5^k-flip margin 3/16 - 2*alpha/25 > 0.0607029999, and affine-block
     projection + rotation counterexample W_2 = 50 != 36.
  4. Clauses (b1)-(b2): 2^1584962 < 3^10^6 < 2^1584963, 256-bit direct/binary/
     two-prime margins at pinned x = 1/2 (p <= 4, p <= 8, p <= 17 and exact cutoffs),
     direct(p, 3, 12) filters, exact n = 2 table, and n = 4 determinants with
     Gauss rounding.
  5. Clauses (b3)-(b5): 126 oriented balanced-pair prefixes, 18 - 58*sigma > 8,
     512-word 9-pair gcd (511 -> 1, 1 -> 5 at 010101010), m = -12 residues,
     5-pair Thue-Morse Bezout, exact 36,096-bit popcount cone reduction (18,047 bits)
     with 3-hop/5-pair/9-pair traces, and 8-triple 4-hop filter (129-130 bits).
  6. Clause (b7) and hostile controls: sqrt/log near-critical plateau witnesses
     (1320 and 3393 bits) and all six native rational cycle controls (-5, -17,
     23/5, 187/5, 3811/29, L13737).
"""

from __future__ import annotations

import itertools
import math
import sys
import time
from fractions import Fraction
from math import factorial, gcd, isqrt, prod

from flint import arb, ctx, fmpz_mat

from tools import Checker, evidence_parser

ctx.prec = 256

# --- Shared exact helpers -----------------------------------------------------


def tri(n: int) -> int:
    """Return n*(n-1)//2."""
    return n * (n - 1) // 2


def tm(j: int) -> int:
    """Return the Thue-Morse bit popcount(j) mod 2."""
    return j.bit_count() % 2


def vi(x: int, prime: int) -> int:
    """Return exact p-adic valuation of a nonzero integer."""
    x = abs(x)
    if prime == 2:
        return (x & -x).bit_length() - 1
    count = 0
    while x % prime == 0:
        x //= prime
        count += 1
    return count


def val(x: Fraction, prime: int) -> int:
    """Return exact p-adic valuation of a nonzero Fraction."""
    return vi(x.numerator, prime) - vi(x.denominator, prime)


def floorlog(r: Fraction) -> int:
    """Return exact floor(log_2(r)) for a positive Fraction r."""
    n, d = r.numerator, r.denominator
    k = n.bit_length() - d.bit_length()
    return k - int((n << max(0, -k)) < (d << max(0, k)))


def int_det(mat: list[list[int]]) -> int:
    """Compute exact integer matrix determinant via flint.fmpz_mat."""
    return int(fmpz_mat(mat).det())


def bezout(a: int, b: int) -> tuple[int, int, int]:
    """Return (g, u, v) with a*u + b*v = g = gcd(a, b)."""
    u, v, x, y = 1, 0, 0, 1
    while b:
        k = a // b
        a, b, u, x, v, y = b, a - k * b, x, u - k * x, y, v - k * y
    return a, u, v


def cone_minimum(r: int, mod: int) -> tuple[int, int]:
    """Return minimizing (a, b) with a, b >= 0, a + b > 0, a*r + b == 0 (mod)."""
    hi, lo = mod, r
    top_c, low_c = 0, 1
    best_a, best_b, best = 0, mod, mod
    while lo:
        q, rem = divmod(hi, lo)
        nxt = top_c - q * low_c
        hi, lo = lo, rem
        top_c, low_c = low_c, nxt
        if low_c < 0:
            cost = lo - low_c
            if cost < best:
                best = cost
                best_a = -low_c
                best_b = lo
    return best_a, best_b


# --- Clause (a): Paired increasing-depth family -------------------------------

Q_PAIR = Fraction(81, 64)
A_PAIR = Fraction(3**41, 2**64)
S_PAIR = (Fraction(1, 4), Fraction(9, 64), Fraction(9, 32), Fraction(1, 8))
Z_PAIR = (
    Fraction(2**65, 3**43),
    Fraction(2**64, 3**43),
    Fraction(2**68, 3**45),
    Fraction(2**67, 3**45),
)
C_PAIR = (
    Fraction(3 * 2**10, 3**20),
    Fraction(-2, 3**20),
    Fraction(2**43, 3**41),
    Fraction(-3 * 2**31, 3**41),
)


def pair_K(j: int) -> int:
    """Return binary clock K_j = 3 j^2 + 61 j."""
    return 3 * j * j + 61 * j


def pair_P(j: int) -> int:
    """Return ternary clock P_j = 2 j^2 + 39 j."""
    return 2 * j * j + 39 * j


def pair_step(j: int, b: int) -> tuple[int, int, int]:
    """Return (odd count, binary shift, integer toll) for pair j with bit b."""
    d, a = 20 + 2 * j, 10 + j
    toll = 3 ** (d + 1) * (2 ** (a + b) - 1) + 2 ** (a + b + d + 1) * (
        2 ** (a + 1 - b) - 1
    )
    return 2 * d + 1, 3 * d + 4, toll


def pair_weights(b: int) -> tuple[Fraction, ...]:
    """Return the four geometric-mode weights w_(ell, b) for pair orientation b."""
    return (
        Fraction(1, 2**22),
        -Fraction(3**21, 2**64),
        Fraction(2 ** (10 + b) * 3**21, 2**64),
        -Fraction(2 ** (31 + b), 2**64),
    )


def pair_lift(bits: list[int], v: int = 1, shift_mul: int = 0) -> list[int]:
    """Build exact odd-denominator numerator trajectory X_j for pair word bits."""
    p = k = e = 0
    for j, b in enumerate(bits):
        d, a, toll = pair_step(j, b)
        e = 3**d * e + (toll << k)
        p += d
        k += a
    mod = 1 << (k + 1)
    x0 = ((v * ((1 << k) - e) * pow(3, -p, mod)) % mod) + shift_mul * mod
    xs = [x0]
    for j, b in enumerate(bits):
        dep, shift, toll = pair_step(j, b)
        y = 3**dep * xs[-1] + v * toll
        if vi(y, 2) < shift:
            return []
        xs.append(y >> shift)
    return xs


def pair_divisor_bound(
    p: int, n: int, D: int, h: int, bits: list[int], prime: int
) -> int:
    """Compute exact native local row-elimination divisor floor at 2 or 3."""
    backwards = prime == 2
    orders = range(1, h + 1) if backwards else range(h)
    modes = [
        (k, ell, S_PAIR[ell] * Q_PAIR ** (-k if backwards else k))
        for k in orders
        for ell in range(4)
    ]
    modes.sort(key=lambda item: val(item[2], prime))
    base_v = [val(mode[2], prime) for mode in modes]
    prices: list[list[int]] = []
    for i in range(n):
        entries: list[int] = []
        for j in range(n):
            t = D + j
            bids: list[int] = []
            for k, ell, node in modes[i:]:
                if backwards:
                    w = (
                        pair_weights(bits[t + k - 1])[ell]
                        * A_PAIR ** (-k)
                        * Q_PAIR ** (-tri(k))
                        * S_PAIR[ell] ** (k - 1)
                    )
                else:
                    w = (
                        pair_weights(bits[t - k - 1])[ell]
                        * A_PAIR**k
                        * Q_PAIR ** (-tri(k + 1))
                        * S_PAIR[ell] ** (-k - 1)
                    )
                bids.append(val(w, prime) + t * val(node, prime) + p * sum(base_v[:i]))
            for s in range(i + 1):
                u = t + p * s
                exp = -h * u - tri(h) if backwards else h * u - tri(h + 1)
                tail = (
                    val(A_PAIR, prime) * (-h if backwards else h)
                    + val(Q_PAIR, prime) * exp
                )
                bids.append(tail + p * sum(base_v[: i - s]))
            entries.append(min(bids))
        prices.append(entries)
    return min(
        sum(prices[i][j] for i, j in enumerate(order))
        for order in itertools.permutations(range(n))
    )


def check_a1_a2_projections_and_vw() -> bool:
    """Check Clauses (a1)-(a2): pair projections, shift obstruction, and VW windows."""
    # Exact algebraic projection, reciprocal symmetry, and shift valuation for j < 32.
    for j in range(32):
        terms: list[Fraction] = []
        for b in (0, 1):
            d, k, f = pair_step(j, b)
            if (
                d != pair_P(j + 1) - pair_P(j)
                or k != pair_K(j + 1) - pair_K(j)
                or f % 2 == 0
            ):
                return False
            if Fraction(3**d, 2**k) != A_PAIR * Q_PAIR**j:
                return False
            if Fraction(f, 2**k) != sum(
                c * s**j for c, s in zip(pair_weights(b), S_PAIR, strict=True)
            ):
                return False
            terms.append(Fraction(2 ** pair_K(j) * f, 3 ** pair_P(j + 1)))
        total = terms[0] + terms[1]
        if total != sum(
            c * z**j for c, z in zip(C_PAIR, Z_PAIR, strict=True)
        ) / Q_PAIR ** tri(j):
            return False
        diff = (C_PAIR[0] * Z_PAIR[0] ** j + C_PAIR[3] * Z_PAIR[3] ** j) / (
            3 * Q_PAIR ** tri(j)
        )
        if terms[1] - terms[0] != diff or val(diff, 2) != pair_K(j) + 10 + j:
            return False
        mirror = -21 - j
        if Z_PAIR[0] * Z_PAIR[3] != Q_PAIR ** (-22) or Z_PAIR[1] * Z_PAIR[
            2
        ] != Q_PAIR ** (-22):
            return False
        if Z_PAIR[0] ** mirror / Q_PAIR ** tri(mirror) != Fraction(2, 3) ** 21 * Z_PAIR[
            3
        ] ** j / Q_PAIR ** tri(j):
            return False
        for h in (1, 2, 4, 8):
            w = Fraction(2 ** pair_K(h), 3 ** pair_P(h))
            _, _, f1 = pair_step(h + j, 1)
            _, _, f0 = pair_step(h + j, 0)
            shifted_diff = Fraction(
                (f1 - f0) * 2 ** pair_K(h + j), 3 ** pair_P(h + j + 1)
            )
            if val(shifted_diff / w / diff, 2) != h * (6 * j + 1):
                return False

    # Pairwise inequivalence mod Q^(p^2 Z) for p = 1..8 and 6-point alternating.
    for length in range(1, 9):
        pts = [
            z**length * Q_PAIR ** (-length * a - tri(length))
            for a in range(length)
            for z in Z_PAIR
        ]
        den = 4 * length * length
        for i, x in enumerate(pts):
            for y in pts[:i]:
                v3 = val(x / y, 3)
                if v3 % den == 0 and x / y == Q_PAIR ** (length * length * (v3 // den)):
                    return False
    if val((-Z_PAIR[0]) / (-Z_PAIR[3]), 3) != 2:
        return False

    # Exact integer + 256-bit arb VW certificates.
    if not (2**19 < 3**12 and 3**200 < 2**317):
        return False
    upper = Fraction(17, 317)
    if not ((19 - 18 * upper) ** 2 > 325 and (21 - Fraction(20, 19)) ** 2 < 401):
        return False

    alpha = arb(3).log() / arb(2).log()
    gamma = arb(1) - arb(6) / (arb(4) * alpha)
    g4 = (arb(9) - arb(65).sqrt()) / arb(8)
    g9 = (arb(19) - arb(325).sqrt()) / arb(18)
    g10 = (arb(21) - arb(401).sqrt()) / arb(20)
    theta4 = (arb(7) + arb(65).sqrt()) / (arb(2) - gamma * (arb(9) + arb(65).sqrt()))
    exp4 = arb(1) + theta4 + arb(1) / arb(4)
    return bool(
        arb(1) / arb(19) < gamma < arb(17) / arb(317) < arb(1) / arb(18) < g4
        and gamma < g9
        and gamma > g10
        and exp4 < arb(16)
    )


def check_a3_period8_determinants_and_onecut(quick: bool) -> bool:
    """Check Clause (a3): F_p(1/4) margins, cylinders p=1..9, hostile words, one-cut."""
    alpha_hi = Fraction(317, 200)
    alpha_lo = Fraction(19, 12)

    def f_exact(p: int, a: Fraction) -> Fraction:
        x = Fraction(1, 4)
        return (
            Fraction(1, 2)
            + Fraction(p, 4)
            + a * (Fraction(1, 4) + Fraction(p, 6))
            - (2 * a - 3) * (x * x + (p + 1) * x + Fraction((p + 1) ** 2, 3))
        )

    if f_exact(8, alpha_hi) != Fraction(127, 4800):
        return False
    if not all(f_exact(p, alpha_hi) > Fraction(1, 40) for p in range(1, 9)):
        return False
    if not (f_exact(9, alpha_lo) < 0):
        return False

    # 256-bit arb certification of F_p(1/4) and F'_9(1/4).
    alpha = arb(3).log() / arb(2).log()
    sigma = arb(2) * alpha - arb(3)

    def f_arb(p: int, x: arb) -> arb:
        return (
            arb(3) * x / arb(4)
            + arb(5) / arb(16)
            + arb(p) / arb(4)
            + alpha * (x / arb(2) + arb(1) / arb(8) + arb(p) / arb(6))
            - sigma * (x * x + arb(p + 1) * x + arb((p + 1) ** 2) / arb(3))
        )

    x0 = arb(1) / arb(4)
    if not all(f_arb(p, x0) > arb(1) / arb(40) for p in range(1, 9)):
        return False
    if not (f_arb(8, x0) > arb(127) / arb(4800)):
        return False
    f9_deriv = arb(3) / arb(4) + alpha / arb(2) - sigma * (arb(2) * x0 + arb(10))
    if not (f_arb(9, x0) < arb(0) and f9_deriv < arb(0)):
        return False

    # Exact short 2x2 Hankel table.
    expected_short = (
        ('0000', (11, 0)),
        ('1111', (12, 0)),
        ('0101', (12, 1)),
        ('1010', (11, 3)),
        ('0110', (12, 0)),
        ('1001', (11, 1)),
        ('0100', (12, 1)),
        ('1011', (11, 3)),
    )
    for prefix, want in expected_short:
        xs = pair_lift([int(ch) for ch in prefix])
        h2 = xs[1] * xs[3] - xs[2] * xs[2]
        if (vi(h2, 2), vi(h2, 3)) != want:
            return False
    for p in range(3, 10):
        xs = pair_lift([int(j % p == 0) for j in range(p + 3)])
        h2p = xs[1] * xs[p + 2] - xs[2] * xs[p + 1]
        if (vi(h2p, 2), vi(h2p, 3)) != (11, 1 + vi(2**p - 1, 3)):
            return False

    # n = 4 finite cylinder determinants for p = 1..9 (quick: p in {1, 2, 5, 8, 9}).
    n = 4
    h = D = (n + 3) // 4 + 2
    periods = (1, 2, 5, 8, 9) if quick else tuple(range(1, 10))
    for p in periods:
        bits = [int(j % p == 0) for j in range(D + (p + 1) * (n - 1) + h)]
        xs = pair_lift(bits)
        det_val = int_det([[xs[D + p * i + j] for j in range(n)] for i in range(n)])
        if det_val <= 0:
            return False
        for prime in (2, 3):
            floor_v = pair_divisor_bound(p, n, D, h, bits, prime)
            if vi(det_val, prime) < floor_v:
                return False

    # Hostile arbitrary non-indicator period-3, 5, 8 words with odd v in {1, 3, 5} & negative lifts.
    hostile_patterns = ((0, 1, 1), (0, 1, 0, 1, 1), (0, 1, 1, 0, 1, 0, 0, 1))
    for pat in hostile_patterns:
        p = len(pat)
        bits = [pat[j % p] for j in range(D + (p + 1) * (n - 1) + h)]
        f2 = pair_divisor_bound(p, n, D, h, bits, 2)
        f3 = pair_divisor_bound(p, n, D, h, bits, 3)
        for v_den, s_mul in ((1, 0), (3, 0), (5, -1)):
            xs = pair_lift(bits, v=v_den, shift_mul=s_mul)
            det_val = int_det([[xs[D + p * i + j] for j in range(n)] for i in range(n)])
            if det_val == 0 or vi(det_val, 2) < f2 or vi(det_val, 3) < f3:
                return False

    # Exact one-cut obstruction v_3(N_n) for n = 1..19.
    for n_cut in range(1, 20):
        bits = [tm(j) for j in range(n_cut)]
        xs = pair_lift(bits)
        m0 = xs[0]
        sum_u = sum(
            Fraction(2 ** pair_K(j) * pair_step(j, bits[j])[2], 3 ** pair_P(j + 1))
            for j in range(n_cut)
        )
        n_num = 3 ** pair_P(n_cut) * (m0 + sum_u)
        if n_num.denominator != 1:
            return False
        n_int = n_num.numerator
        g_last = 10 + (n_cut - 1) + 1 - bits[-1]
        want_v3 = 0 if (g_last % 2 == 1) else 1 + vi(g_last // 2, 3)
        if vi(n_int, 2) != pair_K(n_cut) or vi(n_int, 3) != want_v3:
            return False
    return True


def check_a4_a5_a6_gq_5k_and_blocks() -> bool:
    """Check Clauses (a4)-(a6): G_Q Hankels, 5^k-flip margin, affine-block balance."""
    # Exact coefficient Hankel valuations for TM, alternating, and constant signs.
    sign_fns = (
        lambda m: 2 * tm(m) - 1,
        lambda m: 1 if m % 2 == 0 else -1,
        lambda _m: 1,
    )
    for sfn in sign_fns:
        for e in range(4):
            for r in range(1, 6):
                # Clear common denominator 3^(4*tri(e + 2*r - 2)) to use exact integer det.
                max_idx = e + 2 * r - 2
                scale_3 = 4 * tri(max_idx)
                mat = [
                    [
                        sfn(e + i + j)
                        * (2 ** (6 * tri(e + i + j)))
                        * (3 ** (scale_3 - 4 * tri(e + i + j)))
                        for j in range(r)
                    ]
                    for i in range(r)
                ]
                h_int = int_det(mat)
                if h_int == 0:
                    return False
                want_v2 = 6 * r * tri(e + r - 1)
                want_v3 = -4 * sum(tri(e + 2 * i) for i in range(r))
                if vi(h_int, 2) != want_v2 or vi(h_int, 3) - r * scale_3 != want_v3:
                    return False

    # Clause (a5): 5^k-flip margin in 256-bit arb.
    alpha = arb(3).log() / arb(2).log()
    margin_5k = arb(3) / arb(16) - arb(2) * alpha / arb(25)
    if not (arb(607029999) / arb(10**10) < margin_5k < arb(60703) / arb(10**6)):
        return False

    # Clause (a6): rotation counterexample W_2 = 50 != 36 and affine-block identity.
    def rotations(word: tuple[int, ...]) -> list[tuple[int, ...]]:
        return [word[k:] + word[:k] for k in range(len(word))]

    def moments(words: list[tuple[int, ...]]) -> list[int]:
        return [sum(1 << sum(w[:k]) for w in words) for k in range(len(words[0]) + 1)]

    canon = moments(rotations((0, 1, 2, 3)))
    other = moments(rotations((0, 2, 1, 3)))
    if (canon[2], other[2]) != (50, 36):
        return False

    for r_len, c_step, slopes in (
        (3, 2, (3, 3, 3)),
        (4, 1, (2, 2, 2, 2)),
        (3, 1, (0, 1, 3)),
    ):
        d0 = 20
        u_vec = tuple(5 + s for s in range(r_len))
        base = tuple(range(r_len))
        w_list = rotations(base)
        mom = moments(w_list)
        b_tot = sum(d0 + c_step * s for s in range(r_len))
        a0 = sum(d0 + c_step * (s + 1) + u_vec[s] + base[s] for s in range(r_len))
        v_exp, u_exp = c_step * r_len * r_len, c_step * r_len * r_len + sum(slopes)
        q_blk = Fraction(3**v_exp, 2**u_exp)
        direct = [Fraction(0)] * len(w_list)
        n2 = [0] * len(w_list)
        n3 = [0] * len(w_list)
        expansion = Fraction(0)
        for j in range(6):
            for who in range(r_len):
                offsets = w_list[(who + j) % r_len]
                for s in range(r_len):
                    d_val = d0 + c_step * (r_len * j + s)
                    g_val = u_vec[s] + slopes[s] * j + offsets[s]
                    n3[who] += d_val
                    direct[who] += Fraction(((1 << g_val) - 1) << n2[who], 3 ** n3[who])
                    n2[who] += g_val + d_val + c_step
            for s in range(r_len):
                b_s = sum(d0 + c_step * i for i in range(s + 1))
                a_s = sum(d0 + c_step * (i + 1) + u_vec[i] for i in range(s))
                u_s = s * c_step * r_len + sum(slopes[:s])
                z_s = Fraction(1 << (a0 + u_s), 3 ** (b_tot + (s + 1) * c_step * r_len))
                expansion += (
                    Fraction(1 << a_s, 3**b_s)
                    * z_s**j
                    / q_blk ** tri(j)
                    * ((1 << (u_vec[s] + slopes[s] * j)) * mom[s + 1] - mom[s])
                )
            if sum(direct) != expansion:
                return False
    return True


# --- Clause (b): Perturbed expanding ramp -------------------------------------

A_RAMP = Fraction(3**65, 2**91)
B_RAMP = Fraction(9, 8)
C_RAMP = Fraction(3, 2) * A_RAMP * A_RAMP * B_RAMP
Q_RAMP = B_RAMP**4
U_RAMP = Fraction(5, 4)
V_RAMP = Fraction(3, 2**27)


def ramp_row(
    i: int, bit: int, depth: int | None = None, gap: int | None = None
) -> tuple[int, int, int]:
    """Return single-hop shifted row (3^(d+1), toll, length) on the expanding ramp."""
    d = 64 + 2 * i + bit if depth is None else depth
    g = 24 + i if gap is None else gap
    return 3 ** (d + 1), (10 * (1 << g) - 3) << d, d + g + 3


def ramp_join(
    left: tuple[int, int, int], right: tuple[int, int, int]
) -> tuple[int, int, int]:
    """Compose two shifted affine rows."""
    a, b, t = left
    c, e, s = right
    return a * c, b * c + (e << t), t + s


def ramp_anchors(bits: list[int]) -> list[tuple[int, int, int]]:
    """Return cumulative shifted rows at every hop anchor for jitter word bits."""
    out = [(1, 0, 0)]
    for i, bit in enumerate(bits):
        out.append(ramp_join(out[-1], ramp_row(i, bit)))
    return out


def ramp_residue(r_tuple: tuple[int, int, int]) -> int:
    """Return exact unshifted residue r_t in [0, 2^t) for shifted row r_tuple."""
    a, b, t = r_tuple
    return (-1 - b * pow(a, -1, 1 << t)) % (1 << t)


def literal_residue(word: str, signed: int = 1) -> int:
    """Return exact starting residue mod 2^len(word) for a literal parity word."""
    a, b = 1, 0
    for t, bit in enumerate(word):
        if bit == '1':
            a, b = 3 * a, 3 * b + signed * (1 << t)
    mod = 1 << len(word)
    return (-b * pow(a, -1, mod)) % mod


def positive_gauss(r: int, mod: int) -> tuple[int, int]:
    """Gauss-reduce (1, -r), (0, mod) and round about (R, R) to a positive pair."""
    u = (1, -r)
    v = (0, mod)

    def dot(x: tuple[int, int], y: tuple[int, int]) -> int:
        return x[0] * y[0] + x[1] * y[1]

    def area(x: tuple[int, int], y: tuple[int, int]) -> int:
        return x[0] * y[1] - x[1] * y[0]

    while True:
        if dot(v, v) < dot(u, u):
            u, v = v, u
        k = (2 * dot(u, v) + dot(u, u)) // (2 * dot(u, u))
        if k == 0:
            break
        v = (v[0] - k * u[0], v[1] - k * u[1])
    if u[0] * u[1] > 0:
        a, b = abs(u[0]), abs(u[1])
    else:
        radius = 2 * (abs(u[0]) + abs(u[1]) + abs(v[0]) + abs(v[1]))
        target = (radius, radius)
        d = area(u, v)
        i_c = (2 * area(target, v) + d) // (2 * d)
        j_c = (2 * area(u, target) + d) // (2 * d)
        a, b = i_c * u[0] + j_c * v[0], i_c * u[1] + j_c * v[1]
    return a, b


def check_b1_b2_thresholds_and_determinants(quick: bool) -> bool:
    """Check Clauses (b1)-(b2): margins, direct filters, and periodic determinants."""
    # Exact integer log_2(3) bracket: 2^1584962 < 3^10^6 < 2^1584963.
    scale = 10**6
    if not ((1 << 1584962) < 3**scale < (1 << 1584963)):
        return False

    log_lo, log_hi = Fraction(1584962, scale), Fraction(1584963, scale)

    def margin_f(
        p: int, x: Fraction, places: int, alpha_val: Fraction, sigma_val: Fraction
    ) -> Fraction:
        real_f = sigma_val * (x * x + (p + 1) * x + Fraction((p + 1) ** 2, 3)) / 2
        return (
            Fraction(3, 4) * x
            + Fraction(p, 4)
            + Fraction(3, 8)
            + places * alpha_val * (x / 2 + Fraction(2 * p + 1, 12))
            - real_f
        )

    for alpha_f in (log_lo, log_hi):
        sigma_f = 2 * alpha_f - 3
        direct4 = 30 + Fraction(3, 2) - 4 * sigma_f - sigma_f * 18**2 / 2
        direct5 = Fraction(9, 2) / sigma_f + Fraction(3, 2) - 5 * (6 + sigma_f)
        if not (direct4 > 3 and direct5 < 0):
            return False
        if not all(
            margin_f(p, Fraction(1, 2), 0, alpha_f, sigma_f) > 0 for p in range(1, 9)
        ):
            return False
        if not (margin_f(9, Fraction(0), 0, alpha_f, sigma_f) < 0):
            return False
        if not all(
            margin_f(p, Fraction(1, 2), 1, alpha_f, sigma_f) > Fraction(1, 20)
            for p in range(1, 18)
        ):
            return False
        if not (margin_f(18, Fraction(1, 2), 1, alpha_f, sigma_f) < 0):
            return False

    # 256-bit arb check of the same thresholds.
    alpha = arb(3).log() / arb(2).log()
    sigma = arb(2) * alpha - arb(3)
    x_half = arb(1) / arb(2)

    def margin_arb(p: int, x: arb, z: int) -> arb:
        return (
            arb(3) * x / arb(4)
            + arb(p) / arb(4)
            + arb(3) / arb(8)
            + arb(z) * alpha * (x / arb(2) + arb(2 * p + 1) / arb(12))
            - (sigma / arb(2)) * (x * x + arb(p + 1) * x + arb((p + 1) ** 2) / arb(3))
        )

    if not (margin_arb(8, x_half, 0) > arb(0) and margin_arb(9, arb(0), 0) < arb(0)):
        return False
    if not (
        margin_arb(17, x_half, 1) > arb(1) / arb(20)
        and margin_arb(18, x_half, 1) < arb(0)
    ):
        return False

    # Direct stride-p polynomial check for p = 1..5 (m = 3, J = 12).
    for p in range(1, 6):
        m, j_start = 3, 12
        poly = [1]
        for k in range(1, m + 1):
            for e in (0, 1):
                hi_c, lo_c = 3 ** (2 * k * p), 1 << ((3 * k - e) * p)
                poly = [
                    hi_c * u - lo_c * v
                    for u, v in zip([0, *poly], [*poly, 0], strict=True)
                ]
        bits = [int(i % p == 0) for i in range(j_start + 2 * p * m + m)]
        stages = ramp_anchors(bits)
        r = ramp_residue(stages[-1])
        t_ref = stages[j_start + 2 * p * m][2]
        a_c, b_c = 0, 0
        for j, c in enumerate(poly):
            u, v, t = stages[j_start + p * j]
            a_c += (c * u) << (t_ref - t)
            b_c += (c * (u + v)) << (t_ref - t)
        nu = (
            91 * m
            + 3 * (m * j_start + tri(m))
            + sum(p * (6 * k - 1) for k in range(1, m + 1))
        )
        n_tot = stages[-1][2]
        val_ar = vi(a_c * r + b_c, 2) if (a_c * r + b_c) != 0 else n_tot + vi(a_c, 2)
        star = min(val_ar, n_tot + vi(a_c, 2))
        if min(a_c, b_c) <= 0 or star < t_ref + nu:
            return False

    # Determinant cases: exact n = 2 table + n = 4 sweep with Gauss rounding.
    def run_det_case(p: int, n: int, D: int) -> tuple[bool, list[int]]:
        h = (n + 1) // 2
        end = D + (p + 1) * (n - 1) + h
        bits = [int(i % p == 0) for i in range(end)]
        stages = ramp_anchors(bits)
        n_tot = stages[-1][2]
        p_vec = [Fraction(a, 1 << t) for a, _b, t in stages]
        r = ramp_residue(stages[-1])

        def cell(prime: int, i: int, t: int) -> int:
            if prime == 2:
                lev = [3 * k - e for k in range(1, h + 1) for e in (1, 0)]
                vals = [
                    sum(91 + 3 * (t + j) + bits[t + j] for j in range(k))
                    + (-27 - (t + k - 1) if e else -2)
                    for k in range(1, h + 1)
                    for e in (1, 0)
                ]
                rem_fn = lambda tt: sum(
                    91 + 3 * (tt + j) + bits[tt + j] for j in range(h)
                )
            else:
                lev = [2 * k for k in range(h) for _e in (0, 1)]
                vals = [
                    sum(65 + 2 * (t - j) + bits[t - j] for j in range(1, k + 1)) + e
                    for k in range(h)
                    for e in (0, 1)
                ]
                rem_fn = lambda tt: sum(
                    65 + 2 * (tt - j) + bits[tt - j] for j in range(1, h + 1)
                )
            price = [p * sum(lev[:z]) for z in range(i + 1)]
            return min(
                [v_val + price[i] for v_val in vals[i:]]
                + [rem_fn(t + p * j) + price[i - j] for j in range(i + 1)]
            )

        e2 = min(
            sum(cell(2, i, D + j) for i, j in enumerate(pi))
            for pi in itertools.permutations(range(n))
        )
        e3 = min(
            sum(cell(3, i, D + j) for i, j in enumerate(pi))
            for pi in itertools.permutations(range(n))
        )
        nodes = [B_RAMP ** (p * j) for j in range(n)]
        invnorm = sum(
            prod((1 + y) / abs(x - y) for y in nodes if y != x) for x in nodes
        )
        if not (2 * n * invnorm < p_vec[D]):
            return False, []
        cap = (3**n) * factorial(n) * prod(p_vec[D + (p + 1) * i] for i in range(n))
        for num, den in ((r, 1), (r + (1 << n_tot), 1), (2 * r, 2), (1 << n_tot, 0)):
            states: list[int] = []
            for a_s, v_s, t_s in stages:
                num_val = a_s * (num + den) + v_s * den
                if num_val % (1 << t_s) != 0:
                    return False, []
                states.append(num_val >> t_s)
            d_val = int_det(
                [[states[D + p * i + j] for j in range(n)] for i in range(n)]
            )
            if not (0 < d_val <= cap * max(num, den) ** n):
                return False, []
            if d_val % ((1 << e2) * (3**e3)) != 0:
                return False, []
        bits_floor = floorlog(Fraction((1 << e2) * (3**e3), 1) / cap) // n
        ga, gb = positive_gauss(r, 1 << n_tot)
        if min(ga, gb) <= 0 or (ga * r + gb) % (1 << n_tot) != 0:
            return False, []
        return True, [p, n, D, n_tot, e2, e3, bits_floor]

    want_n2 = (
        [2, 2, 1, 488, 165, 1, 49],
        [3, 2, 1, 593, 166, 1, 43],
        [4, 2, 1, 702, 168, 1, 38],
    )
    for row_want in want_n2:
        ok, got = run_det_case(row_want[0], 2, 1)
        if not ok or got != row_want:
            return False

    n4_periods = (2, 8, 17) if quick else (2, 4, 8, 9, 17, 18)
    for p in n4_periods:
        ok, _ = run_det_case(p, 4, 5)
        if not ok:
            return False
    return True


def check_b3_b4_b5_pairs_gcd_and_filters(quick: bool) -> bool:
    """Check Clauses (b3)-(b5): 126 pairs, 512 9-pair gcds, traces, 4-hop filter."""
    # Direct balanced-pair constant 18 - 58*sigma > 8 in 256-bit arb.
    alpha = arb(3).log() / arb(2).log()
    sigma = arb(2) * alpha - arb(3)
    if not (arb(18) - arb(58) * sigma > arb(8)):
        return False

    # 126 oriented prefixes k = 1..6.
    z_vec = [
        v / (C_RAMP * Q_RAMP) for v in (1, Fraction(1, 4), B_RAMP**2, B_RAMP**2 / 4)
    ]
    c_vec = [
        2 * U_RAMP / C_RAMP,
        -V_RAMP / C_RAMP,
        Fraction(5, 2) * A_RAMP * B_RAMP * U_RAMP / C_RAMP,
        -Fraction(5, 2) * A_RAMP * B_RAMP * V_RAMP / C_RAMP,
    ]
    cases = 0
    for k in range(1, 7):
        clock = 6 * k * k + 180 * k
        phi = sum(
            c * sum(Q_RAMP ** (-tri(j)) * v**j for j in range(k))
            for c, v in zip(c_vec, z_vec, strict=True)
        )
        for orient in itertools.product(range(2), repeat=k):
            bits = [s for bit in orient for s in (bit, 1 - bit)]
            one = ramp_anchors(bits)[-1]
            two = ramp_anchors([1 - s for s in bits])[-1]
            if one[0] != two[0] or one[2] != clock or two[2] != clock:
                return False
            if Fraction(one[1] + two[1], one[0]) != phi:
                return False
            if (
                phi.numerator
                + (ramp_residue(one) + ramp_residue(two) + 2) * phi.denominator
            ) % (1 << clock) != 0:
                return False
            cases += 1
    if cases != 126:
        return False

    # Exhaustive 512-word 9-pair gcd classification + m = -12 residues.
    terms: list[list[int]] = []
    for m in range(9):
        vals_m: list[int] = []
        for w in (0, 1):
            _, cost, _ = ramp_join(ramp_row(2 * m, w), ramp_row(2 * m + 1, 1 - w))
            vals_m.append(cost >> (64 + 4 * m + w))
        if gcd(vals_m[0], vals_m[1]) != 1:
            return False
        terms.append(vals_m)
    hist: dict[int, int] = {}
    for ws in itertools.product(range(2), repeat=9):
        g = math.gcd(*(vals_m[w] for vals_m, w in zip(terms, ws, strict=True)))
        want_g = 5 if all(w == m % 2 for m, w in enumerate(ws)) else 1
        if g != want_g:
            return False
        hist[g] = hist.get(g, 0) + 1
    if hist != {1: 511, 5: 1}:
        return False

    primes = (5, 7, 11, 13, 17, 29, 97, 113)
    aa, dd = 7 * 3**19, 17 * 2**21
    residues = [[x % p for p in primes] for x in (aa + dd, 3 * aa + 2 * dd)]
    if residues != [[3, 3, 7, 2, 2, 9, 93, 79], [0, 6, 9, 12, 6, 28, 75, 40]]:
        return False

    # Exhaustive 8-triple 4-hop filter (exact certified bits).
    def short_filter(bits: list[int]) -> int:
        stages = ramp_anchors(bits[:4])
        t_ref = stages[2][2] + 1
        a_c, b_c = 0, 0
        for coeff, bit, (p_s, z_s, t_s) in zip(
            (32, -108, 81), bits, stages, strict=False
        ):
            wt = coeff * (3**bit) << (t_ref - t_s - bit)
            a_c += wt * p_s
            b_c += wt * (p_s + z_s)
        r = ramp_residue(stages[-1])
        star = min(vi(a_c * r + b_c, 2), stages[-1][2] + vi(a_c, 2))
        if min(a_c, b_c) <= 0 or star != t_ref + 162 + bits[1]:
            return -1
        return star - (a_c + b_c - 1).bit_length()

    scores = [
        short_filter([*triple, 0]) for triple in itertools.product(range(2), repeat=3)
    ]
    if scores != [130, 129, 130, 130, 129, 129, 130, 129]:
        return False

    # 3-hop exact representation + 5-pair/9-pair traces on popcount cylinder.
    n_hops = 44 if quick else 128
    tm_bits = [tm(i) for i in range(n_hops)]
    stages = ramp_anchors(tm_bits)
    end = stages[-1]
    r_tm = ramp_residue(end)
    n_bits = end[2]
    opt_a, opt_b = cone_minimum(r_tm, 1 << n_bits)
    if min(opt_a, opt_b) <= 0 or (opt_a * r_tm + opt_b) % (1 << n_bits) != 0:
        return False
    if not quick and (
        n_bits != 36096 or n_bits - (opt_a + opt_b - 1).bit_length() != 18047
    ):
        return False

    # 3-hop trace check.
    early = [ramp_row(i, tm_bits[i]) for i in range(2)]
    norm_u = [z >> (64 + 2 * i + tm_bits[i]) for i, (_, z, _) in enumerate(early)]
    g3, s3, t3 = bezout(norm_u[0], norm_u[1])
    if g3 != 1:
        return False
    shift = max(64 + tm_bits[0], 66 + tm_bits[1])
    facs = [
        k * (opt_b - opt_a) << (shift - 64 - 2 * i - tm_bits[i])
        for i, k in enumerate((s3, t3))
    ]
    c3 = [
        (opt_a << shift) - facs[0] * early[0][0],
        (facs[0] << early[0][2]) - facs[1] * early[1][0],
        facs[1] << early[1][2],
    ]
    u_chk = sum(
        k * Fraction(a, 1 << t) for k, (a, _b, t) in zip(c3, stages[:3], strict=True)
    )
    v_chk = sum(
        k * Fraction(a + b, 1 << t) for k, (a, b, t) in zip(c3, stages[:3], strict=True)
    )
    if (u_chk, v_chk) != (opt_a << shift, opt_b << shift):
        return False

    # 5-pair Thue-Morse Bezout trace (0, 3, 6, 9, 21) and 9-pair trace (0..8).
    for selected in ((0, 3, 6, 9, 21), tuple(range(9))):
        pairs_s = [
            ramp_join(
                ramp_row(2 * m, tm_bits[2 * m]), ramp_row(2 * m + 1, tm_bits[2 * m + 1])
            )
            for m in selected
        ]
        depths_s = [64 + 4 * m + tm_bits[2 * m] for m in selected]
        odd_parts = [z >> d for (_, z, _), d in zip(pairs_s, depths_s, strict=True)]
        coeffs: list[int] = []
        g_cur = 0
        for u in odd_parts:
            g_cur, s_c, t_c = bezout(g_cur, u)
            coeffs = [s_c * k for k in coeffs] + [t_c]
        if g_cur != 1:
            return False
        dmax = max(depths_s)
        local: dict[int, int] = {0: opt_a << dmax}
        for m, (p_s, _, l_s), d_s, v_c in zip(
            selected, pairs_s, depths_s, coeffs, strict=True
        ):
            k_w = ((opt_b - opt_a) * v_c) << (dmax - d_s)
            local[2 * m] = local.get(2 * m, 0) - k_w * p_s
            local[2 * m + 2] = local.get(2 * m + 2, 0) + (k_w << l_s)
        slope = sum(
            k * Fraction(stages[i][0], 1 << stages[i][2]) for i, k in local.items()
        )
        const = sum(
            k * Fraction(stages[i][0] + stages[i][1], 1 << stages[i][2])
            for i, k in local.items()
        )
        if (slope, const) != (opt_a << dmax, opt_b << dmax):
            return False
    return True


def check_b7_plateaus_and_hostile_controls() -> bool:
    """Check Clause (b7) sqrt/log plateau witnesses and all six hostile cycle controls."""
    # Plateau witnesses: sqrt (N=5341, cert gain 1320) and log (N=6855, cert gain 3393).
    want_plateaus = (
        ('sqrt', 70, 36, 49, 5341, 1320),
        ('log', 69, 31, 63, 6855, 3393),
    )
    for label, d_plat, start, end, want_n, want_gain in want_plateaus:
        ds = [
            64 + (isqrt(i) if label == 'sqrt' else (i + 1).bit_length() - 1)
            for i in range(end)
        ]
        if ds[start:] != [d_plat] * (end - start):
            return False
        rs = [
            ramp_row(i, 0, d0, (3 ** (d0 + 1)).bit_length() - 1 - d0 - 3)
            for i, d0 in enumerate(ds)
        ]
        left = (1, 0, 0)
        for blk in rs[:start]:
            left = ramp_join(left, blk)
        whole = left
        for blk in rs[start:]:
            whole = ramp_join(whole, blk)
        a_b, z_b, l_b = rs[start]
        u_l, v_l, t_l = left
        coef = (a_b - (1 << l_b)) * u_l
        const = (a_b - (1 << l_b)) * (u_l + v_l) + (z_b << t_l)
        r = ramp_residue(whole)
        e_prec = t_l + l_b * (end - start)
        if (
            whole[2] != want_n
            or min(coef, const) <= 0
            or (coef * r + const) % (1 << e_prec) != 0
        ):
            return False
        cert_gain = e_prec - (coef + const - 1).bit_length()
        if cert_gain != want_gain:
            return False

    # Five small native rational cycles: verify zero net depth drift & exact coin floors.
    want_cycles = (
        (5, 1, -1, 3, 256, 2),
        (17, 1, -1, 11, 256, 4),
        (23, 5, 1, 5, 256, 4),
        (187, 5, 1, 27, 256, 7),
        (3811, 29, 1, 65, 260, 11),
    )
    for n_c, q_c, sgn, period, t_prec, want_floor in want_cycles:
        x = n_c
        bits_c: list[int] = []
        for idx in range(period):
            bit = x % 2
            bits_c.append(bit)
            x = (3 * x + sgn * q_c) // 2 if bit else x // 2
            if x == n_c and idx + 1 != period:
                return False
        if x != n_c:
            return False
        start_idx = next(i for i in range(period) if bits_c[i] and not bits_c[i - 1])
        rot = bits_c[start_idx:] + bits_c[:start_idx]
        depths = [len(list(grp)) for b, grp in itertools.groupby(rot) if b]
        if sum(depths[(i + 1) % len(depths)] - d for i, d in enumerate(depths)) != 0:
            return False
        word = ''.join(str(b) for b in bits_c)
        if '1' * 64 in word * 2:
            return False
        rep = (word * ((t_prec + len(word) - 1) // len(word)))[:t_prec]
        r_c = literal_residue(rep, sgn)
        aa, bb = cone_minimum(r_c, 1 << t_prec)
        if (n_c - q_c * r_c) % (1 << t_prec) != 0:
            return False
        if (aa * n_c + bb * q_c) % (1 << t_prec) != 0 or (1 << t_prec) > max(
            n_c, q_c
        ) * (aa + bb):
            return False
        if t_prec - (aa + bb - 1).bit_length() != want_floor:
            return False

    # Sixth hostile control: L13737 12-gap prefix (1217 letters, first-hop gain 63).
    j_int = 1 << 70
    ln2 = arb(2).log()
    b_val = arb(64) * ((arb(3) / arb(2)).log() / ln2)
    s_ceil = (b_val * arb(j_int)).ceil().unique_fmpz()
    if s_ceil is None:
        return False
    s_int = int(s_ceil) + 1
    if gcd(s_int, j_int) != 2 or not (37 * j_int < s_int < 38 * j_int):
        return False
    gs = [((i + 1) * s_int) // j_int - (i * s_int) // j_int for i in range(12)]
    if gs != [37, 37, 38, 37, 38, 37, 38, 37, 37, 38, 37, 38]:
        return False
    w_giant = ''.join('1' * 64 + '0' * g for g in gs)
    if len(w_giant) != 1217 or {192 - 2 * g for g in gs} != {116, 118}:
        return False
    first_hop = w_giant[: 64 + gs[0]]
    fa, fb = cone_minimum(literal_residue(first_hop), 1 << len(first_hop))
    return len(first_hop) - (fa + fb - 1).bit_length() == 63


def main(argv: list[str] | None = None) -> int:
    """Run the L13754 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13754: paired period 1..8 bank irrationality, 5^k-flips, G_Q '
        'Hankels, affine-block balance, perturbed-ramp period <= 17 determinants, '
        '512-word 9-pair gcd, 4-hop filter, plateaus, and six hostile controls.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13754 checks [{"quick" if quick else "full"}, arb prec={ctx.prec}]')

    chk.check(
        'Clauses (a1)-(a2): complementary-pair projection, shift valuations, mod-Q^(p^2 Z) inequivalence, and VW arity cutoff m <= 9',
        check_a1_a2_projections_and_vw(),
    )
    chk.check(
        'Clause (a3): F_p(1/4) > 1/40 (p=1..8), F_9 < 0, n=4 cylinders, hostile words/denominators, short Hankels, and one-cut v_3(N_n)',
        check_a3_period8_determinants_and_onecut(quick),
    )
    chk.check(
        'Clauses (a4)-(a6): G_Q Hankel valuations, 5^k-flip margin 3/16 - 2*alpha/25 > 0.0607029999, and affine-block balance',
        check_a4_a5_a6_gq_5k_and_blocks(),
    )
    chk.check(
        'Clauses (b1)-(b2): 256-bit direct/binary/two-prime margins at pinned x=1/2 (p<=4,8,17), direct filters, and n=2,4 determinants',
        check_b1_b2_thresholds_and_determinants(quick),
    )
    chk.check(
        'Clauses (b3)-(b5): 126 oriented pairs, 512-word 9-pair gcd (511->1, 1->5), 3/5/9-pair traces, and 8-triple 4-hop filter',
        check_b3_b4_b5_pairs_gcd_and_filters(quick),
    )
    chk.check(
        'Clause (b7) & controls: sqrt/log plateaus (1320/3393 bits) and all six native cycle controls (-5, -17, 23/5, 187/5, 3811/29, L13737)',
        check_b7_plateaus_and_hostile_controls(),
    )

    elapsed = time.time() - t0
    print(f'L13754 elapsed: {elapsed:.2f}s')
    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
