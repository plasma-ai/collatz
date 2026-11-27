"""Complete source support-partition first test on the same retained inputs.

A subset shifts one source height by z. No target word is supplied. Rational
source support, actual cofactor order, literal letters and original rank are
retained before any reported output. This isolates the one-height class from
the choice of raw or reduced lattice directions.
"""
from fractions import Fraction as F
from math import gcd, lcm
from pathlib import Path
import json
import sys

import sympy as sp

HERE=Path(__file__).resolve().parents[1]
OUTPUT=HERE / "output"
OUTPUT.mkdir(parents=True, exist_ok=True)
sys.path.insert(0,str(HERE / "util"))
from anchors import (height_interval, rank_heights, progression, period_height,
                           basis, matrix, states, period, literal, dyadic, require,
                           interval, odd_den, cofactor_congruence, certify)


def run_source(row):
    e,m,b=tuple(row['e']),row['m'],row['b']
    f,data=basis(e)
    k,a,d,j,h=data
    require(period(e)==k,'source rank is primitive')
    f=[F(x,f[0]) for x in f]
    sx=states(e,m,b)
    M=max(abs(t) for t in sx)
    sigma=1 if sx[0]>0 else -1
    D=2**a-m**k
    E=abs(D)//gcd(abs(D),abs(b))
    q=pow(j,-1,k)
    ell=(j*q-1)//k
    pi=[sp.Integer(0)]*k
    pi[0]=-m
    pi[q]=sp.Rational(2)**(h*q-a*ell)
    H=b*matrix(pi,d).inv()
    hf=[sx[k-1-(j*i%k)]*f[i] for i in range(k)]
    require(list(H*sp.Matrix(f))==hf,'cofactor is derived from actual source rows')
    source_matrix=matrix(f,d)
    annihilators=source_matrix.T.nullspace()
    cofactor_columns=[[F(H[i,l])*f[l] for i in range(k)] for l in range(k)]
    evaluation_point=pow(m,j,E)*pow(pow(2,h,E),-1,E)%E if E>1 else 0
    residues=[(fi.numerator*pow(fi.denominator,-1,E)*pow(evaluation_point,i,E))%E
              if E>1 else 0 for i,fi in enumerate(f)]
    require(sum(residues)%E==0,'actual source is admitted at full modulus')
    stats=dict(partitions=0,supported=0,rank_intervals=0,admitted_rank_intervals=0,
               proper_period_heights=0,checked_heights=0)
    order_cache={1:1}
    descents={}
    for mask in range(1,1<<(k-1)):
        stats['partitions']+=1
        subset=[i for i in range(1,k) if mask & (1<<(i-1))]
        aa=[f[i] if i not in subset else F(0) for i in range(k)]
        bb=[f[i] if i in subset else F(0) for i in range(k)]
        if any(sum(F(v[i])*bb[i] for i in range(k)) for v in annihilators):
            continue
        stats['supported']+=1
        hb=[sum(cofactor_columns[l][i] for l in subset) for i in range(k)]
        ha=[hf[i]-hb[i] for i in range(k)]
        modulus=lcm(*(odd_den(t) for t in hb))
        require(E%modulus==0,'one-height residual retains the full admission divisor')
        require(modulus==E//gcd(E,sum(residues[i] for i in subset)),
                'complete cofactor denominator equals the exact source-cut residual')
        require(cofactor_congruence(ha,hb)==(1%modulus,modulus),'actual source anchors the full cofactor')
        if modulus not in order_cache:
            order_cache[modulus]=int(sp.n_order(2,modulus))
        order=order_cache[modulus]
        heights,letters=height_interval(aa,bb,data)
        require(heights is not None and heights[0]<=0<=heights[1],'source is literal at height zero')
        constraints=[]
        for ai,bi,ci,di in zip(aa,bb,ha,hb):
            constraints.extend([(ai,bi,True),(sigma*ci-ai,sigma*di-bi,False),
                                ((M-2)*ai-sigma*ci,(M-2)*bi-sigma*di,False)])
        box=interval(constraints)
        rankbounds=rank_heights(box,heights)
        stats['rank_intervals']+=rankbounds is not None
        proposed=set(progression(rankbounds,0,order))
        stats['admitted_rank_intervals']+=bool(proposed)
        proper=[]
        for t in sp.divisors(k):
            if t<=1 or t>=k:
                continue
            kind,z=period_height(letters,t)
            require(kind!='all','source is primitive in every support family')
            if kind=='one' and heights[0]<=z<=heights[1] and z%order==0:
                proposed.add(z)
                proper.append((t,z))
        stats['proper_period_heights']+=len(proper)
        selected=[]
        for z in sorted(proposed):
            w=tuple(c+s*z for c,s in letters)
            if period(w)<=1:
                continue
            target=states(w,m,b)
            rank=(period(w),max(abs(t) for t in target))
            require(all(t.denominator==1 for t in target),'source-partition target is integral')
            require(rank<(k,M),'source-partition target decreases original rank')
            selected.append(z)
            canonical=min(w[i:]+w[:i] for i in range(k))
            if canonical not in descents:
                descents[canonical]=dict(v=canonical,rank=rank,subset=subset,height=z,
                    modulus=modulus,order=order,literal_heights=heights,rank_heights=rankbounds,
                    rank_interval=box,period_roots=proper,forcing=[ai+bi*F(2)**z for ai,bi in zip(aa,bb)],
                    cofactor=[ci+di*F(2)**z for ci,di in zip(ha,hb)])
        direct=[]
        for z in range(heights[0],heights[1]+1):
            stats['checked_heights']+=1
            x=F(2)**z
            w=literal([ai+bi*x for ai,bi in zip(aa,bb)],data)
            require(w==tuple(c+s*z for c,s in letters),'one-height literal formula')
            safe=all(dyadic(ci+di*x) for ci,di in zip(ha,hb))
            require(safe==(z%order==0),'one-height full-cofactor order is exact')
            if safe:
                target=states(w,m,b)
                if (period(w),max(abs(t) for t in target))<(k,M) and period(w)>1:
                    direct.append(z)
        require(direct==selected,'one-height rank selector is complete on each supported family')
    comparisons=[]
    for hit in row['descents']:
        v=tuple(hit['v'])
        fv,_=basis(v)
        rotations=matrix(fv,d)
        counts=[len({F(rotations[i,l])/f[i] for i in range(k)}) for l in range(k)]
        found=v in descents
        require(found==(min(counts)<=2),'one-height membership is exactly at most two source-relative heights')
        comparisons.append(dict(v=v,minimum_relative_heights=min(counts),counts=counts,recovered=found))
    return dict(e=e,m=m,b=b,source_rank=(k,M),admission=E,source_rank_matrix=source_matrix.rank(),
                stats=stats,orders=order_cache,descents=list(descents.values()),prior_targets=comparisons)


def main():
    rows=json.loads((OUTPUT/'planes.json').read_text())
    output=[]
    for row in rows:
        answer=run_source(row)
        output.append(answer)
        (OUTPUT/'partitions.json').write_text(json.dumps(output,indent=2,default=str)+'\n')
        print(answer['m'],answer['b'],answer['source_rank'],answer['stats'],
              'descents',len(answer['descents']),flush=True)
    checked=[]
    for row in output:
        for hit in row['descents']:
            checked.append(certify(row['e'],hit['v'],row['m'],row['b']))
    require(len(output)==13 and len(checked)==24,'fixed retained-source cut result count')
    combined={(r['m'],r['b'],tuple(r['e']),tuple(w['v']))
              for r in rows+output for w in r['descents']}
    require(len(combined)==28,'complete planes and support cuts retain twenty-eight distinct pairs')
    (OUTPUT/'partition_transport.json').write_text(json.dumps(checked,indent=2,default=str)+'\n')
    print('PASS: 24 cut descents, 28 combined pairs; full rational support, cofactor orders, literal ranks and signed return rows.')


if __name__=='__main__':
    main()
