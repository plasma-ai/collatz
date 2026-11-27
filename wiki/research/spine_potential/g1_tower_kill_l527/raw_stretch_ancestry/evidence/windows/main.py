"""Replay fixed-cutoff squares, rational dual separation and unit windows.

Expected runtime: under one minute. Retained linear forms are witnesses, not
minimum-price certificates. No lattice reduction or numerical optimizer runs.
The infinite statements rest on the linked written arguments.
"""

import importlib.util
import json
import sys
from fractions import Fraction as F
from functools import reduce
from math import gcd
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
CHECKS = Checker(quiet=True)
RHO = F(2, 3)
spec = importlib.util.spec_from_file_location('window_prefix', HERE.parent / 'prefix' / 'main.py')
PREFIX = importlib.util.module_from_spec(spec)
spec.loader.exec_module(PREFIX)
PREFIX.CHECKS = CHECKS
require = PREFIX.require
conv = PREFIX.convolution
evaluate = PREFIX.evaluate


def rational_digits(length):
    y, c = F(-1, 5), []
    for i in range(length):
        digit = 3 if i == 0 else 0 if i == 1 else 1 if y.numerator % 2 else 2
        c.append(digit)
        y = 3 * (y-digit) / 2
        require(y.denominator == 5, 'rational control retains its complete odd denominator')
    value = F(1, 5) + sum(a*RHO**i for i, a in enumerate(c))
    require(value.numerator % 2**length == 0, 'fixed rational source at full precision')
    return c


def weighted(p):
    return sum(abs(a)*RHO**i for i, a in enumerate(p))


def contact(q, c, n):
    order = 2*n-2
    powers = PREFIX.powers(c, order)
    require(all(len(p) == n for p in q), 'full degree box')
    require(all(p[-1] == 0 and p[:2] == [0, 0] for p in q[1:]),
            'normal degree and fixed cutoff two')
    result = [0]*order
    for p, f in zip(q, powers):
        result = [a+b for a, b in zip(result, conv(p, f, order))]
    require(not any(result), 'all normal contact coefficients vanish')


def square(record, c, source):
    m, n, cutoff = record['m'], record['n'], 2
    require(n == 2*m+cutoff and record['N'] == 2*n-2, 'paid changed normal order')
    p = list(map(int, record['linear_p_coefficients']))
    q = list(map(int, record['linear_q_coefficients']))
    require(len(p) == m and len(q) == m-1 and any(q), 'nonzero linear normal form')
    product = conv(q, c, 2*m-2)
    require(product[:m] == p and not any(product[m:]), 'complete underlying linear contact')
    h = next(i for i in range(1, len(c)) if c[i])
    require(2*h >= cutoff+2 and h == record['h'], 'first gap pays cutoff contact')
    a0, a1 = [-x for x in p], q
    aa = [conv(a0, a0, n), [2*x for x in conv(a0, a1, n)], conv(a1, a1, n)]
    result = [[0]*n for _ in range(5)]
    for j in range(3):
        for k, factor in enumerate([c[0]**2, -2*c[0], 1]):
            for ell, value in enumerate(aa[j][:n-cutoff]):
                result[j+k][ell+cutoff] += factor*value
    contact(result, c, n)
    old = -evaluate(p, m-1)-source*evaluate(q, m-1)
    new = sum(evaluate(pj, n-1)*(-source)**j for j, pj in enumerate(result))
    require(new == 3*2**cutoff*(source+c[0])**2*old**2,
            'complete source, ternary and dyadic evaluation factors')
    require(old != 0 and new > 0, 'each retained linear escape yields positive image')
    clear = F(new)*F(source).denominator**4
    require(clear.denominator == 1 and clear.numerator % 2**(2*n-2) == 0,
            'whole denominator and normal dyadic precision')
    norm = sum(weighted(pj) for pj in result)
    upper = RHO**cutoff*(1+abs(c[0]))**2*(weighted(p)+weighted(q))**2
    require(norm <= upper, 'fully paid coefficient norm')
    a, b = evaluate(p, m-1), evaluate(q, m-1)
    g = gcd(a, b)
    v = (g & -g).bit_length()-1
    require(g == int(record['pair_gcd']) and v == record['pair_gcd_v2'],
            'entire primitive pair content retained')
    if record['family'] == 'unit' and m in (32, 48, 64):
        bits = {32: 17, 48: 48, 64: 86}[m]
        require(2**bits < norm < 2**(bits+1), 'reported full weighted price interval')
        require(g >> v == 1, 'unit witnesses have no omitted odd content')
        if m in (48, 64):
            require(abs(a//g)+abs(b//g) > 2**(2*m-2-v),
                    'primitive evaluation does not repair these finite prices')


def dual(record):
    n, cutoff = record['n'], record['T']
    require((n, cutoff, record['N']) == (64, 2, 126), 'exact dual witness domain')
    c = rational_digits(2*n-2)
    powers = PREFIX.powers(c, 2*n-2)
    cols = [(j, a) for j in range(1, 5) for a in range(cutoff, n-1)]
    residue = pow(5, -1, 2**(2*n-2))
    require(residue == int(record['residue']), 'least positive integral source residue')
    pairs = []
    for v in record['witness_vectors']:
        require(len(v) == len(cols), 'every kernel coordinate retained')
        q = [[0]*n for _ in range(5)]
        for (j, a), value in zip(cols, v):
            q[j][a] = value
        for ell in range(n):
            q[0][ell] = -sum(value*powers[j][ell-a]
                             for (j, a), value in zip(cols, v) if a <= ell)
        contact(q, c, n)
        e = [evaluate(p, n-1) for p in q]
        rational = sum(e[j]*(-1)**j*5**(4-j) for j in range(5))
        integral = sum(e[j]*(-residue)**j for j in range(5))
        require(rational % 2**126 == integral % 2**126 == 0, 'both duals are integral')
        pairs.append((rational//2**126, integral//2**126))
    require(len(pairs) == 2 and pairs[0][0]*pairs[1][1] != pairs[1][0]*pairs[0][1],
            'two exact contact vectors separate the rational and integral source duals')
    bound = F((5**4*6**4+1)*3**63, 2**126)
    require(bound < F(1, 64), 'uniform rational dual norm bound at this order')


def windows(record):
    x, ds, banks = int(record['exit']), [record['initial_depth']], []
    banks.append((x+1)//3**ds[0])
    for even, depth in record['blocks']:
        require(even == 1, 'literal unit stretches')
        x //= 2
        for _ in range(depth):
            x = (3*x+1)//2
        ds.append(depth)
        banks.append((x+1)//3**depth)
    for k in (1, 2, 3, 5, 10, 20):
        for i in range(21-k):
            a, b = sum(ds[i:i+k]), sum(d+1 for d in ds[i+1:i+k+1])
            beta, terms = 0, [3**a*banks[i]]
            for j in range(k):
                terms.append(2**beta*3**sum(ds[i+j+1:i+k]))
                beta += ds[i+j+1]+1
            require(sum(terms) == 2**b*banks[i+k] and reduce(gcd, terms) == 1,
                    'primitive complete original-source unit window')
            outside = banks[i]
            while outside % 3 == 0:
                outside //= 3
            require(2**(10*b) < outside**10*max(terms),
                    'negative epsilon-one-tenth defect without an assumed theorem constant')
            carry = sum(terms[1:])
            s = min(ds[i+1:i+k]) if k > 1 else 2
            require(gcd(carry, 6) == 1 and
                    3**(a-ds[i]) <= carry <= F(3**(a-ds[i]), 1-2*RHO**s),
                    'grouping retains full outside carry and geometric price')


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    data = json.loads((HERE / 'assets' / 'forms.json').read_text())
    sources = json.loads((HERE.parent / 'prefix' / 'assets' / 'witnesses.json').read_text())['sources']
    families = {name: PREFIX.literal_source(record, 270) for name, record in sources.items()}
    families['rational_gapped'] = (rational_digits(270), F(1, 5))
    expected = {(name, m) for name in families for m in (8, 12, 16, 24, 32, 48, 64)}
    require(len(data['square_lift']) == len(expected) and
            {(r['family'], r['m']) for r in data['square_lift']} == expected,
            'all twenty-one retained square-lift domains')
    for record in data['square_lift']:
        square(record, *families[record['family']])
    dual(data['rational_dual'])
    windows(sources['unit'])
    return CHECKS.finish()


if __name__ == '__main__':
    sys.exit(main())
