"""First repairs of near-cell height sinks: signed multipliers and windows."""
import json
from math import gcd
from pathlib import Path
from itertools import product
from census import carry,numerators,period,need,factor,bounds,values
from signed_rank import ops,decode

HERE=Path(__file__).resolve().parents[1] / "output"
sources=json.loads((HERE.parent/'assets/sinks.json').read_text())['hits']
operators=ops(17,27)
result=[]
for src in sources:
    e=tuple(src['source']);b=src['b'];K=len(e);A=sum(e)
    D=(1<<A)-3**K;E=D//gcd(D,b)
    ns=numerators(e);M=max(ns)
    signed=[]
    for c,s,mat,den,odd,full in operators:
        v=decode(mat,den,odd,e)
        if v is None:continue
        vs=numerators(v)
        integral=carry(v)%E==0
        lower=(period(v),max(vs))<(period(e),M)
        signed.append(dict(op=[c,s],target=v,denominator=odd,full_D_unit=full,
                           actual_source_unit=gcd(odd,E)==1,integral=integral,lower=lower))
    closing=[];candidate_count=0
    for j in range(K):
        rot=e[j:]+e[:j]
        for t in range(2,K):
            P=rot[:t-1];S=sum(P);r=carry(P+(1,))
            lo,hi=bounds(P+(1,),3,b)
            for k in range(lo,hi+1):
                candidate_count+=1
                delta=(1<<(S+k))-3**t
                if (b*r)%delta:continue
                v=P+(k,);ys=values(P,k,3,b)
                need(all(y.denominator==1 and y>0 and int(y)%2 for y in ys),'literal proper return')
                p=period(v)
                closing.append(dict(phase=j,t=t,k=k,target=v,period=p,
                                    max=int(max(ys)),nonfixed=p>1))
    caps=[(M//x).bit_length()-1 for x in ns]
    ps=factor(E);res={p:0 for p,a,q in ps};counts=0;profiles=[]
    for r in product(*(range(x+1) for x in caps)):
        if not any(r):continue
        v=tuple(e[i]+r[i]-r[(i+1)%K] for i in range(K))
        if min(v)<1:continue
        rt=carry(v);counts+=1
        for p in res:res[p]+=rt%p==0
        profiles.append(dict(heights=r,target=v,carry=rt,residue=rt%E))
    need(counts==src['nonzero_profiles'],'complete height census agrees')
    need(all(p['residue'] for p in profiles),'height sink')
    row=dict(source=e,b=b,E=E,signed=signed,window_candidates=candidate_count,
             window_closing=closing,height_prime_zero_counts=res,height_profiles=profiles)
    result.append(row)
    print(json.dumps(dict(b=b,E=E,q=src['q'],signed_words=len(signed),
                          signed_admitted_descents=sum(z['integral'] and z['lower'] for z in signed),
                          window_candidates=candidate_count,window_closing=len(closing),
                          nonfixed_closing=sum(z['nonfixed'] for z in closing),
                          height_profiles=counts,height_prime_zero_counts=res)),flush=True)
(HERE/'sink_repairs.json').write_text(json.dumps(result,indent=2)+'\n')
