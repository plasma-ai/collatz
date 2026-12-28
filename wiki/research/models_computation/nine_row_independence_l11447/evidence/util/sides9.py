from means9 import make
from math import gcd,comb,lcm
from functools import cache
from fractions import Fraction as F
from itertools import combinations
assert __debug__
A,B=make()
# m, f, side, progression modulus, list of (coefficient,residue), excluded prime or 1, field degree divided by ell
def solve(m,f,side,b,laws,r,L):
    assert b%8==0 and all(gcd(a,b)==1 and ((a%8 in (1,7))==(side==1)) for t,a in laws)
    assert r==1 or (r==7 and b==8)
    P=(L*f)**2
    assert P>=16
    T=694000 if P==25 else 691000 if P==16 else 700000
    q=320 if P==25 else 550 if P==16 else 200
    assert (100-P)*702000+P*307000+100*((28000000+q-1)//q)<=T*100
    mass=sum(t for t,a in laws)
    U=F(10-L*f,10*m*f)
    @cache
    def means(n,c):
        d=gcd(b,n)
        s0=s1=0
        for k,a in laws:
            X=Y=N=0
            for i in range((a*c)%d,n,d):
                if r!=1 and n%r==0 and i%r==0:continue
                t=min(i,n-i)*80000//n
                X+=A[t];Y+=B[t];N+=1
            assert N
            s0+=k*((X+N-1)//N)
            s1+=k*((Y+N-1)//N)
        return s0,s1
    def bound(n):
        d=gcd(b,n)
        return q*d if r==1 or n%r else 2*q*d*r//(r-1)
    @cache
    def cost(h):
        n=h.denominator
        if n>bound(n):return T
        X,Y=means(n,h.numerator%gcd(b,n))
        p=F(P,100)+(m*f*h)**2
        v=(X+(Y-X)*p)/mass
        return -(-v.numerator//v.denominator)
    W={}
    for n in range(2,1+(q*b if r==1 else 2*q*b*r//(r-1))):
        if n>bound(n):continue
        d=gcd(b,n)
        for j in range(1,min(d,int(U*n))+1):
            if gcd(j,d)>1:continue
            X,Y=means(n,j%d)
            if X*(100-P)+Y*P<=mass*T*100:continue
            for i in range(j,int(U*n)+1,d):
                if gcd(i,n)==1 and cost(F(i,n))>T:W[F(i,n)]=cost(F(i,n))
    high=sorted(W,key=W.get,reverse=True)
    R={(F(0),x):v for x,v in W.items() if v*36>=28000000}
    print("class",m,f,side,"pool",len(W),"pairs",len(R),"top",[(str(z),W[z]) for z in high[:3]],flush=True)
    for k in range(3,10):
        if not R:break
        goal=(comb(k,2)*28000000+35)//36
        slack=goal-max(R.values())-(k-1)*T
        Z={}
        assert slack>0
        for a,v in R.items():
            for h in high:
                if W[h]*(k-1)+v<goal:break
                for y in a:
                    for x in (y+h,y-h):
                        if x in a or x>U or x<a[-1]-U:continue
                        w=v+sum(cost(abs(x-t)) for t in a)
                        if w>=goal:
                            z=sorted(a+(x,))
                            key=min(tuple(i-z[0] for i in z),tuple(z[-1]-i for i in z[::-1]))
                            Z[key]=w
        R=Z
        print(k,len(R),slack,max(R.values(),default=0),flush=True)

    assert not R
if __name__=="__main__":
 for s in (1,-1):
    solve(4,5,s,8,[(1,1 if s==1 else 3)],1,1)
    solve(28,1,s,8,[(1,1 if s==1 else 3)],7,6)
    # The (36,1) and (12,3) cases have identical bounds and admissible rotation classes.
    solve(36,1,s,24,[(1,1),(3,7)] if s==1 else [(1,5),(1,11)],1,6)
    solve(20,1,s,40,[(3,1),(7,7),(5,9),(5,17)] if s==1 else [(4,3),(5,11),(4,13),(7,19)],1,4)
 print("PASS exceptional cases f*phi(m)/2 >= 4")
