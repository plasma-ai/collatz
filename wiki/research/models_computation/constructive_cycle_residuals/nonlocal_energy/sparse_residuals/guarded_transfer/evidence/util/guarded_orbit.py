"""Exact guarded affine families; truncated searches never prove absence.

For U odd, V nonzero even prime to p, D odd prime to 2p, all values
U+tV are odd and nonzero. The minimum {2,p}-norm of (U+tV)/D, over
every integer t, is the minimum centered residue of U*p**(-j) modulo
abs(V), divided by D. This module retains an actual coefficient t.
"""

from common import ASSETS, LOCAL_WORD, OUTPUT, require
import argparse
import itertools
import json
import math
import os
import sys
import time
from pathlib import Path

from balanced import add, cost, dot
from source import source, norm_num

sys.set_int_max_str_digits(0)
ROOT = OUTPUT


def vp(n, p):
    require((n), 'guarded_orbit: 25')
    n = abs(n)
    if p == 2:
        return (n & -n).bit_length() - 1
    a = 0
    while n % p == 0:
        a += 1
        n //= p
    return a


def centered(n, modulus):
    r = n % modulus
    return r if 2*r <= modulus else r-modulus


def orbit(U, V, D, p=3, limit=100000, stop=True):
    """Use division with a centered digit, never a long modular product."""
    require((U % 2 and V % 2 == 0 and V and V % p), 'guarded_orbit: 43')
    require((D > 0 and D % 2 and D % p), 'guarded_orbit: 44')
    M = abs(V)
    h0 = h = centered(U, M)
    best = abs(h)
    best_h = h
    best_j = 0
    digits = []
    complete = False
    for j in range(limit+1):
        require((h % 2 and 2*abs(h) <= M), 'guarded_orbit: 53')
        if abs(h) < best:
            best, best_h, best_j = abs(h), h, j
        if stop and abs(h) < D:
            best, best_h, best_j = abs(h), h, j
            break
        digit = (-h * pow(M, -1, p)) % p
        if 2*digit > p:
            digit -= p
        require(((h+digit*M) % p == 0), 'guarded_orbit: 62')
        h = (h+digit*M)//p
        if len(digits) < 100:
            digits.append(digit)
        if h in (h0, -h0):
            complete = True
            break
    t, rem = divmod(p**best_j * best_h-U, V)
    require((rem == 0 and U+t*V == p**best_j*best_h), 'guarded_orbit: 70')
    require((U+t*V), 'guarded_orbit: 71')
    norm = norm_num(U+t*V, p=p, even=True)
    require((norm <= best), 'guarded_orbit: 73')
    if complete:
        require((best % p), 'guarded_orbit: 75')
        require((norm == best), 'guarded_orbit: 76')
    return dict(exists=norm < D, complete=complete, steps=j,
                best_j=best_j, best_h=best_h, t=t, norm_numerator=norm,
                digits=digits)


def native_unit(w, p, c):
    i = min(range(len(w)), key=w.__getitem__)
    return add((c, {i:-p}), (c, {(i+1)%len(w):1<<w[i]}))


def coordinate_family(w, p=3, c=1, count=80, limit=10000, require_band=False):
    D, ns, labels = source(w,p,c)
    u = native_unit(w,p,c)
    require((dot(u,ns)==D), 'guarded_orbit: 90')
    searched=[]
    for i in sorted(range(len(ns)),key=ns.__getitem__)[:count]:
        for shift in (-1,1):
            B=ns[i]-shift*D
            if not B:
                searched.append(dict(label=labels[i],shift=shift,zero=True))
                continue
            b,s=vp(B,2),vp(B,p)
            require((b>=1), 'guarded_orbit: 99')
            scale=2**(b-1)*p**s
            V=B//scale
            r=orbit(D,V,D,p,limit)
            t=r['t']
            v=add((scale-shift*t,u),(t,{i:1}))
            N=dot(v,ns)
            require((N==scale*(D+t*V) and N), 'guarded_orbit: 106')
            require((norm_num(N,p,even=True)==r['norm_numerator']), 'guarded_orbit: 107')
            rr=dict(label=labels[i],shift=shift,b=b,s=s,
                    exists=r['exists'],complete=r['complete'],steps=r['steps'],
                    best_j=r['best_j'],norm=r['norm_numerator']/D,
                    mass=cost(v)['mass'],height=cost(v)['height'],
                    support=len(v))
            searched.append(rr)
            if r['exists'] and (not require_band or abs(r['best_h'])<D):
                return dict(exists=True,p=p,c=c,K=len(w),A=sum(w),
                            tested=len(searched),label=labels[i],shift=shift,
                            b=b,s=s,scale=str(scale),j=r['best_j'],
                            t=str(t),norm=r['norm_numerator']/D,
                            norm_numerator=str(r['norm_numerator']),
                            original_D=str(D),terms=[(str(z),labels[k]) for k,z in v.items()],
                            cost={k:str(z) for k,z in cost(v).items()},
                            mass_bound=str(abs(t)+(scale+abs(t))*cost(u)['mass']),
                            trace=searched)
    return dict(exists=False,p=p,c=c,K=len(w),A=sum(w),tested=len(searched),
                all_complete=all(z.get('zero') or z['complete'] for z in searched),
                trace=searched)


def small_checks():
    tests=0
    for p in (3,5):
        for D in range(1,22,2):
            if D%p==0: continue
            for U in range(-19,20,2):
                for V in range(2,44,2):
                    if V%p==0:continue
                    r=orbit(U,V,D,p,1000,stop=False)
                    require((r['complete']), 'guarded_orbit: 138')
                    lower=r['norm_numerator']
                    for t in range(-50,51):
                        require((U+t*V), 'guarded_orbit: 141')
                        require((norm_num(U+t*V,p,even=True)>=lower), 'guarded_orbit: 142')
                    tests+=1
    # The orbit is not determined by gcd, and nonintegrality is insufficient.
    r=orbit(5,26,5,limit=20,stop=False)
    require((r['complete'] and not r['exists'] and r['norm_numerator']==5), 'guarded_orbit: 146')
    require((math.gcd(5,26)==1), 'guarded_orbit: 147')
    return dict(exhaustive_orbits=tests,failed_family=dict(U=5,V=26,D=5,
                normalized_values='1+(26/5)t',orbit=[5,-7,-11],minimum_norm=1))


def run():
    print('pid',os.getpid(),flush=True)
    result={'checks':small_checks()}
    cases=[('near_critical',json.loads((ASSETS/'near_critical_word.json').read_text()),3,1),
           ('local41',json.loads(LOCAL_WORD.read_text())[0]['word'],3,1),
           ('cal122',[1,2,2],3,1),('cal113',[1,1,3],3,1),
           ('3minus5',[1,2],3,-1),('3minus17',[1,1,1,2,1,1,4],3,-1),
           ('5plus13',[1,1,5],5,1),('5plus17',[1,3,3],5,1)]
    for k in (1,2,3,5):cases.append((f'terminal{k}',[2]*k,3,1))
    for n,t in ((6,2),(10,3),(20,4)):
        w=[1,2]*n; w[-1]+=t
        cases.append((f'shadow{n}',w,3,1))
    for K,e in ((3,3),(5,4),(7,6),(10,7),(20,13)):
        cases.append((f'oneblock{K}',[1]*(K-1)+[e],3,1))
    for name,w,p,c in cases:
        started=time.monotonic()
        r=coordinate_family(w,p,c)
        r['seconds']=time.monotonic()-started
        if c==-1 or p==5 or name.startswith('terminal'):
            require((not r['exists'] and r['all_complete']), 'guarded_orbit: 171')
        result[name]=r
        (ROOT/'guarded_orbit.json').write_text(json.dumps(result,indent=2))
        print(name,{k:v for k,v in r.items() if k not in ('trace','original_D','norm_numerator','terms','t','mass_bound')},flush=True)
    return result


if __name__=='__main__':
    run()
