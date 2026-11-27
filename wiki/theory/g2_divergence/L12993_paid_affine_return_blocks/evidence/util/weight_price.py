"""Reconstruct each paid target through source weights, charging the full edge.

The canonical two-return basis spans the entire denominator-allowed module.
It does not make the weight's numerator or the paid edge free.  Check the
exact affine-to-primitive-triple formula and whether this particular basis
has weights supported by the actually observed source differences.
"""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import json
import sys

ROOT=Path(__file__).resolve().parents[6]
OUT=Path(__file__).resolve().parents[1]/'output'
OUT.mkdir(exist_ok=True)
EV=ROOT/'wiki/theory/g2_divergence/L12992_paid_source_supported_exchange_paths/evidence'
sys.path.insert(0,str(EV/'util'))
from arithmetic_checks import core, need, orbit, pair, v2
from support_bank import N0, INIT, Cut

hs=orbit(N0,149)
P=[F(3**z['s'],2**z['t']) for z in hs]
d=v2(N0+1)
qa=F(hs[d]['x'])/P[d]
qb=F(N0+1)
need(qa==F(hs[d+1]['x']-hs[d]['x'])/(P[d+1]-P[d]),'low is actual even return')
need(qb==F(hs[1]['x']-hs[0]['x'])/(P[1]-P[0]),'high is actual odd return')
Ea,Aa=qa.numerator,qa.denominator
Eb,Ab=qb.numerator,qb.denominator
Delta=Eb*Aa-Ea*Ab
A0,B0=INIT
q0=F(A0*N0+B0,A0)
U0=core(q0.numerator)

def row(q):
    return q.denominator,q.numerator-N0*q.denominator

def support_remainder(z,t):
    z=core(z)
    witnesses=[]
    for j in range(t+1):
        for i in range(j):
            source=abs(hs[j]['x']-hs[i]['x'])
            need(source>0,'distinct observed states')
            while (g:=gcd(z,source))>1:
                z//=g
                witnesses.append(dict(i=i,j=j,factor=g))
            if z==1:
                return z,witnesses
    while (g:=gcd(z,U0))>1:
        z//=g
        witnesses.append(dict(initial=True,factor=g))
    return z,witnesses

blocks=json.loads((OUT/'common_content.json').read_text())['blocks']
edges={}
for b in blocks:
    for e in b:
        edges.setdefault((e['t'],e['q_in'],e['q_out']),e)
out=[]
for e in edges.values():
    t=e['t']
    q,qq=F(e['q_in']),F(e['q_out'])
    E,A=q.numerator,q.denominator
    lam=(qq-qa)/(qb-qa)
    L,K=lam.numerator,lam.denominator
    T=K*Ea*Ab+L*Delta
    D=K*Aa*Ab
    need(T>0 and qq==F(T,D),'positive affine output')
    g=gcd(A*T,E*D)
    R,S=A*T//g,E*D//g
    need(F(R,S)==qq/q and gcd(R,S)==1,'primitive ratio from affine weights')
    CS=core(R)*core(S)*core(R-S)
    J=P[t]*q*F(CS,S)
    replay=pair(hs[t],row(q),row(qq))
    need(replay and replay['J']==J and replay['paid'] and replay['prototype'] and replay['subquarter'],
         'complete price from affine-to-ratio formula')
    N,a=Cut(hs[t]).local(q)
    c=a*S//(gcd(a,R)*gcd(N,S))
    NN=N*R//(gcd(a,R)*gcd(N,S))
    need((NN,c)==Cut(hs[t]).local(qq),'exact outgoing reduced leading')
    u=109 if t==104 else 112
    clocks,odds=u-t,hs[u]['s']-hs[t]['s']
    later=c*2**clocks//(gcd(c,3**odds)*gcd(NN,2**clocks))
    need(later==Cut(hs[u]).local(qq)[1] and Cut(hs[u]).body(qq),'terminal transport charged')
    leftover,witnesses=support_remainder(L,t)
    out.append(dict(t=t,deadline=u,R0=core(R),S0=core(S),weight=str(lam),
                    weight_core_num=core(L),unsupported_weight_core=leftover,
                    weight_supported=leftover==1,support_witnesses=witnesses,
                    J=str(J),leading=c,terminal_leading=later))
record=dict(source=N0,initial=list(INIT),initial_payment=71,
            basis_low_return=[d,d+1],basis_high_return=[0,1],
            targets=len(out),exact_price_and_deadline_replays=len(out),
            canonical_supported_weights=sum(x['weight_supported'] for x in out),
            records=out)
(OUT/(Path(__file__).stem+'.json')).write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps({k:v for k,v in record.items() if k!='records'},indent=2))
print('unsupported weight core bit lengths', [x['unsupported_weight_core'].bit_length() for x in out])
