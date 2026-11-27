"""Exact binary-forcing relations; no finite test asserts an infinite seed."""
from __future__ import annotations

import itertools
from fractions import Fraction
from functools import reduce
from math import gcd, lcm, log2

from .stage_period import affine, square_word
from .hankel import need, v2


def primitive(row):
    g = reduce(gcd, row, 0)
    if not g:
        return row
    row = [v // g for v in row]
    first = next(v for v in row if v)
    return row if first > 0 else [-v for v in row]


def kernel(rows, width):
    matrix = [list(row) for row in rows]
    pivots = []
    at = 0
    for col in range(width):
        found = next((j for j in range(at, len(matrix)) if matrix[j][col]), None)
        if found is None:
            continue
        matrix[at], matrix[found] = primitive(matrix[found]), matrix[at]
        pivot = matrix[at]
        for j in range(at+1, len(matrix)):
            a, b = matrix[j][col], pivot[col]
            if a:
                g = gcd(a, b)
                matrix[j] = primitive([b//g*x-a//g*y for x,y in zip(matrix[j],pivot)])
        pivots.append(col)
        at += 1
        if at == len(matrix):
            break
    free = [j for j in range(width) if j not in pivots]
    out = []
    for col in free:
        f = [Fraction(0) for _ in range(width)]
        f[col] = Fraction(1)
        for j in range(len(pivots)-1, -1, -1):
            h = pivots[j]
            f[h] = -sum((Fraction(matrix[j][i])*f[i] for i in range(h+1,width)),Fraction(0))/matrix[j][h]
        den = lcm(*(v.denominator for v in f))
        ff = primitive([int(v*den) for v in f])
        need(all(sum(a*b for a,b in zip(row,ff)) == 0 for row in rows),
             "integer binary-forcing relation")
        out.append(ff)
    return out


def forms(D, digits, multiplier=3, offset=1):
    w0,w1=square_word(D,True),square_word(D,False)
    p,c,q=affine(w0,multiplier,offset)
    p1,c1,q1=affine(w1,multiplier,offset)
    need((p,q)==(p1,q1),"common two-choice multiplier")
    R=len(digits)
    m=D-8
    need(R == 2*m+1, "the declared square-depth plateau length")
    k=(R+1)//2
    rows=[digits[j:j+k+1] for j in range(R-k)]
    fs=kernel(rows,k+1)
    pa,cb,qa=1,0,1
    states=[]
    for i in range(k+1):
        states.append(((p-q)*pa, (p-q)*cb+c*qa, qa))
        if i < k:
            cb=p*cb+(c+(c1-c)*digits[i])*qa
            pa*=p
            qa*=q
    result=[]
    modulus=q**R
    residue=0
    for i,bit in enumerate(digits):
        residue=(residue-(c+(c1-c)*bit)*q**i*pow(p,-i-1,modulus))%modulus
    for f in fs:
        need(max(abs(z) for z in f)**2 <= max(1,m**m),
             "Cramer-minor coefficient bound for the binary kernel basis")
        A=sum(f[i]*a*(q**k//qq) for i,(a,b,qq) in enumerate(states))
        B=sum(f[i]*b*(q**k//qq) for i,(a,b,qq) in enumerate(states))
        need((3*(abs(A)+abs(B)))**2 <= (3+2*sum(w0))**2*(m+2)**2*max(1,m**m)*p**(2*(m+2)),
             "uniform raw height bound, without favorable content")
        need((A*residue+B)%modulus==0,"full block precision of the raw local form")
        g=gcd(A,B)
        if not g:
            result.append(dict(A=0,B=0,zero=True,coefficients=f))
            continue
        a,b=A//g,B//g
        M=R*(q.bit_length()-1)-v2(g)
        H=abs(a)+abs(b)
        value=a*residue+b
        need(value% (1<<M)==0,"primitive precision removes even content")
        need(value==0 or (1<<M)<=max(1,residue)*H,"integer height cap on the finite realizer")
        result.append(dict(A=a,B=b,zero=False,coefficients=f,precision=M,
                           log2_height=log2(H),quality=M-log2(H),
                           positive_root=(a*b<0),integer_root=(a!=0 and b%a==0),
                           coefficient_log2=log2(max(abs(z) for z in f))))
    nonzero=[r for r in result if not r['zero']]
    rank=0 if not nonzero else 1
    pair=None
    if nonzero:
        first=nonzero[0]
        for r in nonzero[1:]:
            if first['A']*r['B']!=first['B']*r['A']:
                rank=2;pair=(first,r);break
    single=[r for r in nonzero if not (r['positive_root'] and r['integer_root'])]
    # A nonzero integer linear form or one of two independent forms must
    # survive at every positive integer. The weaker of a pair controls it.
    guarantees=[r['quality'] for r in single]
    if pair:
        guarantees.append(min(r['quality'] for r in pair))
    guarantee=max(guarantees) if guarantees else None
    # The coarse 7*m^2 price is justified only for the ternary padding.
    # A quinary control pays its actual original prefix instead.
    price=7*m*m if multiplier==3 else sum((2*j+1)*(sum(square_word(j+8,True))*log2(multiplier)-len(square_word(j+8,True))) for j in range(m))
    return dict(D=D,R=R,k=k,multiplier=multiplier,offset=offset,
                rank=rank,kernel_dimension=len(fs),guarantee=guarantee,
                source_prefix_price=price,
                source_priced_guarantee=None if guarantee is None else guarantee-price,
                coefficient_log2=max((r.get('coefficient_log2',0) for r in result),default=0),
                positive_roots=sum(r.get('positive_root',False) for r in result),
                positive_integer_roots=sum(r.get('positive_root',False) and r.get('integer_root',False) for r in result),
                min_residue_log2=log2(residue),digits=''.join(map(str,digits)),
                exceptional_forms=[{'A':str(r['A']),'B':str(r['B']),'f':r['coefficients']}
                                   for r in nonzero if r['positive_root']],
                delta=str(c1-c),ell=q.bit_length()-1)


def samples(m):
    R=2*m+1
    values=[('zero',[0]*R),('one',[1]*R),('alternate',[i%2 for i in range(R)]),
            ('thue_morse',[i.bit_count()%2 for i in range(R)])]
    for seed in (1,17,9301):
        x=seed; bits=[]
        for _ in range(R):
            x=(1664525*x+1013904223)%2**32
            bits.append(x>>31)
        values.append((f'lcg_{seed}',bits))
    return values


def run(prior):
    data={'exhaustive':[],'samples':[],'controls':[]}
    for m in range(1,7):
        R=2*m+1
        rows=[forms(m+8,list(bits)) for bits in itertools.product((0,1),repeat=R)]
        bad=[r for r in rows if r['guarantee'] is None]
        positive=[r for r in rows if r['positive_roots']]
        good=[r for r in rows if r['guarantee'] is not None]
        record=dict(m=m,words=len(rows),unresolved=len(bad),
                    min_guarantee=min(r['guarantee'] for r in good),
                    min_source_priced_guarantee=min(r['source_priced_guarantee'] for r in good),
                    largest_coeff_log2=max(r['coefficient_log2'] for r in rows),
                    rank_counts={str(k):sum(r['rank']==k for r in rows) for k in (0,1,2)},
                    positive_root_words=len(positive),exceptions=bad+positive[:3])
        data['exhaustive'].append(record)
    minima={r['m']:list(map(int,r['choice_word'])) for r in prior['two_choice']}
    for m in (4,8,12,16,24,32,64):
        cases=samples(m)
        if m in minima:
            cases.append(('exact_minimum',minima[m]))
        for label,bits in cases:
            r=forms(m+8,bits)
            r['label']=label
            data['samples'].append(r)
    for multiplier,offset in ((3,-1),(5,1)):
        for m in (4,8,12):
            for label,bits in samples(m)[:4]:
                r=forms(m+8,bits,multiplier,offset);r['label']=label
                data['controls'].append(r)
    return data
