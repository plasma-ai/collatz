"""Reconstruct the retained L/L domain and the exact long H/H witness."""
import sys, json
from pathlib import Path
from fractions import Fraction as F
from itertools import combinations
from collections import defaultdict, Counter
EV = Path(__file__).resolve().parents[1]
from arithmetic import word, states
from arithmetic import lg
from arithmetic import basis, canonical, normalized
from arithmetic import check_one
from arithmetic import require

fixture=json.loads((EV/'assets/literal_inputs.json').read_text())
st=Counter()
for case in fixture['barycenter_sources']:
    data=case['data']; R=case['radius']
    w=word(data['types'],data['permutations'],2,data['closing'])
    xs,K,E,D=states(w); mu,off=basis(w)
    v,a=F(1,3),F(-1,3); up={K-1:(v,a)}
    for c in range(K-2,K-R-1,-1):
        v,a=2**w[c]*v/3,(2**w[c]*a-1)/3; up[c]=(v,a)
    groups=defaultdict(list)
    for aa,bb in combinations(range(R),2):
        d=lg(xs[bb])-lg(xs[aa])
        if not d: continue
        scale=F(2)**d
        m=(scale*mu[bb]-mu[aa])/(scale-1)
        b=(scale*off[bb]-off[aa])/(scale-1)
        for c,(vc,ac) in up.items():
            cf=canonical(xs,(aa,bb,c)); nn=normalized(xs,cf,D)
            groups[m/vc,(ac-b)/vc].append((aa,bb,c,d,cf,nn))
    for gg in groups.values():
        for t1,t2 in combinations(gg,2):
            aa,bb,c,d,cf,nn=t1; ap,bp,cp,dp,cfp,nnp=t2
            st['ratio_matches']+=1
            if not nn or not nnp: continue
            if nn[1]*cf[c]*up[c][0]!=nnp[1]*cfp[cp]*up[cp][0]: continue
            st['actual_amplitudes']+=1
            if cp<c:
                aa,bb,c,d,cf,nn,ap,bp,cp,dp,cfp,nnp=ap,bp,cp,dp,cfp,nnp,aa,bb,c,d,cf,nn
            r=cp-c
            require((ap-aa,bp-bb,dp)==(r,r,d),'retained shift class')
            require(w[aa:ap]==w[bb:bp]==w[c:cp],'retained complete word identity')
            eps=(lg(xs[cp])-lg(xs[c]))-(lg(xs[bp])-lg(xs[bb]))
            X=lg(xs[c])-max(lg(xs[aa]),lg(xs[bb]))
            from math import gcd
            g=2**gcd(X,abs(d))-1
            # The canonical annular ordering may reverse temporal orientation.
            raw_top=F(2)**(lg(xs[c])-lg(xs[aa]))-F(2)**(lg(xs[c])-lg(xs[bb]))
            orient=F(cf[c]*g,raw_top)
            require(abs(orient)==1,'primitive orientation')
            u=orient*nn[1]
            predicted=(u/g)*(1-F(2)**(-eps))*(xs[bb]-xs[aa])
            require(nn[0]-nnp[0]==predicted,'full residual projection identity')
            require(nn[0]==nnp[0],'retained zero gaps')
            st['epsilon_'+str(eps)]+=1
require(st['ratio_matches']==93419 and st['actual_amplitudes']==66223,
        'complete retained L/L domain')
data=fixture['long_source']
w=word(data['types'],data['permutations'],2,data['closing'])
xs,K,E,D=states(w)
forms=[]
for tri in [(9,153,283),(5,154,284)]:
    cf=canonical(xs,tri); nn=normalized(xs,cf,D)
    forms.append([[i,str(nn[1]*z)] for i,z in sorted(cf.items())])
out=check_one({'forms':forms},w,xs)
require([out]==fixture['long_pair_witness'],'retained long-return projection with actual divisor')
print(json.dumps(dict(lower_transport=st,long_return=out),indent=2))
