"""Exact full-conductor norm identities, retained inputs and finite domains."""
from __future__ import annotations

import itertools
import json
import math
from pathlib import Path

import sympy as sp

from .core import egcd, numerators, require as req, root

ASSETS = Path(__file__).resolve().parents[1] / 'assets'
X = sp.symbols('X')


def band_word(r, A, J):
    return [(i+1)*A//r-i*A//r+int(i*A % r in J)-int((i+1)*A % r in J)
            for i in range(r)]


def coefficients(J, t):
    out = [1]+[0]*t
    for j in J:
        out[j+1] += 1
        out[j] -= 1
    return out


def band_resultant(cf, t):
    return int(sp.resultant(3*X**t-2, sum(v*X**j for j, v in enumerate(cf)), X))


def evaluate(cf, y, modulus):
    out = 0
    for c in reversed(cf):
        out = (out*y+c) % modulus
    return out


def band_census(quick=False):
    cells = count = 0
    prime_rows = []
    for r in range(2, 13 if quick else 19):
        for A in range(r+1, 2*r):
            D = 2**A-3**r
            t = A-r
            if math.gcd(r, A) != 1 or D <= 1 or t-1 > (7 if quick else 12):
                continue
            Y = root(r, A, D)
            primes = list(sp.factorint(D)) if r >= 5 and t <= 12 else []
            hits = {int(p): [0, 0] for p in primes}
            for mask in range(1 << (t-1)):
                J = {j for j in range(1, t) if mask & (1 << (j-1))}
                w = band_word(r, A, J)
                native_D, C = numerators(w)
                req(native_D == D and min(w) >= 1, 'complete band word')
                cf = coefficients(J, t)
                fy = evaluate(cf, Y, D)
                g = math.gcd(D, C[0])
                req(math.gcd(D, fy) == g, 'original full-conductor gcd')
                R = band_resultant(cf, t)
                req(R != 0 and math.gcd(R, 6) == 1 and R % g == 0,
                    'nonzero norm with full original gcd divisor')
                req(R % D != 0, 'declared finite full-D exclusions')
                for p in hits:
                    hits[p][0] += int(fy % p == 0)
                    hits[p][1] += int(R % p == 0)
                count += 1
            prime_rows.extend((r, A, p, a, b) for p, (a, b) in hits.items())
            cells += 1
    if not quick:
        req((cells, count) == (36, 35042), 'complete declared resultant domain')
        req(len(prime_rows) == 58 and sum(a != b for _, _, _, a, b in prime_rows) == 15,
            'specific-root versus resultant finite comparison')
        for expected in [(13,25,19,108,589), (17,27,71,6,66),
                         (14,25,5897,0,6), (10,19,17,15,17)]:
            req(expected in prime_rows, 'retained specific-root relaxation witness')
    print('  band norm cells/profiles:', cells, count, flush=True)
    return cells, count


def norm_escape():
    row = json.loads((ASSETS/'norm_escape.json').read_text())
    r, A = row['r'], row['A']
    t = A-r
    req((r,A,t) == (306,485,179), 'norm witness parameters')
    req(row['intervals'] == [[7,42],[51,93],[135,179]], 'retained interval endpoints')
    J = {q for a,b in row['intervals'] for q in range(a,b)}
    w = band_word(r,A,J)
    D,C = numerators(w)
    req(w == row['word'] and str(D) == row['D'] and list(map(str,C)) == row['C'],
        'full word, conductor and every cyclic numerator reconstructed')
    req(D>0 and min(C)>2*D and C[0]==min(C) and len(set(C))==r,
        'complete nonterminal primitive positive rational profile')
    req(max(C)<3*min(C)+D and set(w)<={1,2,3}, 'literal band branches and height')
    req(math.gcd(r,A)==1 and 2**(r*A-1)<3**(r*r), 'exact good cell')
    req(all(math.gcd(D,c)==1 for c in C), 'original proper denominator at every phase')
    cf = coefficients(J,t)
    R = band_resultant(cf,t)
    req(str(R)==row['R'] and R//D==611504023 and R>D,
        'exact resultant size escape')
    req(R % D != 0 and math.gcd(R,6)==1, 'divisibility filter survives size escape')
    req(math.gcd(D,evaluate(cf,root(r,A,D),D))==1, 'full original root evaluation')
    return r,A,R//D


def dimension_countermodel():
    k = 6
    points = [sum(e*6**(3*i) for i,e in enumerate(bits))
              for bits in itertools.product((0,1),repeat=k)]
    req(len(set(points))==2**k and max(points)<6**(3*k), 'distinct positive-base expansion')
    for m in range(1,3*k+1):
        req(len({x % 2**m for x in points})<=2**((m+2)//3), 'binary residue count')
        req(len({x % 3**m for x in points})<=2**((m+2)//3), 'ternary residue count')
    req(2**16>6**3, 'cluster exponent strictly exceeds one sixteenth')
    return len(points)


def native_norm_controls():
    cases = [([1,2],3,-1), ([1,1,1,2,1,1,4],3,-1),
             ([1,1,5],5,1), ([1,3,3],5,1), ([2],3,1)]
    for name in ['wide_word','prime_word']:
        cases.append((json.loads((ASSETS/(name+'.json')).read_text())['word'],3,1))
    for word,m,c in cases:
        r,A=len(word),sum(word)
        D,C=numerators(word,m)
        terms=[]
        S=0
        for j,a in enumerate(word):
            e=A*j-r*S
            terms.append((e % r,e//r))
            S+=a
        top=max(n for _,n in terms)
        cf=[0]*r
        for q,n in terms:
            cf[q]+=2**(top-n)
        mod=abs(D)
        d,u,v=egcd(r,A)
        req(d==1, 'coprime native control rank parameters')
        Y=pow(2,-u,mod)*pow(m,-v,mod) % mod
        gy=evaluate(cf,Y,mod)
        req((c*C[0]-c*pow(m,r-1,mod)*pow(2,-top,mod)*gy) % mod==0,
            'native full-conductor rank identity with actual multiplier and offset')
        req(math.gcd(mod,gy)==math.gcd(mod,C[0]), 'full original rank gcd on controls and long words')
        if r<10:
            R=int(sp.resultant(2*X**r-1,sum(a*X**j for j,a in enumerate(cf)),X))
            req(R!=0, 'nonzero native control norm')
            while R % 2==0:
                R//=2
            req(R % mod==0, 'ordinary native control conductor divides odd norm')
