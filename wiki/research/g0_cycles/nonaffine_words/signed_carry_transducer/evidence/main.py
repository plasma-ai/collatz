"""Replay signed carry descents, exact norm witnesses and native controls.

Command: uv run --no-sync python -O
wiki/research/g0_cycles/nonaffine_words/signed_carry_transducer/evidence/main.py
Run from the repository root. Standard library, SymPy and tools.Checker.
Full and --quick run the same exact checks, expected to take a few seconds.
Inputs are the retained word and return witnesses in assets/; all outputs
are freshly computed under output/. Arithmetic is integral or Fraction,
with exact symbolic resultants, no floating norm estimates. The finite
source bank and coefficient boxes are not an ordinary coverage theorem.
Written general arguments on the claim pages remain separate evidence.
"""
from fractions import Fraction
from itertools import combinations
import json
from math import comb, gcd
from pathlib import Path
import random
import sys
import time

from tools import Checker, evidence_parser
import sympy as sp

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE/'util'))
from words import (balanced, blocks, canonical, carry, compositions, conductor,
                   decode, determinant, need, orbit, period, step, transition, v2)
from carry_paths import search

OUT = HERE/'output'


def read(name):
    return json.loads((HERE/'assets'/name).read_text())


def verify_pair(source, target, guarded=True):
    D = determinant(source)
    need((len(source),sum(source)) == (len(target),sum(target)), 'same literal counts')
    need(4*carry(target)-carry(source) == D, 'whole carry identity')
    need(conductor(source) == conductor(target), 'full conductor equality')
    if D <= 0:
        return None
    q = conductor(source)
    X,Y = orbit(source,q),orbit(target,q)
    state = (0,2,-1)
    for x,y,e,f in zip(X,Y,source,target):
        a,b,c = state
        need((1 << a)*x-(1 << b)*y == c*q, 'whole forward and inverse row')
        state = transition(state,e,f)
    need(state == (0,2,-1), 'state closure')
    if guarded:
        need(max(Y) < max(X), 'strict target maximum')
        need(period(target) > 1, 'nonconstant target')
        if period(source) == len(source):
            need((period(target),max(Y)) < (len(source),max(X)), 'original rank')
    return q,X,Y


def language():
    rows = [((0,2,-1),1,1,(0,2,-3)),((0,2,-3),2,2,(0,2,-3)),
            ((0,2,-3),2,3,(0,3,-3)),((0,3,-3),5,1,(1,0,-1)),
            ((1,0,-1),1,1,(1,0,-1)),((1,0,-1),4,1,(4,0,-1)),
            ((4,0,-1),1,2,(3,0,3)),((3,0,3),1,5,(0,1,1)),
            ((0,1,1),1,1,(0,1,1)),((0,1,1),1,3,(0,3,1)),
            ((0,3,1),2,1,(0,2,-1))]
    for state,e,f,nxt in rows:
        need(transition(state,e,f) == nxt, 'eight-state edge certificate')
    need(len({r[0] for r in rows}) == 8, 'eight distinct states')
    need(3**7 > 16*2**7, 'maximum guard')
    positive = failures = 0
    for u in range(11):
        for v in range(11):
            for w in range(21):
                S,T = blocks(u,v,w)
                need(period(S) == len(S) == period(T), 'single block primitive')
                result = verify_pair(S,T,w >= 4)
                if result:
                    positive += 1
                    _,X,Y = result
                    failures += w < 4 and max(Y) >= max(X)
    need((positive,failures) == (786,261), 'complete 2541-parameter box')
    q,X,Y = verify_pair(*blocks(1,3,5))
    need(q == 1015513 and (min(X),max(X),min(Y),max(Y)) ==
         (40463143,1195680281,45647975,648425801), 'guarded named witness')
    need((X[0],Y[0]) == (796781683,199449299), 'literal named anchor')
    q,X,Y = verify_pair(*blocks(0,1,0),guarded=False)
    need((Fraction(max(X),q),Fraction(max(Y),q)) ==
         (Fraction(1100621,242461),Fraction(1256525,242461)), 'unguarded failure')

    def assembled(params):
        pairs = [blocks(*p) for p in params]
        return sum((s for s,_ in pairs),()),sum((t for _,t in pairs),())

    rng = random.Random(429832)
    positive = primitive = 0
    for _ in range(1000):
        params = [(rng.randrange(21),rng.randrange(9),rng.randrange(4,13))
                  for _ in range(rng.randrange(2,11))]
        S,T = assembled(params)
        if verify_pair(S,T):
            positive += 1
            primitive += period(S) == len(S)
    need((positive,primitive) == (840,840), 'deterministic concatenation domain')
    S,T = assembled([(1,3,5),(1,2,6)])
    q,X,Y = verify_pair(S,T)
    need((len(S),sum(S),period(S),period(T)) == (34,54,34,34), 'actual half ranks')
    U,V = S[:17],S[17:]
    Dh,E = 2**27-3**17,2**27+3**17
    need(sum(U) == sum(V) == 27, 'actual equal half clocks')
    need((gcd(Dh,carry(U)+carry(V)),gcd(E,carry(U)-carry(V))) == (1,1),
         'both full ordinary cancellations absent')
    for params in [[(949,0,680)],[(778,1,622)]+[(0,0,4)]*19]:
        S,T = assembled(params)
        q,X,Y = verify_pair(S,T)
        need((len(S),sum(S),period(S),period(T)) == (1637,2595,1637,1637),
             'large original source and target periods')
        need(q > 1 and min(X) > 3*q and min(Y) > 3*q, 'native large height')


def balanced_and_decoder():
    comparisons = 0
    for K in range(1,10):
        for A in range(K,2*K+1):
            if gcd(K,A) != 1 or 2**A < 3**K or comb(A-1,K-1) > 200000:
                continue
            B = balanced(K,A)
            qb = conductor(B)
            bm = Fraction(max(orbit(B)),qb)
            for W in compositions(K,A):
                q = conductor(W)
                wm = Fraction(max(orbit(W)),q)
                need(wm >= bm, 'balanced minimum of maximum')
                if wm == bm:
                    need(canonical(W) == canonical(B), 'balanced equality rigidity')
                need(decode(carry(W),K,A) == W, 'full carry decoder')
                comparisons += 1
    need(comparisons == 25299, 'balanced and decoder finite coverage')
    ordinary_count = 0
    cells = []
    for K in range(1,6):
        for A in range(K,2*K):
            if 2**A <= 3**K:
                continue
            if (A-4*K) % 12 == 0:
                cells.append((K,A))
            for W in compositions(K,A):
                ordinary_count += 1
                need(carry(W) % determinant(W) != 0, 'no small guarded ordinary word')
    need(ordinary_count == 131 and cells == [(5,8)], 'complete 13-control reduction')
    need(pow(2,12,13) == 1 and pow(2,4,13) == 3 and
         all(pow(2,j,13) != 1 for j in range(1,12)), 'exact order at 13')
    B = (1,2,1,2,2)
    need(orbit(B) == [319,485,367,557,421], '13-control phases')
    S = (1,2,1,2,1,4,1,1,2)
    T = (1,1,1,1,1,1,2,2,5)
    D = determinant(S)
    h = v2(carry(S)+D)
    need(h == 2 and decode((carry(S)+D) >> h,9,15) == T, 'successful failing decoder')
    q = conductor(S)
    X,Y = orbit(S),orbit(T)
    need(q == conductor(T) == 13085 and min(X) > q and min(Y) > q,
         'decoder entire conductor and guarded minimum')
    need((max(X),max(Y)) == (162097,367453), 'decoder rank counterexample')
    S,T = (1,2,2,2,2,2,2),(1,2,2)
    need(carry(T)-carry(S) == -1488*determinant(T) and
         determinant(S) % determinant(T) == 0, 'changed-count transfer certificate')
    need(orbit(T,6005) == [27623,44437,34829] and
         period(T) < period(S), 'changed-count literal rank')


def norms():
    z = sp.Symbol('z')
    total = 0
    for K in range(2,35):
        for s in range(K-1):
            n = abs(int(sp.resultant(z**K-2,1-z**s+z**(s+1),z)))
            need(0 < n < 3**K, 'exact trinomial norm')
            total += 1
    need(total == 561, 'trinomial finite domain')
    total = 0
    for K in range(3,36):
        A = (3**K).bit_length()
        if gcd(K,A) != 1 or A >= 2*K:
            continue
        B = balanced(K,A)
        positions = [j for j in range(K-1) if B[j:j+2] == (1,2)]
        for count in (1,2):
            for selected in combinations(positions,count):
                W = list(B)
                exponents = []
                for i in selected:
                    W[i],W[i+1] = 2,1
                    exponents.append(K-1-((i+1)*A % K))
                R = 1+sum(z**(s+1)-z**s for s in exponents)
                norm = abs(int(sp.resultant(z**K-2,R,z)))
                need(norm > 0 and norm**2*9**K <= (9+32*count)**K,
                     'weighted second moment bound')
                need(decode(carry(W),K,A) == tuple(W), 'actual swapped word')
                total += 1
    need(total == 734, 'one/two-swap finite domain')
    witness = read('eight_swaps.json')
    K,A = witness['K'],witness['A']
    need((K,A) == (101,161), 'norm witness counts')
    W = list(balanced(K,A))
    exponents = []
    for i in witness['swaps']:
        need(W[i:i+2] == [1,2], 'disjoint actual swap')
        W[i:i+2] = [2,1]
        exponents.append(K-1-((i+1)*A % K))
    need(exponents == witness['defect_exponents'], 'defect exponent identity')
    R = 1+sum(z**(s+1)-z**s for s in exponents)
    n = abs(int(sp.resultant(z**K-2,R,z)))
    need(n == witness['norm'] and determinant(W) == witness['D'], 'exact retained norm')
    need(n > max(3**K,determinant(W)) and conductor(W) == determinant(W),
         'all-order norm obstruction with nonordinary witness')
    K = 1636
    need(6561**K*5005 > 5005**K*5329*512**4*K**56, 'initial conditional tail')
    need(6561*K**56 > 5005*(K+1)**56, 'monotone conditional tail')


def returns():
    for record in read('return_witnesses.json'):
        src = record['source']
        q = src['q']
        X = orbit(src['w'],q)
        need(X == record['source_integer_phases'], 'complete return source')
        need(conductor(src['w']) == q and period(src['w']) == len(X), 'primitive native source')
        comm = record['commutator']
        def F(pair):
            x,y = [X[i] for i in pair]
            return 3*x*y+q*(x+y)
        a,b = F(comm['first']),F(comm['second'])
        need((a,b) == (comm['F_first'],comm['F_second']), 'decorated quadratic difference')
        n = abs(a-b)
        h = v2(n)
        need(h == comm['v2'], 'complete dyadic removal')
        seed = Fraction(n >> h,q*q)
        ret = record['return_data']
        need(seed == Fraction(*ret['seed']) and seed.denominator == q, 'full denominator cancellation')
        x = seed.numerator
        seen = set()
        for e in record['transient_exponents']:
            need(x not in seen, 'first return not earlier in transient')
            seen.add(x)
            y,f = step(x,q)
            need(f == e, 'literal transient exponent')
            x = y
        target = record['target_exponents']
        Y = orbit(target,q)
        need(x == Y[0] and all(y not in seen for y in Y), 'exact transient end')
        need(Y == record['target_phases'] and len(set(Y)) == len(Y) > 1, 'complete primitive target')
        need(canonical(target) == tuple(ret['target']['w']), 'target necklace')
        need((len(Y),max(Y)) < (len(X),max(X)), 'return original rank')
        need(len(seen) == ret['preperiod'], 'retained preperiod')
    W = (1,1,2,4,3)
    need(conductor(W) == 19 and orbit(W) == [5,17,35,31,7], 'quadratic native source')
    seed = 3*Fraction(7,19)**2+2*Fraction(7,19)
    need(seed == Fraction(413,361), 'quadratic squared conductor')
    trajectory = [413,25,109,43,245,137,193,235,533,245]
    for x,y in zip(trajectory,trajectory[1:]):
        need(step(x,361)[0] == y, 'quadratic literal trajectory')
    need(Fraction(533,361) < Fraction(35,19), 'quadratic same-period maximum')
    W = (1,1,2,2,1,1,3,3)
    X = orbit(W,11)
    averages = [(X[j]+X[j+4]) >> v2(X[j]+X[j+4]) for j in range(4)]
    need(averages == [21,37,61,33] and step(61,11)[0] == 97 and
         step(33,11)[0] == 55, 'half averages fail literal rows')


def finite_paths():
    records = read('carry_sources.json')
    need(len(records) == 530, 'explicit finite source domain')
    for r in records:
        need(conductor(r['word'],r['multiplier']) == r['native_conductor'], 'source full conductor')
        need(period(r['word']) == len(r['word']), 'source original period')
    for R,B,states,hits in [(4,11,106,73),(6,31,414,123)]:
        state_count, answers = search(records,R,B)
        need(state_count == states and sum(a is not None and a['nonconstant'] for a in answers) == hits,
             'complete bounded carry path count')
        specials = []
        for r,a in zip(records,answers):
            if ((r['native_conductor'] == 29 and len(r['word']) == 41) or
                r['native_conductor'] == 2428309 or tuple(r['word']) == (1,2,1,2,2)):
                need(a is None, 'retained native bounded-path rejection')
                specials.append(r)
        need(len(specials) == 4, 'all four named native controls')
        need([a is not None for a in answers[-5:]] == [False,False,False,True,False],
             'minus and multiplier-five controls')
        need(set(answers[-2]['phases']) == {27,17,43} and
             canonical(answers[-2]['word']) == (1,3,3),
             'literal multiplier-five descent control')
        (OUT/f'carry_paths_{R}_{B}.json').write_text(json.dumps(answers,indent=2)+'\n')


def quadratic_controls():
    def follow(x, d):
        seen, values, letters = {}, [], []
        for _ in range(4000):
            if x in seen:
                j = seen[x]
                return values[j:], letters[j:]
            if x.bit_length() > 1000:
                return None
            seen[x] = len(values)
            values.append(x)
            x,e = step(x,d)
            letters.append(e)
        return None

    words = [(1,2,1,2,2)]
    words += [tuple(r['source']['w']) for r in read('return_witnesses.json')[:2]]
    words += [(1,)*12+(2,3,7)]
    counts = []
    for W in words:
        q = conductor(W)
        X = orbit(W,q)
        seeds = {3*x*y+q*(x+y) for i,x in enumerate(X) for y in X[i:]}
        counts.append(len(seeds))
        for seed in seeds:
            need(gcd(seed,q*q) == 1, 'direct quadratic exact squared conductor')
            result = follow(seed,q*q)
            if q == 2428309:
                need(result is None, 'unclassified large-prime seed at explicit cap')
                continue
            need(result is not None, 'direct quadratic actual return')
            Y,T = result
            need(orbit(T,q*q) == Y, 'direct quadratic literal cycle')
            need(conductor(T) == q*q, 'whole target squared conductor')
            if q == 13:
                need((len(T),sum(T)) in {(9,24),(23,44)}, '13-control increased period')
            else:
                need((len(T),sum(T),min(Y),max(Y)) == (129,253,31,383261),
                     '29-control increased original period')
    need(counts == [15,861,861,120], 'complete direct quadratic seed domains')


def mixed_powers():
    q,p = 2428309,186793
    W = (1,)*12+(2,3,7)
    X = orbit(W,q)
    need(conductor(W) == q == 13*p and (min(X),max(X)) == (14455403,2188171493),
         'full p-source')
    order = 46698
    need(pow(2,order,p) == 1 and pow(2,6228,p) == 3 and
         all(pow(2,order//r,p) != 1 for r in (2,3,43,181)), 'retained order and logarithm')
    minus = [(h,t) for h in range(-14,30) for t in range(-41,18)
             if (6228*h+t) % order == 0]
    plus = [(h,t) for h in range(-14,30) for t in range(-41,18)
            if (6228*h+t) % order == order//2]
    need(minus == [(0,0),(15,-24)] and not plus, 'complete short logarithm window')
    need(all((4*h+t) % 12 == 0 for h,t in minus), 'simultaneous 13 cancellation')
    seeds = set()
    count = 0
    for s in range(16):
        for r in range(25):
            for x in X:
                for y in X:
                    for sign in (-1,1):
                        n = abs(3**s*x+sign*(y << r))
                        if not n:
                            continue
                        n >>= v2(n)
                        if n >= max(X) or n % p:
                            continue
                        count += 1
                        need(n % q == 0, 'full cancellation when p cancels')
                        seeds.add(n//q)
    expected = {1,5,7,11,19,23,53,65,73,131,133,211,227,347,649,665,697}
    need(count == 76 and seeds == expected, 'complete bounded mixed-power seed set')
    for x in sorted(seeds):
        for _ in range(10000):
            if x == 1:
                break
            x,_ = step(x,1)
        need(x == 1, 'actual trivial target; no cap-as-nonreturn')


def main():
    evidence_parser(__doc__).parse_args()
    OUT.mkdir(exist_ok=True)
    checker = Checker()
    jobs = [('signed carry language',language),('balanced extrema and decoding',balanced_and_decoder),
            ('exact defect norms',norms),('literal decorated returns',returns),
            ('bounded carry coverage',finite_paths),('direct quadratic controls',quadratic_controls),
            ('mixed powers',mixed_powers)]
    for name,job in jobs:
        started = time.monotonic()
        try:
            job()
        except Exception as error:
            checker.check(name,False,str(error))
            return checker.finish()
        checker.check(name,True)
        print(f'{name}: {time.monotonic()-started:.1f}s',flush=True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
