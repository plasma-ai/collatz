"""Full block quotient transport with a reduced dual covering-radius bound."""
from pathlib import Path
from math import gcd,lcm
import json
import joint_common as H
from joint_common import (setup,klass,split_basis,odd_dual,coords,decode,
                        dot,fmpq,fmpq_mat,fmpz_mat,mrows,affine_cvp,
                        require,orbit_data,fmpq_poly)
from value_classes import orthogonalize

from joint_common import floor_log2

HERE=Path(__file__).resolve().parents[1]/'output'
HERE.mkdir(parents=True,exist_ok=True)
cs,_=orbit_data(H.x0,180)
H.F=fmpq_poly(cs)
H.wc=1<<31
out=[]
for n,N,N1,G in ((62,116,119,62),(78,146,149,78)):
    H.G=G
    parent,child=setup(n,N),setup(n,N1)
    t=max(parent['nu'],child['nu'])
    pb,pt=klass(parent,t)
    cb,ct=klass(child,t)
    def row(v,k):
        q=decode(v)[:G+1]
        return sum(q[i]*cs[k-i] for i in range(n+1))
    kb,ext,quot=split_basis(pb,lambda v:[row(v,k) for k in range(N,N1)])
    require(fmpz_mat(kb).hnf()==fmpz_mat(cb).hnf(),'full simultaneous block kernel')
    diff=[a-b for a,b in zip(ct,pt)]
    cor=coords(diff,pb)
    require(all(cor[0,i].denominator==1 for i in range(cor.ncols())),
            'new odd offset belongs to the same entire old class')
    pd,cd=odd_dual(pt,pb),odd_dual(ct,cb)
    require(pd['exact_minimum'] and cd['exact_minimum'],'completed full block odd minima')
    A=fmpq_mat([[dot(a,b) for b in cb] for a in cb])
    B=fmpq_mat([[dot(a,e) for e in ext] for a in cb])
    D=fmpq_mat([[dot(e,f) for f in ext] for e in ext])
    Ai=A.inv()
    S=D-B.transpose()*Ai*B
    E=fmpq_mat(ext)-B.transpose()*Ai*fmpq_mat(cb)
    DQ=S.inv()*E
    require(DQ*DQ.transpose()==S.inv(),'intrinsic quotient dual Gram')
    den=1
    for i in range(DQ.nrows()):
        for j in range(DQ.ncols()):
            den=lcm(den,int(DQ[i,j].denominator))
    db=[[int(den*DQ[i,j]) for j in range(DQ.ncols())] for i in range(DQ.nrows())]
    red=mrows(fmpz_mat(db).lll())
    gs=orthogonalize(red)
    radius=sum((dot(g,g) for g in gs),fmpq(0))/(4*den*den)
    parent2,child2=fmpq(pd['minimum2']),fmpq(cd['minimum2'])
    require(parent2<=child2+radius,'uniform whole block transport bound')
    w=[fmpq(x,cd['denominator']) for x in cd['numerator']]
    m=fmpq_mat([[dot(w,b)] for b in cb])
    y=B.transpose()*Ai*m
    phase_target=y.transpose()*DQ
    pden=den
    for j in range(phase_target.ncols()):
        pden=lcm(pden,int(phase_target[0,j].denominator))
    ptarget=[int(pden*phase_target[0,j]) for j in range(phase_target.ncols())]
    pbs=mrows(fmpz_mat([[int(pden*DQ[i,j]) for j in range(DQ.ncols())]
                       for i in range(DQ.nrows())]).lll())
    _,phase=affine_cvp(ptarget,pbs,cap=20000)
    require(phase['exact_minimum'],'entire integer extension of the selected new odd direction')
    ph=fmpq(phase['norm2'])/(pden*pden)
    require(parent2<=child2+ph and ph<=radius,'exact block phase inside the uniform cover')
    row_debit=fmpq(0)
    for k in range(N,N1):
        bb,_=klass(setup(n,k),t)
        values=[row(b,k) for b in bb]
        g=gcd(*values)
        gram=fmpq_mat([[dot(a,b) for b in bb] for a in bb])
        s=fmpq_mat([values])
        row_debit+=(s*gram.inv()*s.transpose())[0,0]/(4*g*g)
    rec=dict(n=n,N=N,N1=N1,G=G,t=t,quotient_rank=len(ext),
             parent2=str(parent2),child2=str(child2),radius2=str(radius),
             selected_phase2=str(ph),sum_row_debit=str(row_debit),
             floor_log2_cover_over_old=floor_log2(radius/parent2),
             floor_log2_phase_over_old=floor_log2(ph/parent2),
             floor_log2_cover_over_row_sum=floor_log2(radius/row_debit),
             floor_log2_dual_ratio=floor_log2(child2/parent2),
             S=[[str(S[i,j]) for j in range(S.ncols())] for i in range(S.nrows())],
             quotient_hnf=quot)
    out.append(rec)
    print('BLOCK',{k:rec[k] for k in ('n','N','N1','t','quotient_rank',
          'floor_log2_cover_over_old','floor_log2_phase_over_old','floor_log2_cover_over_row_sum','floor_log2_dual_ratio')},flush=True)
    (HERE/'block_restriction.json').write_text(json.dumps(out,indent=2))

if __name__ == "__main__":
    from common import C
    raise SystemExit(C.finish())
