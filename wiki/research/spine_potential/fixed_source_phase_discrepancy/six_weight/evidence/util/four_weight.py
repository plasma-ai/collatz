"""Exact first tests of joint window cones and endpoint smoothing.

All verdicts use integer arithmetic.
The full profiles through BASE and truncated profiles above it are complete
on every requested window, not a bounded-source census. No asymptotic claim.
"""
from __future__ import annotations

from fractions import Fraction
import numpy as np

BASE = 13
DEPTH = 22
CHUNK = 200_000


def step(h, z, modulus, length):
    hn = np.zeros(length, dtype=np.int16)
    zn = np.zeros(length, dtype=np.int64)
    for lo in range(0, length, CHUNK):
        xx = np.arange(lo, min(length, lo + CHUNK), dtype=np.int64)
        ep = 2 * xx
        if modulus:
            ep %= modulus
        hh = h[ep].copy()
        zz = z[ep].copy()
        ok = xx % 3 == 2
        op = (2 * xx[ok] - 1) // 3
        if modulus:
            op %= modulus
        hh[ok] = np.maximum(hh[ok], h[op] + 1)
        zz[ok] += 4 * z[op]
        hn[lo:lo + len(xx)] = hh
        zn[lo:lo + len(xx)] = zz
    return hn, zn


def totals(hh, zz, radius):
    xx = np.arange(1, radius + 1, dtype=np.int64)
    hs = hh[1:radius + 1]
    zs = zz[1:radius + 1]
    v = vx = 0
    for height in range(int(hs.max()) + 1 if len(hs) else 0):
        mask = hs == height
        v += int(mask.sum()) * 4**height
        vx += int(xx[mask].sum()) * 4**height
    z = zx = 0
    # 16-bit limbs keep every NumPy accumulator inside signed 64 bits.
    for shift in range(0, 64, 16):
        limb = (zs >> shift) & 65535
        z += int(limb.sum()) << shift
        zx += int((limb * xx).sum()) << shift
    return v, vx, z, zx


def windows(n):
    for height in range(n + 1):
        p = 3**height
        if p > 2**n:
            j = p.bit_length() - n
            numerator = j * p
            yield height, j, numerator, (numerator - 1) // 2**n


def run():
    full = [(np.zeros(1, dtype=np.int16), np.ones(1, dtype=np.int64))]
    for n in range(1, BASE + 1):
        full.append(step(*full[-1], 3**(n - 1), 3**n))
    rows = []
    for n in range(1, DEPTH + 1):
        ws = list(windows(n))
        width = max(row[3] for row in ws) + 1
        if n <= BASE:
            hh, zz = full[n]
        else:
            hh, zz = full[BASE]
            modulus = 3**BASE
            for k in range(BASE + 1, n + 1):
                hh, zz = step(hh, zz, modulus, width * 2**(n - k))
                modulus = 0
        for height, j, numerator, radius in ws:
            v, vx, z, zx = totals(hh, zz, radius)
            den = numerator * 4**height
            hv = numerator * v - 2**n * vx
            hz = numerator * z - 2**n * zx
            rows.append(dict(n=n, h=height, j=j, R=radius,
                             V=v, Z=z, Kmax=hv, Ksum=hz, denominator=den,
                             max_pass=2*hv < den, sum_pass=2*hz < den))
    # The full literal depth-eight profile, except one deliberately relaxed
    # residue class: this is a cone countermodel, not an ordinary-source path.
    fake = full[8][0].copy()
    original = int(fake[7])
    fake[7] = 6
    prior = []
    for height,j,numerator,radius in windows(8):
        v,_,_,_ = totals(fake, full[8][1], radius)
        prior.append(dict(h=height,V=v,bound=4**height,passes=v < 4**height))
    successor,_ = step(fake,full[8][1],3**8,3**9)
    child = []
    for height,j,numerator,radius in windows(9):
        v,_,_,_ = totals(successor,np.zeros(len(successor),dtype=np.int64),radius)
        child.append(dict(h=height,V=v,bound=4**height,passes=v < 4**height))
    cone = dict(n=8,x=7,actual_h=original,modified_h=6,
                suffixes=[dict(k=k,actual_suffix=int(full[k][0][7 % 3**k]),
                               permitted=8-k+int(full[k][0][7 % 3**k])) for k in (1,2,3)],
                prior=prior,child=child)
    if not all(r['passes'] for r in prior):
        raise AssertionError('The proposed fake does not satisfy all parent windows')
    if all(r['passes'] for r in child):
        raise AssertionError('The proposed fake does not refute joint propagation')
    if not all(r['max_pass'] for r in rows):
        raise ValueError('max-weight window failure')
    return dict(rows=rows,cone=cone)
