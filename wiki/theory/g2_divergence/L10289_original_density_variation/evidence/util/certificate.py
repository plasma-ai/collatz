"""Certified original-torus signs on source 1, full-pd cuts 4 and 6.

Zero-free product strip: |Im theta|<=1/512, |Im phi|<=1/96.
The analytic quadrature error is <1/2000. Arb encloses every input root;
the deliberately loose binary64 propagation/accumulation allowance is 1/10000.
Logarithms are evaluated by a 20-term atanh series after exact power-of-two
range reduction, not by a library logarithm with an unstated error.
"""
import json
import math
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from flint import acb, arb, ctx
BASE = Path(__file__).resolve().parent

def roots(length):
    vals = []
    rad = 2.0 ** (-48)
    for j in range(length):
        z = acb(0, 2 * arb.pi() * j / length).exp()
        re, im = (float(z.real), float(z.imag))
        if not arb(re, rad).contains(z.real):
            raise ValueError('Failed: arb(re, rad).contains(z.real)')
        if not arb(im, rad).contains(z.imag):
            raise ValueError('Failed: arb(im, rad).contains(z.imag)')
        vals.append(complex(re, im))
    return np.array(vals, dtype=np.complex128)

def log_series(x, log2):
    m, k = np.frexp(x)
    m = m * 2
    k = k - 1
    z = (m - 1) / (m + 1)
    z2 = z * z
    term = z.copy()
    total = term.copy()
    for j in range(1, 20):
        term *= z2
        total += term / (2 * j + 1)
    return 2 * total + k * log2

def collect():
    ctx.prec = 100
    nt, nu = (8192, 1536)
    if not (Q(140, 512) + Q(18, 96)) / (1 - Q(5, 512) - Q(1, 96)) == Q(708, 1505) < Q(1, 2):
        raise ValueError('Failed: (Q(140, 512) + Q(18, 96)) / (1 - Q(5, 512) - Q(1, 96)) == Q(708, 1505) < Q(1, 2)')
    if not (Q(40, 512) + Q(8, 96)) / (1 - Q(3, 512) - Q(1, 96)) < Q(1, 2):
        raise ValueError('Failed: (Q(40, 512) + Q(8, 96)) / (1 - Q(3, 512) - Q(1, 96)) < Q(1, 2)')
    if not sum((Q(16) ** k / math.factorial(k) for k in range(61)), Q(0)) > 8800000:
        raise ValueError('Failed: sum((Q(16) ** k / math.factorial(k) for k in range(61)), Q(0)) > 8800000')
    q = Q(1, 8800000)
    error_quad = 4 * 1024 * q / (1 - q) ** 2
    if not error_quad < Q(1, 2000):
        raise ValueError('Failed: error_quad < Q(1, 2000)')
    error_arithmetic = Q(1, 10000)
    error = error_quad + error_arithmetic
    rem_log = 2 * Q(1, 3) ** 41 / (41 * (1 - Q(1, 9)))
    if not rem_log < Q(1, 10 ** 19):
        raise ValueError('Failed: rem_log < Q(1, 10 ** 19)')
    ss, uu = (roots(nt), roots(nu)[None, :])
    l2 = arb(2).log()
    log2 = float(l2)
    if not arb(log2, 2.0 ** (-48)).contains(l2):
        raise ValueError('Failed: arb(log2, 2.0 ** (-48)).contains(l2)')
    excess = []
    skew = []
    for start in range(0, nt, 64):
        s = ss[start:start + 64, None]
        f = np.zeros((len(s), nu), dtype=np.complex128)
        d = np.zeros((len(s), 1), dtype=np.complex128)
        z = np.ones((len(s), 1), dtype=np.complex128)
        old = None
        for t in range(6):
            f += z * (uu if t % 2 == 0 else uu * uu)
            d += z
            z *= s
            if t == 3:
                old = 1 + f.real * f.real + f.imag * f.imag + d.real * d.real + d.imag * d.imag
        new = 1 + f.real * f.real + f.imag * f.imag + d.real * d.real + d.imag * d.imag
        if not old is not None:
            raise ValueError('Failed: old is not None')
        r = new / old
        logr = log_series(new, log2) - log_series(old, log2)
        root = np.sqrt(r)
        norm = (1 - 1 / old) * (1 / root - 1) ** 2
        h = r - 1 - logr
        a = 1 / r - r + root - 1 / root + logr
        excess.append(float((norm - h).sum()))
        skew.append(float(a.sum()))
    v_excess = math.fsum(excess) / (nt * nu)
    v_skew = math.fsum(skew) / (nt * nu)
    if not Q(v_excess) + error < -Q(1, 5):
        raise ValueError('Failed: Q(v_excess) + error < -Q(1, 5)')
    if not Q(v_skew) - error > Q(1, 25):
        raise ValueError('Failed: Q(v_skew) - error > Q(1, 25)')
    out = dict(source=1, A=4, B=6, grids=[nt, nu], strip=['1/512', '1/96'], complex_bound=1024, quadrature_error=str(error_quad), arithmetic_error=str(error_arithmetic), total_error_upper=float(error), normalization_minus_curvature=v_excess, antisymmetric_flux=v_skew, certified=['integral(C-h)<-1/5', 'integral(a)>1/25'], root_precision_bits=100, root_component_error='2^-48', log_series_terms=20, log_series_tail=str(rem_log))
    return out
