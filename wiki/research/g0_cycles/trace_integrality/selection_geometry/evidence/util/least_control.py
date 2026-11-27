"""Exact least nonfixed 3x+14303 cycle through period 17.

The same-count minimum is supplied by the complete, freshly rerunnable
strata.py census. The other cells are eliminated here by an exact
prime congruence, product bounds and bounded-length small-state trajectories.
No published ordinary-cycle lower bound is used.
"""
import json
from pathlib import Path
from census import need, factor, period, numerators

HERE=Path(__file__).resolve().parents[1] / "output"


def step(x,b):
    y=3*x+b
    a=(y&-y).bit_length()-1
    need(a>0,'odd-source even numerator')
    return y>>a,a


ordinary=[]
for k in range(1,18):
    a=(3**k).bit_length()
    need((3*200+1)**k < (1<<a)*200**k,'ordinary minimum less than 200')
for x in range(1,200,2):
    z=x;t=0
    while z!=1 and t<10000:
        z,_=step(z,1);t+=1
    need(z==1,'every ordinary minimum below 200 reaches one')
    ordinary.append(dict(start=x,odd_steps=t))

b=14303
need(factor(b)==[(b,1,b)],'prime forcing')
cells=[(k,a) for k in range(1,18) for a in range((3**k).bit_length(),2*k)
       if (pow(2,a,b)-pow(3,k,b))%b==0]
need(cells==[(17,27)],'unique high-minimum possible cell')
small=[]
for x in range(1,b+1,2):
    z=x;ys=[];es=[]
    for t in range(1,18):
        ys.append(z);z,a=step(z,b);es.append(a)
        if z==x:
            small.append(dict(start=x,period=t,values=ys,source=es));break
need(small==[dict(start=b,period=1,values=[b],source=[2])],
     'only low-minimum cycle through period 17 is the fixed state')
data=json.loads((HERE/'strata.json').read_text())
need(data['word_count']==5311735 and sum(data['hist'].values())==5311735,
     'complete same-count input domain')
row=next(r for r in data['minimal'] if r['forcing']==b)
e=tuple(row['best']['source']);xs=row['values']
D=2**27-3**17
need(period(e)==17 and sum(e)==27 and len(e)==17,'primitive least word')
need(xs==[b*c//D for c in numerators(e)] and all(b*c%D==0 for c in numerators(e)),
     'least word exact values')
need(all(3*x+b==(1<<a)*y for x,a,y in zip(xs,e,xs[1:]+xs[:1])),
     'least word literal rows')
need(min(xs)==1152985 and max(xs)==3618751,'least rank witness extrema')
out=dict(forcing=b,ordinary_minimum_bound=200,ordinary_starts=ordinary,
         high_minimum_cells=cells,low_minimum_starts=(b+1)//2,
         low_minimum_periodic=small,source=e,values=xs,rank=[17,max(xs)],
         q=sum(2*x<max(xs) for x in xs),
         minimum_dependency='strata.py complete (17,27) enumeration')
(HERE/'least_control.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k!='ordinary_starts'}),flush=True)
