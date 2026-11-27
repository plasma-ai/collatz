"""Exact refutation test for the integer-part rank, from canonical inputs.

The all-weight check and its enlarged-spread proof are separate.  This
checks only exact finite minima, the escape barrier, and residue/height
transport; no search output is an input.
"""

from fractions import Fraction
from heapq import heappop,heappush
from itertools import combinations_with_replacement,product
import json

from transfer import (WORD_PATH,rotations,require,local_residue,
    signature_transfer,envelope,upper_table,stripped)
from minima import minimum_below
from minima import minimum_small


def main():
    w=json.loads(WORD_PATH.read_text())
    swaps=[(155,147),(149,145),(185,135)]
    for i,j in swaps:w[i],w[j]=w[j],w[i]
    d,rs=rotations(w)
    require(len(w)==306 and sum(w)==485,'same coprime positive cell')
    require(d<min(rs) and max(rs)<2**24*min(rs) and max(rs)<2**512,
            'enlarged-spread source hypotheses')
    pairs=sorted((rs[i]+rs[j],i,j) for i,j in combinations_with_replacement(range(len(rs)),2))
    cache={}

    def at(cell):
        if cell not in cache:
            a,b=cell;m=2**a*3**b
            value=minimum_below(pairs,m)
            cache[cell]=None if value is None else (Fraction(value[0],m*d),value[1])
        return cache[cell]

    def row(cell):
        value=at(cell)
        return {'cell':cell,'M':2**cell[0]*3**cell[1],
                'F':str(value[0]) if value else None,
                'approx':float(value[0]) if value else None,
                'indices':value[1] if value else None}

    def neighbors(cell):
        a,b=cell
        return [(a+da,b+db) for da,db in product((-1,0,1),repeat=2)
                if (da or db) and a+da>=0 and b+db>=0]

    start=(4,7)
    center=at(start)
    around=neighbors(start)
    require(1<center[0]<2,'center has integer-part rank one')
    require(all(at(c) is None or at(c)[0]>2 for c in around),
            'every adjacent simultaneous move crosses an integer boundary')
    for cell in [start]+around:
        a,b=cell;m=2**a*3**b
        require(at(cell)==minimum_small(rs,d,m),'independent exact minimum')
        require(all(local_residue(w,i,a,b)[0]==r*pow(d,-1,m)%m
                    for i,r in enumerate(rs)),'literal local residues')
        signature_transfer(w,d,rs,a,b)
    queue=[(center[0],start)]
    costs={start:center[0]};previous={}
    end=None
    while queue:
        barrier,cell=heappop(queue)
        if barrier!=costs[cell]:continue
        if at(cell)[0]<1:end=cell;break
        for nxt in neighbors(cell):
            value=at(nxt)
            if value is None:continue
            candidate=max(barrier,value[0])
            if nxt not in costs or candidate<costs[nxt]:
                costs[nxt]=candidate;previous[nxt]=cell
                heappush(queue,(candidate,nxt))
    require(end is not None,'finite path to an actual four-sum certificate')
    path=[end]
    while path[-1]!=start:path.append(previous[path[-1]])
    path.reverse()
    lower=min(at(c)[0] for c in around if at(c) is not None)
    require(costs[end]==lower,'path attains the exact outgoing lower barrier')
    for cell in path:
        a,b=cell
        require(at(cell)==minimum_small(rs,d,2**a*3**b),'independent path minimum')
    a,b=end;m=2**a*3**b
    _,upper,_,_=envelope(w)
    matches=upper_table([local_residue(w,i,a,b)[0] for i in range(len(w))],upper,m)
    require(bool(matches),'height envelope certifies the path endpoint')
    best=min((v,ids) for ids,v in matches.items())
    total=sum(rs[i] for i in center[1])
    require(total//stripped(total)==34992,'center full smooth part')
    require(path==[(4,7),(5,6),(6,6),(7,6)],'displayed exact optimal path')
    require(best[0]<50968,'displayed upper envelope bound')
    print(json.dumps({'swaps':swaps,'delta':str(d),'m_blocks':sum(e>1 for e in w),
                      'center':row(start),'neighbors':[row(c) for c in around],
                      'barrier':str(costs[end]),'barrier_approx':float(costs[end]),
                      'outgoing_lower':str(lower),'barrier_is_outgoing_lower':costs[end]==lower,
                      'path':[row(c) for c in path],
                      'old_tuple_full_smooth_part':total//stripped(total),
                      'upper_escape':{'value':str(best[0]),'indices':best[1],'modulus':m},
                      'evaluated_cells':len(cache),
                      'standing':'Author finite arithmetic; all-weight source qualification is separate.'},indent=2))


if __name__=='__main__':
    main()
