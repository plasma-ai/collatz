"""Check the fixed small repeated-cost witness and its failed literal windows."""
from fractions import Fraction as Q
import json
from math import gcd
from pathlib import Path
from .common import affine, need


def cycle(word):
    A,B,C = affine(word)
    D = B-A
    need(D > 0, 'positive rational cycle')
    ns = [C]
    for e in word:
        z,r = divmod(3*ns[-1]+D,1 << e)
        need(r == 0 and z % 2, 'exact rational row and odd numerator')
        ns.append(z)
    need(ns[-1] == C, 'rational closure')
    return D, ns[:-1]


def flat_test(word):
    k,E = len(word),sum(word)
    rho = Q(3**k,1 << E)
    H = Q(k,3)/(1-rho)
    t = 1
    while 1 << (t-1) < H:
        t += 1
    u = [Q(1)]
    for e in word:
        u.append(u[-1]*Q(3,1 << e))
    r = min(range(k),key=lambda i:u[i])
    w = word[r:]+word[:r]
    gain = [Q(1)]
    for e in (w*((k+t+k-1)//k))[:k+t]:
        gain.append(gain[-1]*Q(3,1 << e))
    C = Q(2*9**t,3*(H-1))
    exposure = max(gain[i+t]/C for i in range(k))
    return dict(H=H,t=t,r=r,rho=rho,exposure=exposure,all_steep=exposure*rho>1)


def all_repeat_bounds(word,D,ns):
    """All base lengths, even imprimitive, and all starting phases.

    For each base length test its maximal repetition count within one cycle;
    smaller counts have weaker bounds at that same source.
    """
    k = len(word)
    ext = word*2
    count=0
    worst=Q(0)
    arg=None
    for i in range(k):
        A=B=1
        C=0
        for ell in range(1,k//2+1):
            e=ext[i+ell-1]
            A*=3
            C=3*C+B
            B <<= e
            if A<=B or ext[i:i+ell]!=ext[i+ell:i+2*ell]:
                continue
            j=2
            while (j+1)*ell<=k and ext[i:i+ell]==ext[i+j*ell:i+(j+1)*ell]:
                j+=1
            charge=Q((A-B)*ns[i]+C*D,2*B**j*D)
            need(charge>0,'positive expanded-center charge')
            ratio=1/charge
            count+=1
            if ratio>worst:
                worst=ratio
                arg=dict(i=i,pi=ext[i:i+ell],j=j,source=str(Q(ns[i],D)),charge=str(charge))
            if ratio>1:
                return False,dict(count=count,worst=str(worst),arg=arg)
    return True,dict(count=count,worst=str(worst),arg=arg)


def check():
    data=json.loads((Path(__file__).resolve().parents[1]/'assets'/'small_word.json').read_text())
    w=data['word']; k=len(w); E=sum(w)
    need((k,E)==(306,485),'small witness period and sum')
    D,ns=cycle(w); f=flat_test(w)
    passed,result=all_repeat_bounds(w,D,ns)
    need(passed and result['count']==321,'every expanding tandem of the small witness')
    need(D//gcd(D,ns[0])>1 and len(set(ns))==k,'simple noninteger positive cycle')
    need(f['all_steep'] and f['t']==18,'all records steep at the prescribed depth')
    failures=[]
    for i,x in enumerate(ns):
        block=[w[(i+j)%k] for j in range(f['t'])]
        A,B,N=affine(block)
        r=(B-N)*pow(A,-1,2*B)%(2*B)
        if x<r*D:
            failures.append([i,r,str(Q(x,D))])
    need(len(failures)==49 and failures[0][:2]==[0,1978215],
         'the window repair rejects the small repeated-cost witness')
    need(2667<Q(ns[0],D)<2668,'stated phase-zero interval')
    return dict(K=k,E=E,flat={key:str(val) for key,val in f.items()},
                repeats=result,failed_windows=len(failures),first_failure=failures[0])
