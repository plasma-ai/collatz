"""Exact first tests of simultaneous positive-word collision transport."""
from global_block_probe import HERE, compositions, need, numerator
from math import gcd
import json


def pairs(n,b,k,plus):
    X,Y=1 << b,3**n
    modulus=X+Y if plus else X-Y
    words={numerator(w):w for w in compositions(b,n)}
    out=[]
    for P,w in words.items():
        v=words.get(P+k*modulus)
        if v is not None:
            need(numerator(v)-numerator(w)==k*modulus,'exact collision')
            out.append(dict(left=w,right=v,k=k,clocks=[n,b],
                high=sum(a>4 for a in w)+sum(a>4 for a in v),
                numerator=P))
    out.sort(key=lambda v:(-v['high'],max(v['left']+v['right']),v['left']))
    return out


def run():
    out={'bases':[],'tails':[]}
    for n,b in [(6,13),(10,19)]:
        for k in [2,14]:
            p=pairs(n,b,k,True)
            out['bases']+=p
            print(json.dumps(dict(kind='base',n=n,b=b,k=k,count=len(p),best=p[:1])),flush=True)
    for n,b in [(8,12),(10,15),(12,18)]:
        for k in [2,14]:
            p=pairs(n,b,k,False)
            out['tails']+=p
            print(json.dumps(dict(kind='tail',n=n,b=b,k=k,count=len(p),best=p[:1])),flush=True)
    (HERE/'transport_search.json').write_text(json.dumps(out,indent=2)+'\n')


def generators():
    out=[]
    for n in range(3,13):
        for b in range(max(n+1,(3*n)//2-1),(3*n)//2+3):
            p=pairs(n,b,2,False)
            if not p:
                continue
            out+=p
            print(json.dumps(dict(n=n,b=b,count=len(p),best=p[:1])),flush=True)
    (HERE/'transport_generators.json').write_text(json.dumps(out,indent=2)+'\n')


if __name__=='__main__':run()
