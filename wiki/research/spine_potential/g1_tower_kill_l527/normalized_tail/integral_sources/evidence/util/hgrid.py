"""General-h mixed grid: exact primitive margins V-H on ramp d_j=d+ceil(j/h).

Entries y_{a*i + c*j}, rows i<n, columns j<n (default a=1, c=h).
Reports V=v2(P(rho)), H=bitlen(||P||_1), v3(content), degree.
"""

from checks import require
import sys, json
from math import gcd, lcm
from flint import fmpq, fmpq_mat


def phi(j, h):
    b, s = divmod(j, h)
    return h * b * (b + 1) // 2 + s * (b + 1)


def vp(v, p):
    v = abs(int(v))
    c = 0
    while v % p == 0:
        v //= p
        c += 1
    return c


def residue(a, d, eta, h, precision):
    modulus = 1 << precision
    value, j = (0, 0)
    while j + d * j + phi(j, h) < precision:
        power = d * j + phi(j, h)
        value -= eta * pow(2, j + power, modulus) * pow(a, -power - d, modulus)
        value %= modulus
        j += 1
    return value


def pencil(n, a, d, eta, h, ra=1, cc=None):
    cc = h if cc is None else cc
    q = fmpq(a, 2)
    top = ra * (n - 1) + cc * (n - 1)
    aa, bb = ([fmpq(-(a**d))], [fmpq(-eta)])
    for j in range(1, top + 1):
        ratio = q ** (d + (j + h - 1) // h)
        aa.append(aa[-1] * ratio)
        bb.append(bb[-1] * ratio - eta * 2**j)
    am = fmpq_mat([[aa[ra * i + cc * j] for j in range(n)] for i in range(n)])
    bm = fmpq_mat([[bb[ra * i + cc * j] for j in range(n)] for i in range(n)])
    det = am.det()
    if not det:
        return None
    poly = (-am.solve(bm)).charpoly() * det
    den = lcm(*(int(c.denominator) for c in poly))
    co = [int(c * den) for c in poly]
    content = gcd(*co)
    prim = [c // content for c in co]
    return (prim, content, den)


def margin(n, a, d, eta, h, ra=1, cc=None):
    out = pencil(n, a, d, eta, h, ra, cc)
    if out is None:
        return None
    prim, content, den = out
    H = sum((abs(c) for c in prim)).bit_length()
    prec = 64
    while True:
        rho = residue(a, d, eta, h, prec)
        m = 1 << prec
        val = 0
        for c in reversed(prim):
            val = (val * rho + c) % m
        if val:
            V = vp(val, 2)
            break
        prec *= 2
        if prec > 1 << 20:
            V = None
            break
    deg = len(prim) - 1
    return dict(
        n=n,
        h=h,
        d=d,
        eta=eta,
        a=a,
        ra=ra,
        cc=h if cc is None else cc,
        deg=deg,
        V=V,
        H=H,
        VmH=V - H if V is not None else None,
        v3c=vp(content, 3) if content else None,
        v2den=vp(den, 2),
        v2c=vp(content, 2),
    )
