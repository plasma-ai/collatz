"""Exact projected-weight factorization for the entire quartic lattice.

This validates the coefficients used in the analytic (all degrees, logarithmic
normalization) return-price proof.  It does not numerically integrate a torus.
"""
from collections import defaultdict
from fractions import Fraction as Q
from pathlib import Path
import json
from . import circuit_price as C
from .circuit_repair import W, EDGES, project_weight

OUT=Path(__file__).resolve().parents[1] / 'output'
ZERO=(0,0,0,0)

def D(length):return {(j,0,0,0):1 for j in range(length)}

def shift(p,v):return {tuple(x+y for x,y in zip(k,v)):a for k,a in p.items()}

def add(p,q,scale=1):
    r=defaultdict(int,p)
    for k,v in q.items():r[k]+=scale*v
    return {k:v for k,v in r.items() if v}

def square(p):
    out=defaultdict(int)
    for k,v in p.items():
        for l,u in p.items():out[tuple(x-y for x,y in zip(k,l))]+=v*u
    return {k:v for k,v in out.items() if v}

def analytic_weight(N):
    starts=[0]+[t+1 for t in range(N-1) if C.XS[t]%2==0]
    lengths={t:(starts[j+1] if j+1<len(starts) else N)-t for j,t in enumerate(starts)}
    p={ZERO:1}
    for a in lengths.values():p=add(p,square(D(a)))
    # The head-4/head-18 pair, with eta18/eta4 = w*z3/(z1*z2).
    pair=add(D(7),shift(D(2),(1,-1,-1,1)))
    p=add(add(add(p,square(pair)),square(D(7)),-1),square(D(2)),-1)
    # The head-38/head-45/head-46 component.
    triple=add(add(D(3),shift(D(1),(0,1,-1,0))),shift(D(6),(0,1,0,0)))
    p=add(p,square(triple))
    for a in [3,1,6]:p=add(p,square(D(a)),-1)
    if N==84:
        newpair=add(D(3),shift(D(7),(0,0,0,1)))
        p=add(add(add(p,square(newpair)),square(D(3)),-1),square(D(7)),-1)
    return p,lengths

def main():
    result={}
    for N in [76,84]:
        actual=project_weight(N,[W]+EDGES,C.ONE)
        predicted,lengths=analytic_weight(N)
        C.require(actual==predicted,'all actual finite weight coefficients')
        enlarged=project_weight(N,[(1,Q(1),0),W]+EDGES,C.ONE)
        C.require(all(k[0]==0 for k in enlarged),'pure-time generator adds no finite weight terms')
        C.require({k[1:]:v for k,v in enlarged.items()}==actual,'enlarged-lattice projection')
        result[str(N)]={'heads':len(lengths),'lengths':lengths,'weight_support':len(actual)}
    lengths=result['76']['lengths']
    C.require([lengths[t] for t in [32,27,73]]==[2,3,3],'three singleton lengths')
    for t,prime in [(32,1063),(27,1889),(73,71)]:
        C.require((C.XS[t]+1)%prime==0,'distinguished singleton prime')
        C.require(all((C.XS[u]+1)%prime for u in lengths if u!=t),'prime unique among heads')
    B=1+sum(a*a for a in lengths.values())+54
    result['old_conditional_root_upper']=B
    result['uniform_log_increment_lower']='log(1+1/'+str(B*B)+')'
    xs=C.orbit(871,114)
    depths=[((x+1)&-(x+1)).bit_length()-1 for x in xs]
    score=[3*d-2*t for t,d in enumerate(depths)]
    C.require(xs[112:115]==[2,1,2],'explicit eventual cycle')
    C.require(depths[76]==6 and score[76]>max(score[77:]),'globally pd deep head')
    C.require(xs[82:85]==[3644,1822,911],'complete halving return ends at 84')
    result['pd']={'time':76,'depth':6,'score':score[76],'later_max_through_repeat':max(score[77:]),
                  'cycle_entry':112,'return_rows':xs[76:85]}
    result['row_product']=40485888000
    C.require(sum(C.POS)==sum(C.NEG)==164,'quartic time balance')
    for indices in [C.POS,C.NEG]:
        p=1
        for t in indices:p*=xs[t]+1
        C.require(p==result['row_product'],'quartic integer product')
    (OUT/'log_price_certificate.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=1))

if __name__=='__main__':main()
