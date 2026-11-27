"""Independent direct-norm enumeration for the small source-path domains."""
from support import pc, require
import json
import math
import sys
from fractions import Fraction as F
from pathlib import Path

sys.set_int_max_str_digits(0)
from all_paths import optimize
from subset_consumer import norm_ratio


def audit(name,rows,q=3,sign=1):
    n=len(rows);full=(1<<n)-1;P=sum(r['D'] for r in rows);p=P;K=0;ts=[]
    source=q**P*int(rows[0]['u'])
    for r in rows:
        p-=r['D'];ts.append(sign*int(r['C'])*(1<<K)*q**p);K+=r['k']
    sums=[sum(t for j,t in enumerate(ts) if mask>>j&1) for mask in range(1<<n)]
    edges={};best=F(0);paths=0
    def visit(mask,ratio):
        nonlocal best,paths
        if mask==full:
            paths+=1;best=max(best,ratio);return
        remainder=full^mask;block=remainder
        while block:
            pair=(mask,block)
            if pair not in edges:
                a=source+sums[mask];b=sums[block]
                edges[pair]=norm_ratio([a,b,-a-b],q)
            visit(mask|block,ratio*edges[pair])
            block=(block-1)&remainder
    visit(0,F(1))
    dp=optimize(name,rows,q,sign)
    # Here every audited source is prime to q.
    require(int(rows[0]['u'])%q, "int(rows[0]['u'])%q")
    numerator=(1<<K) if sign==1 else q**P
    require(best==F(numerator,int(dp['optimal_cost'])), "best==F(numerator,int(dp['optimal_cost']))")
    print('DIRECT AUDIT',name,'ordered partitions',paths,'passed',flush=True)
    return dict(name=name,ordered_partitions=paths,edge_norms=len(edges),passed=True,
                best_ratio=str(best))
