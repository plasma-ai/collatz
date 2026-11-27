"""Change the closure lattice basis before taking the norm.

For coprime u,v and n=u*K+v*E>0, use t^n=2^u3^v.
A complementary unimodular row supplies a closure binomial of norm
prime-to-six part D. Norms here are computed exactly by resultants.
"""
from fractions import Fraction as F
from math import gcd
import json
import sys
import time
import flint
from member_tests import core, word_data, dvec, capped_words, canonical, norm

PAIRS=[(1,0),(0,1),(-1,1),(2,-1),(-3,2),(5,-3),(-8,5)]


def field(k,e,u,v):
    n=u*k+v*e
    if n<0:
        n=-n;u=-u;v=-v
    if not n or gcd(u,v)!=1:
        return None
    base=F(2)**u*F(3)**v
    a,b=base.numerator,base.denominator
    return n,a,b,flint.fmpz_poly([-a]+[0]*(n-1)+[b])


def coeffs(w,n,a,b):
    ds=dvec(w);dm=max(ds)
    h=max((dm-dj)//n for dj in ds)
    out=[0]*n
    for dj in ds:
        q,r=divmod(dm-dj,n)
        out[r]+=a**q*b**(h-q)
    return out


def norm_at(w,fd):
    n,a,b,f=fd
    return norm(coeffs(w,n,a,b),f)


def cell(k,e,limit=None):
    d=2**e-3**k
    fields=[(pair,field(k,e,*pair)) for pair in PAIRS]
    fields=[(pair,fd) for pair,fd in fields if fd is not None]
    counts={str(pair):0 for pair,fd in fields}
    repairs={str(pair):0 for pair,fd in fields}
    count=0;rawfail=0;fails=0;first=[];examples={}
    start=time.monotonic()
    for w in capped_words(k,e):
        count+=1
        raw=norm_at(w,fields[0][1])
        if 0<raw<d:
            counts[str(PAIRS[0])]+=1
        else:
            rawfail+=1
        best=raw
        ns={str(PAIRS[0]):raw}
        for pair,fd in fields[1:]:
            val=norm_at(w,fd);ns[str(pair)]=val
            best=min(best,val)
            if 0<val<d:
                counts[str(pair)]+=1
                if raw>=d:
                    repairs[str(pair)]+=1
                    examples.setdefault(str(pair),{"word":w,"norms":dict(ns)})
        if not 0<best<d:
            fails+=1
            if len(first)<3:
                first.append({"word":w,"norms":ns,"gcd":gcd(word_data(w)[4],d)})
        if limit and count>=limit:
            break
    return {"K":k,"E":e,"D":d,"words":count,"raw_fail":rawfail,
            "covered_by":counts,"repairs":repairs,"all_fail":fails,
            "first_failures":first,"examples":examples,
            "seconds":round(time.monotonic()-start,3)}


if __name__=="__main__":
    for pair in sys.argv[1:]:
        k,e=map(int,pair.split(","))
        print(json.dumps(cell(k,e)),flush=True)
