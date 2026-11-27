"""Complete bounded centered-phase seed dictionaries for one failed source."""
from itertools import combinations_with_replacement
from pathlib import Path
from math import gcd
import json
from phase_seeds import source, decode, rank, rots, require

HERE = Path(__file__).resolve().parents[1] / "output"

def sums(values,h):
    if h==0:return [(0,())]
    return [(sum(values[i] for i in ids),ids) for ids in combinations_with_replacement(range(len(values)),h)]

def run():
    row=json.loads((HERE/'first_failure.json').read_text())['first_failure']
    w=tuple(row['source']);k,a=len(w),sum(w)
    d,g,c,x=source(w);R=rank(w,g);centers=[v-c for v in x]
    cache={};out={'source':w,'D':d,'G':g,'c':c,'rank':R,'levels':{}}
    for h in range(1,5):
        allsets={j:sums(centers,j) for j in range(h+1)}
        positive=set();records=[];classes=set();nstrict=0;ntotal=0
        for p in range(h+1):
            for u,plus in allsets[p]:
                for v,minus in allsets[h-p]:
                    seed=c+u-v
                    if seed<=0:continue
                    positive.add(seed)
                    if seed not in cache:cache[seed]=decode(seed,c,3,k,a)
                    ans=cache[seed]
                    if ans is None:continue
                    ntotal+=1
                    t,ys,r=ans
                    if r>=R:continue
                    nstrict+=1
                    can=min(rots(t))
                    if can in classes:continue
                    classes.add(can)
                    # Numerator identity, all full prime powers simultaneously.
                    ns=[rowx*g for rowx in x]
                    from checks import numerator
                    require(numerator(t)==sum(ns[j] for j in plus)-sum(ns[j] for j in minus)+(1-len(plus)+len(minus))*d,
                            'source-only integer numerator identity')
                    records.append({'plus':plus,'minus':minus,'constant':1-len(plus)+len(minus),
                                    'seed':seed,'target':t,'rank':r,'G_target':gcd(numerator(t),d)})
        records.sort(key=lambda v:v['rank'])
        out['levels'][h]={'positive_distinct_seeds':len(positive),'return_certificates':ntotal,
                          'strict_certificates':nstrict,'strict_classes':len(classes),'witnesses':records}
        if records:break
    (HERE/'centered_repair.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({h:{**{q:r[q] for q in ('positive_distinct_seeds','return_certificates','strict_certificates','strict_classes')},
                              'best':r['witnesses'][:1]} for h,r in out['levels'].items()},indent=2))

if __name__=='__main__':run()
