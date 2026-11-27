"""Exact finite arithmetic for rectangular affine source images."""
import math
import random
import time
from fractions import Fraction as F
from functools import reduce
from flint import fmpz_mat, fmpq, fmpq_poly, ctx
from .native import evaluate, v2
ctx.threads = 1

def get_eps(kind, length, seed, period):
    rng = random.Random(seed)
    if kind == "iid":
        return [rng.randrange(2) for _ in range(length)]
    if kind == "defect":
        block = [rng.randrange(2) for _ in range(period)]
        eps = [block[j % period] for j in range(length)]
        if len(eps) > 3*period:
            eps[3*period] ^= 1
        return eps
    if kind == "thue":
        return [j.bit_count() % 2 for j in range(length)]
    raise ValueError(kind)

def trial(eps, n, t):
    started = time.monotonic()
    T = n+t+1
    mat = [[eps[n+h-i] for i in range(n+1)] for h in range(1,t+1)]
    rank = fmpz_mat(mat).rank()
    penalty = 1 << (4*n)
    embedded = [[int(i==j) for j in range(n+1)]+[penalty*mat[j][i] for j in range(t)] for i in range(n+1)]
    red = fmpz_mat(embedded).lll()
    lam = F(128,243)
    rows = []
    kdim = 0
    maxbits = 0
    for rr in red.tolist():
        rr = list(map(int,rr))
        if any(rr[n+1:]):
            continue
        p = rr[:n+1]
        kdim += 1
        if any(sum(a*b for a,b in zip(p,row)) for row in mat):
            raise ArithmeticError("bad kernel vector")
        maxbits = max(maxbits,max(abs(c).bit_length() for c in p))
        q = [sum(p[i]*eps[j-i] for i in range(j+1)) for j in range(n+1)]
        pp, qq = evaluate(p,lam), evaluate(q,lam)
        aa, bb = -3105*(1 if eps[0] else 2)*pp, -918*pp-115*qq
        if not aa and not bb:
            continue
        den = math.lcm(aa.denominator,bb.denominator)
        ai,bi = int(aa*den),int(bb*den)
        content = math.gcd(ai,bi)
        ai,bi = ai//content,bi//content
        cert = 7*T-v2(content)
        Epartial = evaluate(eps[:T],lam)
        Vpartial = -(F(34,115)+Epartial/27)/(1 if eps[0] else 2)
        val = ai*Vpartial+bi
        if val and v2(val.numerator)-v2(val.denominator) < cert:
            raise ArithmeticError("bad certified valuation")
        unit=q[n]%3!=0
        if unit and (ai%27 or bi%3==0):
            raise ArithmeticError("terminal unit did not give a native prime guard")
        rows.append({"gain":cert-math.log2(abs(ai)+abs(bi)),
                     "positive_source_nonzero": ai*bi >= 0,
                     "terminal_unit":unit})
    if kdim != n+1-rank:
        raise ArithmeticError("not a full rational span")
    good = [r for r in rows if r["positive_source_nonzero"]]
    units = [r for r in rows if r["terminal_unit"]]
    return {"n":n,"t":t,"rank":rank,"dimension":kdim,"coefficient_bits":maxbits,
            "min_gain":min(r["gain"] for r in rows) if rows else None,
            "guaranteed_nonzero_rows":len(good),
            "best_positive_nonzero_gain":max(r["gain"] for r in good) if good else None,
            "terminal_unit_rows":len(units),
            "best_terminal_unit_gain":max((r["gain"] for r in units),default=None),
            "seconds":round(time.monotonic()-started,3)}
