"""Fixed-point mixed-radix DFT for the wide case, with rounded twiddles."""
from pathlib import Path
from math import isqrt, factorial, gcd
from fractions import Fraction as F
import struct
assert __debug__
Q=10**12
S=10**9
pi=3141592653589793
def atan(q):
    return sum(F((-1)**j,(2*j+1)*q**(2*j+1)) for j in range(16))
p=16*atan(5)-4*atan(239)
assert F(pi,10**15)<p-F(4,33*239**33) and p+F(16,33*5**33)<F(pi+1,10**15)
assert F(31416,10000)**26/factorial(26)<F(1,10**13)
def roots(n):
    assert n%4==0
    c=[]
    for i in range(n//2+1):
        a,b=2*i*pi,n*10**15
        x=d=1
        for j in range(12,0,-1):
            d*=b*b*(2*j)*(2*j-1)
            x=d-x*a*a
        c.append(x*Q//d)
    return c+c[-2:0:-1]
def load(name):
    return list(map(int,Path(name+'.txt').read_text().split()))
def dft(w):
    n=len(w)
    c=roots(n*4)
    def go(v,step):
        N=len(v)
        if N==1:return [(v[0]*S,0)],0
        r=next(k for k in range(2,N+1) if N%k==0)
        m=N//r
        z=[];err=0
        for a in range(r):
            L,e=go(v[a::r],step*r)
            err+=e;z.append(L)
        out=[]
        for j in range(N):
            x=y=0
            for a in range(r):
                t=j*a*step%n
                u,b=z[a][j%m]
                x+=c[4*t]*u-c[(n-4*t)%(4*n)]*b
                y+=c[4*t]*b+c[(n-4*t)%(4*n)]*u
            out.append((x//Q,y//Q))
        return out,err+2+(3*(sum(v)*S+err)+Q-1)//Q
    L,err=go(w,1)
    mass=sum(w)
    assert err<mass and mass>0 and min(w)>=0
    X=[(x//mass,y//mass) for x,y in L]
    return X
def save():
    table=roots(80000)
    Path('cosM.bin').write_bytes(struct.pack('<80000q',*table))
    for m,B in [(4,100800),(12,10080)]:
        for s in (1,3):
            weights=load(f'w{m}-{s}')
            assert len(weights)==B//8 and all(not v or gcd(8*i+s,m)==1 for i,v in enumerate(weights))
            W=[0]*B
            W[s::8]=weights
            for n in (B,11,13,17,19,23):
                w=W if n==B else load(f'r{m}-{s}-{n}')
                assert len(w)==n and min(w)>=0 and 1<=sum(w)<2*S
                Z=dft(w)
                flat=[v for x,y in Z for v in (x,y,min(S,isqrt(x*x+y*y)+4))]
                assert max(map(abs,flat))<=S+3
                Path(f'dft-{m}-{s}-{n}.bin').write_bytes(struct.pack('<'+str(3*n)+'i',*flat))
                print(m,s,n,sum(w),max(v[0] for v in Z),flush=True)
    print("PASS")
if __name__=='__main__':save()
