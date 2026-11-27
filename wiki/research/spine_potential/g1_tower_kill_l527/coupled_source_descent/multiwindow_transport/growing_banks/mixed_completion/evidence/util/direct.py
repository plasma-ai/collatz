"""Height-free finite odd-budget checks and complete small-source control."""
from fractions import Fraction as F
import json
from .common import need, trace, step

def direct_head(endpoint,bound,Q,limit=200000):
    stack=[(endpoint,'')]; seen=set()
    while stack:
        x,w=stack.pop(); k=w.count('1')
        if (x,k) in seen: continue
        seen.add((x,k))
        if len(seen)>limit:
            return {'status':'state_limit','states':len(seen)}
        if 0<x<bound:
            need(trace(x,w)[-1]==endpoint,'whole direct actual incoming head')
            return dict(status='hit',states=len(seen),u=x,word=w,
                        incoming_odds=k,price=str(F(2)**len(w)/3**k))
        left=Q-k
        if not left or x%3==0: continue
        if (x+1)*2**left >= (bound+1)*3**left: continue
        a=0 if x%3==2 else 1
        nexts=[]
        while True:
            y=(2**(a+1)*x-1)//3
            if (y+1)*2**(left-1) >= (bound+1)*3**(left-1): break
            nexts.append((y,'1'+'0'*a+w)); a+=2
        stack.extend(reversed(nexts))
    return dict(status='none_through_Q',states=len(seen))

def control_complete():
    words=[]
    for u in range(1,61):
        x=u; seen=set(); w=''
        while x not in seen:
            if x==61:
                words.append((w.count('1'),len(w),u,w)); break
            seen.add(x); w+=str(x%2); x=step(x)
            need(len(seen)<10000,'complete finite independent trace')
    need(len(words)==6, 'complete six-source return census')
    smallest=min(words)
    need(smallest[:3]==(33,52,47),'independent all-clock first-return minimum')
    print('COMPLETE_61',json.dumps(dict(hitting_sources=len(words),minimum=smallest)),flush=True)
