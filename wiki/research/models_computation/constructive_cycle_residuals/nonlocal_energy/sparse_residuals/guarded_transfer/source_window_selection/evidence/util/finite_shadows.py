"""Coupled ordinary segments inside complete positive rational sources."""
from pathlib import Path
import json
import time
import gmpy2
from gmpy2 import mpz, mpq
from util.source import need, source_seed, stream
from util.windows import windows, residue


def example(H):
    n=(1<<(H+1))-1
    need(n%3!=0,'incoming source must be prime to three')
    K=4*n
    while True:
        p=mpz(3)**K;A=int(p.bit_length());two=mpz(1)<<A
        if 8*two>=9*p and 4*two<=5*p:break
        K+=1
    D=two-p;U=mpq(K*two,3*D);theta=1
    while theta<=U:theta*=2
    B=0;mod=mpz(1)<<(H+1)
    while mod<theta:B+=1;mod*=3
    B+=4
    mod*=81
    x=n;rev=[];ancestors=[x]
    for j in range(B):
        for e in (2,3,4,5,6,7):
            z=(1<<e)*x-1
            if z%3==0 and (z//3)%3:
                break
        else:raise ArithmeticError('no positive predecessor')
        x=z//3;need(x>=n and x%2,'incoming ordinary height')
        rev.append(e);ancestors.append(x)
    suffix=list(reversed(rev));S=sum(suffix)
    v=A-K-S+B;u=K-v-B
    need(v>=0 and u>max(H+1,5) and u+1>=theta.bit_length(),'length feasibility')
    w=[1]*u+[2]*v+suffix
    need(sum(w[j]==1 and w[j-1]!=1 for j in range(K))==1,'primitive one-run word')
    DD,N=source_seed(w);need(DD==D and len(w)==K and sum(w)==A,'original source')
    E=0;power=1
    for j,e in enumerate(w[:-1],1):
        E+=e;power*=3
        need(power>(mpz(1)<<E),'unique record profile')
    need(N>3*D,'positive source minimum')
    need(N!=n*D,'source equals finite ordinary candidate')
    fw,bw=windows(w,0,max(H,B))
    eligible=0;lower=mpq(0)
    lows=[]
    for b,(Es,cs) in enumerate(bw):
        if b:
            den=(mpz(1)<<Es)-mpz(3)**b
            need(den>0,'incoming contraction')
            lower=max(lower,mpq(cs,den))
        lows.append(lower)
    for f in range(H+1):
        Ef,cf=fw[f]
        for b in range(B+1):
            Es,cs=bw[b];M=(mpz(1)<<(Ef+1))*mpz(3)**b
            if M<theta:continue
            r=residue(Ef,cf,Es,cs,f,b)
            need(r==n and lows[b]<=n<theta,'joint pool did not retain candidate')
            need((N-D*r)%M==0,'source-coupled mixed residue')
            eligible+=1
    need(eligible>0,'vacuous window pool')
    # The entire source still has a cheap full-block residual.
    # The first maximal block consists of u ones followed by the first 2.
    need(v>0,'first maximal block')
    Q=N+D;need(Q%(mpz(1)<<(u+1))==0,'actual quotient numerator')
    Q>>=u+1
    need(0<Q<D and Q%2,'full-block strict repair')
    unit_next=(3*N+D)//2
    residual=-3*N+2*unit_next-Q
    need(residual==D-Q and 0<residual<D,'literal mass-six repair')
    row=dict(H=H,B=B,n=n,K=K,A=A,ones=u,twos=v,suffix=suffix,ancestors=ancestors,
        theta=theta,x_min=float(mpq(N,D)),eligible_pool=eligible,all_candidates=n,
        minimum_gt_three=True,primitive=True,unique_record=True,
        full_block_residual_mass=6,quotient_start=0,quotient_block_length=u+1,
        literal_band='0 < 1 - q_0 < 1',original_D_bits=int(D).bit_length(),
        quotient_numerator_bits=int(Q).bit_length())
    print(json.dumps(row),flush=True)
    return row
