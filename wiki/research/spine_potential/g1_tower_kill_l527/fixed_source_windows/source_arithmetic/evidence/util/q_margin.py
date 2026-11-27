"""Repair only the two retained failed polynomial-image prices.

One extra formal degree is allowed and paid, then the complete integer
coefficient kernel is saturated before its source image is reduced.
"""
from math import isqrt
from flint import fmpz_mat
import json
from q_polynomial import ranktest, system
from q_repair import HERE, form, model, need
from saturate_repair import saturation


def main():
    depths=[16+i+isqrt(i) for i in range(83)]
    rows=[(depths[i],1,depths[i+1]+1) for i in range(82)]
    rho,anchors=model.source(rows,depths)
    fixed=rho,rows,[a[2] for a in anchors]
    records=[]
    for r,t in [(4,15),(6,33)]:
        rec=ranktest(r,'native',t,exact=True)
        desc,variables,alive,core,c=system(r,overhead=t)
        positions={variables[v]:i for i,v in enumerate(alive)}
        basis=[]
        for vv in rec['vectors']:
            a=[0]*len(alive)
            for j,e,b in vv:a[positions[j,e]]=int(b)
            basis.append(a)
        S,metadata=saturation(fmpz_mat(basis))
        output=[]
        for i in range(S.nrows()):
            need(all(sum(int(S[i,j]) for j in row)==0 for row in core),'whole coefficient equations after saturation')
            vv=[(*variables[v],str(S[i,j])) for j,v in enumerate(alive) if S[i,j]]
            output.append(form(r,vv,fixed))
        records.append(dict(r=r,overhead=t,saturation=metadata,forms=output))
        print(dict(r=r,overhead=t,rank=S.nrows(),saturation_index_log=metadata['index_log']),flush=True)
        (HERE/'q_margin.json').write_text(json.dumps(records,indent=2))


if __name__=='__main__':main()
