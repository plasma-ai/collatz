"""Exact thresholds, L11447 note E. No external libraries."""
from math import prod
def stages(s):
    assert s>=5
    T={2:4,3:117}
    H={2:2,3:450}
    yield 3,0,115,117
    for k in range(4,s):
        a=2**min(s,2*k-2)-1
        N=a**(k-1)*prod(H[r] for r in range(2,k-1))
        T[k]=(N+1)*T[k-1]
        yield k,N,T[k]-k,T[k]
        if k<=s-3:
            G=T[k]-k
            K=a**(k-1)*prod(H[r] for r in range(2,k))
            H[k]=min(G**k,max(max(0,9-k)**k,K*G**(k-2)))

def digits(x):
    t=(x.bit_length()-1)*30103//100000
    while 10**t>x:t-=1
    while 10**(t+1)<=x:t+=1
    return t+1
def fmt(x):
    return str(x) if digits(x)<=25 else str(digits(x))+' digits'
if __name__=='__main__':
    from flags import bounds
    for s in range(5,11):
        k,N,D,T=list(stages(s))[-1]
        n=(T+2)//2
        assert 2*n-3<T<=2*n-1
        old=(list(bounds(s))[-1][-1]+2)//2
        print('support',s,'old',fmt(old),'new',fmt(n),'D',fmt(D),flush=True)
        if s<=6:print(list(stages(s)),flush=True)
