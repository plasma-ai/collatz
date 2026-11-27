"""First tests of source-phase convex payment and the coarse repair."""
from fractions import Fraction as F
from pathlib import Path
from itertools import product
import json
from sympy import Matrix, Rational
from transports import carry, disc, orbit, canon, need, support

def moment(w,i,j):
    return 2**sum(w[(j+t)%len(w)] for t in range(i))

def phase_weights(w,v):
    l=len(w)
    need((len(v),sum(v))==(l,sum(w)),'same clock')
    mat=Matrix([[moment(w,i,j) for j in range(l)] for i in range(l)])
    rhs=Matrix([2**sum(v[:i]) for i in range(l)])
    sol=mat.inv()*rhs if mat.det()!=0 else None
    if sol is None:
        return dict(w=w,v=v,rank=mat.rank(),singular=True)
    alpha=[F(int(x.p),int(x.q)) for x in sol]
    need(sum(alpha)==1,'weights normalized')
    for i in range(l+1):
        need(sum(alpha[j]*moment(w,i,j) for j in range(l))==2**sum(v[:i]),
             'all prefix moments')
    return dict(w=w,v=v,weights=list(map(str,alpha)),nonnegative=min(alpha)>=0,
                denominator_primes=sorted(set().union(*(set(__import__('sympy').factorint(x.denominator)) for x in alpha))))

def smoothing(w,k):
    need(set(w)=={1,3},'two odd exponents')
    need(disc(w)>0,'positive source conductor')
    xs=orbit(w,3,k)
    v=tuple((w[i]+w[(i+1)%len(w)])//2 for i in range(len(w)))
    zs=[]
    for i,a in enumerate(w):
        x,y=xs[i],xs[(i+1)%len(w)]
        zs.append((2*x+y)/3 if a==1 else (x+2*y)/3)
    need(zs==orbit(v,3,k),'literal smoothed cycle')
    need(min(zs)>min(xs) and max(zs)<max(xs),'strict extrema')
    if all(x.denominator==1 for x in xs):
        need(all(z.denominator==1 and z.numerator%2 for z in zs),'automatic integrality')
    return dict(w=w,v=v,k=k,source=list(map(str,xs)),target=list(map(str,zs)),
                source_max=str(max(xs)),target_max=str(max(zs)),
                support_new=sorted(support(zs)-support(xs)))

def binary_first_tests():
    checked=0
    # Two phases with 2/3,1/3: every prefix moment must be a power of two.
    for l in range(2,11):
        for w in product((1,2),repeat=l):
            if w!=canon(w) or any(w==w[r:]+w[:r] for r in range(1,l)):
                continue
            for r in range(1,l):
                good=True
                for i in range(l+1):
                    s=F(2*moment(w,i,0)+moment(w,i,r),3)
                    if s.denominator!=1 or s.numerator&(s.numerator-1):
                        good=False; break
                need(not good,'binary primitive phase mixture must fail')
                checked+=1
    return checked

def odd_path(x,w):
    ans=[x]
    for a in w:
        n=3*ans[-1]+1
        if n%(2**a) or (n//2**a)%2==0:
            return None
        ans.append(n//2**a)
    return ans

def coarse_failure():
    # The source blocks 212 and 221 mix to the literal block 131.
    u,t,v=(2,1,2),(2,2,1),(1,3,1)
    need(disc(u)==disc(t)==disc(v)==5,'common block clock')
    need(F(3*carry(u)+carry(t),4)==carry(v)==31,'convex carry payment')
    source_word=(1,2,1,2,2,1)
    for x in range(25,1000000,2):
        xs=odd_path(x,source_word)
        if xs is None:
            continue
        z=F(3*xs[1]+xs[3],4)
        end=F(3*xs[4]+xs[6],4)
        if z.denominator!=1 or z.numerator%2==0 or end.denominator!=1 or end.numerator%2==0:
            continue
        zs=odd_path(int(z),v)
        need(zs is not None and zs[-1]==end,'ordinary coarse packet')
        need(max(zs)>max(xs),'coarse packet overshoots actual source maximum')
        return dict(source_word=source_word,source=xs,target_word=v,target=zs,
                    source_max=max(xs),target_max=max(zs))
    raise ValueError('ordinary coarse witness missing')

if __name__=='__main__':
    w=(1,1,1,1,3,1,2,1,2,3); v=(1,1,3,1,1,1,3,2,1,2)
    weights=[phase_weights(w,v),phase_weights((1,1,5),(1,3,3)),
             phase_weights((1,1,3),(1,2,2)),phase_weights((1,3,3),(2,2,3))]
    samples=[]
    for w in ((1,1,3),(1,)*7+(3,)*3,(1,1,3,1,1,3,1,1,1,3)):
        k=abs(disc(w))//__import__('math').gcd(carry(w),abs(disc(w)))
        samples.append(smoothing(w,k))
    res=dict(weights=weights,smoothing=samples,binary_checks=binary_first_tests(),
             coarse_failure=coarse_failure())
    print(json.dumps(res),flush=True)
    (Path(__file__).resolve().parents[1]/'output'/f'{Path(__file__).stem}.json').write_text(json.dumps(res,indent=2)+'\n')
