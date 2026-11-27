"""Exact refutation test of the root two-time loss inequality B2.

Large denominators are handled by a proved one-unit interval, never by
overflow or floating evaluation. This uses the positive LOSS series only.
"""

from fractions import Fraction as F
import numpy as np
from .projected import states

SCALE = 2**16
TERMS = 16
CUTOFF = 10**9


def loss(n, chunk=16):
    qmax = 3 ** (n + 1)
    if not SCALE * 2 * qmax < CUTOFF * (3 * CUTOFF + 1):
        raise ValueError(
            "Failed exact obligation: SCALE * 2 * qmax < CUTOFF * (3 * CUTOFF + 1)"
        )
    if not SCALE * 2 * qmax + CUTOFF * (3 * CUTOFF + 1) < 2**63:
        raise ValueError(
            "Failed exact obligation: SCALE * 2 * qmax + CUTOFF * (3 * CUTOFF + 1) < 2 ** 63"
        )
    if not (2 * TERMS + 2) * qmax < 2**63:
        raise ValueError("Failed exact obligation: (2 * TERMS + 2) * qmax < 2 ** 63")
    if not 2**chunk * TERMS * (SCALE * 3 * 2**n + 1) < 2**63:
        raise ValueError(
            "Failed exact obligation: 2 ** chunk * TERMS * (SCALE * 3 * 2 ** n + 1) < 2 ** 63"
        )
    total_lo = total_hi = count = 0
    for r0, q0, o0 in states(n - chunk):
        r = np.array([r0], dtype=np.int64)
        q = np.array([q0], dtype=np.int64)
        for _ in range(chunk):
            er = (r + q * (r % 2)) // 2
            oq = 3 * q
            v = 3 * r + 1
            rr = (v + oq * (v % 2)) // 2
            r = np.concatenate((er, rr))
            q = np.concatenate((q, oq))
        y = np.where(r % 2 == 1, r, r + q)
        lo = np.zeros(len(r), dtype=np.int64)
        hi = np.zeros(len(r), dtype=np.int64)
        for j in range(TERMS):
            z = y + 2 * q * j
            small = z <= CUTOFF
            zs = z[small]
            num = SCALE * 2 * q[small]
            den = zs * (3 * zs + 1)
            lo[small] += num // den
            hi[small] += (num + den - 1) // den
            hi[~small] += 1
        total_lo += int(lo.sum(dtype=np.int64))
        total_hi += int(hi.sum(dtype=np.int64))
        count += len(r)
    if not count == 2**n:
        raise ValueError("Failed exact obligation: count == 2 ** n")
    tail = F(2, 3) ** n / F(18 * (TERMS - 1))
    return (F(total_lo, SCALE * count), F(total_hi, SCALE * count) + tail)
