"""Alternative author pruning check of the auxiliary graph and affine transport lemma."""
from collections import deque
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json

HERE=Path(__file__).resolve().parent


def check(ok,msg):
    if not ok:raise AssertionError(msg)


def graph(bound):
    nodes=list(range(1,bound+1,4));n=len(nodes);adj=[[] for _ in nodes];ind=[0]*n
    for i,h in enumerate(nodes):
        v=3*h+1;e=0
        while v%2==0:
            v//=2;e+=1
            if e<2:continue
            # Choose the odd step exponent e; perform every forced even step.
            dest=v
            while dest%2==0:dest=3*dest//2
            if dest<=bound and dest%4==1:
                j=(dest-1)//4;adj[i].append(j);ind[j]+=1
    q=deque(i for i,d in enumerate(ind) if d==0);removed=0
    while q:
        i=q.popleft();removed+=1
        for j in adj[i]:
            ind[j]-=1
            if ind[j]==0:q.append(j)
    core=[nodes[i] for i,d in enumerate(ind) if d]
    check(core==[1],'only the trivial auxiliary cycle survives indegree pruning')
    return dict(bound=bound,vertices=n,edges=sum(map(len,adj)),removed=removed,core=core)


def periodic(a,c,ss,forcing):
    P=F(1);Q=F(0)
    for s,f in zip(ss,forcing):P=c**s*a*P;Q=c**s*(a*Q+f)
    check(P<1,'contracting full return')
    z=Q/(1-P);xs=[]
    for s,f in zip(ss,forcing):xs.append(z);z=c**s*(a*z+f)
    check(z==xs[0],'literal generalized seam')
    return xs


def lemma():
    count=0
    for a,c,d in ((F(3,2),F(1,2),F(1,2)),(F(9,8),F(3,4),F(3,4)),
                  (F(5,2),F(1,2),F(1,2)),(F(3,4),F(1,2),F(2,3)),
                  (F(7,3),F(2,7),F(5,4))):
        for n in range(1,6):
            for ss in product(range(4),repeat=n):
                if not sum(ss) or a**n*c**sum(ss)>=1:continue
                delta=tuple(int(s>0) for s in ss)
                target=tuple(s+delta[(j+1)%n]-delta[j] for j,s in enumerate(ss))
                X=periodic(a,c,ss,[d]*n)
                H=periodic(a,c,ss,[d*(1/c-1)*u for u in delta])
                Y=periodic(a,c,target,[d]*n)
                for j in range(n):
                    check(Y[j]==c**delta[j]*(X[j]+H[j]),'exact target from source')
                    check(H[j]<=(1/c-1)*X[j],'first positive supersolution')
                    check(H[j]<=(a-1)*X[j]+d,'second positive supersolution')
                if 0 in ss and max(ss)>=2:check(max(Y)<max(X),'strict changed transport')
                elif min(ss)>=1:check(Y==X,'all U isolated gives identity on U phases')
                else:check(Y==X[1:]+X[:1],'all V isolated gives phase rotation')
                count+=1
    return count


def main(cpp):
    out=dict(auxiliary=graph(1000000),affine_lemma_cases=lemma())
    check(cpp['vertices']==out['auxiliary']['vertices'] and cpp['edges']==out['auxiliary']['edges'],
          'independent graph construction agrees with C++ counts')
    return out
