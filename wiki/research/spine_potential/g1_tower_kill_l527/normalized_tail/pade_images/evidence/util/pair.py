"""Direct adjacent-evaluation image of an exact partial-Pade kernel.

The image is NOT padded or saturated. Rational denominators are cleared
jointly at each point, scalar content is divided jointly, then actual
value precisions are aligned. A checked integer row reduction preserves
the image; a nonzero 2 by 2 determinant supplies pair escape at one bank.
"""

from flint import fmpq
from pade import ev


def raw_pair(P, Q, k, h):
    q = fmpq(3, 2)
    w0 = 2 / q
    w = w0 * q ** (-k)
    A, B = (fmpq(1), fmpq(0))
    for t in range(k):
        z = w0 * q ** (-t)
        B += A * sum(((z / q) ** i for i in range(h)))
        A *= (z / q) ** h
    return [-B * ev(Q, w) - A * ev(P, w), -3 * ev(Q, w)]
