"""Exhaust the positive 15/24 compositions and their native cycle ranks."""
from itertools import combinations

def run():
    K,A=15,24;d=2**A-3**K
    best=[];cnt=0;below=set()
    for cuts in combinations(range(1,A),K-1):
        b=(0,)+cuts+(A,);w=tuple(b[i+1]-b[i] for i in range(K))
        C=0;a=0
        for i,e in enumerate(w): C+=3**(K-1-i)<<a; a+=e
        x=C;m=x;mn=x
        for e in w[:-1]:
            x=(3*x+d)>>e
            if x>m:m=x
            if x<mn:mn=x
        if mn!=C: continue   # count each cycle once: anchor at its minimum
        cnt+=1
        if any(w==w[p:]+w[:p] for p in (3,5)) or len(set(w))==1: continue
        best.append((m,w))
    best.sort()
    return dict(cycles=cnt, minimum=best[0][0], word=list(best[0][1]),
                below_signed=sum(m<134002709 for m,w in best),
                below_positive=sum(m<163666289 for m,w in best))
