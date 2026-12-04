"""Product of separate Gaussian approximants to both theta channels.

This is the first Type-I repair test. The two approximants are combined into
one integer form on the original source; no theta value is treated as free.
"""
from fractions import Fraction as F
from pathlib import Path
import json
import math
import sys

HERE = Path(__file__).resolve().parent
from support import OUTPUT, FIXTURES, need
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[2] / 'evidence/util'))
import word_forms
import stair_products
import stair_phase_pair as sp

pc = word_forms.pc


def gaussian(T, v, m, n):
    A = [F(1)]
    for ell in range(m, m+n):
        A = stair_products.mul(A, [F(1), -T**ell])
    Q = [a*T**(-j*(j+1)//2)*v**j for j,a in enumerate(A)]
    c = [T**(s*(s-1)//2)*v**s for s in range(m+n+1)]
    def conv(s):
        return sum((Q[j]*c[s-j] for j in range(min(s,n)+1)), F(0))
    need((all(conv(s) == 0 for s in range(m,m+n))), 'check: all((conv(s) == 0 for s in range(m, m + n)))')
    return Q, [conv(s) for s in range(m)]


def even(poly):
    out = [F(0)]*(2*len(poly)-1)
    out[::2] = poly
    return out


def run(m, n, h=16, q=3, sign=1):
    t = F(2,q)
    Q1, P1 = gaussian(t*t, t, m, n)
    Q2, P2 = gaussian(t*t, t*t, m, n)
    Q = even(stair_products.mul(Q1,Q2))
    P = even(stair_products.mul(P1,Q2)) + [F(0)]
    P2Q1 = even(stair_products.mul(P2,Q1))
    for i,x in enumerate(P2Q1):
        P[i+1] += x
    N = 2*(m+n)+2
    rows = pc.rows_for_depths([h+i//2 for i in range(N+1)],[1]*N,q=q,sign=sign)
    z = 2*t**h
    fn = sum((t**(i*i//4)*z**i for i in range(N)), F(0))
    qv,pv = pc.ev(Q,z),pc.ev(P,z)
    K = sum(row['k'] for row in rows)
    phase = sum(row['D'] for row in rows)
    endpoint = qv*(1<<K)*F(q)**(h-phase)*rows[-1]['v']
    residual = sign*(qv*fn-pv)
    got = sp.primitive_form(q**h*qv, sign*pv, endpoint, residual, rows[0]['u'])
    got.update(m=m,n=n,h=h,q=q,sign=sign,degree=len(Q)-1,N=N)
    print(json.dumps({k:got[k] for k in ('m','n','q','sign','V','height_bits','gain','endpoint_v2','residual_v2')}),flush=True)
    return got


if __name__ == '__main__':
    out = []
    for q,s in [(3,1),(3,-1),(5,1)]:
        for n in (4,8,12,16):
            out.append(run(3*n//2,n,q=q,sign=s))
            (OUTPUT / 'theta_products.json').write_text(json.dumps(out,indent=2)+'\n')
