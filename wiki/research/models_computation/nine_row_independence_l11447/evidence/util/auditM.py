"""Second calculation. Numerical DFT diagnostic, exact order enumeration and residue check."""
from math import prod, gcd, tau
from cmath import exp
from pathlib import Path
from functools import lru_cache
import struct
from signK import A
assert __debug__
primes=[2,3,5,7,11,13,17,19,23]
S=10**9
def read(n):
    return [int(a) for a in Path(n+'.txt').read_text().split()]
def orders(C):
    # Build the exponent choices directly, charging factors beyond C against 61.
    R=[(1,1)]
    for p in primes:
        v=C
        while v%p==0:v//=p
        q=C//v
        out=[]
        for n,t in R:
            z=1
            while z*t<=61*q:
                out.append((n*z,t*max(1,z//q)))
                z*=p
        R=out
    assert all(n//gcd(C,n)==t for n,t in R)
    return R
@lru_cache(None)
def circle(n):
    return [exp(1j*tau*i/n) for i in range(n)]
def fft(w):
    # Decimation in frequency. Unlike fourM the intermediate arrays are complex floats.
    n=len(w)
    if n==1:return w
    r=next(p for p in reversed(primes) if n%p==0)
    m=n//r
    c=circle(n);z=[0j]*n
    for k in range(r):
        tmp=[sum(w[j+i*m]*c[k*i*m%n] for i in range(r))*c[j*k%n] for j in range(m)]
        z[k::r]=fft(tmp)
    return z
def run(m,s):
    b=100800 if m==4 else 10080
    mods=[b]+primes[4:]
    R=orders(prod(mods))
    poly=list(map(abs,read('poly')))
    laws={}
    errors=[]
    spectra={}
    for p in mods:
        if p==b:
            w=[0]*b
            w[s::8]=read(f'w{m}-{s}')
        else:w=read(f'r{m}-{s}-{p}')
        laws[p]=w
        mass0=sum(w);Z=fft([x/mass0 for x in w])
        dat=struct.iter_unpack('<iii',Path(f'dft-{m}-{s}-{p}.bin').read_bytes())
        for i,(x,y,a) in enumerate(dat):
            errors.append(abs(complex(x,y)-Z[i]*S))
            assert abs(Z[i])*S<=a+0.0001
            e=p//gcd(i,p)
            spectra[e]=max(spectra.get(e,0),a)
    assert len(errors)==sum(mods) and max(errors)<3
    @lru_cache(None)
    def ampl(k):
        return prod(spectra[gcd(k,p)] for p in mods)
    @lru_cache(None)
    def hit(k):
        return prod(sum(v[::gcd(p,k)]) for p,v in laws.items())
    mass=prod(sum(v) for v in laws.values())
    fall=read(f'orders-{m}-{s}')
    assert len(fall)==len(set(fall))
    removed=set(fall)
    dftden=S**len(mods)
    acc=0;paircount=0;exactpeak=0
    for n,t in R:
        if n not in removed:
            # Unrounded multiplication of integer upper bounds and exact collision mass.
            k=n//t
            v0=poly[0]*dftden+sum(poly[i]*ampl(n//gcd(i,n)) for i in range(t,len(poly),t))
            assert 9*(v0*mass*t+13*hit(k)*dftden*S)<7*S*dftden*mass*t
            acc+=1
        else:
            removed.remove(n)
            if n<2*m:continue
            # Project each local law to the divisor shared with n. Walk phase residues,
            # pulling back by the inverse numerator instead of pushing weights forward.
            parts=[]
            for p,w in laws.items():
                h=gcd(n,p)
                if h>1:parts.append([sum(w[i::h]) for i in range(h)])
            weight=[prod(v[i%len(v)] for v in parts) for i in range(n)]
            den=sum(weight)
            fees=[28000000]+[A[(80000*min(i,n-i))//n] for i in range(1,n)]
            for u in range(1,1+n//(2*m)):
                if gcd(n,u)!=1:continue
                inv=pow(u,-1,n)
                x=sum(f*weight[i*inv%n] for i,f in enumerate(fees))
                assert 9*x<7000000*den
                exactpeak=max(exactpeak,-(-x//den))
                paircount+=1
    assert not removed
    print(m,s,'spectrum entries',len(errors),'orders',len(R),'by polynomial',acc,'direct gaps',paircount,'peak ppm',exactpeak,flush=True)
if __name__=='__main__':
    for m in (4,12):
        for s in (1,3):run(m,s)
    print("PASS")
