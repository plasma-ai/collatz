"""Best repair after a single-scale unit family and unit-pivot rule fail.

Six declared products (theta^s-1)(theta^t-1), s<t in {1,2,3,6}.
The two factors are proved integral units; there is no dropped index.
"""

from paths import OUTPUT, REPOSITORY, require
import json
from fractions import Fraction as F
from itertools import combinations, product
from pathlib import Path

from flint import fmpz_poly
from phase_minors import matrix_data, core, det
from units import step
from full_algebra import require

OUT = OUTPUT


def mixed(word,mu=3,c=1):
    w,D,xs,B,q,H,powers,phase,initial,en=matrix_data(word,mu,c)
    K,A=len(w),sum(w)
    output=[]
    best=None
    for s,t in combinations([d for d in (1,2,3,6) if d<K and K%d==0],2):
        cc=step(step(initial,s),t)
        operator=fmpz_poly([-1]+[0]*(s-1)+[1])*fmpz_poly([-1]+[0]*(t-1)+[1])
        mod=fmpz_poly([-2]+[0]*(K-1)+[1])
        require(abs(int(mod.resultant(operator)))==1,'mixed unit determinant')
        def entry(r,z):
            return cc[(r-z)%K]*2**(r<z)
        op={'factors':[s,t],'operator_coefficients':[int(a) for a in operator.coeffs()],
            'degrees':{}}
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
                    require(nn>=1,'ordinary mixed-unit norm floor')
                if best_n is None or nn<best_n[0]:
                    best_n=(nn,{'factors':[s,t],'operator_coefficients':op['operator_coefficients'],
                                'rows':rr,'columns':ss,'degree':n,'norm':str(nn),'norm_approx':float(nn),
                                'raw_integer_numerator':str(raw),'value':str(F(raw,(q*2**H)**n)),
                                'entry_clearing_H':H,'determinant_clearing_exponent':n*H,
                                'row_coefficient_L1_bound':9})
            op['degrees'][str(n)]={'nonzero':nonzero,'zero':zero,'subunit':small,
                                  'best':None if best_n is None else best_n[1]}
            if best_n is not None and (best is None or best_n[0]<best[0]):
                best=best_n
        output.append(op)
    return {'operators':output,'subunit':sum(a['subunit'] for op in output for a in op['degrees'].values()),
            'best':None if best is None else best[1]}


def main():
    from sources import SOURCES
    edited=json.loads((OUT/'edited_source.json').read_text())
    cases=[('targeted edit2',edited['word'],3,1)]+[
        z for z in SOURCES if z[0] in ('original 306','modified 306','third 306',
                                    'native 3x-1 at 17','5x+1 at 13','5x+1 at 17')]
    out={}
    for name,w,mu,c in cases:
        z=mixed(w,mu,c)
        out[name]=z
        print(name,'mixed',z['subunit'],None if not z['best'] else
              [z['best']['norm_approx'],z['best']['factors'],z['best']['degree']],flush=True)
    (OUT/'mixed_units.json').write_text(json.dumps(out,indent=2))
    print('PASS: mixed unit operators and declared minor families',flush=True)


if __name__=='__main__':
    main()
