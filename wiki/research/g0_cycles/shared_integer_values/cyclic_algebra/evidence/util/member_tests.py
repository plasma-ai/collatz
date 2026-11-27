"""Exact first tests of additive closure-relation remainders.

All objects are in Z[1/6][a], a^n=base. Multiplication by a and
a-1 has norm supported on 2 and 3 for base=2 or 3. Polynomial
remainders modulo lead*a^s-constant are literal additive members.
Only a nonzero norm whose prime-to-six part is below |D| is a certificate.
Discovery is finite and makes no assertion of uniform coverage.
"""
from fractions import Fraction
from math import gcd
import json
import sys
import time

import flint

from common import capped_words, word_data, dvec, rotate_capped, cycle_values


def core(n):
    n = abs(int(n))
    for p in (2, 3):
        while n and n % p == 0:
            n //= p
    return n


def red(terms, n, base):
    out = [0] * n
    for exponent, c in terms:
        q, r = divmod(exponent, n)
        if q < 0:
            raise ValueError("clear negative exponents first")
        out[r] += c * base**q
    return out


def shift(v, base):
    return [base * v[-1]] + v[:-1]


def norm(v, modulus):
    return core(modulus.resultant(flint.fmpz_poly(list(v))))


def canonical(w, dual=False):
    k, e, _, d, _ = word_data(w)
    ds = dvec(w)
    n, base = (e, 3) if dual else (k, 2)
    dm = max(ds)
    v = red(((dm-dj, 1) for dj in ds), n, base)
    # multiply by a-1, a unit after inverting 6
    sv = shift(v, base)
    return [x-y for x,y in zip(sv,v)]


def remainder(v, s, lead, constant):
    """Clear lead powers from the polynomial remainder; lead is 1,2 or4."""
    h = (len(v)-1)//s
    out = [0]*s
    for i,c in enumerate(v):
        q,r = divmod(i,s)
        out[r] += c * constant**q * lead**(h-q)
    return out


def candidates(w, dual=False, all_shifts=True):
    k,e,_,d,c = word_data(w)
    if gcd(k,e)!=1:
        raise ValueError("the alpha field does not encode full closure")
    if dual:
        n, base, s, lead, constant = e,3,k,1,2
    else:
        n, base, s, lead, constant = k,2,e%k,2**(e//k),3
    f = flint.fmpz_poly([-base]+[0]*(n-1)+[1])
    v = canonical(w,dual)
    best = norm(v,f)
    witness = {"type":"canonical", "norm":best}
    for shift_index in range(n if all_shifts else 1):
        rv = remainder(v,s,lead,constant)
        rn = norm(rv,f)
        if rn and rn < best:
            best=rn
            witness={"type":"remainder", "shift":shift_index,
                     "polynomial":rv, "norm":rn, "dual":dual}
        v=shift(v,base)
    return best,witness


def cell(k,e,limit=None,dual=False):
    d=2**e-3**k
    modulus=flint.fmpz_poly([-2]+[0]*(k-1)+[1])
    counts={"words":0,"raw_pass":0,"new_pass":0,"fail":0}
    failures=[]
    first_repair=None
    start=time.monotonic()
    for w in capped_words(k,e):
        counts["words"]+=1
        raw=norm(canonical(w),modulus)
        if raw<d:
            counts["raw_pass"]+=1
        else:
            best,wit=candidates(w,dual=dual)
            if best<d:
                counts["new_pass"]+=1
                if first_repair is None:
                    first_repair={"word":w,"raw":raw,"best":best,"witness":wit}
            else:
                counts["fail"]+=1
                if len(failures)<3:
                    failures.append({"word":w,"raw":raw,"best":best,
                                     "gcd":gcd(d,word_data(w)[4]),"witness":wit})
        if limit and counts["words"]>=limit:
            break
    return {"K":k,"E":e,"D":d,"dual":dual,"counts":counts,
            "first_repair":first_repair,"first_failures":failures,
            "seconds":round(time.monotonic()-start,2)}


if __name__=="__main__":
    import argparse
    parser=argparse.ArgumentParser()
    parser.add_argument("--dual",action="store_true")
    parser.add_argument("--cells",nargs="+",default=["11,19","13,22","14,23"])
    parser.add_argument("--limit",type=int)
    args=parser.parse_args()
    for pair in args.cells:
        k,e=map(int,pair.split(","))
        print(json.dumps(cell(k,e,args.limit,args.dual)),flush=True)
