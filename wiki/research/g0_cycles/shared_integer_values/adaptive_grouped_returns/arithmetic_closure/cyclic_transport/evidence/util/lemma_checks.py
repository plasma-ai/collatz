"""Exact checks of the repaired consumers and the named constant-descent test."""
from shared import ROOT, OUT
from collections import Counter
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import json
import sys
HERE=Path(__file__).resolve().parent
from mixing_test_lib import rho as rho3,physical_word,mix


def need(ok,label):
    if not ok:
        raise ArithmeticError(label)


def log_interval(x,terms=110):
    t=F(x-1,x+1)
    low=2*sum(t**(2*j+1)/F(2*j+1) for j in range(terms))
    tail=2*t**(2*terms+1)/((2*terms+1)*(1-t*t))
    return low,low+tail


def logarithm_test():
    l2,h2=log_interval(2);l3,h3=log_interval(3)
    bound=F(645,83835)
    ans=[]
    for N in range(23,41):
        closest=None;survivors=[]
        for A in range(3*N):
            if (A-8*N)%21:
                continue
            k,e=4*N+A,8*N+A
            lo,hi=e*l2-k*h3,e*h2-k*l3
            need(lo*hi>0,'enclosure decides sign')
            if hi<0:
                continue
            if closest is None or hi<closest[0]:
                closest=(hi,A)
            if lo<N*bound:
                survivors.append(A)
        need(not survivors,'all resonant counts23..40 excluded by necessary ordinary minimum')
        ans.append(dict(N=N,closest_A=closest[1],lambda_upper=str(closest[0]),
                        bound=str(N*bound),survivors=survivors))
    # The actual N61 counts are a surviving numerical comparison, not a cycle.
    lo,hi=661*l2-417*h3,661*h2-417*l3
    need(0<lo<hi<61*bound,'N61 counts survive this bound')
    # Changed-forcing constant-descent control: 3x+59, word1^5 5, start133.
    c,w,N,k,e=59,133,1,6,10
    lo,hi=e*l2-k*h3,e*h2-k*l3
    need(0<lo<hi<F(15*c*N,16*w+c),'native offset59 cycle survives')
    return dict(rows=ans,surviving_counts=[61,173,417,661],offset59_survives=True)


def square_absorption():
    es=physical_word([0,1,3]);m=len(es);E=sum(es);D=2**E-3**m
    rot=es[3:]+es[:3];shift=18;r=F(9,17)
    f=mix([],rot[:shift],rot[shift:],r)
    need(isinstance(f,list) and f[:16]*2==f,'retained square construction')
    h=f[:16];Dh=2**sum(h)-3**len(h)
    need(gcd(17,D)==17 and gcd(17,Dh)==1,'root payment absorbs the17 obstruction')
    need(F(rho3(h),Dh)==r*F(rho3(rot),D)+(1-r)*F(rho3(rot[shift:]+rot[:shift]),D),
         'exact square fixed point')
    return dict(source_word=es,phases=[3,21],ratio=str(r),root=h,
                full_gcd=17,root_gcd=1,root_D=str(Dh))


def rho(word,a):
    c=S=0
    for e in word:
        c=a*c+(1<<S);S+=e
    return c


def decode(c,m,E,a):
    out=[]
    while m>1:
        d=c-a**(m-1)
        if d<=0:
            return None
        e=(d&-d).bit_length()-1
        if e<1 or e>E-m+1:
            return None
        out.append(e);c=d>>e;E-=e;m-=1
    return out+[E] if c==1 and m==1 and E>=1 else None


def orbit(a,c,x):
    start=x;xs=[];es=[]
    for _ in range(1000):
        xs.append(x);v=a*x+c
        need(v>0,'positive native image')
        e=(v&-v).bit_length()-1
        need(e>=1,'native odd point')
        es.append(e);x=v>>e
        if x==start:
            return xs,es
    raise ArithmeticError('control did not close')


def controls():
    answer=[]
    for a,c,x in [(3,-1,5),(3,-1,17),(5,1,13),(5,1,17),(3,5,19),
                  (3,5,23),(3,5,187),(3,59,133),(3,59,217),(3,47,65),(3,1,1)]:
        xs,es=orbit(a,c,x);m=len(es);E=sum(es);D=2**E-a**m
        stats=Counter()
        for i in range(m):
            rot=es[i:]+es[:i]
            for t in range(1,m):
                U,V=rot[:t],rot[t:]
                u=F(a**len(U),2**sum(U));v=F(a**len(V),2**sum(V))
                b=F(rho(U,a),2**sum(U));d=F(rho(V,a),2**sum(V))
                if u==v:
                    continue
                for l in range(1,m):
                    for s in range(l,l+E-m+1):
                        q=F(a**l,2**s);r=(q-u)/(v-u)
                        if r in (0,1):
                            continue
                        jq=(r*d+(1-r)*b)*2**s
                        hp=(r*v*b+(1-r)*u*d)/q*2**(E-s)
                        if jq.denominator!=1 or hp.denominator!=1:
                            continue
                        Q,P=decode(int(jq),l,s,a),decode(int(hp),m-l,E-s,a)
                        if Q is None or P is None:
                            continue
                        f=P+Q;z=r*xs[i]+(1-r)*xs[(i+t)%m]
                        need(z==F(c*rho(f,a),D) and z>0,'signed literal target remains positive')
                        root=next(f[:j] for j in range(1,m+1) if m%j==0 and f[:j]*(m//j)==f)
                        Dh=2**sum(root)-a**len(root)
                        if gcd(r.denominator,Dh)!=1:
                            continue
                        need(z.denominator==1,'native root admission')
                        ys,ge=orbit(a,c,int(z))
                        need(len(root)%len(ge)==0,'actual recurrent target under same forcing')
                        stats['admitted']+=1;stats['signed']+=not 0<r<1
                        stats['proper_power']+=len(root)<m
        answer.append(dict(multiplier=a,forcing=c,start=x,word=es,counts=dict(stats)))
        print('native',a,c,x,dict(stats),flush=True)
    return answer


if __name__=='__main__':
    ans=dict(logarithm_test=logarithm_test(),square_absorption=square_absorption(),controls=controls())
    (OUT/'lemma_checks.json').write_text(json.dumps(ans,indent=2))
    print('consumer checks and logarithm test pass',flush=True)
