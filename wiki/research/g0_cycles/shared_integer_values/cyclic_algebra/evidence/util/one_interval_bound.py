"""Exact finite leg of the admissible one-slot-interval exclusion.

The infinite leg is conditional on the recorded L328 logarithm estimate.
This executable proves only its finite comparisons and residual cases.
"""
from math import gcd
import json
from structural_checks import interval
from member_tests import word_data


def require(condition,message):
    if not condition:
        raise RuntimeError(message)


require(25**512 > 17**512*720**2*512**28,"large-K boundary")
require(25*512**28 > 17*513**28,"large-K monotonicity")
residual=[];covered=0;inapplicable=0
for k in range(2,512):
    e=(3**k).bit_length()
    require(2**(e-1)<3**k<2**e,"exact ceiling")
    # A unit integer countercycle has every odd value at least five.
    if 2**e*5**k > 16**k:
        inapplicable+=1
        continue
    d=2**e-3**k
    if d*d*25**k > 153**k:
        covered+=1
    else:
        residual.append((k,e,gcd(k,e)))
require(residual==[(3,5,1),(5,8,1),(10,16,2)],"finite residual list")
small=[]
for k,e,g in residual:
    require(2**(e+1)*5**k >16**k,"residual larger total")
    if g!=1:
        continue
    d=2**e-3**k
    for a in range(1,e-k):
        for b in range(a+1,e-k+1):
            w,O=interval(k,e,a,b)
            require(min(w)>=1,"positive letters")
            require(O%d!=0,"necessary norm divisibility fails")
            small.append({"K":k,"E":e,"a":a,"b":b,"word":w,
                          "D":d,"norm":O,"C":word_data(w)[4]})
print(json.dumps({"status":"pass","boundary":512,
                  "finite_K_with_coarse_bound":covered,
                  "finite_K_no_16_over_5_cell":inapplicable,
                  "coarse_residual_cells":residual,
                  "coprime_residual_profiles":small}))
