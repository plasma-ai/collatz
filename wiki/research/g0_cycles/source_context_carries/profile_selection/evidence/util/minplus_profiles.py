"""Exact full-native minimum comparison over all normalized same-count profiles.

Positive inverse and legality imply max(H)<=A-K after min(H)=0.
For each H_0>0 keep the least weighted charge per (last height, zero seen,
full native residue). This covers every same-count positive integer target
after aligning its minimum to the source minimum; no peak is assumed.
"""
from itertools import product
from pathlib import Path
from triple_spans import source, charge, require
import json

from locations import ASSETS, OUTPUT

HERE = OUTPUT


def decode(word,x,c,g,hs,cost,mod):
    require(cost%mod==0,'full admission')
    u=[cost//mod]
    for e,h in zip(word,hs):
        n=g*u[-1]+c*((1<<h)-1)
        require(n%(1<<e)==0,'integral carry')
        u.append(n>>e)
    require(u.pop()==u[0],'carry closure')
    require(all((xx+uu)%(1<<h)==0 for xx,uu,h in zip(x,u,hs)),'dyadic admission')
    y=[(xx+uu)>>h for xx,uu,h in zip(x,u,hs)]
    f=[e+hs[(i+1)%len(hs)]-hs[i] for i,e in enumerate(word)]
    require(min(f)>=1 and all(v>0 and v%2 for v in y),'literal positive odd states')
    require(charge(f,y,g)==[c]*len(word),'literal target rows')
    return {'heights':hs,'carry':u,'target_word':f,'target_states':y,
            'target_phase_zero':y[0],'target_minimum':min(y)}


def solve(ww,g=3,cap=None,brute=False):
    word,x,c,d=source(ww,g); k=len(word); mod=d//c
    bound=sum(word)-k
    cap=bound if cap is None else min(cap,bound)
    require(mod<=2000000,'explicit finite modulus cap')
    weights=[]; a=0
    for i,e in enumerate(word):
        weights.append(g**(k-1-i)*2**a); a+=e
    result=[]; best=None; visited=0
    for root in range(1,cap+1):
        value=weights[0]*((1<<root)-1)
        state={(root,False,value%mod):value}
        history=[]
        for i in range(1,k):
            new={}; previous={}
            for key,value in state.items():
                p,zero,residue=key
                for h in range(max(0,p-word[i-1]+1),cap+1):
                    added=weights[i]*((1<<h)-1)
                    target=(h,zero or h==0,(residue+added)%mod)
                    cost=value+added
                    if target not in new or cost<new[target]:
                        new[target]=cost; previous[target]=key
            state=new; history.append(previous); visited+=len(state)
        finals=[(value,key) for key,value in state.items()
                if key[1] and key[2]==0 and word[-1]+root-key[0]>=1]
        optimum=min(finals,default=None)
        if brute:
            bb=[]
            for tail in product(range(cap+1),repeat=k-1):
                hs=(root,*tail)
                if min(hs)!=0 or any(e+hs[(i+1)%k]-hs[i]<1 for i,e in enumerate(word)):
                    continue
                cost=sum(w*((1<<h)-1) for w,h in zip(weights,hs))
                if cost%mod==0: bb.append(cost)
            require((None if optimum is None else optimum[0])==min(bb,default=None),'independent exhaustive minimum')
        if optimum is None:
            result.append({'root_height':root,'minimum_cost':None})
            continue
        cost,key=optimum; hs=[0]*k
        for i in range(k-1,0,-1):
            hs[i]=key[0]; key=history[i-1][key]
        hs[0]=root
        require(min(hs)==0 and max(hs)<=cap,'normalized height')
        target=decode(word,x,c,g,hs,cost,mod)
        require(cost==sum(w*((1<<h)-1) for w,h in zip(weights,hs)),'minplus backtrace')
        threshold=((1<<root)-1)*x[0]*mod
        require((cost<threshold)==(target['target_phase_zero']<x[0]),'strict comparison')
        entry={'root_height':root,'minimum_cost':cost,'strict_threshold':threshold,**target}
        result.append(entry)
        if best is None or target['target_phase_zero']<best['target_phase_zero']: best=entry
    return {'word':word,'source':x,'forcing':c,'modulus':mod,'complete_height_bound':bound,
            'tested_height_cap':cap,'complete_for_same_counts':cap==bound,'states_retained':visited,
            'root_results':result,'best':best,
            'strict':best is not None and best['target_phase_zero']<x[0]}


def main():
    fixtures=[('terminal17',[1]*8+[2,2]+[1]*5+[3,7],3,False),
              ('five17',[1,3,3],5,True),('five13',[1,1,5],5,True),
              ('small122',[1,2,2],3,True),('small113',[1,1,3],3,True),
              ('small11222',[1,1,2,2,2],3,True)]
    out=[]
    for name,word,g,brute in fixtures:
        row={'name':name,**solve(word,g,brute=brute)}; out.append(row)
        print(json.dumps({'name':name,'forcing':row['forcing'],'modulus':row['modulus'],
              'source_minimum':min(row['source']),'strict':row['strict'],
              'best_phase_zero':None if row['best'] is None else row['best']['target_phase_zero'],
              'states_retained':row['states_retained'],
              'root_minima':[r.get('target_phase_zero') for r in row['root_results']]}),flush=True)
    (HERE/'minplus_profiles.json').write_text(json.dumps(out,indent=2)+'\n')


if __name__=='__main__':main()
