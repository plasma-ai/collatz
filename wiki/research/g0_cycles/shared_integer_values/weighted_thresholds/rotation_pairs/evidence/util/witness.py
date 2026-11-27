"""Exact minimum-support counterexample, longer-pair repair and controls."""
from fractions import Fraction
from pathlib import Path
import json
from .common import check,core,odd_cycle,paths

def pair_data(es,m=3):
    k=len(es);ps=paths(es);d=2**sum(es)-m**k
    ns=[sum(m**(k-1-j)*2**p[j] for j in range(k)) for p in ps]
    pairs=[]
    for i in range(k):
        for j in range(i+1,k):
            support=[l for l in range(1,k) if ps[i][l]!=ps[j][l]]
            terms=[m**(k-1-l)*(2**ps[i][l]-2**ps[j][l]) for l in support]
            check(sum(terms)==ns[i]-ns[j],'shared-value difference identity')
            pairs.append(dict(i=i,j=j,support=support,delta=ns[i]-ns[j],
                              ratio=Fraction(core(ns[i]-ns[j]),abs(d))))
    return d,ns,pairs

def run():
    asset=json.loads((Path(__file__).resolve().parents[1]/'assets/witness.json').read_text())
    w=asset['word'];d,ns,pairs=pair_data(w)
    check(d==6487 and min(ns)>d and len(set(ns))==len(w),'positive primitive counterexample')
    mu=min(len(p['support']) for p in pairs)
    sparse=[p for p in pairs if len(p['support'])==mu]
    check(mu==3 and len(sparse)==7,'all minimum-support pairs')
    check(min(p['ratio'] for p in sparse)==Fraction(683,499),'minimum-support selector fails')
    repair=next(p for p in pairs if (p['i'],p['j'])==(4,7))
    check(repair['delta']==33696 and len(repair['support'])==7 and repair['ratio']==Fraction(1,499),'longer-pair repair')
    controls=[]
    for m,c,n in asset['controls']:
        ys,es=odd_cycle(m,c,n)
        check(all(m*ys[i]+c==(1 << es[i])*ys[(i+1)%len(ys)] for i in range(len(ys))),'literal control incidence')
        dd,nn,pp=pair_data(es,m)
        check(all(c*x==dd*y for x,y in zip(nn,ys)),'offset numerator identity')
        check(all((c*p['delta'])%abs(dd)==0 for p in pp),'native integer pair divisibility')
        controls.append(dict(m=m,c=c,start=n,word=es,D=dd,mu=min((len(p['support']) for p in pp),default=None)))
    ys,es=odd_cycle(3,5,187)
    check((3*123+5)//2==187 and 123<min(ys) and 123 not in ys,'entry is not recurrence')
    check(Fraction(ys[2]-ys[0],5)==48 and Fraction(ys[0],5).denominator==5,'pair integrality is not vertex integrality')
    near=[]
    for h in (1,2,5,24):
        e=[1,2,2]*(2*h);e[0],e[1]=e[1],e[0]
        dd,nn,pp=pair_data(e)
        check(dd>0 and len(set(nn))==len(e),'primitive near-double word')
        check(min(len(p['support']) for p in pp)==2,'two disagreements with many descents')
        check(sum(x>=2 for x in e)==4*h,'unbounded-descent construction')
        near.append(dict(h=h,descent_letters=4*h))
    return dict(word=w,D=d,minimum=str(Fraction(min(ns),d)),sparse_pairs=[{**p,'ratio':str(p['ratio'])} for p in sparse],
                repair={**repair,'ratio':str(repair['ratio'])},controls=controls,near_double=near)
