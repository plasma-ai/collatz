"""Replay the nine-letter empty face and its one-retained-exit repair."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd
from pathlib import Path
import json
from .faces import weak_compositions
from .core import numerators, primitive, need

def run():
    e=(1,2,1,2,2,1,2,2,2)
    K,A=len(e),sum(e)
    ns,D=numerators(e)
    G=gcd(D,ns[0]); b=D//G
    xs=[b*n//D for n in ns]
    oldones=[i for i,a in enumerate(e) if a==1]
    oldtwos=[i for i,a in enumerate(e) if a==2]
    out={'source':e,'states':xs,'K':K,'A':A,'D':D,'G':G,'forcing':b}

    def face(free):
        residues=Counter(); admitted=[]
        for extras in weak_compositions(A-K,len(free)):
            f=[1]*K
            for i,t in zip(free,extras):
                f[i]+=t
            nt,Dt=numerators(f)
            need(Dt==D,'same determinant')
            residues[nt[0]%G]+=1
            if nt[0]%G==0:
                ys=[b*n//D for n in nt]
                need(all(b*n%D==0 for n in nt),'all-phase integrality')
                need(all(3*ys[i]+b==2**f[i]*ys[(i+1)%K] for i in range(K)), 'complete target equations')
                fp=primitive(f)
                rank=(sum(fp)-len(fp),sum(a>1 for a in fp))
                need(rank < (A-K,len(oldtwos)), 'actual primitive strict rank')
                admitted.append({'word':f,'states':ys,'rank':rank,'minimum':min(ys),'maximum':max(ys)})
        return {'free':free,'count':sum(residues.values()),'residues_mod_G':dict(sorted(residues.items())),
                'admitted':len(admitted),'witnesses':admitted[:4]}

    out['empty_face']=face(oldones)
    need(out['empty_face']['admitted']==0,'original complementary face is empty')
    out['repairs']=[face(sorted(oldones+[j])) for j in oldtwos]
    need(any(row['admitted'] for row in out['repairs']), 'one-retained-exit repair works')
    # A proposed low-order pole shadow has genuine integer cofactor.
    W=[];B=0
    for a in e:
        W.append(2**B); B+=a
    E=2**(A-K)-1
    H=[Fraction(sum(2**(sum(e[:i])-i) for i in range(K)),2)]
    for i in range(K-1): H.append(2*H[-1]+E*W[i])
    V=[2*h-E*w for h,w in zip(H,W)]
    JV=[E*w*x-2*b*h for h,w,x in zip(H,W,xs)]
    need(all(v>0 and v.denominator==1 for v in V),'integral positive shadow forcing')
    need(all(j>0 and j.denominator==1 for j in JV),'integral positive shadow cofactor')
    need(all((JV[i+1] if i+1<K else 2**A*JV[0])-3*JV[i]==b*V[i] for i in range(K)), 'shadow full source admission')
    out['V']=[int(v) for v in V];out['JV']=[int(j) for j in JV]
    return out
