"""Meaningful exact cross-checks of the new carry and firing interfaces.

Runs under optimized Python; no assertions are used. This is author checking.
The larger exploratory searches remain separate declared finite experiments.
"""
from pathlib import Path
from fractions import Fraction
from itertools import product
import json
from stable_carries import source,profile,require
from stable_span import inverse_start
from lifted_targets import FIXTURES,realize
from unit_paths import complete_path
from checkpoint_paths import checkpoint

from locations import ASSETS, OUTPUT as HERE
def direct_masks():
    words=0
    masks=0
    for k in range(2,8):
        for word in product((1,2),repeat=k):
            if 2**sum(word)<=3**k:
                continue
            words+=1
            _,xs=source(word)
            bound=1+2*xs[0]
            direct=set()
            for hs in product(*(range(e+1) for e in word)):
                masks+=1
                if max(hs)==0 or any(e+hs[(i+1)%k]-hs[i]<1 for i,e in enumerate(word)):
                    continue
                cs=[2**h-1 for h in hs]
                u0=inverse_start(word,cs)
                if u0.denominator!=1:
                    continue
                require(0<u0<=bound,'independent Green bound')
                direct.add((int(u0),hs))
            transfer=set()
            for u in range(1,bound.numerator//bound.denominator+1):
                item=profile(word,u)
                if item and not item['bad_digit'] and item['legal']:
                    transfer.add((u,tuple(item['height'])))
                    require(inverse_start(word,item['charges'])==u,'full determinant paid')
            require(direct==transfer,'direct height census equals ceiling transfer')
    return {'binary_words':words,'height_masks':masks,'period_range':[2,7]}


def stabilize(word,q,g=3):
    chips=[q]*len(word)
    fired=[0]*len(word)
    while True:
        changed=False
        for i,e in enumerate(word):
            n=chips[i]//2**e
            if n:
                chips[i]-=2**e*n
                chips[(i+1)%len(word)]+=g*n
                fired[i]+=n
                changed=True
        if not changed:
            return chips,fired


def controls():
    rows=[('base',[2],3,1,[1]),
          ('minus5',[1,2],3,-1,[5,7]),
          ('minus17',[1,1,1,2,1,1,4],3,-1,[17,25,37,55,41,61,91]),
          ('five13',[1,1,5],5,1,[13,33,83]),
          ('five17',[1,3,3],5,1,[17,43,27]),
          ('negative1',[1],3,1,[-1]),
          ('negative5',[1,2],3,1,[-5,-7]),
          ('negative17',[1,1,1,2,1,1,4],3,1,[-17,-25,-37,-55,-41,-61,-91])]
    terminal=0
    for name,w,g,offset,states in rows:
        d,xs=source(w,g,offset)
        require(xs==[Fraction(x) for x in states],name+' literal source')
        for i,e in enumerate(w):
            n=g*states[i]+offset
            require(n==2**e*states[(i+1)%len(w)],name+' row')
            require((abs(n)&-abs(n)).bit_length()-1==e,name+' exact valuation')
        if offset==1 and min(xs)>0 and d>0:
            for q in range(1,33):
                chips,fired=stabilize(w,q,g)
                u=[q*x-fired[(i-1)%len(w)] for i,x in enumerate(xs)]
                require(all(v>=x for v,x in zip(u,xs)),name+' least action bound')
                require(all(0<=v<2**e for v,e in zip(chips,w)),name+' stability')
                terminal+=1
    return {'native_cycles':len(rows),'terminal_stabilizations':terminal}


def literal_unit_path(word,q,mode):
    """Small independent enumeration of every unit step, with no bulk filter."""
    _,xs=source(word)
    chips=[q]*len(word)
    fired=[0]*len(word)
    while True:
        moved=False
        parallel=[c//2**e for c,e in zip(chips,word)] if mode=='parallel_sequentialized' else None
        order=range(len(word)-1,-1,-1) if mode=='reverse' else range(len(word))
        for i in order:
            n=parallel[i] if parallel is not None else chips[i]//2**word[i]
            for _ in range(n):
                moved=True
                require(chips[i]>=2**word[i],'literal firing legality')
                chips[i]-=2**word[i]
                chips[(i+1)%len(word)]+=3
                fired[i]+=1
                hit=checkpoint(word,xs,q,chips,fired)
                if hit:
                    return hit
        if not moved:
            return None


def unit_orders():
    cross_checks=0
    modes=('forward','reverse','parallel_sequentialized')
    for word in ([1,2,2],[1,1,2,2,2]):
        for q in range(1,17):
            for mode in modes:
                fast=complete_path(word,q,mode)['hit']
                slow=literal_unit_path(word,q,mode)
                require((fast is None)==(slow is None),'exact intermediate-state coverage')
                if fast:
                    require(fast['firing_L']==slow['firing_L'],'same first unit checkpoint')
                cross_checks+=1
    results=[]
    for args in FIXTURES:
        if args[3]!=3:
            continue
        paid=realize(*args)
        for mode in modes:
            row=complete_path(paid['word'],paid['load'],mode)
            require((row['hit'] is not None)==(paid['name']=='small122'),'paid-load order outcome')
            results.append({'name':paid['name'],'load':paid['load'],'mode':mode,
                            'exact_Mersenne_states':row['exact_Mersenne_states'],
                            'useful_checkpoint':row['hit'] is not None})
    return {'literal_small_path_cross_checks':cross_checks,'paid_load_paths':results}


def main():
    domains=direct_masks()
    checks=controls()
    burns=[]
    for args in FIXTURES:
        result=realize(*args)
        burns.append({k:v for k,v in result.items() if k not in ('schedule','word','target_word','original_profile','lifted_profile')})
    result={'direct_profile_cross_check':domains,'controls':checks,'five_complete_burns':burns,
            'every_unit_state_orders':unit_orders()}
    (HERE/'carry_checks.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__=='__main__':
    main()
