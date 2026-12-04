"""Exact root exclusion and finite-prefix orientation first tests.

No uniform root exclusion is assumed. Schur recursion uses integer arithmetic;
failure of that sufficient strict certificate is reported, never promoted to
an actual root or a negative value. Finite binary reconstruction is a bounded
test, separate from the theorem proved on the owning claim pages.
"""
import json
import math
import sys
import time
from fractions import Fraction as F
from pathlib import Path
import os
from flint import fmpq, fmpq_poly

HERE=Path(__file__).resolve().parent
OUT = Path(os.environ["COMPARISON_OUTPUT"])
ASSETS = HERE.parent / "assets"
sys.set_int_max_str_digits(0)
P,Q=243,128
PRIME=(1<<61)-1


def need(x,msg):
    if not x:
        raise AssertionError(msg)


def primitive(v):
    g=math.gcd(*v)
    return [t//g for t in v] if g else v


def outside(B,radius=F(4,5)):
    """Certify all denominator roots strictly outside radius by Schur/Rouche."""
    B=list(B)
    while len(B)>1 and B[-1]==0:
        B.pop()
    r=len(B)-1
    need(B[0]!=0,'nonzero denominator constant')
    a,b=radius.numerator,radius.denominator
    # z^r B(radius/z), with denominator cleared.
    C=primitive([B[r-j]*a**(r-j)*b**j for j in range(r+1)])
    history=[]
    while len(C)>1:
        n=len(C)-1
        lo,hi=C[0],C[-1]
        history.append([n,abs(lo)<abs(hi)])
        if abs(lo)>=abs(hi):
            return False,history
        C=primitive([hi*C[j]-lo*C[n-j] for j in range(1,n+1)])
    need(C[0]!=0,'strict Schur recursion leaves nonzero constant')
    return True,history


def bm_exact(s):
    C=[fmpq(1)]; B=[fmpq(1)]; L=0; m=1; prev=fmpq(1)
    for n in range(len(s)):
        delta=sum((C[j]*s[n-j] for j in range(L+1)),fmpq(0))
        if not delta:
            m+=1
            continue
        old=C[:]
        ratio=delta/prev
        C += [fmpq(0)]*max(0,len(B)+m-len(C))
        for j,c in enumerate(B):
            C[j+m]-=ratio*c
        if 2*L<=n:
            L=n+1-L; B=old; prev=delta; m=1
        else:
            m+=1
    C=C[:L+1]
    lcm=math.lcm(*(int(c.denominator) for c in C))
    return [int(c*lcm) for c in C],L


def check_generator(B,A,e):
    N=len(e); r=max(len(B)-1,len(A)-1)
    need(fmpq_poly(A).gcd(fmpq_poly(B)).degree() == 0, 'coprime rational generator')
    for k in range(N):
        need(sum(B[j]*e[k-j] for j in range(min(k,len(B)-1)+1))==
             (A[k] if k<len(A) else 0),'generator prefix')
    u=F(Q,P)
    bu=sum((F(b)*u**j for j,b in enumerate(B)),F(0))
    av=sum((F(a)*u**j for j,a in enumerate(A)),F(0))
    first=next((i for i,e0 in enumerate(e) if e0),None)
    cert,hist=outside(B)
    if first is None:
        return dict(r=r,N=N,root_guard=cert,all_zero=True)
    radius=F(4,5)
    # Norm/value condition number, bounded by a product over denominator roots.
    E=((radius+1)/(radius-u))**r*u**(N-first)/(1-u)
    guard=cert and E<1
    old_fp=F(sum(map(abs,B))*P**r)*u**(N-first)<1-u
    if guard:
        need(bu*av>0,'root-radius orientation')
        actual_error=abs(av/bu-sum(F(e0)*u**k for k,e0 in enumerate(e)))
        need(actual_error<=E*u**first,'certified error')
    return dict(r=r,N=N,first=first,root_guard=cert,positive=bu*av>0,
                guard=guard,old_fp=old_fp,E=str(E),schur=hist)


def screen(order):
    """Enumerate 2r initial bits, then test the unique order-r recurrence.

    Large-prime BM is a filter only. All accepted examples are reconstructed
    over Q. A conservative binary-minor Hadamard bound is below PRIME for the
    tested orders, so the filter cannot lose a rational order-r survivor.
    """
    need((2*order)**order<PRIME,'conservative minor bound for modular filter')
    start=time.monotonic()
    N=4*order+4
    accepted=0; negative=[]; unguarded=[]; signed=0; rational=0
    inverses={1:1}
    s=[]

    def finish(C,L):
        nonlocal accepted,signed,rational
        if L!=order:
            return
        seq=s[:]
        while len(seq)<N:
            z=-sum(C[j]*seq[-j] for j in range(1,L+1))%PRIME
            if z not in (0,1):
                return
            seq.append(z)
        B,r=bm_exact(seq)
        need(r==order,'exact reconstruction order')
        A=[sum(B[j]*seq[k-j] for j in range(k+1)) for k in range(r)]
        row=check_generator(B,A,seq)
        accepted+=1
        signed+=any(b>0 for b in B[1:])
        rational+=B[0]!=1
        if not row['positive']:
            negative.append(dict(B=B,A=A,word=''.join(map(str,seq)),**row))
        if not row['guard']:
            unguarded.append(dict(B=B,A=A,word=''.join(map(str,seq)),**row))

    def visit(C,B,L,m,prev):
        n=len(s)
        if n==2*order:
            finish(C,L)
            return
        for e in (0,1):
            s.append(e)
            delta=sum(C[j]*s[n-j] for j in range(L+1))%PRIME
            if not delta:
                visit(C,B,L,m+1,prev)
            else:
                old=C[:]
                inv=inverses.get(prev)
                if inv is None:
                    inv=pow(prev,-1,PRIME)
                    inverses[prev]=inv
                ratio=delta*inv%PRIME
                new=C+[0]*max(0,len(B)+m-len(C))
                for j,c in enumerate(B):
                    new[j+m]=(new[j+m]-ratio*c)%PRIME
                if 2*L<=n:
                    newL=n+1-L
                    if newL<=order:
                        visit(new,old,newL,1,delta)
                else:
                    visit(new,B,L,m+1,prev)
            s.pop()

    visit([1],[1],0,1,1)
    return dict(order=order,accepted=accepted,signed=signed,rational=rational,
                negative=negative,unguarded=unguarded,seconds=time.monotonic()-start)


def nonnegative_test():
    """Full small coefficient/initial-state check of the 4r continuation lemma."""
    import itertools
    accepted=0
    tested=0
    for r in range(1,5):
        for coeff in itertools.product(range(3),repeat=r):
            for initial in itertools.product((0,1),repeat=r):
                seq=list(initial)
                for k in range(r,4*r):
                    seq.append(sum(coeff[j-1]*seq[k-j] for j in range(1,r+1)))
                    if seq[-1] not in (0,1):
                        break
                tested+=1
                if len(seq)!=4*r or seq[-1] not in (0,1):
                    continue
                accepted+=1
                active=any(seq[r:2*r])
                if active:
                    need(sum(coeff)<=1,'one nonnegative recurrence edge')
                for k in range(4*r,8*r+1):
                    seq.append(sum(coeff[j-1]*seq[k-j] for j in range(1,r+1)))
                    need(seq[-1] in (0,1),'classified nonnegative continuation')
    return dict(tested=tested,accepted=accepted)


def main():
    u=F(Q,P); radius=F(4,5)
    kappa=(1+radius)/(radius-u)
    need(kappa*u**3==F(2097152,2178252)<1,'exact cubic root-guard constant')
    need(u**2/(1-u)==F(16384,27945)<1,'exact tail guard constant')
    need((kappa*u**3)**3*u/(1-u)<1,'boundary N=4r+1 for r>=3')
    for B,expected in [([1,-1],True),([1,-2],False),([1,0,-1],True),
                       ([1,1,-1],False),([5,-6],True),([4,-5],False),([1,2],False)]:
        cert,_=outside(B)
        need(cert==expected,'root certificate calibration')
    families=[]
    for p,N in [(10,84),(20,164),(32,260),(64,516)]:
        B=[1]*p+[0]+[-1]*p
        A=[1]+[2]*p
        e=[int(i%p==0)+int(i%(p+1)==1) for i in range(N)]
        need(max(e)<=1,'delayed-overlap binary prefix')
        row=check_generator(B,A,e)
        need(row['guard'] and not row['old_fp'],'new guard beyond the old height estimate')
        families.append(dict(p=p,**row))
        print('family',{k:v for k,v in families[-1].items() if k not in ('E','schur')},flush=True)
    boundary=[]
    for r in (1,2,3,8,20):
        N=4*r+1
        B=[1]+[0]*(r-1)+[-1]
        A=[0]*r+[1]
        e=[int(i>=r and i%r==0) for i in range(N)]
        row=check_generator(B,A,e)
        need(row['positive'] and (row['guard'] or r<=2),'collapsed boundary including low-order fallback')
        boundary.append(row)
    result=dict(constants=dict(cubic=str(kappa*u**3),prefactor=str(u**2/(1-u))),
                nonnegative=nonnegative_test(),families=families,boundary=boundary,screens=[])
    (OUT/'root_guard.json').write_text(json.dumps(result,indent=2)+'\n')
    for r in (7,8,9,10):
        row=screen(r)
        result['screens'].append(row)
        print('screen',{k:v for k,v in row.items() if k not in ('negative','unguarded')},
              'negative',len(row['negative']),'unguarded',len(row['unguarded']),flush=True)
        (OUT/'root_guard.json').write_text(json.dumps(result,indent=2)+'\n')


if __name__=='__main__':
    main()
