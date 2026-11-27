"""Find a compact all-depth counterexample; each small forward path is literal."""
import json
from pathlib import Path

OUT=Path(__file__).resolve().parents[1]/"output"
OUT.mkdir(exist_ok=True)
from frontier_probe import layer_at,prune,need

BOUND=10000
first={1:1,2:1}
for q in range(3,BOUND+1):
    x=q;path=[];seen=set()
    while x not in first:
        need(x not in seen,'unresolved control cycle')
        need(len(path)<10000,'no unresolved trajectory')
        seen.add(x);path.append(x)
        x=(3*x+1)//2 if x%2 else x//2
    for x in path:first[x]=q

found=[]
for z in range(3,BOUND+1,2):
    layer={z:''}
    for cut in range(1,13):
        nxt={}
        for q,w in layer.items():
            nxt.setdefault(2*q,w+'E')
            if q%3==2:nxt.setdefault((2*q-1)//3,w+'O')
        layer=nxt
        # The selector is tested only before the inverse exploration has
        # already found a cheap head. Do not recycle an irrelevant late cut.
        if min(layer)<z:
            break
        full=min((first.get(q,BOUND+1),q,w) for q,w in layer.items())
        if full[0]>=z:continue
        kept=prune(layer,1,3)
        reduced=min((first.get(q,BOUND+1),q,w) for q,w in kept.items())
        if reduced[0]>=z:
            found.append({'original':z,'cut':cut,'width':3,'modulus':3,
                          'full':full,'retained_minimum_known':reduced,
                          'frontier':sorted(layer.items()),'kept':sorted(kept.items())})
            break
    if found:break
out={'bound':BOUND,'literal_forward_minimum_table_size':len(first),'counterexamples':found}
(OUT/(Path(__file__).stem+'.json')).write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out),flush=True)
