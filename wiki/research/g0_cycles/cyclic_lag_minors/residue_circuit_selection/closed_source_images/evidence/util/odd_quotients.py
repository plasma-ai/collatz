"""Decide the parallel-form prerequisite on all prescribed odd pairs."""

from evidence_support import OUT, ASSETS, require
from fractions import Fraction as F
from pathlib import Path
import json
import math
import sys

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
import exact_flow as ef
sys.path.insert(0,str(HERE))
import divisor_geometry as dg

specs=[("original 306",0,24,8,6),("modified 306",-208,59,6,8),
       ("third 306",-168,96,10,6),("long trial 1",-610,20,4,8),
       ("long trial 3",-46,22,8,6)]
out=[]
for spec in specs:
    c=ef.context(*spec)
    best=None;passing=[];maxbits=0
    for p,q,_ in c["paths"]:
        o=c["vec"]({p:1,q:-1})
        Z,E=dg.bound(o,c["tl"],c["th"])
        maxbits=max(maxbits,math.ceil(Z).bit_length())
        g=math.gcd(*o)
        rec={"pair":[p,q],"E":str(E),"full_gcd":str(g),
             "native_gcd":str(ef.old.native_part(g)),
             "finite_shift_divisor_bound_bits":math.ceil(Z).bit_length()}
        if best is None or E<best[0]:
            best=(E,rec)
        if E<1:
            actual=sum(coeff*(c["rows"][i][0]*F(c["nums"][0],c["D"])+c["rows"][i][1])
                       for i,coeff in ((p,1),(q,-1)))
            require((actual and abs(actual)<g), 'exact obligation at line 34')
            passing.append(rec)
    out.append({"name":spec[0],"full_window":[c["L"],c["R"]],
                "pair_count":len(c["paths"]),"primitive_quotient_passes":passing,
                "minimum_E":best[1] if best else None,
                "largest_finite_shift_divisor_bound_bits":maxbits,
                "scope":"all prescribed odd pairs of this exact graph; not arbitrary contexts or full divisor-pair decisions"})
    print(spec[0],"pairs",len(c["paths"]),"parallel prerequisite passes",len(passing),
          "finite-bound bits at most",maxbits,flush=True)
(OUT / "odd_quotients.json").write_text(json.dumps(out,indent=2)+"\n")
