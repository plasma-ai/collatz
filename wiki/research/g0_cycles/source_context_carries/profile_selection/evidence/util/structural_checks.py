"""Independent block factorization and exact structural checks."""
from fractions import Fraction
from itertools import product
from math import gcd
from pathlib import Path
import json
from triple_spans import source,rotations,charge,all_shift_menu,fixtures,require
from binary_profiles import solve
from integer_closure import close

from locations import ASSETS, OUTPUT

HERE = OUTPUT


def row_space(vectors):
    rows=[[Fraction(v) for v in row] for row in vectors]
    rank=0
    for j in range(len(rows[0])):
        p=next((p for p in range(rank,len(rows)) if rows[p][j]),None)
        if p is None:
            continue
        rows[rank],rows[p]=rows[p],rows[rank]
        v=rows[rank][j]
        rows[rank]=[x/v for x in rows[rank]]
        for i in range(len(rows)):
            if i!=rank and rows[i][j]:
                v=rows[i][j]
                rows[i]=[x-v*y for x,y in zip(rows[i],rows[rank])]
        rank+=1
        if rank==len(rows):
            break
    return tuple(tuple(row) for row in rows[:rank])


def selected(base,choice,mode):
    if choice is None:
        return base
    shifts=(0,*choice)
    lo=min(shifts)
    vals=[[v<<(s-lo) for v in row] for row,s in zip(base,shifts)]
    if mode=='ordered':
        return list(map(list,zip(*(sorted(row) for row in zip(*vals)))))
    return [vals[0],[min(a,b) for a,b in zip(vals[0],vals[1])],
            [min(a,b) for a,b in zip(vals[0],vals[2])]]


def menu_test():
    checks=0
    for name,word,g,sign in fixtures():
        word,xs,c,d=source(word,g,sign)
        pp=rotations(word,xs,c,g)
        k=len(word)
        triples={(0,1,2),(0,k//3,2*k//3),(0, min(12,k-2),min(24,k-1))}
        for triple in triples:
            if len(set(triple))<3:
                continue
            base=[pp[i] for i in triple]
            for mode in ('ordered','hinges'):
                menu_spaces={row_space(selected(base,choice,mode)) for choice in all_shift_menu(base)}
                for s,t in product(range(-4,5),repeat=2):
                    space=row_space(selected(base,(s,t),mode))
                    # Hinges of rank <3 may be proper subspaces of the
                    # original span represented by the menu's no-cross case.
                    require(any(len(row_space([*space,*candidate]))==len(candidate)
                                for candidate in menu_spaces),'crossing menu coverage')
                    checks+=1
    return checks


def block_counts(word,g):
    word,xs,c,d=source(word,g)
    mod=d//c
    k=len(word)
    a=0
    weights=[]
    for i,e in enumerate(word):
        weights.append(pow(g,k-1-i,mod)*pow(2,a,mod)%mod)
        a+=e
    require(word[-1]>=2,'minimum starts a one-run block')
    blocks=[]
    start=0
    for i,e in enumerate(word):
        if e>=2:
            blocks.append(weights[start:i+1])
            start=i+1
    require(start==k,'all blocks retained')
    first=sum(blocks[0])%mod
    counts={False:[0]*mod,True:[0]*mod}
    counts[False][first]=1
    for block in blocks[1:]:
        new={False:[0]*mod,True:[0]*mod}
        tail=sum(block)%mod
        for cut in range(len(block)+1):
            for already,values in counts.items():
                target=new[already or cut>0]
                moved=values[-tail:]+values[:-tail] if tail else values
                for residue,value in enumerate(moved):
                    target[residue]+=value
            if cut<len(block):
                tail=(tail-block[cut])%mod
        counts=new
    return mod,counts


def main():
    report={'shift_menu_checks':menu_test(),'block_tests':[],'raw_green_tests':[]}
    for name,word,g,sign in fixtures():
        row=solve(word,g,include_bits=True)
        mod,counts=block_counts(word,g)
        bits=0
        for (last,proper),mask in row['_final_sets'].items():
            if proper:
                bits|=mask
        generated=sum(1<<i for i,n in enumerate(counts[True]) if n)
        require(bits==generated,'row automaton and block coefficient support agree')
        require(bool(counts[True][0])==(row['outcome']=='strict'),'zero coefficient and target existence')
        report['block_tests'].append({'name':name,'modulus':mod,
            'proper_masks':sum(counts[True]),'proper_zero_masks':counts[True][0],
            'proper_residues':bits.bit_count()})
        if g==3 and max(word)<=2:
            ew,xs,c,_=source(word,g)
            upper=[(x-c)//2 for x in xs]
            require(all(2*v==x-c for x,v in zip(xs,upper)),'half-source integer')
            u,cs,_,_=close(ew,g,c,[v%c for v in upper],[1]+[0]*(len(ew)-1))
            require(all(v<=b for v,b in zip(u,upper)),'raw green half-source bound')
            require(u==upper and cs==[2-e for e in ew],'native illegal complement first test')
            report['raw_green_tests'].append({'name':name,'carry_at_minimum':u[0],
                'at_half_source':True,'charges':cs})
    # Exact arithmetic base for the conditional large-K undersaturation claim.
    require(3**1024>720*1024**14*2**1024,'undersaturation base')
    require(Fraction(1024,1010)<Fraction(3,2),'monotone tail bound')
    # Native controls are retained as cycles, not falsely excluded.
    controls=[(3,-1,[1,2],[5,7]),(3,-1,[1,1,1,2,1,1,4],[17,25,37,55,41,61,91]),
              (5,1,[1,1,5],[13,33,83]),(5,1,[1,3,3],[17,43,27])]
    for g,c,word,xs in controls:
        require(charge(word,xs,g)==[c]*len(word),'signed/multiplier control')
    report['native_controls']=len(controls)
    # The closure's leastness: compare against every small feasible vector.
    comparisons=0
    for word in ([1,2,2],[1,1,2,2,2],[2,2]):
        k=len(word)
        for lower in product(range(2),repeat=k):
            u,cs,_,_=close(word,3,1,[0]*k,list(lower))
            for v in product(range(6),repeat=k):
                if all(z>=a for z,a in zip(charge(word,v,3),lower)):
                    require(all(a<=b for a,b in zip(u,v)),'least integer closure')
                    comparisons+=1
    report['closure_feasible_comparisons']=comparisons
    (HERE/'structural_checks.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))


if __name__=='__main__':
    main()
