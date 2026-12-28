"""Exact averages at every eligible numerator for the residual orders."""
from math import gcd
from signK import A
from fourM import load
assert __debug__ and A[0]==15000000
def check(m,s):
    base=10080 if m==12 else 100800
    W=load(f'w{m}-{s}')
    assert len(W)==base//8 and min(W)>=0
    assert all(gcd(i*8+s,m)==1 for i,x in enumerate(W) if x)
    R={p:load(f'r{m}-{s}-{p}') for p in [11,13,17,19,23]}
    falls=load(f'orders-{m}-{s}')
    assert sorted(set(falls))==falls
    tests=0
    scores=[]
    for n in falls:
        if n<2*m:continue
        g=gcd(n,base)
        V=[0]*g
        for i,w in enumerate(W):V[(8*i+s)%g]+=w
        V=V*(n//g)
        for p,v in R.items():
            if n%p==0:V=[x*v[i%p] for i,x in enumerate(V)]
        den=sum(V)
        assert den>0
        rows=[(i,w) for i,w in enumerate(V) if w]
        table=[28000000 if i==0 else A[80000*min(i,n-i)//n] for i in range(n)]
        for x in range(1,n//(2*m)+1):
            if gcd(x,n)>1:continue
            total=sum(w*table[(i*x)%n] for i,w in rows)
            tests+=1
            scores.append((-(-total//den),x,n))
    print(m,s,'tests',tests,'orders',len(falls),'peak',max(scores),'failures',sum(q*9>=7000000 for q,x,n in scores),flush=True)
    assert max(scores)[0]*9<7000000
if __name__=='__main__':
    for m in (4,12):
        for s in (1,3):check(m,s)
    print('PASS')
