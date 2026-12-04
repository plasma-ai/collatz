"""Whole-phase product-mean rectification with the full signed source mode.

Candidate construction, not a proof of existence. All accepted targets are
checked from the complete equations. A guard never means a complete failure.
"""
from pathlib import Path
from fractions import Fraction as F
from math import isqrt, gcd
from collections import deque
import json, sys

OWNER=Path(__file__).resolve().parents[1]
from util.arithmetic import profile, valuation, require, primitive_period
from util.cyclic_compatibility import solve, envelope
from util.detached_repairs import legal_envelopes
from util.branch_shooting import full_columns


def rounding(z,theta,radical=False):
    """floor(z+theta); radical=True interprets z as the radicand."""
    if not radical:
        r=z+theta
        return r.numerator//r.denominator
    k=isqrt(z.numerator//z.denominator)
    require(F(k*k)<=z<F((k+1)**2),'exact radical floor')
    # theta=1 is an actual +1 shift, retained as a separate rule.
    threshold=F(k+1)-theta
    return k+int(z>=threshold*threshold)


def checks(p,d,q,R,caps):
    t,a,D=p['t'],p['a'],p['D']
    v=[p['alpha'][i]+q[(i+1)%t]-q[i] for i in range(t)]
    require(min(q)==0 and max(q)<=a-t and min(v)>=1,'canonical legal q')
    N=sum(c*(1<<h) for c,h in zip(p['c'],q))
    require(d*N==D*R[0],'full D equation')
    require(d*N%D==0 and all(x.denominator==1 for x in R),'full ordinary closure')
    R=list(map(int,R))
    require(all(1<=x<=c for x,c in zip(R,caps)),'complete canonical envelope')
    require(all(valuation(x)==h for x,h in zip(R,q)),'exact heights')
    y=[R[i]>>q[i] for i in range(t)]
    require(d!=1 or 1 not in y,'unit target avoids the trivial cycle')
    for i in range(t):
        require(y[i]>0 and y[i]%2==1,'positive odd core')
        require((y[(i+1)%t]<<v[i])==3*y[i]+d,'literal adjacency and closure')
        full_columns(R[i],q[i],d,p['alpha'][i],R[(i+1)%t])
    pp=primitive_period(v)
    require(pp<=t<2*t and sum(v[:pp])<=a<2*a,'both original primitive ranks')
    require(not (set(y)&set(p['x'])),'target is disjoint from the original primitive cycle')
    delta=F(R[0])-d*p['P'][0]
    charge=sum(p['c'][i]*d*((1<<q[i])-(1<<p['ell'][i])) for i in range(t))
    charge-=(1<<a)*d*p['U'][0]
    require(D*delta==charge,'signed source charge')
    require(charge!=0,'no exact-zero-switch target')
    require(F(R[0])-d*p['P'][t]-delta==d*p['U'][0],'actual exchanged seam')
    return {'q':q,'v':v,'R':R,'y':y,'N':N,'unit_residue':N%D,
            'charge':str(charge),'primitive_ranks':[pp,sum(v[:pp])]}


def run(w,d,guard=2000,project_conductor=False):
    p=profile(w,d);t=p['t'];alpha=p['alpha'][:t]
    require(t%2 and p['a']<2*t and primitive_period(w)==2*t and len(set(p['H']))>1,'source scope')
    require(all(x.denominator==1 for x in p['x']),'one actual native ordinary source')
    P=[d*x for x in p['P'][:t]];Q=[d*x for x in p['Q'][:t]]
    S=[x+y for x,y in zip(P,Q)]
    V=[((-1)**i)*(P[i]-Q[i]) for i in range(t)]
    require(((-1)**t)*d*p['U'][t]==V[0],'odd-t signed periodicity')
    caps=envelope(p,d)
    k=d//gcd(d,p['D']) if project_conductor else 1
    require(all(c>=k for c in caps),'positive conductor multiples in the finite box')
    theta={
        'plus':[(S[i]+V[i])/(2*S[i]) for i in range(t)],
        'minus':[(S[i]-V[i])/(2*S[i]) for i in range(t)],
        'floor':[F(0)]*t,
        'nearest':[F(1,2)]*t,
    }
    require(all(0<x<1 for key in ('plus','minus') for x in theta[key]),'source thresholds')
    means={
        'harmonic':([2*P[i]*Q[i]/S[i] for i in range(t)],False),
        'geometric':([P[i]*Q[i] for i in range(t)],True),
        'arithmetic':([S[i]/2 for i in range(t)],False),
        'quadratic':([(P[i]**2+Q[i]**2)/2 for i in range(t)],True),
    }
    seen={};queue=deque();targets={};direct=[]

    def insert(seed,parent,rule):
        seed=[k*max(1,min(caps[i]//k,seed[i])) for i in range(t)]
        raw=[valuation(x) for x in seed]
        for side,q in legal_envelopes(alpha,raw):
            if q not in seen:
                seen[q]={'parent':parent,'rule':rule+'/'+side,'seed':seed}
                queue.append(q)

    for name,(z,radical) in means.items():
        for rule,tt in theta.items():
            insert([rounding(z[i]/(k*k if radical else k),tt[i],radical) for i in range(t)],None,name+'/'+rule)
    initial=set(seen)
    processed=0
    while queue and processed<guard:
        q=queue.popleft();processed+=1
        R=solve(alpha,[d*(1<<h) for h in q])
        if all(x.denominator==1 for x in R):
            target=checks(p,d,q,R,caps)
            target['origin']=seen[q]
            targets[q]=target
            if q in initial:direct.append(q)
        # A successful target is absorbing; no enumeration of an entire cell.
        else:
            for rule,tt in theta.items():
                insert([rounding(R[i]/k,tt[i]) for i in range(t)],q,'projection/'+rule)
    witness=None
    for q,z in targets.items():
        chain=[];cur=q
        while cur is not None:
            chain.append({'q':cur,**seen[cur]});cur=seen[cur]['parent']
        chain.reverse()
        if len(chain)>1:
            witness={'target':z,'chain':chain};break
    if witness is None and targets:
        q,z=next(iter(targets.items()))
        witness={'target':z,'chain':[{'q':q,**seen[q]}]}
    return {'d':d,'t':t,'a':p['a'],'conductor_projected':project_conductor,'k':k,
            'initial':len(initial),'processed':processed,
            'generated':len(seen),'closed':not queue,'direct_targets':len(direct),
            'targets':len(targets),'witness':witness,
            'target_words':sorted([z['v'] for z in targets.values()])}
