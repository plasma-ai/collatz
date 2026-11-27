"""Exact lattice interface for the sibling image-counting tool, with price."""
from pathlib import Path
from evidence_paths import output_path
from math import gcd
import json
from sympy import Matrix,gcdex
import hankel_pairs as pp
al,ad,ker,ar=pp.al,pp.ad,pp.ker,pp.ar


def main():
    z,T,R=28,6,1;n=R+1;S=n+1;J=n;L=T+S+J
    H=ker.generalized_history(z,1000,3,1,False);rho=[2**(S-t) for t in range(S+1)]
    C=[[H[T+t+j][0] for t in range(S+1)] for j in range(n)]
    K=ad.saturated(C,S+1)
    rows=[tuple(rho[t]*a for a in H[T+t+J][1:3]) for t in range(S+1)]
    I=[ker.mix(k,rows) for k in K];a,b=I[0];c,d=I[1]
    u,v,g=map(int,gcdex(a,c));h22=abs(a*d-b*c)//g;h12=(u*b+v*d)%h22
    hnf=[[g,h12],[0,h22]]
    al.need(g%2 and ar.v2(h22)==L,'complete HNF has the exact binary precision index')
    residue=(-h12*pow(g,-1,2**L))%2**L
    al.need(residue==z%2**L,'odd-local image has the original positive source phase')
    for F in I:
        al.need(F[0]%g==0 and (F[1]-(F[0]//g)*h12)%h22==0,'all integer image generators in HNF')
    rec=dict(z=z,T=T,R=R,S=S,J=J,L=L,rho=rho,constraints=C,coefficient_basis=K,
             image_basis=I,row_hnf=hnf,image_index=g*h22,odd_local_residue=residue,
             admissible='sum c_i*K_i has odd last coordinate and nonzero evaluation at J',
             price='sum_t rho_t*abs(sum_i c_i*K_i[t]); no coefficient bound may be dropped')
    d=json.loads(output_path('height_windows.json').read_text());shadows=[]
    for r in d['shadows']:
        if r['n']!=4:
            continue
        HH=ker.generalized_history(r['y'],r['S']+12,3,1,False)
        end=r['S']+r['n']-1
        starts=[t for t in range(end+1) if HH[t][0]%2==0 and (t==0 or HH[t-1][0]%2)]
        shadows.append(dict(y=r['y'],H=r['H'],n=4,S=r['S'],odd_runs_started=len(starts)))
    out=dict(interface=rec,fixed_dimension_unbounded_runs=shadows)
    output_path(Path(__file__).stem + '.json').write_text(json.dumps(out,indent=2,default=str)+'\n')
    print(json.dumps(out,default=str),flush=True)


if __name__=='__main__':
    main()
