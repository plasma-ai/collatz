"""Test a sufficient universal four-mode inverse bound.
If max defect <10b-3, the literal omitted head is a strict 3-adic perturbation.
"""
import json, math, time
from pathlib import Path
from flint import fmpq, fmpq_mat, fmpz
HERE = Path(__file__).resolve().parent

def vpint(n):
    n = abs(fmpz(n))
    if not n:
        return math.inf
    lo, hi = (0, 1)
    while n % fmpz(3) ** hi == 0:
        lo, hi = (hi, hi * 2)
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if n % fmpz(3) ** mid == 0:
            lo = mid
        else:
            hi = mid
    return lo

def vq(x):
    return vpint(x.p) - vpint(x.q) if x else math.inf
u = fmpq(3 ** 6, 2 ** 10)
v = fmpq(3 ** 16, 2 ** 20)
D = -fmpq(17 * 3 ** 13, 7 * 2 ** 23)
t = fmpq(3 ** 14, 2 ** 24)
theta = -fmpq(17 * 3 ** 10, 7 * 2 ** 18)

def h4(k):
    W = 3 - (k - 1).bit_count() % 2
    return 1 + D * u ** k + t * v ** k * W * (1 + theta * u ** k)

def run(d, b):
    M = fmpq_mat(d, d, [h4(b + i + j) for i in range(d) for j in range(d)])
    try:
        I = M.inv()
    except ZeroDivisionError:
        return dict(d=d, b=b, singular=True)
    vals = [(int(-vq(I[i, j]) - 22 * (b + i + j) - 24), i, j) for i in range(d) for j in range(d) if I[i, j]]
    defect, i, j = max(vals)
    return dict(d=d, b=b, defect=defect, witness=[i, j], inverse_valuation=int(vq(I[i, j])), sufficient=defect < 10 * b - 3)
