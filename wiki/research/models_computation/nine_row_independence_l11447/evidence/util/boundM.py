"""Integer Fourier bound, grouped by reduced order and the order of each harmonic."""
from math import gcd
from fourM import load
from pathlib import Path
import struct
from math import prod
assert __debug__
S=10**9
A=list(map(abs,load('poly')))
def bound(m,s):
    B=100800 if m==4 else 10080
    peaks={};zero={}
    def init(n,w):
        raw=Path(f'dft-{m}-{s}-{n}.bin').read_bytes()
        mags=struct.unpack('<'+'i'*3*n,raw)[2::3]
        V={}
        for j,a in enumerate(mags):
            g=n//gcd(n,j)
            V[g]=max(V.get(g,0),a)
        mass=sum(w)
        for g in V:
            if g>1 or n==B:
                peaks[g]=V[g]
                zero[g]=-(-sum(w[::g])*S//mass)
        return sorted(V)
    w=[0]*B;w[s::8]=load(f'w{m}-{s}')
    G=init(B,w)
    P=[11,13,17,19,23]
    for p in P:init(p,load(f'r{m}-{s}-{p}'))
    # Extend the functions multiplicatively to all divisors of the combined modulus.
    D=G[:]
    for p in P:
        for g in D:
            peaks[g*p]=-(-peaks[g]*peaks[p]//S)
            zero[g*p]=-(-zero[g]*zero[p]//S)
        D=D+[g*p for g in D]
    C=B*prod(P)
    assert len(D)==len(set(D)) and D[-1]==C and all(C%a==0 for a in D)
    bad=[];count=0;best=(0,0)
    for d in D:
        v=[peaks[d//gcd(d,j)] for j in range(1,513)]
        for t in range(1,62):
            z=t
            while gcd(z,d)>1:z//=gcd(z,d)
            if z!=1 or gcd(t,D[-1]//d)>1:continue
            assert gcd(d*t,C)==d
            count+=1
            fee=A[0]+13*(-(-zero[d]//t))-(-sum(a*b for a,b in zip(A[t::t],v))//S)
            if fee*9>=7*S:bad.append(d*t)
            else:best=max(best,(fee,d*t))
    print(m,s,'orders',count,'fallback',len(bad),'largest',max(bad),'spectral peak (billionths, N)',best,flush=True)
    Path(f'orders-{m}-{s}.txt').write_text(''.join(str(k)+'\n' for k in sorted(bad)))
if __name__=='__main__':
    for m in (4,12):
        for s in (1,3):bound(m,s)
