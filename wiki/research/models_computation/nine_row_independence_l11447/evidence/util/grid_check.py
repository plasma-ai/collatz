"""Independent regression checks for F. Standard library."""
from itertools import permutations,product
from math import gcd
from collections import Counter

def weights():
    # Independent sign expansion by selecting columns one row at a time.
    def gen(chosen,unused,sign):
        if not unused:
            yield tuple(chosen),sign
        for i,c in enumerate(unused):
            yield from gen(chosen+[c],unused[:i]+unused[i+1:],sign*(-1)**i)
    return list(gen([],list(range(4)),1))
P=weights()

def pure_check():
    # Build possible exponent lists via a binary mask on each row.
    totals=Counter()
    for masks in product(range(8),repeat=4):
        degrees=[sum((m&((1<<j)-1)).bit_count() for m,j in zip(masks,t)) for t,_ in P]
        n=[degrees.count(j) for j in range(7)]
        choices=[(i,j) for i in range(7) for j in range(i+1,7) if n[i]>=8 and n[j]>=9]
        assert all(j-i==1 for i,j in choices)
        totals[len(choices)]+=1
    print('pure alternative',sorted(totals.items()),flush=True)

def bounded_check():
    # L<=floor(1575/8). For each primitive shape, only test L with
    # a hit. Each positive offset h contributes at L=h or L=h/3.
    # Use the ratio bounds for the proof independently of plane intersection.
    maximum=1575//8
    exceptions=set()
    shapes=0
    E=[(t[1]-2,t[2]-1,t[3],s) for t,s in P]
    for A in range(3,maximum+1):
        for a in range(1,A-1):
            for b in range(a+1,A):
                if gcd(a,b,A)>1:continue
                shapes+=1
                counts={}
                for i,j,k,sg in E:
                    h=i*a+j*b+k*A
                    if h>=A:counts[h]=counts.get(h,0)+1
                for L,cnt in counts.items():
                    if L>maximum or cnt+counts.get(3*L,0)<5:continue
                    signs=[sg*(1 if h==L else -1) for i,j,k,sg in E
                           for h in (i*a+j*b+k*A,) if h==L or h==3*L]
                    exceptions.add((a,b,A,L,len(signs),sum(signs)))
    print('primitive triples',shapes,'shapes with >=5 hits',sorted(exceptions),flush=True)
    assert exceptions=={(1,2,3,3,7,7)}

def overlap_check():
    p=229
    q=8*pow(9,-1,p)%p
    R=next(j for j in range(1,p) if pow(q,j,p)==1)
    assert R==228
    h=[0,32,65,97]
    w=[0,4,1,5]
    assert [7*x+y for x,y in zip(h,w)]==[i*R for i in range(4)]
    def states(mask,length):
        curr=[1]*4
        seen=set()
        for t in range(length):
            seen.add(tuple(x*pow(curr[0],-1,p)%p for x in curr))
            curr=[x*pow(q,j+mask(i,t),p)%p for i,(x,j) in enumerate(zip(curr,h))]
        return len(seen)
    bad=states(lambda i,t:int(t%7<w[i]),98)
    assert bad==7 and h[2]!=2*h[1]
    # Genuine words on the same shifts must have >10 states since
    # R>2*10^2 and 98>10. Check concrete correlated inputs too.
    genuine=[states(lambda i,t:bits[(h[i]+t)%7],98) for bits in product((0,1),repeat=7)]
    assert min(genuine)>10
    print('independent tracks',bad,'shared words tested',len(genuine),'min shared states',min(genuine),flush=True)
    # Non-vacuous aligned return with a genuine shared sequence.
    h[:]=[0,19,38,57]
    assert states(lambda i,t:0,58)==12
    print('shared aligned clock example R=228, state count=12 (only tests the clock)',flush=True)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    pure_check()
    overlap_check()
    bounded_check()
