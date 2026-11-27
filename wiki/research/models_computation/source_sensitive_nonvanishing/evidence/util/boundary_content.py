"""Exact full-root content and relaxed S-unit consumer calibration."""
from checks import require
from itertools import product
import math
import random

from fixtures import least_t0,pred,chain,native_ok,history,Rstar,V0
from staircases import prime_free

P,Q,R=243,128,115
checks=0
def need(ok,msg):
    global checks
    checks+=1
    require(ok, msg)

def inspect(digits0,t0=None):
    t0=least_t0(digits0) if t0 is None else t0
    root=t0;old=[]
    while True:
        before,d=pred(root)
        if before is None:break
        old.insert(0,d);root=before
    digits=old+list(digits0)
    ts,ds=chain(root,len(digits))
    need(ds==digits and native_ok(root,digits),'one ordinary root with native guards')
    B=len(ds)
    delta=[i for i in range(1,B) if ds[i]!=ds[i-1]]
    if not delta:return None
    f,l=delta[0],B-delta[-1]
    a,b=R*root-ds[0],R*ts[-1]-ds[-1]
    terms=[P**B*a,-Q**B*b]+[-(ds[i]-ds[i-1])*Q**i*P**(B-i) for i in delta]
    need(sum(terms)==0,'complete signed staircase')
    g=math.gcd(*terms)
    need(g==Q**f*P**l,'exact boundary-run primitive content')
    U,V=a//Q**f,b//P**l
    need(a==Q**f*U and b==P**l*V,'integer boundary quotients')
    need(U%2!=0 and V%3!=0,'exact forced endpoint valuations')
    need(U%P!=0,'root has no same-digit predecessor')
    M=max(abs(x//g) for x in terms)
    price=prime_free(U)*prime_free(V)
    need(price==math.prod(prime_free(abs(x//g)) for x in terms),'all nonunit factors retained')
    need(M>=P**(B-l)*U,'exact primitive maximum lower bound')
    need(V*Q**(B-f)<2*P**(B-l)*U,'full endpoint upper price')
    r=len(delta)
    half=M*M<=(1<<(12*r))*price**3
    need(half,'USU-half at finite C=1 sample')
    # A consequence of the tested inequality and the exact endpoint bound:
    # U^(2) >= C^-1*2^(-6r-3/2)*q^(3(B-f)/2)*p^(-(B-l)/2).
    need(U**4*(1<<(12*r+3))*P**(B-l)>=Q**(3*(B-f)),
         'exact exponent-cleared USU-half source consequence')
    return dict(B=B,r=r,f=f,l=l,extra=len(old),root=str(root),
                primitive_content=str(g),M_bits=M.bit_length(),P_bits=price.bit_length(),
                Rstar=Rstar(ts[-1]),C1=True,
                diagnostic_log2_ratio=math.log2(M)-6*r-1.5*math.log2(price))

def main():
    rows=[]
    for B in range(1,13):
        for ds in product((8,9),repeat=B):
            v=inspect(ds)
            if v is not None:rows.append(v)
    need(len(rows)==8166,'all switched short words')
    fixtures=[inspect([9,9,8],1510035),
              inspect([9-int(c) for c in '111100000010110001'],V0)]
    rng=random.Random(10906)
    long=[]
    for B in (32,64,128,256,512):
        patterns=[([8]*(B-1)+[9]),([8]+[9]*(B-1)),
                  ([8]*(B//2)+[9]*(B-B//2)),
                  ([8,9]*(B//2)),
                  ([8,8,9,9]*(B//4)),
                  [8+(i.bit_count()%2) for i in range(B)]]
        patterns += [[8+rng.randrange(2) for _ in range(B)] for _ in range(4)]
        for ds in patterns:
            long.append(inspect(ds))
    # κ=6, ε=1/2 leaves δ=5.1+3*ell-4.05? The all-switch margin
    # in twice log(a) minus twice T1 is 6.05+ell-.5*(1.9-ell)-6
    # = -0.9+1.5ell >0. Integer certificate λ^5>2^3.
    need(P**5>8*Q**5,'strict full-run T1 consumer margin ell>3/5')
    out=dict(short_words=8190,switched_words=len(rows),
             earlier_roots=sum(r['extra']>0 for r in rows),
             worst_short=max(rows,key=lambda r:r['diagnostic_log2_ratio']),
             frozen=fixtures,long_words=long,checks=checks,
             uniform_constant_proved=False)

    return out
