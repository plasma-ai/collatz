"""Exact diagnostic tests, not a global Collatz coverage certificate."""
from .common import OUTPUT, record_check

from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json

ROOT = OUTPUT
checks = 0

def check(ok, why):
    global checks
    checks += 1
    record_check(ok, locals().get('why', locals().get('reason', locals().get('context', 'exact predicate'))))
    if not ok:
        raise AssertionError(why)

def val(n, p):
    if n <= 0:
        raise ValueError(n)
    k = 0
    while n % p == 0:
        k += 1
        n //= p
    return k

def step(n, a=3, c=1):
    return (a*n+c)//2 if n%2 else n//2

def word(n, w, a=3, c=1):
    for x in w:
        check(n%2 == (x == 'O'), ('parity', n, w, x))
        n = step(n,a,c)
    return n

def rank(n):
    check(n > 0 and n%2 == 1, 'rank domain')
    s=val(n+1,3)
    return (n+1)//3**s*2**s

def to_one(n):
    x=n
    odds=0
    path=[x]
    for _ in range(100000):
        if x==1:
            return odds,path
        odds += x%2
        x=step(x)
        path.append(x)
    raise AssertionError(('finite shadow did not terminate in check', n))

def cycles(a,c,starts):
    out=[]
    for n in starts:
        x=n
        seen=[]
        while x not in seen:
            seen.append(x)
            x=step(x,a,c)
            check(len(seen)<1000,'control size')
        check(x==n, ('native control closes at start', a,c,n))
        check(1 not in seen, 'nontrivial control stays alive')
        out.append(seen)
    return out

def cut_leaves(l):
    t,q=3*l+2,2*l+1
    b=5*3**q-7*2**(t-1)
    rows=[(b,0,'')]
    for r in range(t):
        den=2**(t-r)
        out=[]
        for B,k,path in rows:
            out.append((B,k,path+'E'))
            if (B-den//2)%3==0:
                out.append(((B-den//2)//3,k+1,path+'O'))
        rows=out
    found=[(B,k,p) for B,k,p in rows if B==1 and k==q-1]
    check(len(found)>0, ('attached beta-one cut', l))
    return t,q,found[0],len(rows)

def compressed_suffix(l,d,u):
    n=3**d*u
    check((n+5)%2**(3*l+1)==0, ('packet v2',l,d))
    C=(n+5)//2**(3*l+1)
    check(C%2 and 9**l*C%32==31, 'packet guard')
    t,q,leaf,leaves=cut_leaves(l)
    Y=(3**q*n+5*3**q-7*2**(t-1))//2**t
    check(word(n,'OOE'*l+'OE')==Y, 'original forward endpoint')
    x=Y
    for letter in leaf[2]:
        if letter=='E':
            x*=2
        else:
            check(x%3==2,'cut inverse O legality')
            x=(2*x-1)//3
    check(x==3*n+1,'beta-one attached cut')
    # Symbolic EO power; replay bounded values separately below.
    M=4**(d+1)*u+1
    h=2*(d+1)
    check(M==2**h*u+1,'compressed exact reserve state')
    S=val(2**(2*d+1)*u+1,3)
    pi_rank=rank(M)
    x=M
    for e in range(1,S+1):
        check(x%3==2,'consecutive tail legality')
        x=(2*x-1)//3
        check(rank(x)==pi_rank,'one fiber through consecutive O')
    nodes=[(M,h,0,1,'')]
    counts=[]
    reducers=[]
    all_fibers=set()
    for depth in range(1,4):
        nxt=[]
        for m,h,e,b,path in nodes:
            for padding in range(7):
                me=m*2**padding
                if me%3!=2:
                    continue
                hn=h+padding+1
                bn=2**(padding+1)*b-3**e
                en=e+1
                mn=(2*me-1)//3
                check(mn*3**en==2**hn*u+bn, 'fractional numerator identity')
                check(bn%3!=0,'exact denominator persists')
                check(mn%2==1 and mn>0,'literal inverse output')
                s=val(mn+1,3)
                rr=rank(mn)
                FF=2**hn*u+bn+3**en
                check(rr*3**(en+s)==2**s*FF,'canonical rank formula')
                left=(9*2**(hn+s)-8*3**(d+en+s))*u
                right=8*3**(en+s)-9*2**s*(bn+3**en)
                check((9*rr<=8*(n+1))==(left<=right),'rank inequality equivalence')
                # Minimal fiber representative adds s odd letters to the merger.
                total_excess=en+s
                if 9*rr<=8*(n+1):
                    reducers.append({'word':path+'E'*padding+'O',
                                     'excess_with_canonicalization':total_excess,
                                     'source_bits':n.bit_length(),'rank_bits':rr.bit_length()})
                all_fibers.add(rr)
                nxt.append((mn,hn,en,bn,path+'E'*padding+'O'))
        counts.append(len(nxt))
        nodes=nxt
    return {'l':l,'d':d,'u':u,'cut_leaf':leaf,'cut_leaves':leaves,
            'pure_tail_valuation':S,'states_by_excess':counts,
            'distinct_fibers':len(all_fibers),'reducing_certificates':reducers}

def main():
    check(word(2695,'OOOEOEEE')==853,'L5158 head')
    check(word(853,'O'+'E'*6)==20,'L5158 endpoint')
    check(word(7,'OOOEO')==20,'original seven')
    check(4043==2**9*7+459 and 3*2695==2**10*7+917,'fractional calibration')
    for d in range(1,101):
        for u in (1,5,7,11):
            m=3**(d+1)*u+1
            for _ in range(d+1):
                m*=2
                check(m%3==2,'compressed EO literal')
                m=(2*m-1)//3
            check(m==4**(d+1)*u+1,'EO power identity')
            S=val(2**(2*d+1)*u+1,3)
            expected=2**(S+1)*((2**(2*d+1)*u+1)//3**S)
            check(rank(m)==expected,'compressed canonical rank')
            for e in range(1,S+1):
                check(m%3==2,'compressed pure O literal')
                m=(2*m-1)//3
                check(rank(m)==expected,'pure O rank invariant')
        check(val(2**(2*d+1)+1,3)==1+val(2*d+1,3),'elementary valuation')
    finite=[]
    orbit_cache={}
    for E in range(1,13):
        bound=(5*3**E-1)//2**E
        for b in range(1,bound+1):
            if b not in orbit_cache:
                orbit_cache[b]=to_one(b)
        tau=max(orbit_cache[b][0] for b in range(1,bound+1))
        d=tau+1
        while 4**d*2**E<=2**(2*tau+1)*3**(d+E):
            d+=1
        check(4**d*2**E>2**(2*tau+1)*3**(d+E),'excess threshold exact')
        worst=[b for b in range(1,bound+1) if orbit_cache[b][0]==tau]
        finite.append({'excess':E,'shadow_bound':bound,'max_odds_to_one':tau,
                       'd_threshold':d,'maximizers':worst})
    hard=[compressed_suffix(3,5643,1),compressed_suffix(4,50443,1)]
    control={'minus3':cycles(3,-1,[5,17]),'plus5':cycles(5,1,[13,17])}
    small_paths={str(b):orbit_cache[b][1] for b in range(1,17)}
    result={'scope':'Exact finite diagnostics; no global source coverage.',
            'checks':checks,'bounded_excess_thresholds':finite,
            'small_shadow_orbits':small_paths,'compressed_hard_sources':hard,
            'native_controls':control}
    (ROOT/'calibration.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'checks':checks,'thresholds':finite,'hard_sources':hard,
                      'control_cycle_lengths':{k:[len(c) for c in cs] for k,cs in control.items()}},indent=2))

if __name__=='__main__':
    main()
