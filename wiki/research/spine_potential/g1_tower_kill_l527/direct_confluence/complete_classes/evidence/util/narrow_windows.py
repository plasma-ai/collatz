"""Exact narrow-wall test; no infinite-source conclusion.

Rebuild full integral kernels, the value ideal and root index. Small complete
CVPs test whether the coefficient weight binds at the first rank-two window.
"""
import json
import sys
from math import gcd, isqrt
from pathlib import Path

from joint_common import EV
sys.path.insert(0, str(EV / 'util'))
from value_classes import (contacts, orbit_data, fmpq_poly, fmpz_mat, fmpq,
                           image, pair, price, fiber_setup, affine_cvp,
                           mrows, dot, v2, require)

HERE = Path(__file__).resolve().parents[1]/'output'
HERE.mkdir(parents=True,exist_ok=True)
x0 = int(json.loads((EV/'assets/block_phases.json').read_text())['source_realizer'])
C0 = x0+1
cs, us = orbit_data(x0, 180)
F = fmpq_poly(cs)
anchors = [(14,15),(32,19),(55,23),(83,27),(116,31)]
out = dict(x0=x0, Cmod3=C0%3, anchors=[])

def invariants(n,N):
    bs = contacts(F,n,N)
    ims = [image(U,n) for U in bs]
    det = 0
    for i,(a,b) in enumerate(ims):
        for c,d in ims[i+1:]:
            det = gcd(det,a*d-b*c)
    det = abs(det)
    delta = gcd(*(a*C0+b for a,b in ims)) if ims else 0
    rec = dict(n=n,N=N,rank=len(bs),image_rank=2 if det else int(any(a or b for a,b in ims)),delta=delta)
    if det:
        delta,u,root,_ = fiber_setup(bs,n,C0)
        root_images = [image(pair(r,n),n) for r in root]
        m0 = gcd(*(a for a,b in root_images))
        require(all(b == -C0*a for a,b in root_images),'entire root image')
        require(det == delta*m0,'determinant = value ideal times root multiple')
        V=v2(delta)
        require(det%(3*2**V)==0,'full image inside baseline residue lattice')
        require(m0%(3//gcd(C0,3))==0,'root index contains baseline root')
        rec.update(index=det,nu=V,odd_delta=delta>>V,m0=m0,
                   excess=det//(3*2**V),root_relative=m0//(3//gcd(C0,3)))
    return rec,bs

for k,d in anchors:
    N=k+d+2
    require(all(cs[j]==0 for j in range(k,k+d)) and cs[k+d]!=0,
            'literal full zero interval and reset')
    rec=dict(k=k,d=d,N=N,narrow=[])
    for n in range(d+1,d+7):
        row,_=invariants(n,N)
        rec['narrow'].append(row)
    first=None
    # Find the first rank-two image, not a presumed generic rank.
    for n in range(d+1,(N+1)//2+5):
        row,bs=invariants(n,N)
        if row['image_rank']==2:
            first=n
            break
    require(first is not None,'rank-two window located within declared search')
    rec['first_rank_two']=first
    rec['weighted']=[]
    for n in (first,first+1):
        row,bs=invariants(n,N)
        delta,u,L,_=fiber_setup(bs,n,C0)
        t=v2(delta)
        for wb in (0,20,40):
            wc=1<<wb
            def emb(r):
                return [wc*a for a in r]+list(image(pair(r,n),n))
            basis=mrows(fmpz_mat([emb(r) for r in L+[[2*a for a in u]]]).lll())
            ans,cert=affine_cvp(emb(u),basis,cap=20000)
            require(cert['exact_minimum'],'complete narrow-window minimum; refusal is failure')
            coeff=[a//wc for a in ans[:-2]]
            pp=price(pair(coeff,n),n,C0)
            require(v2(ans[-2]*C0+ans[-1])==t,'entire selected layer')
            rec['weighted'].append(dict(**row,wbits=wb,t=t,
                norm2=cert['norm2'],exact=cert['exact_minimum'],nodes=cert['nodes'],
                coefficients=coeff,image=ans[-2:],margin=pp['margin'],
                guaranteed=t-isqrt(2*int(fmpq(cert['norm2']))).bit_length(),
                coefficient_bits=sum(abs(a) for a in coeff).bit_length()))
    out['anchors'].append(rec)
    print('ANCHOR',k,d,'narrow ranks',[(r['n'],r['rank'],r['image_rank']) for r in rec['narrow']],
          'first2',first,'weighted',[(r['n'],r['wbits'],r['margin'],r['guaranteed'],r['exact'])
                                   for r in rec['weighted']],flush=True)
    (HERE/'narrow_windows.json').write_text(json.dumps(out,indent=2))
print('all exact',all(r['exact'] for a in out['anchors'] for r in a['weighted']))

if __name__ == "__main__":
    from common import C
    raise SystemExit(C.finish())
