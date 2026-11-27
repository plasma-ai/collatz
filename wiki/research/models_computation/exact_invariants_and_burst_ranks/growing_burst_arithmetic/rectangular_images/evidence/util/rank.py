"""Exhaust the new image-rank implication on small finite increment words."""
import itertools
import json
from flint import fmpz_mat, ctx

ctx.threads=1

def check():
    total=nonzero=rank_deficient=0
    for n in range(2,6):
        for tail in itertools.product((0,1),repeat=2*n-1):
            u=[0,*tail]
            qs=[0]
            for x in u:
                qs.append(qs[-1]+x)
            hdet=fmpz_mat([[u[1+i+j] for j in range(n)] for i in range(n)]).det()
            for t in range(1,n):
                mat=[[u[h+j] for j in range(n+1)] for h in range(1,t+1)]
                rank=fmpz_mat(mat).rank()
                image_rank=fmpz_mat(mat+[[1]*(n+1),[qs[t+1+j] for j in range(n+1)]]).rank()-rank
                if hdet and image_rank!=2:
                    raise ArithmeticError((n,t,u,"nonzero increment minor did not force rank two"))
                total+=1
                nonzero+=bool(hdet)
                rank_deficient+=image_rank<2
    if not nonzero or not rank_deficient:
        raise ArithmeticError("vacuous coverage")
    return total, nonzero, rank_deficient
