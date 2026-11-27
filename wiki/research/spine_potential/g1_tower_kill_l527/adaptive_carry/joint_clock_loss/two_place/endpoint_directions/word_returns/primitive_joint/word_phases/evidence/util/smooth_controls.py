"""Test the L1457 greedy family against the raw A_i=1 word face.

Failure is scoped to the displayed decomposition, not all regroupings of it.
"""
from checks import require, OUT, BASE, ROOT
from collections import Counter
from pathlib import Path
import json


def greedy(n):
    result=[]
    while n:
        p=1;b=0;best=(0,0,0)
        while p<=n:
            a=(n//p).bit_length()-1
            v=(1<<a)*p
            if v>best[0]:
                best=(v,a,b)
            p*=3;b+=1
        n-=best[0]
        result.append(best[1:])
    return result


def candidates(terms,n):
    results=[]
    for source,(beta,s) in enumerate(terms):
        if beta:
            continue
        tolls=sorted(v for i,v in enumerate(terms) if i!=source)
        if not tolls or tolls[0][0]!=0:
            continue
        bb=[b for b,a in tolls]
        aa=[a for b,a in tolls]
        if len(set(bb))!=len(bb) or aa[-1]!=0:
            continue
        ds=[s-aa[0]]+[aa[i-1]-aa[i] for i in range(1,len(aa))]
        ks=[bb[i+1]-bb[i] for i in range(len(bb)-1)]+[n-bb[-1]]
        if min(ds)<=0 or min(ks)<=1:
            continue
        if any(ds[i+1]!=ks[i]-1 for i in range(len(ds)-1)):
            continue
        results.append(dict(source=source,K=ks,D=ds))
    return results


def main():
    rows=[]
    for n in (16,32,64,128,256):
        terms=[(0,0)]+greedy((1<<n)-1)
        require(sum((1<<a)*3**b for a,b in terms)==1<<n, 'sum(((1 << a) * 3 ** b for a, b in terms)) == 1 << n')
        z=candidates(terms,n)
        require(not z, 'displayed greedy decomposition fails the toll-one face')
        row=dict(N=n,terms=terms,term_count=len(terms),
                 repeated_v2={a:c for a,c in Counter(a for a,b in terms).items() if c>1},
                 actual_toll_one_candidates=z)
        rows.append(row)
    control=[(0,4),(0,3),(2,2),(4,1),(6,0)]
    require(candidates(control,8)==[dict(source=0,K=[2,2,2,2],D=[1,1,1,1])], 'candidates(control, 8) == [dict(source=0, K=[2, 2, 2, 2], D=[1, 1, 1, 1])]')
    require(candidates([(0,3),(0,0)],2)==[dict(source=0,K=[2],D=[3])], 'candidates([(0, 3), (0, 0)], 2) == [dict(source=0, K=[2], D=[3])]')
    result=dict(greedy=rows,trivial_cycle=candidates(control,8),
                seed_seven=candidates([(0,3),(0,0)],2))
    (OUT / 'smooth_controls.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(dict(rows=[{k:v for k,v in z.items() if k!='terms'} for z in rows],
                         controls='1-cycle and seed seven retained'),indent=2))


if __name__=='__main__':
    main()
