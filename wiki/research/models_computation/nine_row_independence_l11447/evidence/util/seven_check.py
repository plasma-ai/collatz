"""Second implementation for H using divisor sums and integer-coordinate extensions."""
from functools import cache
from math import gcd,lcm,comb
from fractions import Fraction as Rat
from itertools import combinations
from collections import Counter
from six_cert import envelope

assert __debug__
E=envelope()
S=3600000000
LIM=73800000
G=100000000
H=2100000000
assert LIM*2000==41*S and S==36*G
assert 2*sum(E[:-1])*36<=(LIM-S*3//1000)*100000
# Trial factorization for the Mobius sums.
@cache
def odd_divisors(n):
    d=[1]
    while n%2==0:n//=2
    i=3
    while i*i<=n:
        if n%i==0:
            d+=[-i*t for t in d]
            while n%i==0:n//=i
        i+=2
    if n!=1:d+=[-n*t for t in d]
    return d

# Check the primitive tail independently from the odd squarefree divisors.
# A progression restricted to units has discrepancy at most len(d)/count.
def primitive_orders():
    for n in range(8,66734):
        if n<=10000:yield n
        else:
            ds=odd_divisors(n)
            cnt=sum((n//abs(i)//gcd(n,8))*(1 if i>0 else -1) for i in ds)
            if cnt<100*len(ds):yield n

@cache
def raw(n,d,c,t):
    # Restriction to one residue, without a primality condition.
    q=range(c,n,d)
    w=36*t
    return sum(min(H,w*E[100000*min(i,n-i)//n]) for i in q),len(q)
@cache
def table(n,d,c,t,prime):
    total,count=raw(n,d,c,t)
    if prime==1:
        # Inclusion-exclusion on all odd prime factors.
        a=b=0
        for j in odd_divisors(n):
            h=abs(j)
            x,y=raw(n//h,d,(c*pow(h,-1,d))%d,t)
            a+=x if j>0 else -x
            b+=y if j>0 else -y
        total,count=9*a*count+11*total*b,20*count*b
    elif prime>1 and n%prime==0:
        x,y=raw(n//prime,d,(c*pow(prime,-1,d))%d,t)
        total-=x
        count-=y
    assert count>0
    return -(-total//count)

def audit(m,a,p):
    b=24 if a==7 else 8
    orders=set(primitive_orders()) if p==1 else {n for n in range(2*m,12001)
        if (n//gcd(n,b))*(p-1 if n%p==0 else 1) <= (400*p if n%p==0 else 200)}
    @cache
    def cost(z,t=1):
        n=z.denominator
        if n not in orders:return t*LIM
        d=gcd(n,b)
        return table(n,d,(z.numerator*a)%d,t,p)
    gaps={}
    for n in orders:
        d=gcd(b,n)
        for j in range(d):
            if gcd(j,d)>1:continue
            v=table(n,d,(a*j)%d,1,p)
            if v>LIM:
                for i in range(j or d,n//(2*m)+1,d):
                    if gcd(i,n)==1:gaps[Rat(i,n)]=v
    # No reflection reduction, no floating point, no primary implementation imports except E.
    Z={(Rat(0),x):v for x,v in gaps.items() if v>=G}
    counts=[]
    for k in range(3,8):
        if not Z:break
        threshold=comb(k,2)*G
        assert max(Z.values())+LIM*(k-1)<threshold
        new={}
        for A,score in Z.items():
            # Generate candidates as signed multiples of a common denominator.
            base=lcm(*(v.denominator for v in A))
            ints=[int(v*base) for v in A]
            candidates=set()
            for h,weight in gaps.items():
                if weight*(k-1)+score<threshold:continue
                den=lcm(base,h.denominator)
                step=h.numerator*(den//h.denominator)
                for i in ints:
                    for v in (i*(den//base)+step,i*(den//base)-step):
                        if v*2*m<=den and (ints[-1]*(den//base)-v)*2*m<=den:
                            candidates.add(Rat(v,den))
            for x in candidates.difference(A):
                if score+sum(cost(abs(x-y)) for y in A)<threshold:continue
                points=sorted(A+(x,))
                key=tuple(v-points[0] for v in points)
                if key in new:continue
                cnt=Counter(j-i for i,j in combinations(key,2))
                u=sum(cost(h,t) for h,t in cnt.items())
                if u>=threshold:new[key]=u
        Z=new
        counts.append((len(Z),sum(all(A[-1]-x==y for x,y in zip(A,reversed(A))) for A in Z)))
    print(m,a,len(gaps),counts)
    assert not Z
    cost.cache_clear()
if __name__=='__main__':
    for m,p in [(4,1),(12,3),(20,5),(28,7),(36,3),(44,11),(52,13),(60,5),(84,7),(100,5),(108,3)]:
        audit(m,7 if m in (60,84) else 1,p)
        if m<=20:audit(m,3,p)
    print('PASS: all signed cases')
