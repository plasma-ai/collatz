"""Retain the entire unchanged original price at later binary anchors.

Known inherited sources are included even when their full entry exceeds the
24-odd search cap. The searched repair is tested for gain above that actual
benchmark, never credited for merely reproducing its future.
"""
from fractions import Fraction as F
import json
from entry_states import CASES, BLOCKS, states, literal
from entry_prefixes import search

ENTRY={12:(1,1,1,1,2),24:(1,1,1,2,1,2,1,2,1,1,1,2),36:(1,1,2)}
out=[]
for K,m0,B0 in CASES:
    n=36*m0+31;m=m0;es=[];heads=[n]
    for _ in range(K):
        e=0 if m%128==18 else 1;es.append(e)
        m=(243*m+106+e)//128;heads.append(36*m+31)
    source=n
    for b in reversed(ENTRY[K]):
        if (2**b*source-1)%3:raise RuntimeError('inherited entry not integral')
        source=(2**b*source-1)//3
    if literal(source,ENTRY[K])!=n:raise RuntimeError('inherited entry not literal')
    for j in (1,2,4,K//2):
        earlier=tuple(b for e in es[:j] for b in BLOCKS[e])
        future=tuple(b for e in es[j:] for b in BLOCKS[e])
        prefix=ENTRY[K]+earlier;known_full=prefix+future
        actual_price=F(243,128)**j;benchmark=B0*actual_price
        if literal(source,prefix)!=heads[j] or literal(source,known_full)!=heads[-1]:
            raise RuntimeError('complete known source lost')
        if F(3**len(prefix),2**sum(prefix))!=benchmark:
            raise RuntimeError('inherited entry price lost')
        st,_=states(future);nodes=0;wins=[]
        for (s,d),rev in st.items():
            y=2**s*heads[j]+d
            best,count=search(y,benchmark*2**s);nodes+=count
            if best is None:continue
            q,z,pre=best;full=tuple(reversed(pre))+tuple(reversed(rev))
            if literal(z,full)!=heads[-1]:raise RuntimeError('actual late merger failed')
            ratio=q/(2**s*actual_price)
            if F(3**len(full),2**sum(full))/F(243,128)**K!=ratio:
                raise RuntimeError('earlier original entry was dropped')
            wins.append(dict(source=z,s=s,d=d,whole_original_ratio=str(ratio),
                             over_known=str(ratio/B0)))
        out.append(dict(K=K,anchor=j,original=n,actual_entry_price=str(actual_price),
                        known_source=source,known_entry_odd_count=len(prefix),
                        known_entry_exceeds_search_cap=len(prefix)>24,
                        known_whole_ratio=str(B0),states=len(st),nodes=nodes,wins=wins))
print(json.dumps(dict(search_extra_odd_cap=24,scale_cap=10,tests=out),indent=2))
