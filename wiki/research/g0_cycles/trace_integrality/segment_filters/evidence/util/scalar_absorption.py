"""Complete smooth-denominator absorption test at retained paired fixtures.

Centres are explicitly the five integers -7,-5,-1,0,1. At a phase of the
denominator-five intermediate, put T=5*(y-c*b). A second ratio 5*r/q in
lowest terms, q 6-smooth, gives an integer start only if q divides T.
This makes the same-period maximum-decreasing search finite without a
segment-length cutoff. Proper-period words are handled separately, with no
maximum restriction, so the test uses the original lexicographic rank.
"""

from checks import require
from fractions import Fraction as F
from math import gcd,lcm
from pathlib import Path
import json

from common import rho, compositions, prim_period
from segment_checks import states,support

ROOT = Path(__file__).resolve().parents[1] / "output"
ROOT.mkdir(parents=True, exist_ok=True)
CENTRES=(-7,-5,-1,0,1)


def smooth_part(n):
    n=abs(n); a=b=0
    while n%2==0:
        a+=1;n//=2
    while n%3==0:
        b+=1;n//=3
    return n,a,b


def trajectory(y,b,K):
    start=y; vals=[]; es=[]
    while y>0 and y not in vals and len(vals)<K:
        vals.append(y)
        n=3*y+b
        if n<=0:return None
        a=(n&-n).bit_length()-1
        if a<1:return None
        es.append(a);y=n>>a
    if y!=start:return None
    return es,vals


def run(tails):
    e=sum(([1,1]+[2]*t for t in tails),[])
    w=sum(([2,1,2,1]+[2]*(t-2) for t in tails),[])
    K,A=len(e),sum(e);D=2**A-3**K
    b=D//gcd(D,rho(e,3))
    xs,ys=states(e,b=b),states(w,b=b)
    require((all(y.denominator==5 for y in ys)), 'scalar_absorption: all((y.denominator == 5 for y in ys))')
    M=int(max(xs));sr=(prim_period(e),M)
    data=[]; starts={}
    for c in CENTRES:
        for p,y in enumerate(ys):
            T=5*(y-c*b)
            require((T.denominator==1 and T!=0), 'scalar_absorption: T.denominator == 1 and T != 0')
            T=int(T); h,a,d=smooth_part(T)
            data.append(dict(c=c,p=p,T=T,h=h))
            for j in range(a+1):
                for k in range(d+1):
                    q=2**j*3**k
                    step=T//q
                    lo,hi=sorted((F(-c*b,step),F(M-c*b,step)))
                    L=lo.numerator//lo.denominator+1
                    H=-((-hi.numerator)//hi.denominator)-1
                    for r in range(L,H+1):
                        if r==0 or gcd(r,q)!=1:
                            continue
                        z=c*b+r*step
                        if z%2==0:continue
                        require((0<z<M), 'scalar_absorption: 0 < z < M')
                        starts.setdefault(z,(c,p,F(5*r,q)))
    results=[]
    for z,(c,p,mu) in starts.items():
        cycle=trajectory(z,b,K)
        if cycle is None:continue
        v,zs=cycle
        if len(v)<=1 or K%len(v) or sum(v)*K!=A*len(v):continue
        if not (len(v),max(zs))<sr:continue
        repeated=v*(K//len(v))
        common,rem,ok=support(e,repeated)
        results.append(dict(start=z,c=c,p=p,mu=str(mu),v=v,
                            rank=[len(v),max(zs)],support=bool(ok),common=str(common)))
    # The same-period part used M; enumerate all shorter possible densities
    # to retain genuine primitive-period descents with a larger maximum.
    proper=[];proper_tests=0;proper_hits=[]
    for k in range(2,K):
        if K%k or A*k%K:continue
        a=A*k//K;dd=2**a-3**k
        count=0
        for v in compositions(a,k):
            if prim_period(v)!=k:continue
            count+=1;proper_tests+=1
            z=F(b*rho(v,3),dd)
            if z.denominator!=1:continue
            z=int(z)
            matches=[d for d in data if (z-d['c']*b)%d['h']==0]
            if not matches:continue
            vals=states(v,b=b)
            require((all(u.denominator==1 for u in vals)), 'scalar_absorption: all((u.denominator == 1 for u in vals))')
            repeated=list(v)*(K//k)
            common,rem,ok=support(e,repeated)
            for d in matches:
                mu=F(5*(z-d['c']*b),d['T'])
                require((mu.numerator%5==0 and smooth_part(mu.denominator)[0]==1), 'scalar_absorption: mu.numerator % 5 == 0 and smooth_part(mu.denominator)[0] == 1')
            proper_hits.append(dict(v=v,start=z,rank=[k,str(max(vals))],
                                    matches=matches,support=bool(ok),common=str(common)))
        proper.append(dict(K=k,A=a,primitive_words=count))
    out=dict(tails=tails,e=e,w=w,K=K,A=A,D=D,b=b,source_rank=sr,
             centres=CENTRES,unique_starts=len(starts),same_box_descents=results,
             proper_cells=proper,proper_tests=proper_tests,proper_descents=proper_hits,
             source_phase_moduli=data)
    print('tails',tails,'E',D//gcd(D,b),'starts',len(starts),
          'same-box',len(results),'proper words',proper_tests,
          'proper descents',len(proper_hits),flush=True)
    return out


def main():
    out=[run([4]),run([2,3,3,4,4])]
    (ROOT/'scalar_absorption.json').write_text(json.dumps(out,indent=2,default=str)+'\n')


if __name__=='__main__':
    main()
