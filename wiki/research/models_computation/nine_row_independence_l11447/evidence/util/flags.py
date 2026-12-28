"""L11447 note D. Bounds for the column-span argument, exact integer arithmetic."""
from math import comb

def bounds(s):
    if s<4:raise ValueError('s >= 4')
    T={2:9,3:1584}
    yield 3,225,1575,1584
    for k in range(4,s):
        a=2**min(s,2*k-2)-1
        N=a*a
        for r in range(2,k-1):
            G=T[r]-r
            N*=a*(G if r==2 else G**r)
        T[k]=T[k-1]*(N+1)
        yield k,N,T[k]-k,T[k]

def minimum_n(T):
    return (T+2)//2

def fixed_order_bound(s,n,D):
    # Crude bound for a specified R, without using individual gap tests.
    # Skip evaluation for very large D if not needed.
    a=s//4
    return D*(s**s)*(n**a)*(3*D)**s

def digits(x):
    k=(x.bit_length()-1)*30103//100000
    while 10**k>x:k-=1
    while 10**(k+1)<=x:k+=1
    return k+1

def run():
    for s in range(4,10):
        k,N,D,T=list(bounds(s))[-1]
        n=minimum_n(T)
        assert 2*n-3<T<=2*n-1
        print('support',s,'lag digits',digits(D),'threshold n',n if s<=5 else str(digits(n))+' digits')
        if s<=5: print('stages',list(bounds(s)))
    # For a specified R and n above threshold, the upper bound as a
    # fraction of all supports is capped at 1 and vanishes for fixed s.
    s=4
    D=list(bounds(s))[-1][2]
    for n in [10**6,10**12]:
        print('s=4, n',n,'crude fraction cap',min(1,fixed_order_bound(s,n,D)/comb(n,s)))

if __name__=='__main__':run()
