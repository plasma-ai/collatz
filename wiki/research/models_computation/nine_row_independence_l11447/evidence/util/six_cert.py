"""L11447 G. Exact certificate for the Fourier comparison. Python 3.10+."""
from math import gcd,lcm,prod
from fractions import Fraction as F
from itertools import combinations

B=10**8
Q=100000
CAP=6*B//10
TARGET=B//25
TAIL=24*B//1000
assert __debug__
def envelope():
    # Each grid cell uses left endpoint for the model, right for sinc loss.
    pi=F(314159,100000)
    K=F(60661,10**6)
    assert (1+K)**2>F(9,8)
    # Machin with alternating series. 16 terms gives a lower bound.
    at=lambda d,n:sum(F((-1)**j,(2*j+1)*d**(2*j+1)) for j in range(n))
    assert pi<16*at(5,16)-4*at(239,17)<16*at(5,17)-4*at(239,16)<F(31416,10000)
    # exp(u)-1 >= sum(u^j/j!, j=1..12). u=K/(2*x)
    E=[CAP]
    for i in range(1,Q//2):
        a,b=60661,20*i
        # Horner for 12!*b^12 times Taylor polynomial
        num=1
        fac=1
        for j in range(12,1,-1):
            fac*=j*b
            num=num*a+fac
        num*=a
        den=fac*b
        # y=K/(2*pi*x) = (a/b)/pi
        yy=(a*100000)**2
        t,u=(31416*(i+1))**2,(10000*Q)**2
        sincden=5040*u**3
        sincnum=sincden-840*t*u**2+42*t*t*u-t**3
        hi=yy*(num+2*den)*sincden**2
        lo=(yy+(314159*b)**2)*num*sincnum**2
        E.append(min(CAP,(hi*hi*B+lo*lo-1)//(lo*lo)))
    for i in range(len(E)-2,-1,-1):
        E[i]=max(E[i],E[i+1])
    E.append(E[-1])
    print("integral upper (units 1e-8)",(2*sum(E[:-1])+Q-1)//Q)
    assert 2*sum(E[:-1])*1000<18*B*Q
    return E

def costs(E):
    # Averages at all exceptional orders for the discrepancy estimate.
    primes=[2,3,5,7,11,13,17]
    assert prod(p-1 for p in primes)>=200*128
    N=200*64*prod(primes[:-1])//prod(p-1 for p in primes[:-1])
    phi=list(range(N+1))
    div=[1]*(N+1)
    for j in range(2,N+1):
        if phi[j]==j:
            for i in range(j,N+1,j):
                phi[i]-=phi[i]//j
                div[i]*=2
    C={}
    P={}
    checked=0
    for n in range(2,N+1):
        if phi[n]>=200*div[n]:continue
        checked+=1
        plus=minus=0
        for k in range(1,n//2+1):
            if gcd(n,k)>1:continue
            if k%8 in (1,7):plus+=E[k*Q//n]
            else:minus+=E[k*Q//n]
        ordinary=2*(plus+minus) if n>2 else plus+minus
        vals=[ordinary] if n%8 else [ordinary,4*plus,4*minus]
        P[n]=tuple((x+phi[n]-1)//phi[n] for x in vals)
        C[n]=max(P[n])
    print("sieve",N,"checked",checked,"ordinary max",max((v[0],n) for n,v in P.items()))
    print("above tail",sum(c>TAIL for c in C.values()),"above 4%",[(n,C[n]) for n in C if C[n]>=TARGET])
    print("120 and 240",P[120],P[240])
    return C,P



def tri(x,y,z):
    return (lcm(x,y)==lcm(x,z)==lcm(y,z)
            and not(x%2==0 and x&-x==y&-y==z&-z))

def extend(edges,n,C):
    # One new vertex. Edges listed in lexicographic order of old pairs.
    W=lambda t:C.get(t,TAIL)
    h=lcm(*edges)
    S=sum(map(W,edges))
    need=TARGET*n*(n+1)//2-S
    assert need>n*TAIL
    for L in sorted({lcm(h,t) for t,w in C.items() if n*w>=need}):
        candidates=[t for t in range(2,L+1) if L%t==0 and lcm(t,h)==L]
        candidates.sort(key=W,reverse=True)
        E=dict(zip(combinations(range(n),2),edges))
        def go(A,left):
            i=len(A)
            if i==n:
                assert left<=0
                yield tuple(A)
                return
            for t in candidates:
                if W(t)+(n-i-1)*W(candidates[0])<left:break
                if all(tri(E[j,i],u,t) for j,u in enumerate(A)):
                    yield from go(A+[t],left-W(t))
        yield from go([],need)

def finish(C,P):
    from itertools import combinations_with_replacement
    T=TARGET
    assert max(v[0] for v in P.values())<T
    W=lambda n:C.get(n,TAIL)
    assert 2*max(C.values())+TAIL<3*T
    triples=[t for t in combinations_with_replacement(sorted(n for n in C if W(n)>TAIL),3)
             if sum(map(W,t))>=3*T and tri(*t)]
    print("triangles",triples)
    sets=set()
    for a,b,c in triples:
        for x,y,z in extend((a,b,c),3,C):
            E=(a,b,x,c,y,z)
            sets.add(E)
    print("four sets",len(sets))
    for E in sorted(sets):
        w=sum(map(W,E))
        if sorted(E)==[120]*2+[240]*4:
            # Four cross edges cannot all be on the larger character side.
            assert E[0]==E[5]==120 or E[1]==E[4]==120 or E[2]==E[3]==120
            assert P[240][1]==W(240)
            w=w-W(240)+P[240][2]
            print(E,"after character",w)
            assert w<6*T
        else:
            five=list(extend(E,4,C))
            print(E,"weight",w,"extensions",len(five))
            assert not five
    print("PASS: every five-point mean < 1/25")
if __name__=="__main__":
    C,P=costs(envelope())
    finish(C,P)
    assert all(36*v[0]<B and (len(v)==1 or 36*v[2]<B) for v in P.values())
    print("seven dangerous orders",[n for n in C if 36*C[n]>=B])
