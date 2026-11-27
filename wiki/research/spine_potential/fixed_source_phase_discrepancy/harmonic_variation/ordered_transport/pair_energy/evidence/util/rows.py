"""Certify failures of rowwise and initial-phase-prefix absorption.

The full two-copy aggregate absorption remains open. The entire source and
suffix domains are retained; these are exact finite counterexamples only.
"""
from .energy import F,M,kap,root_interval,endpoints,check,ceildiv
import json

def potentials(rows,n,weights):
    order=sorted(rows,key=lambda z:z[1]*3**(n-z[2]))
    terms=[]
    for m,x,o in order:
        wl,wu=weights[m];num=3**(2*o);den=x*x*4**n
        terms.append((wl*num//den,ceildiv(wu*num,den)))
    tl=sum(t[0] for t in terms);tu=sum(t[1] for t in terms)
    pl=pu=0;answer={}
    for (m,x,o),(al,au) in zip(order,terms):
        wl,wu=weights[m];pl+=wl;pu+=wu;tl-=al;tu-=au
        num=3**(2*o);den=x*x*4**n
        answer[m]=(F(pl*num//den+tl,M),F(ceildiv(pu*num,den)+tu,M))
    return answer,order

def prod(a,b): return a[0]*b[0],a[1]*b[1]

def run(n):
    rows=endpoints(range(2,3*2**n,3),n)
    weights={m:root_interval(o,n) for m,x,o in rows}
    v,order=potentials(rows,n,weights)
    baseline={}
    for m,x,o in rows:
        w=tuple(F(z,M) for z in weights[m]);d=prod(w,v[m])
        baseline[m]=(F(9,2)*d[0]-w[1]*kap[1]**n/(2**(n+1)),
                     F(9,2)*d[1]-w[0]*kap[0]**n/(2**(n+1)))
    full=endpoints(range(2,3*2**(n+2),3),n+2)
    wn={m:root_interval(o,n+2) for m,x,o in full};wf={}
    for m,x,o in full:
        parent=2+3*(((m-2)//3)%(2**n))
        lo,hi=weights[parent]
        wf[m]=(int((kap[0]**2*lo).__floor__()),int((kap[1]**2*hi).__ceil__()))
    vn,_=potentials(full,n+2,wn);vf,_=potentials(full,n+2,wf)
    gamma={m:[F(0),F(0)] for m,x,o in rows}
    for m,x,o in full:
        parent=2+3*(((m-2)//3)%(2**n))
        a=prod(tuple(F(z,M) for z in wn[m]),vn[m])
        b=prod(tuple(F(z,M) for z in wf[m]),vf[m])
        gamma[parent][0]+=F(9,2)*(a[0]-b[1])
        gamma[parent][1]+=F(9,2)*(a[1]-b[0])
    debt={}
    for m,x,o in rows:
        lo,hi=gamma[m];bl,bu=baseline[m]
        check(bl>=0,('positive baseline row',n,m))
        debt[m]=(lo-(1-kap[0]**4)*bu,hi-(1-kap[1]**4)*bl)
    return rows,order,debt


def main():
    rows,order,debt=run(4)
    check(debt[41][0]>F(6,1000),'one-prefix source 41 has positive debt')
    print(json.dumps(dict(n=4,source=41,debt=[str(x) for x in debt[41]],
                          certified_debt_gt='3/500')))
    rows,order,debt=run(14)
    cut=next(F(x*2**14,3**o) for m,x,o in rows if m==47)
    selected=[m for m,x,o in order if F(x*2**14,3**o)<=cut]
    lo=sum(debt[m][0] for m in selected);hi=sum(debt[m][1] for m in selected)
    check(cut == F(2867200,59049) and selected == [2,5,11,14,41,8,17,23,29,38,47], 'literal phase cut and sources')
    check(lo>F(44,10000),'initial ordered source prefix has positive debt')
    loall=sum(x[0] for x in debt.values());hiall=sum(x[1] for x in debt.values())
    check(hiall<0,'the full complete-source aggregate still absorbs')
    print(json.dumps(dict(n=14,cut=str(cut),sources=selected,
                          prefix_debt=[str(lo),str(hi)],certified_debt_gt='11/2500',
                          aggregate_debt=[str(loall),str(hiall)])))
    band=[m for m,x,o in order if 32<=F(x*2**14,3**o)<64]
    blo=sum(debt[m][0] for m in band);bhi=sum(debt[m][1] for m in band)
    check(blo>F(75,10000),'one dyadic center band has positive debt')
    print(json.dumps(dict(n=14,band=[32,64],sources=band,
                          band_debt=[str(blo),str(bhi)],certified_debt_gt='3/400')))
