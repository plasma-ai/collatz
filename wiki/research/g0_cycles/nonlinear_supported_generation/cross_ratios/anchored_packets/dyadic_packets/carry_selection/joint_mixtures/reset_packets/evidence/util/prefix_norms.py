"""Exact one-prefix Christoffel defect norms; exploratory test, no universal claim."""
import sys,json
from pathlib import Path
from math import gcd
from sympy import symbols, resultant
from arithmetic import carry,disc,canon
from determinants import detM
Z=symbols('Z')
def sf6(n):
    n=abs(int(n))
    for p in (2,3):
        while n and n%p==0:n//=p
    return n

def main(L):
    cache={}; rows=[]; count=0; passes=[]; low=[]; mism=[]
    for l in range(2,L+1):
        counts=dict(l=l,words=0,pass_norm=0,full_class=0,norm_below_D=0)
        for A in range(l+1,2*l):
            D=2**A-3**l
            if D<=1 or gcd(A,l)!=1:continue
            w=tuple((i+1)*A//l-i*A//l for i in range(l))
            for i in range(1,l):
                r=A*i%l
                for delta in (-1,1):
                    v=list(w); v[i-1]+=delta;v[i]-=delta
                    if min(v)<1:continue
                    key=(l,r,delta)
                    if key not in cache:
                        # norm of G is 2^(1-l) times norm of 1+2c*phi^r(1-phi)
                        # resultant with 2*Z^l-1 has only an extra dyadic factor
                        P=1+(2 if delta==1 else -1)*Z**r*(1-Z)
                        cache[key]=sf6(resultant(2*Z**l-1,P,Z))
                    n=cache[key]; C=carry(v);g=gcd(C,D)
                    counts['words']+=1; count+=1
                    counts['full_class']+=g==1
                    counts['norm_below_D']+=0<n<D
                    if l<=12 and sf6(detM(tuple(v)))!=n:mism.append([l,A,i,delta,n,sf6(detM(tuple(v)))])
                    if n%D==0:
                        counts['pass_norm']+=1
                        passes.append(dict(l=l,A=A,i=i,delta=delta,w=v,D=D,norm=n,C=C,gcd=g))
        rows.append(counts)
        print(json.dumps(counts),flush=True)
    out=dict(L=L,words=count,cache_size=len(cache),det_mismatch=mism,passing=passes,counts=rows)
    (Path(__file__).resolve().parents[1] / 'output' / (Path(__file__).stem + '.json')).write_text(json.dumps(out,indent=1))
    print('summary',json.dumps({k:v for k,v in out.items() if k not in ('counts','passing')}),flush=True)
    print('passing',json.dumps(passes[:15]),flush=True)
if __name__=='__main__': main(int(sys.argv[1]))
