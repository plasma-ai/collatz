"""Integer certificate for the phase-aligned Gaussian. Run with Python 3.10+."""
from fractions import Fraction as F
from math import factorial as fac, isqrt
from means9 import make
assert __debug__
Q=20000
T=180
S=10**18
C=10**9
def constants():
    u=F(58892,1000000)+F(1,882)
    assert sum(u**j/fac(j) for j in range(6))+2*u**6/fac(6)<F(1062,1000)
    assert 941*1062<10**6
    assert 441*F(58892,2000000)<13
    assert (1+F(2*T+1,882))*F(8,10)>F(1062,1000)
    # Alternating exponential bounds for exp(-t*t/882), computed by Horner.
    W=[]
    for i in range(T+1):
        n,d=1,1
        for j in range(160,0,-1):
            d*=882*j
            n=d-n*i*i
        h=n*S//d
        assert (h-1)*882**161*fac(161)<=S*(n*882*161-i**322)
        W.append((max(0,h-1),h+1))
    def atan(q):
        return sum(F((-1)**j,(2*j+1)*q**(2*j+1)) for j in range(16))
    pi=F(3141592653589793,10**15)
    p=16*atan(5)-4*atan(239)
    assert pi<p-F(4,33*239**33) and p+F(16,33*5**33)<pi+F(1,10**15)
    assert F(4,8)*(F(31416,10000)*T/Q)**2<F(410,10**6)
    assert (F(2*31416,10000*160)**2)/8<F(200,10**6)
    assert 1-F(31416,10000*32)**2/2>F(995,1000)
    # Cosine on [-pi,pi]. An upper Taylor sum with 1 unit for the angle error.
    D=[]
    for i in range(Q//2+1):
        a,b=2*i*pi.numerator,Q*pi.denominator
        n,d=1,1
        for j in range(12,0,-1):
            d*=b*b*(2*j)*(2*j-1)
            n=d-n*a*a
        D.append(n*C//d+2)
    return W,D+D[-2:0:-1]
def scan(W,D):
    A,_=make()
    assert A[552]<=15000000 and A[551]>15000000
    assert Q%160==0 and len(D)==Q
    def test(j,p,h):
        # Upper support in direction p for grid frequency j, target h/C.
        # For the pair the cosine table was shifted a half-turn in p.
        R=L=10*W[T][1]*C
        for i in range(T,0,-1):
            a=D[(i*j+p)%Q]-h
            b=D[(p-i*j)%Q]-h
            l,r=W[i]
            R=((1062 if R>0 else 941)*R+999)//1000+a*(r if a>0 else l)
            L=((1062 if L>0 else 941)*L+999)//1000+b*(r if b>0 else l)
        v=D[p]-h
        return ((1062 if R>0 else 941)*R+999)//1000+((1062 if L>0 else 941)*L+999)//1000+v*W[0][v>0]
    best=(-10**40,)
    for j in range(139):
        for p in range(Q//2,Q//2+Q//10+1,Q//160):
            best=max(best,(test(j,p,244390000),j,p))
    print("pair worst upper residual, frequency, direction",*best,flush=True)
    assert best[0]<0
    assert F(245,1000)+F(8,10)-F(3,280)*F(29,10)>0
    assert (F(245,1000)+F(8,10)-F(3,280)*F(29,10))**2<4*(F(2,5)*F(245,1000)+F(4,25))
    assert 29*10+192*13<2800
    best=(-10**40,)
    for j in range(138,Q//2+1):
        # Invert G at 1.92 times the smallest endpoint allowance.
        fee=A[min(4*j+4,40000)]
        z=F(3*192*fee,280*100*10**6)
        h=int(C*z)+isqrt(int(C*C*F(8,5)*z))
        target=h*995//1000-410000
        for p in range(0,Q//2+1,Q//32):
            out=test(j,p,target)
            best=max(best,(out,j,p))
            assert out<0,(out,j,p,h)
    print("other worst upper residual, frequency, direction",*best)
    print("PASS",139*17,"pair tests and",17*(Q//2+1-138),"other tests")
if __name__=="__main__":scan(*constants())
