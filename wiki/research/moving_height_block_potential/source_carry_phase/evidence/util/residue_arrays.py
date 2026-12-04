"""Bounded integer arrays for complete finite residue checks.

The height seed uses floating log2 only as an estimate and is verified
by exact inequalities. Valuations and all guards use integer arithmetic.
Overflow bounds are checked before each multiplication. These helpers
are only used on the explicitly bounded finite populations, not at arbitrary
heights. No floating Fourier value is an exact certificate.
"""
import numpy as np
from require import require


def ctz(n):
    require(bool(np.all(n > 0)), 'valuation inputs positive')
    z = n.copy()
    count = np.zeros_like(z)
    for shift in (32, 16, 8, 4, 2, 1):
        mask = (z & ((1 << shift) - 1)) == 0
        z = np.where(mask, z >> shift, z)
        count += mask * shift
    require(bool(np.all((n >> count) & 1)), 'exact odd valuation quotient')
    return count


def block(y, sign):
    require(bool(np.all((y > 0) & ((y & 1) == 1))), 'positive odd block input')
    require(int(y.max()) < (1 << 60), 'bounded height input')
    clock = np.floor(np.log2(y.astype(np.float64))).astype(np.int64)
    clock = np.where((np.int64(1) << (clock + 1)) <= y, clock + 1, clock)
    clock = np.where((np.int64(1) << clock) > y, clock - 1, clock)
    require(bool(np.all((np.int64(1) << clock) <= y)), 'height lower guard')
    require(bool(np.all(y < (np.int64(1) << (clock + 1)))), 'height upper guard')
    n = y.copy()
    A = np.zeros_like(y)
    t = np.zeros_like(y)
    active = (A <= clock) & (n > 1)
    while active.any():
        require(int(n[active].max()) <= ((1 << 63) - 2) // 3, 'no signed integer overflow')
        m = 3 * n[active] + sign
        v = ctz(m)
        n[active] = m >> v
        A[active] += v
        t[active] += 1
        active = (A <= clock) & (n > 1)
    return t, A, n, clock


def tail(z, sign):
    require(bool(np.all(z > 0)), 'positive tail inputs')
    require(int(z.max()) <= ((1 << 63) - 2) // 3, 'no tail overflow')
    e = z & 1
    m = np.where(e == 1, 3 * z + sign, z)
    v = ctz(m)
    return e, v, m >> v
