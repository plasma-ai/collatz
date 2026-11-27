"""Exact first tests for two adjacent ternary refinements.

Finite phase tests only: no ordinary integer realization is inferred.  The
complete original-price test lives separately in paid_corrections.py.
"""

from fractions import Fraction
from math import ceil, gcd, log
import json
from pathlib import Path


def need(ok, label):
    if not ok:
        raise AssertionError(label)


def walsh(a):
    a = a[:]
    d = 1
    while d < len(a):
        for b in range(0, len(a), 2*d):
            for j in range(d):
                x, y = a[b+j], a[b+j+d]
                a[b+j], a[b+j+d] = x+y, x-y
        d *= 2
    return a


def clocks(m, q, phase):
    result = []
    for s in range(m+1):
        a = 0
        while q**a * phase < 2**s:
            a += 1
        result.append(a)
    return result


def g(q, x):
    return (-1)**((x.numerator//x.denominator) +
                  ((q*x).numerator//(q*x).denominator))


def conditional_tests(q):
    # All breakpoints of products g_q(2^j x), and all q translates.
    width = ceil(log(q)/log(2))
    out = []
    for r in range(1, width+1):
        vals = set()
        for n in range(2*q*2**r):
            x = Fraction(2*n+1, 4*q*2**r)
            vals.add(sum(
                __import__('functools').reduce(
                    lambda a,b: a*b,
                    (g(q, 2**j*(x+Fraction(k,q))) for j in range(r)), 1)
                for k in range(q)))
        out.append(dict(group_length=r, conditional_sums=sorted(vals)))
    if q == 3:
        need(out[0]['conditional_sums'] == [1], 'single triadic group')
        need(out[1]['conditional_sums'] == [-1], 'double triadic group')
    return out


def period(m, q, phase):
    aa = clocks(m, q, phase)
    nn = [q**a * 2**(m-s) for s,a in enumerate(aa)]
    L = 1
    for n in nn:
        L = L*(q*n)//gcd(L,q*n)
    events = {0,2*L}
    for n in nn:
        step = L//(q*n)
        events.update(range(0,2*L+1,step))
    events = sorted(events)
    # First and second marginals and their XOR.  Their Walsh transforms
    # determine every nonzero linear character's joint ++ probability.
    d = 2**(m+1)
    ds = [[0]*d for _ in range(3)]
    for l,r in zip(events,events[1:]):
        v0 = v1 = 0
        for s,n in enumerate(nn):
            v0 |= (((n*(l+r))//(2*L)) & 1) << s
            v1 |= (((q*n*(l+r))//(2*L)) & 1) << s
        for arr, v in zip(ds, (v0,v1,v0^v1)):
            arr[v] += r-l
    ws = list(map(walsh,ds))
    need(all(v == 0 for w in ws[:2] for v in w[1:]), 'balanced characters')
    probs = [Fraction(2*L + ws[0][v] + ws[1][v] + ws[2][v],8*L)
             for v in range(1,d)]
    if q == 3:
        for v in range(1,d):
            groups = {}
            for s,a in enumerate(aa):
                if (v >> s) & 1:
                    groups[a] = groups.get(a,0)+1
            need(max(groups.values()) <= 2, 'ternary plateau at most two')
            corr = Fraction((-1)**sum(t==2 for t in groups.values()),
                            3**len(groups))
            need(Fraction(ws[2][v],2*L) == corr, 'exact group correlation')
        need(max(probs) <= Fraction(1,3), 'joint zero mass at most one third')
    return dict(m=m,q=q,phase=str(phase),clocks=aa,
                intervals=len(events)-1,characters=d-1,
                minimum_zero_mass=str(min(probs)),
                maximum_zero_mass=str(max(probs)))


def digit_period(m,q,phase,depth=3):
    aa=clocks(m,q,phase)
    nn=[q**a*2**(m-s) for s,a in enumerate(aa)]
    L=2**m*q**(max(aa)+depth)
    events={0,2*L}
    for n in nn:
        events.update(range(0,2*L+1,L//(q**depth*n)))
    events=sorted(events)
    d=2**(m+1)
    ds=[[0]*d for _ in range(2**depth)]
    for l,r in zip(events,events[1:]):
        vs=[]
        for h in range(depth+1):
            vs.append(sum(((((q**h*n*(l+r))//(2*L)) & 1)<<s)
                          for s,n in enumerate(nn)))
        bits=[vs[j]^vs[j+1] for j in range(depth)]
        for ss in range(2**depth):
            v=0
            for j in range(depth):
                if ss>>j & 1:
                    v^=bits[j]
            ds[ss][v]+=r-l
    ws=list(map(walsh,ds))
    probs=[Fraction(sum(w[v] for w in ws), 2*L*2**depth)
           for v in range(1,d)]
    if q==3:
        need(max(probs)<=Fraction(2,3)**depth,
             'three successive digit-zero events have mass at most 8/27')
    return dict(m=m,q=q,phase=str(phase),digits=depth,
                intervals=len(events)-1,characters=d-1,
                maximum_zero_mass=str(max(probs)))


def run():
    rows = []
    digit_rows=[]
    for q in (3,5):
        for m in range(1,9):
            # Distinct clock sectors represented by exact midpoints of
            # the rational phase breakpoints q^k/2^s, inverted into [1,q).
            cuts = {Fraction(1),Fraction(q)}
            for s in range(m+1):
                a = 0
                while q**a < 2**s:
                    a += 1
                cut = Fraction(2**s,q**max(0,a-1))
                if 1 < cut < q:
                    cuts.add(cut)
            cuts = sorted(cuts)
            for a,b in zip(cuts,cuts[1:]):
                rows.append(period(m,q,(a+b)/2))
                if m <= (6 if q==3 else 4):
                    digit_rows.append(digit_period(m,q,(a+b)/2))
    return dict(conditional={str(q):conditional_tests(q) for q in (3,5)},
                rows=rows,
                digit_rows=digit_rows,
                total_characters=sum(r['characters'] for r in rows),
                total_digit_characters=sum(r['characters'] for r in digit_rows),
                ternary_digit_max=str(max(Fraction(r['maximum_zero_mass'])
                                         for r in digit_rows if r['q']==3)),
                quinary_digit_max=str(max(Fraction(r['maximum_zero_mass'])
                                         for r in digit_rows if r['q']==5)),
                ternary_max=max(Fraction(r['maximum_zero_mass'])
                                for r in rows if r['q']==3).__str__(),
                quinary_max=max(Fraction(r['maximum_zero_mass'])
                                for r in rows if r['q']==5).__str__(),
                original_integer_supplier=False)
