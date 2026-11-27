"""Complete run-row content, exact multiplicities and paid two-row completion."""
from fractions import Fraction as F
from math import gcd, lcm
import json
from flint import fmpz_mat
from common import k, check, qm, fq, OUTPUT
import sources as d
import sources as met
from endpoint import minimum

def val(n,p):
    if not n:
        return None
    v=0
    while n%p==0:
        n//=p
        v+=1
    return v


def runs(word,Y,a,eta):
    u,v=1,0
    R=F(Y)
    m=0
    out=[]
    i=0
    while i<len(word):
        if word[i]:
            j=i
            while j<len(word) and word[j]:
                j+=1
            if j==len(word):
                break
            g=gcd(u,v)
            out.append(dict(t=i,m=m,d=j-i,E=j,u=u,v=v,g=g,R=R,S=F(v,u)))
            while i<j:
                u,v=a*u,a*v
                R=F(a,2)*R
                i+=1
                m+=1
        else:
            v+=eta*2**i
            R=(R+eta)/2
            i+=1
        check(F(u*Y+v,2**i)==R,'complete original bank row identity')
    return out


def recurrence(rr,a,eta):
    total=0
    ties=0
    rows=[]
    for x,y in zip(rr,rr[1:]):
        e=y['t']-x['E']
        depth=x['d']
        check(e>=1,'positive intervening even gap')
        check(y['u']==a**depth*x['u'],'slope update')
        vv=a**depth*x['v']+eta*2**x['E']*(2**e-1)
        check(y['v']==vv,'full intercept update')
        kappa=val(x['v'],a)
        lam=val(2**e-1,a)
        order=2 if a==3 else 4
        predicted=0 if e%order else 1+val(e,a)
        check(lam==predicted,'prime-specific LTE weight')
        if kappa is None or depth+kappa != lam:
            nxt=lam if kappa is None else min(depth+kappa,lam)
        else:
            ties+=1
            unit=x['v']//a**kappa+eta*2**x['E']*((2**e-1)//a**lam)
            nxt=lam+val(unit,a) if unit else None
        check(val(y['v'],a)==nxt,'exact resonant or nonresonant multiplicity')
        exponent=y['m'] if nxt is None else min(y['m'],nxt)
        check(y['g']==a**exponent,'complete endpoint gcd, not coefficient content')
        if e==1:
            check(y['g']==1,'one-even-step reset of all odd content')
        total+=7
        rows.append(dict(t=y['t'],depth=depth,gap=e,lambda_a=lam,
                         content_exponent=exponent,resonant=(kappa is not None and depth+kappa==lam)))
    return total,ties,rows


def pair(word,Y,a,eta,x,y):
    E=y['E']
    delta=E-x['E']
    A=fmpz_mat([[2**delta*x['u'],2**delta*x['v']],[y['u'],y['v']]])
    det=int(A.det())
    check(det!=0 and val(det,2)==E,'exact aligned-pair determinant valuation')
    H=A.hnf()
    h1,h12,h2=map(int,(H[0,0],H[0,1],H[1,1]))
    a2,c2=2**val(h1,2),2**val(h2,2)
    b2=h12*pow(h1//a2,-1,c2)%c2
    rho=d.bank(word,E,a,eta)
    check((a2,c2,b2)==(1,2**E,(-rho)%2**E),'two rows generate the full odd-saturated Gamma')
    sa,sb=sorted((x['S'],y['S']))
    check(sa<sb,'distinct exact prefix endpoints')
    w,D=minimum(rho,E,Y,sa,sb)
    cc=qm([w])*qm([[int(A[i,j]) for j in range(2)] for i in range(2)]).inv()
    coeff=[fq(cc[0,i]) for i in range(2)]
    check(all(c.denominator%2 for c in coeff),'odd denominators in aligned row coordinates')
    n=y['m']
    degree_shift=n-x['m']
    # The isometric shift itself can have an EVEN denominator; retain it.
    pl=coeff[0]*F(2)**(delta-degree_shift)
    p0=coeff[1]
    exactD=abs(pl)*2**degree_shift*a**x['m']+abs(p0)*a**n
    check(exactD==D,'exact full-source weighted endpoint cost')
    b=lcm(pl.denominator,p0.denominator)
    iw=[b*v for v in w]
    g=gcd(*iw)
    wg=gcd(*w)
    check(g==b*wg,'complete endpoint gcd after all denominator clearing')
    prim=[v//g for v in iw]
    eff=E+val(b,2)-val(g,2)
    check(eff==E-val(wg,2),'effective precision retains even clearing')
    cost=b*D/g
    price=max(abs(Y+sa),abs(Y+sb))
    value=Y*prim[0]+prim[1]
    check(value!=0,'actual bank nonroot after full division')
    check(abs(value)<=price*cost,'original full-source endpoint price')
    if (Y-rho)%2**E==0:
        check(price*cost>=F(2)**eff,'same integer bank ceiling')
    if eff>=0:
        check((rho*prim[0]+prim[1])%2**eff==0,'independently certified primitive precision')
    ratio=F(2)**eff/(price*cost)
    return dict(t0=x['t'],t1=y['t'],E=E,degree=n,delta=delta,
                degree_shift=degree_shift,det_odd=str(abs(det)//2**E),
                primitive=prim,effective=eff,denominator=str(b),complete_gcd=str(g),
                cost=str(cost),price=str(price),paid_ratio=str(ratio),
                certified_positive=ratio>1,margin=k.c.bitlog(ratio))


def run():
    cases=[('actual27',d.actual(27,900,3,1),28,3,1),
           ('actual4095',d.actual(4095,900,3,1),4096,3,1),
           ('signed17',d.actual(17,900,3,-1),16,3,-1),
           ('five7',d.actual(7,900,5,1),22,5,1),
           ('P9',met.p9(1500),8,3,1),
           ('primitive_counter', [1,1,0,0]+met.p9(1500),8,3,1)]
    results=[]
    checks=0
    for name,word,Y,a,eta in cases:
        rr=runs(word,Y,a,eta)
        count,ties,records=recurrence(rr,a,eta)
        checks+=count
        if name=='P9':
            check(all(r['g']==1 for r in rr),'unmixed P9 has no odd run-row content at any sampled start')
        if name=='primitive_counter':
            r=rr[1]
            check((r['t'],r['m'],r['d'],r['u'],r['v'],r['g'],r['R'])
                  ==(4,2,2,9,12,3,F(21,4)),'full-envelope primitive counterexample')
            check(r['E']==6 and F(r['u']*Y+r['v'],r['g'])==28,
                  'primitive certificate 28 < 64')
            check(d.bank(word,6,3,1)==20,'actual admissible root residue at precision six')
        pairs=[]
        for j in (1,2,5,11,24):
            if j>=len(rr):
                continue
            pairs.append(pair(word,Y,a,eta,rr[0],rr[j]))
            if j>1:
                pairs.append(pair(word,Y,a,eta,rr[j-1],rr[j]))
        result=dict(name=name,run_count=len(rr),resonances=ties,content=records,pairs=pairs)
        results.append(result)
        print(name,'runs',len(rr),'resonances',ties,'pairs',len(pairs),
              'best pair margin',max(p['margin'] for p in pairs),flush=True)
    check(checks == 10724 and sum(len(r['pairs']) for r in results) == 54,
          'complete declared content and pair coverage')
    out=dict(recurrence_checks=checks,cases=results,
             counterexample=dict(Y=8,word='1100 followed by P9',row=[9,12],
                                 precision=6,endpoint_gcd=3,primitive=[3,4],
                                 value=28,price='28/3',coefficient_cost=3,
                                 compatible_bank_mod_64=20))
    (OUTPUT/'run_rows.json').write_text(json.dumps(out,indent=2)+'\n')
    print('recurrence checks',checks,'pair calibrations',sum(len(r['pairs']) for r in results))
