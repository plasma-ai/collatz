"""First tests of source-integral marked seeds, with exact same-cell closure.

The finite dictionaries are hypotheses to test, never ordinary coverage.
"""
from itertools import combinations_with_replacement, product
from fractions import Fraction as F
from pathlib import Path
from math import gcd
import json
import sys

HERE = Path(__file__).resolve().parents[1] / "output"
from checks import numerator, rots, rank, require


def v2(n):
    require(n != 0, 'zero valuation')
    n = abs(n)
    return (n & -n).bit_length()-1


def source(w, p=3, c=None):
    w = tuple(w)
    d = 2**sum(w)-p**len(w)
    g = gcd(d, numerator(w, p))
    if c is None:
        c = d//g
    xs = [F(c*numerator(r, p), d) for r in rots(w)]
    require(all(x.denominator == 1 and x.numerator % 2 for x in xs), 'native source')
    xs = [int(x) for x in xs]
    require(all(2**e*xs[(i+1) % len(w)] == p*xs[i]+c for i, e in enumerate(w)), 'source rows')
    return d, g, c, xs


def decode(seed, c, p, k, a):
    # Exact decoder of a prescribed same-cell return; no guessed height bound.
    if seed <= 0 or seed % 2 == 0:
        return None
    y, word, states, b = seed, [], [], 0
    for i in range(k):
        states.append(y)
        z = p*y+c
        if z <= 0:
            return None
        e = v2(z)
        if e < 1:
            return None
        word.append(e)
        b += e
        if b > a-(k-i-1):
            return None
        y = z >> e
    if y != seed or b != a:
        return None
    w = tuple(word)
    require((2**a-p**k)*seed == c*numerator(w,p), 'whole numerator identity')
    root = next(w[:j] for j in range(1, k+1) if k % j == 0 and w == w[:j]*(k//j))
    return w, states, (sum(root)-len(root), sum(e>1 for e in root), min(states))


def first_tests():
    cases = {
        'seven_pole': (1,)*6+(2,)*10,
        'pole17': (1,)*7+(2,)*10,
        'c14303': (2,1,2,1,2,2,2,2,2,2,1,2,2,1,1,1,1),
        'nonbinary_rank_failure': tuple(map(int,'111111324')),
        'L9075': tuple(map(int,'112111121212222222222')),
        'module_separator': (1,)*4+(2,)*8,
    }
    w = (1,)*3+(2,)*5
    u = (1,1,2,2,1,2,2,2,1)
    v = (1,2,1,2,2,2,1,2,1)
    cases['EE'] = w+u+w+v
    out = {}
    for name, w in cases.items():
        k, a = len(w), sum(w)
        d,g,c,x = source(w)
        original = rank(w,g)
        found = {}
        dictionaries = {
            'pair_minus_c': ((x[i]+x[j]-c, (i,j)) for i,j in combinations_with_replacement(range(k),2)),
            'triple_signed': ((x[i]+x[j]-x[h], (i,j,h)) for i,j in combinations_with_replacement(range(k),2) for h in range(k)),
            'midpoint': ((F(x[i]+x[j],2), (i,j)) for i,j in combinations_with_replacement(range(k),2)),
            'seven_paid': ((F(x[i]+6*x[j],7), (i,j)) for i,j in product(range(k), repeat=2) if (x[i]-x[j]) % 7 == 0),
        }
        by_seed = {}
        for language, seeds in dictionaries.items():
            nlegal = nreturn = nstrict = 0
            cycles, witnesses = set(), []
            for seed, indices in seeds:
                z = F(seed)
                if z.denominator != 1 or z <= 0 or int(z) % 2 == 0:
                    continue
                nlegal += 1
                z = int(z)
                if z not in by_seed:
                    by_seed[z] = decode(z,c,3,k,a)
                result = by_seed[z]
                if result is None:
                    continue
                t, ys, rt = result
                nreturn += 1
                if rt >= original:
                    continue
                nstrict += 1
                canon = min(rots(t))
                if canon in cycles:
                    continue
                cycles.add(canon)
                witnesses.append({'indices': indices, 'seed': z, 'target': t,
                                  'rank': rt, 'G_target': gcd(numerator(t),d)})
            witnesses.sort(key=lambda q: q['rank'])
            found[language] = {'legal_certificates': nlegal, 'return_certificates': nreturn,
                               'strict_certificates': nstrict, 'strict_classes':len(cycles),
                               'witnesses': witnesses[:12]}
        out[name] = {'source':w,'D':d,'G':g,'c':c,'states':x,'rank':original,'dictionaries':found}
    return out


if __name__ == '__main__':
    out = first_tests()
    (HERE/'phase_seeds.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({key: {'rank':v['rank'], 'counts':{l:(a['return_certificates'],a['strict_certificates'],a['strict_classes']) for l,a in v['dictionaries'].items()}} for key,v in out.items()},indent=2))
