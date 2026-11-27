"""Try to defeat a word-only monotone-cone repair with transient interleaving.

Primitive reduction is essential: a large unreduced minor proves nothing.
"""
from fractions import Fraction as F
from itertools import product
from math import gcd, log2
from pathlib import Path
import json
import random
import sys
from flint import fmpz_mat

HERE = Path(__file__).resolve().parents[1] / "output"
from common import require, realized
from common import full_pair
sys.set_int_max_str_digits(0)

f=[-1,-1,0,0,-1,0,1,0,0,1]
choices=[]
for initial in product((0,1), repeat=9):
    word=list(initial)
    while len(word)<27:
        v=-sum(f[i]*word[len(word)-9+i] for i in range(9))
        if v not in [0,1]:
            break
        word.append(v)
    if len(word)==27:
        choices.append(word)
require(choices,'transient binary channels')
print('binary channels',len(choices),flush=True)


def remainder_bounds(m,R):
    d=9*m
    coeff=[0]*(d+1)
    for j,v in enumerate(f):coeff[j*m]=v
    rem=[]
    for j in range(R+1):
        if j<d:
            r=[0]*d
            r[j]=1
        else:
            r=[0]*d
            for i,v in enumerate(coeff[:-1]):
                if v:
                    for a,t in enumerate(rem[j-d+i]):r[a]-=v*t
        rem.append(r)
    return coeff,rem,max(sum(map(abs,r)) for r in rem)


rng=random.Random(55213)
out=[]
sizes=list(map(int,sys.argv[1:])) if len(sys.argv)>1 else [8,16,24,32]
destination='interleaved_quotient_'+('_'.join(map(str,sizes)))+'.json' if len(sys.argv)>1 else 'interleaved_quotient.json'
for m in sizes:
    d=9*m
    k=d-1
    R=2*k
    channels=[rng.randrange(len(choices)) for _ in range(m)]
    word=[choices[channels[j % m]][j//m] for j in range(3*k)]
    coeff,rem,operator=remainder_bounds(m,R)
    require(all(sum(coeff[r]*word[r+j] for r in range(d+1))==0
                for j in range(len(word)-d)),'interleaved recurrence')
    C=fmpz_mat([[word[r+j] for j in range(k)] for r in range(d)])
    Z, nullity=C.transpose().nullspace()
    if nullity != 1:
        out.append(dict(m=m,k=k,channels=channels,rank_defect=int(nullity)))
        print('rank defect',m,nullity,flush=True)
        continue
    raw=[int(Z[r,0]) for r in range(d)]
    g=gcd(*raw)
    primitive=[v//g for v in raw]
    require(C.transpose()*fmpz_mat([[v] for v in primitive])==fmpz_mat(k,1),
            'primitive quotient relation')
    height=sum(map(abs,primitive))
    blocked=height>operator*4**k
    certs=[]
    row=coeff+[0]*(R-d)
    for p,q,chart in [(9,8,(1,5,2)),(243,128,(115,251,36)),
                      (2187,2048,(139,2363,128))]:
        ys=realized(p,q,word,chart)
        cert=full_pair(ys,word,row,p,q,chart,k)
        alpha=sum(v*p**r*q**(R-r) for r,v in enumerate(row))
        robust=p**k*abs(alpha)>q**(R+k)*sum(map(abs,row))
        certs.append(dict(p=p,q=q,robust_for_y_ge_1=robust,paid=cert))
    result=dict(m=m,k=k,R=R,d=d,channels=channels,word=''.join(map(str,word)),
                primitive_quotient=primitive,raw_content=g,l1=height,
                remainder_l1_operator=operator,proper_short_span_certified=blocked,
                log2_lower_per_k=(log2(height)-log2(operator))/k,
                ratio_repairs=certs)
    out.append(result)
    (HERE/destination).write_text(json.dumps(dict(channels=choices,tests=out),indent=2)+'\n')
    print(json.dumps(dict(m=m,k=k,operator=operator,proper=blocked,
                          log2_lower_per_k=result['log2_lower_per_k'],
                          robust=[c['robust_for_y_ge_1'] for c in certs])),flush=True)
    if blocked:
        break

(HERE/destination).write_text(json.dumps(dict(channels=choices,tests=out),indent=2)+'\n')
