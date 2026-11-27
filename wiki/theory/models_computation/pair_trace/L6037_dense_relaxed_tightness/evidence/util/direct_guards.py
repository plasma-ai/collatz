"""Independent bounded all-word cylinder check of the relaxed 110 bound.

This enumerates complete affine guards directly, without importing the
negative-tree boundary decomposition or its cached output. The finite union
is a lower bound on the full union, useful only as a refutation check.
"""
from fractions import Fraction as F


def require(test,message):
    if not test:
        raise AssertionError(message)


def insert_minimal(cylinders):
    accepted={}
    for q,r in sorted(cylinders):
        if any(r%(3**k) in accepted.get(k,()) for k in range(q+1)):
            continue
        accepted.setdefault(q,set()).add(r)
    measure=sum((F(len(rs),3**q) for q,rs in accepted.items()),F(0))
    return measure,sum(map(len,accepted.values()))


def run(max_length=16,horizon=12):
    p3=[3**k for k in range(max_length+horizon+3)]
    p2=[2**k for k in range(max_length+horizon+3)]
    words=[('',0,0)]
    previous=[('',0,0)]
    for M in range(1,max_length+1):
        level=[]
        for w,P,C in previous:
            level.append((w+'0',P,C))
            level.append((w+'1',P+1,3*C+p2[M-1]))
        words.extend(level); previous=level
    originals=[]; w=''; O=B=0
    for t in range(horizon+1):
        originals.append((t,w,O,B))
        bit='110'[t%3]
        if bit=='1':
            B=3*B+p2[t]; O+=1
        w+=bit
    rows=[]
    for b in (0,1):
        cylinders=set(); side_tests=0; count=0
        for t,ow,O,B in originals:
            for v,P,C in words:
                M=len(v)
                if p3[P]*p2[t]<=p3[O]*p2[M]:
                    continue
                constant=p2[M]*(p3[O]*b+B)-p2[t]*C
                cancel=min(P,O+1)
                if constant%p3[cancel]:
                    continue
                q=P-cancel
                if q:
                    require(cancel==O+1,'nonzero residual conductor')
                    r=(-constant//p3[cancel]*pow(p2[M],-1,p3[q]))%p3[q]
                else:
                    r=0
                count+=1
                cylinders.add((q,r))
                # Remove the longest common chronological suffix. Verify
                # that every noninitial side gain lies beyond exposure.
                common=0
                while common<min(M,t) and v[M-1-common]==ow[t-1-common]:
                    common+=1
                if common<t and common<M:
                    s=t-common
                    remaining=v[:M-common]
                    orig=ow[:s]
                    require(orig[-1]=='1' and remaining[-1]=='0',
                            'no guarded side at an original even edge')
                    require(remaining.count('1')>orig.count('1'),
                            'no pre-exposure gaining side head')
                    side_tests+=1
                elif common==M and common<t:
                    raise AssertionError('a proper noncontracting suffix gained')
        require((0,0) not in cylinders,'a finite deterministic gain covers every start')
        measure,leaves=insert_minimal(cylinders)
        bound=F(131,500) if b==0 else F(777,1000)
        require(measure<bound,'finite guard union contradicts the analytic bound')
        rows.append(dict(ternary_residue=b,guarded_gaining_words=count,
                         distinct_cylinders=len(cylinders),minimal_cylinders=leaves,
                         finite_union_measure=str(measure),decimal=float(measure),
                         side_exposure_tests=side_tests))
    result=dict(max_length=max_length,horizon=horizon,rows=rows)
    return result
