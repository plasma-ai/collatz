"""Exact periodic envelopes and the specified finite correction operators.

These are decision operations, not a theorem of source-conditioned acceptance.
All arithmetic is integral or Fraction arithmetic. The entry point binds need
to the shared Checker callback; direct calls also fail explicitly under -O.
"""

from bisect import bisect_left
from fractions import Fraction
from .model import numerator


def need(ok, label):
    if not ok:
        raise ValueError(label)


def log2_floor(x):
    x = Fraction(x)
    k = x.numerator.bit_length() - x.denominator.bit_length()
    return k - (Fraction(2)**k > x)

def projections(alpha, H, low, high):
    t = len(alpha)
    down, up = list(low), list(high)
    while True:
        changed = False
        for i in range(t):
            j = (i+1) % t
            nup = max(up[j], up[i] + 1 - alpha[i])
            ndn = min(down[i], down[j] + alpha[i] - 1)
            if nup != up[j]:
                up[j] = nup
                changed = True
            if ndn != down[i]:
                down[i] = ndn
                changed = True
        if not changed:
            break
    need(all(0 <= a <= b <= h for a, b, h in zip(down, up, H)), 'projection box')
    for q in (down, up):
        need(all(alpha[i]+q[(i+1)%t]-q[i]>=1 for i in range(t)), 'projection legality')
    return tuple(down), tuple(up)

def envelope(p, maximum=False):
    t = p['t']
    sign = 1 if maximum else -1
    B = [(p['S'][i]+sign*abs(p['U'][i]))/2 for i in range(t)]
    forcing = [2**p['alpha'][i]*B[(i+1)%t]-3*B[i] for i in range(t)]
    need(all(1 <= forcing[i] <= 2**p['H'][i] for i in range(t)), 'minimum forcing bounds')
    low = [log2_floor(z) for z in forcing]
    high = [q+(Fraction(2)**q != z) for q,z in zip(low,forcing)]
    down, up = projections(p['alpha'],p['H'][:t],low,high)
    need(sum(c*z for c,z in zip(p['c'],forcing))==p['D']*B[0], 'formal endpoint numerator')
    need(numerator(p['c'],down) <= p['D']*B[0] <= numerator(p['c'],up), 'projection bracket')
    return dict(B=B, forcing=forcing, low=tuple(low),high=tuple(high),down=down,up=up)

def corridor_words(alpha, lower, upper):
    t=len(alpha)
    def go(q):
        i=len(q)
        if i==t:
            if alpha[-1]+q[0]-q[-1]>=1:
                yield tuple(q)
            return
        lo=max(lower[i],q[-1]+1-alpha[i-1]) if i else lower[0]
        for j in range(lo,upper[i]+1):
            yield from go(q+[j])
    yield from go([])

def nearest(sorted_values,x):
    i=bisect_left(sorted_values,x)
    return min(sorted_values[max(0,i-1):min(len(sorted_values),i+1)],
               key=lambda z:(abs(z-x),z))

def project(values,modulus,start):
    need(start.denominator==1,'integral initial numerator')
    n=int(start)
    need(n%modulus==0,'initial numerator in closing lattice')
    seen=set();trace=[]
    while n not in seen:
        seen.add(n)
        v=nearest(values,n)
        lo=(v//modulus)*modulus
        nxt=min((lo,lo+modulus),key=lambda z:(abs(v-z),z))
        trace.append(dict(n=n,legal=v,next=nxt,distance=abs(n-v)))
        if v%modulus==0:
            return dict(accepted=True,numerator=v,trace=trace)
        n=nxt
    need(n==trace[-1]['n'],'monotone projection must end at a fixed pair')
    return dict(accepted=False,trap=n,trace=trace)

def saturate(p,G,by_n,rounding=True):
    vals=sorted(by_n)
    generators=[]
    for maximum in (False,True):
        e=envelope(p,maximum=maximum)
        n=p['D']*e['B'][0]
        need(n.denominator==1 and int(n)%G==0,'source initializes conductor lattice')
        generators.extend((e['down'],e['up'],by_n[nearest(vals,int(n))]))
        run=project(vals,G,n)
        generators.extend(tuple(step['q']) if 'q' in step else by_n[step['legal']] for step in run['trace'])
    known={};todo=[]
    def add(q,why):
        q=tuple(q)
        if q not in known:
            known[q]=why;todo.append(q)
    for q in generators:
        add(q,'initial')
    cursor=0
    accepted=None
    while cursor<len(todo):
        q=todo[cursor];cursor+=1
        n=numerator(p['c'],q)
        if n%G==0:
            accepted=dict(q=q,N=n,derivation=known[q]);break
        if rounding:
            lo=(n//G)*G
            for m in (lo,lo+G):
                add(by_n[nearest(vals,m)],dict(kind='conductor rounding',from_q=q,multiple=m))
        for other in tuple(known):
            add(tuple(map(min,q,other)),dict(kind='meet',left=q,right=other))
            add(tuple(map(max,q,other)),dict(kind='join',left=q,right=other))
    return dict(accepted=accepted,generated=len(known),processed=cursor,
                initial=list(dict.fromkeys(generators)),
                closed=accepted is None,
                generated_words=[dict(q=q,N=numerator(p['c'],q),derivation=why) for q,why in known.items()])
