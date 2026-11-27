"""Exact inverse affine words until the dyadic shadow becomes an integer."""

from collections import Counter
from fractions import Fraction as F
from .stages import check


def frontier(t, carry):
    # beta=b/2**remaining; inverse letters are read from target backwards.
    rows = [(carry, 0, '')]
    for remaining in range(t, 0, -1):
        following = []
        unit = 2**(remaining-1)
        for b, q, path in rows:
            following.append((b, q, path+'E'))
            if (b-unit) % 3 == 0:
                following.append(((b-unit)//3, q+1, path+'O'))
        rows = following
    return sorted(rows)


def run():
    rows = []
    for length in range(3, 13):
        t, q = 3*length+2, 2*length+1
        carry = 5*3**q-7*2**(t-1)
        leaves = frontier(t, carry)
        negative = [(b, k, path, str(F(3**q, 3**k))) for b, k, path in leaves if b < 0]
        rows.append({'packet_length': length, 'clock': t, 'leaves': len(leaves),
                     'minimum_integer_shadow': min(b for b, _, _ in leaves),
                     'negative_leaves': negative,
                     'zero_leaves': [(k, path) for b, k, path in leaves if b == 0]})
    return rows
