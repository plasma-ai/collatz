from fractions import Fraction
def orbit(n0, steps):
    v=[n0]
    for _ in range(steps):
        n=v[-1]; v.append(n//2 if n%2==0 else 3*n+1)
    return v
def v2(x):
    x=abs(x); d=0
    while x%2==0: x//=2; d+=1
    return d
vals=orbit(27,250)
germs=[(1,1),(1,-1),(3,1),(5,-3),(7,5),(17,1)]
cuts=list(range(0,251,4))
tight=[]
for t1 in cuts:
    for t2 in cuts:
        if t1>=t2: continue
        odds=[vals[j] for j in range(t1,t2) if vals[j]%2]
        a=len(odds); e=(t2-t1)-a
        P=Fraction(1)
        for m in odds: P*=1+Fraction(1,3*m)
        for q,r in germs:
            if q*vals[t2]==r: continue
            d2=v2(q*vals[t2]-r)
            lhs=2**(d2+e); rhs=q*3**a*P*vals[t1]+2**e*abs(r)
            assert lhs<=rhs
            if lhs==rhs: tight.append((t1,t2,q,r,vals[t1],vals[t2],a,e,d2))
print("tight instances:",len(tight))
for t in tight[:8]: print(" ",t)
