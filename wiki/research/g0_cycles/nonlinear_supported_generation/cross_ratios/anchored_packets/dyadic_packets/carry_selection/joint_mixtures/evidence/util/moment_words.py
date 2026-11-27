"""Complete small same-clock moment tests; no integer-boundary graph census."""
from itertools import combinations
from math import gcd,lcm
from pathlib import Path
import json
from sympy import Matrix
from transports import carry,disc,canon,orbit,need
from mixtures import moment,odd_path

def strip6(n):
    for p in (2,3):
        while n%p==0:
            n//=p
    return n

def panel(w):
    n,A=len(w),sum(w)
    mat=Matrix([[moment(w,i,j) for j in range(n)] for i in range(n)])
    need(mat.det()!=0,'invertible moment matrix')
    inv=mat.inv()
    den=lcm(*(int(x.q) for x in inv))
    rows=[[int(inv[i,j]*den) for j in range(n)] for i in range(n)]
    debt=strip6(den)
    nonnegative=[]; paid=[]; count=0
    for cut in combinations(range(1,A),n-1):
        stops=(0,)+cut+(A,)
        v=tuple(stops[i+1]-stops[i] for i in range(n))
        if canon(v)==canon(w):
            continue
        powers=[2**t for t in stops[:-1]]
        nums=[sum(a*b for a,b in zip(row,powers)) for row in rows]
        count+=1
        if min(nums)<0:
            continue
        rec=dict(v=v,weights=[str(__import__('fractions').Fraction(t,den)) for t in nums])
        nonnegative.append(rec)
        if all(t%debt==0 for t in nums):
            paid.append(rec)
    return dict(w=w,word_count=count,matrix_denominator=den,unpaid_factor=debt,
                convex=len(nonnegative),automatic_integrality=len(paid),
                examples=paid[:3],convex_unpaid_examples=nonnegative[:3])

def buffered_packet():
    word=(2,2,2,1,2,2,2,2,2,1)
    X=2**sum(word); Y=3**len(word)
    residue=((X-carry(word))*pow(Y,-1,2*X))%(2*X)
    for t in range(2,12):
        x=residue+t*2*X
        xs=odd_path(x,word)
        need(xs is not None,'buffered source valuation word')
        numerator=3*xs[2]+xs[7]
        finish=3*xs[5]+xs[10]
        if numerator%8!=4 or finish%8!=4:
            continue
        zs=odd_path(numerator//4,(1,3,1))
        need(zs is not None and zs[-1]==finish//4,'buffered target literal')
        need(min(xs)>=17 and min(zs)>=17,'positive large window')
        need(max(zs)<max(xs),'buffer pays maximum')
        return dict(source_word=word,source=xs,donor_indices=[2,7],
                    target_word=[1,3,1],target=zs,source_max=max(xs),target_max=max(zs))
    raise ValueError('buffered ordinary witness absent')

if __name__=='__main__':
    res=dict(panels=[panel(w) for w in ((1,2,1,2,2),
                   (1,1,1,1,3,1,2,1,2,3),(1,1,1,1,1,1,5,2))],
             buffered=buffered_packet())
    print(json.dumps(res),flush=True)
    (Path(__file__).resolve().parents[1]/'output'/f'{Path(__file__).stem}.json').write_text(json.dumps(res,indent=2)+'\n')
