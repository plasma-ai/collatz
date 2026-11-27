"""Counterexample tests of the cofinal full-rank double-root construction.

The universal argument is filed as L4334. This test checks its formulas,
valuation threshold and the two rank mechanisms on exact finite histories.
"""
from collections import Counter
from fractions import Fraction
from functools import reduce
from itertools import combinations
import json
from math import gcd
from pathlib import Path
import sys
from sympy import Matrix

UTIL = Path(__file__).resolve().parents[3] / 'evidence' / 'util'
sys.path.insert(0,str(UTIL))
import arithmetic as ar
import kernels as ker
import lattices as lat


def need(b,s):
    if not b:
        raise AssertionError(s)


def ratval(q):
    q=Fraction(q)
    return ar.v2(q.numerator)-ar.v2(q.denominator)


def coordinates(z,e):
    n=e['a']*z+e['b']
    r=Fraction(e['a'],n)
    v=Fraction(ker.coeff(e,z)[1],n)
    g=v*(2+Fraction(1,e['q']))
    f=-z*r*r+2*r*v
    d=ar.v2(z)
    need(ratval(r)==-e['u'],'r valuation')
    need(ratval(g)==d-e['u'],'g valuation')
    need(ratval(f)==d-2*e['u'],'f valuation')
    return r,g,f


def image_rank(z,bank,H):
    nn=[e['a']*z+e['b'] for e in bank]
    C=lat.independent([[n*n for n in nn],[e['a']*n for e,n in zip(bank,nn)]])
    K,delta,_=ker.kernel_Z(C)
    j=min(e['u']-e['T'] for e in bank)
    R=ker.rows(z,bank,H,j)
    G=[ker.mix(w,R) for w in K]
    det=G[0][0]*G[1][1]-G[0][1]*G[1][0]
    initial=[ker.dot(w,[e['a']**2 for e in bank]) for w in K]
    need(any(initial),'genuine initial functional is proper')
    d1=reduce(gcd,(x for row in G for x in row))
    need(ar.v2(d1)==ar.v2(z),'exact dyadic first Smith invariant')
    lengths=[e['u']-e['T'] for e in bank]
    if lengths.count(min(lengths))==1:
        i=lengths.index(min(lengths))
        W=lambda j,l: bank[j]['a']*nn[l]-bank[l]['a']*nn[j]
        delta_raw=reduce(gcd,(nn[j]*nn[l]*W(j,l) for j,l in combinations(range(4),2)))
        others=[j for j in range(4) if j!=i]
        vand=1
        for j,l in combinations(others,2):
            vand*=W(j,l)
        ei=bank[i]
        expected=abs(z*ker.coeff(ei,z)[1]*(1<<ei['u'])*(2*ei['q']+1)*vand)
        need(expected%delta_raw==0,'full image-index divisibility')
        need(abs(det)==expected//delta_raw,'unique-minimum full image index')
        u=[e['u'] for e in bank]
        nu=(u[1]+u[2]-u[0]) if i==0 else (u[3] if i==3 else u[2])
        need(ar.v2(abs(det))==2*ar.v2(z)+nu,'exact dyadic image index')
    return det


def main():
    stats=Counter()
    fixtures=[]
    real_fixtures=[]
    for z in (10,28,704,77032,63728128,13816528):
        H=ar.history(z,20000)
        E=[e for e in ar.exits(z,H) if e['T']+(e['u']-e['T'])+1<len(H)]
        for i in range(len(E)-3):
            bank=E[i:i+4]
            ks=[e['u']-e['T'] for e in bank]
            if ks.count(min(ks))==1:
                need(image_rank(z,bank,H)!=0,'unique-minimum full rank')
                stats['unique_minimum_banks']+=1
        for k in (1,2,3,4):
            S=[e for e in E if e['u']-e['T']==k]
            for start in range(min(8,len(S)-3)):
                triple=S[start:start+3]
                cols=[coordinates(z,e) for e in triple]
                M=Matrix([[g,r,1] for r,g,f in cols])
                if M.det()==0:
                    stats['collinear_initial_triples']+=1
                    continue
                # f = lambda*g + mu*r + nu for these first three points.
                lam,mu,nu=map(Fraction,M.inv()*Matrix([f for r,g,f in cols]))
                d=ar.v2(z)
                for e in S[start+3:]:
                    r,g,f=coordinates(z,e)
                    if any((d-2*e['u'] >= ratval(co)+vv)
                           for co,vv in ((lam,d-e['u']),(mu,-e['u']),(nu,0)) if co):
                        continue
                    need(f!=lam*g+mu*r+nu,'dyadic off-plane threshold')
                    bank=triple+[e]
                    det=image_rank(z,bank,H)
                    need(det!=0,'forced rank two at common first shift')
                    stats['dyadic_threshold_banks']+=1
                    if len(fixtures)<5:
                        fixtures.append(dict(z=z,k=k,times=[ee['T'] for ee in bank],
                                             us=[ee['u'] for ee in bank],lambda_=lam,mu=mu,nu=nu,
                                             valuations=[ratval(co) if co else None for co in (lam,mu,nu)],
                                             image_determinant=det))
                    break
                # Check the constructive real height threshold when it is
                # applicable. It is sufficient, not necessary for nonzero.
                first,second=triple[:2]
                if second['b']<=0:
                    continue
                r0,g0,_=cols[0]
                r1,g1,_=cols[1]
                intercept=(g0*r1-g1*r0)/(r1-r0)
                bound=max(Fraction(0),-intercept,-g1)
                eps=Fraction(second['b'],second['a']*z+second['b'])
                for e in S[start+2:]:
                    if 2*eps*e['y']<=bound:
                        continue
                    r,g,f=coordinates(z,e)
                    line=g1+(g1-g0)/(r1-r0)*(r-r1)
                    need(g<line,'constructive noncollinearity threshold')
                    stats['real_threshold_banks']+=1
                    if len(real_fixtures)<3:
                        real_fixtures.append(dict(z=z,k=k,times=[first['T'],second['T'],e['T']],
                                                  epsilon=eps,bound=bound,y=e['y']))
                    break
    return dict(stats=stats,rank_fixtures=fixtures,real_fixtures=real_fixtures)



def run():
    return main()
