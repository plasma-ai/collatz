"""Exact truncated 2-adic ramp sum, by backward Horner division.

Division by an odd d modulo 2^p is exact integer division after adding the
unique k*2^p that makes the numerator divisible by d. This avoids hundreds
of independent large-modulus inverse powers in the original diagnostic.
"""

from checks import require
from functools import lru_cache


def odd_divide(t, d, precision):
    mod = 1 << precision
    t %= mod
    k = -t * pow(pow(2, precision, d), -1, d) % d
    require((t + k * mod) % d == 0, 'residue:14: (t + k * mod) % d == 0')
    return (t + k * mod) // d


@lru_cache(maxsize=64)
def residue(a, d, eta, h, precision):
    valuations = [0]
    exponents = []
    j = 1
    while True:
        e = d + (j + h - 1) // h
        v = valuations[-1] + 1 + e
        if v >= precision:
            break
        valuations.append(v)
        exponents.append(e)
        j += 1
    tail = 1
    for j in range(len(exponents) - 1, -1, -1):
        e = exponents[j]
        p = precision - valuations[j]
        tail = (1 + odd_divide(tail << 1 + e, a**e, p)) % (1 << p)
    return -eta * odd_divide(tail, a**d, precision) % (1 << precision)
