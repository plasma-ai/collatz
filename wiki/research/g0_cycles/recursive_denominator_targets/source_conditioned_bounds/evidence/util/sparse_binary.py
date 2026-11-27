"""Primitive binary cycles with a subexponential native forcing.

Blocks V and W differ by one internal 12 -> 21 swap.  Place W at the
union of two disjoint periodic masks, period 2p on even block positions
and period 2q on odd positions.  The whole quotient has denominator
dividing lcm(X^(2p)-Y^(2p),X^(2q)-Y^(2q)), where X=2^a,Y=3^k.
For V=122,W=212, primitivity has an elementary residue proof.
"""
from pathlib import Path
from fractions import Fraction
from math import comb,gcd,lcm
from itertools import groupby
import json
import sys
HERE = Path(__file__).resolve().parents[1]
ROOT = next(p for p in HERE.parents if (p / "pyproject.toml").is_file())
OUT = HERE / "output"

from audit import numer,need,period,phases,norm_all



def primitive_check(w):
    pi=[0]*len(w)
    for i in range(1,len(w)):
        j=pi[i-1]
        while j and w[i]!=w[j]:
            j=pi[j-1]
        if w[i]==w[j]:j+=1
        pi[i]=j
    least=len(w)-pi[-1]
    return len(w)%least!=0 or least==len(w)


def data(n,base=(1,2,2),swap=0,write_word=False):
    p,q=n,n+1
    d=2*p*q
    v=list(base)
    need(v[swap:swap+2]==[1,2],'swappable pair')
    t=v[:]
    t[swap:swap+2]=[2,1]
    k,a=len(v),sum(v)
    X,Y=2**a,3**k
    need(X>Y,'contracting macro')
    nv,nt=numer(v),numer(t)
    delta=nt-nv
    fp=X**(2*p)-Y**(2*p)
    fq=X**(2*q)-Y**(2*q)
    L=lcm(fp,fq)
    x=Fraction(nv,X-Y)+delta*(Fraction(Y**(2*p-1),fp)+Fraction(X*Y**(2*q-2),fq))
    K,A=k*d,a*d
    D=2**A-3**K
    c=x.denominator
    need(L%c==0 and D%c==0,'complete denominator transport')
    G=D//c
    N=x.numerator*G
    need(gcd(N,D)==G,'exact full gcd')
    total=comb(A-1,K-1)
    b=[int((j%2==0 and (j//2)%p==0) or (j%2==1 and ((j-1)//2)%q==0)) for j in range(d)]
    w=[e for bj in b for e in (t if bj else v)]
    # A linear recurrence in the complete (possibly long) word, independent
    # of the quotient formula, checks every binary letter and full numerator.
    r=s=0
    for e in w:
        need(e in (1,2),'binary source')
        r=3*r+(1<<s)
        s+=e
    need(r==N and s==A,'independent literal numerator')
    # KMP gives the least word period in linear time, without rotating it.
    primitive=primitive_check(w)
    need(primitive,'primitive complete word')
    # Reconstruct all native phases with original forcing; record both
    # the minimum and a small source-phase changed-clock return if present.
    state=x.numerator
    minimum=state
    maximum=state
    first_state=state
    block_states=[]
    for i,e in enumerate(w):
        if i%k==0:block_states.append(state)
        z=3*state+c
        need(z%2**e==0 and (z//2**e)%2==1,'exact native row')
        state=z//2**e
        minimum=min(minimum,state)
        maximum=max(maximum,state)
    need(state==first_state,'complete native closure')
    near=[]
    for j in range(d):
        err=block_states[(j+1)%d]-block_states[j]
        if abs(err)<2*c:
            near.append((j,err))
    # A literal target pair with a common affine boundary chart.
    if k==3:
        tv,tt=[1,1,3],[1,3,1]
        lam=2
        offset=Fraction(-27,5)
    else:
        tv,tt=v[:],t[:]
        need(tv[8:10]==tt[8:10]==[2,2],'disjoint block merge')
        tv[8:10]=tt[8:10]=[1,3]
        lam=1
        offset=Fraction(numer(tv)-nv,X-Y)
    need(numer(tv)==lam*nv+offset*(X-Y),'first exact block identity')
    need(numer(tt)==lam*nt+offset*(X-Y),'second exact block identity')
    target_quotient=lam*x+offset
    target_den=target_quotient.denominator
    target=dict(exact_G=target_den==c,admitted=c%target_den==0,
                quotient=str(target_quotient),block0=tv,block1=tt,
                multiplier=lam,offset=str(offset))
    if target_den==c:
        target_word=[e for bj in b for e in (tt if bj else tv)]
        need(primitive_check(target_word),'target primitive rank')
        ncheck=sh=0
        yy=target_quotient.numerator
        ym=yy
        for e in target_word:
            ncheck=3*ncheck+(1<<sh)
            sh+=e
            zz=3*yy+c
            need(zz%2**e==0 and (zz//2**e)%2==1,'literal target exact row')
            yy=zz//2**e
            need(yy>0,'literal target positivity')
            ym=min(ym,yy)
        need(yy==target_quotient.numerator and sh==A,'target full closure')
        need(ncheck==target_quotient.numerator*G,'target complete numerator')
        need(gcd(ncheck,D)==G,'target exact full gcd')
        target.update(source_rank_counts=[A-K,A-K],
                      target_primitive=True,
                      target_rank_counts=[A-K,sum(e>1 for e in target_word)],
                      minimum_over_c=str(Fraction(ym,c)))
    out=dict(n=n,p=p,q=q,K=K,A=A,primitive=primitive,
             forcing_bits=c.bit_length(),gcd_bits=G.bit_length(),count_bits=total.bit_length(),
             count_less_than_G=total<G,
             G_over_count_floor_bits=(G//total).bit_length(),
             quotient=str(x),native_min_over_c=str(Fraction(minimum,c)),
             native_max_over_c=str(Fraction(maximum,c)),
             near_macro_boundaries=len(near),
             first_near=None if not near else dict(block=near[0][0],error_over_c=str(Fraction(near[0][1],c)),
                                                   counts=[k,a],word=t if b[near[0][0]] else v),target=target)
    if n==2 and k==3:
        out['all_cell_norm']=norm_all(w)
        need(out['all_cell_norm']==0,'primitive noncoprime norm-zero fixture')
    if write_word:out['word']=w
    return out
