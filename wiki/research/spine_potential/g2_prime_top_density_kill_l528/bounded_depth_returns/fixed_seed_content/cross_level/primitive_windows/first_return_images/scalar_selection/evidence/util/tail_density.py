"""Exact controls for dual tails, density signs, and primitive envelopes."""
from fractions import Fraction as F
from pathlib import Path
import json
import sys


def need(ok, text):
    if not ok:
        raise AssertionError(text)


def source(z,L,m=3,sign=1):
    ys=[z]
    ps=[(1,0)]
    product=F(1)
    for t in range(L):
        y=ys[-1]
        a,b=ps[-1]
        if y%2==0:
            yy=m*y//2
            aa,bb=m*a,m*b
        else:
            yy=(y+sign)//2
            aa,bb=a,b+sign*2**t
            product*=F(y+sign,y)
        ys.append(yy)
        ps.append((aa,bb))
        need(F(z)+F(bb,aa)==z*product,'Exact deposit product')
        need(aa*z+bb==2**(t+1)*yy,'One original source')
    C=F(ps[-1][1],ps[-1][0])
    taus=[F(a*C-b,2**t) for t,(a,b) in enumerate(ps)]
    for t in range(L):
        if ys[t]%2==0:
            need(taus[t]==F(2,m)*taus[t+1],'E backward dual')
        else:
            need(taus[t]==2*taus[t+1]+sign,'C backward dual')
    return dict(z=z,L=L,m=m,sign=sign,endpoint=ys[-1],
                C=str(C),min_tau=float(min(taus)),max_tau=float(max(taus)))


def unbounded_pd_dual():
    word=[]
    starts=[]
    for j in range(1,9):
        word.extend('EEC'*2**j)
        starts.append((len(word),j+1))
        word.extend('EE'+'C'*(j+1))
    taus=[F(0)]*(len(word)+1)
    depths=[0]*(len(word)+1)
    for t in range(len(word)-1,-1,-1):
        if word[t]=='E':
            depths[t]=depths[t+1]+1
            taus[t]=F(2,3)*taus[t+1]
        else:
            taus[t]=2*taus[t+1]+1
    need(max(depths)==2,'All E runs at most two')
    out=[]
    for T,k in starts:
        need(depths[T]==2,'Anchor depth two')
        need(all(3*depths[s]-2*(s-T)<=6 for s in range(T,len(word))),
             'Full finite pd cone')
        low=F(4,9)*(2**k-1)
        exact=low+F(2**(k+2),9)*taus[T+k+2]
        need(taus[T]==exact and taus[T]>=low,'Long-C dual lower bound')
        out.append(dict(T=T,C_length=k,lower=str(low),finite_tail=float(taus[T])))
    return dict(length=len(word),E_count=word.count('E'),anchors=out)


def signed_cycles():
    out=[]
    for x in (1,5,17):
        states=[]
        y=x
        while not states or y!=x:
            need(len(states)<40,'Known finite control must close')
            states.append(y)
            y=(3*y-1)//2 if y%2 else y//2
        e=sum(y%2 for y in states)
        need(3**e>2**len(states),'Correct signed cycle inequality')
        out.append(dict(states=states,E_count=e,length=len(states),
                        three_power=3**e,two_power=2**len(states)))
    return out


def primitive_envelope():
    ncase=0
    for z in (2,4,14,28,62,704,4092):
        for N in range(z.bit_length()+1,z.bit_length()+21):
            r=(2**N-z)%(2*z)
            J=min((z-1)*r,(z+1)*(2*z-r))
            need(J>0,'Nonattainment beyond initial dyadic depth')
            expected=F(z*2**N,2**N+J)
            p0=2**N//z
            choices=[p for p in range(max(1,p0-4),p0+5) if p%2]
            actual=max(F(2**N,p+abs(2**N-z*p)) for p in choices)
            need(actual==expected,'Asymmetric bracketing gives exact envelope')
            ncase+=1
    return ncase


out=dict(signed_cycles=signed_cycles(),unbounded_formal_dual=unbounded_pd_dual(),
         envelope_checks=primitive_envelope(),
         source_checks=[source(28,120),source(4,90,3,-1),source(22,200,5,1)])
Path(sys.argv[1]).write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
