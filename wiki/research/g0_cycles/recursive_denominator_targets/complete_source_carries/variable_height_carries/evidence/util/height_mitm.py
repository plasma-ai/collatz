"""Meet two exact weighted-height halves at the original full gcd."""
from collections import defaultdict
from math import gcd
from height_carries import source, data, orbit, require, carry



def decode(code, length, base):
    result = [0]*length
    for i in range(length-1,-1,-1):
        code,result[i]=divmod(code,base)
    require(code==0,'fixed-length height decoding')
    return tuple(result)


def test(word, level=2):
    w,g,delta,xs=source(word)
    k,a,n,d=data(w)
    q=2**level
    weights=[]
    s=0
    for i,e in enumerate(w):
        weights.append(3**(k-1-i)*2**s)
        s+=e
    split=k//2
    base=level+1
    table=defaultdict(list)
    left_count=0
    right_count=0
    hits=[]

    def left(i,h,total,code):
        nonlocal left_count
        if i==split:
            table[total,h].append(code)
            left_count+=1
            return
        for hn in range(max(0,h-w[i-1]+1),level+1):
            left(i+1,hn,(total+(q-2**hn)*weights[i])%g,code*base+hn)

    left(1,level,0,level)

    def retain(lcode,rcode,total):
        hs=decode(lcode,split,base)+decode(rcode,k-split,base)
        t=tuple(w[i]+hs[(i+1)%k]-hs[i] for i in range(k))
        kt,at,nt,dt=data(t)
        require((kt,at,dt)==(k,a,d) and nt%g==0,'complete original cell and gcd')
        if t==w:
            return
        y=nt//g
        require(y<xs[0] and y%2==1 and y>0,'strict minimum-cut contraction')
        seed=q*(xs[0]-y)
        row=carry(w,delta,level,seed,True)
        require(row is not None and row['final']==seed and tuple(row['target'])==t and tuple(row['heights'][:-1])==hs,'independent deterministic carry agreement')
        require(gcd(nt,d)==g*gcd(y,delta),'exact gcd charge')
        hits.append(dict(target=t,seed=seed,initial_target=y,heights=hs,
                         blocks=sum(e>1 for e in t),exact_gcd=gcd(nt,d)==g))

    def right(i,h,first,total,code):
        nonlocal right_count
        if i==k:
            right_count+=1
            for prev in range(level+1):
                if first<prev-w[split-1]+1:
                    continue
                for lcode in table.get(((-total)%g,prev),()):
                    retain(lcode,code,total)
            return
        for hn in range(max(0,h-w[i-1]+1),level+1):
            right(i+1,hn,first,(total+(q-2**hn)*weights[i])%g,code*base+hn)

    for h in range(level+1):
        right(split+1,h,h,((q-2**h)*weights[split])%g,h)
    return dict(word=''.join(map(str,w)),K=k,A=a,G=g,delta=delta,
                source_minimum=xs[0],level=level,left_branches=left_count,
                right_branches=right_count,hits=hits)
