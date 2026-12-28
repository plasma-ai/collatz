"""Directed upper envelope for the eight-point search, Python 3.10+."""
import math,sys
from fractions import Fraction as F
Q=40000
S=1000000
J=32
def grid():
    # G's Machin bounds. K > log(9/8)/2, eps > (9/8)*log(9/8)^2/48
    K=F(58892,1000000)
    assert sum((2*K)**j/math.factorial(j) for j in range(7))>F(9,8)
    assert F(326,1000000)>F(9,8)*(2*K)**2/48
    assert min(F(i*(i-1),2)**10*1084**10/(i-1)**17 for i in range(2,9))>=1000**10
    C=(28*S*1084//1000)**10
    R=[[28*S]*(Q//2+1) for j in range(J)]
    for i in range(1,Q//2):
        a=58892*Q
        b=2000000*i
        num=fac=1
        for j in range(12,1,-1):
            fac*=j*b
            num=num*a+fac
        num*=a
        den=fac*b
        yy=(a*100000)**2
        zz=(314159*b)**2
        t,u=(31416*(i+1))**2,(10000*Q)**2
        sd=5040*u**3
        sn=sd-840*t*u**2+42*t*t*u-t**3
        U=yy*(num+2*den)
        V=(yy+zz)*num
        L=J*J*(yy+zz)
        base=U*1000000
        bot=V*L*1000000*sn**2
        for j in range(J):
            top=(base*(L-j*j*zz)+326*V*L)*sd**2
            v=(top*10**10+bot-1)//bot
            # Round h up before raising to 17/10. Float supplies only a guess.
            k=min(28*S,math.ceil((v/1e10)**1.7*(28*S*1084/1000)))
            if k<28*S:
                assert k**10*10**170>=C*v**17
            R[j][i]=k
    for j,L in enumerate(R):
        L[-1]=L[-2]
        for i in range(Q//2-1,-1,-1):L[i]=max(L[i],L[i+1])
        if j:assert all(x<=y for x,y in zip(L,R[j-1]))
    print('integral scaled up',math.ceil(2*sum(R[0][:-1])/Q))
    assert 2*sum(R[0][:-1])<Q*752000
    return R
if __name__=='__main__':
    assert __debug__
    with open("costs.txt","w") as f:
        for row in grid():print(*row,file=f)
