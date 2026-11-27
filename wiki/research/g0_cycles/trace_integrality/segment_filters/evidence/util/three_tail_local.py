"""Bounded-tail polynomial suppliers, including full-D unit denominators.

Enumerate all normalized {0,...,levels-1} output-height tables on a row
basis. Dependent windows and every cyclic adjacent-letter transition are
checked, so the test is complete at the stated degree and height alphabet.
"""

from checks import require
from fractions import Fraction as F
from itertools import product
from math import lcm
from pathlib import Path
import json
import sympy as sp

ROOT = Path(__file__).resolve().parents[1] / "output"
ROOT.mkdir(parents=True, exist_ok=True)


def windows(length, extra):
    trans={0:[(2,1)],1:[(1,2)],2:[(2,3)],3:[(1,0)]}
    if extra:
        trans[3].append((1,4))
        for n in range(extra):
            trans[4+n]=[(2,0)] + ([(2,5+n)] if n+1<extra else [])
    paths={(s,()) for s in trans}
    for _ in range(length):
        paths={(n,w+(a,)) for s,w in paths for a,n in trans[s]}
    return sorted({w for _,w in paths})


def row(w):
    out=[1]
    for a in w:out.append(out[-1]*2**a)
    return out


def sixfree(n):
    for p in (2,3):
        while n%p==0:n//=p
    return n


def run(degree,levels,extra):
    patterns=windows(degree,extra)
    M=sp.Matrix([row(w) for w in patterns])
    piv=list(M.T.rref()[1])
    require((len(piv)==degree+1), 'three_tail_local: len(piv) == degree + 1')
    inverse=M[piv,:].inv()
    dep=M*inverse
    rr=[[F(x) for x in dep.row(i)] for i in range(dep.rows)]
    ii=[[F(x) for x in inverse.row(i)] for i in range(inverse.rows)]
    check=sorted((i for i in range(len(patterns)) if i not in piv),
                 key=lambda i:sum(x!=0 for x in rr[i]))
    allowed={2**h for h in range(levels)}
    edges=windows(degree+1,extra)
    found=[];power=0;legal=0
    for base in product(sorted(allowed),repeat=degree+1):
        if any(sum(a*b for a,b in zip(rr[i],base)) not in allowed for i in check):continue
        vals=[sum(a*b for a,b in zip(r,base)) for r in rr]
        power+=1
        heights={w:int(z).bit_length()-1 for w,z in zip(patterns,vals)}
        if any(w[0]+heights[w[1:]]-heights[w[:-1]]<1 for w in edges):continue
        legal+=1
        coeff=[sum(a*b for a,b in zip(r,base)) for r in ii]
        residue=sum(c*(-2)**j for j,c in enumerate(coeff))
        den=lcm(*(c.denominator for c in coeff),(residue/5).denominator)
        # Five must not be inverted: otherwise the original obstruction was
        # bypassed, not removed. Other primes are recorded for the full-D test.
        if den%5==0:continue
        found.append(dict(coefficients=list(map(str,coeff)),at_minus_two=str(residue),
                          denominator=den,sixfree_denominator=sixfree(den),
                          heights=[dict(word=w,height=heights[w]) for w in patterns]))
    out=dict(degree=degree,levels=levels,max_extra=extra,patterns=len(patterns),
             assignments=levels**(degree+1),power=power,legal=legal,filters=found)
    print('local',degree,levels,'extra',extra,'patterns',len(patterns),
          'power',power,'legal',legal,'filters',len(found),flush=True)
    return out


def main():
    out=[run(5,2,1)]
    require((any(r['coefficients']==['2','1/2','0','0','0','-1/128']
               for r in out[0]['filters'])), "three_tail_local: any((r['coefficients'] == ['2', '1/2', '0', '0', '0', '-1/128'] for r in out[0]['filters']))")
    for d in range(2,12):out.append(run(d,2,2))
    for d in (4,5,6,7,8):out.append(run(d,3,2))
    (ROOT/'three_tail_local.json').write_text(json.dumps(out,indent=2)+'\n')


if __name__=='__main__':main()
