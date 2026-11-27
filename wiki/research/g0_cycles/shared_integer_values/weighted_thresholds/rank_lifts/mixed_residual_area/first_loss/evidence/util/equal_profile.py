"""Exact first test of the literal-unit equal-profile Perron repair."""

from fractions import Fraction as F
from itertools import product
import json
from .terminal import L,R,OUT
from .dependence import branch


def phi_interval(word,values,steps=100):
    K,E=len(word),sum(word)
    lo,hi=F(1),F(1<<max(word))
    for _ in range(steps):
        mid=(lo+hi)/2
        if mid**K < 1<<E:
            lo=mid
        else:
            hi=mid
    left=right=F(0); S=0
    for i,(e,v) in enumerate(zip(word,values)):
        aa,bb=(1<<S)/hi**i,(1<<S)/lo**i
        if v<0:
            aa,bb=bb,aa
        left+=v*aa; right+=v*bb; S+=e
    return left,right


def main():
    sources=equal=negative=positive=zero=0; witnesses=[]; cases=[]
    for K in range(2,9):
        for tup in product(range(1,5),repeat=K):
            word=list(tup)
            if word != min(word[j:]+word[:j] for j in range(K)):
                continue
            num,q=R.reduced(*R.cycle(word))
            if min(num)<=q or len(set(num))!=K:
                continue
            sources+=1
            order=sorted(range(K),key=num.__getitem__)
            for d in (1<<j for j in range(65)):
                h2=R.direct_lift(num,q,order,4*d)
                h3=R.direct_lift(num,q,order,6*d)
                if h2!=h3:
                    continue
                equal+=1
                h6=R.direct_lift(num,q,order,12*d)
                L.need(h2==h6,'equal-pair CRT')
                delta=[F(x,q)-h for x,h in zip(num,h2)]
                low,high=phi_interval(word,delta)
                cases.append(dict(word=word,q=q,d=d,num=num,h=h2,
                                  floor_failure=R.certificate(num,q,12*d),
                                  deficit_interval=[low,high]))
                if low>0:
                    positive+=1
                    witness=dict(word=word,q=q,d=d,y=[F(x,q) for x in num],h=h2,
                                 deficit_interval=[low,high],floor_failure=R.certificate(num,q,12*d))
                    witnesses.append(witness)
                elif high<0:
                    negative+=1
                elif not any(delta):
                    zero+=1
                else:
                    raise ValueError('interval unresolved')
    summary=dict(sources=sources,equal_profiles=equal,negative=negative,positive=positive,zero=zero,witnesses=witnesses,cases=cases)
    (OUT/'equal_profile.json').write_text(json.dumps(summary,default=str,indent=2)+'\n')
    print({k:v for k,v in summary.items() if k not in ('witnesses','cases')},flush=True)
    if cases:
        rec=cases[0]
        print('first equal case',{k:v for k,v in rec.items() if k!='deficit_interval'},flush=True)
        q,d,num=rec['q'],rec['d'],rec['num']
        factor=pow(q,-1,12*d)
        while min(num)*factor < max(rec['h']) or factor<=1:
            factor+=12*d
        c=q*factor; y=[factor*x for x in num]
        control=L.source('congruent_large_minimum',rec['word'],3,c)
        control['lower']=3
        L.need(control['y']==y and min(y)>c,'integer clearing above its positive forcing')
        order=control['order']
        L.need(all(R.direct_lift(y,1,order,M)==rec['h'] for M in (4*d,6*d,12*d)), 'same common profile after clearing')
        L.need(R.certificate(y,1,12*d) is None,'cleared control passes all rank floors')
        prior,current=branch(control,d//2),branch(control,d)
        L.need(prior['kind']=='independent' and current['kind']=='central','strict loss at adjacent dyadic scales')
        control_record=dict(word=rec['word'],d=d,c=c,y=y,common_gcd=factor,h=rec['h'],previous=prior,current=current)
        L.need(rec['word']==[1,2,2,2,2] and d==16777216 and c==27179089921,
               'displayed large-control word, scale and forcing')
        L.need(y==[43547166379,78910294529,65977493377,56277892513,49003191865],
               'displayed large-control literal vertices')
        L.need(factor==101037509 and rec['h']==[60622507,191597057,143697793,107773345,80830009],
               'displayed common content and minimal profile')
        print('large-minimum control',control_record,flush=True)
        (OUT/'large_minimum_control.json').write_text(json.dumps(control_record,default=str,indent=2)+'\n')
    if witnesses:
        rec=witnesses[0]
        print({k:v for k,v in rec.items() if k!='deficit_interval'},flush=True)
        print('deficit interval approx',list(map(float,rec['deficit_interval'])),flush=True)

    return summary
