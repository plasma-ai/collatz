"""Boundary cases, multiplier-five coordinate, and exact local cofactor freedom."""
import json
from pathlib import Path
from .common import need, actual_cycle


def v2(n):
    need(n!=0,'finite valuation')
    return (n & -n).bit_length()-1


BITS=100
MOD=1 << (BITS+20)


def logadic(x):
    # log(x)=log(x^2)/2. All divisions by odd numbers are modular;
    # the twenty guard bits cover every power-of-two denominator used.
    u=(x*x-1)%MOD
    term=u
    total=0
    for k in range(1,60):
        d=v2(k)
        summand=(term >> d)*pow(k >> d,-1,MOD)
        total=(total+summand if k%2 else total-summand)%MOD
        term=term*u%MOD
    return (total >> 1)% (1 << BITS)


def alpha(m,v,e,q):
    num=(logadic(q*(1-(1 << (e-1))))-logadic(v))%(1 << BITS)
    den=logadic(m)
    need(v2(den)==2 and num%4==0,'log quotient is 2-adically integral')
    return (num//4)*pow(den//4,-1,1 << (BITS-2))%(1 << (BITS-2))


def check():
    counts={}
    for m in (3,5):
        for q in (-1,1,5,59):
            count=zero=0
            for a in range(31):
                for v in range(1,80,2):
                    top=(v << (a+1))-q
                    if top<=0 or top%(m-2):
                        continue
                    n=top//(m-2)
                    X=m**(a+1)*v-q
                    if X<=0:
                        continue
                    e=1+v2(X)
                    need(X%(m-2)==0,'integer descent source')
                    z=X//((m-2)*(1 << (e-1)))
                    h=(m-2)*z+q
                    if h<=0:
                        continue
                    b=v2(h)-1
                    w=h >> (b+1)
                    need(w%2 and w>0,'shared next cofactor')
                    need(m**(a+1)*v+q*((1 << (e-1))-1)==(w << (b+e)),
                         'two-run affine identity')
                    pred=2+v2((a+1-alpha(m,v,e,q))%(1 << (BITS-2)))
                    need(pred==b+e,'run-law valuation including b=0')
                    count+=1; zero+=b==0
            counts[f'{m},{q}']=dict(checked=count,b_zero=zero)
    # Fixed e, fixed sign class v=1 mod 4: the log ratio runs through
    # every class modulo 2^10. This is a finite check of the proved local
    # isomorphism, not a theorem on closed cycles.
    for e in (2,3,5,10):
        residues={alpha(3,1+4*k,e,1)%(1 << 10) for k in range(1 << 10)}
        need(len(residues)==1 << 10,'all local logarithm residues occur')
    prefixes=[]
    for a,b,e in ((a,b,e) for a in range(1,7) for b in range(1,7) for e in range(2,8)):
        M=1 << (b+e+1)
        A=(1 << (e-1))-1
        r=((1 << (b+e))-A)*pow(3**(a+1),-1,M)%M
        for k in (0,1,7):
            v=r+k*M
            vp=(3**(a+1)*v+A) >> (b+e)
            need(v%2 and vp%2 and vp>0,'arbitrary length-prefix cofactors')
            need(v2(3**(a+1)*v-1)+1==e,'exact first descent')
            z=(3**(a+1)*v-1) >> (e-1)
            need(v2(z+1)-1==b,'arbitrary next ascent length')
            need(3**(a+1)*v>3*(1 << (e-1)),
                 'the alleged opposite size corner is absent when b>=1')
        prefixes.append([a,b,e,r,M])
    controls=[]
    for seed,m,q in ((1,3,1),(5,3,-1),(17,3,-1),(13,5,1),(17,5,1),
                      (187,3,5),(347,3,5),(217,3,59)):
        xs,es=actual_cycle(seed,m,q)
        rows=0
        for n in xs:
            h=(m-2)*n+q
            if h<=0:
                continue
            a=v2(h)-1; v=h >> (a+1)
            X=m**(a+1)*v-q
            if X<=0:
                continue
            e=1+v2(X)
            z=X//((m-2)*(1 << (e-1)))
            hh=(m-2)*z+q
            if hh<=0:
                continue
            b=v2(hh)-1
            need(2+v2((a+1-alpha(m,v,e,q))%(1 << (BITS-2)))==b+e,
                 'native control run law')
            rows+=1
        controls.append(dict(m=m,q=q,seed=seed,rows=rows))
    report=dict(runlaw=counts,log_residue_permutations=4,local_prefix_types=len(prefixes),
                controls=controls,cofactor_example=prefixes[0])
    need(sum(v["checked"] for v in counts.values())==6589 and len(prefixes)==216,
         "stated run-law finite domains")
    return report
