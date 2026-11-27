"""Exact tests of source-paid overlapping-window induction and census constants.

The tested conjectural ceiling is lambda_u/(u+1) <= m+1 before the
original coefficient dip. It is stronger than the required asymptotic
supplier and is not proved by these checks.
"""

from fractions import Fraction as Q
import math
from pathlib import Path

from .records import CASES, need, orbit, v2


ROOT = Path(__file__).resolve().parent


def cut_losses(m, u, modulus=4):
    xs, ls, live = orbit(m, u)
    need(all(live), (m,u,"original admission"))
    rows = []
    for q in range(modulus, u+1, modulus):
        admissible = min(ls[q:]) >= ls[q]
        # If the same candidate ceiling were known for x_q, applying it to
        # the relative segment gives lambda_q*(x_q+1)*(u-q+1).
        # Division by the original budget retains all three costs.
        loss = ls[q] * Q((xs[q]+1)*(u-q+1), (m+1)*(u+1))
        gamma_ratio = Q(xs[q]+1,m+1) / ls[q]
        need(loss == ls[q]**2 * gamma_ratio * Q(u-q+1,u+1), (m,q,u,"complete loss"))
        rows.append(dict(q=q, x=xs[q], admitted=admissible, loss=str(loss),
                         lambda_q=str(ls[q]), gamma_ratio=str(gamma_ratio)))
    admitted = [r for r in rows if r["admitted"]]
    return dict(m=m,u=u,modulus=modulus,rows=rows,
                minimum=min(admitted, key=lambda r: Q(r["loss"])))


def source_tests():
    rows = []
    for m,H in CASES:
        xs,ls,live=orbit(m,H)
        aligned=[u for u in range(0,H+1,4) if live[u]]
        best=max(aligned,key=lambda u:ls[u]/(u+1))
        ratio=ls[best]/((m+1)*(best+1))
        need(ratio<=1,(m,H,"finite source-price test"))
        rows.append(dict(m=m,H=H,u=best,ratio=str(ratio)))
    return rows


def control(multiplier,sign,m,H=4000):
    x,p,q=m,1,1
    live=True
    for u in range(H+1):
        live = live and p>=q
        if not live:
            return dict(multiplier=multiplier,sign=sign,m=m,sigma=u)
        if u%4==0 and p>q*(u+1)*(m+1):
            return dict(multiplier=multiplier,sign=sign,m=m,first_aligned_violation=u,
                        x=x,coefficient=str(Q(p,q)),ratio=str(Q(p,q*(u+1)*(m+1))))
        b=x&1
        x=(multiplier*x+sign)//2 if b else x//2
        p*=multiplier if b else 1
        q*=2
    return dict(multiplier=multiplier,sign=sign,m=m,capped=H)


def census_constants():
    # Chernoff threshold t=31/50. Old finite census exponent 39/40.
    need(50**50 < 2**48 * 19**19 * 31**31, "entropy exponent <24/25")
    need(3**1209 < 2**1920, "compressed endpoint exponent <24/25")
    need(3**25 < 2**49, "k <= 2^(24k/25), induction multiplier")
    # Numerical values below are explanatory only.
    theta=math.log(2)/math.log(3)
    h=lambda t: -(t*math.log(t)+(1-t)*math.log(1-t))/math.log(2)
    return dict(threshold="31/50", entropy=h(31/50),
                compressed_exponent=(39/40)*(31/50)*math.log2(3),
                new_exponent="24/25",dyadic_constant=18,real_constant=36,
                paid_threshold="1/24", critical_entropy=h(theta),
                limiting_paid_threshold=1/h(theta)-1)


def shifted_controls():
    rows=[]
    for multiplier,sign,m in [(3,1,27),(3,1,-5),(3,-1,5),(5,1,7)]:
        h=Q(sign,multiplier-2)
        xs,ls,_=orbit(m,64,multiplier,sign)
        total=Q(0)
        for u in range(65):
            gamma=(Q(xs[u])+h)/ls[u]
            need(gamma==m+h+h*total,(multiplier,sign,m,u,"native shifted identity"))
            # Every such shift has odd denominator; hence gamma is in
            # 2^u Z_2. This checks the exact finite binary remainder.
            need(gamma.numerator%2**u==0 and gamma.denominator%2==1,
                 (multiplier,sign,m,u,"binary remainder"))
            if xs[u]%2==0:
                total+=1/ls[u]
        rows.append(dict(multiplier=multiplier,sign=sign,m=m,h=str(h),
                         binary_series_target=str(-(m+h)/h),checked_horizon=64))
    return rows
