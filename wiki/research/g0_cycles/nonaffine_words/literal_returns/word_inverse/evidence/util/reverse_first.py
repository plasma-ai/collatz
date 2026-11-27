"""First test: inverse cylinders repair the K-state weighted return cap."""
from fractions import Fraction as Q
from collections import Counter
from itertools import combinations
from pathlib import Path
from math import gcd
import json
from first_tests import literal, require, json_ready
from weighted_returns import edge, vp, inverse_check, bounded_return

OUT=Path(__file__).resolve().parents[1] / 'output'
OUT.mkdir(exist_ok=True)
w=(1,)*12+(2,3,7)
X=literal(w)
p,b=186793,2428309
N=[int(b*x) for x in X]
M=max(N)
z=json.loads((OUT/'verified.json').read_text())['missing_from_weighted_family'][0]
require(len(z)==15,'same-period smaller-maximum target')
pairs=[(i,j,N[i]-N[j],vp(N[i]-N[j],3)) for i,j in combinations(range(15),2)]

def matches(n,r):
    q=3**r
    out=[]
    for i,j,delta,v in pairs:
        num=p*n-q*N[j]
        den=q*delta
        if not (0<num<den if den>0 else den<num<0):
            continue
        if num%(delta//3**v):
            continue
        g=gcd(num,den)
        c,d=abs(num)//g,abs(den)//g
        h=vp(d,3)
        require(d==3**h and 0<c<d,'literal multiplier-power weight')
        out.append((i,j,h,c))
    return out

seen={(n,0) for n in z}
frontier=seen.copy()
levels=[]
success=[]
for depth in range(0,8):
    for n,r in sorted(frontier):
        for i,j,h,c in matches(n,r):
            seed=Q(n,13*3**r)
            require(seed==(c*X[i]+(3**h-c)*X[j])/3**h,'exact pair reconstruction')
            values=[]
            exps=[]
            loc={}
            x=seed
            while x not in loc:
                require(0<x<=max(X) and len(values)<15+depth,'entire relaxed return bound')
                loc[x]=len(values)
                values.append(x)
                x,e=edge(x)
                exps.append(e)
            t=loc[x]
            result=dict(transient=tuple(values[:t]),transient_word=tuple(exps[:t]),
                        target=tuple(values[t:]),target_word=tuple(exps[t:]))
            require(t==depth and len(result['target'])==15,'actual first transient and primitive target period')
            require(max(result['target'])<max(X),'same-K maximum descent')
            inverse_check(seed,X,w,i,j,c,3**h,result)
            success.append(dict(depth=depth,pair=(i,j),h=h,weight=c,seed=seed,**result))
    levels.append(dict(depth=depth,states=len(frontier),matches=len(success)))
    print(levels[-1],flush=True)
    if success:
        break
    new=set()
    for n,r in frontier:
        q=3**r
        e=1
        while True:
            num=2**e*n-13*q
            if num*p>M*3*q:
                break
            if num>0:
                rr=r+1
                while rr and num%3==0:
                    num//=3
                    rr-=1
                key=(num,rr)
                if key not in seen:
                    new.add(key)
            e+=1
    seen.update(new)
    frontier=new
    require(len(seen)<1500000,'first-test tree size bound')

out=dict(source_word=w,known_target_numerators=z,levels=levels,success=success)
(OUT/'reverse_first.json').write_text(json.dumps(json_ready(out),indent=2)+'\n')
print('success count',len(success),flush=True)

if success:
    middle_word=success[0]['target_word']
    middle=literal(middle_word,3,13)
    counts=Counter()
    outputs={}
    for i,j in combinations(range(len(middle)),2):
        for c in (1,2):
            seed=(c*middle[i]+(3-c)*middle[j])/3
            reason,result=bounded_return(seed,middle_word,middle,3,13)
            counts[reason]+=1
            if result:
                inverse_check(seed,middle,middle_word,i,j,c,3,result,3,13)
                cyc=tuple(result['target'])
                key=min(cyc[k:]+cyc[:k] for k in range(len(cyc)))
                outputs.setdefault(key,dict(pair=(i,j),weight=c,seed=seed,**result))
    second=dict(source_word=middle_word,counts=dict(counts),outputs=list(outputs.values()))
    (OUT/'second_stage.json').write_text(json.dumps(json_ready(second),indent=2)+'\n')
    print('second-stage',dict(counts),'cycles',len(outputs),flush=True)
