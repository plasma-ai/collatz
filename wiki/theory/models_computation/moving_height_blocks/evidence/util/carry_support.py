"""Exact sparse carry support and bounded-carry synthetic block plays.

The synthetic play is deliberately not a native orbit.  Every proposed
block lies in a proved gap of its full native carry support.
"""
from functools import lru_cache
from fractions import Fraction
from pathlib import Path

OUT = Path(__file__).resolve().parents[1]/'output'/'construction'
import argparse
import json
import time

from .floor_windows import require


def native_block(y,d=3,c=1):
    n=y
    a=t=C=0
    word=[]
    minimum=y
    while a<y.bit_length() and n!=1:
        minimum=min(minimum,n)
        v=d*n+c
        e=(v&-v).bit_length()-1
        C=d*C+c*(1<<a)
        a+=e
        t+=1
        n=v>>e
        word.append(e)
    require((n<<a)==d**t*y+C,'native identity')
    return dict(y=y,z=n,a=a,t=t,C=C,word=word,minimum=minimum)


def one_extra(t,i,d=3,c=1):
    require(1<=i<=t,'one-extra position')
    value=d**t+(1<<i)*d**(t-i)-(1<<(t+1))
    require(value%(d-2)==0,'integral one-extra carry')
    return c*(value//(d-2))


def one_extra_member(C,t,d=3,c=1):
    """Binary-search the strictly monotone exact one-extra support."""
    value=c*C
    left,right=1,t
    while left<=right:
        mid=(left+right)//2
        candidate=c*one_extra(t,mid,d,c)
        if candidate==value:
            return mid
        if candidate>value:
            left=mid+1
        else:
            right=mid-1
    return None


@lru_cache(maxsize=None)
def support(t,b,d=3,c=1):
    """Exact carries of t valuations with total t+b, by extra-bit grading."""
    require(t>=1 and b>=0,'support domain')
    states={(0,0)}  # consumed extra bits, actual carry
    for i in range(t):
        new=set()
        for used,C in states:
            updated=d*C+c*(1<<(i+used))
            for e in range(b-used+1):
                if i==t-1 and used+e!=b:
                    continue
                new.add((used+e,updated))
        states=new
    return frozenset(C for used,C in states if used==b)


def fake_step(y):
    h=y.bit_length()-1
    k=h//5
    require(h>=720,'synthetic height')
    require((y+1)%(1<<(k+1))==0,'exact native prefix')
    require((1<<(h+1))-y >= 1<<(k+3),'input cap margin')
    t,a=h,h+1
    d3=3**h
    low_neighbor=one_extra(t,k+2)
    high_neighbor=one_extra(t,k+1)
    gap=high_neighbor-low_neighbor
    require(gap==(1<<(k+1))*3**(h-k-2),'exact sparse gap')
    require(gap%3==0,'middle-thirds integral')
    L=low_neighbor+gap//3
    U=low_neighbor+2*(gap//3)
    K=(h+2)//3+3
    M=1<<K
    require((1<<(a+1))*M < U-L,'two grid choices fit inside gap')
    numerator=d3*y+L
    # Least z >= numerator/2^a with z == -1 modulo M.
    z=-(-((numerator+(1<<a)))//((1<<a)*M))*M-1
    if (z+1)&z==0:  # z+1 is a power of two
        z+=M
    C=(z<<a)-d3*y
    require(L<=C<U,'carry is in the strict forbidden interval')
    require(low_neighbor<C<high_neighbor,'complete one-extra support gap')
    require(one_extra_member(C,t) is None,'full native support rejects')
    require(d3<C and 3*C<4*d3,'one < local q < four thirds')
    require(y<z<=d3-2,'integer endpoint cap and expansion')
    require(d3>=4*(1<<a),'homogeneous expansion at least four')
    next_h=z.bit_length()-1
    next_k=next_h//5
    require(K>=next_k+3,'next prefix width')
    require((z+1)%(1<<(next_k+1))==0,'next exact native prefix')
    require((1<<(next_h+1))-z>=1<<(next_k+3),'next cap margin')
    # Exact residual carry envelope after k native valuations all equal to 1.
    prefix_C=3**k-(1<<k)
    residual_num=C-3**(t-k)*prefix_C
    require(residual_num%(1<<k)==0,'native prefix decomposition')
    residual=residual_num>>k
    require(residual%2==1,'exact native prefix leaves odd residual carry')
    m=t-k
    minimum=3**m-(1<<m)
    maximum=3**m+2*3**(m-1)-(1<<(m+1))
    require(minimum<residual<maximum,'exact residual extrema')
    return dict(y=y,z=z,h=h,k=k,t=t,a=a,C=C,K=K,
                lower=low_neighbor,upper=high_neighbor)


def fake_play(h0=720,J=16):
    k=h0//5
    x=(1<<h0)+(1<<(k+1))-1
    y=x
    A=T=C=0
    rows=[]
    started=time.monotonic()
    for j in range(1,J+1):
        r=fake_step(y)
        C=3**r['t']*C+(r['C']<<A)
        A+=r['a']
        T+=r['t']
        y=r['z']
        p3=3**T
        require((y<<A)==p3*x+C,'unchanged original/full cumulative carry')
        require(9*C<16*p3,'uniform q below sixteen ninths')
        require(3*C<T*p3,'floor envelope q < T/3')
        require(y>x,'all proposed boundaries unpaid')
        # The actual retained prefix increases from y_j >= x.
        require(r['y']>=x,'all retained native prefix inputs exceed original')
        # The geometric floor bound is >= T/3 by its binomial expansion.
        if T<3*x:
            require(C*(3*x-T)<=T*x*p3,'rational original-floor window')
        rows.append(dict(j=j,h=r['h'],next_h=y.bit_length()-1,
                         k=r['k'],t=r['t'],a=r['a'],T=T,A=A,
                         full_native_membership=False,
                         q_bound='q < 16/9',elapsed=time.monotonic()-started))
        print('synthetic',j,'h',r['h'],'next',y.bit_length()-1,
              'T',T,'seconds',round(rows[-1]['elapsed'],3),flush=True)
    actual=native_block(x)
    require(actual['z']<x,'first actual block descends for displayed source')
    return dict(h0=h0,J=J,x_hex=hex(x),rows=rows,
                actual_first=dict(t=actual['t'],a=actual['a'],
                                  z_hex=hex(actual['z']),
                                  next_h=actual['z'].bit_length()-1))


def support_tests():
    rows=[]
    for d,c in ((3,1),(3,-1),(5,1)):
        checks=one_checks=0
        for x in range(3,1<<11,2):
            r=native_block(x,d,c)
            b=r['a']-r['t']
            if b<=4:
                require(r['C'] in support(r['t'],b,d,c),'native sparse carry included')
                checks+=1
            if b==1:
                i=r['word'].index(2)+1
                require(one_extra_member(r['C'],r['t'],d,c)==i,'exact position decoded')
                one_checks+=1
        controls=[]
        for x in ({(3,1):[27],(3,-1):[5,17],(5,1):[13,17,27]}[(d,c)]):
            r=native_block(x,d,c)
            b=r['a']-r['t']
            require(r['C'] in support(r['t'],b,d,c),'native control included')
            controls.append(dict(x=x,z=r['z'],t=r['t'],a=r['a'],
                                 defect=b,word=r['word'],C=r['C']))
        rows.append(dict(d=d,c=c,checks=checks,one_extra_checks=one_checks,
                         controls=controls))
    return rows


def parameter_sources(heights=(8,16,32,64,128,256,512,720)):
    """Complete one-extra first-block sources at each listed height."""
    rows=[]
    for h in heights:
        modulus=1<<(h+2)
        inv3=pow(3,-1,modulus)
        inv=1
        found=[]
        longest=None
        for i in range(1,h+1):
            inv=inv*inv3%modulus
            x=(-(1<<i)*inv)%modulus-1
            if not (1<<h)<=x<(1<<(h+1)):
                continue
            r=native_block(x)
            require(r['t']==h and r['a']==h+1,'parametric source counts')
            require(r['C']==one_extra(h,i),'parametric source carry')
            require(r['word']==[1]*(i-1)+[2]+[1]*(h-i),'parametric full word')
            y=x
            first_descent=None
            first_ordinary=None
            for j in range(1,17):
                block=native_block(y)
                if first_ordinary is None and min(block['minimum'],block['z'])<x:
                    first_ordinary=j
                y=block['z']
                if y<x:
                    first_descent=j
                    break
            require(first_descent is not None and first_descent<=5,'finite one-extra source panel D5')
            item=dict(i=i,first_boundary_descent=first_descent,
                      first_ordinary_descent_block=first_ordinary)
            found.append(item)
            if longest is None or first_descent>longest['first_boundary_descent']:
                longest=dict(item,x_hex=hex(x))
        row=dict(h=h,source_count=len(found),sources=found,longest=longest)
        if h%2==0:
            x=(1<<(h+1))-1
            r=native_block(x)
            require(r['t']==h+1 and r['a']==h+2,'remaining one-extra Mersenne case')
            require(r['word']==[1]*h+[2],'complete Mersenne case word')
            y=x
            desc=None
            for j in range(1,17):
                y=native_block(y)['z']
                if y<x:
                    desc=j
                    break
            require(desc is not None and desc<=5,'finite extra Mersenne panel D5')
            row['additional_mersenne_case']=dict(x_hex=hex(x),t=h+1,a=h+2,
                                                  first_boundary_descent=desc)
        rows.append(row)
        print('one-extra family height',h,'sources',len(found),
              'longest',None if longest is None else longest['first_boundary_descent'],flush=True)
    require([r['source_count'] for r in rows]==[1,5,5,16,40,69,121,172],
            'complete one-extra-bit source counts')
    return rows


def main():
    result=dict(support_tests=support_tests(),parameter_sources=parameter_sources(),
                synthetic_play=fake_play())
    (OUT/'carry_support.json').write_text(json.dumps(result,indent=2)+'\n')
