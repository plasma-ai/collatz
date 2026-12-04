"""Exact correlated rounding sweeps; complete small native first tests.

The signed sweep uses both source modes. The common sweep uses the one
fractional residue orbit of a cyclic root. Neither presumes a target.
"""
from pathlib import Path
from fractions import Fraction as F
from collections import deque
import json,sys
from util.whole_phase_rounding import (profile,require,primitive_period,envelope,
    valuation,legal_envelopes,rounding,solve,checks,OWNER)


def sweep(R,S,V,kind):
    """All rounding patterns, including exact simultaneous breakpoints."""
    t=len(R);cuts={F(-1),F(1)} if kind=='signed' else {F(0),F(1)}
    for i,z in enumerate(R):
        frac=z-(z.numerator//z.denominator)
        if kind=='signed':
            if V[i]:
                c=(1-2*frac)*S[i]/V[i]
                if -1<=c<=1:cuts.add(c)
        else:
            c=1-frac
            if 0<=c<=1:cuts.add(c)
    cc=sorted(cuts)
    params=sorted(set(cc+[(x+y)/2 for x,y in zip(cc,cc[1:])]))
    seen=set();out=[]
    for s in params:
        theta=[(S[i]+s*V[i])/(2*S[i]) for i in range(t)] if kind=='signed' else [s]*t
        b=tuple(rounding(R[i],theta[i]) for i in range(t))
        if b not in seen:
            seen.add(b);out.append((kind+'/'+str(s),b))
    return out


def run(w,d,kind,guard=20000,keep_graph=False):
    p=profile(w,d);t=p['t'];alpha=p['alpha'][:t];D=p['D']
    require(t%2 and p['a']<2*t and primitive_period(w)==2*t and len(set(p['H']))>1,'source scope')
    require(all(x.denominator==1 for x in p['x']),'one actual native ordinary source')
    P=[d*x for x in p['P'][:t]];Q=[d*x for x in p['Q'][:t]]
    S=[x+y for x,y in zip(P,Q)];V=[(-1)**i*(P[i]-Q[i]) for i in range(t)]
    caps=envelope(p,d)
    theta={'plus':[(S[i]+V[i])/(2*S[i]) for i in range(t)],
           'minus':[(S[i]-V[i])/(2*S[i]) for i in range(t)],
           'floor':[F(0)]*t,'nearest':[F(1,2)]*t}
    means={'harmonic':([2*P[i]*Q[i]/S[i] for i in range(t)],False),
           'geometric':([P[i]*Q[i] for i in range(t)],True),
           'arithmetic':([S[i]/2 for i in range(t)],False),
           'quadratic':([(P[i]**2+Q[i]**2)/2 for i in range(t)],True)}
    seen={};queue=deque();targets={};edges={};raw_sweep_edges=0
    def insert(seed,parent,rule):
        seed=[max(1,min(caps[i],seed[i])) for i in range(t)]
        raw=[valuation(x) for x in seed]
        for side,q in legal_envelopes(alpha,raw):
            if parent is not None:edges.setdefault(parent,set()).add(q)
            if q not in seen:
                seen[q]={'parent':parent,'rule':rule+'/'+side,'seed':seed}
                queue.append(q)
    for name,(z,radical) in means.items():
        for rule,tt in theta.items():
            insert([rounding(z[i],tt[i],radical) for i in range(t)],None,name+'/'+rule)
    initial=set(seen);processed=0
    while queue and processed<guard:
        q=queue.popleft();processed+=1
        R=solve(alpha,[d*(1<<h) for h in q])
        if all(x.denominator==1 for x in R):
            targets[q]=checks(p,d,q,R,caps)
            continue
        j=[int(D*z)%D for z in R]
        require(all((2**alpha[i]*j[(i+1)%t]-3*j[i])%D==0 for i in range(t)),
                'one fractional residue orbit, including closure')
        for rule,tt in theta.items():
            insert([rounding(R[i],tt[i]) for i in range(t)],q,'projection/'+rule)
        kinds=['signed','common'] if kind=='both' else [kind]
        for sk in kinds:
            if sk=='baseline':continue
            zz=sweep(R,S,V,sk);raw_sweep_edges+=len(zz)
            for rule,seed in zz:insert(seed,q,'projection/'+rule)
    witness=None
    for q,z in targets.items():
        chain=[];cur=q
        while cur is not None:
            chain.append({'q':cur,**seen[cur]});cur=seen[cur]['parent']
        chain.reverse()
        if any('/signed/' in c['rule'] or '/common/' in c['rule'] for c in chain):
            witness={'target':z,'chain':chain};break
    if witness is None and targets:
        q,z=next(iter(targets.items()));chain=[];cur=q
        while cur is not None:
            chain.append({'q':cur,**seen[cur]});cur=seen[cur]['parent']
        witness={'target':z,'chain':list(reversed(chain))}
    result={'d':d,'t':t,'a':p['a'],'kind':kind,'initial':len(initial),
            'processed':processed,'generated':len(seen),'closed':not queue,
            'targets':len(targets),'raw_sweep_patterns':raw_sweep_edges,'witness':witness}
    if keep_graph:
        result['states']=[{'q':q,'origin':z,'edges':sorted(edges.get(q,set()))} for q,z in seen.items()]
    return result
