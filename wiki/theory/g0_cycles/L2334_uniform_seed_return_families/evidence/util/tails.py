"""All-height, arbitrary-ones-tail certificates for a fixed prefix gamma.

The analytic tail bound is proved in L2333_fixed_core_tail_certificate/_proof.md. Each listed gamma has an
unbounded number of final normal ones and a final high letter. Exhaustive
checks below concern only the finite range where SD could fail.
"""
from itertools import product
from pathlib import Path
from math import gcd
import json

def require(ok,msg):
    if not ok:raise RuntimeError(msg)
def val(x):
    require(x!=0,'nonzero valuation')
    return (abs(x)&-abs(x)).bit_length()-1

def certify(gamma):
    r=len(gamma);Eg=sum(gamma);delta=Eg-r
    p=d=1
    for a in reversed(gamma):p,d=(1<<a)*p+d,3*d
    require(d==3**r and p>=d and p%2==1,'positive rational reference')
    m0=r+1
    while (1<<(2*(m0+delta))) < p*((1<<(m0+delta))+3**m0):m0+=1
    H0=3
    while (1<<H0)<2*p or 3**Eg*4**H0<2*d*p*p*3**H0:H0+=1
    emax=(p-1).bit_length()-1 if p>1 else -1
    mmax=max(m0-1,H0-1+emax-delta,r)
    checks=0;high=[];bad=[];hmax_seen=0
    for m in range(r+1,mmax+1):
        P=m+delta-1;N=3**m;R=(N//d)*p-(1<<(P+1))
        require(R>0,'prefix numerator')
        hmax=((R*((1<<(P+1))+N))>>(P+1)).bit_length()
        hmax_seen=max(hmax_seen,hmax)
        inv=pow(N,-1,1<<(P+hmax+1))
        for H in range(3,hmax+1):
            B=1<<H;c=B-1;mod=1<<(P+H+1)
            v=(c*R*inv)&(mod-1);checks+=1
            if not 0<3*v<c:continue
            num=c*R-N*v
            require(num>0 and num%mod==0,'high event')
            A=val(num);ell=A-P;s=num>>A
            require(ell>H,'exact high exponent')
            row={'H':H,'m':m,'v':v,'s':s,'ell':ell}
            # Independent direct reconstruction on every admitted cylinder.
            z=v;word=list(gamma)+[1]*(m-r-1)
            Rp=0;Ap=0
            for a in word:
                q=3*z-c;require(val(q)==a,'literal prefix')
                z=q//(1<<a);Rp=3*Rp+(1<<Ap);Ap+=a
            q=3*z-c
            require(val(q)==ell and -q//(1<<ell)==s,'literal endpoint')
            require(Ap==P and 3*Rp+(1<<Ap)==R,'independent numerator')
            require((c*p-d*v)>0 and val(c*p-d*v)==P+1,'rational reference clock')
            high.append(row)
            if s>v:
                b=1
                while c%(3*b)==0:b*=3
                row['source_denominator_compatible']=v%b==0
                bad.append(row)
    return {'gamma':list(gamma),'p':p,'d':d,'delta':delta,'m0':m0,'H0':H0,
            'mmax':mmax,'max_height_checked':hmax_seen,'checks':checks,
            'high_cases':high,'bad':bad}

gammas={tuple([1]*j+[2]) for j in range(33)}
for r in range(1,6):
    for head in product(range(1,5),repeat=r-1):
        for last in range(2,5):gammas.add(head+(last,))
gammas.add(())
rows=[]
for i,g in enumerate(sorted(gammas,key=lambda g:(len(g),g)),1):
    row=certify(g);rows.append(row)
    if row['bad']:
        print('FAILURE',json.dumps(row),flush=True)
        break
    if i%128==0:print('families',i,'cylinders',sum(r['checks'] for r in rows),flush=True)
out={'families_requested':len(gammas),'families_checked':len(rows),
     'checks':sum(r['checks'] for r in rows),'max_m':max(r['mmax'] for r in rows),
     'max_height':max(r['max_height_checked'] for r in rows),
     'failures':[r for r in rows if r['bad']],'rows':rows}

print(json.dumps({k:v for k,v in out.items() if k not in ('rows','failures')},indent=2),flush=True)
print('failure families',len(out['failures']),flush=True)

require(out['families_checked']==1052 and out['checks']==2700296, 'complete core domain')
require(not out['failures'], 'fixed-core SD conclusion')

RESULT = out
