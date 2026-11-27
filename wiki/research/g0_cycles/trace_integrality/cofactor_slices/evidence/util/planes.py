"""Complete literal decoding on retained source-derived two-dimensional slices.

At a mixed affine coordinate a+b*2**z, exact two-adic valuations leave at
most two powers. Degenerate disjoint-support planes use exact prefix bounds.
Every candidate is tested through its actual source-derived cofactor, not
by requiring its two scalar coefficients separately to be dyadic.
"""
from fractions import Fraction as F
from itertools import combinations, count
from math import gcd, lcm
from pathlib import Path
import json
import sys

import sympy as sp
from sympy.matrices.normalforms import hermite_normal_form

HERE=Path(__file__).resolve().parents[1]
OUTPUT=HERE / "output"
OUTPUT.mkdir(parents=True, exist_ok=True)
sys.path.insert(0,str(HERE / "util"))
from cancellation import basis, matrix, states, period, mod_kernel, literal, dyadic, require


def v2(q):
    q=F(q)
    require(q != 0,'valuation of nonzero rational')
    n,d=abs(q.numerator),q.denominator
    return (n & -n).bit_length()-(d & -d).bit_length()


def power(q):
    q=F(q)
    return q>0 and q.numerator & (q.numerator-1)==0 and q.denominator & (q.denominator-1)==0


def exponent(q):
    require(power(q),'power exponent')
    return q.numerator.bit_length()-q.denominator.bit_length()


def affine_powers(a,b):
    """Every x=2**z with a+b*x a positive power, for a*b != 0."""
    a,b=F(a),F(b)
    require(a*b != 0,'mixed affine coordinate')
    r,s=v2(a),v2(b)
    threshold=r-s
    candidates={F(2)**threshold}
    high=(F(2)**r-a)/b
    if power(high) and exponent(high)>threshold:
        candidates.add(high)
    if F(2)**s != b:
        low=a/(F(2)**s-b)
        if power(low) and exponent(low)<threshold:
            candidates.add(low)
    out={x for x in candidates if power(x) and power(a+b*x)}
    require(len(out)<=2,'nonmonomial affine line has at most two positive power pairs')
    return sorted(out)


def interval(constraints):
    """Exact positive x interval for a+b*x >= 0 (or > 0)."""
    low,high,lo_open,hi_open=F(0),None,True,False
    for a,b,strict in constraints:
        a,b=F(a),F(b)
        if not b:
            if a<0 or (strict and not a):
                return None
            continue
        edge=-a/b
        if b>0:
            if edge>low:
                low,lo_open=edge,strict
            elif edge==low:
                lo_open=lo_open or strict
        else:
            if high is None or edge<high:
                high,hi_open=edge,strict
            elif edge==high:
                hi_open=hi_open or strict
    if high is not None and (low>high or (low==high and (lo_open or hi_open))):
        return None
    return low,high,lo_open,hi_open


def contains(bounds,x):
    if bounds is None:
        return False
    lo,hi,oplo,ophi=bounds
    return (x>lo if oplo else x>=lo) and (hi is None or (x<hi if ophi else x<=hi))


def odd_den(q):
    d=F(q).denominator
    return d//(d & -d)


def cofactor_congruence(a,b):
    """The exact simultaneous condition H_i=a_i+b_i*x dyadic, x dyadic.

    Returns x=c mod n for odd n, or None. All denominator prime powers
    remain in the lcm and in the noncoprime CRT.
    """
    modulus=lcm(*(odd_den(x) for x in a+b))
    c,n=0,1
    for ai,bi in zip(a,b):
        aa,bb=ai*modulus,bi*modulus
        av=aa.numerator*pow(aa.denominator,-1,modulus)%modulus if modulus>1 else 0
        bv=bb.numerator*pow(bb.denominator,-1,modulus)%modulus if modulus>1 else 0
        g=gcd(bv,modulus)
        if av%g:
            return None
        mod=modulus//g
        if mod==1:
            continue
        root=(-av//g)*pow(bv//g,-1,mod)%mod
        common=gcd(n,mod)
        if (root-c)%common:
            return None
        m2=mod//common
        shift=((root-c)//common)*pow(n//common,-1,m2)%m2 if m2>1 else 0
        c=(c+n*shift)%(n*m2)
        n*=m2
    return c,n


def mod_rational(x,n):
    return x.numerator*pow(x.denominator,-1,n)%n if n>1 else 0


def source_directions(e,m,b,primes):
    f,data=basis(e)
    k,a,d,j,h=data
    q=pow(j,-1,k)
    ell=(j*q-1)//k
    pi=[sp.Integer(0)]*k
    pi[0]=-m
    pi[q]=sp.Rational(2)**(h*q-a*ell)
    H=b*matrix(pi,d).inv()
    mf=matrix(f,d)
    lattice=hermite_normal_form(mf)
    columns=[mf.col(i) for i in range(k)]
    reduced=lattice.T.lll().T
    columns.extend(reduced.col(i) for i in range(reduced.cols))
    for p in primes:
        for _ in count(1):
            companions=H*lattice
            require(all(dyadic(t) for t in companions),'safe full cofactor matrix')
            scale=lcm(*(F(t).denominator for t in companions))
            stack=lattice.col_join(sp.Matrix([[int(t*scale) for t in companions.row(i)] for i in range(k)]))
            kernel=mod_kernel(stack,p)
            extra=[lattice*n/p for n in kernel]
            require(all(t.q==1 for v in extra for t in v),'source-only forcing cancellation')
            require(all(dyadic(t) for v in extra for t in H*v),'source-only cofactor cancellation')
            extra=[sp.Matrix([int(t) for t in v]) for v in extra]
            following=hermite_normal_form(lattice.row_join(sp.Matrix.hstack(*extra))) if extra else lattice
            if following==lattice:
                break
            columns.extend(extra)
            reduced=following.T.lll().T
            columns.extend(reduced.col(i) for i in range(reduced.cols))
            lattice=following
    # Scale each direction only by a signed dyadic factor; keep its paired
    # integer-source cofactor. This removes duplicate directions harmlessly.
    seen=set()
    out=[]
    for v in columns:
        first=next((F(t) for t in v if t),None)
        if first is None:
            continue
        scale=(1 if first>0 else -1)*F(2)**v2(first)
        row=tuple(F(t)/scale for t in v)
        if row in seen:
            continue
        seen.add(row)
        out.append((row,tuple(F(t)/scale for t in H*v)))
    return out,data


def run(e,m,b,primes):
    e=tuple(e)
    dirs,data=source_directions(e,m,b,primes)
    k,a,d,j,h=data
    sx=states(e,m,b)
    oldrank=(period(e),max(abs(t) for t in sx))
    M=oldrank[1]
    sigma=1 if sx[0]>0 else -1
    stats=dict(planes=0,mixed=0,degenerate=0,rank_intervals=0,power_candidates=0,
               literal_candidates=0,cofactor_rejected=0,integral_candidates=0,
               nondyadic_combination=0,rank_interval_without_literal=0)
    outputs={}
    examples=[]
    for r,s in combinations(range(len(dirs)),2):
        u,hu=dirs[r]
        v,hv=dirs[s]
        pivot=next((i for i in range(1,k) if u[0]*v[i]-v[0]*u[i]),None)
        if pivot is None:
            continue
        det=u[0]*v[pivot]-v[0]*u[pivot]
        aa=[(v[pivot]*ui-u[pivot]*vi)/det for ui,vi in zip(u,v)]
        bb=[(-v[0]*ui+u[0]*vi)/det for ui,vi in zip(u,v)]
        ha=[(v[pivot]*ui-u[pivot]*vi)/det for ui,vi in zip(hu,hv)]
        hb=[(-v[0]*ui+u[0]*vi)/det for ui,vi in zip(hu,hv)]
        stats['planes']+=1
        constraints=[]
        for ai,bi,ci,di in zip(aa,bb,ha,hb):
            constraints.extend([(ai,bi,True),(sigma*ci-ai,sigma*di-bi,False),
                                ((M-2)*ai-sigma*ci,(M-2)*bi-sigma*di,False)])
        rankbox=interval(constraints)
        stats['rank_intervals']+=rankbox is not None
        mixed=next((i for i in range(k) if aa[i] and bb[i]),None)
        degenerate=mixed is None
        if degenerate:
            stats['degenerate']+=1
            if any(not power(ai if ai else bi) for ai,bi in zip(aa,bb)):
                candidates=[]
            else:
                delta=j*pivot%k
                offset=h*pivot-a*(j*pivot//k)
                candidates=[F(2)**z for z in range(offset-(a-k+delta),offset-delta+1)]
        else:
            stats['mixed']+=1
            candidates=affine_powers(aa[mixed],bb[mixed])
        congruence=cofactor_congruence(ha,hb)
        integral_in_box=False
        literal_in_box=False
        for x in candidates:
            stats['power_candidates']+=1
            f=[ai+bi*x for ai,bi in zip(aa,bb)]
            if not all(power(t) for t in f):
                continue
            w=literal(f,data)
            if w is None:
                continue
            stats['literal_candidates']+=1
            in_box=contains(rankbox,x)
            literal_in_box=literal_in_box or in_box
            hc=[ci+di*x for ci,di in zip(ha,hb)]
            safe=all(dyadic(t) for t in hc)
            modular=congruence is not None and mod_rational(x,congruence[1])==congruence[0]
            require(safe==modular,'full prime-power congruence agrees with all cofactor coordinates')
            if not safe:
                stats['cofactor_rejected']+=1
                continue
            stats['integral_candidates']+=1
            integral_in_box=integral_in_box or in_box
            w=min(w[i:]+w[:i] for i in range(k))
            y=states(w,m,b)
            require(all(t.denominator==1 for t in y),'actual target integrality')
            require(all(m*y[i]+b==2**w[i]*y[(i+1)%k] for i in range(k)),'literal closure')
            newrank=(period(w),max(abs(t) for t in y))
            require(in_box==(newrank[1]<M),'linear cofactor box is exact on integer targets')
            ac=(v[pivot]-v[0]*x)/det
            bc=(u[0]*x-u[pivot])/det
            nondyadic=not (dyadic(ac) and dyadic(bc))
            stats['nondyadic_combination']+=nondyadic
            if newrank<oldrank and period(w)>1:
                rec=dict(v=w,rank=newrank,states=y,plane=(r,s),pivot=pivot,
                         parameter=x,coefficients=(ac,bc),rank_interval=rankbox,
                         within_maximum_box=in_box,degenerate=degenerate,
                         congruence=congruence,forcing=f,cofactor=hc,
                         directions=(u,v),source_cofactors=(hu,hv),
                         nondyadic_combination=nondyadic)
                if w not in outputs or (nondyadic and not outputs[w]['nondyadic_combination']):
                    outputs[w]=rec
        if rankbox is not None and not literal_in_box:
            stats['rank_interval_without_literal']+=1
            if len(examples)<2:
                examples.append(dict(plane=(r,s),pivot=pivot,a=aa,b=bb,ha=ha,hb=hb,
                                     interval=rankbox,candidates=candidates,mixed=mixed,
                                     congruence=congruence))
    return dict(e=e,m=m,b=b,primes=primes,source_rank=oldrank,directions=len(dirs),
                stats=stats,descents=list(outputs.values()),gap_examples=examples)


def main():
    inputs=json.loads((OUTPUT/'saturation.json').read_text())
    inputs.append(json.loads((OUTPUT/'odd_gcd.json').read_text()))
    for r in inputs:
        if r['b']==-85:
            r['primes']=[7,29]
    output=[]
    for r in inputs:
        ans=run(r['e'],r['m'],r['b'],r['primes'])
        output.append(ans)
        (OUTPUT/'planes.json').write_text(json.dumps(output,indent=2,default=str)+'\n')
        print(ans['m'],ans['b'],ans['source_rank'],'planes',ans['stats']['planes'],
              'mixed/degenerate',ans['stats']['mixed'],ans['stats']['degenerate'],
              'rankbox',ans['stats']['rank_intervals'],'descents',len(ans['descents']),flush=True)
    old=json.loads((OUTPUT/'transport.json').read_text())['source_safe_descents']
    for hit in old:
        row=next(r for r in output if tuple(r['e'])==tuple(hit['e']) and r['m']==hit['m'] and r['b']==hit['b'])
        require(any(tuple(w['v'])==tuple(hit['v']) for w in row['descents']),
                'complete plane decoder retains each constructed saturation target')
    print('PASS: all thirteen saturation descents retained by complete plane decoding')


if __name__=='__main__':
    main()
