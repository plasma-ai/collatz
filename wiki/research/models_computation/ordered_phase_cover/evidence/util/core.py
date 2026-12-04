"""Exact full-word arithmetic; every obligation remains active under python -O."""
from fractions import Fraction as F
from math import gcd


def require(ok, message):
    if not ok:
        raise ValueError(message)


def numerators(word, m=3):
    r = len(word)
    require(r > 0 and all(isinstance(a, int) and a > 0 for a in word), 'positive native word')
    D = (1 << sum(word)) - m**r
    power = m**(r - 1)
    c = prefix = 0
    for a in word:
        c += power << prefix
        power //= m
        prefix += a
    C = [c]
    for a in word[:-1]:
        v = m*C[-1]+D
        require(v % (1 << a) == 0, 'exact native numerator recursion')
        C.append(v >> a)
    require(m*C[-1]+D == (1 << word[-1])*C[0], 'native closure at original input one')
    require(gcd(abs(D), 2*m) == 1, 'native radices are conductor units')
    return D, C


def egcd(a,b):
    if not b:
        return a,1,0
    g,s,t = egcd(b,a%b)
    return g,t,s-(a//b)*t


def radix(value, primes=(2,3)):
    v = abs(value)
    require(v != 0, 'radix reduction requires a nonzero value')
    powers=[]
    for p in primes:
        n=0
        while v % p == 0:
            v//=p
            n+=1
        powers.append(n)
    return (*powers,v)


def levels(word):
    r,A=len(word),sum(word)
    require(gcd(r,A)==1, 'coprime level coordinates')
    out=[0]*r
    prefix=0
    for j,a in enumerate(word):
        out[j*A%r]=j*A//r-prefix
        prefix+=a
    return out


def root(r,A,D):
    g,s,t=egcd(r,A)
    require(g==1 and abs(D)>1, 'nontrivial coprime conductor root')
    mod=abs(D)
    Y=pow(pow(2,s,mod)*pow(3,t,mod)%mod,-1,mod)
    require(pow(Y,r,mod)==pow(2,-1,mod) and pow(Y,A,mod)==pow(3,-1,mod), 'full root identities')
    require(gcd(Y-1,mod)==1, 'Abel multiplier is a unit')
    return Y


def shift_poly(poly,j):
    r=len(poly)
    out=[F(0)]*r
    for q,v in enumerate(poly):
        out[(q+j)%r]=v*(F(1,2) if q+j>=r else 1)
    return out


def compression(coeff,A):
    r=len(coeff)
    inv=pow(A,-1,r)
    times=sorted((q*inv%r,F(c)) for q,c in enumerate(coeff) if c)
    require(bool(times),'nonzero spatial polynomial')
    gaps=[((times[(j+1)%len(times)][0]-times[j][0])%r) or r for j in range(len(times))]
    cut=gaps.index(max(gaps))
    start=times[(cut+1)%len(times)][0]
    span=r-max(gaps)
    N=F(0)
    for j,c in times:
        jj=j if j>=start else j+r
        N+=c*3**(span-(jj-start))*2**(jj*A//r-start*A//r)
    return N,start,span


def projected(word,C):
    # Sort dyadic numerators on a common power-of-two scale, without floats.
    r,A=len(word),sum(word)
    h=min(C)
    k=[]
    for c in C:
        n=max(0,c.bit_length()-h.bit_length())
        if c < (h << n):
            n-=1
        require((h << n)<=c<(h << (n+1)),'exact normalized scale')
        k.append(n)
    K=max(k)
    u=[c << (K-n) for c,n in zip(C,k)]
    require(len(set(u))==r,'distinct normalized phases')
    order=sorted(range(r),key=u.__getitem__)
    rank={j:q for q,j in enumerate(order)}
    b=[word[j]+k[(j+1)%r]-k[j] for j in range(r)]
    return k,b,rank


def max_valuation(values,p):
    vals=set(values)
    if len(vals)<2:
        return 0
    def distinct(k):
        mod=p**k
        return len({v%mod for v in vals})==len(vals)
    lo,hi=0,1
    while not distinct(hi):
        lo,hi=hi,2*hi
    while hi-lo>1:
        mid=(lo+hi)//2
        if distinct(mid):
            hi=mid
        else:
            lo=mid
    return lo


def window_check(values,D,factor=1):
    a,b=max_valuation(values,2),max_valuation(values,3)
    bound=factor*D*(1<<a)*3**b
    vals=sorted(values)
    best=None
    zeros=tested=0
    for i,x in enumerate(vals):
        for j in range(i-1,-1,-1):
            delta=x-vals[j]
            if delta>=bound:
                break
            if not delta:
                zeros+=1
                continue
            aa,bb,red=radix(delta)
            require(aa<=a and bb<=b,'proved valuation bounds')
            best=red if best is None else min(best,red)
            tested+=1
    return a,b,best,zeros,tested
