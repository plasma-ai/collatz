"""Whole odd-dual row restriction, exact additive loss, and odd-ideal control."""
import json
from pathlib import Path
import joint_common as H
from joint_common import (setup,klass,odd_dual,split_basis,schur,decode,cs,
                        dot,fmpq,fmpq_mat,require,C0)

from joint_common import floor_log2

HERE=Path(__file__).resolve().parents[1]/'output'
HERE.mkdir(parents=True,exist_ok=True)

def nearest(q):
    return (2*int(q.numerator)+int(q.denominator))//(2*int(q.denominator))

def restrict(basis,target,row):
    child,ext,quot=split_basis(basis,lambda v:[row(v)])
    require(len(ext)==1 and len(quot)==1,'one nonzero primitive quotient direction')
    s=quot[0][0]
    require(row(target)%s==0,'the entire old odd class meets the new hyperplane')
    # Correct in the whole difference lattice so the same odd class survives.
    target2=[a-(row(target)//s)*b for a,b in zip(target,ext[0])]
    require(row(target2)==0,'corrected target in strengthened order')
    old=odd_dual(target,basis)
    new=odd_dual(target2,child)
    require(old['exact_minimum'] and new['exact_minimum'],'completed dual searches')
    gram=fmpq_mat([[dot(a,b) for b in child] for a in child])
    B=fmpq_mat([[dot(a,ext[0])] for a in child])
    S=dot(ext[0],ext[0])-(B.transpose()*gram.inv()*B)[0,0]
    kappa2=1/(4*S)
    old2,new2=fmpq(old['minimum2']),fmpq(new['minimum2'])
    require(new2<=old2 and new2>=old2-kappa2,'entire odd minimum additive row-loss inequality')
    w=[fmpq(x,new['denominator']) for x in new['numerator']]
    m=fmpq_mat([[dot(w,a)] for a in child])
    y=(B.transpose()*gram.inv()*m)[0,0]
    j=nearest(y)
    phase=(j-y)**2/S
    require(phase<=kappa2 and old2<=new2+phase,'nearest integral extension pays the exact phase')
    return dict(old2=str(old2),new2=str(new2),quotient=s,S=str(S),kappa2=str(kappa2),
                actual_loss=str(old2-new2),minimizer_lift_phase=str(phase),
                y=str(y),nearest_j=j,
                floor_log2_kappa_over_old=floor_log2(kappa2/old2),
                floor_log2_ratio=floor_log2(new2/old2),
                paid_lower_positive=old2>kappa2),child,target2

out=dict(controls=[],source=[])
for name,basis in [('orthogonal',[[2,0],[0,1]]),('coupled',[[2,0],[1,1]])]:
    rec,_,_=restrict(basis,[1,0],lambda v:v[1])
    rec['name']=name
    out['controls'].append(rec)
    print('CONTROL',name,rec,flush=True)

out['adaptive_control']=[]
for penalty in (0,3,15,255):
    # Coupled control with the deleted coordinate penalized by this amount.
    mu2=min(fmpq(m*m,4)+(j-fmpq(m,2))**2/(1+penalty)
            for m in (-1,1) for j in (-1,0,1))
    require(mu2==fmpq(1,4)+fmpq(1,4*(1+penalty)),
            'making the row penalty small also removes the old extension gain')
    out['adaptive_control'].append(dict(penalty=penalty,old_mu2=str(mu2),
                                        new_mu2='1/4',kappa2=str(fmpq(1,4*(1+penalty)))))

H.G=62
H.wc=1<<31
for n in range(59,63):
    oldS,newS=setup(n,116),setup(n,117)
    t=max(oldS['nu'],newS['nu'])
    basis,target=klass(oldS,t)
    def row(v):
        q=decode(v)[:H.G+1]
        return sum(q[i]*cs[116-i] for i in range(n+1))
    rec,bnew,tnew=restrict(basis,target,row)
    from joint_common import affine_cvp,guaranteed,fmpz_mat,mrows
    _,primal_old=affine_cvp(target,basis,cap=20000)
    _,primal_new=affine_cvp(tnew,mrows(fmpz_mat(bnew).lll()),cap=20000)
    require(primal_old['exact_minimum'] and primal_new['exact_minimum'],
            'matched-valuation primal minima complete')
    rec.update(guaranteed_old=guaranteed(t,primal_old['norm2']),
               guaranteed_new=guaranteed(t,primal_new['norm2']))
    fullnew,targetfull=klass(newS,t)
    from joint_common import fmpz_mat
    require(fmpz_mat(bnew).hnf()==fmpz_mat(fullnew).hnf(),
            'restriction retains the full strengthened contact lattice')
    rec.update(n=n,N=116,nextN=117,t=t,old_nu=oldS['nu'],new_nu=newS['nu'])
    out['source'].append(rec)
    print('ORDER',{k:rec[k] for k in ('n','t','old_nu','new_nu','floor_log2_kappa_over_old',
                                    'floor_log2_ratio','paid_lower_positive')},flush=True)

# The next full reset is c_147, following the complete zero wall [116,147).
from joint_common import orbit_data,fmpq_poly
cs2,_=orbit_data(H.x0,180)
H.F=fmpq_poly(cs2)
require(all(cs2[i]==0 for i in range(116,147)) and cs2[147]!=0,
        'full literal later zero wall and first reset')
H.G=78
out['reset']=[]
for N in (146,147,148):
    n=78
    oldS,newS=setup(n,N),setup(n,N+1)
    t=max(oldS['nu'],newS['nu'])
    basis,target=klass(oldS,t)
    def row(v):
        q=decode(v)[:H.G+1]
        return sum(q[i]*cs2[N-i] for i in range(n+1))
    rec,bnew,tnew=restrict(basis,target,row)
    fullnew,_=klass(newS,t)
    require(fmpz_mat(bnew).hnf()==fmpz_mat(fullnew).hnf(),
            'reset restriction gives the full new lattice')
    rec.update(n=n,N=N,nextN=N+1,t=t,old_nu=oldS['nu'],new_nu=newS['nu'],
               row_coordinates=[row(b) for b in basis],offset_row=row(target))
    out['reset'].append(rec)
    print('RESET',{k:rec[k] for k in ('n','N','t','old_nu','new_nu','floor_log2_kappa_over_old',
                                    'floor_log2_ratio','paid_lower_positive')},flush=True)

# Literal positive source x0=2, grade1/order1, wc=1: root ell and f(u)=6.
ell=[1,-2,1,-1,3]
u=[0,1,0,2,0]
R2=dot(u,u)-dot(u,ell)**2/fmpq(dot(ell,ell))
require(R2==4 and 3*u[-2]+u[-1]==6,'positive-source odd-ideal example')
out['odd_ideal_control']=[]
for h in (0,1,2,3,8):
    basis=[ell,[2**(h+1)*x for x in u]]
    target=[2**h*x for x in u]
    dual=odd_dual(target,basis)
    require(dual['exact_minimum'],'odd-ideal dual minimum complete')
    theta2=4**(h+2)*fmpq(dual['minimum2'])
    require(theta2==1,'full layer ceiling is 2^nu/R, not delta/R')
    out['odd_ideal_control'].append(dict(h=h,mu2=dual['minimum2'],theta2=str(theta2)))
(HERE/'order_restriction.json').write_text(json.dumps(out,indent=2))

if __name__ == "__main__":
    from common import C
    raise SystemExit(C.finish())
