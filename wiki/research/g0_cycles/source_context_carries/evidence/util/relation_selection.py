"""All four-phase relations on specified complete sources or an open path."""
from collections import defaultdict, Counter
from itertools import combinations
from fractions import Fraction
from math import gcd
from pathlib import Path
import json

from core import need, source, rank, row, strip, excursion

HERE = Path(__file__).resolve().parent.parent


def first_carry(xs, es, supp, signs, c, cyclic=True):
    K=len(es)
    def val(i):return xs[i%K] if cyclic else xs[min(i,K)]
    def letter(i):return es[i%K] if cyclic else (es[i] if i<K else 2)
    groups=[list(zip(supp,signs))]
    for t in range(K+1):
        future=[]
        for group in groups:
            X=sum(s*val(i+t) for i,s in group);N=sum(s for i,s in group)
            need(X==N==0,'parent value and count')
            parts=defaultdict(list)
            for i,s in group:parts[letter(i+t)].append((i,s))
            W={a:sum(s*val(i+t+1) for i,s in g) for a,g in parts.items()}
            counts={a:sum(s for i,s in g) for a,g in parts.items()}
            need(sum((1<<a)*x for a,x in W.items())==3*X+c*N,'affine charge')
            h=0;hs=[]
            for a in range(min(W),max(W)+1):
                need((h+W.get(a,0))%2==0,'integer carry')
                h=(h+W.get(a,0))//2
                if h:hs.append((a,h,*strip(h)))
            need(h==0,'terminal carry')
            if hs:return dict(depth=t,W=W,N=counts,carries=hs)
            need(not any(counts.values()),'small support count payment')
            future.extend(parts.values())
        groups=future
    need(not cyclic,'primitive separation')
    return None


def all_relations(xs,es):
    table=defaultdict(list)
    for i,j in combinations(range(len(es)),2):
        key=(xs[i]+xs[j],tuple(sorted((es[i],es[j]))))
        for k,l in table[key]:
            if len({i,j,k,l})==4:yield [k,l,i,j],[1,1,-1,-1]
        table[key].append((i,j))


def check(label, es, open_start=None):
    if open_start is None:
        c,xs,D,G=source(es);cyclic=True
    else:
        c=1;D=G=None;cyclic=False;xs=[];es=[];x=open_start
        while x!=1:
            need(len(es)<1000,'open path completes')
            xs.append(x);x,a=row(x,c);es.append(a)
        xs.append(1)
    sr=rank(es);outcomes=Counter();minimum=None;records=[];cache={}
    for supp,sgn in all_relations(xs,es):
        r=first_carry(xs,es,supp,sgn,c,cyclic)
        if r is None:
            outcomes['all_zero_to_base']+=1;continue
        for a,h,d,v2,v3 in r['carries']:
            if d not in cache:cache[d]=excursion(d,c,sr,10000)
            fate=cache[d]
            outcomes[fate['kind']]+=1
            rec=dict(support=supp,signs=sgn,depth=r['depth'],a=a,h=h,d=d,
                     v2=v2,v3=v3,N=r['N'],gcd_offset=gcd(d,c),
                     fate={k:v for k,v in fate.items() if k!='states'})
            records.append(rec)
            if minimum is None or d<minimum['d']:minimum=rec
    result=dict(label=label,word=es,open_start=open_start,c=c,G=G,
                source_min=min(xs),source_rank=sr,relations=len(records),
                distinct_carries=len(cache),outcomes=dict(outcomes),minimum=minimum,
                records=records)
    print(label,'K',len(es),'relations/carries',len(records),len(cache),
          'outcomes',dict(outcomes),'min/c',None if minimum is None else
          str(Fraction(minimum['d'],c)),flush=True)
    return result


def main():
    words=json.loads((HERE/'assets'/'words.json').read_text())
    cases=[('large_carry40',list(map(int,'2222112211222122211122221112212221122121'))),
           ('relation40',words['relation40']),
           ('guard17',[1]*7+[2]*10),('graph306',words['graph306'])]
    out=[check(label,es) for label,es in cases]
    out.append(check('ordinary_open',[],1789722051))
    return out
