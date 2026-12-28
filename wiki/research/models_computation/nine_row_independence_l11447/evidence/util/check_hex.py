"""Alternate all-prime check. No imports from the first implementation."""
from itertools import permutations,product,combinations
from fractions import Fraction
from math import gcd,lcm

def shapes():
    words=list(product(range(2),repeat=3))
    valid=set()
    for W in product(words,repeat=5):
        if list(W)!=sorted(W): continue
        xy=[(b-a,c-b) for a,b,c in W]
        if any(max(L.count(u) for u in L)>2 for L in
            ([x for x,y in xy],[y for x,y in xy],[x+y for x,y in xy])):continue
        if len(set(xy))<5:
            assert len(set(xy))==3
            continue
        paths=[w for w in permutations(xy) if all(a==c or b==d
            for (a,b),(c,d) in zip(w,w[1:]))]
        assert len(paths)==2
        valid.add(min(paths))
    assert len(valid)==6
    return sorted(valid)

def index(M):
    # Unimodular row operations give gcd of maximal minors.
    M=[r[:] for r in M]
    d=1
    for j in range(len(M[0])):
        for i in range(j+1,len(M)):
            while M[i][j]:
                k=M[j][j]//M[i][j]
                M[j],M[i]=M[i],[u-k*v for u,v in zip(M[j],M[i])]
        d*=abs(M[j][j])
        assert d
    while (x:=gcd(d,6))>1:d//=x
    return d

def certificate(path):
    q=Fraction(8,9)
    def evaluate(y,z):
        # Take the value at the LAST edge and walk backwards.
        b=Fraction(y)
        vals=[]
        for i in range(4,-1,-1):
            u,v=path[i]
            if i<4:b=(1 if u==path[i+1][0] else z*q**(-v))-b
            vals.append(((b*b-b)*q**(-u),q**v*b*b-z*b))
        return [pair[j]-vals[0][j] for j in range(2) for pair in vals[1:]]
    rows=[]
    for f,x,X,y,Y,z in zip(*(evaluate(*w) for w in
                              [(0,0),(1,0),(-1,0),(0,1),(0,-1),(1,1)])):
        a=(x-X)/2
        b=(y-Y)/2
        poly={(0,0):f,(1,0):a,(0,1):b,(2,0):x-a-f,(0,2):y-b-f,(1,1):z-x-y+f}
        if not any(poly.values()):continue
        mult=lcm(*(v.denominator for v in poly.values()))
        for h,k in [(0,0),(1,0),(0,1)]:
            rows.append([int(mult*poly.get((i-h,d-i-k),0)) for d in range(4) for i in range(d+1)])
    return index(rows)

def field():
    # Choose a pair having equal first difference. Their two nonzero
    # b values sum to one, so their ratio fixes both. Check the three
    # possible first differences. At least five distinct b values
    # would have to lie in the same multiplicative coset.
    p=140617
    q=8*pow(9,-1,p)%p
    H={1}
    t=q
    while t!=1:
        H.add(t)
        t=t*q%p
    assert len(H)==868
    rs=[pow(q,k,p) for k in (-1,0,1)]
    top=0
    # Store for each coset member b the value b*(b-1). This speeds up
    # testing each of the three choices of r of the repeated pair.
    for ratio in H:
        if ratio==p-1 or ratio==1:continue
        b=pow(1+ratio,-1,p)
        vals={}
        for h in H:
            w=b*h%p
            t=(w*w-w)%p
            vals[t]=vals.get(t,0)+1
        for r in rs:
            D=(b*b-b)*pow(r,-1,p)%p
            top=max(top,sum(vals.get(D*t%p,0) for t in rs))
    print('raw coset maximum before second constraints',top,flush=True)
    return top

if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    for path in shapes():
        d=certificate(path)
        assert d in (140617,17*140617)
        print('index away from 2 and 3',d,flush=True)
    field()
