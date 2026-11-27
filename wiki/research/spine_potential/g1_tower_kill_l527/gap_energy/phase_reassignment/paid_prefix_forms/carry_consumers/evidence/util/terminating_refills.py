"""Globally present-dominated refill witnesses with a proved tail to 1.

The small tests materialize at most a few million bits. The general existence
proof uses the explicitly lifted discrete logarithm, not an infinite orbit.
"""
from support import pc, require
import json
import sys
from pathlib import Path
sys.set_int_max_str_digits(0)


def v2(x):
    require(x, 'x')
    return (abs(x)&-abs(x)).bit_length()-1


def discrete_two_three(target,r):
    """2 generates units mod 3^r. Lift one ternary digit of its exponent."""
    T=0 if target%3==1 else 1
    order=2
    modulus=3
    for _ in range(1,r):
        modulus*=3
        hits=[T+a*order for a in range(3) if pow(2,T+a*order,modulus)==target%modulus]
        require(len(hits)==1, 'len(hits)==1')
        T=hits[0];order*=3
    require(pow(2,T,3**r)==target%(3**r), 'pow(2,T,3**r)==target%(3**r)')
    return T,order


def construct(d,n):
    e=d+1
    ds=[d]+[e]*(n+1)
    K=P=C=0
    for a,b in zip(ds,ds[1:]):
        C=3**a*C+(1<<K)
        P+=a;K+=b+1
    modulus=3**(P+e)
    target=(3**e*C*pow(1<<K,-1,modulus)-1)%modulus
    T,order=discrete_two_three(target,P+e)
    while T<=e+2:T+=order
    last=((1<<T)+1)//3**e
    require(3**e*last==(1<<T)+1, '3**e*last==(1<<T)+1')
    source=((last<<K)-C)//3**P
    require(3**P*source+C==last<<K and source>0 and source%2, '3**P*source+C==last<<K and source>0 and source%2')
    banks=[source]
    for a,b in zip(ds,ds[1:]):
        num=3**a*banks[-1]+1
        require(v2(num)==b+1, 'v2(num)==b+1')
        banks.append(num>>(b+1))
    require(banks[-1]==last, 'banks[-1]==last')
    H=lambda u,a:v2((3**a-(1<<(a+1)))*u+1)
    require(H(banks[0],d)==d+1, 'H(banks[0],d)==d+1')
    require(H(banks[1],e)==n*(e+1)+1, 'H(banks[1],e)==n*(e+1)+1')
    require(H(banks[-1],e)==1, 'H(banks[-1],e)==1')
    require(H(banks[0],d+1)==1 and H(banks[1],e+1)==1, 'H(banks[0],d+1)==1 and H(banks[1],e+1)==1')
    times=[0]
    for a in ds[:-1]:times.append(times[-1]+a+1)
    # Anchor scores dominate every subsequent selected anchor. Each odd
    # run's internal score drops by five per letter, and even depths are 0.
    scores=[3*a-2*c for a,c in zip(ds,times)]
    require(all(x>=y for x,y in zip(scores,scores[1:])), 'all(x>=y for x,y in zip(scores,scores[1:]))')
    last_exit=times[-1]+e
    # Thereafter x=2^T, 2^(T-1),...,2,1,2,1,... . All pre-1 depths
    # are zero. The largest later cycle score is at its first 1.
    require(all(score>=3-2*(last_exit+T) for score in scores), 'all(score>=3-2*(last_exit+T) for score in scores)')
    return dict(d=d,e=e,n=n,P=P,K=K,T=T,modulus_exponent=P+e,
                source_bits=source.bit_length(),last_bits=last.bit_length(),
                source=str(source) if T<10000 else None,
                initial_H=H(source,d),refilled_H=H(banks[1],e),
                anchor_scores=scores,global_pd_by_tail=True)
