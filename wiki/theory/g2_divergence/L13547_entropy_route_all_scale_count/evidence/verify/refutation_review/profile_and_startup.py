"""Reviewer's own recomputation of the entropy profile (Sections 5, 6) and the
startup propagation sum (37) of Section 8, with exact rational arithmetic.

Written from the page formulas only (harmonic inequality (13)/(18), numerator
bounds (15), (19), (20)), not from the author's code.  Differences of route:
  * seed values J_1..J_9 come from the reviewer's exact computation
    (exact_digit_information.py) and J_10..J_17 from the reviewer's pull-back
    enclosure (digit_information_enclosure.py), which confirm the page's p_h;
  * two variants: KERNEL uses p_h for all h <= 17 (as confirmed above);
    MONOTONE uses only J_h <= J_9 for 10 <= h <= 17, to measure how much the
    conclusion depends on those eight enclosures;
  * each row bound B is an exact integer ratio and p = floor(S/B) exactly;
  * E(m) is summed with every bin rounded up at 2^-320 (author: 2^-256),
    square roots are bounded above with isqrt at 2^-100 (author: 2^-80);
  * an optional finer grid x_(i+1) = ceil(grid * x_i) regenerates the profile
    at different points.
Usage: python profile_and_startup.py KERNEL|MONOTONE [grid_num grid_den]
"""

import sys
import time
from bisect import bisect_right
from fractions import Fraction as F
from math import isqrt

VARIANT = sys.argv[1] if len(sys.argv) > 1 else 'KERNEL'
GRID = F(int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else F(101, 100)
HORIZON = 1 << 30
A96 = 6 * (1 << 96)

# Reviewer's exact enclosures give these p with J_h < 2/p (h = 3..9).
SEED = {1: 3, 2: 7, 3: 9, 4: 12, 5: 16, 6: 20, 7: 24, 8: 29, 9: 34}
TABLE = {10: 40, 11: 46, 12: 53, 13: 61, 14: 69, 15: 79, 16: 89, 17: 100}
if VARIANT == 'KERNEL':
    SEED.update(TABLE)
elif VARIANT != 'MONOTONE':
    raise SystemExit('variant must be KERNEL or MONOTONE')


def ceil_log2(h):
    return (h - 1).bit_length()


POW3 = [3 ** s for s in range(9)]
MIN_R = [(POW3[s] - 1).bit_length() for s in range(9)]     # least r with 2^r >= 3^s
assert all(2 ** MIN_R[s] >= POW3[s] > 2 ** (MIN_R[s] - 1) or s == 0 for s in range(9))


def row_bounds(h, r, c):
    """Numerator bounds B = num/den of the harmonic inequality available at (h, r)."""
    out = []
    m = h - r
    # (budget_num, budget_den, z) for the Section 5 row and the Section 6 rows s = 0..8
    rows = [(7 * c + 128, 18, 400 * r - 317 * h)]
    for s in range(9):
        if r < MIN_R[s]:
            continue
        rows.append(((350 * c + 4739) * 19 * POW3[s] + 12000, 900 * 19 * POW3[s],
                     400 * r - 317 * (h + s)))
    for bn, bd, z in rows:
        if z <= 0:
            continue
        b = min(128, z * z // (112000 * r))
        tn, td = 317 * z + 80000 * r, 317 * z          # 1 + 80000 r/(317 z)
        if tn >= m * td:
            tn, td = m, 1
        # B = bn/bd + tn/(td 2^b)
        out.append((bn * td * (1 << b) + bd * tn, bd * td * (1 << b)))
    return out


START = time.process_time()
xs, ps, prefix = [1, 2], [SEED[1], SEED[2]], [0, SEED[1]]
h = 3
rows = 0
worst, worst_at = F(0), None
while h < HORIZON:
    c = ceil_log2(h)
    best = max(ps[-1], SEED.get(h, 0))
    for a in range(793, 901):
        r = a * h // 1000
        if not 0 < r < h:
            continue
        assert 10 * r <= 9 * h
        m = h - r
        i = bisect_right(xs, m) - 1
        S = prefix[i] + (m - xs[i] + 1) * ps[i]          # = 2 sum_{s<=m} 1/U_s
        for bnum, bden in row_bounds(h, r, c):
            rows += 1
            p = S * bden // bnum
            if p > best:
                best = p
    prefix.append(prefix[-1] + (h - xs[-1]) * ps[-1])
    xs.append(h)
    ps.append(best)
    nxt = min(HORIZON, -(-(GRID.numerator * h) // GRID.denominator))
    if nxt <= h:
        nxt = h + 1
    ratio = F(2 * nxt ** 7, best * A96)
    if ratio > worst:
        worst, worst_at = ratio, (h, nxt)
    h = nxt
print(f'[profile built in {time.process_time() - START:.1f}s cpu]')
print(f'variant {VARIANT}, grid {GRID}: {len(xs)} grid points, {rows} rows, '
      f'max 2x_(i+1)^7/(p_i 6 2^96) = {float(worst):.6f} at bin {worst_at} (<1 needed for (21))')
# The induction past 2^30 is coefficient-independent: J_h <= c A96 h^-7 with
# c = max(1, worst) for every h, hence a tail 2^96 c (H-1)^-6.
COEF = max(F(1), worst)

# E(m) = sum_{s>=m+1} J_s <= bins + 2^96 c (H-1)^-6, every term rounded UP at 2^-320.
ES = 1 << 320


def up(fr):
    return -(-fr.numerator * ES // fr.denominator)


ends = xs[1:] + [HORIZON]
bin_tail = [0] * (len(xs) + 1)
bin_tail[-1] = up(COEF * F(1 << 96, (HORIZON - 1) ** 6))
for i in range(len(xs) - 1, -1, -1):
    bin_tail[i] = bin_tail[i + 1] + -(-2 * (ends[i] - xs[i]) * ES // ps[i])


def E(m):
    if m + 1 >= HORIZON:
        return F(up(COEF * F(1 << 96, m ** 6)), ES)
    i = bisect_right(xs, m + 1) - 1
    return F(bin_tail[i + 1] + -(-2 * (ends[i] - (m + 1)) * ES // ps[i]), ES)


def sqrt_up(x, bits=100):
    n = x.numerator << (2 * bits)
    d = x.denominator
    v = -(-n // d)
    s = isqrt(v)
    if s * s < v:
        s += 1
    return F(s, 1 << bits)


def width(z):
    n = 16 * z * ceil_log2(z)
    s = isqrt(n)
    return s + (s * s < n)


def eps(z):
    # (30): 2 * 2^-floor(40 ceil(log2 z)/21)
    return F(2, 1 << (40 * ceil_log2(z) // 21))


d = 385000
p = 33 * d // 4
delta, S_j, V_j = d, p, width(p)
mix = rej = F(0)
least_gap = None
for j in range(320):
    nd = delta + -(-delta // 10)
    gap = F(83, 200) * S_j - V_j - F(317, 200) * (delta + nd)
    assert gap > 8
    least_gap = gap if least_gap is None else min(least_gap, gap)
    Hj = F(97, 128) * (2 * V_j + 1)
    mix += sqrt_up(Hj * E(delta))
    rej += sqrt_up(Hj * eps(delta))
    S_j += delta
    V_j += width(delta)
    delta = nd
late = sqrt_up(COEF) * F(5, 1 << 106) + F(20, 1 << 33)
total = mix + rej + late
print(f'mixing {float(mix):.15f}  rejection {float(rej):.15f}  total {float(total):.15f}')
print(f'least packing margin (33) for j<320: {least_gap} = {float(least_gap)}')
print('total < 13/10 ?', total < F(13, 10))
seed_root_lower = F(4, 3)
print('4/3 - total =', float(seed_root_lower - total), '; > 31/1000 ?', seed_root_lower - total > F(31, 1000))
