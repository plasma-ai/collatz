"""Test the three-term bound used for a single adjacent balanced defect."""
from math import gcd
from random import Random


from checks import check


def sd(w,q):
    s,a=0,0
    for k in w:
        s=q*s+(1<<a)
        a+=k
    return s,(1<<a)-q**len(w)


def rotate(w,j):
    j%=len(w)
    return w[j:]+w[:j]


def smooth(v,q):
    sign=1 if v>0 else -1
    v=abs(v)
    check(v>0,'Zero single term')
    a=(v&-v).bit_length()-1
    v>>=a
    b=0
    while v%q==0:
        v//=q;b+=1
    check(v==1,'Not a single smooth term')
    return sign,a,b


def trial(n,t,q,f,e):
    w=tuple((i+1)*n//t-i*n//t for i in range(t))
    z=list(w);z[f]+=e;z[(f+1)%t]-=e;z=tuple(z)
    if min(z)<1:
        return False
    ell=(-pow(n,-1,t))%t
    # The lower and upper mechanical words differ at the cyclic boundary.
    slots=sorted({0,(f+1)%t,(f+1-ell)%t})
    gaps=[((slots[(i+1)%len(slots)]-slots[i])%t,i) for i in range(len(slots))]
    gap,index=max(gaps)
    first=slots[(index+1)%len(slots)]
    cut=(first-1)%t
    wa,wb=rotate(w,cut),rotate(w,ell+cut)
    za,zb=rotate(z,cut),rotate(z,ell+cut)
    swa,delta=sd(wa,q);swb,_=sd(wb,q)
    sza,_=sd(za,q);szb,_=sd(zb,q)
    terms=(swa-swb,sza-swa,swb-szb)
    data=[smooth(v,q) for v in terms]
    amin=min(a for _,a,_ in data);bmin=min(b for _,_,b in data)
    divisor=(1<<amin)*q**bmin
    check((sza-szb)%divisor==0,'Bad common factor')
    hh=(sza-szb)//divisor
    check(hh!=0,'Modified word has unexpected coprime rotational period')
    gg=gcd(sza,delta)
    check(hh%gg==0,'Common divisor fails sparse relation')
    length=t-gap
    check(length<=t-(t+2)//3,'Gap bound')
    check(abs(hh)**t<=24**t*max(q**t,1<<n)**length,'Size bound')
    return True


rng=Random(1076302);count=0
for _ in range(3000):
    t=rng.randint(4,90)
    n=rng.randint(t+1,10*t)
    if gcd(n,t)!=1:
        continue
    q=rng.choice((3,5,9,15,25,27,81,181,243))
    count+=trial(n,t,q,rng.randrange(t),rng.choice((-1,1)))
print('Exact sparse relation, nonzero quotient and size bounds:',count)

# A single adjacent unit transfer destroys the whole repunit cancellation of
# any repeated word. The original base word need not be balanced.
count=0
for _ in range(1000):
    q=rng.choice((3,5,9,15,27,81))
    w0=tuple(rng.randint(1,12) for _ in range(rng.randint(1,8)))
    g=rng.randint(2,8);w=w0*g
    f=rng.randrange(len(w));e=rng.choice((-1,1))
    z=list(w);z[f]+=e;z[(f+1)%len(w)]-=e
    if min(z)<1:
        continue
    x=1<<sum(w0);y=q**len(w0)
    repunit=(x**g-y**g)//(x-y)
    s,_=sd(z,q)
    check(repunit>1 and gcd(s,repunit)==1,'Repetition defect obstruction')
    count+=1
print('Exact repeated-word defect tests:',count)
