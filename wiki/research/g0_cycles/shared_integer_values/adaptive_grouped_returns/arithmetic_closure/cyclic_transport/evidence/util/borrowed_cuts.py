"""Complete previous-label test with variable odd cuts and even target phases.

No coefficient or clock box is used. The loops 3 and 23 determine h_3.
All binary targets of their forced total counts are enumerated. Every other
closed loop a3 fixes a unique binary target, and every time cut is allowed.
The target for p->a may borrow either odd steps or halvings from its neighbors.
All charts have coefficients in Z[1/6]; ordinary integrality is supplied only
by a complete literal closed target on the same integer source.
"""
from shared import ROOT, OUT
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations
from math import gcd
from pathlib import Path
import json
import sys
import time

HERE = Path(__file__).resolve().parent
from coupled_exact import bit_rho, segment_bits


def need(ok, label):
    if not ok:
        raise ArithmeticError(label)


def P(a):
    return a+4, a+8, 3**(a+4)+2**(a+1)


def comp(rows):
    k = E = C = 0
    for l, s, c in rows:
        C = 3**l*C + c*2**E
        k += l
        E += s
    return k, E, C


def core6(n):
    n = abs(n)
    while n % 2 == 0:
        n //= 2
    while n % 3 == 0:
        n //= 3
    return n


def binary_numerators(k, E):
    pp3 = [3**i for i in range(k+1)]
    pp2 = [2**i for i in range(E+1)]
    for zeros in combinations(range(E), E-k):
        yield pp3[k]-pp2[E]+sum(pp3[k-(t-j)]*pp2[t] for j,t in enumerate(zeros))


def closed(h, row):
    k, E, C = row
    rho = h[0]*C+h[1]*(2**E-3**k)
    return segment_bits(int(rho), k, E) if rho.denominator == 1 else None


def all_cuts(h, a, word):
    """h_a=T_prefix h_3 P_a^-1, for every binary time cut."""
    k, E, C = P(a)
    l = c = 0
    seen = set()
    for s in range(len(word)+1):
        lam = h[0]*F(3)**(l-k)*F(2)**(E-s)
        mu = F(3**l*h[1]+c, 2**s)-lam*F(C, 2**E)
        hh = (lam, mu)
        if hh not in seen:
            seen.add(hh)
            yield hh, dict(time=s, odds=l)
        if s < len(word):
            c = (3 if word[s] else 1)*c+word[s]*2**s
            l += word[s]


def valuation(n,p):
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v, n


def transition(h, hh, a):
    k, E, C = P(a)
    slope = hh[0]/h[0]*F(3**k,2**E)
    if slope <= 0:
        return None
    n2, nn = valuation(slope.numerator,2)
    n3, nn = valuation(nn,3)
    d2, dd = valuation(slope.denominator,2)
    d3, dd = valuation(dd,3)
    l, s = n3-d3, d2-n2
    if nn != 1 or dd != 1 or not 0 <= l <= s:
        return None
    c = (hh[0]*F(C,2**E)+hh[1])*2**s-3**l*h[1]
    if c.denominator != 1:
        return None
    word = segment_bits(int(c),l,s)
    if word is not None:
        need(hh[0]*F(3**k,2**E) == F(3**l,2**s)*h[0], 'edge slope')
        need(hh[0]*F(C,2**E)+hh[1] == F(3**l*h[1]+bit_rho(word),2**s), 'edge forcing')
    return word


def serialize(h):
    return list(map(str,h))


def csp(h, loop_words):
    dom = {3:[(h,dict(time=0,odds=0))]}
    raw = {}
    for a in (0,1,2,4):
        cuts = list(all_cuts(h,a,loop_words[a]))
        raw[a] = len(cuts)
        dom[a] = [(hh,cut) for hh,cut in cuts if transition(hh,hh,a) is not None]
        for hh,_ in dom[a]:
            need(transition(h,hh,a) is not None and transition(hh,h,3) is not None, 'forced two-edge loop')
    survivors = {a:len(dom[a]) for a in dom}
    if any(not v for v in dom.values()):
        return dict(raw=raw,survivors=survivors,solutions=[])
    compat = {}
    for a in (0,1,2,4):
        for b in (0,1,2,4):
            if a>=b:
                continue
            compat[a,b] = {(i,j) for i,(ha,_) in enumerate(dom[a]) for j,(hb,_) in enumerate(dom[b])
                           if transition(ha,hb,b) is not None and transition(hb,ha,a) is not None}
    order = sorted((0,1,2,4),key=lambda a:len(dom[a]))
    solutions = []
    def extend(chosen):
        if len(chosen)==4:
            charts = {3:h,**{a:dom[a][i][0] for a,i in chosen.items()}}
            edges = {f'{p}{a}':transition(charts[p],charts[a],a) for p in range(5) for a in range(5)}
            need(all(w is not None for w in edges.values()),'all 25 transitions')
            solutions.append(dict(charts={str(a):serialize(hh) for a,hh in charts.items()},edges=edges,
                                  cuts={str(a):dom[a][i][1] for a,i in chosen.items()}))
            return
        a=order[len(chosen)]
        for i in range(len(dom[a])):
            if all(((i,j) in compat[a,b] if a<b else (j,i) in compat[b,a]) for b,j in chosen.items()):
                extend({**chosen,a:i})
    extend({})
    return dict(raw=raw,survivors=survivors,
                pair_compatibility={f'{a}{b}':len(v) for (a,b),v in compat.items()},solutions=solutions)


def main():
    started=time.monotonic()
    rows={a:comp([P(a),P(3)]) for a in (0,1,2,4)}
    row1=P(3);row2=rows[2]
    k1,E1,C1=row1;k2,E2,C2=row2
    D1,D2=2**E1-3**k1,2**E2-3**k2
    delta=C2*D1-C1*D2; modulus=core6(delta)
    table=defaultdict(list)
    n2s=list(binary_numerators(k2,E2))
    need(len(n2s)==len(set(n2s))==203490,'complete second binary word count')
    for n2 in n2s:
        table[n2*D1%modulus].append(n2)
    counts=Counter();seeds=[]
    for n1 in binary_numerators(k1,E1):
        counts['first_binary_words']+=1
        need(segment_bits(n1,k1,E1) is not None,'binary numerator generator')
        for n2 in table[n1*D2%modulus]:
            counts['congruence_candidates']+=1
            ln=n2*D1-n1*D2;mn=n1*C2-n2*C1
            if not ln:
                continue
            if core6(delta//gcd(delta,ln))!=1 or core6(delta//gcd(delta,mn))!=1:
                continue
            counts['localized_charts']+=1
            h=None;loops={2:segment_bits(n2,k2,E2)}
            for a in (0,1,4):
                k,E,C=rows[a]
                top=ln*C+mn*(2**E-3**k)
                n,rem=divmod(top,delta)
                if rem or n<0:
                    break
                word=segment_bits(n,k,E)
                if word is None:
                    break
                loops[a]=word;counts[f'loop_{a}3']+=1
            if len(loops)!=4:
                continue
            h=(F(ln,delta),F(mn,delta))
            need(h[0]>0,'positive slope forced by expanding and contracting loops')
            answer=csp(h,loops)
            seed=dict(chart=serialize(h),loop3=segment_bits(n1,k1,E1),loops=loops,**answer)
            seeds.append(seed)
            print('seed',serialize(h),'domains',answer['survivors'],'solutions',len(answer['solutions']),flush=True)
    out=dict(scope='all localized previous-label charts, all nonnegative binary cuts; no chart positivity cutoff',
             counts=dict(counts),seeds=seeds,solutions=sum(len(s['solutions']) for s in seeds),
             elapsed_seconds=time.monotonic()-started)
    (OUT/'borrowed_cuts.json').write_text(json.dumps(out,indent=2))
    print('DONE',out['counts'],'seeds',len(seeds),'solutions',out['solutions'],'seconds',out['elapsed_seconds'],flush=True)


if __name__=='__main__':
    main()
