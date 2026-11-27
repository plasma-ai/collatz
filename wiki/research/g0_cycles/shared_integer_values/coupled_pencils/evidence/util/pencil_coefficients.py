"""Exact integer coefficient content of the actual two-state resultant pencil.

Interpolation is in Q[T] and every recovered coefficient is checked integral.
This computes coefficients, not a gcd of the evaluated values.
"""
from pathlib import Path
from math import gcd, factorial
from collections import Counter
import sys
import json
import time
from flint import fmpz_poly, fmpq_poly

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "output"
OUT.mkdir(exist_ok=True)
sys.path.insert(0, str(HERE))
from lane_carries import A, require
from source_diagnostics import words


def pencil(anchor, first, second):
    degree = anchor.degree()
    evaluations = [int(anchor.resultant(first+t*second)) for t in range(degree+1)]
    # The determinant is polynomial of degree at most degree in T.
    result = fmpq_poly()
    falling = fmpq_poly([1])
    diff = evaluations[:]
    for j in range(degree+1):
        result += falling*diff[0]/factorial(j)
        falling *= fmpq_poly([-j, 1])
        diff = [b-a for a, b in zip(diff, diff[1:])]
    require(all(c.denominator == 1 for c in result), "integer pencil coefficients")
    exact = fmpz_poly([int(c.numerator) for c in result])
    for t in (-2, degree+2):
        require(exact(t) == anchor.resultant(first+t*second), "out-of-grid interpolation replay")
    content = 0
    for coefficient in exact:
        content = gcd(content, int(coefficient))
    require(content > 0, "nonzero resultant pencil")
    return content, exact


def inspect(word):
    word, eps, ff = A.normalize(list(word))
    h0, _ = A.stabilize(ff, eps)
    h1, _ = A.stabilize([2*v for v in h0], eps)
    dd, ns = A.numerators(word)
    gg = gcd(dd, ns[0])
    pp = fmpz_poly([-3*2**sum(word)]+[0]*len(word)+[1])
    content, poly = pencil(pp, A.polynomial(h0, eps), A.polynomial(h1, eps))
    jj = A.core(content)
    c2 = gcd(A.core(A.norm(ff, eps, True)),
             A.core(A.norm(h0, eps)), A.core(A.norm(h0, eps, True)),
             A.core(A.norm(h1, eps)), A.core(A.norm(h1, eps, True)))
    coupled = gcd(c2, jj)
    require(jj % gg == 0 and coupled % gg == 0, "full true content retained")
    require(c2 % coupled == 0, "coupling refines the old certificate")
    return dict(word=word, D=dd, g=gg, C2=c2, pencil_core=jj, coupled=coupled,
                old_capped_surplus=gcd(dd, c2)//gg,
                new_capped_surplus=gcd(dd, coupled)//gg,
                D_part_strict=gcd(dd, coupled)<dd, full_strict=coupled<dd,
                pencil_degree=poly.degree())


def controls():
    seventeen=[1,1,1,1,1,2,1,1,2,1,2,3,2,1,1,1,5]
    data=[('unit trivial',[2],3,1),('minus through 5',[1,2],3,-1),
          ('minus through 17',[1,1,1,2,1,1,4],3,-1),
          ('five through 13',[1,1,5],5,1),('five through 17',[1,3,3],5,1),
          ('offset five short',[1,2,2],3,5),('offset five seventeen',seventeen,3,5),
          ('offset 59',[1,2,1,2,1,3],3,59),('offset 47',[1,1,1,4],3,47)]
    rows=[]
    for label, word, multiplier, force in data:
        word, eps, ff=A.normalize(list(word))
        forcing=[force*v for v in ff]
        dd, nn, xx=A.forced_source(forcing,eps,multiplier)
        require(all(x.denominator==1 and x>0 for x in xx), 'physical integer source')
        if dd>0 and force>0:
            h0=A.generic_stabilize(forcing,eps,multiplier)
            h1=A.generic_stabilize([2*v for v in h0],eps,multiplier)
            mode='actual legal stabilization'
        else:
            # The positive dissipation theorem does not apply to these signed
            # controls. Test only the algebraic consumer, with the actual
            # integral source as u, so 2f-Mu=f.
            h0=h1=forcing
            mode='algebraic consumer with u=x; no positive-stabilization assertion'
        h2=(A.generic_stabilize([2*v for v in h1],eps,multiplier)
            if dd>0 and force>0 else forcing)
        anchor=fmpz_poly([-multiplier*2**sum(word)]+[0]*len(word)+[1])
        require(int(anchor(multiplier))%abs(dd)==0 and all(
                    int(A.polynomial(h,eps)(multiplier))%abs(dd)==0
                    for h in (h0,h1,h2)),
                'three-state pencil consumer retains the full physical denominator')
        cc,_=pencil(anchor,A.polynomial(h0,eps),A.polynomial(h1,eps))
        core=A.generic_core(cc,multiplier)
        require(core % abs(dd) == 0, 'physical integral control retained with full denominator')
        rows.append(dict(name=label,D=dd,core=core,mode=mode))
    return rows


def main(kmax):
    start=time.monotonic()
    counts=Counter()
    exceptions=[]
    refinements=[]
    for word,_,_ in words(kmax):
        row=inspect(word)
        counts['sources']+=1
        for key in ('D_part_strict','full_strict'):
            counts[key]+=row[key]
        counts['strict_refinements']+=row['coupled']<row['C2']
        if row['coupled']<row['C2']:refinements.append(row)
        if row['old_capped_surplus']>1 or row['new_capped_surplus']>1 or not row['full_strict']:
            exceptions.append(row)
        if counts['sources']%1000==0:
            print(json.dumps(dict(progress=counts['sources'],seconds=time.monotonic()-start)),flush=True)
    neutral36=[3,1,1,3,1,1,2,2,1,2,2,1,3,1,1,2,2,1,
               2,2,1,3,1,1,3,1,1,2,2,1,2,2,1,2,2,1]
    ones={3,6,9,13,16,19,23,26,29,32,35,39,42,45,48}
    rotation49=[1 if j in ones else 2 for j in range(49)]
    held=[inspect(w) for w in [neutral36,rotation49]]
    result=dict(maximum_K=kmax,counts=dict(counts),exceptions=exceptions,refinements=refinements,
                held_witnesses=held,controls=controls(),elapsed=time.monotonic()-start)
    (OUT/'compact_pencils_full.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2),flush=True)

    return result


if __name__=='__main__':
    main(int(sys.argv[1]) if len(sys.argv)>1 else 11)
