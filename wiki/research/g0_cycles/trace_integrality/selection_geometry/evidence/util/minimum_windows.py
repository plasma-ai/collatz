"""First test of least-rank repair and composition with proper windows.

The period obstruction uses multiplicative order, the all-phase product,
and direct checks of small minima. Same-period minima use the complete
word enumeration in strata.py, whose input is freshly reproducible.
"""
import json
from pathlib import Path
from census import need,period,carry,numerators,bounds,values

HERE=Path(__file__).resolve().parents[1] / "output"


def step(x,b):
    y=3*x+b
    need(y>0,'positive numerator')
    a=(y&-y).bit_length()-1
    need(a>0,'even numerator')
    return y>>a,a


ordinary=[]
for t in range(1,18):
    A=(3**t).bit_length()
    need((3*200+1)**t < (1<<A)*200**t, 'ordinary minimum below 200')
for x in range(1,200,2):
    z=x;n=0
    while z!=1 and n<10000:
        z,_=step(z,1);n+=1
    need(z==1,'small ordinary start reaches one')
    ordinary.append(dict(start=x,odd_steps=n))

b=71
need(pow(2,35,71)==1 and pow(2,5,71)!=1 and pow(2,7,71)!=1,'order is 35')
need(pow(2,16,71)==3,'discrete log of three')
cells=[]
for K in range(1,18):
    for A in range((3**K).bit_length(),2*K):
        if (A-16*K)%35==0:cells.append([K,A])
need(cells==[[17,27]],'only high-minimum cell through period 17')
small=[]
for x in range(1,72,2):
    z=x
    for t in range(1,18):
        z,_=step(z,b)
        if z==x:
            small.append(dict(start=x,period=t));break
need(small==[dict(start=29,period=5),dict(start=31,period=5),
             dict(start=41,period=5),dict(start=71,period=1)],
     'exact counterexamples to low-minimum fixedness')

globaldata=json.loads((HERE/'strata.json').read_text())
need(globaldata['word_count']==5311735,'complete cell coverage count')
row=next(r for r in globaldata['minimal'] if r['forcing']==71)
e=tuple(row['best']['source']);xs=row['values']
need(period(e)==17 and max(xs)==34759 and min(xs)==3985,'same-count minimum witness')
need(all(3*x+71==(1<<a)*y for x,a,y in zip(xs,e,xs[1:]+xs[:1])),'witness literal rows')
need(all(x%71 for x in xs),'primitive forcing witness')
windows=[]
for src in globaldata['minimal']:
    b=src['forcing'];e=tuple(src['best']['source']);xs=src['values']
    win=0;nonfixed=0;candidates=0;best=None
    for j in range(17):
        rot=e[j:]+e[:j]
        for t in range(2,17):
            P=rot[:t-1];S=sum(P);r=carry(P+(1,))
            lo,hi=bounds(P+(1,),3,b)
            for k in range(lo,hi+1):
                candidates+=1
                d=(1<<(S+k))-3**t
                if b*r%d:continue
                ys=values(P,k,3,b)
                need(all(y.denominator==1 and y>0 for y in ys),'literal window')
                win+=1
                if period(P+(k,))==1:continue
                nonfixed+=1
                rank=(period(P+(k,)),max(ys))
                if best is None or rank<(best['rank'][0],best['rank'][1]):
                    need(rank[1].denominator==1,'integer maximum')
                    best=dict(rank=[rank[0],int(rank[1])],window=[j,t,k],
                              target=P+(k,),values=[int(y) for y in ys])
    row=dict(forcing=b,source=e,source_rank=[17,max(xs)],q=src['best']['q'],
             candidates=candidates,returns=win,nonfixed=nonfixed,best=best)
    windows.append(row)
    print(json.dumps(row),flush=True)
out=dict(ordinary_minimum_bound=200,ordinary_starts=ordinary,
         order_2_mod71=35,discrete_log_3=16,high_minimum_cells=cells,
         low_minimum_periodic_starts=small,windows=windows)
(HERE/'minimum_windows.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k!='ordinary_starts'}),flush=True)
