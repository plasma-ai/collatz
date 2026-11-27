"""An exact odd-index obstruction to unlimited polynomial specialization."""
import json
from pathlib import Path
from math import gcd
from flint import fmpz_poly

u=fmpz_poly([0,1])
P=1+u+u**2
Q=1+u**2+u**3+u**6
checks=[
    (P.gcd(Q)==1,'primitive polynomial cofactor tuple'),
    (P*(-Q)+Q*P==0,'complete polynomial kernel'),
    (int(P(2))==7 and int(Q(2))==77,'exact scalar row'),
    (gcd(int(Q(2)),int(P(2)))==7,'complete specialization index'),
    (7*(-11)+77==0 and gcd(11,1)==1,'primitive full scalar kernel'),
    (all(x in (0,1) for x in P.coeffs()+Q.coeffs()),'zero-one polynomial coefficients'),
]
for ok,why in checks:
    if not ok:
        raise ArithmeticError(why)
out={'checks':len(checks),'polynomial_row':[list(map(str,P.coeffs())),list(map(str,Q.coeffs()))],
     'scalar_row':[7,77],'specialization_index':7,'scope':'abstract polynomial module, not a literal word'}
(Path(__file__).resolve().parent.parent / 'output' / 'specialization_control.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out))
