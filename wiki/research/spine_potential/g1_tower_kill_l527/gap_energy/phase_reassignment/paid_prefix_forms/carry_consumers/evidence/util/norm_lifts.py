"""S-unit-denominator carry lift, fixed-source cone and full output norms."""
from support import pc, require
import json
import math
import sys
from fractions import Fraction as F
from pathlib import Path

sys.set_int_max_str_digits(0)
from cone_geometry import positive_minimum


def outside(x,q):
    x=abs(x)
    require(x, 'x')
    x >>= pc.v2(x)
    while x%q==0:
        x//=q
    return x


def norm(coords,q):
    require(sum(coords)==0, 'sum(coords)==0')
    if any(x==0 for x in coords):
        return dict(valid=False,zero_coordinates=[i for i,x in enumerate(coords) if not x])
    G=math.gcd(*coords)
    prim=[x//G for x in coords]
    H=max(abs(x) for x in prim)
    W=math.prod(outside(x,q) for x in prim)
    return dict(valid=True,gcd=str(G),coordinates=[str(x) for x in prim],height=math.log2(H),
                outside_log=math.log2(W),Phi=math.log2(H)-math.log2(W))


def run(name,rows,q=3,sign=1):
    P=sum(r['D'] for r in rows)
    K=sum(r['k'] for r in rows)
    u0=int(rows[0]['u'])
    uN=int(rows[-1]['v'])
    C=0;k=0;p=0;tolls=[]
    for i,r in enumerate(rows):
        require(q**r['D']*int(r['u'])+sign*int(r['C']) == int(r['v'])<<r['k'], "q**r['D']*int(r['u'])+sign*int(r['C']) == int(r['v'])<<r['k']")
        if i:
            require(int(r['u'])==int(rows[i-1]['v']), "int(r['u'])==int(rows[i-1]['v'])")
        if q==5:
            require((int(r['u'])<<r['depth'])%3==1 and (int(r['v'])<<r['next_depth'])%3==1, "(int(r['u'])<<r['depth'])%3==1 and (int(r['v'])<<r['next_depth'])%3==1")
        p+=r['D']
        tolls.append(sign*int(r['C'])*(1<<k)*q**(P-p))
        C=q**r['D']*C+sign*int(r['C'])*(1<<k)
        k+=r['k']
    require(C==sum(tolls), 'C==sum(tolls)')
    M=1<<K;z=M*uN
    require(q**P*u0+C==z, 'q**P*u0+C==z')
    r=-C*pow(q**P,-1,M)%M
    A,B,cert=positive_minimum(r,K)
    lam=F(A,q**P)
    mu=F(q**P*B-A*C,M*q**P)
    require(outside(lam.denominator,q)==outside(mu.denominator,q)==1, 'outside(lam.denominator,q)==outside(mu.denominator,q)==1')
    require(lam*q**P==A and lam*C+mu*M==B, 'lam*q**P==A and lam*C+mu*M==B')
    L=A*u0+B
    require(L==M*(lam*uN+mu) and L%M==0, 'L==M*(lam*uN+mu) and L%M==0')
    m=L//M
    old=norm([q**P*u0]+tolls+[-z],q)
    new=norm([L,z-L,-z],q)
    # Compare the primitive coordinates and norm, retaining both gcd prices.
    reduced=norm([m,uN-m,-uN],q)
    if new['valid']:
        require(new['coordinates']==reduced['coordinates'] and new['Phi']==reduced['Phi'], "new['coordinates']==reduced['coordinates'] and new['Phi']==reduced['Phi']")
        require(int(new['gcd'])==M*int(reduced['gcd']), "int(new['gcd'])==M*int(reduced['gcd'])")
    patched=None
    if not new['valid']:
        # Explicit extra constant atom, fully retained, to avoid a zero term.
        patched=norm([L+M,z-L-M,-z],q)
        require(patched['valid'], "patched['valid']")
    result=dict(name=name,q=q,sign=sign,K=K,P=P,C=str(C),source=str(u0),endpoint=str(uN),
        A=str(A),B=str(B),lambda_coefficient=str(lam),mu_coefficient=str(mu),
        output_quotient=str(m),old=old,new=new,patched=patched,positive_cone=cert)
    if new['valid']:
        result['D']=old['Phi']-new['Phi']
    print(name,'K',K,'old Phi',round(old['Phi'],3),'output Phi',
          round(new['Phi'],3) if new['valid'] else 'zero residual',
          'D',round(result['D'],3) if 'D' in result else None,flush=True)
    return result


def source_norms(data):
    result=[]
    for record in data:
        q=record['q'];u=int(record['source']);aa=[int(a) for a in record['coefficients']]
        terms=[a*u**j for j,a in enumerate(aa) if a]
        L=sum(terms)
        full=norm(terms+[-L],q)
        subtotal=aa[-1];triangles=[]
        for a in reversed(aa[:-1]):
            new=subtotal*u+a
            if a:
                triangles.append(norm([subtotal*u,a,-new],q))
            subtotal=new
        require(subtotal==L, 'subtotal==L')
        result.append(dict(name=record['name'],degree=record['degree'],width=record['width'],
                           full=full,horner=triangles))
    return result
