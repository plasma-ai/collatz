"""Actual all-cut unequal-tail budgets on a declared native paired catalog."""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
from profile_locations import ROOT, OUTPUT
from random import Random
import json

def need(ok,msg):
    if not ok:raise ValueError(msg)

def word(labels):return [e for s in labels for e in [1]*s+[2,2]]

def rho(w):
    z=a=0
    for e in w:z=3*z+(1<<a);a+=e
    return z

def primitive(w):
    return all(w!=w[:j]*(len(w)//j) for j in range(1,len(w)) if len(w)%j==0)

def examine(labels):
    w=word(labels);K=len(w);A=sum(w);k=K//2;a=A//2
    need(K%2==A%2==sum(labels)%6==0,'paired even-count residual')
    D=(1<<A)-3**K
    if D<=0 or not primitive(w):return None
    y=[rho(w)]
    for e in w:
        z=3*y[-1]+D;need(z%(1<<e)==0,'native division');y.append(z>>e)
        need(y[-1]>0 and y[-1]%2==1,'positive odd native numerator')
    need(y[-1]==y[0],'full source closes');y.pop()
    if min(y)<33*D:return None
    p=[0]
    for e in w+w:p.append(p[-1]+e)
    debt=[a-p[i+k]+p[i] for i in range(K)]
    good=[];bad=[];candidates=[]
    for start in range(K):
        if debt[start]!=0 or debt[(start+1)%K]<=0:continue
        t=1
        while debt[(start+t)%K]>0:
            t+=1;need(t<=k,'positive excursion ends by antipode')
        end=t-1
        ln=[y[(start+k+j)%K]-(1<<debt[(start+j)%K])*y[(start+j)%K] for j in range(t)]
        crossings=[j for j in range(1,t-1) if ln[j]>=D and ln[j+1]<0]
        if not crossings or ln[end]>=0:continue
        L=[F(q,D) for q in ln]
        need(debt[(start+end)%K]==1,'final debt one')
        alpha=[w[(start+j)%K] for j in range(k)]
        beta=[w[(start+k+j)%K] for j in range(k)]
        need(sum(alpha[:t])==sum(beta[:t]),'balanced prefix endpoints')
        tau=alpha[t:];sigma=beta[t:];h=k-t;b=sum(alpha[:t])
        need(len(sigma)==h and sum(tau)==sum(sigma),'same tail counts')
        u=1<<a;v=3**k
        pred=F(3**h*(rho(alpha[:t])-rho(beta[:t]))+(1<<b)*(rho(tau)-rho(sigma)),u+v)
        need(pred==L[0],'full unequal-tail identity')
        C=F(rho(alpha[:end])-rho(beta[:end]),1<<sum(beta[:end]))
        M=-L[end]
        need(M==C-F(3**end,1<<sum(beta[:end]))*L[0],
             'actual prefix and initial carry formula')
        gamma=[w[(start+end+j)%K] for j in range(k)]
        need(alpha[end]==1 and beta[end]==2,'literal final pair')
        retained=2*3**end*rho(tau)
        need(0<=retained<rho(gamma),'genuine proper positive subnumerator')
        B=2*F(y[(start+end)%K],D)*(u-v)/u
        paid=B-F(2*retained,u)
        remainder=F(2*3**(h+end),u)+F(4*(1<<sum(tau))*rho(beta[:end]),u)
        need(paid-M==remainder and remainder>0,'exact paid remainder')
        m=t
        R=(M.numerator*pow(M.denominator,-1,1<<m))%(1<<m) or 1<<m
        rec=dict(start=start,length=t,crossings=crossings,initial_carry=str(L[0]),
                 M=str(M),C=str(C),paid=str(paid),precision=m,residue=R,
                 M_ge_five=M>=5,paid_lt_five=paid<5,residue_beats_paid=R>=paid,
                 alpha=alpha,beta=beta)
        candidates.append(rec)
        (good if R>=paid else bad).append(rec)
    return dict(labels=labels,K=K,A=A,minimum=str(F(min(y),D)),D=str(D),
                G=str(gcd(D,y[0])),candidate_count=len(candidates),
                good_count=len(good),bad_count=len(bad),
                candidates=candidates)

def main():
    catalog=set();rng=Random(8648)
    for n,two in [(30,12),(60,24),(90,36)]:
        base=tuple(1+(i+1)*two//n-i*two//n for i in range(n))
        for i in range(n):
            if base[i]==base[(i+1)%n]:continue
            row=list(base);row[i],row[(i+1)%n]=row[(i+1)%n],row[i]
            catalog.add(tuple(row))
        for _ in range(200):
            row=list(base)
            for __ in range(rng.randrange(2,17)):
                i=rng.randrange(n);row[i],row[(i+1)%n]=row[(i+1)%n],row[i]
            catalog.add(tuple(row))
    for n,two,count in [(55,23,100),(72,30,100),(537,225,20)]:
        base=tuple(1+(i+1)*two//n-i*two//n for i in range(n))
        for _ in range(count):
            row=list(base)
            for __ in range(rng.randrange(2,25)):
                i,j=rng.randrange(n),rng.randrange(n)
                row[i],row[j]=row[j],row[i]
            catalog.add(tuple(row))
    records=[]
    for lab in sorted(catalog):
        rec=examine(list(lab))
        if rec is not None:records.append(rec)
    eligible=[r for r in records if r['candidate_count']]
    failures=[r for r in eligible if not r['good_count']]
    high=[(i,c) for i,r in enumerate(records) for c in r['candidates'] if c['M_ge_five']]
    out=dict(catalog=len(catalog),primitive_positive_min33=len(records),
             sources_with_seeded_excursions=len(eligible),all_cut_failures=len(failures),
             final_M_ge_five=len(high),
             first_failure=failures[0] if failures else None,
             first_high=dict(record_index=high[0][0],**high[0][1]) if high else None,
             records=records)
    (OUTPUT / (Path(__file__).stem + '.json')).write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({k:v for k,v in out.items() if k not in ['records','first_failure','first_high']},indent=2))
    for tag in ['first_failure','first_high']:
        if out[tag]:print(tag,{k:v for k,v in out[tag].items() if k in ['K','A','minimum','candidate_count','good_count','record_index','start','length','M','C','paid','residue']})

if __name__=='__main__':main()
