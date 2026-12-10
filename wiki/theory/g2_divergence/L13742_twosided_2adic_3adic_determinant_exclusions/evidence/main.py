#!/usr/bin/env python3
"""Exact integer, Fraction, and 256-bit flint.arb verification for L13742.

Verifies:
  1. Stage laws for W_e = 10(110)^e 1^e 0 (e = 4..35), exact inverse term
     (16/3)(8/9)^e, present domination, and 256-bit arb constant enclosures.
  2. Clause (a): regular three-cut exclusion on T_* (n = 2, 3, 4, 6, 8;
     quick: 2, 3, 4), ternary valuations, proper subsums, multi-carry
     divisibility, perturbation valuations, and all five native cycle controls.
  3. Clause (b): all 9 exact 2-adic/3-adic stride-determinant valuation pairs
     for (p, n) in {2, 3, 4} x {4, 6, 8} (quick: n in {4, 6}), uniform cone
     sign 18 n K_n < P_D, and a period-2 full-support positive linear form.
  4. Clause (c): two-cut doubling (depths 16..512) and iterated squaring gains,
     computable Sturmian nested cells through J = 64 (quick: J = 32), and
     exhaustive closed-cone lattice checks for 2 <= M < 48 with boundary check.
"""

from __future__ import annotations

import math
import sys
import time
from fractions import Fraction
from itertools import combinations

from flint import arb, ctx

from tools import Checker, evidence_parser

ctx.prec = 256

B_RAT = Fraction(27, 16)
R_RAT = Fraction(16, 27)
H_RAT = Fraction(8, 3)
C_RAT = Fraction(3, 2)

PROFILES: dict[int, tuple[int, ...]] = {
    2: (0, 1),
    3: (0, 1, 0),
    4: (0, 1, 1, 0),
}


def val(x: int | Fraction, p: int) -> int:
    """Return exact p-adic valuation of a nonzero int or Fraction."""
    if isinstance(x, Fraction):
        return val(x.numerator, p) - val(x.denominator, p)
    if x == 0:
        raise ValueError('valuation of zero')
    x = abs(x)
    if p == 2:
        return (x & -x).bit_length() - 1
    k = 0
    while x % p == 0:
        k += 1
        x //= p
    return k


def floor_log2_frac(x: Fraction) -> int:
    """Return exact floor(log_2(x)) for a positive Fraction."""
    if x <= 0:
        raise ValueError('nonpositive fraction')
    a, z = x.numerator, x.denominator
    k = a.bit_length() - z.bit_length()
    return k - int((a << max(0, -k)) < (z << max(0, k)))


def stage_word(e: int) -> str:
    """Return W_e = 10(110)^e 1^e 0."""
    return '10' + '110' * e + '1' * e + '0'


def append_word(row: tuple[int, int, int], w: str) -> tuple[int, int, int]:
    """Compose an affine numerator row (a, z, t) along parity bits w."""
    a, z, t = row
    for bit in w:
        if bit == '1':
            a, z = 3 * a, 3 * z + (1 << t)
        t += 1
    return a, z, t


def build_stages(depths: list[int]) -> list[tuple[int, int, int]]:
    """Build stage-start affine rows from bit-level composition."""
    seq = [(1, 0, 0)]
    for e in depths:
        seq.append(append_word(seq[-1], stage_word(e)))
    return seq


def row_affine(row: tuple[int, int, int]) -> tuple[Fraction, Fraction]:
    """Convert integer row (a, z, t) to rational (a/2^t, z/2^t)."""
    a, z, t = row
    return Fraction(a, 1 << t), Fraction(z, 1 << t)


def cylinder_residue(row: tuple[int, int, int], carry: int = 1) -> int:
    """Least nonnegative numerator u mod 2^t compatible with row and carry."""
    a, z, t = row
    return (-carry * z * pow(a, -1, 1 << t)) % (1 << t)


def driven_state(row: tuple[int, int, int], u: int, carry: int) -> int | None:
    """Evaluate driven integer numerator (a*u + z*carry)/2^t, or None if nonintegral."""
    a, z, t = row
    y, rem = divmod(a * u + z * carry, 1 << t)
    return y if rem == 0 else None


def shortcut_step(x: int, carry: int = 1) -> int:
    """One shortcut step on numerator x with carry q."""
    return (3 * x + carry) >> 1 if (x & 1) else x >> 1


def replay_stages(depths: list[int], u: int, carry: int) -> list[int] | None:
    """Replay bit-by-bit along stage words; return stage starts or None on mismatch."""
    vals = [u]
    cur = u
    for e in depths:
        for bit in stage_word(e):
            if (cur & 1) != int(bit):
                return None
            cur = shortcut_step(cur, carry)
        vals.append(cur)
    return vals


def poly_from_factors(
    factors: list[tuple[int, int] | tuple[Fraction, Fraction]],
) -> list:
    """Expand product of linear shift factors (a E + z)."""
    f: list = [1]
    for a, z in factors:
        f = [a * x + z * y for x, y in zip([0, *f], [*f, 0])]
    return f


def dot(a: list, b: list) -> int | Fraction:
    """Exact inner product."""
    return sum(x * y for x, y in zip(a, b))


def bareiss_det(matrix: list[list[int]]) -> int | None:
    """Exact fraction-free Bareiss integer determinant; None on division error."""
    n = len(matrix)
    a = [list(row) for row in matrix]
    divisor = 1
    sign = 1
    for k in range(n - 1):
        pivot = next((i for i in range(k, n) if a[i][k] != 0), None)
        if pivot is None:
            return 0
        if pivot != k:
            a[k], a[pivot] = a[pivot], a[k]
            sign = -sign
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                q, rem = divmod(a[k][k] * a[i][j] - a[i][k] * a[k][j], divisor)
                if rem != 0:
                    return None
                a[i][j] = q
        divisor = a[k][k]
    return a[-1][-1] * sign


def min_assignment(matrix: list[list[int]]) -> int:
    """Exact minimum-weight assignment for small n via bitmask DP."""
    dp = {0: 0}
    for row in matrix:
        nxt: dict[int, int] = {}
        for mask, acc in dp.items():
            for j, x in enumerate(row):
                if mask & (1 << j):
                    continue
                key = mask | (1 << j)
                cand = acc + x
                if key not in nxt or cand < nxt[key]:
                    nxt[key] = cand
        dp = nxt
    return next(iter(dp.values()))


def egcd(a: int, b: int) -> tuple[int, int, int]:
    """Extended gcd returning (g, s, t) with g >= 0 and s*a + t*b = g."""
    r, s, t, u = 1, 0, 0, 1
    while b:
        q = a // b
        a, b, r, s, t, u = b, a % b, s, r - q * s, u, t - q * u
    sign = 1 if a >= 0 else -1
    return abs(a), sign * r, sign * t


def hnf_2d(rows: list[tuple[int, int]]) -> list[tuple[int, int]]:
    """Two-dimensional HNF [(g, v), (0, h)] in (s, x) coordinates."""
    g = 0
    v = 0
    for s, x in rows:
        g, i, j = egcd(g, s)
        v = i * v + j * x
    h = math.gcd(*(x - (s // g) * v for s, x in rows))
    return [(g, v % h), (0, h)]


def floor_sum(n: int, m: int, a: int, b0: int) -> int:
    """Exact sum_{i=0}^{n-1} floor((a*i + b0)/m) via lattice reciprocity."""
    total = 0
    while True:
        qa, a = divmod(a, m)
        qb, b0 = divmod(b0, m)
        total += qa * n * (n - 1) // 2 + qb * n
        n, b0 = divmod(a * n + b0, m)
        if n == 0:
            return total
        m, a = a, m


def exact_cone_min(rows: list[tuple[int, int]]) -> tuple[int, int] | None:
    """Exact minimal positive-cone row (s, x) in (a + z, a) coordinates."""
    (g, v), (_, h) = hnf_2d(rows)

    def count(k_lim: int) -> int:
        return k_lim + floor_sum(k_lim, h, v, v) + floor_sum(k_lim, h, g - v, g - v)

    lo = 0
    hi = h // math.gcd(h, v)
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if count(mid) > 0:
            hi = mid
        else:
            lo = mid
    x = (hi * v) % h
    if not (x <= hi * g and count(hi - 1) == 0 and count(hi) >= 1):
        return None
    return g * hi, x


def gauss_reduce(
    u: tuple[int, int], v: tuple[int, int]
) -> tuple[tuple[int, int], tuple[int, int]]:
    """Exact 2D Gauss lattice reduction."""
    while True:
        if u[0] * u[0] + u[1] * u[1] > v[0] * v[0] + v[1] * v[1]:
            u, v = v, u
        du = u[0] * u[0] + u[1] * u[1]
        uv = u[0] * v[0] + u[1] * v[1]
        if 2 * abs(uv) <= du:
            return u, v
        q = round(Fraction(uv, du))
        v = (v[0] - q * u[0], v[1] - q * u[1])


def check_stage_laws_and_constants() -> bool:
    """Check bit-level stage laws (e = 4..35), pd cone, and 256-bit arb constants."""
    for e in range(4, 36):
        a, i_toll, ell = append_word((1, 0, 0), stage_word(e))
        slope, intercept = row_affine((a, i_toll, ell))
        if slope != B_RAT**e / H_RAT:
            return False
        if intercept + 7 - 7 * slope != Fraction(13, 2) - 2 * C_RAT**e:
            return False
        if a != 3 ** (3 * e + 1):
            return False
        if i_toll != 7 * a - (1 << (3 * e + 4)) * (3**e) - (1 << (4 * e + 2)):
            return False
        if math.gcd(i_toll, 6) != 1 or slope <= 3 or not (1 < Fraction(i_toll, a) < 7):
            return False
        # Exact one-step inverse coefficient (16/3)(8/9)^e.
        if (2 * C_RAT**e) / slope != Fraction(16, 3) * Fraction(8, 9) ** e:
            return False
        if ell != 4 * e + 3:
            return False

    # Verify depth-one present domination along a multi-stage regular prefix.
    depths = list(range(4, 14))
    rows = build_stages(depths)
    u0 = cylinder_residue(rows[-1], 1)
    bits_str = ''.join(stage_word(e) for e in depths)
    cur = u0
    scores: list[int] = []
    for t, bch in enumerate(bits_str):
        if (cur & 1) != int(bch):
            return False
        scores.append(3 * val(cur + 1, 2) - 2 * t)
        cur = shortcut_step(cur, 1)
    for row in rows[:-1]:
        st = row[2]
        if scores[st] != 3 - 2 * st:
            return False
        if any(sc > scores[st] for sc in scores[st:]):
            return False

    # 256-bit arb enclosures of all printed constants.
    ln2 = arb(2).log()
    sigma = arb(3).log() / ln2
    beta = arb(3) * sigma
    alpha = beta - arb(4)

    reg_exp = arb(14) - (arb(27) / arb(2)) * alpha
    if not (arb('3.809018720793') < reg_exp < arb('3.809018720794')):
        return False

    def kappa(p_val: int) -> arb:
        p_a = arb(p_val)
        return (
            arb(1)
            + beta / arb(4)
            + p_a / arb(3)
            + arb(1) / arb(2)
            + beta * (arb(2) * p_a + arb(1)) / arb(24)
            - (alpha / arb(2))
            * (arb(1) + (p_a + arb(1)) + (p_a + arb(1)) ** 2 / arb(3))
        )

    if not (arb('1.703883847586') < kappa(2) < arb('1.703883847587')):
        return False
    if not (arb('1.175311969160') < kappa(3) < arb('1.175311969161')):
        return False
    if not (arb('0.395110923347') < kappa(4) < arb('0.395110923348')):
        return False

    # Period-5 cubic margin at x = 1/2.
    x_half = arb(1) / arb(2)
    f5_half = (
        (arb(1) + beta / arb(4)) * x_half
        + arb(5) / arb(3)
        + arb(1) / arb(2)
        + beta * arb(11) / arb(24)
        - (alpha / arb(2)) * (x_half**2 + arb(6) * x_half + arb(12))
    )
    if not (arb('-0.3156661611') < f5_half < arb('-0.3156661610')):
        return False

    # Doubling margin 3 + (log_2 3)/2 - 2 alpha > 0.
    dbl_margin = arb(3) + sigma / arb(2) - arb(2) * alpha
    return bool(arb('2.282706246033') < dbl_margin < arb('2.282706246034'))


def check_clause_a_regular(quick: bool) -> bool:
    """Verify Clause (a): three-cut triples, subsums, perturbations, and 5 cycle controls."""
    expected_table = {
        2: (370, 42, 10),
        3: (784, 77, 31),
        4: (1342, 121, 59),
        6: (2890, 230, 140),
        8: (5014, 370, 251),
    }
    ns = [2, 3, 4] if quick else [2, 3, 4, 6, 8]
    coeff_n2: list[int] | None = None
    mod_n2 = 0

    for n in ns:
        d_idx = 3 * n
        l_idx = 5 * n + 2
        es = list(range(4, l_idx + n))
        rows = build_stages(es)
        local = build_stages(list(range(d_idx, l_idx)))
        rel = [row_affine(row) for row in local]
        factors = [(1, -1), (2, -3)] + [
            pair
            for j in range(1, n + 1)
            for pair in ((27**j, -(16**j)), (3 ** (3 * j - 1), -(2 ** (4 * j - 1))))
        ]
        f_poly = poly_from_factors(factors)
        stride = local[-1][2]
        p_frac, r_frac = (dot(f_poly, list(col)) * (1 << stride) for col in zip(*rel))
        if p_frac.denominator != 1 or r_frac.denominator != 1:
            return False
        p_int, r_int = int(p_frac), int(r_frac)
        a_d, i_d, l_d = append_word((1, 0, 0), stage_word(d_idx))
        a_d1, i_d1, l_d1 = append_word((1, 0, 0), stage_word(d_idx + 1))
        v_vec = [i_d * p_int - a_d * r_int, (1 << l_d) * r_int, 0]
        k_vec = [a_d * i_d1, -(1 << l_d) * i_d1 - a_d1 * i_d, (1 << l_d1) * i_d]
        cuts = rows[d_idx - 4 : d_idx - 1]
        u_raw = [z for _, z, _ in cuts]
        b_prec = 3 * d_idx - 2
        a_prec = 4 * n * d_idx + 6 * n * n + 4 * n
        mod_3b = 3**b_prec
        ku = dot(k_vec, u_raw)
        if ku % 3 == 0:
            return False
        lam = (-dot(v_vec, u_raw) * pow(ku, -1, mod_3b)) % mod_3b
        w_vec = [x + lam * y for x, y in zip(v_vec, k_vec)]
        if [val(x, 3) for x in w_vec] != [1, 2 + val(4 * d_idx + 5, 3), 1]:
            return False
        coeff = [x // 3 for x in w_vec]
        full_rows = rows[d_idx - 4 : l_idx - 3]
        price_long = [
            dot(f_poly, list(col)) for col in zip(*(row_affine(r) for r in full_rows))
        ]
        price_3 = [dot(coeff, list(col)) for col in zip(*(row_affine(r) for r in cuts))]
        scale = Fraction((1 << stride) * i_d, 3)
        if price_3 != [x * scale for x in price_long] or min(price_3) <= 0:
            return False
        mod_m = (1 << (a_prec + stride)) * (3 ** (b_prec - 1))

        # Check raw and normalized 3-adic congruences and all proper nonempty subsums.
        mod_3bm1 = 3 ** (b_prec - 1)
        for terms in (u_raw, [row_affine(r)[1] for r in cuts]):
            entries = [x * y for x, y in zip(coeff, terms)]
            for sz in range(1, 4):
                for subset in combinations(entries, sz):
                    s_val = sum(subset)
                    num = s_val.numerator if isinstance(s_val, Fraction) else s_val
                    if (num % mod_3bm1 == 0) != (sz == 3):
                        return False

        # Check divisibility across odd, multiple-of-3, negative, even, and zero carries.
        for q_carry in (1, 5, 29, 3, -1, 2, 0):
            base_u = cylinder_residue(rows[-1], q_carry)
            for u_src in (base_u, base_u + (1 << rows[-1][2])):
                if q_carry % 2 == 0:
                    xs = [driven_state(r, u_src, q_carry) for r in rows]
                    if any(v is None for v in xs):
                        return False
                    xx = [int(v) for v in xs if v is not None]
                else:
                    xx_opt = replay_stages(es, u_src, q_carry)
                    if xx_opt is None:
                        return False
                    xx = xx_opt
                if dot(coeff, xx[d_idx - 4 : d_idx - 1]) % mod_m != 0:
                    return False

        # Check exact perturbation valuations (alternating and one-defect).
        for mode in ('alternating', 'one_defect'):
            dd = [j + (j % 2 if mode == 'alternating' else int(j == d_idx)) for j in es]
            rr = build_stages(dd)
            yy = replay_stages(dd, cylinder_residue(rr[-1], 1), 1)
            if yy is None:
                return False
            want_v2 = (
                3 * d_idx + 6 * n + 4
                if mode == 'alternating'
                else 3 * d_idx + 4 + 4 * n * n + 3 * n
            )
            if val(dot(f_poly, yy[d_idx - 4 : l_idx - 3]), 2) != want_v2:
                return False

        long_floor = floor_log2_frac(
            Fraction((1 << a_prec) * (3**b_prec), sum(price_long))
        )
        cut3_floor = floor_log2_frac(Fraction(mod_m, sum(price_3)))
        if (rows[-1][2], long_floor, cut3_floor) != expected_table[n]:
            return False

        if n == 2:
            coeff_n2 = coeff
            mod_n2 = mod_m

    # Native cycle controls: verify periods, long stencil values, and transplanted failure.
    if coeff_n2 is None:
        return False
    f_n2 = poly_from_factors(
        [(1, -1), (2, -3), (27, -16), (9, -8), (729, -256), (243, -128)]
    )
    controls = [
        (5, -1, 3, -2671329850),
        (17, -1, 11, 24715603188),
        (23, 5, 5, 9768316220),
        (187, 5, 27, 104698364724),
        (3811, 29, 65, 0),
    ]
    for u_c, q_c, period, long_val in controls:
        cyc = [u_c]
        while True:
            nxt = shortcut_step(cyc[-1], q_c)
            if nxt == u_c:
                break
            if nxt in cyc:
                return False
            cyc.append(nxt)
        if len(cyc) != period:
            return False
        depths = [val(x + q_c, 2) if x + q_c != 0 else 0 for x in cyc]
        cuts = [
            i
            for i in range(8 * period)
            if all(
                3 * depths[(i + j) % period] - 2 * j <= 3 * depths[i % period]
                for j in range(period)
            )
        ]
        xs = [cyc[i % period] for i in cuts if depths[i % period] > 0]
        if dot(f_n2, xs[:7]) != long_val or dot(coeff_n2, xs[:3]) % mod_n2 == 0:
            return False
    return True


def check_clause_b_determinants_and_linear_form(quick: bool) -> bool:
    """Verify all 9 stride-determinant valuation pairs (p=2,3,4; n=4,6,8) and linear form."""
    # Exact expected (bits, v2_bound, v2_exact, v3_bound, v3_exact, det_bit_length).
    expected_9 = {
        (2, 4): (816, 284, 319, 76, 103, 3437),
        (2, 6): (1723, 774, 774, 278, 284, 10932),
        (2, 8): (2958, 1636, 1644, 676, 682, 25035),
        (3, 4): (1073, 304, 304, 80, 80, 4531),
        (3, 6): (2350, 846, 846, 300, 313, 14908),
        (3, 8): (4115, 1808, 1808, 749, 752, 34858),
        (4, 4): (1386, 336, 336, 84, 88, 5861),
        (4, 6): (3117, 932, 932, 332, 336, 19815),
        (4, 8): (5520, 2004, 2004, 832, 838, 46833),
    }
    ns = [4, 6] if quick else [4, 6, 8]
    for p in (2, 3, 4):
        eps = PROFILES[p]
        for n in ns:
            d_idx = n + 4
            m0 = (n + 1) // 2 + 1
            end = d_idx + (p + 1) * (n - 1) + m0
            es = [t + eps[t % p] for t in range(4, end)]
            rows = build_stages(es)
            u0 = cylinder_residue(rows[-1], 1)
            states = replay_stages(es, u0, 1)
            if states is None:
                return False

            mat = [
                [states[d_idx + p * i + j - 4] + 7 for j in range(n)] for i in range(n)
            ]
            actual_det = bareiss_det(mat)
            if actual_det is None or actual_det <= 0:
                return False

            # Uniform positive-cone sign condition 18 n K_n < P_D in exact Fractions.
            nodes = [B_RAT ** (p * j) for j in range(n)]
            k_n = sum(
                math.prod((1 + y) / abs(y - x) for y in nodes if y != x) for x in nodes
            )
            if not (18 * n * k_n < row_affine(rows[d_idx - 4])[0]):
                return False

            div_res: list[tuple[int, int]] = []
            for prime in (2, 3):
                if prime == 2:
                    modes = [
                        x
                        for k in range(1, m0 + 1)
                        for x in (C_RAT * R_RAT**k, R_RAT**k)
                    ]
                else:
                    modes = [x for k in range(m0) for x in (B_RAT**k, C_RAT * B_RAT**k)]
                approx: list[list[int]] = []
                for i in range(n):
                    coeff = poly_from_factors(
                        [(Fraction(1), -(x**p)) for x in modes[:i]]
                    )
                    removed = p * sum(val(x, prime) for x in modes[:i])
                    row_bounds: list[int] = []
                    for j in range(n):
                        t = d_idx + j
                        cands: list[int] = []
                        for idx in range(i, len(modes)):
                            if prime == 2:
                                k = idx // 2 + 1
                                base = 3 * k + 4 * sum(
                                    t + z + eps[(t + z) % p] for z in range(k)
                                )
                                cands.append(
                                    base
                                    + (
                                        1 - (t + k - 1 + eps[(t + k - 1) % p])
                                        if idx % 2 == 0
                                        else -1
                                    )
                                    + removed
                                )
                            else:
                                k = idx // 2
                                base = k + 3 * sum(
                                    t - z + eps[(t - z) % p] for z in range(1, k + 1)
                                )
                                cands.append(
                                    base
                                    + (
                                        (t - k - 1 + eps[(t - k - 1) % p])
                                        if idx % 2 == 1
                                        else 0
                                    )
                                    + removed
                                )
                        for s_shift, co in enumerate(coeff):
                            t0 = t + p * s_shift
                            if prime == 2:
                                base = 3 * m0 + 4 * sum(
                                    t0 + z + eps[(t0 + z) % p] for z in range(m0)
                                )
                            else:
                                base = m0 + 3 * sum(
                                    t0 - z + eps[(t0 - z) % p] for z in range(1, m0 + 1)
                                )
                            cands.append(base + val(co, prime))
                        bnd = min(cands)
                        tr = dot(
                            coeff,
                            [
                                states[d_idx + p * s_shift + j - 4] + 7
                                for s_shift in range(i + 1)
                            ],
                        )
                        if tr != 0 and val(tr, prime) < bnd:
                            return False
                        row_bounds.append(bnd)
                    approx.append(row_bounds)
                lower = min_assignment(approx)
                exact_v = val(actual_det, prime)
                if lower > exact_v:
                    return False
                div_res.append((lower, exact_v))

            want_bits, w_v2b, w_v2e, w_v3b, w_v3e, w_detbits = expected_9[(p, n)]
            if (
                rows[-1][2] != want_bits
                or div_res[0] != (w_v2b, w_v2e)
                or div_res[1] != (w_v3b, w_v3e)
                or actual_det.bit_length() != w_detbits
            ):
                return False

    # Period-5 diagnostic at n = 4 with profile (1, 0, 0, 0, 0): positive det, exact valuations.
    eps5 = (1, 0, 0, 0, 0)
    n5, d5, m5 = 4, 8, 3
    es5 = [t + eps5[t % 5] for t in range(4, d5 + 6 * (n5 - 1) + m5)]
    rows5 = build_stages(es5)
    st5 = replay_stages(es5, cylinder_residue(rows5[-1], 1), 1)
    if st5 is None:
        return False
    det5 = bareiss_det(
        [[st5[d5 + 5 * i + j - 4] + 7 for j in range(n5)] for i in range(n5)]
    )
    if det5 is None or det5 <= 0:
        return False

    # Construct and verify a period-2, 4-cut full-support positive linear form (eq. 10)
    # with local multipliers coprime to 6 on a 313-bit prefix (L = 240, B = 51).
    p2_depths = [t + (t % 2) for t in range(4, 30)]
    d_cut = 7  # 4 consecutive cuts: stages 4, 5, 6, 7 (3 transitions: 4, 5, 6)
    past_rows = build_stages(p2_depths[: d_cut - 4])
    s_d = past_rows[-1][2]  # 73 bits
    b_past = sum(3 * e + 1 for e in p2_depths[: d_cut - 4])  # 51
    l_fut = 240
    full_w = ''.join(stage_word(e) for e in p2_depths)[: s_d + l_fut]
    fut_w = full_w[s_d:]
    _, past_c, _ = past_rows[-1]
    fut_a, fut_c, _ = append_word((1, 0, 0), fut_w)
    r3 = (past_c * pow(1 << s_d, -1, 3**b_past)) % (3**b_past)
    r2 = (-fut_c * pow(fut_a, -1, 1 << l_fut)) % (1 << l_fut)
    mod_m = (1 << l_fut) * (3**b_past)
    # CRT for rho == r2 mod 2^L, rho == r3 mod 3^B.
    inv_2l = pow(1 << l_fut, -1, 3**b_past)
    rho = (r2 + (1 << l_fut) * (((r3 - r2) * inv_2l) % (3**b_past))) % mod_m
    if math.gcd(rho, 6) != 1:
        return False
    # Gauss-reduce Lambda = {(a, b0) : a*rho + b0 == 0 mod M}.
    u1, u2 = gauss_reduce((1, -rho % mod_m), (0, mod_m))
    # Coset rounding in (1, -rho) + 6 * <u1, u2>.
    r_target = 1 + 3 * (abs(u1[0]) + abs(u1[1]) + abs(u2[0]) + abs(u2[1]))
    dx = r_target - 1
    dy = r_target - (-rho % mod_m)
    det_uv = u1[0] * u2[1] - u1[1] * u2[0]
    c1 = round(Fraction(dx * u2[1] - dy * u2[0], 6 * det_uv))
    c2 = round(Fraction(u1[0] * dy - u1[1] * dx, 6 * det_uv))
    a_loc = 1 + 6 * (c1 * u1[0] + c2 * u2[0])
    b0_loc = (-rho % mod_m) + 6 * (c1 * u1[1] + c2 * u2[1])
    if not (
        a_loc > 0
        and b0_loc > 0
        and math.gcd(a_loc, 6) == 1
        and math.gcd(b0_loc, 6) == 1
    ):
        return False
    if (a_loc * rho + b0_loc) % mod_m != 0:
        return False
    # Build equation (10) on the 4 cuts (stages 4, 5, 6, 7).
    trans = [append_word((1, 0, 0), stage_word(e)) for e in p2_depths[:3]]
    i_lcm = math.lcm(*(t_row[1] for t_row in trans))
    weights = [1, 1, 1]
    while math.gcd(sum(weights), 6) != 1:
        weights[0] += 1
    s_wt = sum(weights)
    coeffs = [0, 0, 0, i_lcm * s_wt * a_loc]
    for idx, (ai, ii, li) in enumerate(trans):
        mult = b0_loc * (i_lcm * weights[idx] // ii)
        coeffs[idx] -= mult * ai
        coeffs[idx + 1] += mult * (1 << li)
    if any(c == 0 for c in coeffs) or not (coeffs[0] < 0 and coeffs[-1] > 0):
        return False
    orig_row = [
        dot(coeffs, list(col)) for col in zip(*(row_affine(r) for r in past_rows))
    ]
    if min(orig_row) <= 0:
        return False
    full_row = append_word((1, 0, 0), full_w)
    for q_carry in (1, 5, 2):
        u_src = cylinder_residue(full_row, q_carry)
        xs = [driven_state(r, u_src, q_carry) for r in past_rows]
        if any(v is None for v in xs):
            return False
        xx = [int(v) for v in xs if v is not None]
        z_val = dot(coeffs, xx)
        if (
            z_val != i_lcm * s_wt * (a_loc * xx[-1] + b0_loc * q_carry)
            or z_val % mod_m != 0
        ):
            return False
    return floor_log2_frac(Fraction(mod_m, sum(orig_row))) > 0


def floor_phase(t: int, phi: Fraction) -> int:
    """Exact floor(t * (sqrt(5) - 1)/2 + phi) via integer square root."""
    a, m = phi.numerator, phi.denominator
    return (math.isqrt(5 * (t * m) ** 2) - t * m + 2 * a) // (2 * m)


def check_clause_c_twocut_sturmian_and_cone(quick: bool) -> bool:
    """Verify Clause (c): doubling/iterated-squaring two-cut, Sturmian cells, and cone."""
    # (c1) Doubling e_i = 2^i starting at 4 (depths 16..512).
    fast_dbl = [1 << j for j in range(2, 11)]  # 4, 8, 16, ..., 1024
    want_dbl = [45, 83, 157, 305, 598, 1184]
    for idx, want_gain in enumerate(want_dbl, start=2):
        rows = build_stages(fast_dbl[: idx + 2])
        g_price = sum(row_affine(rows[idx + 1])) - sum(row_affine(rows[idx]))
        if g_price <= 0:
            return False
        mod_m = (1 << (3 * fast_dbl[idx] + 4)) * (3 ** fast_dbl[idx - 1])
        u0 = cylinder_residue(rows[-1], 1)
        x_next = driven_state(rows[idx + 1], u0, 1)
        x_cur = driven_state(rows[idx], u0, 1)
        if x_next is None or x_cur is None:
            return False
        if (x_next - x_cur) % mod_m != 0:
            return False
        if floor_log2_frac(Fraction(mod_m, g_price)) != want_gain:
            return False

    # (c1) Iterated squaring e_i = 2^(2^i) at i = 1, 2, 3 (depths 4, 16, 256).
    sq_depths = [4, 16, 256, 65536]
    # Check stages 4, 16, 256 via local two-cut difference (avoiding 65536-bit full word).
    rows_sq = build_stages(sq_depths[:3])
    g_sq = sum(row_affine(rows_sq[2])) - sum(row_affine(rows_sq[1]))
    mod_sq = (1 << (3 * 16 + 4)) * (3**4)
    u_sq = cylinder_residue(rows_sq[-1], 1)
    x2 = driven_state(rows_sq[2], u_sq, 1)
    x1 = driven_state(rows_sq[1], u_sq, 1)
    if x2 is None or x1 is None or (x2 - x1) % mod_sq != 0:
        return False
    if floor_log2_frac(Fraction(mod_sq, g_sq)) <= 0:
        return False

    # (c2) Explicit computable Sturmian phase nested cells at J = 8, 16, 32 (and 64 in full).
    j_list = [8, 16, 32] if quick else [8, 16, 32, 64]
    parent = (Fraction(1, 4), Fraction(3, 4))
    for j_val in j_list:
        d_cut = 4 + next(j for j in range(10) if (j + 1) ** 3 > j_val.bit_length() - 1)
        h_lim = math.isqrt(math.isqrt(j_val))
        found = False
        i_start = int(parent[0] * (j_val**3)) + 1
        i_end = int(parent[1] * (j_val**3))
        for i in range(i_start, i_end):
            left = Fraction(i, j_val**3)
            right = Fraction(i + 1, j_val**3)
            if right >= parent[1]:
                break
            fl = [floor_phase(t, left) for t in range(4, d_cut + j_val + 1)]
            if any(u != floor_phase(t, right) for t, u in enumerate(fl, start=4)):
                continue
            rr = build_stages(
                [t + fl[t - 3] - fl[t - 4] for t in range(d_cut, d_cut + j_val)]
            )[-1]
            res = cylinder_residue(rr, 1)
            mod_2l = 1 << rr[2]
            if any(
                (v != 0 or q != 0) and (v - res * q) % mod_2l == 0
                for v in range(-h_lim, h_lim + 1)
                for q in range(-h_lim, h_lim + 1)
            ):
                continue
            parent = (left, right)
            found = True
            break
        if not found:
            return False
    if not quick and parent != (Fraction(66121, 262144), Fraction(33061, 131072)):
        return False

    # (c3) Exhaustive closed-cone optimum over all 2 <= M < 48 and 0 <= R < M.
    for mod_m in range(2, 48):
        for res_r in range(mod_m):
            brute = min(
                a + ((-a * res_r) % mod_m)
                for a in range(mod_m + 1)
                if a + ((-a * res_r) % mod_m) > 0
            )
            brute = min(brute, mod_m)
            got = exact_cone_min([(1 - res_r, 1), (mod_m, 0)])
            if got is None or got[0] != brute:
                return False

    # (c3) Boundary witness: T = N = A = 1, B = 0, word '1', r_N = 1.
    # Row (3, 1) obeys a*r_N + z = 4 == 0 mod 4 but fails 2^N a = 6 == 2 mod 4.
    if not ((3 * 1 + 1) % 4 == 0 and (2 * 3) % 4 != 0):
        return False
    # Actual next values from u = 1 and u = 3 are 2 (even) and 5 (odd).
    return shortcut_step(1, 1) == 2 and shortcut_step(3, 1) == 5


def main(argv: list[str] | None = None) -> int:
    """Run the L13742 verification suite and return process exit code."""
    parser = evidence_parser(
        'Check L13742: two-sided 2-adic/3-adic regular, stride-determinant, '
        'two-cut, Sturmian, and exact closed-cone exclusions.'
    )
    args = parser.parse_args(argv)
    quick = bool(args.quick)

    chk = Checker()
    t0 = time.time()
    print(f'L13742 checks [{"quick" if quick else "full"}, arb prec={ctx.prec}]')

    chk.check(
        'Preliminaries: bit-level stage laws (e = 4..35), inverse term (16/3)(8/9)^e, pd cone, and 256-bit arb constants',
        check_stage_laws_and_constants(),
    )
    chk.check(
        'Clause (a): regular three-cut triples, proper 3-adic subsums, multi-carry divisibility, perturbations, and 5 cycle controls',
        check_clause_a_regular(quick),
    )
    chk.check(
        'Clause (b): stride-determinant 2-adic/3-adic valuation pairs (p = 2, 3, 4), uniform sign check, and period-2 full-support form',
        check_clause_b_determinants_and_linear_form(quick),
    )
    chk.check(
        'Clause (c): two-cut doubling/iterated-squaring gains, computable Sturmian cells, and exhaustive closed-cone checks (M < 48)',
        check_clause_c_twocut_sturmian_and_cone(quick),
    )

    elapsed = time.time() - t0
    print(f'L13742 elapsed: {elapsed:.2f}s')
    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
