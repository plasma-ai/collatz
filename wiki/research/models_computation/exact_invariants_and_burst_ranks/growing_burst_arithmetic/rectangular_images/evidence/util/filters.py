"""Exact filtered affine rows, with full denominator and content prices."""
from fractions import Fraction as F
import numpy as np
from flint import fmpq, fmpq_mat, ctx
from scipy.optimize import linear_sum_assignment
from .native import setup, v2
ctx.threads = 1
FILTERS = {"pair": [128, 0, -243]}

def qdet(mat):
    if not mat:
        return F(1)
    fm = fmpq_mat([[fmpq(x.numerator, x.denominator) for x in rr] for rr in mat])
    d = fm.det()
    return F(int(d.p), int(d.q))

def assignment(seq, r, step, maximize=False):
    idx = step * (np.arange(r)[:, None] + np.arange(r)[None, :])
    cost = np.asarray(seq)[idx]
    ri, ci = linear_sum_assignment(cost, maximize=maximize)
    return int(cost[ri, ci].sum())

def make_fields(word, filt, q=3, carry=1):
    a, K, Qs, V, T = setup(word, q)
    if carry == -1:
        Qs = [-x for x in Qs]
        V = (-V) % (1 << a[T])
    d = len(filt) - 1
    s = sum(filt)
    if not s:
        raise ValueError("filter removes the nonzero real limit and original")
    S = q ** K[T]
    qp, vals, denexp = [], [], []
    pows = {q ** k: k for k in range(K[T] + 1)}
    for j in range(T - d + 1):
        b = sum(p * Qs[j + l] for l, p in enumerate(filt))
        z = F(b, S)
        qp.append(z)
        vals.append(min(v2(s * V * S + b), a[T]))
        denexp.append(pows[z.denominator])
    return a, K, qp, vals, denexp, V, a[T]
