"""Finite certificates for arbitrary ones tails at the doubled mean threshold.

For each declared core gamma, cover every H>=1, every appended ones tail,
and every last valuation ell>=2H+2 for a seed 0<3v<2^H-1.
The written finite reduction is in the companion mathematical pages. Exhaustiveness is per core,
not uniform over arbitrary mixed cores.
"""
from itertools import product
from pathlib import Path
import json
from seed_distance import need, val


def ref(core):
    p,d=1,1
    for a in reversed(core):
        p,d=(1 << a)*p+d,3*d
    return p,d


def bounds(core):
    r=len(core);delta=sum(core)-r
    p,d=ref(core)
    lhs,rhs=32*d**5*3**(5*delta),p**8
    H0=0
    while True:
        H0+=1;lhs*=4**5;rhs*=3**5
        if lhs>=rhs:break
        need(H0<100000, 'finite height bound construction cap')
    M=H0+p.bit_length()-2-delta
    return r,delta,p,d,H0,M


def certify(core):
    r,delta,p,d,H0,M=bounds(core)
    tested=0;cases=[]
    for m in range(r+1,M+1):
        P=m+delta-1;N=3**m
        R=N*p//d-(1 << (P+1))
        need(R>0 and N*p % d == 0, 'exact prefix numerator')
        inv=pow(N,-1,1 << (P+2*(H0-1)+2))
        for H in range(1,H0):
            if m+delta>H+p.bit_length()-1:continue
            tested+=1
            c=(1 << H)-1
            v=(c*R*inv) % (1 << (P+2*H+2))
            if not 0<3*v<c:continue
            need(v % 2==1, 'odd reconstructed crossing seed')
            z=v
            prefix=list(core)+[1]*(m-r-1)
            for a in prefix:
                num=3*z-c
                need(val(num)==a, 'exact prescribed prefix')
                z=num//(1 << a)
            num=3*z-c;ell=val(num);out=-(num//(1 << ell))
            need(ell>=2*H+2 and out>0, 'exact doubled-threshold failure')
            cases.append(dict(core=list(core),H=H,m=m,seed=v,ell=ell,out=out))
    return dict(core=list(core),p=p,d=d,delta=delta,H0=H0,M=M,
                checked_cylinders=tested,failures=cases)


def main():
    cores={()}
    for r in range(1,5):cores.update(product(range(1,4),repeat=r))
    cores.update((1,)*(J-1)+(2,) for J in range(1,129))
    rows=[]
    for i,core in enumerate(sorted(cores,key=lambda x:(len(x),x))):
        row=certify(core);rows.append(row)
        need(not row['failures'], 'no doubled-threshold failure in this declared core')
    summary=dict(cores=len(rows),cylinders=sum(r['checked_cylinders'] for r in rows),
                 failures=sum(len(r['failures']) for r in rows),
                 max_H0=max(r['H0'] for r in rows),max_m=max(r['M'] for r in rows))
    return dict(summary=summary,rows=rows)
