"""Actual complete trajectories and global pd certification through the 1-cycle."""

from guards import require
from math import inf
from bursts import v


def orbit_bursts_to_one(n0, q=3, sign=1, cap=100000):
    """3x+1 bursts of positive odd n0 until n=1 reached (z=2), inclusive of the burst at z=2."""
    z = n0 + 1
    B = []
    while len(B) < cap:
        k = v(2, z)
        vv = z >> k
        nk = 3**k * vv - 1
        e = v(2, nk)
        zn = 3**k * vv + 2**e - 1 >> e
        B.append((z, k, vv, e))
        if z == 2:
            break
        z = zn
    require(B[-1][0] == 2, 'trajectory cap exhausted before the 1-cycle')
    return B


def pd_anchor_flags(B, V):
    d = []
    for z, k, vv, e in B:
        d += list(range(k, 0, -1)) + [0] * e
    for _ in range(4):
        d += [1, 0]
    psi = [3 * d[t] - 2 * t for t in range(len(d))]
    suf = [None] * len(d)
    m = -inf
    for t in range(len(d) - 1, -1, -1):
        m = max(m, psi[t])
        suf[t] = m
    flags = []
    tau = 0
    for z, k, vv, e in B:
        flags.append(psi[tau] >= suf[tau] and k <= V)
        tau += k + e
    return flags
