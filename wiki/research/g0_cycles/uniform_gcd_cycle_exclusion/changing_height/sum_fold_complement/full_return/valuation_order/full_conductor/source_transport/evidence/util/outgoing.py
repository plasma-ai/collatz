"""Exact author diagnostics for outgoing-prefix uniqueness.

The finite n<100 check supplies the fringe of the analytic size lemma.
Random saturated returns check algebra, not the all-n analytic tail.
"""
from fractions import Fraction as F
from itertools import combinations
from math import gcd, lcm
from pathlib import Path
import json
import random

from paired import build, need, numerator, period


def main():
    # At fixed n, X/(X-Y) decreases as X increases.  It suffices to
    # check the smallest power of two larger than 3**n.
    fringe = []
    for n in range(2, 100):
        Y = 3 ** n
        b = Y.bit_length()
        X = 2 ** b
        need(X < 2 ** n * (X - Y), 'finite size fringe')
        fringe.append(dict(n=n, b=b, ratio=str(F(X, 2 ** n * (X-Y)))))
    # L328 gives X/(X-Y)<541*n**(133/10).  This one exact base
    # comparison, followed by the derivative in the proof, covers n>=100.
    need(2 ** 1000 > 541 ** 10 * 100 ** 133, 'analytic tail base')
    rng = random.Random(234405)
    counts = dict(returns=0, primitive=0, equal_prefix_pairs=0,
                  outgoing_size_cases=0, ordinary_size_cases=0,
                  shorter_prefix_cases=0, primitive_k_above_one=0,
                  sc_units=0, sc_small_h_cases=0, sc_long_gap_checks=0)
    small = []
    for _ in range(3000):
        H = rng.randrange(1, 9)
        n = rng.randrange(1, 11)
        h = rng.randrange(1, min(n, 5) + 1)
        high = sorted(rng.sample(range(n - 1), h - 1)) + [n - 1]
        gamma = [rng.randrange(1, H + 1) for _ in range(n)]
        for j in high:
            gamma[j] = H + rng.randrange(1, 5)
        X, Y, B = 2 ** sum(gamma), 3 ** n, 2 ** H
        if X <= Y:
            continue
        k = rng.randrange(1, 11)
        eligible = [i*n+j for i in range(k) for j in high]
        r = rng.randrange(1, len(eligible) + 1, 2)
        rev = set(rng.sample(eligible[:-1], r-1)) | {k*n-1}
        phases, word = build(H, gamma*k, rev)
        W = [ell-B*sig for ell, sig in phases]
        fW = lcm(*(w.denominator for w in W))
        ffull = lcm(*(v.denominator for pair in phases for v in pair))
        ws = [int(fW*W[j*n]) for j in range(k)]
        need(all((fW*w).denominator == 1 and int(fW*w) % 2 for w in W),
             'integral odd difference plane')
        N = numerator(gamma)
        radius = F((B-1)*N, X-Y)
        need(radius < Y < X, 'forcing-one outgoing size')
        XX,YY=X**k,Y**k
        gD,gM=gcd(B+1,XX-YY),gcd(B-1,XX+YY)
        g,qD=gD*gM,(XX-YY)//gD
        rr=sorted(rev)
        units=[]
        beta=gamma*k
        for ordinal,last in enumerate(rr):
            start=(last+1)%len(beta)
            end=rr[(ordinal+1)%len(rr)]
            length=(end-start)%len(beta)+1
            Ab=sum(beta[(start+j)%len(beta)] for j in range(length))
            ell,sig=phases[start]
            z=(ell+B*sig)/(B+1)
            v=F(g)*(ell-sig)/((B*B-1)*2**(Ab-H))
            need(v==F(g)*(z+W[start]/(B-1))/(2*2**Ab),'same-source SC unit')
            need((qD*fW*v).denominator==1,'complete difference clearing gives integer J')
            if length>=2*n or (g<=B-1 and length>=n):
                need(v<1,'whole-period reversal-gap unit bound')
                counts['sc_long_gap_checks']+=1
            units.append(v)
            counts['sc_units']+=1
        if h<=2 and g<=B-1:
            need(min(units)<1,'small-high-count rational unit subcase')
            counts['sc_small_h_cases']+=1
        flags = [tuple(j*n+q in rev for q in high) for j in range(k)]
        prim = period(word) == len(word)
        counts['returns'] += 1
        counts['primitive'] += prim
        if prim:
            need(len(set(ws)) == k, 'primitive copy states distinct')
        for m, end in enumerate(high, 1):
            Xp = 2 ** sum(gamma[:end+1])
            for i,j in combinations(range(k), 2):
                if flags[i][:m-1] == flags[j][:m-1]:
                    counts['equal_prefix_pairs'] += 1
                    need((ws[i]-ws[j]) % (2*Xp) == 0, 'outgoing prefix grid')
            if prim and fW*radius < Xp:
                need(k <= 2 ** (m-1), 'prefix uniqueness bound')
                counts['shorter_prefix_cases'] += m < h
        if fW*radius < X:
            counts['outgoing_size_cases'] += 1
            counts['primitive_k_above_one'] += prim and k > 1
            if prim:
                need(k <= 2 ** (h-1), 'outgoing full bound')
            if len(small) < 15:
                small.append(dict(H=H,gamma=gamma,k=k,h=h,primitive=prim,
                                  fW=fW,ffull=ffull,radius=str(fW*radius),X=X))
        if ffull*radius < X:
            counts['ordinary_size_cases'] += 1
            if prim:
                need(k <= 2 ** (h-1), 'ordinary outgoing bound')
    # Inhabited ordinary changed-forcing control; normalized sum denominator 5.
    phases, word = build(2, [3], {0}, f=11)
    ell, sig = phases[0]
    need((ell,sig) == (7,1) and ell-4*sig == 3, 'explicit control values')
    need(F(3)*11/5 < 8 and period(word) == 2, 'explicit ordinary size case')
    return dict(fringe=fringe, counts=counts, small_size_controls=small,
                explicit=dict(H=2,gamma=[3],f=11,pair=[str(ell),str(sig)],
                              W=str(ell-4*sig), z=str((ell+4*sig)/5)))
