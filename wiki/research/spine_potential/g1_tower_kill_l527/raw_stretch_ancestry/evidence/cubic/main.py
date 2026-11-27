"""Replay cubic anchors, complete linear indices and depth-paid squares.

Finite witnessed upper prices only; no optimizer or lattice search runs.
The exact HNF transformations certify complete linear anchor indices.
Expected runtime is under one minute.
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
spec = importlib.util.spec_from_file_location('cubic_prefix', HERE.parent / 'prefix' / 'main.py')
PREFIX = importlib.util.module_from_spec(spec)
spec.loader.exec_module(PREFIX)
PREFIX.CHECKS = CHECKS
require = PREFIX.require
conv = PREFIX.convolution
evaluate = PREFIX.evaluate


def weighted(p):
    return sum(abs(a)*RHO**i for i, a in enumerate(p))


def control(length):
    y, c = -127, []
    for ell in range(length):
        digit = 1 if ell == 0 else 0 if ell < 6 else 2 if ell == 6 else 1 if y % 2 else 2
        require((y-digit) % 2 == 0, 'fixed integral control recurrence')
        c.append(digit)
        y = 3*(y-digit)//2
    require((evaluate(c, length-1)+127*3**(length-1)) % 2**length == 0,
            'one unchanged rational-value control source at all retained orders')
    require(c[:7] == [1, 0, 0, 0, 0, 0, 2] and all(x in (1, 2) for x in c[7:]),
            'initial gap six followed by bounded nonliteral digits')
    return c, 127


def cubic(p, q, w, c0, n):
    aa = [conv(p, p, n), [-2*x for x in conv(p, q, n)], conv(q, q, n)]
    out = [[0]*n for _ in range(5)]
    for j in range(3):
        for k, factor in enumerate((c0, -1)):
            for a, b in enumerate(conv(aa[j], w, n)):
                out[j+k][a] += factor*b
    return out


def full_check(r, c, source, w, cutoff, order):
    p, q, m, n = r['p'], r['q'], r['m'], r['n']
    h = next(i for i in range(1, len(c)) if c[i])
    require(len(p) == m and len(q) == m-1 and q[0] > 0, 'normalized nonzero linear anchor')
    require(reduce(gcd, p+q, 0) == 1, 'entire linear pair is primitive')
    product = conv(q, c, max(m, order))
    require(product[:m] == p and not any(product[m:]), 'every required linear contact row')
    require(n == 2*m+len(w)-1 and 2*order+h >= 2*n-2, 'paid normal order and depth margin')
    require(sum(x*RHO**a for a, x in enumerate(w)) > 0, 'positive complete multiplier')
    result = cubic(p, q, w, c[0], n)
    t = w[0]*q[0]**2
    require(t == int(r['t']) and t > 0, 'full nonzero cubic anchor charge')
    require([poly[0] for poly in result] ==
            [t*x for x in (c[0]**3, -3*c[0]**2, 3*c[0], -1, 0)],
            'entire cubic constant polynomial')
    require(all(not any(poly[1:cutoff]) and poly[-1] == 0 for poly in result),
            'exact fixed cutoff and normal degree')
    require(reduce(gcd, (x for poly in result for x in poly), 0) == 1,
            'no hidden common ternary or other content in the complete form')
    powers = PREFIX.powers(c, 2*n-2)
    residual = [0]*(2*n-2)
    for poly, power in zip(result, powers):
        residual = [a+b for a, b in zip(residual, conv(poly, power, 2*n-2))]
    require(not any(residual), 'every formal coefficient through the normal order')
    old = -evaluate(p, m-1)-source*evaluate(q, m-1)
    new = sum(evaluate(poly, n-1)*(-source)**j for j, poly in enumerate(result))
    require(new == 3*evaluate(w, len(w)-1)*(source+c[0])*old**2,
            'all source, multiplier and ternary factors retained')
    require(old != 0 and new > 0 and new % 2**(2*n-2) == 0,
            'positive escaping value and complete unchanged-source integer floor')
    norm = sum(weighted(poly) for poly in result)
    require(norm == F(r['norm']) and
            norm <= (1+abs(c[0]))*weighted(w)*(weighted(p)+weighted(q))**2,
            'complete weighted price and product bound')
    gseries = [0]+c[1:n]
    cube = conv(conv(gseries, gseries, n), gseries, n)
    baseline = (source+c[0])**3+sum(a*RHO**ell for ell, a in enumerate(cube))
    helpful = harmful = F(0)
    for j in range(1, 5):
        for a in range(cutoff, n-1):
            defect = (-source)**j-sum(powers[j][ell]*RHO**ell for ell in range(n-a))
            term = result[j][a]*RHO**a*defect
            helpful += max(F(0), term)
            harmful += max(F(0), -term)
    require(F(new, 3**(n-1)) == t*baseline+helpful-harmful,
            'entire affine helpful and harmful budget')
    require((harmful < t*baseline) == r['one_sided_sign'],
            'factor positivity is distinguished from the sufficient coefficientwise sign test')
    require(norm*max(1, source**3)*3**(n-1) >= 2**(2*n-2),
            'fixed source constant prevents every finite contradiction')
    return norm


def check_jets(data, families):
    expected = {(f, m) for f in ('unit', 'primitive') for m in (8, 12, 16, 24, 32, 48, 64)}
    require(len(data) == 16 and
            {(r['family'], r['input_m']) for r in data} == expected | {('primitive', 9)},
            'fourteen original pairs and both quadratic multiplier branch tests')
    for r in data:
        c, source = families[r['family']]
        m, v, p, q, w = r['m'], r['zero_order'], r['p'], r['q'], r['multiplier']
        require(m+v == r['input_m'] and len(w)-1 == r['L'], 'entire initial zero factor recorded')
        a, b = q[0], q[1] if len(q) > 1 else 0
        if b == 0:
            require(w == [1], 'constant jet multiplier')
        else:
            g = gcd(a, 2*b)
            require(w[:2] == [a//g, -2*b//g], 'complete primitive derivative denominator')
            value = w[0]+w[1]*RHO
            if value <= 0:
                require(w[2:] == [int((-value)//RHO**2)+1], 'positive quadratic repair')
            else:
                require(len(w) == 2, 'already positive linear multiplier')
        require(reduce(gcd, w, 0) == 1, 'multiplier is primitive without omitted factors')
        old_p, old_q = [0]*v+p, [0]*v+q
        require(evaluate(old_p, m+v-1)+source*evaluate(old_q, m+v-1) ==
                2**v*(evaluate(p, m-1)+source*evaluate(q, m-1)),
                'removing the origin factor divides the old integer by exactly the recorded dyadic power')
        norm = full_check(r, c, source, w, 2, 2*m-2+v)
        if r['family'] == 'unit' and r['input_m'] in (32, 48, 64):
            lower = {32: 23, 48: 70, 64: 129}[r['input_m']]
            require(2**lower < norm < 2**(lower+1), 'direct anchor repair price interval')
            require(not r['one_sided_sign'], 'direct positive square need not pass harmful-cost sign test')


def check_relaxed(data, families):
    expected = {(f, m, t) for f in families for m in (24, 32, 48, 64) for t in (1, 2)}
    require(len(data) == len(expected) and {(r['family'], r['m'], r['T']) for r in data} == expected,
            'all relaxed contact and cutoff domains, including infeasible ones')
    for r in data:
        c, source = families[r['family']]
        m, cutoff = r['m'], r['T']
        h = next(i for i in range(1, len(c)) if c[i])
        order = 2*m-1-h//2
        coords = [a for a in range(m-1) if not 0 < a < cutoff]
        rows = [[c[ell-a] for a in coords] for ell in range(m, order)]
        basis = PREFIX.kernel(rows, len(coords))
        index = reduce(gcd, (v[0] for v in basis), 0)
        require(index == int(r['q0_index']) and len(basis) == r['rank'],
                'complete linear constant projection, all odd and ternary factors retained')
        if not r['candidate']:
            require((r['family'], m, index) == ('primitive', 24, 0),
                    'exact infeasibility in the stated linear square subspace')
            continue
        require(r['q'][0] % index == 0 and not any(r['q'][1:cutoff]),
                'paid linear anchor and requested first jet')
        require(order == r['contact'], 'exact relaxed contact parameter')
        norm = full_check(r, c, source, [1], cutoff, order)
        if r['family'] == 'unit' and m == 64:
            lower = 3308 if cutoff == 1 else 4745
            require(2**lower < norm**100 < 2**(lower+1), 'reported unit price to one hundredth of a bit')
            require(norm < F(4, 3)**r['n'], 'finite unit upper price lies below the bare exponential scale')
            require(not r['one_sided_sign'], 'unit repair uses factor positivity beyond harmful-cost certificate')
        if r['family'] == 'primitive' and m == 64:
            require(index == 21 and int(r['t']) == 441, 'entire nontrivial linear anchor index is squared')
        if r['family'] == 'nonliteral127' and m == 64:
            require(norm > F(4, 3)**r['n'], 'bounded-mass rational control does not yield a spurious saving')


def gap_scope():
    # Literal first blocks (1,2),(1,4),(1,20) have coefficients 1,2,4.
    c = [1, 0, 2, 0, 0, 0, 4]+[0]*11
    p, q, w, n = [1, 2, 2, 4], [1, 2, 0], [1, -4, 4], 10
    result = cubic(p, q, w, 1, n)
    powers = PREFIX.powers(c, 18)
    residual = [0]*18
    for poly, power in zip(result, powers):
        residual = [a+b for a, b in zip(residual, conv(poly, power, 18))]
    require(next(i for i, x in enumerate(residual) if x) == 14,
            'gap-two literal control does not pay the gap-six normal-contact guarantee')


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    data = json.loads((HERE/'assets'/'forms.json').read_text())
    sources = json.loads((HERE.parent/'prefix'/'assets'/'witnesses.json').read_text())['sources']
    families = {name: PREFIX.literal_source(r, 270) for name, r in sources.items()}
    check_jets(data['jets'], families)
    families['nonliteral127'] = control(270)
    check_relaxed(data['relaxed'], families)
    gap_scope()
    return CHECKS.finish()


if __name__ == '__main__':
    sys.exit(main())
