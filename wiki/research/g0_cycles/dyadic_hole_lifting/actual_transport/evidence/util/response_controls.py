"""Exact native-map controls for the generic affine response identity."""
from fractions import Fraction as F
from itertools import combinations
import json
from affine_responses import HERE, need

def orbit(q,c,start):
    x=start
    states=[]
    es=[]
    while x not in states:
        states.append(x)
        n=q*x+c
        e=0
        while n%2==0:
            n//=2
            e+=1
        es.append(e)
        x=n
        need(len(states)<100,'finite designated native cycle')
    need(x==start,'cycle closes at specified source')
    return states,es

def check(q,c,start):
    xs,w=orbit(q,c,start)
    K=len(w)
    D=2**sum(w)-q**K
    P=F(c*q**(K-1),D)
    rho=F(q**K,2**sum(w))
    shift=F(c,q-2)
    def mu(a,b):
        return F(q**(b-a),2**sum(w[a:b]))
    count=0
    for left,right in combinations(range(K),2):
        gamma={left:F(1),right:F(-1)}
        a=left
        lam=sum(v*mu(a,i) for i,v in gamma.items())
        Wa=P/rho*sum(mu(j,a) for j in range(a))
        total=lam*Wa
        for k in range(a,K):
            up=sum(v*mu(a,i) for i,v in gamma.items() if i>k)
            total+=(lam*P+F(c,q)*up)/mu(a,k)
        need(total==xs[left]-xs[right],'generic signed affine response identity')
        count+=1
    for i,e in enumerate(w):
        if e==1:
            need(F(xs[(i+1)%K]-xs[i])==F(q-2,2)*(xs[i]+shift),'native shifted comparison')
    return dict(q=q,c=c,start=start,states=xs,word=w,shift=str(shift),pair_identities=count)

rows=[check(q,c,s) for q,c,s in [(3,-1,5),(3,-1,17),(5,1,13),(5,1,17)]]
(HERE/'response_controls.json').write_text(json.dumps(rows,indent=2)+'\n')
print(json.dumps(rows,indent=2))
