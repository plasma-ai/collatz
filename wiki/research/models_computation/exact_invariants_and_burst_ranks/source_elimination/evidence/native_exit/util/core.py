"""Exact native inverse runs; all interruption positions are retained."""
from functools import lru_cache

def need(test, msg):
    if not test:
        raise ArithmeticError(msg)

def T(x, m=3, c=1):
    return (m*x+c)//2 if x&1 else x//2

def val(x,p=3):
    need(x>0,'positive valuation input')
    j=0
    while x%p==0:
        x//=p;j+=1
    return j

def inv(H, word):
    a,b,d=1,0,1
    start=H
    states=[H]
    for ch in word:
        old=H
        if ch=='E':
            H=2*H-1;a,b=2*a,2*b+d
        else:
            need(ch=='O' and H%3==0,'native odd inverse')
            H=2*H//3;a,b,d=2*a,2*b,3*d
        need(H>=2 and T(H-1)==old-1,'native positive inverse')
        need(a*start-b==d*H,'full affine inverse')
        states.append(H)
    return dict(Q=H,a=a,b=b,d=d,states=states,word=word)

@lru_cache(None)
def minimum(d,H):
    """Minimum canonical H in the full tree with at most d inverse E's."""
    best=(H,'') if H%2==0 and H%3 else (None,'')
    tail=''
    while True:
        if H%2==0 and H%3 and (best[0] is None or H<best[0]):
            best=(H,tail)
        if d:
            z,w=minimum(d-1,2*H-1)
            if z is not None and (best[0] is None or z<best[0]):
                best=(z,tail+'E'+w)
        if H%3:
            return best
        H=H*2//3;tail+='O'

def trace(n,steps):
    states=[n];word=''
    for _ in range(steps):
        word+='O' if n&1 else 'E';n=T(n);states.append(n)
    return states,word
