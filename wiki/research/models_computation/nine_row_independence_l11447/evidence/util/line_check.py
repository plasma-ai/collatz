"""Second rank-two certificate in five variables, without affine elimination.
Checks rational row-span identities for 1 or b_0^2-b_0.
"""
from itertools import combinations,product,combinations_with_replacement as comb
from fractions import Fraction as Q
from math import gcd,lcm
from collections import Counter
def add(a,b,f=1):
    r=a.copy()
    for k,v in b.items():
        w=r.get(k,0)+v*f
        if w:r[k]=w
        elif k in r:del r[k]
    return r
def mul(a,b):
    r={}
    for i,u in a.items():
        for j,v in b.items():r=add(r,{tuple(sorted(i+j)):u*v})
    return r
def scale(a,k):return {i:x*k for i,x in a.items()}

def check(w,ext):
    q=Q(8,9)
    r=[q**(v[1]-v[0]) for v in w]
    s=[q**(v[2]-v[1]) for v in w]
    B=[{(i,):1} for i in range(4)]
    E={(4,):1}
    eq=[]
    H=[mul(b,add(b,{():-1})) for b in B]
    K=[mul(b,add(scale(b,y),E,-1)) for b,y in zip(B,s)]
    for i,j in combinations(range(4),2):
        if r[i]==r[j]:eq.append(add(add(B[i],B[j]),{():-1}))
        if s[i]==s[j]:eq.append(add(scale(add(B[i],B[j]),s[i]),E,-1))
        if not i:
            eq.append(add(scale(H[i],r[j]),H[j],-r[i]))
            eq.append(add(K[i],K[j],-1))
    if ext:
        c=[scale(b,y) for b,y in zip(B,s)]
        L=add(c[0],c[3])
        tails=[mul(a,add(scale(a,q**(z-v[2])),L,-1))
               for a,v,z in zip(c,w,ext)]
        eq.extend(add(x,tails[0],-1) for x in tails[1:])
    def clean(a):
        if not a:return {}
        den=lcm(*(x.denominator for x in a.values()))
        g=gcd(*(int(x*den) for x in a.values()))
        return {i:int(v*den)//g for i,v in a.items()}
    def pivot(a):return max(a,key=lambda t:(len(t),t))
    basis={}
    def red(a):
        while a and (k:=pivot(a)) in basis:
            b=basis[k]
            a=clean(add(scale(a,b[k]),b,-a[k]))
        return a
    for f in sorted(filter(bool,eq),key=lambda v:max(map(len,v))):
        for d in range(5-max(map(len,f))):
            for mon in comb(range(5),d):
                row=red(clean(mul(f,{mon:1})))
                if row:basis[pivot(row)]=row
        if not red({():1}):return 'constant'
        if not red(H[0]):return 'nonzero'
    return 'open'

def run():
    counts=Counter()
    residual=[]
    for w in comb(list(product((0,1),repeat=3)),4):
        if any(max(Counter(v[j]-v[i] for v in w).values())>2
               for i,j in combinations(range(3),2)):continue
        ans=check(w,None)
        counts[ans]+=1
        if ans=='open':residual.append(w)
    count=0
    for w in residual:
        for z in product((0,1),repeat=4):
            if tuple(sorted((v[1],v[2],x) for v,x in zip(w,z))) not in residual:continue
            count+=1
            assert check(w,z)!='open'
    assert sum(counts.values())==43
    print('direct five-variable calculation',dict(counts),'joint extensions ruled out',count)
    # Upper bound on the telescoping weight, all distributions of
    # 15 labels among singleton, two-vertex and three-vertex paths.
    for n,limit in [(15,250),(14,216)]:
        vals=[]
        for i in range(n//3+1):
            for j in range((n-3*i)//2+1):
                h=[-1,0,1]*i+[-1,0]*j+[0]*(n-3*i-2*j)
                vals.append(sum(max(0,1+a-b) for a in h for b in h))
        print(n,'letters, maximum positive sum',max(vals))
        assert max(vals)<=limit
if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    run()
