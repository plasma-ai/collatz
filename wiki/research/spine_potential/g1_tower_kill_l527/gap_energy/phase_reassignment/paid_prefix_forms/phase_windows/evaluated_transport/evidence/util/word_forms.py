"""Calibration: one exact kernel/LLL/full-price pipeline on three unit-gap words.

word 'ramp'    d_i = h + i            c_s = t^(s(s+1)/2)        one channel
word 'stair2'  d_i = h + 2 floor(i/2) c_s = t^(2 floor(s^2/4))  two channels, same growth as ramp
word 'stair'   d_i = h + floor(i/2)   c_s = t^(floor(s^2/4))    two channels, the minimal instance

Every candidate is priced by pade_checks.case on an actual finite prefix with one
source: full clearing, gcd, endpoint and residual. LLL supplies candidates only.
For the ramp the stair_products L3864 Gaussian Q is priced by the same function.
"""
from fractions import Fraction as F
from pathlib import Path
import contextlib, io, json, math, sys, time
from flint import fmpz_mat

HERE = Path(__file__).resolve().parent
from support import OUTPUT, FIXTURES, need
ROOT = next(p for p in HERE.parents if (p / 'pyproject.toml').is_file())
sys.set_int_max_str_digits(0)
sys.path.insert(0, str(ROOT / "wiki/research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/evidence/util"))
import pade_checks as pc

DELTA = {"ramp": lambda l: l, "stair2": lambda l: 2*(l//2), "stair": lambda l: l//2}


def expo(word, s):
    return sum(DELTA[word](l) for l in range(1, s+1))


def need(p, msg):
    if not p:
        raise ArithmeticError(msg)


def lll_kernel(word, m, r, degree, q=3):
    b = [expo(word, m)-expo(word, m-j) for j in range(degree+1)]
    rows = []
    for s in range(m, m+r):
        exps = [b[j]+expo(word, s-j) for j in range(degree+1)]
        lo, hi = min(exps), max(exps)
        rows.append([2**(e-lo)*q**(hi-e) for e in exps])
    A = fmpz_mat(rows)
    H, T = A.transpose().hnf(transform=True)
    need(T*A.transpose() == H, "exact unimodular HNF")
    zero = [i for i in range(degree+1) if all(H[i, j] == 0 for j in range(r))]
    L = fmpz_mat([[T[i, j] for j in range(degree+1)] for i in zero])
    red = L.lll()
    need(red*A.transpose() == fmpz_mat(red.nrows(), r), "LLL stays in kernel")
    return b, red


def price(word, m, r, Q, h=16, q=3, sign=1):
    N = m+r
    rows = pc.rows_for_depths([h+DELTA[word](i) for i in range(N+1)], [1]*N, q=q, sign=sign)
    with contextlib.redirect_stdout(io.StringIO()):
        return pc.case(word, rows, m, r, q=q, sign=sign, prescribed_Q=Q)


def best_lll(word, m, r, degree, h=16, q=3, keep=8):
    b, red = lll_kernel(word, m, r, degree, q)
    t = F(2, q)
    out = []
    for i in range(min(red.nrows(), keep)):
        v = [int(red[i, j]) for j in range(degree+1)]
        Q = [t**bj*x for bj, x in zip(b, v)]
        res = price(word, m, r, Q, h, q)
        out.append(dict(V=res["V"], height_bits=res["height_bits"], gain=res["paid_gain"]))
    return max(out, key=lambda x: x["gain"]), red.nrows()


def gaussian_Q(m, n, q=3):
    """L3864's stair_products Q in the variable of this script (c_s=t^(s(s+1)/2), t=2/q)."""
    t = F(2, q)
    A = [F(1)]
    for l in range(m, m+n):  # A(T)=prod (1-t^l T); sum_j Q_j c_(s-j) = c_s A(t^-s)
        A = [a - (t**l)*(A[j-1] if j else 0) for j, a in enumerate(A+[F(0)])]
    return [A[j]*t**(-(j*(j-1)//2)) for j in range(len(A))]
