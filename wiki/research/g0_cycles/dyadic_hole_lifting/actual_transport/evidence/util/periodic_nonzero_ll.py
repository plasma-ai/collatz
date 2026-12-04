"""Test the all-3111 nonzero L/L family, with exact rotation coverage."""
import sys,json
from pathlib import Path
from fractions import Fraction as F
from math import gcd
EV=Path(__file__).resolve().parents[1]
from arithmetic import lg
from arithmetic import canonical

def require(ok,message):
    if not ok:raise ArithmeticError(message)

def normalize(xs,cf,D):
    value=sum(cf[i]*xs[i] for i in cf)
    q=value*D; require(q.denominator==1,'literal common denominator')
    n=abs(q.numerator);s=(n&-n).bit_length()-1;n>>=s;t=0
    while n%3==0:n//=3;t+=1
    u=F(1 if value>0 else -1,2**s*3**t)
    return u*value,u,s,t

beta=F(81,64)
cover=[]
for j in range(121):
    x=beta**j;cover.append(x/F(2)**lg(x))
cover.sort()
ratios=[b/a for a,b in zip(cover,cover[1:]+[2*cover[0]])]
maxgap=max(ratios)
require(maxgap<F(19,18),'uniform multiplicative rotation cover')
require(maxgap<F(101,100),'strict margin for perturbed phase windows')
phi=[F(-179,17),F(-65,17),F(-89,17),F(-125,17)]
boundary_checks=0
for ell in range(1,5):
    for M in range(1,5):
        k=20;K=4*M+ell;E=6*M+ell-1+k;D=2**E-3**K
        B=179*2**(ell-1+k)-162*3**ell-17*2**ell
        Y=F(2**(6*M)*B,17*D);x0=phi[0]+Y
        end=x0
        for e in [3,1,1,1]*M+[1]*(ell-1):end=(3*end+1)/2**e
        require((3*end+1)/2**k==x0,'all four terminal remainders close')
        vy=(abs(Y.numerator)&-abs(Y.numerator)).bit_length()-1
        require(vy==6*M+(3 if ell==1 else 1),'all four binary content formulas')
        boundary_checks+=1
records=[]
for K,E in [(306,485),(15601,24727)]:
    ell=K%4 or 4;M=(K-ell)//4;k=E-6*M-(ell-1)
    D=2**E-3**K
    require(D>0 and gcd(E,K)==1,'positive primitive convergent source')
    B=179*2**(ell-1+k)-162*3**ell-17*2**ell
    Y=F(2**(6*M)*B,17*D);x0=phi[0]+Y
    def state(i):
        j,p=divmod(i,4)
        expsum=6*j+(0 if p==0 else p+2)
        return phi[p]+F(3**i,2**expsum)*Y
    end=phi[0]+beta**M*Y
    for _ in range(ell-1):end=(3*end+1)/2
    require((3*end+1)/2**k==x0,'complete literal closing identity')
    lows=[];ups=[]
    for j in range(min(121,M//2)):
        a=4*j+2;q=state(a)/F(2)**lg(state(a))
        if F(8,5)<q<F(7,4):lows.append(a)
    for j in range(max(M//2,M-121),M):
        c=4*j+1;q=state(c)/F(2)**lg(state(c))
        if F(9,5)<q<F(19,10):ups.append(c)
    require(bool(lows) and bool(ups),'actual phase windows inhabited')
    a,c=lows[0],ups[-1];b=a+4;ap,bp,cp=a+2,b+2,c+2
    xs={i:state(i) for i in (a,b,c,ap,bp,cp)}
    cf=canonical(xs,(a,b,c));cfp=canonical(xs,(ap,bp,cp))
    nn=normalize(xs,cf,D);nnp=normalize(xs,cfp,D)
    X=lg(xs[c])-lg(xs[b])
    require([lg(xs[b])-lg(xs[a]),lg(xs[bp])-lg(xs[ap])]==[1,1], 'same lower height gap')
    require(lg(xs[cp])-lg(xs[bp])==X+1,'epsilon one')
    raw_sign=F(cf[c],2**X);raw_sign2=F(cfp[cp],2**(X+1))
    require(abs(raw_sign)==abs(raw_sign2)==1,'actual primitive divisors one')
    u,up=raw_sign*nn[1],raw_sign2*nnp[1]
    require((nn[2],nn[3],nnp[2],nnp[3])==(X+3,1,X+2,3),'exact actual normalizer contents')
    require(u*2**X==F(9,4)*up*2**(X+1),'actual amplitude matching')
    z=2*xs[b]-xs[a];zp=2*xs[bp]-xs[ap]
    require(zp==F(9,4)*z+F(5,4),'full barycenter transport')
    gap=nn[0]-nnp[0];W=xs[b]-xs[a]
    require(gap==W/(3*2**(X+4)) and gap>0,'nonzero gap projection')
    pair=normalize(xs,{b:1,a:-1},D)[0]
    require(pair<1,'original pair strict in the declared source')
    if K>1000:require(0<gap<2,'close gap in the larger declared source')
    records.append(dict(K=K,E=E,M=M,ell=ell,k=k,labels=[a,b,c],labels2=[ap,bp,cp],
                        X=X,epsilon=1,contents=[nn[2:],nnp[2:]],
                        gap_num_bits=gap.numerator.bit_length(),gap_den_bits=gap.denominator.bit_length(),
                        nonzero=True,close=bool(gap<2),original_pair_strict=True))
print(json.dumps(dict(rotation_points=len(cover),rotation_max_gap=str(maxgap),
                      rotation_bound='101/100',terminal_remainder_checks=boundary_checks,
                      sources=records),indent=2))
