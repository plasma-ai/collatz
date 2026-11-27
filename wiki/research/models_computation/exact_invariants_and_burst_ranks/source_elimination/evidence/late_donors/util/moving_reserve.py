"""Exact checks of the moving-cut all-word reserve inequalities.

The all-word argument is written in the moving-cut reserve account; no finite census replaces it.
"""
from fractions import Fraction as F
from pathlib import Path
HERE=Path(__file__).resolve().parent
OUT=HERE.parent/'output'
OUT.mkdir(exist_ok=True)
import json

def need(ok, message):
    if not ok:
        raise ArithmeticError(message)

rows=[]
for tag,a,c,m,nu,delta,Gmin,rel in [
    ('J1',12,14,9,1,1,8,F(7,32)),
    ('J2',18,20,20,2,0,16,F(5,16)),
]:
    need(F(c,m)**3 < 3**(delta+1), 'integer exponent bound')
    need(F(a*a,2**delta)*F(8,9)**nu == Gmin**2, 'leading square bound')
    need(F(c,a)*F(3,2)**nu/F(8) == rel, 'shadow relative bound')
    checks=0
    for h in range(65):
        L=2*h+nu
        for o in range(L+1):
            ell=max(o,(3*o-delta+1)//2)
            ratio=F(a*2**ell*9**h,2**(3*h)*3**o)
            need(ratio>=Gmin,'minimum allowed length pays no rank')
            checks+=1
    lower=Gmin*(1-rel)
    need(lower>1 and F(2,3)*lower-F(1,3)>1,'one further odd still too large')
    rows.append(dict(branch=tag,first_possible_payer_odds=f'2h+{nu+2}',
                     head_lower_multiple=str(lower),finite_inequality_checks=checks))
out={'rows':rows,'scope':'every native inverse word with o<=2h+nu+1 fails original price; later words remain open'}
(OUT/(Path(__file__).stem+'.json')).write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
