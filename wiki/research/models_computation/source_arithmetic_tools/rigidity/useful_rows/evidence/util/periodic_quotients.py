"""A structured obstruction to word-only cheap spanning.

At period d=k+1, grouping coefficients by their residue class maps the
kernel onto the rank-one cofactor relation of a d-by-k circulant section.
Any Q-spanning set contains a row of l1 norm at least that primitive
cofactor norm. This is a finite-word obstruction, not a fixed-source one.
"""
import json
import random
import sys
from math import gcd, log2
from pathlib import Path
from flint import fmpz_mat

HERE = Path(__file__).resolve().parents[1] / "output"
from common import realized,require

rng=random.Random(945411)
out=[]
for k in [16,32,48,64,96,128]:
    d=k+1
    base=[rng.randrange(2) for _ in range(d)]
    C=[[base[(i+j)%d] for j in range(k)] for i in range(d)]
    cof=[(-1)**i*int(fmpz_mat(C[:i]+C[i+1:]).det()) for i in range(d)]
    g=0
    for c in cof:g=gcd(g,c)
    require(g>0,'full column rank')
    m=[c//g for c in cof]
    require(all(sum(m[i]*C[i][j] for i in range(d))==0 for j in range(k)),
            'cofactor relation')
    height=sum(abs(c) for c in m)
    # Its zero-padded lift proves the aggregate image is nonzero.
    # Conversely sum |lambda| >= sum |aggregate(lambda)| >= height
    # whenever aggregate(lambda) !=0. Any full spanning set needs one.
    R=2*k
    word=[base[i%d] for i in range(R+k)]
    ys=realized(243,128,word,(115,251,36))
    repeated_bound=243**d*(ys[0]+1)
    require(128**len(word)<=repeated_bound,'finite periodic source floor')
    # Repair of the spanning proposal: the expensive direction is not
    # needed for usefulness. The duplicate-row difference is positive
    # at this same source, with norm two and contact 3k-d.
    contact=len(word)-d
    phi=ys[d]-ys[0]
    require(phi>0 and phi%128**contact==0,'cheap useful period row')
    N=(36*ys[0]-251)//115
    alpha=243**d-128**d
    carry=128**d*ys[d]-243**d*ys[0]
    ao,bo=115*alpha,251*alpha+36*carry
    refund=gcd(ao,bo)
    require(ao*N+bo==36*128**d*phi,'period row original pullback')
    out.append(dict(k=k,R=R,period=d,base=''.join(map(str,base)),
                    primitive_cofactor=m,cofactor_gcd=g,l1_lower=height,
                    log2_lower_per_k=log2(height)/k,
                    exceeds_4_to_k=height>4**k,
                    native_y0=str(ys[0]),native_y0_bits=ys[0].bit_length(),
                    cheap_useful_row_degree=d,cheap_useful_row_l1=2,
                    cheap_useful_row_contact=contact,
                    cheap_useful_row_original_pair=[ao,bo],
                    cheap_useful_row_full_gcd=refund,
                    cheap_useful_row_primitive_value=(ao*N+bo)//refund,
                    finite_periodic_source_floor_verified=True))

(HERE/'periodic_quotients.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps([{key:value for key,value in row.items()
                   if key not in ['primitive_cofactor','native_y0',
                                  'cheap_useful_row_original_pair',
                                  'cheap_useful_row_full_gcd',
                                  'cheap_useful_row_primitive_value']}
                  for row in out],indent=2))
