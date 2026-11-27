"""Whole short-odd-dual reduction through the complete image kernel."""
from pathlib import Path
from math import lcm
import json
import joint_common as H
from joint_common import (setup,klass,odd_dual,split_basis,dot,fmpq,fmpq_mat,
                        fmpz_mat,mrows,require,orbit_data,fmpq_poly)
from gap_selection import exact_nonroot_shortest

from joint_common import floor_log2

HERE=Path(__file__).resolve().parents[1]/'output'
HERE.mkdir(parents=True,exist_ok=True)

def checked_kernel(equations,columns=None):
    if not equations:
        return [[int(i==j) for i in range(columns)] for j in range(columns)]
    A=fmpz_mat(equations).transpose()
    HM,U=A.hnf(transform=True)
    require(HM==U*A,'exact complete HNF transform')
    piv=[next(j for j in range(HM.ncols()) if HM[i,j]) for i in range(HM.nrows())
         if any(HM[i,j] for j in range(HM.ncols()))]
    require(all(a<b for a,b in zip(piv,piv[1:])),'independent HNF image rows')
    ans=[[int(U[i,j]) for j in range(U.ncols())] for i in range(HM.nrows())
         if all(HM[i,j]==0 for j in range(HM.ncols()))]
    if ans:
        sf=fmpz_mat(ans).snf()
        require(all(sf[i,j]==int(i==j) for i in range(sf.nrows()) for j in range(sf.ncols())),
                'complete primitive kernel')
    require(len(ans)+len(piv)==A.nrows(),'complete kernel rank')
    return ans

def analyze(basis,target,pimap):
    ker,ext,quot=split_basis(basis,pimap)
    require(bool(ext),'nonzero quotient')
    if ker:
        ker=mrows(fmpz_mat(ker).lll())
        A=fmpq_mat([[dot(a,b) for b in ker] for a in ker])
        Ai=A.inv()
        Km=fmpq_mat(ker)
        B=fmpq_mat([[dot(a,e) for e in ext] for a in ker])
        EP=fmpq_mat(ext)-B.transpose()*Ai*Km
        tc=fmpq_mat([[dot(target,a) for a in ker]])*Ai
        TP=fmpq_mat([target])-tc*Km
        DK=Ai*Km
        den=1
        for i in range(DK.nrows()):
            for j in range(DK.ncols()):
                den=lcm(den,int(DK[i,j].denominator))
        db=[[int(den*DK[i,j]) for j in range(DK.ncols())] for i in range(DK.nrows())]
        db=mrows(fmpz_mat(db).lll())
        sv=exact_nonroot_shortest(db,lambda v:any(v),cap=100000)
        require(sv is not None and sv[1]['exact_minimum'],'complete image-kernel dual shortest vector')
        sig2=fmpq(sv[1]['norm2'])/(den*den)
    else:
        EP=fmpq_mat(ext);TP=fmpq_mat([target]);sig2=None
    eb=[[EP[i,j] for j in range(EP.ncols())] for i in range(EP.nrows())]
    tp=[TP[0,j] for j in range(TP.ncols())]
    im=odd_dual(tp,eb)
    full=odd_dual(target,basis)
    require(im['exact_minimum'] and full['exact_minimum'],'complete quotient and full odd minima')
    im2,mu2=fmpq(im['minimum2']),fmpq(full['minimum2'])
    require(mu2<=im2,'image odd dual is a subset of the full odd class')
    condition=sig2 is None or im2<=sig2
    if condition:
        require(mu2==im2,'whole low dual collapses to the image quotient below its kernel cutoff')
    fullw=[fmpq(x,full['denominator']) for x in full['numerator']]
    root_eval=[dot(fullw,b) for b in ker]
    require(all(a.denominator==1 for a in root_eval),'full dual integral on the complete image kernel')
    return dict(kernel_rank=len(ker),image_rank=len(ext),mu2=str(mu2),image_mu2=str(im2),
                sigma2=None if sig2 is None else str(sig2),
                image_cutoff_proves_minimum=condition,
                selected_vanishes=not any(root_eval),root_evaluations=[str(a) for a in root_eval],
                floor_log2_image_over_full=floor_log2(im2/mu2),
                floor_log2_cutoff_over_full=None if sig2 is None else floor_log2(sig2/mu2))

def main():
    import common
    common.kernel=checked_kernel
    out=dict(controls=[],ordinary=[],formal=[])
    for name,bs,pm in [('orthogonal',[[2,0],[0,1]],lambda v:[v[0]]),
                       ('coupled',[[2,0],[1,1]],lambda v:[v[0]-v[1]])]:
        rec=analyze(bs,[1,0],pm);rec['name']=name
        out['controls'].append(rec)
        print('CONTROL',rec,flush=True)
    ordinaryC=H.x0+1
    cs,_=orbit_data(H.x0,180)
    H.F=fmpq_poly(cs);H.C0=ordinaryC;H.wc=1<<31
    for n,N,G,t in ((59,116,62,135),(60,116,62,135),(61,116,62,135),(62,116,62,135),
                    (62,117,62,138),(62,119,62,138),(78,146,78,173),(78,149,78,173)):
        H.G=G
        basis,target=klass(setup(n,N),t)
        rec=analyze(basis,target,lambda v:v[-2:])
        rec.update(n=n,N=N,G=G,t=t,weight_bits=31)
        out['ordinary'].append(rec)
        print('ORDINARY',{k:rec[k] for k in ('n','N','t','kernel_rank','image_cutoff_proves_minimum',
             'selected_vanishes','floor_log2_image_over_full','floor_log2_cutoff_over_full')},flush=True)
        (HERE/'image_kernel.json').write_text(json.dumps(out,indent=2))
    data=json.loads((HERE/'formal_contacts.json').read_text())
    H.C0=data['Cmod']
    cs=[0]*1400;k=E=0
    for i in range(1,100):
        d=i+8;e=(3**d).bit_length()-d-2
        k+=d
        if k>=len(cs):break
        cs[k]=2**E*(2**e-1);E+=e
    H.F=fmpq_poly(cs)
    for prev in data['rows']:
        n,N,t=prev['n'],prev['N'],prev['t']
        H.G=n;H.wc=1<<n
        basis,target=klass(setup(n,N),t)
        rec=analyze(basis,target,lambda v:v[-2:])
        rec.update(n=n,N=N,G=n,t=t,weight_bits=n)
        out['formal'].append(rec)
        print('FORMAL',{k:rec[k] for k in ('n','N','t','kernel_rank','image_cutoff_proves_minimum',
             'selected_vanishes','floor_log2_image_over_full','floor_log2_cutoff_over_full')},flush=True)
        (HERE/'image_kernel.json').write_text(json.dumps(out,indent=2))
    return out

if __name__=='__main__':main()

if __name__ == "__main__":
    from common import C
    raise SystemExit(C.finish())
