"""Engineer double -4 roots by cancelling derivatives of two zero blocks."""
import json
from collections import defaultdict

from .arithmetic import A
from .zero_search import compositions


def evals(prefix):
    v,d,s=0,0,0
    for e in list(prefix)+[1]:
        d,v=v-4*d,-4*v+2**s
        s+=e
    return v,d


def run(output, max_block=10):
    groups=defaultdict(list)
    for k in range(2,max_block+1):
        for total in range(k-1,2*k+2):
            for prefix in compositions(total,k-1):
                v,d=evals(prefix)
                if v!=0 or d==0:
                    continue
                power=A.ALGEBRA.valuation(abs(d),2)
                groups[abs(d)//2**power].append((prefix,d,power))
    trials=[]
    primitive=[]
    root_normalized=[]
    for odd,blocks in groups.items():
        for pu,du,vu in blocks:
            ku=len(pu)+1
            for pv,dv,vv in blocks:
                kv=len(pv)+1
                if ((-1)**kv*du>0)==(dv>0):
                    continue
                eu=2*kv+vu-vv
                last_u=eu-sum(pu)
                if last_u<1:
                    continue
                k=ku+kv
                for total in range(k+1,2*k):
                    if not 3**k<2**total or 2**total*3**k>10**k:
                        continue
                    last_v=total-eu-sum(pv)
                    if last_v<1:
                        continue
                    w=list(pu)+[last_u]+list(pv)+[last_v]
                    P=A.polynomial([1]*k,w)
                    A.require(P(-4)==P.derivative()(-4)==0,'engineered double root')
                    d,ns=A.numerators(w)
                    rec=dict(word=w,D=d,minimum=[min(ns),d],primitive=A.primitive(w))
                    trials.append(rec)
                    if rec['primitive'] and min(ns)>=3*d:
                        primitive.append(rec)
                        sums=A.ALGEBRA.prefixes(w)
                        delta=[k*sums[i]-total*i for i in range(k)]
                        low=min(delta)
                        rec['normalized_roots']=[]
                        for cut in range(k):
                            if delta[cut]!=low:
                                continue
                            wn=w[cut:]+w[:cut]
                            pp=A.polynomial([1]*k,wn)
                            root=dict(cut=cut,word=wn,value=int(pp(-4)),
                                      derivative=int(pp.derivative()(-4)))
                            rec['normalized_roots'].append(root)
                            if pp(-4)==pp.derivative()(-4)==0:
                                root['paired']=A.inspect(wn)
                                root_normalized.append(root)
    if max_block == 10:
        A.require(sum(map(len,groups.values())) == 9008 and len(trials) == 2521
                  and len(primitive) == 48 and not root_normalized,
                  'complete stated derivative-splice search')
    result=dict(max_block=max_block,blocks=sum(map(len,groups.values())),raw_constructions=len(trials),
                primitive_minimum_three=primitive,normalized_double=root_normalized,
                trials=trials)
    (output/f'zero_splice_{max_block}.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k!='trials'}),flush=True)
