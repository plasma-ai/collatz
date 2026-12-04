"""Certified continuous two-block volume at h>=71 by binomial count bounds.

Keeps full-carry clock uncertainty via epsilon=2^-44 interval brackets.
Four positive rational coefficients multiply 1,sqrt2,sqrt3,sqrt6. It does
not compute the native count or assume native/random independence.
"""
from util.require import require
from fractions import Fraction as F
from math import comb, isqrt
from pathlib import Path
from time import monotonic
import json
OUT = Path(__file__).resolve().parents[1] / 'output'
OUT.mkdir(exist_ok=True)
ASSETS = Path(__file__).resolve().parents[1] / 'assets'
BITS = 112
E = 1 << 44

def floor_log2_ratio(n, d):
    k = n.bit_length() - d.bit_length()
    if k >= 0:
        if n < d << k:
            k -= 1
    elif n << -k < d:
        k -= 1
    return k

def dyadic(n, k):
    return F(n, 1 << k) if k >= 0 else F(n << -k)

def bounds(coeffs):
    lo = hi = 0
    for d, c in zip((1, 2, 3, 6), coeffs):
        r = isqrt(d << 2 * BITS)
        u = r if r * r == d << 2 * BITS else r + 1
        a = c * r
        b = c * u
        lo += a.numerator // a.denominator
        hi += -(-b.numerator // b.denominator)
    return (lo, hi)

def construct(h, homogeneous_clock=False):
    require(h >= 1 if homogeneous_clock else h >= 71, 'reference_volume.py:39 h >= 1 if homogeneous_clock else h >= 71')
    ps = [3 ** k for k in range(4 * h + 10)]
    ch = [comb(h, t - 1) for t in range(1, h + 2)]
    cH = {H: [comb(H, u - 1) for u in range(1, H + 2)] for H in range(h, 2 * h + 4)}
    lower = [F(0) for _ in range(4)]
    upper = [F(0) for _ in range(4)]
    groups = 0
    first_groups = 0
    start = monotonic()
    geom = {}

    def e_sum(E0, Emax, parity):
        low = E0 + (parity - E0) % 2
        if low > Emax:
            return F(0)
        key = (low, Emax, parity)
        if key not in geom:
            n = (Emax - low) // 2 + 1
            geom[key] = F(8 * ((1 << 3 * n) - 1), 7 * (1 << 3 * n + (3 * low + parity) // 2))
        return geom[key]
    for t in range(1, h + 2):
        p = ps[t]
        Amax = floor_log2_ratio(p * (E + 1), E)
        for A in range(h + 1, Amax + 1):
            first_groups += 1
            Hlo = max(h, h + p.bit_length() - 1 - A)
            Hhi = h + 1 + floor_log2_ratio(p * (E + 1), (1 << A) * E)
            for H in range(Hlo, Hhi + 1):
                scale = F(1 << H - h + A, p)
                lo_len = max(F(0), min(F(2), 2 * scale * F(E, E + 1)) - max(F(1), scale)) if p >= 1 << A else F(0)
                hi_len = max(F(0), min(F(2), 2 * scale) - max(F(1), scale * F(E, E + 1)))
                if homogeneous_clock:
                    lo_len = hi_len = max(F(0), min(F(2), 2 * scale) - max(F(1), scale))
                if hi_len == 0:
                    continue
                for u in range(1, H + 2):
                    K = t + u
                    low_Emax = ps[K].bit_length() - 1
                    high_Emax = floor_log2_ratio(ps[K] * (E + 1) ** 2, E ** 2)
                    if homogeneous_clock:
                        low_Emax = high_Emax
                    if high_Emax < A + H + 1:
                        continue
                    groups += 1
                    c = ch[t - 1] * cH[H][u - 1] * ps[K // 2]
                    for parity in (0, 1):
                        index = parity + 2 * (K % 2)
                        if lo_len:
                            lower[index] += lo_len * c * e_sum(A + H + 1, low_Emax, parity)
                        upper[index] += hi_len * c * e_sum(A + H + 1, high_Emax, parity)
    llo, lhi = bounds(lower)
    ulo, uhi = bounds(upper)
    require(0 < llo <= lhi <= uhi and llo <= ulo <= uhi, 'reference_volume.py:83 0 < llo <= lhi <= uhi and llo <= ulo <= uhi')
    result = {'h': h, 'homogeneous_clock': homogeneous_clock, 'sqrt_coefficients_lower': [[str(c.numerator), str(c.denominator)] for c in lower], 'sqrt_coefficients_upper': [[str(c.numerator), str(c.denominator)] for c in upper], 'lower_scaled': str(llo), 'upper_scaled': str(uhi), 'scale_bits': BITS, 'normalized_lower_approx': llo / (1 << BITS), 'normalized_upper_approx': uhi / (1 << BITS), 'relative_bracket_width_approx': (uhi - llo) / llo, 'first_count_groups': first_groups, 'two_count_groups': groups, 'seconds': monotonic() - start, 'scope': 'Exact homogeneous-clock reference with relaxed power guards.' if homogeneous_clock else 'Bounds on the full-carry continuous volume V2/W0, not on native Q2/W0.'}
    return result
if __name__ == '__main__':
    rows = []
    for h in (71, 75, 90, 102, 128):
        r = construct(h)
        rows.append(r)
        print({k: v for k, v in r.items() if not k.startswith('sqrt_')}, flush=True)
        (OUT / 'reference_volume.json').write_text(json.dumps(rows, indent=2) + '\n')
