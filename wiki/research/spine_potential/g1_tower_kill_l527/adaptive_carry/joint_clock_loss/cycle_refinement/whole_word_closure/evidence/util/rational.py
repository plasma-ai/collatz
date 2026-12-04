"""Exact rational-bank constructions; floating fields are descriptive only."""
from fractions import Fraction
from math import gcd
from .common import require

def close(q, sign, ds, ks, cs):
    a, b, s = (1, 1, 0)
    for d, k, c in zip(ds, ks, cs, strict=True):
        s = q ** d * s + b * c
        a *= q ** d
        b <<= k
    require(sign * (b - a) > 0, 'exact arithmetic obligation')
    m = Fraction(sign * s, b - a)
    banks = [m]
    for d, k, c in zip(ds, ks, cs, strict=True):
        m = (q ** d * m + sign * c) / 2 ** k
        banks.append(m)
    require(banks[-1] == banks[0], 'exact arithmetic obligation')
    require(all((m > 0 for m in banks)), 'exact arithmetic obligation')
    require(all((gcd(m.numerator * m.denominator, 2 * q) == 1 for m in banks)), 'exact arithmetic obligation')
    return banks[:-1]

def ceil_log2_power(q, exponent):
    return (q ** exponent).bit_length()

def balanced(q, sign, d, t):
    ns = [0] + [ceil_log2_power(q, d * s) - (sign == -1) for s in range(1, t + 1)]
    ks = [ns[i + 1] - ns[i] for i in range(t)]
    banks = close(q, sign, [d] * t, ks, [1] * t)
    require(t >= 2 ** (max(ks) + 2), 'exact arithmetic obligation')
    require(min(banks) > 1, 'exact arithmetic obligation')
    return dict(q=q, sign=sign, d=d, t=t, N=sum(ks), K_range=[min(ks), max(ks)], mean=0.99 * sum(ks) / t, minbank=float(min(banks)), maxbank=float(max(banks)), denominator_bits=banks[0].denominator.bit_length(), noninteger=any((m.denominator != 1 for m in banks)))
