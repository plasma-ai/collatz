"""Exact first tests of signed and inverse integral-unit repairs."""

from paths import OUTPUT, REPOSITORY, require
import json
from fractions import Fraction as F
from itertools import product
from pathlib import Path

from flint import fmpz_poly
from phase_minors import matrix_data, core, det
from full_algebra import require

OUT = OUTPUT


def scan(word,operator,mu=3,c=1):
    w,D,xs,B,q,H,powers,phase,initial,en=matrix_data(word,mu,c)
    K,A=len(w),sum(w)
    mod=fmpz_poly([-2]+[0]*(K-1)+[1])
    operator=operator % mod
    determinant=abs(int(mod.resultant(operator)))
    require(determinant==1,'integral unit index paid and equal to one')
    poly=(operator*fmpz_poly(initial)) % mod
    cc=[int(poly[r]) for r in range(K)]
    op=[int(z) for z in operator.coeffs()]
    L=max(sum(abs(op[(r-z)%K])*2**(r<z) for z in range(K)
              if (r-z)%K<len(op)) for r in range(K))
    def entry(r,z):
        return cc[(r-z)%K]*2**(r<z)
    best=None
    rec={}
    for n in (1,2,3):
        nonzero=zero=small=0
        best_n=None
        masks=[([0],[z]) for z in range(K)] if n==1 else [
            ([(-A*h*i)%K for i in range(n)],[(z-A*k*i)%K for i in range(n)])
            for h,k in product((1,2,3),repeat=2) for z in range(K)]
        for rr,ss in masks:
            if len(set(rr))<n or len(set(ss))<n:
                continue
            raw=entry(rr[0],ss[0]) if n==1 else det([[entry(r,z) for z in ss] for r in rr])
            if not raw:
                zero+=1;continue
            nonzero+=1
            nn=F(core(raw,mu),core(q,mu)**n)
            small+=nn<1
            if q==1:
                require(nn>=1,'ordinary raw polynomial-unit minor floor')
            if best_n is None or nn<best_n[0]:
                best_n=(nn,{'operator_coefficients':op,'rows':rr,'columns':ss,'degree':n,
                            'norm':str(nn),'norm_approx':float(nn),
                            'raw_integer_numerator':str(raw),'value':str(F(raw,(q*2**H)**n)),
                            'entry_clearing_H':H,'determinant_clearing_exponent':n*H,
                            'row_coefficient_L1_bound':L,'basis_determinant_absolute':1})
        rec[str(n)]={'nonzero':nonzero,'zero':zero,'subunit':small,
                     'best':None if best_n is None else best_n[1]}
        if best_n is not None and (best is None or best_n[0]<best[0]):
            best=best_n
    return {'degrees':rec,'subunit':sum(d['subunit'] for d in rec.values()),
            'best':None if best is None else best[1]}


def main():
    edited=json.loads((OUT/'edited_source.json').read_text())
    word=edited['word']
    K=len(word)
    operators=[]
    for s in (1,3,9,17):
        p=fmpz_poly([1]+[0]*(s-1)+[1])
        operators.extend([(f'plus{s}',p),(f'plus{s} squared',p**2)])
    # These are explicit inverses because (theta^s-1)*sum theta^(s*j)=1.
    for s in (3,6):
        p=fmpz_poly([int(r%s==0) for r in range(K-s+1)])
        operators.append((f'inverse-minus{s}',p))
        operators.append((f'minus1 squared / minus{s}',fmpz_poly([-1,1])**2*p))
    out={}
    for name,p in operators:
        val=scan(word,p)
        out[name]=val
        print(name,val['subunit'],val['best']['norm_approx'],val['best']['degree'],flush=True)
    (OUT/'polynomial_units.json').write_text(json.dumps(out,indent=2))
    print('PASS: signed/inverse unit first tests, including every paid coefficient',flush=True)


if __name__=='__main__':
    main()
