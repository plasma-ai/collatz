"""Two-tail affine suppliers, with symbolic coefficient domination.

For P_t=11 2^t, rho(P_t)=4^(t+1)+3^t and D_t=4^(t+1)-9*3^t.
Choose two target blocks, solve rho(Q_t)=lambda*rho(P_t)+delta*D_t,
and test full-source-safe scalar denominators and a uniform rank bound.
"""

from checks import require
from fractions import Fraction as F
from math import gcd,lcm
from pathlib import Path
import json
import sympy as sp

from common import rho, compositions, prim_period
from segment_checks import Z,polynomial,states

ROOT = Path(__file__).resolve().parents[1] / "output"
ROOT.mkdir(parents=True, exist_ok=True)


def sixfree(n):
    for p in (2,3):
        while n%p==0:n//=p
    return n


def coefficients(word):
    a,c=F(1),F(0);out=[(a,c)]
    for e in word:
        a,c=3*a/2**e,(3*c+1)/2**e
        out.append((a,c))
    return out


def candidates(t):
    out=[]
    for q in compositions(2*t+2,t+2):
        out.append((q,rho(q,3),coefficients(q)))
    return out


def bound(coeff,lam,delta,lower=0):
    return max(max(a*lam/F(9,4),
                   (a*lam*lower+a*(lam+delta)+c)/(F(9,4)*lower+F(7,2)))
               for a,c in coeff)


def test(a,b,lower=0):
    Ra,Rb=4**(a+1)+3**a,4**(b+1)+3**b
    Da,Db=4**(a+1)-9*3**a,4**(b+1)-9*3**b
    det=Ra*Db-Rb*Da
    found=[];safe=[]
    ca,cb=candidates(a),candidates(b)
    for qa,ra,aa in ca:
        for qb,rb,bb in cb:
            lam=F(ra*Db-rb*Da,det)
            delta=F(Ra*rb-Rb*ra,det)
            eta=max(bound(aa,lam,delta,lower),bound(bb,lam,delta,lower))
            if eta>=1:continue
            den=lcm(lam.denominator,delta.denominator)
            row=dict(qa=qa,qb=qb,lam=str(lam),delta=str(delta),eta=str(eta),
                     denominator=den,sixfree=sixfree(den))
            found.append(row)
            if row['sixfree']==1:safe.append(row)
    found.sort(key=lambda r:(r['sixfree']!=1,F(r['eta']),r['denominator']))
    out=dict(tails=[a,b],normalized_u_lower=lower,pairs=len(ca)*len(cb),dominated=len(found),smooth=len(safe),
             best=found[:8],by_sixfree={})
    for r in found:
        key=str(r['sixfree']);out['by_sixfree'][key]=out['by_sixfree'].get(key,0)+1
    print('two-tail',a,b,'lower',lower,'pairs',out['pairs'],'dominated',len(found),'smooth',len(safe),
          'best',None if not found else found[0],flush=True)
    return out


def main():
    out=[test(2,t) for t in (3,4,5,6)]
    out += [test(2,t,1350) for t in (3,4,5,6)]
    (ROOT/'two_tail_maps.json').write_text(json.dumps(out,indent=2)+'\n')


if __name__=='__main__':main()
