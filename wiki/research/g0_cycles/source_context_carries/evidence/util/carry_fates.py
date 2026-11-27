from collections import defaultdict,Counter
from fractions import Fraction
from itertools import combinations
import json
from pathlib import Path

from core import excursion, numerator, need
from raw_refinement import refine,primitive

HERE = Path(__file__).resolve().parent.parent


def main():
    n=10;two_count=6;ws=[]
    for twos in combinations(range(n),two_count):
        w=[1]*n
        for i in twos:w[i]=2
        ws.append((numerator(w),w))
    table=defaultdict(list);cache={};counts=Counter();base=None;higher=None
    split_counts=Counter();maxima={}
    for i,j in combinations(range(len(ws)),2):
        key=(ws[i][0]+ws[j][0],tuple(sorted((ws[i][1][0],ws[j][1][0]))))
        for a,b in table[key]:
            if len({a,b,i,j})<4:continue
            w=ws[a][1]+ws[i][1]+ws[b][1]+ws[j][1]
            if not primitive(w):continue
            r=refine(w,[0,n,2*n,3*n],[1,-1,1,-1])
            need(len(r['cores'])==1,'binary first carry')
            frac=Fraction(r['cores'][0],r['c'])
            split_kind='balanced' if not any(r['rows'][-1]['N'].values()) else 'charged'
            split_counts[split_kind]+=1
            if split_kind not in maxima or frac>maxima[split_kind][0]:
                maxima[split_kind]=(frac,r)
            if frac not in cache:
                cache[frac]=excursion(frac.numerator,frac.denominator,tuple(r['source_rank']),5000)
            fate=cache[frac]
            counts[fate['kind']]+=1
            if frac.denominator==1 and fate['kind']=='base' and base is None:
                base=dict(source=r,fate=fate,seed_ratio=str(frac))
            if fate['kind']=='same_or_higher' and higher is None:
                higher=dict(source=r,fate=fate,seed_ratio=str(frac))
        table[key].append((i,j))
    out=dict(counts=dict(counts),distinct_orbits=len(cache),base=base,higher=higher,
             split_counts=dict(split_counts),
             split_maxima={k:dict(ratio=str(x),source=r) for k,(x,r) in maxima.items()})
    print('counts',dict(counts),'distinct',len(cache),flush=True)
    print('split counts',dict(split_counts),'maxima',{k:str(x) for k,(x,r) in maxima.items()},flush=True)
    for label,z in [('base',base),('higher',higher)]:
        if z:
            print(label,'ratio',z['seed_ratio'],'word',''.join(map(str,z['source']['word'])),
                  'time',z['fate']['time'],'min',z['source']['source_min_ratio'],flush=True)
    return out
