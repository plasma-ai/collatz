"""Native-lattice recovery and two-recovery residual-renewal first tests.

Complete colored superset from L12992 bounds, then exact current, deadline,
source and affine-coefficient checks. Five declared tiny-carrier prefixes;
unchanged source, original, payment71 and constants. No infinite supplier.
"""
from fractions import Fraction as F
from math import gcd, isqrt
from pathlib import Path
import json
import sys
import time

ROOT=Path(__file__).resolve().parents[6]
OUT=Path(__file__).resolve().parents[1]/'output'
OUT.mkdir(exist_ok=True)
EV=ROOT/'wiki/theory/g2_divergence/L12992_paid_source_supported_exchange_paths/evidence'
sys.path.insert(0,str(EV/'util'))
import support_bank as sb


def need(p,s):
    if not p:
        raise ArithmeticError(s)


def val(p,z):
    need(z>0,'positive valuation input')
    k=0
    while z%p==0:
        z//=p
        k+=1
    return k


def core(z):
    return sb.unit(abs(z))


def encode(x):
    if isinstance(x,F):
        return str(x)
    raise TypeError(type(x))


inputs=json.loads((Path(__file__).resolve().parents[1]/'assets/recovery_prefixes.json').read_text())
n=inputs['source']
need(n==59718906902231428199135911,'same ordinary source')
need(inputs['initial_payment']==71,'unchanged initial payment')
need(inputs['basis']==[[56,60],[14,18]],'same observed return basis')
hs=sb.history(n,149)
need(len({row['x'] for row in hs})==150,'all observed differences are nonzero')
cuts={t:sb.Cut(hs[t]) for t in range(150)}
times=inputs['cuts']
need(times==[71,104,109,112,118,140,148,149],'declared finite cut grid')
def original(row):
    A,B=row
    need(A>0 and gcd(A,B)==1,'primitive original input')
    return F(A*n+B,A)
q0=original(inputs['initial'])
need(inputs['initial']==[133734320049626216811,308396621495008988467],'same initial original')
qaux=F(hs[18]['x']-hs[14]['x'])/(cuts[18].P-cuts[14].P)
delta=qaux-q0
U0=core(q0.numerator)
need(q0==F(hs[60]['x']-hs[56]['x'])/(cuts[60].P-cuts[56].P),'actual initial return')


_support={}
def supported(z,t,den=False):
    z=core(z)
    key=(z,t,den)
    if key in _support:
        return _support[key]
    if den:
        while z%11==0:
            z//=11
    while (g:=gcd(z,U0))>1:
        z//=g
    for j in range(1,t+1):
        for i in range(j):
            while (g:=gcd(z,hs[j]['x']-hs[i]['x']))>1:
                z//=g
        if z==1:
            break
    _support[key]=z==1
    return z==1


def affine_supported(q,t):
    weight=(q-q0)/delta
    return (weight==0 or
            (supported(abs(weight.numerator),t) and supported(weight.denominator,t,True)))


def body(q,t):
    return q>0 and cuts[t].body(q)


def pair(q,r,t,terminal=None):
    if q<=0 or r<=0 or q==r:
        return None
    ratio=r/q
    R,S=ratio.numerator,ratio.denominator
    H=max(R,S)
    CS=core(R)*core(S)*core(abs(R-S))
    y,yy=cuts[t].P*q,cuts[t].P*r
    J=max(y,yy)*F(CS,H)
    price=J.numerator**16 <= hs[t]['x']**15*J.denominator**16
    native=core(q.numerator)%core(S)==0
    row=dict(t=t,q_in=q,q_out=r,ratio=ratio,J=J,
             leading=[y.denominator,yy.denominator],
             body=body(q,t) and body(r,t) and 2*max(y,yy)>=hs[t]['x'],
             price=price,subquarter=4*J<hs[t]['x'],native=native,
             output_support=supported(r.numerator,t),
             coefficient_support=affine_supported(r,t),terminal=terminal,
             deadline=terminal is None or body(r,terminal))
    row['paid']=all(row[k] for k in ('body','price','subquarter','native','deadline'))
    row['supported']=row['output_support'] and row['coefficient_support']
    return row


def color(q,r):
    ratio=max(q,r)/min(q,r)
    M,N=ratio.numerator,ratio.denominator
    D=M-N
    matches=[]
    for p,rp in ((2,3),(3,2)):
        P,Q=p**val(p,M),rp**val(rp,N)
        u,v=M//P,N//Q
        if P>1 and Q>1 and gcd(u*v*D,6)==1:
            matches.append(dict(M=M,N=N,D=D,u=u,v=v,P=P,Q=Q,p=p,
                                two=P if p==2 else Q,three=Q if p==2 else P))
    need(len(matches)==1,'unique native coloring')
    return matches[0]


cases=[]
def add_case(name,prefix,large,other):
    tiny=abs(large-other)
    need(prefix[-1][1]==tiny,'prefix reaches the stated tiny carrier')
    check=[]
    current=q0
    for k,(t,q) in enumerate(prefix):
        terminal=prefix[k+1][0] if k+1<len(prefix) else next(z for z in times if z>t)
        r=pair(current,q,t,terminal)
        need(r and r['paid'],'complete paid tiny prefix '+name)
        check.append(r)
        current=q
    z=color(large,other)
    cases.append(dict(name=name,prefix=check,tiny=tiny,large=max(large,other),
                      old=z,created=prefix[-1][0],prefix_supported=all(r['supported'] for r in check)))

for case in inputs['cases']:
    prefix=[(t,original(row)) for t,row in case['prefix']]
    large,other=map(original,case['old_originals'])
    add_case(case['name'],prefix,large,other)
    need(cases[-1]['old']['D']==case['remainder'],'specified primitive remainder')
need(len(cases)==5,'five declared tiny-carrier prefixes')

Xmin=min(hs[t]['x'] for t in times[1:-1])
Hmax=max(2*cuts[t].cap**2*hs[t]['x'] for t in times[1:-1])
cap=isqrt((Hmax+2*Xmin-1)//(2*Xmin))+1
need(2*cap**2*Xmin>=Hmax,'complete common height bound')
start=time.monotonic()
trs=sb.triples(Xmin,cap)
print('common bank',len(trs),'seconds',round(time.monotonic()-start,2),flush=True)

for case in cases:
    old=case['old']
    q=case['tiny']
    qY=case['large']
    epsilon=F(old['u']*old['v']*old['D'],old['M'])
    recoveries=[]
    for ti,t in enumerate(times[1:-1],1):
        if t<=case['created'] or not body(q,t):
            continue
        y=cuts[t].P*q
        X=hs[t]['x']
        if 4*y>=X:
            continue
        terminal=times[ti+1]
        for M,N,D,CS,u,v,P,Q in trs:
            if y.numerator%D:
                continue
            r=q*F(M,D)
            yy=cuts[t].P*r
            if 2*yy<X or yy>2*X or not body(r,t):
                continue
            J=y*u*v
            if J.numerator**16>X**15*J.denominator**16 or 4*J>=X or not body(r,terminal):
                continue
            rec=pair(q,r,t,terminal)
            need(rec and rec['paid'] and rec['J']==J,'complete recovery replay')
            p=2 if P&(P-1)==0 else 3
            new2=P if p==2 else Q
            new3=Q if p==2 else P
            g=gcd(D,old['D'])
            d1,D1=D//g,old['D']//g
            lattice=gcd(old['two'],new2)*gcd(old['three'],new3)
            w=r/qY
            if p==old['p']:
                knum=D1*M-d1*old['M']
                need(knum%lattice==0,'same orientation lattice')
                k=knum//lattice
                need(w==1+F(k*lattice,d1*old['M']),'same orientation normalized value')
            else:
                knum=D1*M+d1*old['N']
                need(knum%lattice==0,'opposite orientation lattice')
                k=knum//lattice
                need(w==F(k*lattice,d1*old['M'])-F(old['N'],old['M']),
                     'opposite orientation normalized value')
            loss=old['two']*old['three']//lattice
            B=F(2*X,cuts[t].P*qY)
            if r!=qY:
                need(lattice<=(B+1)*d1*old['M'],'native rectangle bound')
                need(loss*d1 >= F(old['Q'],old['u']*(B+1)), 'loss or collateral inequality')
            residual=abs(r-qY)
            renewal=None
            if 0<residual<q:
                later=times[ti+2] if ti+2<len(times) else None
                if later is not None:
                    renewal=pair(r,residual,terminal,later)
            rec.update(native_two=new2,native_three=new3,d=D,d1=d1,
                       consumes_initial=gcd(D,U0)>1,u=u,v=v,p=p,
                       common_native=lattice,native_loss=loss,lattice_k=k,
                       relative_large=w,northeast=new2>=old['two'] and new3>=old['three'],
                       residual_ratio=residual/q,renewal=renewal)
            recoveries.append(rec)
    case['recoveries']=recoveries
    case['old_relative_price']=epsilon
    # Stronger repair: pair two independently paid large recoveries from the
    # same tiny carrier, rather than insisting one endpoint is the old Y.
    joint=[]
    for first in recoveries:
        ti=times.index(first['t'])
        if ti+2>=len(times):
            continue
        v,w=times[ti+1],times[ti+2]
        for second in recoveries:
            if second['t']!=v:
                continue
            residual=abs(first['q_out']-second['q_out'])
            if not 0<residual<q:
                continue
            bridge=pair(first['q_out'],residual,v,w)
            joint.append(dict(first_t=first['t'],second_t=v,terminal=w,
                              q1=first['q_out'],q2=second['q_out'],residual=residual,
                              ratio=residual/q,bridge=bridge,
                              source_supported=(case['prefix_supported'] and first['supported']
                                                and second['supported'] and bridge is not None
                                                and bridge['supported'])))
    case['joint_renewals']=joint
    summary=dict(case=case['name'],prefix_supported=case['prefix_supported'],
                 recoveries=len(recoveries),new_recoveries=sum(r['q_out']!=qY for r in recoveries),
                 supported=sum(r['supported'] for r in recoveries),
                 collateral=sum(r['d1']>1 for r in recoveries),
                 northeast=sum(r['northeast'] and r['q_out']!=qY for r in recoveries),
                 initial_consumptions=sum(r['consumes_initial'] for r in recoveries),
                 old_endpoint_contractions=sum(0<r['residual_ratio']<1 for r in recoveries),
                 paid_old_renewals=sum(r['renewal'] is not None and r['renewal']['paid'] for r in recoveries),
                 joint_contractions=len(joint),
                 paid_joint_renewals=sum(r['bridge'] is not None and r['bridge']['paid'] for r in joint))
    expected={
        'remainder_5':(6,0,6,True),
        'remainder_1':(4,0,4,False),
        'remainder_37':(5,1,4,False),
        'remainder_15149':(3,0,3,False),
        'remainder_6469705075':(13,10,0,False),
    }[case['name']]
    observed=tuple(summary[k] for k in ('recoveries','new_recoveries','supported','prefix_supported'))
    need(observed==expected,'exact finite recovery and support domain')
    for k in ('collateral','northeast','initial_consumptions','old_endpoint_contractions',
              'paid_old_renewals','joint_contractions','paid_joint_renewals'):
        need(summary[k]==0,'scoped zero count '+k)
    case['summary']=summary
    print(json.dumps(summary),flush=True)

out=dict(source=n,initial=inputs['initial'],initial_payment=71,times=times,
         complete_superset_tuples=len(trs),cases=cases)
(OUT/'triangle_recovery.json').write_text(json.dumps(out,indent=2,default=encode)+'\n')
print('elapsed',round(time.monotonic()-start,2),flush=True)
