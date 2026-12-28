"""Finite checks of the combinatorial constants and local rank tests."""
from itertools import combinations,product
from collections import Counter
def label(bits):
    return tuple(b-bits[0] for b in bits[1:])

def counts():
    assert len({label(x) for x in product((0,1), repeat=4)})==15
    labels={}
    for w in product((0,1),repeat=3):
        labels[w]={tuple(label([w[i],w[i+1],v[i],z[i]]) for i in range(2))
                   for v in product((0,1),repeat=2) for z in product((0,1),repeat=2)}
    assert all(len(s)==16 for s in labels.values())
    c0,c1=labels[(0,0,0)],labels[(1,1,1)]
    assert len(c0|c1)==31 and len(c0&c1)==1
    assert not any(any(a!=b for a,b in zip(key[0],key[1])) for key in c0&c1)
    # Either endpoint can lose a counted triple when a drop is at the edge.
    for h in [0,1]:
        found=set().union(*(s for w,s in labels.items() if w[h:h+2]==(1,0)))
        assert len(found)==32
    best=0
    for runs in range(1,100):
        for first in (0,1):
            D=(runs-1+first)//2
            if D>33 or D==33 and (not first or (first+runs-1)%2):continue
            assert runs<=66
            r=((runs+1-first)//2,(runs+first)//2)
            for b in product([0,1],repeat=2):
                # b indicates presence of a rank-two constant triple
                for g in product(range(17),repeat=2):
                    if sum(g)+sum(b)>31:continue
                    bound=sum(3*r[i]+2*g[i] if b[i] else 2*r[i]+g[i] for i in (0,1))
                    best=max(best,bound)
    assert best==256
    print('relative letters 15, drop codes 32 per side, constant codes 31, max columns',best)
    assert (2*793-3)//7>=226 and 225*7==1575

def rank3(M,p):
    # Any nonzero 3-minor suffices.
    for (a,b,c),(d,e,f),(g,h,i) in combinations(M,3):
        if (a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g))%p:return True
    return False

def local():
    stats=Counter()
    for p in (11,19,23,29,37,47,53,59,67,83):
        q=8*pow(9,-1,p)%p
        R=next(i for i in range(1,p) if pow(q,i,p)==1)
        for rows in ([(0,1,4,28)] if p==83 else combinations(range(min(10,(R-1)//2)),4)):
            if rows[0] or rows[1]!=1:continue
            for w in product((0,1),repeat=3):
                for free in product((0,1),repeat=4):
                    # Enforce all overlaps, including distance one.
                    if rows[2]==2 and free[0]!=w[2]:continue
                    if rows[3]==rows[2]+1 and free[1]!=free[2]:continue
                    M=[]
                    for j,(a,b) in zip(rows,[w[:2],w[1:],free[:2],free[2:]]):
                        M.append((1,pow(q,j+a,p),pow(q,2*j+1+a+b,p)))
                    good=rank3(M,p)
                    stats['triples']+=1
                    if w[0]>w[1] or w[1]>w[2]:
                        assert good
                        stats['drop']+=1
                    if w[0]==w[1]==w[2] and not good:
                        stats['bad constant']+=1
                        assert free[0]!=free[1] and free[2]!=free[3]
                        for z in product((0,1),repeat=2):
                            if rows[2]==2 and free[1]!=w[2]:continue
                            if rows[2]==3 and free[0]!=w[2]:continue
                            if rows[3]==rows[2]+1 and z[0]!=free[3]:continue
                            if rows[3]==rows[2]+2 and z[0]!=free[2]:continue
                            stats['extensions']+=1
                            N=[(1,pow(q,j+a,p),pow(q,2*j+1+a+b,p)) for j,a,b in
                               zip(rows,[w[1],w[2],free[1],free[3]],[w[2],w[2],*z])]
                            assert rank3(N,p)
    assert stats['extensions']>0
    print('local checks',dict(stats))
if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    counts()
    local()
