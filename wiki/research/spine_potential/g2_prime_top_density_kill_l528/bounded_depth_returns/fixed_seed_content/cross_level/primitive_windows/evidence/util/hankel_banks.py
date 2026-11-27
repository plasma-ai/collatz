"""Odd binary Hankel masks give bounded-span genuine delayed banks.

All Cramer coefficients are paid in the original prefix dictionary. The
first nonzero output and complete content are reconstructed, not presumed.
"""
from pathlib import Path
from evidence_paths import output_path
from math import gcd
from functools import reduce
from itertools import product
import json
from sympy import Matrix
import prefix_module as pm
import local_delays as ld
al,ad,ker,ar=pm.al,pm.ad,pm.ker,pm.ar


def binary_rank(C):
    if not C:
        return 0,[]
    n=len(C);m=len(C[0]);A=[sum((c%2)<<j for j,c in enumerate(row)) for row in C]
    piv=[];k=0
    for j in range(m):
        i=next((i for i in range(k,n) if (A[i]>>j)&1),None)
        if i is None:
            continue
        A[k],A[i]=A[i],A[k]
        for i in range(n):
            if i!=k and ((A[i]>>j)&1):
                A[i]^=A[k]
        piv.append(j);k+=1
        if k==n:
            break
    return k,piv


def construct(z,history,T,R,S=None,p=3,beta=1):
    n=R+1;S=n if S is None else S
    mask=[[history[T+j+t][0]%2 for t in range(S)] for j in range(n)]
    rank,piv=binary_rank(mask)
    if rank<n:
        return dict(z=z,T=T,R=R,S=S,p=p,beta=beta,verdict='singular_binary_mask',rank=rank)
    D=Matrix([[2*history[T+j+t+1][0]-p*history[T+j+t][0] for t in piv] for j in range(n)])
    for j in range(n):
        for i,t in enumerate(piv):
            state=history[T+j+t][0]
            al.need(D[j,i]==(beta-(p-1)*state if state%2 else 0),'actual contracting defect')
    delta=int(D.det());al.need(delta%2,'odd numerical determinant')
    Z=Matrix([history[T+S+j][0] for j in range(n)])
    chi=[int(v) for v in delta*D.inv()*Z]
    al.need(D*Matrix(chi)==delta*Z,'exact paid adjugate equation')
    w=[0]*(S+1);w[S]=delta
    for t,c in zip(piv,chi):
        v=2**(S-t)*c;w[t+1]-=v;w[t]+=p*v
    raw_g=reduce(gcd,w,0);al.need(raw_g%2,'odd removable raw common divisor')
    w=[v//raw_g for v in w]
    al.need(w[S]%2 and all(v%2**(S-t)==0 for t,v in enumerate(w)),
            'precision carried to the last original prefix, including all weights')
    rr=lambda j:[tuple(row[1:3]) for row in history[T+j:T+S+j+1]]
    F0=ker.mix(w,rr(0));al.need(F0[0]%2 and ker.val(F0,z)==0,'genuine odd initial source root')
    al.need(all(ker.val(ker.mix(w,rr(j)),z)==0 for j in range(n)),'prescribed exact delayed zeros')
    J=n
    while J<min(n+40,len(history)-T-S):
        F=ker.mix(w,rr(J));ev=ker.val(F,z)
        if ev:
            break
        J+=1
    out=dict(z=z,T=T,R=R,S=S,p=p,beta=beta,pivots=piv,determinant=delta,
             raw_divisor=raw_g,weights=w,price=sum(map(abs,w)),source_multiplier=F0[0])
    if J>=min(n+40,len(history)-T-S):
        out['verdict']='no_failure_in_finite_horizon'
        return out
    g=gcd(*F);precision=ar.v2(ev//g);L=T+S+J
    al.need(F[0]%2 and g%2 and precision>=L,'full primitive precision has no uncharged span loss')
    for j in range(J+1):
        FF=ker.mix(w,rr(j));vv=ker.val(FF,z)
        al.need(FF[0]%2 and (not vv or ar.v2(vv)>=T+S+j),'all-shift dyadic payment')
    aL,EL=history[L][1:3]
    from fractions import Fraction
    CL=Fraction(EL,aL);Gamma=Fraction(out['price']*(aL+EL),sum(map(abs,F)))
    Q=ar.Qfrac(F,z)
    rhs=Fraction(z+CL,1+CL)*2**(precision-L)*g*Gamma/(out['price']*history[L][0])
    al.need(Q==rhs,'exact span-free gain identity, original price retained')
    out.update(verdict='nonzero',J=J,row=F,content=g,precision=precision,extra=precision-L,
               Q=Q,pullback=pm.content_check(z,history,T,w,J,p))
    return out


def hankel_det(bits,n,t=0):
    if n==0:
        return 1
    return int(binary_rank([[bits[t+i+j] for j in range(n)] for i in range(n)])[0]==n)


def determinant_identity():
    count=0
    for r in range(1,5):
        for bits in product(range(2),repeat=2*r+1):
            lhs=hankel_det(bits,r,0)*hankel_det(bits,r,2)^hankel_det(bits,r,1)
            rhs=hankel_det(bits,r+1,0)*hankel_det(bits,r-1,2)
            al.need(lhs==rhs,'binary Desnanot-Jacobi identity')
            count+=1
    return count


def obstruction_test():
    count=0;full=0;deficient_but_odd=0
    for y in range(2,1000,2):
        for R in range(1,6):
            rec,C,H=ld.data(y,R);S=y.bit_length()
            rank,_=binary_rank([[H[t+j][0]%2 for t in range(S)] for j in range(R+1)])
            if rank==R+1:
                full+=1;al.need(rec['odd_genuine'],'binary rank implies actual odd integer kernel')
            elif rec['odd_genuine']:
                deficient_but_odd+=1
            count+=1
    return dict(cases=count,full_binary_rank=full,deficient_but_odd=deficient_but_odd)


def main():
    out=[]
    for z,p,beta in ((28,3,1),(704,3,1),(63728128,3,1),(22,5,1),(4,3,-1),(2,3,1)):
        H=ker.generalized_history(z,1000,p,beta,False)
        for R in range(5):
            count=0
            for T in range(80):
                row=construct(z,H,T,R,p=p,beta=beta)
                if row['verdict']=='singular_binary_mask':
                    continue
                out.append(row);count+=1
                if count==4:
                    break
    pd=[]
    for z,T in ((28,5),(28,23),(704,69),(63728128,233)):
        H=ker.generalized_history(z,1800,3,1,False)
        for R in (1,2,4,6):
            pd.append(construct(z,H,T,R,S=H[T][0].bit_length()))
    result=dict(square_banks=out,pd_bit_windows=pd,obstruction_tests=obstruction_test(),
                determinant_identity_checks=determinant_identity())
    output_path(Path(__file__).stem + '.json').write_text(json.dumps(result,indent=2,default=str)+'\n')
    print('obstruction_tests',result['obstruction_tests'])
    print('determinant_identity_checks',result['determinant_identity_checks'])
    for name in ('square_banks','pd_bit_windows'):
        for r in result[name]:
            print(json.dumps(dict(kind=name,**{k:r.get(k) for k in ('z','T','R','S','p','beta','verdict','J','price','Q','precision','extra')}),default=str))


if __name__=='__main__':
    main()
