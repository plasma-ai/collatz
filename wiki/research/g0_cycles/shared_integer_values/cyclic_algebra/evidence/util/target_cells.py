"""First tests restricted to the candidate's all-values-at-least-five domain."""
from math import gcd
import json
import sys
from member_tests import *
from degree_change import PAIRS,field,norm_at


def minimum_numerator(w,C,D):
    values=[]
    for e in w:
        values.append(C)
        value=3*C+D
        if value%(2**e):raise RuntimeError("rotation numerator recurrence")
        C=value//2**e
    return min(values)


def slot_profile(w):
    k=len(w);ks=[0]*k
    for di in dvec(w):ks[di%k]=di//k
    return ks


def run(k,e):
    D=2**e-3**k
    if D<=0 or gcd(k,e)!=1:
        raise ValueError("positive gap and coprime totals required")
    fields=[(pair,field(k,e,*pair)) for pair in PAIRS]
    counts=dict(words=0,eligible=0,canonical=0,alpha_added=0,dual_added=0,
                degree_added=0,union_fail=0,h1=0,h1_union_fail=0)
    failures=[];prime_cancellation=None
    for w in capped_words(k,e):
        counts['words']+=1
        C=word_data(w)[4]
        if minimum_numerator(w,C,D)<5*D:continue
        counts['eligible']+=1
        raw=norm_at(w,fields[0][1])
        ks=slot_profile(w)
        h1=max(ks)==1
        counts['h1']+=h1
        if raw<D:
            counts['canonical']+=1
            continue
        alpha,aw=candidates(w)
        dual,dw=candidates(w,dual=True)
        degree=min(norm_at(w,fd) for pair,fd in fields if fd is not None)
        counts['alpha_added']+=alpha<D
        counts['dual_added']+=dual<D
        counts['degree_added']+=degree<D
        if min(alpha,dual,degree)>=D:
            counts['union_fail']+=1
            counts['h1_union_fail']+=h1
            if len(failures)<2 or (h1 and not any(v['h1'] for v in failures)):
                failures.append(dict(word=w,profile=ks,raw=raw,alpha=alpha,dual=dual,
                                     degree=degree,G=gcd(C,D),h1=h1,
                                     raw_multiple_D=(raw%D==0)))
    return dict(K=k,E=e,D=D,counts=counts,failures=failures)


if __name__=='__main__':
    for pair in sys.argv[1:]:
        k,e=map(int,pair.split(','))
        print(json.dumps(run(k,e)),flush=True)
