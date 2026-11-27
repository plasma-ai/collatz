"""Finite exact search for local filters after paired smoothing.

The intermediate language is (21)^2 2^r, r>=0. A dyadic polynomial F
with F(-2) in 5 Z[1/2] removes the sole possible fifth of every actual
intermediate cofactor. Seek F whose forcing output is pointwise a power
of two, with every literal target exponent positive. The basis search
is complete for the stated degree and the normalized height alphabet.
"""

from checks import require
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json
import sympy as sp

ROOT = Path(__file__).resolve().parents[1] / "output"
ROOT.mkdir(parents=True, exist_ok=True)


def words(length,short):
    transitions={0:[(2,1)],1:[(1,2)],2:[(2,3)],
                 3:[(1,0),(1,4)],4:[(2,0)] if short else [(2,0),(2,4)]}
    paths={(s,()) for s in transitions}
    for _ in range(length):
        paths={(n,w+(label,)) for s,w in paths for label,n in transitions[s]}
    return sorted({w for _,w in paths})


def row(w):
    out=[1]
    for a in w:out.append(out[-1]*2**a)
    return out


def smooth(n):
    for p in (2,3):
        while n%p==0:n//=p
    return n==1


def run(degree,levels,short):
    patterns=words(degree,short)
    M=sp.Matrix([row(w) for w in patterns])
    piv=list(M.T.rref()[1]);r=len(piv)
    require((r==degree+1), 'local_filters: r == degree + 1')
    B=M[piv,:]
    inv=B.inv()
    R=M*inv
    rows=[[F(x) for x in R.row(i)] for i in range(R.rows)]
    inverse=[[F(x) for x in inv.row(i)] for i in range(inv.rows)]
    # Most rejected candidates fail a short dependent row.
    check_order=sorted((i for i in range(len(patterns)) if i not in piv),
                       key=lambda i:sum(x!=0 for x in rows[i]))
    allowed={2**h for h in range(levels)}
    edgewords=words(degree+1,short)
    found=[];power_tables=0;legal=0;smooth_filters=0
    for values in product(sorted(allowed),repeat=r):
        if any(sum(a*v for a,v in zip(rows[i],values)) not in allowed for i in check_order):
            continue
        allvalues=[sum(a*v for a,v in zip(rr,values)) for rr in rows]
        power_tables+=1
        heights={w:int(z).bit_length()-1 for w,z in zip(patterns,allvalues)}
        if any(w[0]+heights[w[1:]]-heights[w[:-1]]<1 for w in edgewords):
            continue
        legal+=1
        coeff=[sum(a*v for a,v in zip(rr,values)) for rr in inverse]
        if not all(smooth(x.denominator) for x in coeff):
            continue
        smooth_filters+=1
        residue=sum(c*(-2)**i for i,c in enumerate(coeff))
        if not smooth((residue/5).denominator):
            continue
        found.append(dict(coefficients=list(map(str,coeff)),at_minus_two=str(residue),
                          heights=[dict(word=w,height=heights[w]) for w in patterns]))
    out=dict(degree=degree,levels=levels,short_tails=short,patterns=len(patterns),
             assignments=levels**r,power_tables=power_tables,legal=legal,
             smooth_filters=smooth_filters,absorbing=found)
    print('filter',degree,levels,'short',short,'patterns',len(patterns),
          'power',power_tables,'legal',legal,'absorbing',len(found),flush=True)
    return out


def main():
    out=[run(5,2,True)]
    expected=['2','1/2','0','0','0','-1/128']
    require((any(x['coefficients']==expected for x in out[0]['absorbing'])), "local_filters: any((x['coefficients'] == expected for x in out[0]['absorbing']))")
    for degree in (2,3,4,5,6,7,8):
        out.append(run(degree,2,False))
    for degree in (4,5,6,7):
        out.append(run(degree,3,False))
    (ROOT/'local_filters.json').write_text(json.dumps(out,indent=2)+'\n')


if __name__=='__main__':
    main()
