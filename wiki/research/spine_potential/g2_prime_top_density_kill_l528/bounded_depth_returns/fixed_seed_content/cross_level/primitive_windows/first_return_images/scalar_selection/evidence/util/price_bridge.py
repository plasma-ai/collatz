"""Exact first tests for the moving short-C price law and digit bridge.

Author calculations, with complete original coefficients and primitive gcds.
Every finite integer source here converges; no DIV conclusion is inferred.
"""
from fractions import Fraction as F
from itertools import product
from math import gcd
from pathlib import Path
import json
import random
import sys

ROOT = Path(__file__).resolve()
while not (ROOT / 'pyproject.toml').is_file():
    ROOT = ROOT.parent
UTIL = ROOT / 'wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/evidence/util'
sys.path.insert(0, str(UTIL))
from paid_lifts import short_lift
from span_controls import need, history, quality, v2


def mix(H, c, shift=0):
    return tuple(sum(cc*H[j+shift][k] for j,cc in enumerate(c)) for k in (1,2))


def short_data(H,T):
    y,a,ET=H[T]
    e=v2(y)
    w=H[T+e+1][0]
    need(w%2==0, 'price_bridge: invariant at source line 31')
    r=v2(w)
    S=e+1+r
    L=T+S+1
    m=3*a
    mu=F(2*H[T+e][0]-1,2**(r+3)*3**(e-1))
    gamma=F(m*H[0][0],2**L)
    conductor=gcd(2*H[T+e][0]-1,3**(r+1)-2**(r+1))
    return dict(y=y,a=a,e=e,r=r,S=S,L=L,m=m,mu=mu,gamma=gamma,
                c=conductor,CT=F(ET,a))


def near_lift(H,T,epsilon):
    z=H[0][0]
    d=short_data(H,T)
    gamma,mu,c=d['gamma'],d['mu'],d['c']
    radius=2*(z+1)/epsilon
    p=0
    while F(2**p)/gamma<radius:
        p+=1
    center=F(2**p)/gamma
    odd=2*((center-1)/2).__floor__()+1
    if abs(odd+2-center)<abs(odd-center):
        odd+=2
    need(odd>0 and odd%2 and abs(odd-center)<=1, 'price_bridge: invariant at source line 55')
    rec=short_lift(H,T,c*odd,c*2**p)
    need(rec['Q']>=(1-epsilon)*z, 'price_bridge: invariant at source line 57')
    need(rec['primitive']==(d['m']*odd,2**(d['L']+p)-z*d['m']*odd), 'price_bridge: invariant at source line 58')
    need(rec['content']==c, 'price_bridge: invariant at source line 59')
    scale=d['y']*(1+1/gamma)
    need(scale==d['y']+F(2**(d['S']+1),3)*(1+d['CT']/z), 'price_bridge: invariant at source line 61')
    kappa=mu/d['y']
    low=kappa/(kappa+6)
    high=1+c*(2*radius+1)*(F(1,d['y'])+kappa+gamma/d['y'])
    need(low*scale<=rec['tilted_size']<=high*scale, 'price_bridge: invariant at source line 65')
    need(gamma/d['y']<=F(3,2**(d['S']+1)), 'price_bridge: invariant at source line 66')
    return dict(z=z,T=T,epsilon=epsilon,**d,p=p,odd=odd,
                price=rec['price'],scale=scale,price_over_scale=rec['price']/scale,
                tilted=rec['tilted_size'],Q=rec['Q'],primitive=rec['primitive'],
                content=rec['content'],original_state_coefficients=rec['v'],
                original_prefix_coefficients=[vv*2**(d['S']-j) for j,vv in enumerate(rec['v'])])


def short_checks():
    rows=[]
    for z in (2,10,28,58,154,704,4092,77032):
        H=history(z,240)
        need(any(row[0]==2 for row in H), 'Convergent control, not a DIV witness')
        for T in range(60):
            y=H[T][0]
            if y%2 or v2(y)>3 or H[T+v2(y)+1][0]%2:
                continue
            d=short_data(H,T)
            if d['r']>4:
                continue
            for eps in (F(1,4),F(1,10)):
                rows.append(near_lift(H,T,eps))
    # Independent arbitrary genuine ECEC preimages, not constructed targets.
    arbitrary=0
    high_quality=0
    for z in (2,18,34,50,66):
        H=history(z,6)
        d=short_data(H,0)
        need(d['e']==d['r']==1, 'price_bridge: invariant at source line 94')
        q=z//2
        p=H[2][0]//2
        for s,b,dd in product(range(-9,10,2),repeat=3):
            v=((p*s-3*b)//2,b,(-q*s-3*dd)//2,dd)
            coeff=tuple(vv*2**(3-j) for j,vv in enumerate(v))
            f0=mix(H,coeff)
            need(f0==(s,-z*s), 'price_bridge: invariant at source line 101')
            out=mix(H,coeff,1)
            ev=out[0]*z+out[1]
            if ev==0:
                continue
            arbitrary+=1
            rec=quality(z,out)
            if rec['Q']<F(3*z,4):
                continue
            high_quality+=1
            E=ev//16
            K=out[0]//3
            tilt=z+abs(K)+abs(E-d['mu']*K)
            kappa=d['mu']/z
            need(tilt>=kappa/(kappa+6)*z*(1+1/d['gamma']), 'price_bridge: invariant at source line 115')
            need(abs(ev)//(2**v2(ev)*rec['content'])==1, 'price_bridge: invariant at source line 116')
    return dict(moving_lifts=len(rows),arbitrary_preimages=arbitrary,
                high_quality_arbitrary=high_quality,records=rows)


def digit_basis(y,H,p=3,beta=1):
    h=y.bit_length()
    times=[j for j in range(h) if H[j][0]%2]
    need(times and times[0]==v2(y), 'price_bridge: invariant at source line 124')
    gaps=[b-a for a,b in zip(times,times[1:]+[h])]
    digits=[(y>>a)%2**g for a,g in zip(times,gaps)]
    need(sum(b*2**j for j,b in zip(times,digits))==y, 'price_bridge: invariant at source line 127')
    root=[0]*(h+1)
    root[0]=1
    Ds=[]
    for t,b in zip(times,digits):
        row=[0]*(h+1)
        row[t]=-1
        row[t+1]=1
        Ds.append(row)
        root[t]+=beta*b
        root[t+1]-=beta*b
    basis=[root]
    for j,g in enumerate(gaps[:-1]):
        basis.append([2**g*a-b for a,b in zip(Ds[j],Ds[j+1])])
    for j in range(h):
        if H[j][0]%2==0:
            row=[0]*(h+1)
            row[j]=-p
            row[j+1]=1
            basis.append(row)
    need(len(basis)==h, 'price_bridge: invariant at source line 147')
    need(mix(H,root)==(1,-y), 'price_bridge: invariant at source line 148')
    need(all(mix(H,row)==(0,0) for row in basis[1:]), 'price_bridge: invariant at source line 149')
    return root,basis


def check_long_tail(H,coeff,K,p=3,beta=1):
    y=H[0][0]
    initial=mix(H,coeff)
    s=initial[0]
    need(initial[1]==-s*y and s%2, 'price_bridge: invariant at source line 157')
    D=sum(coeff[4:])
    A=s+(p-1)*(coeff[0]+p*coeff[3])
    r=beta*(2*(coeff[1]+coeff[2])+6*(p-2)*coeff[3]-(6*p-16)*D)
    out=(A,-2*s*y+r)
    need(mix(H,coeff,1)==out, 'price_bridge: invariant at source line 162')
    B=sum(map(abs,coeff))
    need(abs(A)<=p*p*B, 'price_bridge: invariant at source line 164')
    alpha=A-2*s
    d0=beta*(6*p-16)
    Delta=p*p*r-d0*alpha
    U=K+4
    w=H[U][0]
    ev=A*y+out[1]
    need(p*p*ev==2**U*(w-beta)*alpha+Delta, 'price_bridge: invariant at source line 171')
    if p==3 and beta==1:
        need(w==2 and abs(r)<=6*B and abs(alpha)<=9*B and abs(Delta)<=72*B, 'price_bridge: invariant at source line 173')
        if 6*B<y:
            need(ev!=0, 'price_bridge: invariant at source line 175')
        if 3*B<y and 72*B<2**K:
            need(ev!=0, 'price_bridge: invariant at source line 177')
            qq=quality(y,out)
            if Delta:
                need(v2(ev)==v2(Delta), 'price_bridge: invariant at source line 180')
                need(qq['Q']<=F(648*B*B,2*y-6*B), 'price_bridge: invariant at source line 181')
            else:
                need(abs(s)%qq['content']==0, 'price_bridge: invariant at source line 183')
                need(qq['precision']==K+4, 'price_bridge: invariant at source line 184')
                need(qq['Q']<=F(2**(K+4),2*y-F(4,9))<5, 'price_bridge: invariant at source line 185')
    return dict(price=B,initial_multiplier=s,row=out,Delta=Delta,
                Q=quality(y,out)['Q'] if ev else None,
                content=gcd(*out),precision=v2(ev) if ev else None)


def long_tail_checks():
    rows=[]
    rng=random.Random(4348)
    checked=0
    for K in (3,9,15,21,39,81,123):
        y=(16*2**K-2)//9
        need(9*y==16*2**K-2, 'price_bridge: invariant at source line 197')
        H=history(y,K+12)
        need(''.join('E' if h[0]%2==0 else 'C' for h in H[:K+4])=='ECC'+'E'+'C'*K, 'price_bridge: invariant at source line 199')
        need(H[K+4][0]==2, 'price_bridge: invariant at source line 200')
        need(all(v2(row[0])<=1 for row in H), 'price_bridge: invariant at source line 201')
        root,basis=digit_basis(y,H)
        need(y.bit_length()==K+1, 'price_bridge: invariant at source line 203')
        got=check_long_tail(H,root,K)
        need(got['row']==(-15,-2*y-12), 'price_bridge: invariant at source line 205')
        need(got['precision']==1, 'price_bridge: invariant at source line 206')
        # Every odd scalar multiple retains this precision, outside first-return L=4.
        need(got['precision']<4, 'price_bridge: invariant at source line 208')
        need(got['price']<=2*K+9, 'price_bridge: invariant at source line 209')
        # A cheap full-kernel row attains the asymptotic 9/2 envelope.
        special=[3*c for c in root]
        e0=[0]*len(root);e0[0]=-3;e0[1]=1
        e3=[0]*len(root);e3[3]=-3;e3[4]=1
        carry=[0]*len(root);carry[1]=-2;carry[2]=3;carry[3]=-1
        special=[a-3*b-c-7*d for a,b,c,d in zip(special,e0,e3,carry)]
        opt=check_long_tail(H,special,K)
        need(opt['row']==(33,-6*y+6) and opt['content']==3, 'price_bridge: invariant at source line 217')
        need(opt['Q']==F(2**(K+4),2*y+9), 'price_bridge: invariant at source line 218')
        for _ in range(100):
            scalar=rng.choice((-3,-1,1,3))
            vec=[scalar*c for c in root]
            for __ in range(5):
                rel=rng.choice(basis[1:]);a=rng.randint(-3,3)
                vec=[x+a*c for x,c in zip(vec,rel)]
            check_long_tail(H,vec,K)
            checked+=1
        rows.append(dict(K=K,y=y,H=y.bit_length(),root=got,special=opt,
                         root_coefficients=root,special_coefficients=special,
                         first_return_exit=H[3][0],first_return_price_lower=F(2*H[3][0],9)))
    # Independent coefficient-box enumeration at the smallest family member.
    exhaustive=0
    H=history(14,15)
    for coeff in product(range(-3,4),repeat=5):
        initial=mix(H,coeff)
        if initial[0]%2 and initial[0]*14+initial[1]==0:
            check_long_tail(H,coeff,3)
            exhaustive+=1
    controls=[]
    for p,beta,K,w in ((3,-1,7,4),(5,1,15,4)):
        numerator=2**(K+4)*(w-beta)-beta*(6*p-16)
        need(numerator%(p*p)==0, 'price_bridge: invariant at source line 241')
        y=numerator//(p*p)
        need(p!=5 or y%3==1, 'price_bridge: invariant at source line 243')
        H=history(y,K+15,p,beta)
        need(H[K+4][0]==w, 'price_bridge: invariant at source line 245')
        need(''.join('E' if h[0]%2==0 else 'C' for h in H[:K+4])=='ECCE'+'C'*K, 'price_bridge: invariant at source line 246')
        root,basis=digit_basis(y,H,p,beta)
        # Use the H-bit root only if its entire shifted support stays inside
        # the long C run; otherwise test a separate genuine source root.
        if len(root)<=K+4:
            rec=check_long_tail(H,root,K,p,beta)
            controls.append(dict(p=p,beta=beta,K=K,y=y,w=w,**rec))
        else:
            # A concrete genuine root using the first C deposit, no digit bound.
            coeff=[1,y//2,-y//2,0,0]
            if beta==-1:
                coeff=[1,-y//2,y//2,0,0]
            rec=check_long_tail(H,coeff,K,p,beta)
            controls.append(dict(p=p,beta=beta,K=K,y=y,w=w,**rec))
    signed=history(0,20,3,-1)
    need(all(y==0 and b==0 for y,a,b in signed), 'price_bridge: invariant at source line 261')
    return dict(sampled_complete_kernel_rows=checked,exhaustive_original_rows=exhaustive,
                records=rows,controls=controls,signed_fixed_point_vanishing=True)


def main():
    result=dict(short=short_checks(),digit_bridge=long_tail_checks())
    Path(sys.argv[1]).write_text(json.dumps(result,indent=2,default=str)+'\n')
    print(json.dumps(dict(moving_lifts=result['short']['moving_lifts'],
                         arbitrary_preimages=result['short']['arbitrary_preimages'],
                         high_quality_arbitrary=result['short']['high_quality_arbitrary'],
                         sampled_kernel_rows=result['digit_bridge']['sampled_complete_kernel_rows'],
                         exhaustive_original_rows=result['digit_bridge']['exhaustive_original_rows'],
                         controls=result['digit_bridge']['controls']),default=str))


if __name__=='__main__':
    main()
