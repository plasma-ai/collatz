"""Exact source-conditioned two-phase interpolation; author evidence.

Every accepted row is checked against the literal fixed point, all modulus
powers, the decorated inverse, and the original primitive rank.
"""
from fractions import Fraction as Q
from itertools import combinations, product
from math import gcd
from pathlib import Path
import json
import sys

OUT = Path(__file__).resolve().parents[1] / 'output'
sys.path.insert(0, str(Path(__file__).resolve().parent))
from checks import canonical, conductor, numerator, orbit, primitive, require


def windows(w, t):
    return tuple(sum(w[(j-r) % len(w)] for r in range(1, t+1))
                 for j in range(len(w)))


def native(w, m=3, sign=1):
    X = orbit(w, m, sign)
    d = X[0].denominator
    return sign*d, tuple(d*x for x in X)


def interpolate(w, t, r, m=3, d=1):
    k = len(w)
    W = windows(w, t)
    lo, hi = min(W), max(W)
    g = hi-lo
    require(set(W) == {lo, hi} and 0 < r < g, 'two clock levels and proper interpolation')
    X = orbit(w, m, d)
    J = tuple(int(v == hi) for v in W)
    f = tuple(w[(j-t) % k]+r*(J[(j+1) % k]-J[j]) for j in range(k))
    A, B, L = 2**r-1, 2**g-2**r, 2**g-1
    N = L // gcd(L, A)
    Y = []
    for j in range(k):
        if J[j] == 0:
            y = (A*X[j]+B*X[(j-t) % k])/L
        else:
            y = (2**(g-r)*A*X[j]+(2**(g-r)-1)*X[(j-t) % k])/L
        Y.append(y)
    Y = tuple(Y)
    require(min(f) > 0 and sum(f) == sum(w), 'positive same-count target')
    require(Y == orbit(f, m, d), 'whole literal fixed-point equality')
    gamma0, gamma1 = Q(A, 2**lo*L), Q(B, L)
    for j in range(k):
        require(m*Y[j]+d == 2**f[j]*Y[(j+1) % k], 'literal target edge')
        segment = tuple(w[(j-t+i) % k] for i in range(t))
        C = numerator(segment, m)
        recovered = ((gamma0*2**W[j]+gamma1)*Y[j]-gamma0*d*C)/(gamma0*m**t+gamma1)
        require(recovered == X[(j-t) % k], 'decorated inverse')
    if all(x.denominator == 1 for x in X):
        admitted = all(y.denominator == 1 for y in Y)
        matched = all((X[j]-X[(j-t) % k]) % N == 0 for j in range(k))
        require(admitted == matched, 'full-modulus source-only admission iff')
        if admitted:
            require(all(y.numerator % 2 for y in Y), 'integer target remains odd')
    else:
        admitted, matched = False, False
    require(min(X) < min(Y) and max(Y) < max(X), 'strict convex extrema')
    require(len(primitive(f)) <= k, 'original primitive period bound')
    return dict(lag=t, r=r, window=list(sorted(set(W))), gap=g, modulus=N,
                target=list(f), source=[str(x) for x in X], output=[str(y) for y in Y],
                integer=admitted, residue_matched=matched,
                source_period=k, target_period=len(primitive(f)),
                source_min=str(min(X)), target_min=str(min(Y)),
                source_max=str(max(X)), target_max=str(max(Y)))


def candidates(w, m=3, d=1):
    out=[]
    for t in range(1, len(w)):
        W=windows(w,t)
        if len(set(W)) != 2:
            continue
        for r in range(1, max(W)-min(W)):
            out.append(interpolate(w,t,r,m,d))
    return out


def main():
    special = {}
    for name, w in [
        ('separated', tuple(5 if j in (0,6,13) else 1 for j in range(20))),
        ('clustered', (5,5,5)+(1,)*17),
        ('prime', (1,)*12+(2,3,7)),
        ('binary', (1,1,2,2,1,2,2,2)),
    ]:
        d, X = native(w)
        rows=candidates(w,3,d)
        special[name]=dict(word=w,forcing=d,D=conductor(w),minimum=str(min(X)),
                           source=X and [str(x) for x in X], candidates=rows,
                           integer_count=sum(v['integer'] for v in rows))
        print(name, 'candidates', len(rows), 'integer', special[name]['integer_count'],
              'minimum/forcing', min(X)/d, flush=True)

    counts=dict(words=0, rows=0, admitted=0, rejected=0, period_drops=0,
                prime_power_moduli=0, rescued_words=0)
    examples={}
    for gap in range(2,9):
        for k in range(2,11):
            for w in product((1,1+gap),repeat=k):
                if canonical(w)!=w or len(primitive(w))!=k or conductor(w)<=0:
                    continue
                d,X=native(w)
                counts['words']+=1
                rows=candidates(w,3,d)
                one_admitted=any(v['integer'] for v in rows if v['lag']==1)
                lag_admitted=any(v['integer'] for v in rows if v['lag']>1)
                if not one_admitted and lag_admitted:
                    counts['rescued_words']+=1
                    if 'first_rescue' not in examples:
                        examples['first_rescue']=dict(word=w,d=d,row=next(v for v in rows if v['integer']))
                for row in rows:
                    counts['rows']+=1
                    counts['admitted' if row['integer'] else 'rejected']+=1
                    counts['period_drops']+=row['integer'] and row['target_period']<k
                    if any(row['modulus']%(p*p)==0 for p in (3,5,7,11,13)):
                        counts['prime_power_moduli']+=1
                        if row['integer'] and 'prime_power' not in examples:
                            examples['prime_power']=dict(word=w,d=d,row=row)

    controls=[]
    for name,m,d,w in [
        ('minus 5',3,-1,(1,2)),
        ('minus 17',3,-1,(1,1,1,2,1,1,4)),
        ('negative 5',3,1,(1,2)),
        ('negative 17',3,1,(1,1,1,2,1,1,4)),
        ('five 13',5,1,(1,1,5)),
        ('five 17',5,1,(1,3,3)),
        ('native 11',3,11,(1,5)),
    ]:
        rows=candidates(w,m,d)
        controls.append(dict(name=name,m=m,d=d,word=w,rows=rows,
                             admitted=sum(v['integer'] for v in rows)))
    result=dict(special=special,counts=counts,examples=examples,controls=controls)
    (OUT/'lag_smoothing.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(counts),flush=True)
    print('controls',[(v['name'],len(v['rows']),v['admitted']) for v in controls],flush=True)


if __name__=='__main__':
    main()
