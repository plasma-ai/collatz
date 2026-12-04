"""Exact first tests for balanced native carry counts and interval recursion.

Balanced words here are NOT asserted to pass the guarded first-block core.
The population bound is a count and information test, not HIGH or descent.
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
from math import comb
from pathlib import Path
import json

OUT=Path(__file__).resolve().parents[1]/'output'

def need(b,s):
    if not b:
        raise AssertionError(s)

def carry(word,a=3):
    C=k=0
    for i,b in enumerate(word):
        if b:
            C=a*C+(1<<i);k+=1
    return C,k

def source(word,a=3,s=1):
    h=len(word);C,k=carry(word,a)
    return (1<<h)+(-s*C*pow(a**k,-1,1<<h))%(1<<h)

def replay(x,h,a=3,s=1):
    n=x;out=[]
    for _ in range(h):
        b=n&1;out.append(b);n=(a*n+s)//2 if b else n//2
    return out,n

def crit(h,a=3):
    k=0
    while a**k<(1<<h):
        k+=1
    return k

def balanced(word,a=3):
    j=0
    for i,b in enumerate(word,1):
        j+=b
        if a**j<(1<<i):
            return False
    return True

def rotate_min(word,a=3):
    j=0;low=F(1);cut=0
    for i,b in enumerate(word[:-1],1):
        j+=b;q=F(a**j,1<<i)
        if q<low:
            low=q;cut=i
    return word[cut:]+word[:cut]

def balanced_count(h,k,a=3):
    row={0:1}
    for i in range(1,h+1):
        new={}
        for j,n in row.items():
            for b in (0,1):
                jj=j+b
                if jj<=k and jj+h-i>=k and a**jj>=(1<<i):
                    new[jj]=new.get(jj,0)+n
        row=new
    return row.get(k,0)

@lru_cache(None)
def count_interval(M,e,L,U,a=3):
    if L>U or e<0 or e>M:
        return 0
    if e==0:
        return int(L<=0<=U)
    cmin=(a**e-2**e)//(a-2)
    cmax=cmin*(1<<(M-e))
    if U<cmin or L>cmax:
        return 0
    if L<=cmin and cmax<=U:
        return comb(M,e)
    shift=a**(e-1)
    return count_interval(M-1,e,(L+1)//2,U//2,a)+count_interval(M-1,e-1,(L-shift+1)//2,(U-shift)//2,a)

def small():
    checks=0
    for a in (3,5):
        for h in range(3,15):
            k=crit(h,a);n=0
            for places in combinations(range(h),k):
                w=[int(i in places) for i in range(h)]
                need(balanced(rotate_min(w,a),a),'rotation has noncontracting prefixes')
                if not balanced(w,a):
                    continue
                n+=1;C,_=carry(w,a);alpha=F(a**k,1<<h)
                need(F(C,1<<h)<=alpha*k/a,'balanced carry bound')
                for s in (1,-1):
                    x=source(w,a,s);got,z=replay(x,h,a,s)
                    need(got==w and (z<<h)==a**k*x+s*C,'one positive native source per word')
                checks+=1
            need(n==balanced_count(h,k,a),'exact balanced-word dynamic program')
            need(n*h>=comb(h,k),'rotation count lower bound')
        for M in range(2,11):
            for e in range(M+1):
                Cs=[]
                for places in combinations(range(M),e):
                    Cs.append(carry([int(i in places) for i in range(M)],a)[0])
                need(len(set(Cs))==comb(M,e),'disjoint carry recursion')
                for lo in range(0,max(Cs)+2,max(1,(max(Cs)+1)//19)):
                    hi=lo+max(1,(max(Cs)+1)//13)
                    need(count_interval(M,e,lo,hi,a)==sum(lo<=c<=hi for c in Cs),'integer interval transfer')
    return checks

def large():
    need(3**12>2**19,'critical density below 12/19')
    need(20**100>2**93*13**65*7**35,'entropy H(13/20)>93/100')
    rows=[]
    for h in (71,100,200,500,1000,2000):
        k=crit(h);N=balanced_count(h,k);ell=4;m=8
        S=6*(h+1)*(2*h+3)*(2**ell)*(h*2**(ell+m)+1)
        big=(N+S-1)//S
        bound=F(27,10)*(1<<(h-1))*F(29,30)**(2*h)
        need(N*h>=comb(h,k),'unbounded-class finite count check')
        row=dict(h=h,k=k,balanced_count=str(N),state_count_upper=S,
            largest_unconditional_cell_lower=str(big),
            count_exceeds_HIGH_plus_reference_envelope=(big>bound))
        rows.append(row)
    return rows

if __name__=='__main__':
    out=dict(small_native_checks=small(),large=large(),
        caveat='Balanced-word count is not conditioned on A_h or on F>0; no HIGH refutation follows.')
    (OUT/'carry_count.json').write_text(json.dumps(out,indent=2))
    print(json.dumps(dict(small_native_checks=out['small_native_checks'],
        large=[(r['h'],r['k'],r['state_count_upper'],r['count_exceeds_HIGH_plus_reference_envelope']) for r in out['large']])) )
