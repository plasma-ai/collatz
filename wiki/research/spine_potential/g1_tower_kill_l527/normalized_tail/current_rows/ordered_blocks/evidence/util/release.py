"""Full-fibre degree releases and independently priced mixed contact paths."""
from fractions import Fraction as F
from math import gcd, lcm
import json
from flint import fmpq_mat, fmpz_mat
from common import k, check, fq, scalar, qf, qm, OUTPUT
import sources as d
import sources as met

def snapshot(f,J,n,N,a,Y):
    if N>n+1:
        return k.snapshot(f,J,n,N,list(range(n+1)),a,Y)
    weights=[2**(n-m)*a**m for m in range(n+1)]
    sums=[]
    s=F(0)
    for m in range(n+1):
        s+=F(f[m]*2**m,a**m)
        sums.append(s)
    K=fmpz_mat([[int(i==j) for j in range(n+1)] for i in range(n+1)])
    T=fmpz_mat([[weights[m],int(weights[m]*sums[m])] for m in range(n+1)])
    if T.rank()!=2:
        return dict(image_rank=T.rank())
    E=qm([[weights[i]**2*int(i==j) for j in range(n+1)] for i in range(n+1)])
    R=E.inv()*fmpq_mat(T)
    Q=(fmpq_mat(T.transpose())*R).inv()
    return dict(image_rank=2,Q=Q,R=R,K=K,T=T,M=N+J[0],
                price=abs(Y)+sum(abs(F(f[m]*2**m,a**m)) for m in range(n+1)))


def geom(s,Y):
    Q=s['Q']
    r=qm([[1,-Y]])
    ell=scalar(r*Q*r.transpose())
    det=fq(Q.det())
    return ell,det,det/ell


def released(f,J,n,N,a,Y,s):
    """n,N -> n+1,N+1, with all old coordinates embedded isometrically."""
    rows=N-n-1
    omega=[2**(n-m)*a**m for m in range(n+1)]
    A=qm([[F(f[m+j],omega[m]) for m in range(n+1)] for j in range(1,rows+1)])
    AA=A*A.transpose()
    if rows and AA.det()==0:
        return dict(kind='dependent_rows')
    c=qm([[F(2*f[n+1+j],a**(n+1))] for j in range(1,rows+1)])
    sums=[]
    v=F(0)
    for m in range(n+2):
        v+=F(f[m]*2**m,a**m)
        sums.append(v)
    T=qm([[1,v] for v in sums[:-1]])
    tnew=qm([[1],[sums[-1]]])
    if rows:
        z0=-A.transpose()*AA.inv()*c
        kap=1+scalar(z0.transpose()*z0)
        v=tnew+T.transpose()*z0
        check(A*z0+c==fmpq_mat(rows,1),'new coefficient satisfies every retained row')
    else:
        kap=F(1)
        v=tnew
    Q=s['Q']
    ell,det,gamma=geom(s,Y)
    r=qm([[1,-Y]])
    unit=qm([[0,1]])
    p=scalar(r*Q*v)
    q=scalar(unit*Q*v)
    theta=scalar(r*Q*unit.transpose())/ell
    R=p*p/(kap*ell)
    B=scalar(v.transpose()*Q*v)/kap-R
    check(B==(q-theta*p)**2/(kap*gamma),'release transverse signed channel')
    check(R>=0 and B>=0,'degree-release nonnegative split')
    fresh=snapshot(f,J,n+1,N+1,a,Y)
    check(fresh['image_rank']==2,'full-row-rank degree release retains rank two')
    Qnew=Q-Q*v*v.transpose()*Q/qf(kap+scalar(v.transpose()*Q*v))
    check(fresh['Q']==Qnew,'Woodbury release against independent kernel')
    ne,nd,ng=geom(fresh,Y)
    check(ne==ell*(1+B)/(1+R+B),'release root norm')
    check(nd==det/(1+R+B),'release determinant')
    check(ng==gamma/(1+B),'release transverse norm')
    theta_new=scalar(r*Qnew*unit.transpose())/ne
    shift=-p*(q-theta*p)/(kap*ell*(1+B))
    check(theta_new==theta+shift,'release signed shear')
    fac=(1+B)**2/(1+R+B)
    check(ne/ng==ell/gamma*fac,'release signed factor')
    return dict(kind='release',R=str(R),B=str(B),factor=str(fac),
                bits=k.c.bitlog(fac),theta=str(theta_new),theta_shift=str(shift),snapshot=fresh)


def priced(word,s,a,eta,Y,n,N):
    e=s['M']
    rho=k.c.Q.bank_residue(word,e,a,eta)
    form=k.mat_list(s['Q'])
    w,_=met.active([[1,-rho],[0,2**e]],form,Y)
    lift=fmpq_mat([w])*s['Q']*s['R'].transpose()*fmpq_mat(s['K'])
    coeff=[fq(lift[0,j]) for j in range(n+1)]
    den=lcm(*(q.denominator for q in coeff))
    iw=[den*v for v in w]
    g=gcd(*iw)
    image_gcd=gcd(*w)
    check(image_gcd==2**k.v2(F(image_gcd)),'minimum has no common odd endpoint divisor')
    check(g==den*image_gcd,'complete denominator clearing and endpoint content')
    prim=[v//g for v in iw]
    eff=e-k.v2(F(image_gcd))
    weights=[2**(n-m)*a**m for m in range(n+1)]
    D=sum(abs(q)*wgt for q,wgt in zip(coeff,weights))
    Dprimitive=den*D/g
    certified=e+k.v2(F(den))
    check(certified-k.v2(F(g))==eff,'full dyadic precision after clearing')
    value=Y*prim[0]+prim[1]
    check(value!=0,'primitive actual-root guard')
    if eff>=0:
        check((rho*prim[0]+prim[1])%2**eff==0,'independent primitive source congruence')
    check(abs(value)<=Dprimitive*s['price'],'full-prefix primitive price')
    if (rho-Y)%2**e==0:
        check(Dprimitive*s['price']>=F(2)**eff,'actual positive integer ceiling')
    return dict(e=e,effective=eff,primitive=prim,
                denominator=str(den),gcd=str(g),cost=str(Dprimitive),
                price=str(s['price']),paid_margin=eff-k.c.bitlog(Dprimitive*s['price']),
                actual_mod_e=(rho-Y)%2**e==0)


def path(word,Y,a,eta,n0,steps,period,name):
    f,J,_=k.c.source_data(word,n0+3*steps+8,eta)
    n=n0
    N=n+1
    s=snapshot(f,J,n,N,a,Y)
    if s['image_rank']!=2:
        return dict(name=name,n0=n0,period=period,kind='rank_one_at_start')
    init=geom(s,Y)
    records=[]
    for j in range(1,steps+1):
        # Add contact; the source includes the entire original prefix.
        old=geom(s,Y)
        N+=1
        ss=snapshot(f,J,n,N,a,Y)
        if ss['image_rank']!=2:
            records.append(dict(kind='contact_rank_drop',n=n,N=N))
            break
        new=geom(ss,Y)
        factor=(new[0]/new[2])/(old[0]/old[2])
        records.append(dict(kind='contact',n=n,N=N,j=j,factor=str(factor)))
        s=ss
        if period and j%period==0:
            rel=released(f,J,n,N,a,Y,s)
            if rel['kind']=='release':
                s=rel.pop('snapshot')
                n+=1
                N+=1
            rel.update(n=n,N=N,j=j)
            records.append(rel)
    end=geom(s,Y)
    product=F(1)
    for r in records:
        if 'factor' in r:
            product*=F(r['factor'])
    check(end[0]/end[2]==init[0]/init[2]*product,'mixed contact-release telescope')
    validN=N-1 if records and records[-1]['kind']=='contact_rank_drop' else N
    price=priced(word,s,a,eta,Y,n,validN)
    return dict(name=name,n0=n0,period=period,kind='path',n=n,N=validN,
                factor=str(product),bits=k.c.bitlog(product),price=price,
                Q=[[str(q) for q in row] for row in k.mat_list(s['Q'])],
                ell2=str(end[0]),gamma2=str(end[2]),records=records)


def run():
    output=[]
    cases=[('actual4095',d.actual(4095,2600,3,1),4096,3,1,16,12),
           ('actual27',d.actual(27,2600,3,1),28,3,1,12,10),
           ('signed17',d.actual(17,2600,3,-1),16,3,-1,8,5),
           ('five7',d.actual(7,2600,5,1),22,5,1,8,5),
           ('P9',met.p9(2600),8,3,1,24,14),
           ('bounded_thue',met.bounded(2600,'thue'),8,3,1,24,14)]
    with (OUTPUT/'release.jsonl').open('w') as file:
        for name,word,Y,a,eta,n,steps in cases:
            for period in (0,1,3):
                result=path(word,Y,a,eta,n,steps,period,name)
                output.append(result)
                file.write(json.dumps(result)+'\n')
                file.flush()
                print({kk:result[kk] for kk in ('name','n','N','period','kind','bits') if kk in result},
                      'margin',result.get('price',{}).get('paid_margin'),flush=True)
    check(len(output) == 18 and sum(sum(t['kind']=='release' for t in r.get('records',[])) for r in output) == 77,
          'complete declared mixed-path and degree-release coverage')
    for result in output:
        if result['name'] == 'actual4095':
            check(F(result['factor']) < 1, 'tested actual deep-block releases retain negative ratio change')
    print('paths',len(output),'release identities',
          sum(sum(t['kind']=='release' for t in r.get('records',[])) for r in output),flush=True)
