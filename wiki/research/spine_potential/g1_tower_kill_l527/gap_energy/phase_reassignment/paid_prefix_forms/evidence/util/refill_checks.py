"""Exact plateau potential and CRT phase-change witnesses."""
from fractions import Fraction as F
from ramp_checks import v2
from bank_checks import need, fixtures

def H(u,d):
    return v2((3**d-(1<<(d+1)))*u+1)


def jump_fixture(d,e,n):
    need(d!=e and d>=2 and e>=2,'nonconstant growing-depth charts')
    L=n*(e+1)+1
    mod=1<<(L+1)
    c=3**e-(1<<(e+1))
    target=((1<<L)-1)*pow(c,-1,mod)%mod
    mod3=3**d
    desired=pow(1<<(e+1),-1,mod3)
    t=(desired-target)*pow(mod,-1,mod3)%mod3
    v=target+mod*t
    u=((v<<(e+1))-1)//3**d
    need(u>0 and u%2 and v%2,'positive fixed initial bank')
    need(3**d*u+1==v<<(e+1),'initial depth change')
    need(H(u,d)==min(d,e)+1 and H(v,e)==L,'exact refill')
    initial_u=u
    states=[u,v]
    for j in range(n):
        w=(3**e*v+1)>>(e+1)
        need(3**e*v+1==w<<(e+1) and w%2,'constant-depth unit edge')
        need(H(w,e)==H(v,e)-(e+1),'exact arithmetic potential drop')
        states.append(w); v=w
    return dict(d=d,e=e,n=n,initial=str(initial_u),states=[str(x) for x in states],
                initial_H=H(initial_u,d),refilled_H=L,initial_bits=initial_u.bit_length(),
                source_state=str((initial_u<<d)-1))


def refills():
    ans=[]
    for d,e,n in ((2,3,1),(2,3,4),(2,3,16),(7,8,8),(31,32,4),(31,32,16)):
        r=jump_fixture(d,e,n)
        ans.append(r)
        print('refill',d,e,n,r['initial_H'],r['refilled_H'],r['initial_bits'],flush=True)
    data=fixtures()
    fixture=[]
    for rec in data:
        rs=[]
        for r in rec['path']:
            if int(r['C'])!=1: continue
            u,v=int(r['u']),int(r['v']); d,e=r['depth'],r['next_depth']
            hd,he=H(u,d),H(v,e)
            R=u*(3**e*(1<<(d+1))-3**d*(1<<(e+1)))
            need((1<<(e+1))*((3**e-(1<<(e+1)))*v+1)
                 ==3**e*((3**d-(1<<(d+1)))*u+1)+R,'entire signed phase correction')
            if d==e: need(he==hd-(e+1),'constant depth')
            else: need(hd==min(d,e)+1,'depth change valuation')
            rs.append(dict(d=d,e=e,H=hd,next_H=he,correction_sign=(R>0)-(R<0),
                           correction_v2=v2(R) if R else None))
        fixture.append(dict(name=rec['name'],rows=rs))
        print('fixture refills',rec['name'],rs,flush=True)
    return dict(crt=ans,fixtures=fixture)
