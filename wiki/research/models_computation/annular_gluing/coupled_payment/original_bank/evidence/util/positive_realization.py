"""First tests of a positive-integer realization and native root-guard payment.

All native bodies use one positive odd source for their entire replay. Their
finite bank payments do not establish arbitrary continuation or renewal.
"""
import json
import runpy
import sys
from fractions import Fraction as F
from pathlib import Path
import os

HERE=Path(__file__).resolve().parent
OUT = Path(os.environ["COMPARISON_OUTPUT"])
ASSETS = HERE.parent / "assets"
sys.set_int_max_str_digits(0)
old=runpy.run_path(str(HERE/'native.py'))
root=runpy.run_path(str(HERE/'root_guard.py'))
P,Q,R=243,128,115


def need(x,msg):
    if not x:
        raise AssertionError(msg)


def positive_graph_counts(p,N,joined=False):
    """Either two disjoint cycles, or two loops sharing their base state."""
    if not joined:
        size=2*p+1
        edges=[[] for _ in range(size)]
        for i in range(p):
            edges[i]=[(i+1)%p]
        for i in range(p+1):
            edges[p+i]=[p+(i+1)%(p+1)]
        # The second cycle is observed one edge after its initial state.
        initial=[0]*size; initial[0]=initial[p]=1
        observed=[0,p+1]
    else:
        size=2*p
        edges=[[] for _ in range(size)]
        edges[0]=[1,p]
        for i in range(1,p-1):
            edges[i]=[i+1]
        edges[p-1]=[0]
        for i in range(p,2*p-1):
            edges[i]=[i+1]
        edges[2*p-1]=[0]
        initial=[0]*size; initial[0]=1
        observed=[0]
    state=initial
    seq=[]
    for _ in range(N):
        seq.append(sum(state[i] for i in observed))
        nxt=[0]*size
        for i,outs in enumerate(edges):
            for j in outs:
                nxt[j]+=state[i]
        state=nxt
    return size,seq


def native_payment(p,N):
    e=[int(i%p==0)+int(i%(p+1)==1) for i in range(N)]
    B=[1]*p+[0]+[-1]*p
    A=[1]+[2]*p
    row=root['check_generator'](B,A,e)
    need(row['guard'],'new root-radius guard pays family')
    y=old['native_source'](''.join(map(str,e)))
    ys=old['path'](y,e)
    r=2*p
    U=sum(b*Q**j*P**(r-j) for j,b in enumerate(B))
    V=sum(a*Q**j*P**(r-j) for j,a in enumerate(A))
    D=P*y*U+R*V
    need(D>0 and D%Q**N==0,'positive native dividend')
    H=sum(map(abs,B))
    need(F(Q**N,P**(r+1)*H)<=y+1,'source lower bound')
    m=36*((y+9)//R)-5
    n=m
    for i,e0 in enumerate(e):
        for a in ((1,2,1,1,2) if e0 else (1,1,2,1,2)):
            v=3*n+1
            need((v&-v).bit_length()-1==a,'literal odd valuation')
            n=v>>a
        need(n==36*((ys[i+1]+9)//R)-5,'native dictionary')
    bank=3*(m+5)+12*(m+5).bit_length()+36
    price=m+4+45*N+8*m.bit_length()
    need(price<bank,'single original bank pays finite body')
    # The X-shift transports the existing dividend and its quotient exactly.
    # Use the final ell digits of this same original, never a second source.
    ell=3; L=N-ell
    # D here already matches N digits; test the general transport independently
    # at a prefix L using the unshifted generator and the same original y.
    need(D%Q**L==0,'prefix dividend')
    U2=Q**ell*U; V2=Q**ell*V
    D2=P*y*U2+R*V2
    need(D2==Q**ell*D and D2//Q**N==D//Q**L,'no fresh dividend quotient from X shift')
    T=P*sum(abs(b)*Q**j*P**(r-j) for j,b in enumerate(B))
    B2=[0]*ell+B
    T2=P*sum(abs(b)*Q**j*P**(r+ell-j) for j,b in enumerate(B2))
    need(T2==Q**ell*T and F(Q**N,T2)==F(Q**L,T),'no new weighted source bound from X shift')
    return dict(p=p,N=N,r=r,source_bits=y.bit_length(),least_y=y,original=m,
                B=B,A=A,positive_dividend=True,integer_dividend_quotient=D//Q**N,
                body_price=price,original_bank=bank,root_guard=True)


def main():
    graph=[]
    payments=[]
    for p in (10,20,32):
        N=8*p+4
        s,z=positive_graph_counts(p,p*p+1)
        need(s==2*p+1,'positive realization size')
        need(all(c in (0,1) for c in z[:p*p]) and z[p*p]==2,'delayed graph overlap')
        need(N>=4*s-1 and N<=p*p,'linear graph guard before late overlap')
        _,w=positive_graph_counts(p,4*s,joined=True)
        first=next(i for i,c in enumerate(w) if c>1)
        need(first==2*p+1 and first<4*(2*p)-1,'productive branching gives an early duplicate')
        graph.append(dict(p=p,states=s,N=N,first_nonbinary=p*p,
                          joined_states=2*p,joined_first_nonbinary=first))
        payments.append(native_payment(p,N))
        print('native payment',p,N,payments[-1]['source_bits'],flush=True)
    # The length hypothesis is essential even for a nonnegative recurrence.
    B=[1,-1,-1,-1,-1]
    A=[1,-1,-1,-1]
    e=[1,0,0,0,1,1]
    short=root['check_generator'](B,A,e)
    need(not short['positive'] and not short['root_guard'],'short negative-value example')
    u=F(Q,P)
    value=sum(F(a)*u**j for j,a in enumerate(A))/sum(F(b)*u**j for j,b in enumerate(B))
    # Positive rational orientation does not pay a nonpositive source.
    # The all-one recurrence has the integer fixed source y=-1.
    negative_fixed_U=P-Q
    negative_fixed_V=P
    need(P*(-1)*negative_fixed_U+R*negative_fixed_V==0,'positive-source hypothesis is essential')
    # A changed final digit on one original cannot be paid afresh by shifting
    # the old generator. The old valuation is exactly the prefix valuation.
    p,N=10,84
    e=[int(i%p==0)+int(i%(p+1)==1) for i in range(N)]
    e[-1]=1-e[-1]
    y=old['native_source'](''.join(map(str,e)))
    old['path'](y,e)
    B=[1]*p+[0]+[-1]*p; A=[1]+[2]*p; r=2*p
    U=sum(b*Q**j*P**(r-j) for j,b in enumerate(B))
    V=sum(a*Q**j*P**(r-j) for j,a in enumerate(A))
    D=P*y*U+R*V
    v2=(abs(D)&-abs(D)).bit_length()-1
    need(v2==7*(N-1),'changed final digit gives exact old valuation')
    T=P*sum(abs(b)*Q**j*P**(r-j) for j,b in enumerate(B))
    need(F(Q**N,Q*T)==F(Q**(N-1),T),'changed-tail no-refill price')
    changed=dict(p=p,N=N,least_y=y,word=''.join(map(str,e)),old_v2=v2,
                 new_v2=v2+7,old_T=T,new_T=Q*T,old_D=D,new_D=Q*D)
    result=dict(graph_tests=graph,native_payments=payments,
                short_negative=dict(B=[1,-1,-1,-1,-1],A=[1,-1,-1,-1],
                                    word=[1,0,0,0,1,1],value=str(value)),
                changed_tail_no_refill=changed)
    (OUT/'positive_realization.json').write_text(json.dumps(result,indent=2)+'\n')
    print('short negative generator',result['short_negative'],flush=True)


if __name__=='__main__':
    main()
