"""First test of the rank-two quotient after removing bounded residuals."""
from fractions import Fraction as F

from flint import fmpz_mat
from slab_checks import (kernel,R,delta,val,convolution,words,original,replay,
                       need,p,q,beta)
from hankel_paid import native


def check(name,e,source,h,J,params=(9,8,0)):
    p,q,r=params
    Z=[(p-q)*v+r for v in replay(source,e,p,q,r)]
    A=[[e[i+j] for j in range(J)] for i in range(h)]
    H=fmpz_mat([[e[i+j] for j in range(h+1)] for i in range(h+1)])
    if not H.det():
        return None
    K=kernel(A)
    phi=[p**j*q**(J-1-j) for j in range(J)]
    KP=kernel([[e[i+j] for j in range(J-1)] for i in range(h+1)])
    T=[convolution([-p,q],b) for b in KP]
    for c in T:
        need(sum(c[j]*F(p,q)**j for j in range(J))==0 and sum(c[j]*Z[j] for j in range(J))==0,'bounded-residual sublattice')
        need(all(R(c,e,i)==0 for i in range(h)),'bounded residual kills initial rows')
    images=[]
    for c in K:
        S=sum(c[j]*Z[j] for j in range(J))
        need(S%q**h==0,'quotient integer coordinate')
        images.append([sum(cj*ph for cj,ph in zip(c,phi)),S//q**h])
    I=fmpz_mat(images)
    need(I.rank()==2,'rank-two quotient')
    need(len(KP)==J-h-2,'exact trivial dimension')
    N=h+J-1
    lifted=[(p-q)*v+r for v in replay(source+q**N,e[:N],p,q,r)]
    for c,im in zip(K,images):
        new_y=sum(c[j]*lifted[j] for j in range(J))//q**h
        need(new_y==im[1]+(p-q)*im[0],'moving-source shear, not a new original allowed')
    W,U=I.hnf(transform=True)
    image_basis=[[int(W[i,j]) for j in range(2)] for i in range(2)]
    lift=[]
    for i in range(2):
        c=[sum(int(U[i,k])*K[k][j] for k in range(len(K))) for j in range(J)]
        need([sum(cj*ph for cj,ph in zip(c,phi)),sum(c[j]*Z[j] for j in range(J))//q**h]==image_basis[i], 'quotient basis actual lift')
        lift.append(c)
    return dict(name=name,h=h,J=J,source=source,params=params,kernel_dimension=len(K),
                bounded_residual_dimension=len(T),image_basis=image_basis,
                source_shear_checked=True,paid_endpoint=N,
                image_index=abs(int(fmpz_mat(image_basis).det())),
                basis_lifts=lift,basis_deltas=[delta(c) for c in lift])


def run():
    out=[]
    tapes=words(100)
    for name in ('thue_morse','sqrt_two_fractional_bits','lcg_high_bit'):
        e=tapes[name]
        source=original(e,p,q,0)
        native(source,e,p,q,0)
        for h in (3,4,6,8,10,12):
            row=check(name,e,source,h,2*h)
            if row: out.append(row)
    v=198535
    Z=[v]
    e=[]
    while len(e)<100:
        b=(-p*Z[-1])%q
        if b not in (0,1): break
        e.append(b)
        Z.append((p*Z[-1]+b)//q)
    c=[-8,-24,-11,12,12,7]
    need(all(R(c,e,i)==0 for i in range(3)), 'specific original three zero rows')
    need(sum(c[j]*Z[j] for j in range(6))==0,'specific original zero evaluation')
    need(val(c)!=0,'specific original survives the quotient')
    xi=v+F(1,p)*sum(a*beta**j for j,a in enumerate(e))
    slab=xi*abs(val(c))+delta(c)*beta**3
    need(slab<q**3,'specific original lies in slab')
    literal=native(v,e,p,q,0)
    residual_states=[sum(c[j]*Z[i+j] for j in range(6)) for i in (3,4)]
    need(residual_states==[0,-2],'non-coboundary residual has integral first transition')
    witness=dict(source=v,tape=e,states=Z,first_unadmitted_carry=(-p*Z[-1])%q,
                 c=c,rho_value=str(val(c)),delta=delta(c),slab=str(slab),
                 R3=R(c,e,3),source_sum=0,literal=literal,residual_states=residual_states)
    out.append(check('nontrivial_confined_witness',e,v,3,6))
    for params in ((9,8,0),(2187,2048,0),(243,128,106),(25,8,12)):
        pp,qq,rr=params
        row=None
        for h in (3,4,6,8):
            ee=tapes['lcg_high_bit'][:3*h+2]
            ss=original(ee,pp,qq,rr)
            row=check('native_controls',ee,ss,h,2*h,params)
            if row is not None:
                native(ss,ee,pp,qq,rr)
                break
        need(row is not None,'control normal index')
        out.append(row)
    result=dict(quotients=out,nontrivial_witness=witness)
    return result
