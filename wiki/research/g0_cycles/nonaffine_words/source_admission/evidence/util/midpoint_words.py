"""Find exact half-word midpoint constructors; exhaustive only in listed cells."""
from collections import Counter, defaultdict
from itertools import combinations
from math import comb, gcd
from pathlib import Path
import json
import sys

HERE=Path(__file__).resolve().parent
OUT = HERE.parent / "output"
OUT.mkdir(exist_ok=True)
sys.path.insert(0,str(Path(__file__).resolve().parents[7]/'wiki/research/g0_cycles/nonaffine_words/native_traces/evidence/util'))
from arithmetic import carry, conductor, decode, literal, need


def word_from_cuts(cuts,R):
    a=(0,)+cuts+(R,)
    return [a[i+1]-a[i] for i in range(len(a)-1)]


def cell(t,R):
    a,b=2**R,3**t
    E,Dh=a+b,a-b
    powers=[3**(t-1-j) for j in range(t)]
    cw={}
    fibers=defaultdict(list)
    for cuts in combinations(range(1,R),t-1):
        c=powers[0]+sum(powers[j+1]*2**s for j,s in enumerate(cuts))
        need(c not in cw,'injective fixed-count carry encoding')
        cw[c]=cuts
        fibers[c%E].append(c)
    stat=Counter(words=len(cw))
    witnesses=[]
    for cs in fibers.values():
        if len(cs)<2:
            continue
        for ca,cb in combinations(cs,2):
            stat['plus_pairs']+=1
            mean=(ca+cb)//2
            if mean not in cw:
                continue
            stat['midpoint_pairs']+=1
            u=word_from_cuts(cw[ca],R)
            v=word_from_cuts(cw[cb],R)
            f=word_from_cuts(cw[mean],R)
            w=u+v
            d=conductor(w)
            try:
                xs=literal(w,d)
            except ValueError:
                stat['imprimitive_source']+=1
                continue
            ys=literal(f,d) if len(set(f))>1 else None
            # The fixed point is integral even if its presented period repeats.
            y0=d*mean//Dh
            need(d*mean==Dh*y0,'native integer midpoint')
            need(2*y0==xs[0]+xs[t],'actual phase midpoint')
            stat['primitive_constructors']+=1
            high=min(xs)>=3*d
            stat['high_minimum' if high else 'low_minimum']+=1
            if len(witnesses)<2 or (high and not any(z['high_minimum'] for z in witnesses)):
                witnesses.append(dict(t=t,R=R,d=d,u=u,v=v,target=f,
                    cu=ca,cv=cb,mean=mean,source_min=min(xs),source_max=max(xs),
                    target_anchor=y0,high_minimum=high,source=xs,target_phases=ys))
    return dict(t=t,R=R,counts=dict(stat)),witnesses


if __name__=='__main__':
    report=dict(cells=[],witnesses=[])
    for t in range(2,11):
        for R in range(t+1,27):
            if 2**R<=3**t or comb(R-1,t-1)>300000:
                continue
            row,w=cell(t,R)
            report['cells'].append(row)
            if w:
                report['witnesses'].extend(w)
                print('witness_cell',json.dumps(row),flush=True)
            (OUT/'midpoint_words.json').write_text(json.dumps(report,indent=2)+'\n')
        print('finished_t',t,flush=True)
    totals=Counter()
    for row in report['cells']:
        totals.update(row['counts'])
    print('TOTAL',dict(totals),'cells',len(report['cells']),flush=True)
