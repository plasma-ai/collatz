"""Exact counting range, full fibers and insertion controls."""
from functools import lru_cache
from fractions import Fraction
from math import comb, gcd
import json
import numpy as np
from sympy import factorint


from .core import affine, need, orbit


def room():
    rows = []
    k, a = 0, 1
    for p in range(1, 5001):
        q = 1 << p
        while 3*a < q:
            k, a = k+1, 3*a
        need(a < q < 3*a, ('top k', p, k))
        if k and comb(p, k) >= q-a:
            rows.append((p, k, q-a, comb(p, k)))
        need(q-a > Fraction(k, 3), ('minimum size bound', p, k))
    need([(p,k) for p,k,d,c in rows] ==
         [(2,1),(5,3),(8,5),(16,10),(27,17),(46,29)], rows)
    # Exact rational replacements for every numerical entropy/tail test.
    need(3**63 < 2**100, 'log_3(2) > 63/100')
    need(Fraction(63,100)-Fraction(1,5000) > Fraction(5,8), 'top density')
    need(2**408 < (5**5 * 3**3)**25, 'H(5/8) < 24/25')
    need(2**200 > 1080 * 5000**14, 'tail base')
    need(5001**350 < 2*5000**350, 'tail monotonicity')
    caps=[]
    for p,k,d,n in rows:
        bound=Fraction(k*(1<<p),3*d)
        cap=(bound.numerator-1)//bound.denominator
        caps.append([p,k,cap])
    all_cap=max(t[2] for t in caps)
    highest=1
    for start in range(1,all_cap+1):
        x=start
        seen=set()
        while x!=1:
            need(x not in seen and len(seen)<10000,('small minimum convergence',start))
            seen.add(x)
            x=(3*x+1)//2 if x%2 else x//2
            highest=max(highest,x)
    print(json.dumps(dict(room=rows,exact_tail=True,unit_minimum_caps=caps,
                         convergence_checked_through=all_cap,highest_value=highest)),flush=True)


@lru_cache(None)
def arrays(p, k):
    """Numerators and word masks; bit i is temporal position i."""
    if k < 0 or k > p:
        return np.array([], dtype=np.int64), np.array([], dtype=np.int64)
    if p == 0:
        return np.array([0], dtype=np.int64), np.array([0], dtype=np.int64)
    need(0 < p <= 24 and 3**p < 2**63, 'exact fixed-width numerator range')
    s0, w0 = arrays(p-1, k)
    s1, w1 = arrays(p-1, k-1)
    return (np.concatenate((s0, 3*s1+(1 << (p-1)))),
            np.concatenate((w0, w1+(1 << (p-1)))))


def stats(res, modulus):
    values, counts = np.unique(res % modulus, return_counts=True)
    where = int(np.argmax(counts))
    return dict(modulus=int(modulus), n=len(res), occupied=len(values),
                max_fiber=int(counts[where]), max_residue=int(values[where]),
                zero=int(counts[0]) if values[0] == 0 else 0,
                max_to_mean=str(Fraction(int(counts[where])*int(modulus),len(res))))


def fibers():
    for p in range(2,25):
        k, a = 0, 1
        while 3*a < 1 << p:
            k, a = k+1, 3*a
        if not k:
            continue
        s, words = arrays(p,k)
        d = (1 << p)-a
        need(len(s) == comb(p,k), 'complete word enumeration')
        if p <= 8:
            for si, wi in zip(s,words):
                w = ''.join(str((int(wi)>>i)&1) for i in range(p))
                need(affine(w)[1] == si, 'independent numerator')
        row = dict(p=p,k=k,full=stats(s,d),
                   prime_powers=[stats(s,int(q)**int(e)) for q,e in factorint(d).items()])
        length = max(1,p//3)
        masks = words & ((1<<length)-1)
        occupied = np.unique(masks)
        best = None
        for mask in occupied:
            sub = stats(s[masks == mask],d)
            sub['prefix'] = ''.join(str((int(mask)>>i)&1) for i in range(length))
            if best is None or Fraction(sub['max_to_mean']) > Fraction(best['max_to_mean']):
                best = sub
        row['fixed_prefix_largest_ratio'] = best
        if p > 2:
            need(row['full']['max_fiber'] < p, ('finite top-type maximal fiber',p,k))
        if p in (21,22,23,24):
            need(row['full']['max_fiber'] == {21:5,22:4,23:5,24:10}[p],
                 ('declared top-type maximum fiber',p))
        if p < 2*k:
            need(row['full']['zero'] == 0, ('finite top-type zero test',p,k))
        if p == 24:
            need(best['prefix'] == '00000000' and best['n'] == 16
                 and best['max_fiber'] == 1 and best['max_to_mean'] == '2428309/16',
                 'fixed-prefix maximum-to-mean control')
        print(json.dumps(row), flush=True)
        # Keep memory well below the 4 GiB ceiling.
        arrays.cache_clear()
    # C<D does not forbid zero; C>D does not force zero.
    s, _ = arrays(4,2)
    need(comb(4,2)<7 and int(np.count_nonzero(s%7 == 0))==2, 'sparse zero control')
    s, _ = arrays(5,3)
    need(comb(5,3)>5 and int(np.count_nonzero(s%5 == 0))==0, 'room without zero')
    for n in (2,25,100):
        w='10'*n
        a,s,q=affine(w)
        need(s == q-a and comb(2*n,n)<q-a, 'repeated terminal sparse zero')
    print(json.dumps(dict(counting_controls='passed')), flush=True)


def insertion():
    # Rational size bounds do not require ordinary integrality.
    for w in ('11100','1100'):
        xs=orbit(w)
        need(max(xs)<2**len(w), ('rational size',w))
    source=[893,1457,2303,3572,1786]
    need(orbit('11100',235)==source,'offset source')
    hits=[]
    r=1
    while 4**r*32-3**r*27 <= 5*(893-235):
        d=4**r*32-3**r*27
        if (5*(893-235))%d == 0:
            xs=orbit('11100'+'10'*r,235)
            need(all(x.denominator==1 for x in xs),'output integrality')
            hits.append(dict(r=r,D=d,phases=list(map(int,xs))))
        r+=1
    need(r-1==3 and hits==[dict(r=1,D=47,phases=[445,785,1295,2060,1030,515,890])],hits)
    for scale in (1,3,5,7):
        need(orbit('11100',235*scale)==[scale*x for x in source], 'scaled source')
        need(orbit('1110010',235*scale)==[scale*x for x in hits[0]['phases']], 'scaled target')
    print(json.dumps(dict(insertion=hits,range_end=r-1)),flush=True)
