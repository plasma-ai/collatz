"""Exact finite word-landing, correction-product and nesting controls."""

from __future__ import annotations

import math
from fractions import Fraction as F

from .pair_resolvent import step


def require(value, why):
    if not value:
        raise ValueError(why)


def word(y, q, c, k):
    n, mult, carry, mask, lows, high = y, 1, 0, 0, y, y
    for i in range(k):
        if n % 2:
            mask |= 1 << i
            mult *= q
            carry = q * carry + c * 2**i
        n = step(n, q, c)
        lows = min(lows, n)
        high = max(high, n)
    modulus = 2**k
    residue = -carry * pow(mult, -1, modulus) % modulus
    require(modulus * n == mult * y + carry, 'exact affine parity identity')
    require(residue == y % modulus, 'exact window landing residue')
    return n, lows, high, mask, carry


def compute():
    windows = []
    for q, c in [(3, 1), (3, -1), (5, 1)]:
        masks = {word(y, q, c, 12)[3] for y in range(4096)}
        require(len(masks) == 4096, 'finite parity-word bijection')
        for x in [256, 512, 1024, 2048]:
            for k in [20, 24, 28]:
                alive = high = last = 0
                for y in range(x, 2 * x):
                    z, low, peak, _, _ = word(y, q, c, k)
                    if low >= x:
                        alive += 1
                        high += peak >= x * x
                        last += z >= x * x
                windows.append(
                    dict(
                        q=q,
                        c=c,
                        x=x,
                        k=k,
                        dipfree=alive,
                        peak_ge_x2=high,
                        endpoint_ge_x2=last,
                    )
                )
    products = []
    # Existing finite all-odd prefix family, with every starting value <4096.
    for k in [8, 9, 10, 11, 12]:
        y = 2**k - 1
        z, low, peak, mask, _ = word(y, 3, 1, k)
        require(mask == 2**k - 1 and z == 3**k - 1, 'exact all-odd climb family')
        product = F(2**k * z, 3**k * y)
        require(product > 1, 'positive correction product')
        products.append(
            dict(
                y=y,
                k=k,
                z=z,
                odd=k,
                correction=product,
                log_correction=math.log(float(product)),
                log_bound=k / (3 * y),
            )
        )
    crossings = []
    for y in [27, 31, 255, 511, 1023, 2047]:
        x = y
        n = y
        o = k = 0
        seen = set()
        while n < y * y and n >= y and n not in seen:
            seen.add(n)
            o += n % 2
            n = step(n, 3, 1)
            k += 1
        if n >= y * y:
            product = F(2**k * n, 3**o * y)
            crossings.append(
                dict(
                    y=y,
                    z=n,
                    k=k,
                    odd=o,
                    correction=product,
                    threshold_ratio=F(n, y * y),
                    threshold_log=math.log(n / (y * y)),
                )
            )
    require([step(n, 3, 1) for n in [1, 2]] == [2, 1], 'bounded no-dip 3x+1 cycle')
    require(
        [step(n, 3, -1) for n in [5, 7, 10]] == [7, 10, 5], 'bounded no-dip minus cycle'
    )
    # Exact integer version of the nested-mass countermodel: at A=2^(32j),
    # S_A={1,...,2^(21j)} has the floor exponent, nesting and total mass <=A.
    nested = []
    for j in range(1, 5):
        A = 2 ** (32 * j)
        mass = 2 ** (21 * j)
        require(mass**32 == A**21 and mass <= A, 'nested floor countermodel')
        nested.append(dict(A=A, mass=mass))
    result = dict(
        windows=windows, products=products, crossings=crossings, nested=nested
    )
    return result
