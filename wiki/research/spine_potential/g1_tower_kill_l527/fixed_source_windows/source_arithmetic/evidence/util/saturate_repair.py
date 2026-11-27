"""Saturate the formal coefficient kernel using its small rational rank.

Projection onto pivot coordinates identifies the rational row span with Q^k.
Each remaining coordinate gives one exact modular integrality condition.
Its whole kernel is obtained from a rank-one HNF including the modulus.
No factorization or large ambient unimodular transform is needed.
"""
from fractions import Fraction as F
from math import gcd, isqrt, lcm
from pathlib import Path
from flint import fmpz_mat, fmpq_mat
import json
from q_polynomial import system
from q_repair import form, model, need

from common import OUT as HERE


def saturation(B):
    rank=B.nrows();ambient=B.ncols()
    H=B.hnf()
    pivots=[next(j for j in range(ambient) if H[i,j]) for i in range(rank)]
    C=fmpz_mat([[B[i,j] for j in pivots] for i in range(rank)])
    D=fmpq_mat(C).inv()*fmpq_mat(B)
    Z=model.identity(rank)
    restrictions=0
    for j in range(ambient):
        values=[F(int(D[i,j].p),int(D[i,j].q)) for i in range(rank)]
        den=lcm(*(x.denominator for x in values))
        if den==1:continue
        coeff=[int(x*den) for x in values]
        images=[sum(int(Z[i,l])*coeff[l] for l in range(rank))%den for i in range(rank)]
        if not any(images):continue
        column=fmpz_mat([[x] for x in images]+[[den]])
        hh,uu=column.hnf(transform=True)
        need(uu*column==hh and abs(int(uu.det()))==1,'complete one-congruence transform')
        zero=[i for i in range(rank+1) if hh[i,0]==0]
        need(len(zero)==rank,'modulus makes one nonzero Smith coordinate')
        kernel=fmpz_mat([[uu[i,l] for l in range(rank)] for i in zero])
        index=den//gcd(den,*images)
        need(abs(int(kernel.det()))==index,'whole modular kernel index')
        Z=(kernel*Z).hnf()
        restrictions+=1
    result=fmpq_mat(Z)*D
    need(all(result[i,j].q==1 for i in range(rank) for j in range(ambient)), 'every ambient coordinate is integral')
    Sat=fmpz_mat([[int(result[i,j]) for j in range(ambient)] for i in range(rank)])
    transition=fmpq_mat(C)*fmpq_mat(Z).inv()
    need(all(transition[i,j].q==1 for i in range(rank) for j in range(rank)), 'original lattice is contained in saturation')
    need(transition*fmpq_mat(Sat)==fmpq_mat(B),'exact primitive closure reconstruction')
    index=abs(int(fmpz_mat([[int(transition[i,j]) for j in range(rank)] for i in range(rank)]).det()))
    reduced,change=Sat.lll(transform=True)
    need(change*Sat==reduced and abs(int(change.det()))==1,'whole primitive kernel size reduction')
    return reduced,dict(rank=rank,ambient=ambient,restrictions=restrictions,index=str(index),index_log=model.lg(index),pivots=pivots)


def main():
    depths=[16+i+isqrt(i) for i in range(83)]
    rows=[(depths[i],1,depths[i+1]+1) for i in range(82)]
    rho,anchors=model.source(rows,depths)
    fixed=rho,rows,[a[2] for a in anchors]
    records=[]
    for rec in json.loads((HERE/'q_repair.json').read_text()):
        r=rec['r'];t=rec['minimum_overhead']
        desc,variables,alive,core,c=system(r,overhead=t)
        index={variables[v]:i for i,v in enumerate(alive)}
        vectors=[]
        for f in rec['forms']:
            a=[0]*len(alive)
            for j,e,b in f['vector']:a[index[j,e]]=int(b)
            vectors.append(a)
        B=fmpz_mat(vectors)
        S,metadata=saturation(B)
        for i in range(S.nrows()):
            need(all(sum(int(S[i,j]) for j in row)==0 for row in core),'saturated vector keeps every literal coefficient condition')
        output=[]
        for i in range(S.nrows()):
            vv=[(*variables[v],str(S[i,j])) for j,v in enumerate(alive) if S[i,j]]
            output.append(form(r,vv,fixed))
        print(dict(r=r,saturation_index_log=metadata['index_log'],
                   forms=[{k:f[k] for k in ('paid_gain','logW','ternary_guard','max_polynomial_coefficient')} for f in output]),flush=True)
        records.append(dict(r=r,minimum_overhead=t,saturation=metadata,forms=output))
        (HERE/'q_saturated.json').write_text(json.dumps(records,indent=2))


if __name__=='__main__':main()
