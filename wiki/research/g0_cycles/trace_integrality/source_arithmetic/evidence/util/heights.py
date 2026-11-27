"""Attainable carry images, distinct from their enclosing intervals."""
from collections import Counter
from math import gcd, prod
from .common import carry, literal, need, rank


def height_caps(xs):
    M = max(xs)
    return [(M // x).bit_length() - 1 for x in xs]

def check(e, m, b, cap=2000000):
    e=tuple(e);K=len(e);xs=literal(e,m,b)
    D=(1<<sum(e))-m**K;E=abs(D)//gcd(abs(D),abs(b))
    caps=height_caps(xs);R=max(caps)
    box=prod(h+1 for h in caps)
    base=dict(e=e,m=m,b=b,D=D,E=E,caps=caps,box=box,source=xs)
    if box>cap:
        return dict(**base,skipped='raw box exceeds explicit cap')
    w=[(1<<sum(e[:i]))*m**(K-1-i) for i in range(K)]
    r=[0]*K;hits=[];num=[];values=Counter()
    def visit(i,F):
        if i==K:
            if r[0]>r[-1]+e[-1]-1 or not any(r):return
            need(F%(1<<(R-r[0]))==0,'integer target carry')
            c=F//(1<<(R-r[0]))
            num.append(c);values[c]+=1
            if c%E==0:
                v=tuple(e[j]+r[j]-r[(j+1)%K] for j in range(K))
                ys=literal(v,m,b)
                need(ys is not None and rank(v,ys)<rank(e,xs),'literal rank')
                hits.append(dict(r=list(r),v=v,values=ys))
            return
        top=caps[i] if not i else min(caps[i],r[i-1]+e[i-1]-1)
        for h in range(top+1):
            r[i]=h;visit(i+1,F+(w[i]<<(R-h)))
    visit(0,0)
    def multiples(a,b,d):
        # Carries and determinant are odd, so only odd quotients are possible.
        return (b//d+1)//2-(((a-1)//d)+1)//2
    return dict(**base,feasible_nonzero=len(num),image_size=len(values),
                interval=[min(num),max(num)] if num else None,
                E_multiples=multiples(min(num),max(num),E) if num else 0,
                D_multiples=multiples(min(num),max(num),abs(D)) if num else 0,
                E_hits=len(hits),D_hits=sum(c%abs(D)==0 for c in num),hits=hits[:3])
