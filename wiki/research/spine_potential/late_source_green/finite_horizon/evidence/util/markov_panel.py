"""Exact integer paths and finite weighted diagnostics for original-source defects."""
from fractions import Fraction as F
from collections import defaultdict
from functools import lru_cache
from pathlib import Path
import json, math

OUT = Path(__file__).resolve().parents[1]/'output'/'markov_panel.json'
OUT.parent.mkdir(exist_ok=True)
r = 49/80
c = F(4,5)

def theta(g):
    return F(g+64,64)**2

@lru_cache(maxsize=100000)
def win(x,a=3,b=1):
    y=x
    t=max(1,x.bit_length()-1)
    o=0
    for _ in range(t):
        if y&1:
            y=(a*y+b)//2
            o+=1
        else:
            y//=2
    return y,t,o

def val3(n):
    k=0
    while n%3==0:
        n//=3
        k+=1
    return k

def wt(z):
    return 2.0**(1.4*val3(z+1)-1.75*math.log2(z+1))

def positive(y,x):
    return y**49*5**80 > x**49*4**80

def head(z,a=3,b=1,cap=200):
    xs=[];ls=[]
    x=z; t=0;o=0
    for g in range(cap):
        if g and 2*x<=z:
            return xs,ls,False
        xs.append(x)
        ls.append(F(a**o,2**t))
        x,dt,do=win(x,a,b);t+=dt;o+=do
    return xs,ls,True

def root(z,a=3,b=1,cap=200):
    xs,ls,capped=head(z,a,b,cap)
    E=0.;S=0.;Sint=0.;B=0.;FL=0.;Ll=0.;Kl=0.
    positive_exits=[]; flats=[]
    for g,x in enumerate(xs):
        y,t1,o1=win(x,a,b);v,t2,o2=win(y,a,b)
        psi=(x/z)**r; age=float(theta(g));E+=age*psi
        hx=max(0.,(v/x)**r-.8)
        S+=age*psi*hx
        lam2=F(a**(o1+o2),2**(t1+t2))
        hl=max(0.,float(lam2)**r-.8)
        Ll+=age*float(ls[g])**r*hl
        survives=g+2<len(xs)
        if survives:
            Sint+=age*psi*hx
            Kl+=age*float(ls[g])**r*hl
        elif not capped:
            B+=age*psi*hx
            if positive(v,x):
                positive_exits.append(dict(g=g,x=x,one=y,two=v,z=z))
        if positive(v,x):
            flats.append(g)
            if survives:
                FL+=age*(xs[g+2]/z)**r
    return dict(z=z,a=a,b=b,gamma=len(xs) if not capped else None,
                capped=capped,E=E,S=S,internal=Sint,exit=B,flat_shifted=FL,
                flat_fraction=FL/E,lambda_unsigned=Ll,lambda_killed=Kl,
                flats=flats,positive_exits=positive_exits,xs=xs)

def band(H,a=3,b=1,cap=120):
    W=E=S=Si=B=FL=L=K=0.;vs=defaultdict(float);vl=defaultdict(float)
    first_exit=None;caps=0
    for z in range(2**H,2**(H+1)):
        d=root(z,a,b,cap);w=wt(z);W+=w
        E+=w*d['E'];S+=w*d['S'];Si+=w*d['internal'];B+=w*d['exit']
        FL+=w*d['flat_shifted'];L+=w*d['lambda_unsigned'];K+=w*d['lambda_killed']
        caps+=d['capped']
        if first_exit is None and d['positive_exits']:
            first_exit=d['positive_exits'][0]
        for g,x in enumerate(d['xs']):
            vs[g]+=w*(x/z)**r
        _,lam,_=head(z,a,b,cap)
        for g,l in enumerate(lam):
            vl[g]+=w*float(l)**r
    known_horizon=cap-2 if caps else len(vl)
    Q=sum(float(theta(g))*max(0.,vs.get(g+2,0.)-.8*vs[g])
          for g in range(known_horizon))
    Qlam=sum(float(theta(g))*max(0.,vl.get(g+2,0.)-.8*vl[g])
             for g in range(known_horizon))
    nh=2**((5*H+7)//8)
    Qlam_n=(sum(float(theta(g))*max(0.,vl.get(g+2,0.)-.8*vl.get(g,0.))
               for g in range(min(nh,len(vl))))
             if not caps or nh<=known_horizon else None)
    return dict(H=H,a=a,b=b,W=W,E_W=E/W,S_W=S/W,internal_W=Si/W,
                exit_W=B/W,flat_fraction=FL/E,lambda_unsigned_W=L/W,
                lambda_killed_W=K/W,Q_W=Q/W,capped=caps,first_exit=first_exit,
                Qlambda_W=Qlam/W,Qlambda_N_W=Qlam_n/W if Qlam_n is not None else None,N=nh,
                Q_known_horizon=known_horizon,
                Vlambda2_W=vl.get(2,0.)/W)

# Coefficient identity, including N=0,1, independently of any orbit.
for N in range(80):
    lhs={g:theta(g)-c*theta(g+2) for g in range(N)}
    rhs=defaultdict(F)
    rhs[0]+=1;rhs[1]+=theta(1);rhs[N]-=theta(N);rhs[N+1]-=theta(N+1)
    for g in range(N):
        rhs[g+2]+=theta(g+2);rhs[g]-=c*theta(g+2)
    if not all(lhs.get(g,0)==rhs[g] for g in set(lhs)|set(rhs)):
        raise RuntimeError('finite polynomial boundary identity')

if __name__=='__main__':
    rows=[root(z) for z in [13,20,27,31,703,8191,81809,63728127]]
    odd=[root(2**(H+1)-1) for H in (4,8,12,20,40,80,160)]
    bands=[band(H) for H in (4,8,9,10,11,12)]
    controls=[root(10,3,-1,32),root(208,5,1,32),root(27,5,1,8),
              root(31,5,1,8),root(63728127,5,1,8)]
    controls_bands=[band(8,3,-1,40),band(8,5,1,8)]
    result=dict(identity_checks=80,threshold=float(F(191,1280)/F(1089,1024)),
                panel=rows,all_odd=odd,bands=bands,controls=controls,
                controls_bands=controls_bands)
    OUT.write_text(json.dumps(result,indent=2)+'\n')
    for label,values in [('panel',rows),('all_odd',odd),('bands',bands),
                         ('controls',controls),('controls_bands',controls_bands)]:
        for d in values:
            print(label,json.dumps({k:v for k,v in d.items() if k not in ('xs','flats')}),flush=True)
    print('PASS finite coefficient identity and targeted arithmetic replay')
