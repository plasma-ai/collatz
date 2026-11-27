"""Rational-background substitution first tests, including centre denominators.

The source has two identical defects in a free-pattern background. Each
candidate changes one exponent unit between two sites in the defect patch.
This is the complete declared patch family, not the whole composition class.
"""

from checks import require
from fractions import Fraction as F
from itertools import product
from math import gcd
from pathlib import Path
import json

from common import rho, prim_period
from segment_checks import support

ROOT = Path(__file__).resolve().parents[1] / "output"
ROOT.mkdir(parents=True, exist_ok=True)


def rot_rhos(word):
    D=2**sum(word)-3**len(word)
    r=rho(word,3); initial=r
    rows=[]
    for a in word:
        rows.append(r)
        n=3*r+D
        require((n%2**a==0), 'backgrounds: n % 2 ** a == 0')
        r=n//2**a
    require((r==initial), 'backgrounds: r == initial')
    return rows


def run(k,a,core):
    B=[((j+1)*a)//k-(j*a)//k for j in range(k)]
    c=F(rho(B,3),2**a-3**k)
    P=core+B
    e=P+B+P+B+B
    K,A=len(e),sum(e)
    D=2**A-3**K
    result=dict(background=B,centre=str(c),core=core,source=e,K=K,A=A,D=D)
    if D<=0:
        result['outside_positive_density']=True
        return result
    rows=rot_rhos(e); maximum=max(rows)
    b=D//gcd(D,rows[0])
    E=D//gcd(D,b)
    n,t=c.numerator,c.denominator
    delta=2**sum(P)-3**len(P)
    sigmaP=t*rho(P,3)-n*delta
    require((sigmaP), 'backgrounds: sigmaP')
    qs=set()
    for i,j in product(range(len(P)),repeat=2):
        if i==j or P[i]<=1:
            continue
        Q=P[:]; Q[i]-=1; Q[j]+=1
        qs.add(tuple(Q))
    counts=dict(candidates=len(qs),positive_ratios=0,automatic_full_D=0,
                admitted_at_control=0,descending=0,automatic_descending=0,
                missing_centre_cases=0)
    best=None
    for qt in sorted(qs):
        Q=list(qt)
        sigmaQ=t*rho(Q,3)-n*delta
        lam=F(sigmaQ,sigmaP)
        if lam<=0:
            continue
        counts['positive_ratios']+=1
        v=Q+B+Q+B+B
        targetrows=rot_rhos(v)
        require((t*targetrows[0]-n*D==lam*(t*rows[0]-n*D)), 'backgrounds: t * targetrows[0] - n * D == lam * (t * rows[0] - n * D)')
        automatic=gcd(lam.denominator*t,D)==1
        admitted=(b*targetrows[0])%D==0
        if automatic:
            require((admitted), 'backgrounds: admitted')
        counts['automatic_full_D']+=automatic
        counts['admitted_at_control']+=admitted
        counts['missing_centre_cases']+=(gcd(lam.denominator,D)==1 and not automatic)
        desc=(prim_period(v),max(targetrows))<(prim_period(e),maximum)
        counts['descending']+=desc
        counts['automatic_descending']+=(automatic and desc)
        if not (desc and automatic):
            continue
        key=(prim_period(v),max(targetrows))
        if best is None or key<best[0]:
            best=(key,Q,v,lam,targetrows)
    result.update(b=b,E=E,counts=counts)
    if best is not None:
        key,Q,v,lam,targetrows=best
        common,rem,ok=support(e,v)
        result['best']=dict(patch=Q,target=v,ratio=str(lam),
                            source_rank=[prim_period(e),str(F(maximum,D))],
                            target_rank=[key[0],str(F(key[1],D))],
                            max_ratio=str(F(key[1],maximum)),support=bool(ok),
                            common=str(common),remainder=str(rem))
    print('background',k,a,'core',core,counts,
          'best',str(best[3]) if best else None,flush=True)
    return result


def main():
    out=[]
    for k,a in ((2,3),(5,8),(12,19),(41,65)):
        for core in ([2],[2,2],[3]):
            out.append(run(k,a,core))
    (ROOT/'backgrounds.json').write_text(json.dumps(out,indent=2,default=str)+'\n')


if __name__=='__main__':
    main()
