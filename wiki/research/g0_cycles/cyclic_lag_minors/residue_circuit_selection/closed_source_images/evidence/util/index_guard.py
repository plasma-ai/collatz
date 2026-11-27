"""Primitive cyclic filters can have unbounded nonnative image index."""

from evidence_support import OUT, ASSETS, require
from fractions import Fraction as F
from pathlib import Path
import json
import math
import sys

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
import shift_saturation as ss

w=[1,1,3];bits=ss.old.shortcut(w);n=len(bits)
require((n==5), 'exact obligation at line 13')
r,Q=ss.old.root_class(bits,0,2*n)
rows=ss.old.affine_rows(bits,list(range(2*n+1)))
out=[]
for p in (5,7,11,101,1009):
    require((all(p%d for d in range(2,math.isqrt(p)+1))), 'exact obligation at line 18')
    coeff={0:-p-1,1:p,n:1}
    require((math.gcd(*coeff.values())==1), 'exact obligation at line 20')
    vectors=[]
    for s in range(n):
        a=sum(c*rows[i+s][0] for i,c in coeff.items())
        b=sum(c*rows[i+s][1] for i,c in coeff.items())
        v=(a*r+b,a*(r+Q)+b)
        require((all(x.denominator==1 for x in v)), 'exact obligation at line 26')
        vectors.append(tuple(int(x) for x in v))
    basis,I,J,powers=ss.saturate(vectors)
    require((J%p==0), 'exact obligation at line 29')
    # On the closed source this is p times the adjacent difference; the
    # periodic closing residual contributes a rank-one row modulo p.
    x=F(19,5)
    for s in range(n):
        val=sum(c*(rows[i+s][0]*x+rows[i+s][1]) for i,c in coeff.items())
        expected=p*((rows[s+1][0]-rows[s][0])*x+rows[s+1][1]-rows[s][1])
        require((val==expected), 'exact obligation at line 36')
    out.append({"p":p,"support":sorted(coeff.items()),"l1":2*p+2,
                "full_window":[0,2*n],"nonnative_index":str(J),"index_divisible_by_p":True})
(OUT / "index_guard.json").write_text(json.dumps({"word":w,"filter":"X^n-1+p(X-1)",
    "cyclic_gcd":"X-1 for every nonzero p","cases":out,
    "scope":"unbounded index without a coefficient charge, even for one fixed actual rational unit word"},indent=2)+"\n")
print("PASS index guard:",[(x["p"],x["nonnative_index"]) for x in out])
