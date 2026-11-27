"""Exact native-word and rational arithmetic for the retained finite-height proof."""
from fractions import Fraction
from pathlib import Path
import json

A=3**14
N=2**22
D=A-N
BS=(6867833,6886265)
DELTA=BS[1]-BS[0]
VS=('OOOOOOOOOOOOEOEEEEEEEO','OOOOOOOOOOOEOOEEEEEEEO')
WS=('EEOOOOOOOOOOEEEOOOEOEE','EEOOOOOOOOOEEOOEOOEOEE')

from tools import Checker
CHECKER=Checker(quiet=True)

def require(cond,msg):
    if not CHECKER.check(msg,bool(cond)): raise ValueError(msg)

def vp(n,p=2):
    require(n!=0,'nonzero valuation')
    ans=0
    while n%p==0: n//=p;ans+=1
    return ans

def vfrac(x,p=2): return vp(x.numerator,p)-vp(x.denominator,p)

def rho(n):
    require(n>0,'rank positivity')
    n//=2**vp(n)
    k=vp(n+1,3)
    return 2**k*((n+1)//3**k)

def T(n): return (3*n+1)//2 if n%2 else n//2

def affine(word):
    a,b=1,0
    for k,ch in enumerate(word):
        if ch=='O': a*=3;b=3*b+2**k
        else: require(ch=='E','alphabet')
    return a,b,2**len(word)

def replay(n,word):
    require(n>0,'positive replay')
    out=[n]
    for ch in word:
        require((ch=='O')==bool(n%2),'literal guard')
        n=T(n);out.append(n)
    return out

def actual(n,L):
    out=[n];word=''
    for _ in range(L):
        word+='O' if n%2 else 'E';n=T(n);out.append(n)
    return word,out

def beta(m): return Fraction(-A*(D*m+BS[0]),DELTA*D)

def polyval(cs,x):
    out=Fraction(0)
    for c in reversed(cs): out=out*x+c
    return out

def return_path(m,bits):
    states=[m]
    upper=3*m-1
    for bit in bits:
        n,rem=divmod(A*m+BS[bit],N)
        require(rem==0,'return recurrence integral')
        require(replay(m,VS[bit])[-1]==n,'driver literal')
        upper=replay(upper,WS[bit])[-1]
        require(upper==3*n-1,'upper literal return')
        m=n;states.append(m)
    return states

def make_pair(bits,terminal=None,i=10):
    # Native driver cylinder, then original exact ternary reserve.
    m0,mod=0,1
    for bit in reversed(bits):
        m0=((N*m0-BS[bit])*pow(A,-1,N*mod))%(N*mod)
        mod*=N
    if terminal is not None:
        # Build with terminal guard and omit its actual step from the returned trace.
        return make_pair(list(bits)+[terminal],i=i)
    ternary=3**(i+1)
    target=31*pow(64,-1,ternary)%ternary
    k=(target-m0)*pow(mod,-1,ternary)%ternary
    m=m0+k*mod
    step=mod*ternary
    while m<=0 or vp(64*m-31,3)!=i+1: m+=step
    w=(64*m-31)//ternary
    R=2**i*w;U=3**i*w
    require(R>0 and R%2==0 and R%3 and w%2,'canonical original')
    require(U%64==11 and (3*U+31)//64==m,'overlap original')
    require(replay(U-1,'EOEEEO')[-1]==3*m-1,'native original overlap')
    require(replay(U//9-1,'EOEOOE')[-1]==m,'native quarter overlap')
    states=return_path(m,bits)
    return {'i':i,'w':w,'R':R,'U':U,'m':m,'bits':list(bits),'states':states}



def json_write(name,data):
    out=Path(__file__).resolve().parents[1]/"output"
    out.mkdir(exist_ok=True)
    (out/name).write_text(json.dumps(data,indent=2,default=str)+"\n")
