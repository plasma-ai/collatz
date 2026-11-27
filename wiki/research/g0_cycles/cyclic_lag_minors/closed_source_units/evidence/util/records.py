"""Exact first tests of the three proposed record-ladder continuations."""

from paths import OUTPUT, REPOSITORY, require
from fractions import Fraction as F
from pathlib import Path
from math import gcd
import json
import sys

from sources import SOURCES, cycle, rotate_to_min

OUT = OUTPUT


def data(word, mu=3, c=1):
    word = rotate_to_min(list(word), mu, c)
    D, S, xs = cycle(word, mu, c)
    B = [0]
    for e in word:
        B.append(B[-1] + e)
    return word, D, S, xs, B


def tree(word, mu=3, c=1):
    w, D, S, xs, B = data(word, mu, c)
    K, A = len(w), sum(w)
    if D <= 0 or min(xs) <= 0:
        return {"outside_positive_forcing": True}
    ballot = all(2**B[t] < mu**t for t in range(1, K))
    out = {"K": K, "A": A, "ballot": ballot, "minimum": str(xs[0]),
           "root_denominator": xs[0].denominator, "word": w}
    edges = []
    for i in range(K):
        b = 0
        s = 0
        for j in range(1, K + 1):
            s = mu*s + 2**b
            b += w[(i+j-1) % K]
            if 2**b > mu**j:
                delta = xs[(i+j) % K] - xs[i]
                N = F(mu*s, 2**b)
                require((delta == (F(mu**j, 2**b)-1)*xs[i] + F(c, mu)*N), 'records: delta == (F(mu ** j, 2 ** b) - 1) * xs[i] + F(c, mu) * N')
                require((N < j), 'records: N < j')
                if ballot:
                    require((i + j <= K), 'records: i + j <= K')
                edges.append({"i": i, "j": i+j, "length": j, "B": b,
                              "delta": str(delta), "N": str(N),
                              "up": delta > 0, "short_up": delta > 0 and N <= 2*mu/c})
                break
        else:
            raise AssertionError("No first contraction")
    out["edges"] = edges
    out["up_edges"] = [e for e in edges if e["up"]]
    out["smallest_labels"] = [{"i":i, "x":str(xs[i]), "edge":edges[i]} for i in sorted(range(K), key=lambda i:xs[i])[:4]]
    return out


def bezout(a, b):
    if not b:
        return a, 1, 0
    g, x, y = bezout(b, a % b)
    return g, y, x - (a//b)*y


def ray(word):
    w,D,S,xs,B = data(word)
    K,A=len(w),sum(w)
    if gcd(K,A) != 1:
        return {"coprime":False}
    _,x,y=bezout(K,A)
    gam=pow(2,x,D)*pow(3,y,D)%D
    require((pow(gam,K,D)==2%D and pow(gam,A,D)==3%D), 'records: pow(gam, K, D) == 2 % D and pow(gam, A, D) == 3 % D')
    hs=[K*B[t]-A*t for t in range(K)]
    require((len({h%K for h in hs})==K), 'records: len({h % K for h in hs}) == K')
    total=sum(pow(gam,h,D) for h in hs)%D
    require((S%D==pow(3,K-1,D)*total%D), 'records: S % D == pow(3, K - 1, D) * total % D')
    low=(D+1).bit_length()-1
    if (1<<low)<D+1:
        low+=1
    order=None
    if D<10**8:
        z=1
        for t in range(1,D+1):
            z=z*gam%D
            if z==1:
                order=t
                break
    # The bound follows from D | 2^ord - 1, since 2=gamma^K.
    no_small_order=all(pow(gam,t,D)!=1 for t in range(1,K+1))
    require((order is None or order>=low), 'records: order is None or order >= low')
    return {"A":A,"K":K,"D":str(D),"gamma":str(gam),"bezout":[x,y],
            "height_min":min(hs),"height_max":max(hs),"heights":hs,
            "order":order,"order_lower_bound":low,"no_order_at_most_K":no_small_order,
            "sum_mod_D":str(total),"gcd_D_S":str(gcd(D,S))}


def main():
    res={}
    for name,w,mu,c in SOURCES:
        t=tree(w,mu,c)
        res[name]=t
        if "edges" in t:
            print(name,"K",t['K'],"ballot",t['ballot'],"ups",len(t['up_edges']),
                  "short-ups",sum(e['short_up'] for e in t['up_edges']),
                  "second-label-edge",t['smallest_labels'][1]['edge'] if len(w)>1 else None,flush=True)
            if name.endswith('306'):
                t['ray']=ray(w)
                print('ray',name,{k:v for k,v in t['ray'].items() if k!='heights'},flush=True)
    for A,K in [(8,5),(65,41)]:
        # Canonical ballot word B_t=floor(t log2(3)) uses exact comparisons.
        Bs=[(3**t).bit_length()-1 for t in range(K)]+[A]
        w=[Bs[t+1]-Bs[t] for t in range(K)]
        res[f'balanced {A}/{K}']={'tree':tree(w),'ray':ray(w)}
        print('ray',A,K,{k:v for k,v in res[f'balanced {A}/{K}']['ray'].items() if k!='heights'},flush=True)
    (OUT/'record_tests.json').write_text(json.dumps(res,indent=2))


if __name__=='__main__':
    main()
