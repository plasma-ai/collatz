"""Exact local word arithmetic; no state or imported experiment output."""
from fractions import Fraction


def word_data(w,m=3):
    k=len(w);e=sum(w);prefix=[0]
    for a in w:prefix.append(prefix[-1]+a)
    d=2**e-m**k
    c=sum(m**(k-1-j)*2**prefix[j] for j in range(k))
    return k,e,prefix,d,c


def dvec(w):
    k,e,prefix,_,_=word_data(w)
    return [j*e-k*prefix[j] for j in range(k)]


def rotate_capped(w):
    k,e,prefix,_,_=word_data(w)
    at=max(range(k),key=lambda j:k*prefix[j]-j*e)
    return tuple(w[at:])+tuple(w[:at])


def cycle_values(w,m=3,c=1):
    _,_,_,d,n=word_data(w,m)
    x=Fraction(c*n,d);out=[]
    for a in w:
        out.append(x);x=(m*x+c)/2**a
    if x!=out[0]:raise RuntimeError("closure identity")
    return out


def capped_words(k,e):
    caps=[j*e//k for j in range(k+1)]
    w=[]
    def rec(j,total):
        if j==k:
            if total==e:yield tuple(w)
            return
        for a in range(1,min(caps[j+1],e-(k-j-1))-total+1):
            w.append(a)
            yield from rec(j+1,total+a)
            w.pop()
    yield from rec(0,0)
