"""Checks in F_p by integer minors after clearing 2,3-units."""
from itertools import combinations
from fractions import Fraction as Q
from math import gcd,lcm
from itertools import combinations_with_replacement, product
q=Q(8,9)
edges=[(0,1),(-1,1),(-1,0),(1,0),(1,-1),(0,-1)]
def det(a):
    a=[r[:] for r in a]
    d=sgn=1
    for i in range(len(a)-1):
        if not a[i][i]:
            j=next((j for j in range(i+1,len(a)) if a[j][i]),None)
            if j is None:return 0
            a[i],a[j]=a[j],a[i]
            sgn=-sgn
        for r in a[i+1:]:
            for k in range(i+1,len(r)):
                r[k],rem=divmod(r[k]*a[i][i]-r[i]*a[i][k],d)
                assert not rem
        d=a[i][i]
    return sgn*a[-1][-1]

def path(skip):
    a=edges[skip+1:]+edges[:skip]
    # b_i = c+x*z+y*E
    c,x,y=Q(0),Q(1),Q(0)
    m=[]
    for i,(u,v) in enumerate(a):
        r,s=q**u,q**v
        if i:
            if u==a[i-1][0]:c,x,y=1-c,-x,-y
            else:
                assert v==a[i-1][1]
                c,x,y=-c,-x,1/s-y
        for row in [[c*c-c,2*c*x-x,2*c*y-y,x*x,2*x*y,y*y,-r,0],
                    [s*c*c,s*2*c*x,s*2*c*y-c,s*x*x,s*2*x*y-x,s*y*y-y,0,-1]]:
            l=lcm(*(t.denominator for t in row))
            m.append([int(t*l) for t in row])
    return m
def mat(skip,d):
    m=path(skip)
    # eliminate D and F using the first pair
    base=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]
    cols=[(i,j) for i in range(d+1) for j in range(d+1-i)]
    A=[]
    for idx in range(2,len(m)):
        x,y=m[idx],m[idx%2]
        k=6+idx%2
        co=[i*y[k]-j*x[k] for i,j in zip(x,y)]
        for a,b in cols:
            if a+b>d-2:continue
            row=[0]*len(cols)
            for (i,j),c in zip(base,co): row[cols.index((i+a,j+b))]=c
            A.append(row)
    return A
def cert(i):
    a=mat(i,3)
    b=[]
    for row in a:
        if not any(row):continue
        g=gcd(*row)
        while (w:=gcd(g,6))>1:
            row=[x//w for x in row]
            g//=w
        if next(x for x in row if x)<0:row=[-x for x in row]
        if row not in b:b.append(row)
    g=0
    for rows in combinations(b,10):
        g=gcd(g,det(rows))
        if g==1:break
    return len(b),g
def test(i,p):
    a=mat(i,3)
    t=0
    for j in range(9,0,-1):
        k=next((k for k in range(t,len(a)) if a[k][j]%p),None)
        if k is None:continue
        a[t],a[k]=a[k],a[t]
        a[t]=[x*pow(a[t][j],-1,p)%p for x in a[t]]
        for h in range(len(a)):
            if h!=t:a[h]=[(x-a[h][j]*y)%p for x,y in zip(a[h],a[t])]
        t+=1
    assert t==9
    z=-a[5][0]%p
    E=-a[8][0]%p
    w=edges[i+1:]+edges[:i]
    x=8*pow(9,-1,p)%p
    log={pow(x,j,p):j for j in range(868)}
    b=[z]
    for j,(u,v) in enumerate(w[1:]):
        b.append(((1 if w[j][0]==u else E*pow(x,-v,p))-b[-1])%p)
    assert all(b)
    logs=[log.get(y*pow(z,-1,p)%p) for y in b]
    assert None in logs
    return z,E,logs

def ok(x,y):
    return max(sum(a-b==d for a,b in zip(x,y)) for d in [-1,0,1])<=2

def patterns():
    seen=set()
    for w in combinations_with_replacement(list(product((0,1),repeat=3)),5):
        if not all(ok(x,y) for x,y in combinations(zip(*w),2)):continue
        pairs=[(b-a,c-b) for a,b,c in w]
        doubled=[z for z in set(pairs) if pairs.count(z)>1]
        if doubled:
            assert len({v for u,v in doubled})==2
        else:
            assert set(pairs)<set(edges)
            seen.add(next(iter(set(edges)-set(pairs))))
    assert seen==set(edges)
    masks=list(product((0,1),repeat=5))
    def grow(G):
        return max([0]+[1+grow([y for y in G if x<y and ok(x,y)]) for x in G])
    assert grow(masks)==4
    print('six paths and exceptional clique 4 verified')
if __name__=='__main__':
    if not __debug__: raise RuntimeError('enable assertions')
    patterns()
    p=140617
    assert all(p%i for i in range(2,376))
    for prime,R in [(17,2),(p,868)]:
        x=8*pow(9,-1,prime)%prime
        assert pow(x,R,prime)==1 and all(pow(x,i,prime)!=1 for i in range(1,R))
    for i in range(6):
        size,g=cert(i)
        assert size==12 and g
        while (w:=gcd(g,6))>1:g//=w
        assert g in (p,17*p)
        print(i,'gcd',g,'z,E,logs',*test(i,p))
