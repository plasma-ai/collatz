"""Exact literal prefixes; no seed is used to choose their coefficients."""
from core import H, S
def linear_source(limit):
    cs=[0]*(limit+1);odd=even=0;i=1;pulses={}
    while odd<=limit:
        tm=i.bit_count()%2;depth=6*i+8+tm*i;extra=i//2 if tm else i
        word='O'*depth+'E'*(extra+1)+'OE'*(i-1)+('EO' if tm else 'OE')
        pulses[i]=dict(N=odd+depth,D=depth,extra=extra)
        for ch in word:
            if odd>limit:break
            if ch=='O':odd+=1
            else:cs[odd]+=1<<even;even+=1
        i+=1
    return cs,pulses
def slow_source(limit):
    cs=[0]*(limit+1);pulses={};odd=even=0;i=1
    while odd<=limit:
        d=8+(i+1).bit_length()+i.bit_count()%3;gap=d//3
        extra=d//5 if i.bit_count()%2 else 0
        pulses[i]=dict(N=odd+d,D=d,gap=gap,extra=extra)
        word='O'*d+'E'*(extra+1)+'OE'*gap
        for ch in word:
            if odd>limit:break
            if ch=='O':odd+=1
            else:cs[odd]+=1<<even;even+=1
        i+=1
    return cs,pulses
def coefficients(depth,extra_stage,extra_even,N):
    cs=[0]*(N+1);o=e=0;i=1
    while o<=N:
        word='O'*depth(i)+'E'*(1+(extra_even if i==extra_stage else 0))+'OE'*(i-1)+('EO' if i.bit_count()%2 else 'OE')
        for c in word:
            if o>N:break
            if c=='O':o+=1
            else:cs[o]+=1<<e;e+=1
        i+=1
    return cs

def residue(cs,bits):
    modulus=1<<bits;w=2*pow(3,-1,modulus)%modulus;power=1;ans=0
    for c in cs:
        ans=(ans-c*power)%modulus;power=power*w%modulus
    S.require(len(cs)>bits,'unseen source terms vanish at the certified precision')
    return ans
def cycle_source(x,m,s,N):
    cs=[0]*(N+1);j=e=0;seen=set();states=[]
    while j<=N:
        if len(states)<20:states.append(x)
        if x%2:x=(m*x+s)//2;j+=1
        else:cs[j]+=s*(1<<e);x//=2;e+=1
    return cs,states
