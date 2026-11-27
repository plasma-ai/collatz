"""Exact two-sided residue test, retaining complete cyclic closure."""
from pathlib import Path
from itertools import product
from math import gcd
from fractions import Fraction as F
import json
import sys

ROOT = next(p for p in Path(__file__).resolve().parents if (p/'pyproject.toml').is_file())
HERE = Path(__file__).resolve().parents[1]/'output'
sys.path.insert(0, str(ROOT / 'wiki/research/g0_cycles/recursive_denominator_targets/cyclic_anchors/evidence/util'))
from exact import data, root, require, values


def digits(w, ell, j, multiplier=3, forcing=1):
    k=len(w)
    forward=tuple(w[i%k] for i in range(ell))
    backward=tuple(w[i%k] for i in range(-j,0))
    _,af,nf,_=data(forward,multiplier,forcing)
    _,ab,nb,_=data(backward,multiplier,forcing)
    m2,mq=2**af,multiplier**j
    r2=(-nf*pow(multiplier**ell,-1,m2))%m2
    rq=(nb*pow(2**ab,-1,mq))%mq
    residue=r2+m2*((rq-r2)*pow(m2,-1,mq)%mq)
    return residue,m2*mq


def check(w):
    k,a,n,d=data(w)
    # Whole-orbit minimum bound valid for a candidate ordinary target.
    minimum_cap=(k*2**a-1)//(3*d)
    word_min=min(values(w))
    jmin=values(w).index(word_min)
    w=w[jmin:]+w[:jmin]
    _,_,n,d=data(w)
    t=1
    while True:
        r,mod=digits(w,t,t)
        require((d*r-n)%mod==0, 'joint residue is the same full rational fixed point')
        if mod>d*minimum_cap+n:
            break
        t+=1
    admitted=1<=r<=minimum_cap
    ordinary=n%d==0
    require(admitted==ordinary, 'finite joint digits plus exact size is ordinary divisibility')
    return {'word':w,'minimum':str(F(n,d)),'minimum_cap':minimum_cap,
            'steps_each_direction':t,'modulus':mod,'residue':r,'ordinary':ordinary}


def main():
    tested=0
    maxdepth=0
    first_five_run=None
    for k in range(2,13):
        for w in product((1,2),repeat=k):
            if 1 not in w or data(w)[3]<=0:
                continue
            row=check(w)
            tested+=1
            maxdepth=max(maxdepth,row['steps_each_direction'])
            require(not row['ordinary'], 'small binary ordinary countercycle')
    stress=[]
    A,B,B2=(1,1,2,1,2),(2,1,2,1,2),(2,2,1,2,1,2)
    for w in [A+B*13+B2,A*2+B*25+B2,(1,1,2,2,1,2,2,1,2,2,1,2,2,1,2)]:
        stress.append(check(w))
    controls=[(3,1,(2,)),(3,1,(2,2)),(3,-1,(1,)),(3,-1,(1,2)),
              (3,-1,(1,1,1,2,1,1,4)),(3,1,(1,)),(3,1,(1,2)),
              (3,1,(1,1,1,2,1,1,4)),(5,1,(1,4)),(5,1,(1,1,5)),(5,1,(1,3,3))]
    control_rows=[]
    for q,c,w in controls:
        k,a,n,d=data(w,q,c)
        require(n%d==0,'native control is integral')
        x=n//d
        for j in range(k):
            r,mod=digits(w,2*k,2*k,q,c)
            require(r==x%mod,'native control survives both expansions')
            for cut in range(1,k):
                _,_,nu,du=data(w[:cut],q,c)
                _,_,nv,dv=data(w[cut:],q,c)
                resultant=dv*nu-nv*du
                require(resultant%d==0,'native full divisor is retained at every cut')
                require(resultant==0 or abs(resultant)>=abs(d),'native control is never removed by a false strict bound')
            z=q*x+c
            require(z%(2**w[0])==0 and (z//2**w[0])%2,'exact native valuation')
            x=(q*x+c)//2**w[0]
            w=w[1:]+w[:1]
        control_rows.append({'q':q,'c':c,'word':w,'point':n//d})
    result={'binary_presentations_through_12':tested,'max_depth_each_direction':maxdepth,
            'stress':stress,'controls':control_rows}
    (HERE/'joint_digits.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'tested':tested,'max_depth_each_direction':maxdepth,
                      'stress':[{k:r[k] for k in ('minimum','minimum_cap','steps_each_direction','ordinary')} for r in stress],
                      'controls':len(controls)},indent=2))


if __name__=='__main__':
    main()
