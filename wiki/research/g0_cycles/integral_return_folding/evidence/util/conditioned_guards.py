"""Exact phase guards and the complete finite presented-rank trap."""
import json
from fractions import Fraction as F
from itertools import product
from math import gcd
from pathlib import Path


def numerator(w):
    n=0
    for i,e in enumerate(w):
        n=3**e*n+e*2**i
    return n


def minimum(w):
    delta=2**len(w)-3**sum(w)
    ns=[numerator(w[j:]+w[:j]) for j in range(len(w))]
    i=min(range(len(w)),key=lambda j:ns[j])
    return F(ns[i],delta),w[i:]+w[:i]


def check_pair():
    A=(1,1,0);B=(1,1,1,0,0);TA=(0,1,1)
    H=F(69,44),F(-95,44)
    require(compose(H,affine(A))==compose(affine(TA),H), 'A incident equation')
    require(compose(H,affine(B))==compose(affine(B),H), 'B incident equation')
    count=0
    for n in range(1,11):
        for word in product((0,1),repeat=n):
            w=sum((A if t==0 else B for t in word),())
            t=sum((TA if s==0 else B for s in word),())
            require(exits(w)-exits(t)==sum(word[i]==0 and word[(i+1)%n]==1 for i in range(n)), 'cyclic exit formula')
            delta=2**len(w)-3**sum(w)
            require(44*numerator(t)==69*numerator(w)-95*delta,'full conductor identity')
            count+=1
    w=A+3*B;t=TA+3*B
    delta=2**len(w)-3**sum(w)
    require(delta%11==0 and numerator(w)%11==0 and numerator(t)%11!=0,'resonant counterexample')
    print('Nonbinary A/B fold:',count,'exact cyclic words; saving = #AB boundaries')
    print('Resonance AB^3: K,A,Delta,Nsource,Ntarget,g =',sum(w),len(w),delta,numerator(w),numerator(t),gcd(numerator(w),delta))
    descent=[]
    xa=F(numerator(A),2**len(A)-3**sum(A))
    xb=F(numerator(B),2**len(B)-3**sum(B))
    for i in range(len(A)):
        ta=A[i:]+A[:i]
        ya=F(numerator(ta),2**len(A)-3**sum(A))
        for j in range(len(B)):
            tb=B[j:]+B[:j]
            yb=F(numerator(tb),2**len(B)-3**sum(B))
            lam=(ya-yb)/(xa-xb); beta=yb-lam*xb
            require(compose((lam,beta),affine(A))==compose(affine(ta),(lam,beta)), 'all A phase maps')
            require(compose((lam,beta),affine(B))==compose(affine(tb),(lam,beta)), 'all B phase maps')
            # AA and BB preserve one exit per copy, so AB completely
            # determines the mixed-boundary saving of a two-letter word.
            saving=2-exits(ta+tb)
            if saving>0:
                den=lam.denominator*beta.denominator//gcd(lam.denominator,beta.denominator)
                aa=int(lam*den);bb=int(beta*den)
                guard=[x for x in range(11) if (aa*x+bb)%11==0]
                require(den%11==0 and guard==[6], 'every saving phase fold needs residue6')
                descent.append((i,j,str(lam),str(beta),saving))
    print('All strict one-state phase folds:',descent)

    # The two-state lagged form has no dyadic coefficients, but still
    # carries precisely the same residue-six ordinary guard.
    sa=(F(23,33),F(-50,33)); sb=(F(69,11),F(-95,11))
    for s,pre in ((sa,(1,1)),(sb,(0,0))):
        require(emit(s,A)==(sa,pre+(0,)), 'lagged A row')
        require(emit(s,B)==(sb,pre+(1,1,1)), 'lagged B row')
    print('Lagged denominator11 fold: all four rows close, only residue6 is covered')

    # Recompute the bounded-minimum ingredient for the
    # nonsynchronizing completion to the other ten residues.
    from runpy import run_path
    old=run_path(str(Path(__file__).resolve().parents[6]/'wiki/theory/g0_cycles/L2455_rational_fold_residue_constraint/evidence/main.py'))
    cycles=old['census'](11,'P')
    require(cycles==[(55,2,3,(55,77))], 'complete 3x-11 P-period census')
    require(old['residue_periods'](11,'P')=={1,10}, 'missing residue orbit has period10')
    require(old['CHECK'].finish()==0, 'retained census checks')


def least_two_exit(K,A,p):
    delta=2**A-3**K
    require(delta>0 and delta%p==0,'positive resonant cell')
    require((3**K-2**K)%p!=0,'one-exit obstruction')
    candidates={}
    for a in range(1,K):
        for b in range(1,A-K):
            w=(1,)*a+(0,)*b+(1,)*(K-a)+(0,)*(A-K-b)
            if numerator(w)%p:continue
            m,v=minimum(w)
            candidates[v]=m
    require(bool(candidates),'two-exit class nonempty')
    word=min(candidates,key=candidates.get)
    m=candidates[word]
    require(exits(word)==2,'exactly two exits')
    for v,x in candidates.items():require(m<=x,'minimality within complete class')
    data={'K':K,'A':A,'prime':p,'delta':delta,'word':''.join(map(str,word)),
          'minimum':str(m),'gcd':gcd(numerator(word),delta),'cycles':len(candidates)}
    print('Complete two-exit rank trap:',data)
    return data
