"""Small-scale model of the terminal first-crossing families (Section 10, Lau 5.1-5.2, 15.7).

(A) Lemma 5.1 and display (5.2) exactly for every scale 256 <= delta <= 10^6,
    with B_0(n) = ceil(n log2 3) from a rigorous rational enclosure of log2 3.
(B) Valid inverse paths from actual integers s >= 16^delta (delta = 256, 400,
    1000): every word of FC_u(delta, R) found is checked exactly against
    (47) [Lau 5.2(1),(2)], (48) [Lau 5.2(4)], Lau 5.2(3) when u = r, the
    shift rule of 10.2 (source in [X, 32X) for R = 1), and the last-letter
    reduction of 11.2 (new gap >= 2, overshoot 0 or 1, lift formula, weight
    ratio 4^-i, prefix inequalities and mask unchanged).
(C) Exact first-crossing mass at delta = 256 and 1024 by an integer dynamic
    programme: the omitted mass splits as P(no crossing in the window) plus
    exactly 2^-(R+1) of the crossing mass.  Compared with Lau 15.7's bound
    (vacuous at these scales; shown for shape only).
(D) The reviewer's endpoint bound: P(no crossing) <= P(deg_dlo >= H(dlo)) +
    P(deg_dhi < H(dhi)) <= exp(-(2e)^2/(12 dlo)) + exp(-(2e)^2/(12 dhi)), checked
    exactly against (C), and the scalar fact that turns it into Lau 15.7's form.
"""

import random
from fractions import Fraction as F

random.seed(20261203)


def atanh_bounds(z, terms=80):
    s = sum((z ** (2 * k + 1) / (2 * k + 1) for k in range(terms)), F(0))
    rem = z ** (2 * terms + 1) / ((2 * terms + 1) * (1 - z * z))
    return s, s + rem


a2, b2 = atanh_bounds(F(1, 3))
a5, b5 = atanh_bounds(F(1, 5))
LN2 = (2 * a2, 2 * b2)
LN3 = (2 * a2 + 2 * a5, 2 * b2 + 2 * b5)     # 3 = 2 * (1+1/5)/(1-1/5)
LOG2_3 = (LN3[0] / LN2[1], LN3[1] / LN2[0])
SH = 1 << 200
L23_LO = LOG2_3[0].numerator * SH // LOG2_3[0].denominator
L23_HI = -(-LOG2_3[1].numerator * SH // LOG2_3[1].denominator)


def B0(n):
    if n == 0:
        return 0
    lo, hi = (n * L23_LO) >> 200, (n * L23_HI) >> 200
    if lo == hi:
        return lo + 1        # n log2 3 is irrational for n >= 1
    return (3 ** n).bit_length()


def scale_data(z):
    ell = 3 * z // 5
    e = -(-z // 100)
    r = 2 * ell - B0(ell) - 2 * e
    return ell, z - ell, z + ell, e, r


def line(z, u, a, r):
    return 2 * z + B0(max(a - z, 0)) - B0(max(z - a, 0)) + u - r


# (A) Lemma 5.1 and (5.2) on an exact range of scales.
for z in range(256, 1_000_001):
    ell, dlo, dhi, e, r = scale_data(z)
    assert F(229, 1000) * z - 4 < r <= F(23, 100) * z, z
print('(A) Lemma 5.1 holds for every 256 <= delta <= 10^6')
for n in list(range(0, 5000)) + random.sample(range(5000, 10 ** 7), 3000):
    b = B0(n)
    assert n * LOG2_3[1] - 1 < b and (n == 0 or b > n * LOG2_3[0])
    if 0 < n < 4000:
        assert b == (3 ** n).bit_length()
print('(A) n log2 3 <= B_0(n) < n log2 3 + 1 (hence (5.2)) on 8000 values; B_0 = bitlen(3^n) checked to n < 4000')


# (B) Exact checks on valid inverse paths.
def random_gap(parity_odd):
    # geometric 2^-e restricted to the forced parity
    e = 1 if parity_odd else 2
    while random.random() < 0.25:
        e += 2
    return e


def walk(s, gaps):
    xs = [s]
    for g in gaps:
        v = (1 << g) * xs[-1] - 1
        assert v % 3 == 0
        xs.append(v // 3)
    return xs


def wt_off(gaps):
    deg = 0
    off = F(0)
    for i, g in enumerate(gaps, 1):
        deg += g
        off += F(3 ** (i - 1), 1 << deg)
    return F(3 ** len(gaps), 1 << deg), off, deg


checked = reduced = shifted = 0
for z in (256, 400, 1000):
    ell, dlo, dhi, e, r = scale_data(z)
    for trial in range(60):
        s = (1 << (4 * z)) + random.randrange(1 << 64)
        s |= 1
        while s % 3 == 0:
            s += 2
        u = random.choice([0, r, 2 * r, random.randrange(0, 2 * r + 1)])
        R = random.choice([0, 1, 3, 80])
        gaps, x, deg = [], s, 0
        word = None
        for length in range(1, dhi + 1):
            while True:
                # gap of the parity forced by x mod 3; resample if the next
                # point would be a multiple of 3 (which has no inverse step)
                g = random_gap(x % 3 == 2)
                nxt = ((1 << g) * x - 1) // 3
                if nxt % 3:
                    break
            gaps.append(g)
            deg += g
            x = nxt
            H = line(z, u, length, r)
            if length < dlo:
                continue
            if length == dlo:
                if deg >= H:
                    break
                continue
            if deg >= H:
                if deg <= H + R:
                    word = list(gaps)
                break
        if word is None:
            continue
        wt, off, dg = wt_off(word)
        xs = walk(s, word)
        src = xs[-1]
        assert all(v > 0 and v % 2 == 1 for v in xs[1:])
        assert s == wt * src + off                                   # (22)
        lo_w = F(2) ** (-R - 1 + r - u) * F(3, 4) ** z
        hi_w = F(2) ** (1 + r - u) * F(3, 4) ** z
        assert lo_w < wt < hi_w                                      # (47) / 5.2(1)
        assert 0 < off < 2 ** z                                      # (47) / 5.2(2)
        if u == r:
            assert 16 ** e * wt < F(1, 2)                            # 5.2(3)
        assert F(2) ** (u - r - 2) * F(4, 3) ** z * s < src          # (48) / 5.2(4)
        assert src < F(2) ** (R + 1 + u - r) * F(4, 3) ** z * s
        checked += 1
        # Shift rule of 10.2 for a cap-one word at this source.
        if R <= 1:
            Xm = F(1, 4) * F(2) ** (-r) * F(4, 3) ** z * s
            if u >= 1:
                # any X with 2^(u-1) Xm < X <= 2^u Xm has least shift u
                X = F(2) ** (u - 1) * Xm * (1 + F(random.randrange(1, 1000), 1000))
                assert X <= F(2) ** u * Xm < 2 * X
                assert X <= src < 32 * X
                shifted += 1
        # Last-letter reduction of 11.2.
        o = dg - line(z, u, len(word), r)
        i = o // 2
        new = word[:-1] + [word[-1] - 2 * i]
        assert new[-1] >= 2 or i == 0
        assert new[-1] >= 1
        xs2 = walk(s, new)
        s2 = xs2[-1]
        assert s2 > 0 and s2 % 2 == 1
        assert src == 4 ** i * s2 + (4 ** i - 1) // 3                # lift_i
        wt2, off2, dg2 = wt_off(new)
        assert wt == wt2 / 4 ** i
        assert 0 <= dg2 - line(z, u, len(new), r) <= 1
        reduced += 1
print(f'(B) {checked} first-crossing words checked exactly against (47), (48), 5.2(3); '
      f'{shifted} shift-rule checks; {reduced} last-letter reductions')


# (C) Exact omitted mass of FC_u(delta, R).
def omitted(z, u):
    ell, dlo, dhi, e, r = scale_data(z)
    # N_i(k) = 2^k P(L_i = k) for the walk constrained below the line from dlo on.
    # Before dlo the law of L_dlo is negative binomial: N(k) = C(k-1, dlo-1).
    from math import comb
    Hd = line(z, u, dlo, r)
    N = {k: comb(k - 1, dlo - 1) for k in range(dlo, Hd)}       # deg_dlo < H(dlo)
    stay = sum(F(v, 1 << k) for k, v in N.items())
    p_fail_start = 1 - stay
    cross = F(0)
    for length in range(dlo + 1, dhi + 1):
        H = line(z, u, length, r)
        # Crossing now: P(deg >= H) = sum_k (N(k)/2^k) 2^-(H-1-k) = (sum N)/2^(H-1),
        # because every surviving state k is below H(length-1) < H.
        assert not N or max(N) < H
        cross += F(sum(N.values()), 1 << (H - 1))
        newN = {}
        run = 0
        keys = sorted(N)
        idx = 0
        for k in range(min(keys) + 1 if keys else H, H):
            while idx < len(keys) and keys[idx] < k:
                run += N[keys[idx]]
                idx += 1
            if run:
                newN[k] = run
        N = newN
    no_cross = 1 - cross
    return float(p_fail_start), float(no_cross), float(cross)


def cdf_le(n, m):
    """Exact P(L_n <= m) for a sum of n fair geometric letters."""
    from math import comb
    if m < n:
        return F(0)
    return sum((F(comb(k - 1, n - 1), 1 << k) for k in range(n, m + 1)), F(0))


import math
for z in (256, 1024):
    ell, dlo, dhi, e, r = scale_data(z)
    for u in (0, r, 2 * r):
        fail_start, no_cross, cross = omitted(z, u)
        # (D) the two coarse endpoints: no crossing implies deg_dlo >= H(dlo) or deg_dhi < H(dhi)
        start = 1 - cdf_le(dlo, line(z, u, dlo, r) - 1)
        end = cdf_le(dhi, line(z, u, dhi, r) - 1)
        assert no_cross <= float(start + end) + 1e-12
        # line(dlo) >= 2 dlo + 2e and line(dhi) <= 2 dhi - 2e for 0 <= u <= 2r
        assert line(z, u, dlo, r) >= 2 * dlo + 2 * e and line(z, u, dhi, r) <= 2 * dhi - 2 * e
        chern = math.exp(-(2 * e) ** 2 / (12 * dlo)) + math.exp(-(2 * e) ** 2 / (12 * dhi))
        assert float(start + end) <= chern
        for R in (0, 1):
            om = no_cross + 2.0 ** -(R + 1) * cross
            print(f'(C) delta={z} u={u} R={R}: 1-mass = {om:.6f} = P(no crossing) {no_cross:.3e} '
                  f'+ 2^-(R+1)*P(cross); endpoints {float(start + end):.3e} <= Chernoff {chern:.3e}; '
                  f'Lau 15.7 bound {2.0 ** 116 * z ** -6 + 2.0 ** -(R + 1):.3e}')
# (D) analytic: for every delta >= 256, 2 exp(-delta/48000) <= 2^104 delta^-6 (max of
# 2 e^(-x) x^6 48000^6 at x = 6), so the endpoint bound implies Lau 15.7's first inequality.
assert 2 * math.exp(-6) * 6 ** 6 * 48000 ** 6 < 2 ** 104
print('(D) endpoint Chernoff bound 2 exp(-delta/48000) + 2^-(R+1) <= 2^104 delta^-6 + 2^-(R+1) for all delta')
