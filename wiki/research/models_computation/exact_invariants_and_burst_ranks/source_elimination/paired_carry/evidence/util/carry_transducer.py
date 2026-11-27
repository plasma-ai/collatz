"""Exact synchronous carry compiler and finite cone scout; author experiment."""
from fractions import Fraction as F

from .common import need

def uv(k): return 3**max(k,0),3**max(-k,0)

def step(k,c,b):
    """V*X-U*Y=c, U/V=3**k, head next parity b. Both clocks advance."""
    U,V=uv(k)
    s=(b+c)%2
    if s==b:
        numerator=3*c+V-U if b else c
        need(numerator%2==0,'same-parity integral carry')
        return k,numerator//2
    if s:
        numerator=3*c+V
        g=3 if k<0 else 1
        need(numerator%(2*g)==0,'source-odd integral carry')
        return k+1,numerator//(2*g)
    numerator=3*c-U
    g=3 if k>0 else 1
    need(numerator%(2*g)==0,'head-odd integral carry')
    return k-1,numerator//(2*g)

def T(x): return (3*x+1)//2 if x%2 else x//2

def realize(word):
    """Least nonnegative ordinary head with this native word; lift one bit."""
    z=0
    for j,b in enumerate(word):
        y=z
        for _ in range(j): y=T(y)
        if y%2!=int(b): z+=1<<j
    if not z: z=1<<len(word)
    y=z
    for b in word:
        need(y%2==int(b),'realized native word')
        y=T(y)
    return z

def fixture(word):
    z=realize(word); x=9*z+2;y=z;k=2;c=2
    path=[]
    for b in word:
        k,c=step(k,c,int(b)); x,y=T(x),T(y)
        U,V=uv(k)
        need(V*x-U*y==c,'ordinary endpoint versus carry')
        path.append([x,y,k,c])
    head=z; t=0
    while head!=1 and t<10000: head=T(head); t+=1
    need(head==1,'finite paid certificate')
    return {'word':word,'paid_original':z,'source_original':9*z+2,'head_certificate_length':t,
            'final':[x,y,k,c],'path':path}

def scout(depth=16,cap=150000):
    states={(2,2):''}; records=[]; best=F(1,5)
    counts=[]; ceiling=None
    for d in range(1,depth+1):
        new={}
        for (k,c),w in states.items():
            for b in (0,1):
                kk,cc=step(k,c,b)
                if (kk,cc) not in new: new[kk,cc]=w+str(b)
        states=new
        extremum=max(states,key=lambda s:F(abs(s[1]),sum(uv(s[0]))))
        ratio=F(abs(extremum[1]),sum(uv(extremum[0])))
        if ratio>best:
            best=ratio
            records.append({'depth':d,'k':extremum[0],'c':extremum[1],
                            'normalized_carry':str(ratio),'word':states[extremum]})
        counts.append([d,len(states),str(ratio)])
        if len(states)>cap:
            ceiling='state cap reached; no deeper claims'
            break
    data={'depth_requested':depth,'counts':counts,'extrema':records,'ceiling':ceiling,
          'largest_fixture':fixture(records[-1]['word']) if records else None}
    return data
