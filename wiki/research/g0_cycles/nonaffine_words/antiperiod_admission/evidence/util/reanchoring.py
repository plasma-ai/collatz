"""Test whole-word reanchoring after the half fold coalesces."""
from words import carry, det, conductor, need, phases, canonical, decode
from construction import build


def run():
    states=[(0,2,-1),(0,2,-3),(0,3,-3),(1,0,-1),
            (4,0,-1),(3,0,3),(0,1,1),(0,3,1)]
    answer=[]
    for par in ((0,0,4),(1,0,5),(2,1,6),(10,0,17)):
        U,V=build(*par)
        S=U+V
        k,a=len(S),sum(S)
        D=det(S)
        if D<=0:
            continue
        q=conductor(S)
        X=phases(S,q)
        out=[]
        for i in range(k):
            source=S[i:]+S[:i]
            C=carry(source)
            for alpha,beta,c in states:
                num=2**alpha*C-c*D
                if num<=0 or num%2**beta:
                    continue
                target=decode(num//2**beta,k,a)
                if target is None:
                    continue
                Y=phases(target,q)
                p=next(p for p in range(1,k+1)
                       if k%p==0 and target==target[:p]*(k//p))
                out.append({'phase':i,'state':[alpha,beta,c],
                    'target':target,'period':p,'lower':(p,max(Y))<(k,max(X)),
                    'source_max':max(X),'target_max':max(Y)})
        rec={'parameters':par,'count':len(out),'useful':sum(v['lower'] and v['period']>1 for v in out),'hits':out}
        need(all(canonical(v['target'])==canonical(S) for v in out),
             'every accepted target in this test is the source rotation')
        answer.append(rec)
        print({k:v for k,v in rec.items() if k!='hits'},flush=True)
    need([r["count"] for r in answer] == [21,24,29,57], "whole-word finite domain")
    return answer
