"""Test removable binomial factors only when the full D divides the raw norm.

The tree search is exact for alpha^a +/-1, 1<=a<K, whose evaluation at
the matched root is a unit modulo D and whose norm has prime-to-six
part greater than one. Coprimality of the norm with D is NOT required.
Each accepted division
strictly lowers the positive norm core. A state cap fails loudly.
"""
from collections import deque
from math import gcd
import json
import sys
import time
import flint
from common import *
from member_tests import canonical,core,norm
from target_cells import minimum_numerator,slot_profile
from structural_checks import t_mod


def mul(a,b,k):
    out=[0]*k
    for i,x in enumerate(a):
        if not x:continue
        for j,y in enumerate(b):
            if not y:continue
            q,r=divmod(i+j,k);out[r]+=x*y*2**q
    return out


def divisors(k,e,D):
    out=[]
    t=t_mod(k,e,D)
    for a in range(1,k):
        g=gcd(a,k);length=k//g
        for sign in [-1,1]:
            den=2**(a//g)-(-sign)**length
            N=abs(den)**g
            if core(N)<=1 or gcd(pow(t,a,D)+sign,D)>1:continue
            inv=[0]*k
            for i in range(length):
                q,r=divmod(a*i,k)
                inv[r]+=(-sign)**(length-1-i)*2**q
            out.append((a,sign,den,inv,core(N)))
    return out


def divide(v,div,k):
    a,sign,den,inv,_=div
    p=mul(v,inv,k)
    if any(x%den for x in p):return None
    q=tuple(x//den for x in p)
    pi=[0]*k;pi[0]=sign;pi[a]=1
    if mul(q,pi,k)!=list(v):raise RuntimeError("quotient identity")
    return q


def best_division(v,k,e,D,modulus):
    ds=divisors(k,e,D);start=tuple(v);n=norm(start,modulus)
    queue=deque([(start,n,[])])
    seen={start};best=(n,start,[])
    while queue:
        v,n,path=queue.popleft()
        for div in ds:
            q=divide(v,div,k)
            if q is None or q in seen:continue
            nn=norm(q,modulus)
            if nn<=0 or nn*div[-1]!=n:raise RuntimeError("norm multiplicativity")
            seen.add(q);newpath=path+[(div[0],div[1])]
            if nn<best[0]:best=(nn,q,newpath)
            if nn<D:return dict(norm=nn,polynomial=q,divisors=newpath,states=len(seen))
            queue.append((q,nn,newpath))
            if len(seen)>10000:raise RuntimeError("divisor search state cap")
    return dict(norm=best[0],polynomial=best[1],divisors=best[2],states=len(seen))


def run(k,e):
    if gcd(k,e)!=1 or 2**e<3**k:raise ValueError("positive coprime cell only")
    D=2**e-3**k;f=flint.fmpz_poly([-2]+[0]*(k-1)+[1])
    count=0;eligible=0;branches=[];start=time.monotonic()
    for w in capped_words(k,e):
        count+=1;C=word_data(w)[4]
        if minimum_numerator(w,C,D)<5*D:continue
        eligible+=1;v=canonical(w);N=norm(v,f)
        if N%D==0:
            branches.append(dict(word=w,profile=slot_profile(w),G=gcd(C,D),norm=N,
                                 best=best_division(v,k,e,D,f)))
    return dict(K=k,E=e,D=D,words=count,eligible=eligible,branches=branches,
                seconds=round(time.monotonic()-start,3))


if __name__=='__main__':
    for pair in sys.argv[1:]:
        k,e=map(int,pair.split(','))
        print(json.dumps(run(k,e)),flush=True)
