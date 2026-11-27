"""Ordered tight-excursion factorization and exact integer renewal tests."""
from collections import defaultdict
from fractions import Fraction as F

from .common import orbit, sigma_only


from .checks import need


def coefficients(H):
    pow3=[3**a for a in range(H+1)]
    row={0:1}; A=[1]
    for h in range(1,H+1):
        nxt=defaultdict(int)
        for a,count in row.items():
            for bit in (0,1):
                if pow3[a+bit]>=2**h:
                    nxt[a+bit]+=count
        row=nxt;A.append(sum(row.values()))
    T=[0]*(H+1)
    for h in range(1,H+1):
        T[h]=A[h]-sum(T[l]*A[h-l] for l in range(1,h))
        need(T[h]>=0,('negative T',h))
    return A,T


def tight_times(xs, os, H, a=3):
    best=None;ans=[]
    for u in range(1,H+1):
        lam=F(a**os[u],2**u)
        if lam<1:
            break
        if best is None or lam<best:
            ans.append(u);best=lam
    return ans


def run():
    H=400
    A,T=coefficients(H)
    # Independent brute enumeration of the first 15 tight-word counts.
    for L in range(1,16):
        count=0
        for word in range(2**L):
            o=0; vals=[]
            for u in range(L):
                o+=(word>>u)&1
                vals.append(F(3**o,2**(u+1)))
            if vals[-1]>1 and all(v>vals[-1] for v in vals[:-1]):
                count+=1
        need(count==T[L],('enumeration',L,count,T[L]))
    for h in (22,55,100,200,400):
        mean=sum((F(A[j],2**j) for j in range(h+1)),F(0))
        mass=sum((F(T[j],2**j) for j in range(1,h+1)),F(0))
        print({'fair_H':h,'survival_mean_partial':float(mean),'tight_mass_partial':float(mass),
               'one_minus_inverse_mean':float(1-1/mean)})
    print('Tight-word counts through 22:',[(l,T[l]) for l in range(1,23) if T[l]])
    print('Exact fixed-source renewal: a_m(H)=sum_{l tight at m} a_T^l(m)(H-l)')
    for m in (27,31,703,10087,63728127):
        s=sigma_only(m,10000)
        xs,os,_,_,_=orbit(m,s)
        times=tight_times(xs,os,s)
        children=[(u,xs[u],sigma_only(xs[u],10000)) for u in times]
        need(s==1+sum(v[2] for v in children),(m,s,children,'lifetime'))
        for h in range(s+2):
            rhs=sum(u<=h and child_sigma>h-u for u,x,child_sigma in children)
            need(int(s>h)==int(h==0)+rhs,(m,h,'renewal'))
        print({'m':m,'sigma':s,'children':children,'sum_sigma_children':sum(v[2] for v in children)})
    print('Nonanticipating-link test, m=27')
    xs,os,_,_,_=orbit(27,3)
    for h in (1,2,3):
        vals=[F(3**os[u],2**u) for u in range(h+1)]
        first=min(range(1,h+1),key=lambda u:vals[u])
        print({'horizon':h,'first_tight_factor_length':first,'endpoint':xs[first]})
    print('3x-1 integer control: tight loop 5 -> 5 at L=3')
    xs,os,_,_,_=orbit(5,12,a=3,c=-1)
    times=tight_times(xs,os,12)
    need(3 in times and xs[3]==5,'minus cycle')
    print({'m':5,'tight_times_to12':times,'endpoints':[xs[u] for u in times]})
