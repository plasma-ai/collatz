"""Exact height/rank selector on source-anchored disjoint-support planes.

The construction uses only the retained sources. A direct height replay is
an adverse check of the one-congruence selector, not its supply mechanism.
"""
from fractions import Fraction as F
from itertools import combinations
from math import gcd, lcm
from pathlib import Path
import json
import sys

import sympy as sp

HERE=Path(__file__).resolve().parents[1]
OUTPUT=HERE / "output"
OUTPUT.mkdir(parents=True, exist_ok=True)
sys.path.insert(0,str(HERE / "util"))
from planes import (source_directions, basis, matrix, states, period,
                           literal, dyadic, require, power, exponent,
                           affine_powers, interval, contains, odd_den,
                           cofactor_congruence, mod_rational)
from transport import certify


def height_interval(aa,bb,data):
    """All positive-letter words on an unmixed normalized plane."""
    k,a,d,j,h=data
    prefix=[None]*k
    for i,(ai,bi) in enumerate(zip(aa,bb)):
        require((not ai) != (not bi),'one nonzero coefficient per coordinate')
        q=ai if ai else bi
        require(power(q),'each fixed coefficient is a positive power')
        prefix[k-1-(j*i%k)]=(exponent(q)+a*(j*i//k)-h*i,int(bool(bi)))
    c0,s0=prefix[0]
    prefix=[(c-c0,s-s0) for c,s in prefix]+[(a,0)]
    letters=[(prefix[i+1][0]-prefix[i][0],prefix[i+1][1]-prefix[i][1])
             for i in range(k)]
    lo,hi=None,None
    for c,s in letters:
        require(s in (-1,0,1),'disjoint supports have unit height slopes')
        if not s:
            if c<1:
                return None,letters
        elif s==1:
            lo=max(lo,1-c) if lo is not None else 1-c
        else:
            hi=min(hi,c-1) if hi is not None else c-1
    require(lo is not None and hi is not None,'independent normalized supports bound both heights')
    return ((lo,hi) if lo<=hi else None),letters


def floor_log2(x):
    x=F(x)
    require(x>0,'logarithm bound is positive')
    n=x.numerator.bit_length()-x.denominator.bit_length()
    return n-1 if F(2)**n>x else n


def ceil_log2(x):
    n=floor_log2(x)
    return n if F(2)**n==x else n+1


def rank_heights(bounds,heights):
    if bounds is None or heights is None:
        return None
    lo,hi=heights
    low,high,openlow,openhigh=bounds
    if low>0:
        lo=max(lo,floor_log2(low)+1 if openlow else ceil_log2(low))
    if high is not None:
        if high<=0:
            return None
        hi=min(hi,ceil_log2(high)-1 if openhigh else floor_log2(high))
    return (lo,hi) if lo<=hi else None


def progression(bounds,residue,order):
    if bounds is None:
        return []
    lo,hi=bounds
    first=lo+(residue-lo)%order
    return list(range(first,hi+1,order))


def period_height(letters,t):
    root=None
    k=len(letters)
    for i,(c,s) in enumerate(letters):
        dc=c-letters[(i+t)%k][0]
        ds=s-letters[(i+t)%k][1]
        if not ds:
            if dc:
                return 'absent',None
        else:
            value=F(-dc,ds)
            if value.denominator!=1 or (root is not None and root!=value):
                return 'absent',None
            root=int(value)
    return ('all',None) if root is None else ('one',root)


def adverse_checks():
    coeffs=sorted({F(n,d) for n in range(-6,7) if n for d in (1,2,3,4,5)})
    tested=0
    for a in coeffs:
        for b in coeffs:
            exact=set(affine_powers(a,b))
            sampled={F(2)**z for z in range(-9,10) if power(a+b*F(2)**z)}
            require({x for x in exact if -9<=exponent(x)<=9}==sampled,
                    'valuation branches match adverse power pairs')
            tested+=1
    ha=[F(1)-F(2,27),F(2)-F(2,45)]
    hb=[F(1,27),F(1,45)]
    require(cofactor_congruence(ha,hb)==(2,135),'shared full prime powers survive CRT')
    require(int(sp.n_order(2,135))==36,'anchor order retains three cubed and five')
    for z in range(-40,41):
        require(all(dyadic(a+b*F(2)**z) for a,b in zip(ha,hb))==((z-1)%36==0),
                'anchored full cofactor order law')
    require(cofactor_congruence([F(0),F(1,3)],[F(1,3),F(1,3)]) is None,
            'conflicting shared-prime congruences rejected')
    return dict(affine_pairs=tested,prime_power_modulus=135,order=36)


def run_source(row):
    e,m,b=tuple(row['e']),row['m'],row['b']
    dirs,data=source_directions(e,m,b,row['primes'])
    k,a,d,j,h=data
    require(period(e)==k,'retained source has original primitive period K')
    source=states(e,m,b)
    M=max(abs(x) for x in source)
    sigma=1 if source[0]>0 else -1
    admission=abs(2**a-m**k)//gcd(abs(2**a-m**k),abs(b))
    f,_=basis(e)
    mf=matrix(f,d)
    raw=[tuple(F(t)/F(mf[0,i]) for t in mf.col(i)) for i in range(k)]
    stats=dict(degenerate=0,anchored=0,rank_interval_nonempty=0,
               integral_rank_interval=0,proper_period_heights=0,checked_heights=0)
    descents={}
    obstructions=[]
    for r,s in combinations(range(len(dirs)),2):
        u,hu=dirs[r]
        v,hv=dirs[s]
        pivot=next((i for i in range(1,k) if u[0]*v[i]-v[0]*u[i]),None)
        if pivot is None:
            continue
        det=u[0]*v[pivot]-v[0]*u[pivot]
        aa=[(v[pivot]*ui-u[pivot]*vi)/det for ui,vi in zip(u,v)]
        bb=[(-v[0]*ui+u[0]*vi)/det for ui,vi in zip(u,v)]
        if any(ai and bi for ai,bi in zip(aa,bb)):
            continue
        if any(not power(ai if ai else bi) for ai,bi in zip(aa,bb)):
            continue
        stats['degenerate']+=1
        anchors=[w[pivot] for w in raw if all(ai+bi*w[pivot]==wi for ai,bi,wi in zip(aa,bb,w))]
        if not anchors:
            continue
        stats['anchored']+=1
        ha=[(v[pivot]*ui-u[pivot]*vi)/det for ui,vi in zip(hu,hv)]
        hb=[(-v[0]*ui+u[0]*vi)/det for ui,vi in zip(hu,hv)]
        modulus=lcm(*(odd_den(t) for t in hb))
        require(admission%modulus==0,'dyadic forcing-axis residual divides full admission')
        x0=anchors[0]
        z0=exponent(x0)
        require(all(dyadic(ai+bi*x0) for ai,bi in zip(ha,hb)),'actual-source anchor is safe')
        require(cofactor_congruence(ha,hb)==(mod_rational(x0,modulus),modulus),
                'source anchor gives exact lcm of cofactor-slope denominators')
        order=int(sp.n_order(2,modulus)) if modulus>1 else 1
        require(all((exponent(x)-z0)%order==0 for x in anchors),'every source rotation obeys same order')
        heights,letters=height_interval(aa,bb,data)
        require(heights is not None and heights[0]<=z0<=heights[1],'literal source lies in exact height interval')
        constraints=[]
        for ai,bi,ci,di in zip(aa,bb,ha,hb):
            constraints.extend([(ai,bi,True),(sigma*ci-ai,sigma*di-bi,False),
                                ((M-2)*ai-sigma*ci,(M-2)*bi-sigma*di,False)])
        box=interval(constraints)
        rankbounds=rank_heights(box,heights)
        stats['rank_interval_nonempty']+=rankbounds is not None
        proposed=set(progression(rankbounds,z0,order))
        stats['integral_rank_interval']+=bool(proposed)
        proper=[]
        for t in sp.divisors(k):
            if t<=1 or t>=k:
                continue
            kind,z=period_height(letters,t)
            require(kind!='all','a primitive source excludes an identically smaller-period family')
            if kind=='one' and heights[0]<=z<=heights[1] and (z-z0)%order==0:
                proposed.add(z)
                proper.append((t,z))
        stats['proper_period_heights']+=len(proper)
        predicted=[]
        for z in sorted(proposed):
            w=tuple(c+s*z for c,s in letters)
            if period(w)<=1:
                continue
            target=states(w,m,b)
            require(all(t.denominator==1 for t in target),'selected cofactor yields actual integer states')
            rank=(period(w),max(abs(t) for t in target))
            require(rank<(k,M),'interval-or-period selector proves original rank')
            predicted.append(z)
            canonical=min(w[i:]+w[:i] for i in range(k))
            if canonical not in descents:
                descents[canonical]=dict(v=canonical,rank=rank,plane=(r,s),pivot=pivot,
                    a=aa,b=bb,ha=ha,hb=hb,anchor=x0,anchor_height=z0,
                    parameter=F(2)**z,height=z,modulus=modulus,order=order,
                    literal_heights=heights,rank_heights=rankbounds,rank_interval=box,
                    period_roots=proper)
        direct=[]
        for z in range(heights[0],heights[1]+1):
            stats['checked_heights']+=1
            x=F(2)**z
            f=[ai+bi*x for ai,bi in zip(aa,bb)]
            w=literal(f,data)
            require(w==tuple(c+s*z for c,s in letters),'affine letter interval is exact')
            safe=all(dyadic(ai+bi*x) for ai,bi in zip(ha,hb))
            require(safe==((z-z0)%order==0),'residual order retains every cofactor coordinate')
            if safe:
                target=states(w,m,b)
                rank=(period(w),max(abs(t) for t in target))
                if rank<(k,M) and period(w)>1:
                    direct.append(z)
        require(direct==predicted,'one-congruence interval plus proper periods is complete on plane')
        if rankbounds is not None and not progression(rankbounds,z0,order) and len(obstructions)<2:
            obstructions.append(dict(plane=(r,s),modulus=modulus,order=order,
                                     anchor_height=z0,rank_heights=rankbounds))
    return dict(e=e,m=m,b=b,source_rank=(k,M),admission=admission,stats=stats,
                descents=list(descents.values()),obstructions=obstructions)


def main():
    adverse=adverse_checks()
    rows=json.loads((OUTPUT/'planes.json').read_text())
    results=[]
    for row in rows:
        answer=run_source(row)
        results.append(answer)
        print(answer['m'],answer['b'],answer['source_rank'],'anchored',
              answer['stats']['anchored'],'descents',len(answer['descents']),flush=True)
    signed=[]
    for row in rows:
        for hit in row['descents']:
            signed.append(certify(row['e'],hit['v'],row['m'],row['b']))
    require(len(signed)==14,'fourteen complete-plane descents checked in the original signed system')
    control=next(r for r in rows if r['m']==3 and r['b']==-1 and len(r['e'])==7)
    gap=control['gap_examples'][0]
    candidates=[F(x) for x in gap['candidates']]
    bounds=(F(gap['interval'][0]),F(gap['interval'][1]),*gap['interval'][2:])
    require(candidates==[F(1,4),F(2)] and not any(contains(bounds,x) for x in candidates),
            'nonempty real rank interval misses every literal candidate')
    result=dict(adverse=adverse,sources=results,signed_descents=signed,real_interval_gap=gap)
    (OUTPUT/'anchors.json').write_text(json.dumps(result,indent=2,default=str)+'\n')
    print('PASS: exact affine power branches, full prime-power CRT, all anchored plane selectors, and 14 full signed transports.')


if __name__=='__main__':
    main()
