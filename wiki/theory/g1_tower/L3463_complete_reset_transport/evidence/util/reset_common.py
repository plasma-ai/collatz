"""Shared exact arithmetic and retained original-bank input for L3463-L3465."""

import importlib.util
import json
import math
from fractions import Fraction as F
from pathlib import Path
from tools import Checker

AREA = Path(__file__).resolve().parents[3]
ROOT = AREA.parents[2]
CHECKER = Checker(quiet=True)
spec = importlib.util.spec_from_file_location(
    'transport_quotient',
    AREA / 'L3461_projective_source_quotient/evidence/util/quotient.py',
)
qm = importlib.util.module_from_spec(spec)
spec.loader.exec_module(qm)
ex = qm.ex
qm.CHECKER = ex.CHECKER = CHECKER


def ck(condition, label='exact mathematical obligation'):
    CHECKER.check(label, bool(condition))
    if not condition:
        raise ArithmeticError(label)


def asset():
    return json.loads(
        (
            AREA / 'L3456_integral_lift_phase_bound/evidence/assets/realizers.json'
        ).read_text()
    )['burst_realization']


def moved():
    data = asset()
    ds, gs = data['depths'], data['gaps']
    j = ds.index(33)
    S = T = E = 0
    for i in range(j):
        E = 3 ** ds[i] * E + (2 ** gs[i] - 1) * 2**T
        S += ds[i]
        T += gs[i] + ds[i + 1]
    d = ds[j]
    ck((S, T, E, d) == (37, 77, 16809932868825737, 33), 'retained original prefix')
    phi = ex.prefix_series(ds[j:], gs[j:], sum(ds[j + 1 :]) - 1)
    return data, phi, (2**T, 3**d * (E + 3**S), (2**T, 3**d * E, 3 ** (S + d)), T)


def log(x):
    return math.log2(x.numerator) - math.log2(x.denominator)


def enc(x):
    if isinstance(x, F):
        return [x.numerator, x.denominator]
    raise TypeError(type(x))


def psd(a):
    a = a.tolist()
    n = len(a)
    for k in range(n):
        p = a[k][k]
        if p < 0:
            return False
        if not p:
            if any((a[k][j] for j in range(k + 1, n))):
                return False
            continue
        for i in range(k + 1, n):
            for j in range(i, n):
                a[j][i] = a[i][j] = a[i][j] - a[i][k] * a[k][j] / p
    return True


def dyadic_cap(t, lower):
    if psd(lower - t):
        return 1
    lo, hi = (0, 1)
    while not psd(2**hi * lower - t):
        lo, hi = (hi, 2 * hi)
        if hi > 2048:
            raise ArithmeticError('unresolved covariance ratio')
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if psd(2**mid * lower - t):
            hi = mid
        else:
            lo = mid
    return 2**hi
