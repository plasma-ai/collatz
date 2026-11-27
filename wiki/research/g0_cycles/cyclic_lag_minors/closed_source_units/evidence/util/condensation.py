"""One fully charged fraction-free condensation step after the failed pivot.

P_uv is the cubic bordering a fixed quadratic pivot.  The quartic identity
pivot*Q = P_anchor*P_uv-P_u,anchor*P_anchor,v keeps every q and 2 power.
"""

from paths import OUTPUT, REPOSITORY, require
import json
from fractions import Fraction as F
from pathlib import Path

from flint import fmpz_mat
from phase_minors import matrix_data,core,det
from units import step
from full_algebra import require

OUT = OUTPUT


def run(word,pivot,anchor):
    w,D,xs,B,q,H,powers,phase,cc,en=matrix_data(word,3,1)
    K=len(w)
    for _ in range(pivot['power']):
        cc=step(cc,pivot['s'])
    en=lambda r,z:cc[(r-z)%K]*2**(r<z)
    rr,ss=pivot['rows'],pivot['columns']
    p=det([[en(r,z) for z in ss] for r in rr])
    ur,vc=anchor['rows'][-1],anchor['columns'][-1]
    rows=[r for r in range(K) if r not in rr]
    cols=[z for z in range(K) if z not in ss]
    border={(r,z):det([[en(i,j) for j in ss+[z]] for i in rr+[r]]) for r in rows for z in cols}
    a=border[ur,vc]
    require(str(a)==anchor['raw_integer_numerator'],'retained cubic anchor')
    nonzero=zero=small=0
    best=None
    checked=0
    for r in rows:
        if r==ur:
            continue
        for z in cols:
            if z==vc:
                continue
            numerator=a*border[r,z]-border[ur,z]*border[r,vc]
            require(numerator%p==0,'exact paid condensation division')
            raw=numerator//p
            if checked<20:
                literal=int(fmpz_mat([[en(i,j) for j in ss+[vc,z]] for i in rr+[ur,r]]).det())
                require(literal==raw,'direct quartic determinant agrees')
                checked+=1
            if raw==0:
                zero+=1;continue
            nonzero+=1
            nn=F(core(raw),q**4)
            small+=nn<1
            if best is None or nn<best[0]:
                best=(nn,{'rows':rr+[ur,r],'columns':ss+[vc,z],'degree':4,
                          's':pivot['s'],'power':pivot['power'],
                          'raw_integer_numerator':str(raw),'value':str(F(raw,(q*2**H)**4)),
                          'norm':str(nn),'norm_approx':float(nn),
                          'entry_clearing_H':H,'determinant_clearing_exponent':4*H,
                          'row_coefficient_L1_bound':9})
    return {'nonzero':nonzero,'zero':zero,'subunit':small,'best':best[1],
            'declared_rows':len(rows)-1,'declared_columns':len(cols)-1,
            'direct_quartic_checks':checked}


def main():
    ed=json.loads((OUT/'edited_source.json').read_text())
    p=json.loads((OUT/'unit_pivots.json').read_text())
    result=run(ed['word'],ed['best'],p['pivot_repair']['targeted edit2']['best'])
    (OUT/'condensation.json').write_text(json.dumps(result,indent=2))
    print(result['nonzero'],result['zero'],result['subunit'],result['best']['norm_approx'],flush=True)
    print('PASS: exact condensation, direct quartic witnesses, and charged degree-four family',flush=True)


if __name__=='__main__':
    main()
