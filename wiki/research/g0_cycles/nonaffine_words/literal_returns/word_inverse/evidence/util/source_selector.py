"""Select a finite block rule from the whole source, without a target word.

The source-only enumeration fixes every retained unit cycle pointwise, then
tests every assignment on the source windows. It is finite at each width.
"""
from collections import Counter
from pathlib import Path
import json
import sys
from first_tests import bits, KNOWN, SOURCES, require, rank, primitive, canon, json_ready

u=bits((1,)*12+(2,3,7))
n=len(u)
b=2428309
all_rows=[]
full_controls='--all-controls' in sys.argv
controls=KNOWN+[bits(w) for name,w,m,d in SOURCES if name!='prime186793_native'] if full_controls else KNOWN
for r in range(1,13):
    fixed={}
    for w in controls:
        for i in range(len(w)):
            key=tuple(w[(i+j)%len(w)] for j in range(r))
            require(key not in fixed or fixed[key]==w[i], 'identity constraints consistent')
            fixed[key]=w[i]
    groups={}
    for i in range(n):
        key=tuple(u[(i+j)%n] for j in range(r))
        groups[key]=groups.get(key,0)|(1<<i)
    base=0
    free=[]
    for key,mask in groups.items():
        if key in fixed:
            if fixed[key]:
                base|=mask
        else:
            free.append((key,mask))
    outcomes=Counter()
    accepted=[]
    current=base
    previous=0
    for j in range(1<<len(free)):
        gray=j^(j>>1)
        if j:
            diff=gray^previous
            current^=free[(diff&-diff).bit_length()-1][1]
        previous=gray
        k=current.bit_count()
        D=2**n-3**k
        if D<=0 or not k:
            outcomes['nonpositive']+=1
            continue
        c=0
        rest=current
        while rest:
            low=rest&-rest
            c=3*c+low
            rest-=low
        if (b*c)%D:
            outcomes['nonintegral_native']+=1
            continue
        v=tuple((current>>i)&1 for i in range(n))
        pv=primitive(v)
        if sum(pv)>=15:
            outcomes['no_primitive_period_drop']+=1
            continue
        rk,Y=rank(v,3,b)
        if len(Y)<=1 or any(y==b for y in Y):
            outcomes['unit_trivial_or_constant']+=1
            continue
        require(all(y.denominator==1 and y>0 for y in Y),'literal native target')
        outcomes['accepted']+=1
        table={''.join(map(str,key)):val for key,val in fixed.items()}
        for q,(key,mask) in enumerate(free):
            table[''.join(map(str,key))]=(gray>>q)&1
        accepted.append(dict(word=v,rank=rk,native=Y,unit=tuple(y/b for y in Y),table=table))
    row=dict(width=r,free_windows=len(free),assignments=1<<len(free),outcomes=dict(outcomes),accepted=accepted)
    all_rows.append(row)
    print(r,len(free),dict(outcomes),flush=True)
    if accepted:
        break
require(all_rows[-1]['accepted'],'the stated finite source-window search must find an admitted assignment')
suffix='_all_controls' if full_controls else ''
(Path(__file__).resolve().parents[1]/'output'/('source_selector'+suffix+'.json')).write_text(json.dumps(json_ready(all_rows),indent=2)+'\n')
