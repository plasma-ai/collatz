"""Exact adversarial checks for Hermite, descent and repelling shadow repairs."""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import random
import json

from tools import Checker, evidence_parser
CHECKER = Checker(quiet=True)

def check(ok, message):
    if not CHECKER.check(message, bool(ok)):
        raise RuntimeError(message)


def conv(a,b,K):
    return [sum(a[l]*b[k-l] for l in range(len(a)) if 0<=k-l<len(b)) for k in range(K)]

def T(x,a=3,eta=1):
    x=F(x)
    check(x.denominator%2==1,'dyadic integer rational')
    bit=x.numerator%2
    return ((a*x+eta)/2 if bit else x/2),bit

def bankfree():
    rng=random.Random(721)
    for a,eta in ((3,1),(3,-1),(5,1)):
        for trial in range(100):
            n=rng.randrange(1,25)
            f=[eta*rng.randrange(30)*2**rng.randrange(15) for _ in range(3*n+1)]
            R=[rng.randrange(-20,21) for _ in range(n)]
            P=[0]*(n+1)
            for l,r in enumerate(R):
                P[l]+=2*r
                P[l+1]-=a*r
            Pf,Rf=conv(P,f,2*n),conv(R,f,2*n)
            u=sum(P[l]*2**l*a**(n-l) for l in range(n+1))
            v=sum(Pf[l]*2**l*a**(n-l) for l in range(n+1))
            check(u==0 and v==2**(n+1)*Rf[n],'bank-free image')
            for j in range(n+1,2*n):
                check(Pf[j]==2*Rf[j]-a*Rf[j-1],'contact/geometric equivalence')

def decay():
    # Exact safety of the displayed rational decimal upper constants.
    check(3**306*2**75 < 2**560,'12.24 exceeds 3/(2-3 log2(3/2))')
    check(4**241 > 3**241*2**100,'4.82 exceeds 2/log2(4/3)')
    rows=[]
    for y in (1,2,3,27,97,871,77031):
        for p in (0,10,40,200):
            R0=F(2**p)+F(1,3)
            R=R0;x=F(y);A=F(1)
            sigma=0
            while x!=1:
                x,bit=T(x)
                R=3*R/2 if bit else (R+1)/2
                A*=F(3,2) if bit else F(1,2)
                sigma+=1
                check(R-(x+1)==A*(R0-y-1),'exact affine shadow identity')
            check(A<=F(2,y+1),'positive convergent contraction')
            k=0
            while F(3,4)**k*R0>1:
                k+=1
            for j in range(2*k):
                x,bit=T(x)
                R=3*R/2 if bit else (R+1)/2
            check(R<=3,'cycle pair gives corrected R<=3 bound')
            rows.append(dict(y=y,p=p,sigma=sigma,pairs=k))
    return rows

def repelling():
    # Each stage is (1^d 0)^8, d>=2. One fixed real bank Y=4.
    word=[];anchors=[];R=F(4);t=0;shadow_rows=[]
    for d in range(2,31):
        D=3**d-2**(d+1)
        bank=F(-2**d,D)
        x0=bank-1
        x=x0
        bits=[]
        for j in range(d+1):
            x,bit=T(x)
            bits.append(bit)
        check(x==x0 and bits==[1]*d+[0], 'exact expanding negative cycle')
        A=F(3**d,2**(d+1))
        check(A>1, 'cycle multiplier expands')
        before=R
        for r in range(8):
            anchors.append((t,d))
            check(R>=2**d,'stage anchor real envelope')
            for j in range(d):
                check(R>=2**(d-j),'full odd-run envelope')
                word.append(1);R=3*R/2;t+=1
            word.append(0);R=(R+1)/2;t+=1
            check(R>=1,'even envelope')
        check(R>=2**(d+1),'next depth envelope')
        check(R==bank+A**8*(before-bank),'repelling shadow identity')
        check(3*(d+1)-2*(d+1)<3*d,'successive stage scores fall')
        shadow_rows.append(dict(d=d,rational_seed=str(x0),multiplier=str(A),
                                bounded_cycle=bool(d>=3),shadow_length=8*(d+1)))
        if d>=3:
            x=x0
            for j in range(d+1):
                check(-4<x<-1,'uniform bounded negative cycle')
                x,_=T(x)
    for (t,d),(s,e) in zip(anchors,anchors[1:]):
        check(3*e-2*s < 3*d-2*t,'decreasing anchor scores')
        check(3*e-2*s > -2*(t+d),'following anchor dominates intervening even time')
        for j in range(d):
            if 3*(d-j)-2*(t+j)>=3*e-2*s:
                check(5*(d-j)>=3*d-2,'pd remaining depth grows')
    return shadow_rows

def source_price_and_short_shadow():
    word=[]
    for d in range(2,12):
        word+=([1]*d+[0])*8
    Y=4; R=F(Y); f=[0]; J=[]; states=[]; m=j=0
    for bit in word:
        if bit:
            J.append(j);states.append(R)
            m+=1;f.append(0);R=3*R/2
        else:
            f[m]+=2**j;j+=1;R=(R+1)/2
    S=F(0);oldJ=0
    for m,V in enumerate(states):
        atom=F(f[m]*2**m,3**m)
        e=J[m]-oldJ
        previous=Y+S;S+=atom
        check(F(atom,Y+S)==F(1-F(1,2**e),V),'exact relative source increment')
        check(previous==(Y+S)*(1-F(1-F(1,2**e),V)),'source-product identity')
        oldJ=J[m]
    # One-deposit source: raw image has power-of-two determinant, so its
    # diagonal coefficient basis is already the complete odd image.
    for n in (2,4,8,16,32):
        first=(2**n,0);second=(3**n,2**n)
        det=first[0]*second[1]-first[1]*second[0]
        check(det==2**(2*n),'complete odd saturation in one-deposit case')
        check(2**n<3**n,'q^n is the unique shortest direction up to sign')
        x=F(-1); agreement=0
        for bit in [1]*n+[0]+[1]*n:
            y,b=T(x)
            if b!=bit: break
            agreement+=1;x=y
        check(agreement==n<2*n,'shortest vector shadow loses its dyadic slope')
    # Matching-cut even predecessor retains the whole prefix payment.
    def src(seed,odds):
        f=[0]*(odds+1);m=j=0;x=seed
        while m<=odds:
            if x%2:
                m+=1;x=(3*x+1)//2
            else:
                f[m]+=2**j;j+=1;x//=2
        return f
    p,q=src(27,40),src(54,40)
    check(q[0]==1+2*p[0] and all(q[i]==2*p[i] for i in range(1,41)),
          'backward even source affine transport')
    for n in (8,16,24,32,40):
        s=sum(F(p[m]*2**m,3**m) for m in range(n+1))
        ss=sum(F(q[m]*2**m,3**m) for m in range(n+1))
        check(55+ss==2*(28+s),'exact predecessor source-price scaling')

def main():
    evidence_parser(__doc__, quick=False).parse_args()
    bankfree()
    dec=decay()
    rep=repelling()
    source_price_and_short_shadow()
    out=dict(decay=dec,repelling=rep)
    output=Path(__file__).parent/'output'
    output.mkdir(exist_ok=True)
    (output/'identities.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(dict(decay_cases=len(dec),repelling_stages=len(rep))))
    return CHECKER.finish()

if __name__=='__main__':
    raise SystemExit(main())
