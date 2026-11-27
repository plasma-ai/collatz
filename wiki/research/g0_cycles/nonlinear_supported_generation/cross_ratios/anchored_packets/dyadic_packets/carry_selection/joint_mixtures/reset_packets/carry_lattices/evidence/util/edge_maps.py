"""Exact two-boundary affine repair of the 19-resonant packet language."""
from fractions import Fraction as F
from itertools import product
from math import lcm
from pathlib import Path
import json
import arithmetic as a


def affine_prefix(w,lam,b):
    ans=[(lam,b)]
    for e in w:
        lam,b=3*lam/F(2**e),(3*b+1)/F(2**e)
        ans.append((lam,b))
    return ans


def search():
    src=[(1,2,1),(1,3,1)]
    out=[];counts=dict(solved=0,positive=0,smooth=0,peak=0)
    for charge in range(-2,3):
        hs=[F(1),F(2)**charge]
        edges=[(0,0),(1,1),(0,1),(1,0)]
        clocks=[sum(src[i])+(0 if i==0 else charge)-(0 if j==0 else charge) for i,j in edges]
        if min(clocks)<3:continue
        alphabets=[list(a.compositions(3,A)) for A in clocks]
        rows=[]
        for (i,j),B in zip(edges,clocks):
            row=[hs[i]*a.carry(src[i]),F(0),F(0)]
            row[1+i]-=27;row[1+j]+=2**B
            rows.append(row)
        for targets3 in product(*alphabets[:3]):
            vals=[a.carry(t) for t in targets3]
            sol=a.solve(rows[:3],vals)
            if sol is None:continue
            lam,b0,b1=sol
            c=sum(x*y for x,y in zip(rows[3],sol))
            if c.denominator!=1:continue
            fourth=a.decode(c.numerator,3,clocks[3])
            if fourth is None:continue
            counts['solved']+=1
            if lam<=0:continue
            maps=[(hs[0]*lam,b0),(hs[1]*lam,b1)]
            if min(17*s+b for s,b in maps)<=1:continue
            counts['positive']+=1
            Q=lcm(*(t.denominator for pair in maps for t in pair));core=Q
            for p in (2,3):
                while core%p==0:core//=p
            if core!=1:continue
            counts['smooth']+=1
            targets=list(targets3)+[fourth]
            peak=True
            for (i,j),t in zip(edges,targets):
                G=(F(81,32),F(85,32)) if i==0 else (F(3,2),F(1,2))
                for s,b in affine_prefix(t,*maps[i])[:-1]:
                    if G[0]-s<0 or 17*(G[0]-s)+G[1]-b<=0:peak=False
                end=affine_prefix(t,*maps[i])[-1]
                source_end=affine_prefix(src[i],F(1),F(0))[-1]
                a.need(end==(maps[j][0]*source_end[0],maps[j][0]*source_end[1]+maps[j][1]),'edge identity')
            if peak:counts['peak']+=1
            out.append(dict(charge=charge,maps=maps,targets=targets,Q=Q,complete_peak=peak))
    return dict(counts=counts,smooth_maps=out)


if __name__=='__main__':
    result=search()
    a.write_json("edge_maps", result)
    print(json.dumps(result,default=str))
