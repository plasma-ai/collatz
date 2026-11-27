"""First tests of nested repetitions, the sum test and conductor subgroups."""
from fractions import Fraction as F
from math import gcd, lcm
from pathlib import Path
import json
import random

from common import cycle_of, rotate_to_min, first_contraction, L2171, req
from common import blocks

HERE = Path(__file__).resolve().parent


def nested_test(word, max_context=40):
    word, _ = rotate_to_min(list(word))
    k = len(word)
    d, s, x = cycle_of(word)
    repeated = word*3
    ps,pb=[0],[0]
    for e in word:
        ps.append(3*ps[-1]+(1<<pb[-1]));pb.append(pb[-1]+e)
    best = None
    nested_count = outer_count = 0
    block_cache = {t: blocks(word,t) for t in range(1,max_context//2+1)}
    for i in range(k):
        for t in range(1,max_context//2+1):
            u=repeated[i:i+t]
            r=1
            while (r+1)*t<=min(k,max_context) and repeated[i+r*t:i+(r+1)*t]==u:
                r+=1
            if r<2:continue
            outer_count+=1
            nested = any(u[:ell]*a == u[:ell*a]
                         for ell in range(1,t//2+1) for a in range(2,(t-1)//ell+1))
            nested_count += nested
            e,c=block_cache[t][i]
            b=3**t-(1<<e)
            if b<=0:continue
            threshold=F((1<<(r*e+1))-c,b)
            alpha,beta=F(3**i,1<<pb[i]),F(ps[i],1<<pb[i])
            pulled=(threshold-beta)/alpha
            req((pulled>x[0])==(threshold>x[i]),"exact shifted height")
            # Also use the backwards affine coordinate, with both seams.
            suffix=word[i:]
            cs=es=0
            for ei in suffix:
                cs=3*cs+(1<<es);es+=ei
            back_alpha=F(1<<es,3**len(suffix));back_beta=F(-cs,3**len(suffix))
            req(back_alpha*x[0]+back_beta==x[i],"backwards seam pin")
            back_pull=(threshold-back_beta)/back_alpha
            req((back_pull>x[0])==(threshold>x[i]),"backwards strictness")
            height=max(pulled,back_pull)
            if best is None or height>best[0]:
                best=(height,{"phase":i,"block":u,"r":r,"E":e,"B":b,"C":c,
                             "threshold_at_phase":threshold,"forward_height":pulled,
                             "backward_height":back_pull,"nested":nested})
    return {"K":k,"A":sum(word),"m":x[0],"outer_repetitions":outer_count,
            "nested_repetitions":nested_count,
            "best_height":None if best is None else best[0],
            "best":None if best is None else best[1],
            "excludes":best is not None and best[0]>x[0],
            "sum_labels":sum(x),"sum_integral":sum(x).denominator==1,
            "q":x[0].denominator}


def random_seam_words(count=200):
    rng=random.Random(2962)
    words=[]; attempts=0
    while len(words)<count and attempts<4000:
        attempts+=1
        k=rng.randrange(200,401)
        a=(3**k).bit_length()
        w=[1]*k
        for _ in range(a-k):w[rng.randrange(k)]+=1
        w,_=rotate_to_min(w)
        if first_contraction(w)[0]!=k:continue
        # The actual labels are pairwise distinct on each retained word.
        _,_,x=cycle_of(w)
        if len(set(x))!=k:continue
        words.append(w)
    req(len(words)==count,"declared sample obtained")
    return words,attempts


def small_conductor_factors(word, limit=100000):
    import sympy as sp
    d,s,x=cycle_of(word)
    rest=d
    factors=[]
    for p in sp.primerange(5,limit+1):
        if rest%p:continue
        v=0
        while rest%p==0:rest//=p;v+=1
        o2=int(sp.n_order(2,p));o3=int(sp.n_order(3,p));t=lcm(o2,o3)
        # Lift h_j=2^B_j*3^(-j), without dividing the conductor itself.
        h=1; walk=0
        for e in word:
            walk=(walk+h) % (p**v)
            h=(h*(1<<e)*pow(3,-1,p**v)) % (p**v)
        req(h==1,"closed subgroup walk")
        req((walk==0)==(s%(p**v)==0),"walk/conductor criterion")
        factors.append({"p":int(p),"v":v,"ord2":o2,"ord3":o3,"subgroup_order":t,
                        "phi_t":int(sp.totient(t)),"walk":int(walk),"passes":walk==0})
    return {"K":len(word),"A":sum(word),"D":d,"trial_bound":limit,
            "factors":factors,"unfactored_cofactor":rest}
