"""Norm conductors, exponential benchmarks and all retained native row inputs."""

from fractions import Fraction
from itertools import product
from math import gcd
import json
import sys

from core import (BASE, NATIVE, basis, content_and_cycles, det_odd, dot, finish,
                  full_pair, next_normal, norm, realized, require, word)

sys.set_int_max_str_digits(0)


def root_bounds():
    lo, hi = Fraction(26, 25), Fraction(21, 20)
    cubic = lambda u: 2*u**3-4*u-1
    require(cubic(lo+1/(2*lo)) < 0 < cubic(hi+1/(2*hi)),
            'exact signed-quartic root brackets')
    require(lo > Fraction(100, 99)**2 and hi**40 < 8,
            'signed-quartic expansion and aspect bounds')
    require(Fraction(243, 128)**40 > 128**3, 'GE minimum aspect exceeds 3/40')
    require(Fraction(8, 7)**5 < 2, 'positive quartic fifth-order bound')
    require(8*Fraction(8, 7)**3-8*Fraction(8, 7)-3 == Fraction(-69, 343),
            'positive quartic contracting pair certificate')
    require(all(32*p**4 < q**6 for p, q, _ in NATIVE), 'all native rate margins')
    require(32*3**4 > 2**6, 'genuine q=2 control fails the rate margin')


def homogeneous_grids():
    totals = {}
    for family, size, width in [('quadratic', 2, 20), ('positive_quartic', 4, 2),
                                ('signed_quartic', 4, 4)]:
        count = 0
        for initial in product(range(-width, width+1), repeat=size):
            initial_norm = norm(family, initial)
            require(bool(initial_norm) == any(initial), 'norm zero only at the zero vector')
            state = list(initial)
            for k in range(1, 17):
                if family == 'quadratic':
                    numerator = 2*state[0]+state[1]
                elif family == 'positive_quartic':
                    numerator = 2*state[1]+state[0]
                else:
                    numerator = 2*state[3]-state[0]
                if numerator % 2:
                    break
                state = state[1:]+[numerator//2]
                require(initial_norm % 2**k == 0, 'homogeneous norm conductor')
                factor = {'quadratic': -1, 'positive_quartic': -2,
                          'signed_quartic': 2}[family]
                require(initial_norm == factor**k*norm(family, state),
                        'exact homogeneous norm update')
                count += 1
        totals[family] = count
    print('Homogeneous chain checks:', totals, flush=True)


def normal_norms_and_rate():
    records = []
    for family in ('q2', 'quadratic', 'positive_quartic', 'signed_quartic'):
        digits, states = word(family, 700)
        for wanted in (120, 240):
            n = next_normal(digits, wanted)
            k = n//2
            relations = basis(digits, n, k)
            maximum = max(sum(map(abs, row)) for row in relations)
            require(maximum**4 < 2**(5*n), 'tested exponential spanning benchmark')
            nonzero = 0
            if family != 'q2':
                width = 2 if family == 'quadratic' else 4
                for row in relations:
                    state = [dot(row, states[i:i+n]) for i in range(width)]
                    value = norm(family, state)
                    require(bool(value) == any(state), 'window norm zero equivalence')
                    require(value % 2**k == 0, 'window norm conductor')
                    mass = sum(map(abs, row))
                    if family == 'quadratic':
                        require(abs(value) < 24*Fraction(1281, 1000)**(n-1)*mass**2,
                                'quadratic certified real upper price')
                    elif family == 'signed_quartic':
                        require(abs(value) < 10**12*Fraction(21, 20)**(n-1)*mass**4,
                                'signed quartic certified real upper price')
                    nonzero += value != 0
                require(nonzero > 0, 'normal window forces a nonzero norm direction')
            records.append((family, n, k, maximum, nonzero))
        if family == 'signed_quartic':
            for wanted in (60, 120, 240, 400):
                n = next_normal(digits if wanted < 350 else word(family, 1100)[0], wanted)
                e, z = word(family, 2*n+4)
                k = 3*n//20
                nonzero = 0
                for row in basis(e, n, k):
                    state = [dot(row, z[i:i+n]) for i in range(4)]
                    value = norm(family, state)
                    require(value % 2**k == 0, 'low-aspect signed norm conductor')
                    require(abs(value) < 10**12*Fraction(21, 20)**(n-1)*sum(map(abs, row))**4,
                            'low-aspect signed real price')
                    nonzero += value != 0
                require(nonzero > 0, 'low-aspect normal nonzero norm')
    print('Normal spanning tests:', records, flush=True)


def native_inputs():
    inputs = json.loads((BASE/'assets/native_rows.json').read_text())
    require(len(inputs) == 63, 'all retained useful native rows')
    sources, counts = {}, {}
    for record in inputs:
        family, length = record['family'], record['length']
        p, q, k, row = record['p'], record['q'], record['k'], record['row']
        chart = next(chart for pp, qq, chart in NATIVE if (p, q) == (pp, qq))
        key = (family, length, p, q)
        if key not in sources:
            digits, _ = word(family, length)
            states = realized(p, q, digits, chart)
            sources[key] = (digits, states)
        digits, states = sources[key]
        n, r = len(row), len(row)-1
        require(det_odd(digits, n), 'selected useful row has an odd normal window')
        alpha = sum(v*p**j*q**(r-j) for j, v in enumerate(row))
        require(p**k*abs(alpha) > q**(r+k)*sum(map(abs, row)),
                'exact terminal-dominant useful direction')
        paid = full_pair(states, digits, row, p, q, chart, k)
        require(not paid['raw_price_less_than_floor'], 'finite original pays integer floor')
        require(paid['actual_v2'] >= paid['guaranteed_K_after_refund'],
                'complete refunded conductor')
        require(gcd(*paid['primitive_pair']) == 1, 'full original pair is primitive after refund')
        require(all(y > 0 for y in states), 'one positive ordinary finite path')
        a, b, h = chart
        require(h*states[0] == a*paid['N']+b, 'unchanged physical original')
        residue = 106 if p == 243 else 0
        require(all(y % (p-q) == residue for y in states), 'native scalar residue at every endpoint')
        counts[family] = counts.get(family, 0)+1
    require(counts == {'quadratic': 48, 'positive_quartic': 3, 'signed_quartic': 12},
            'native witness family coverage')
    require(len(sources) == 9, 'one fixed original per word and ratio')
    print('Paid native rows:', counts, 'on', len(sources), 'fixed finite originals', flush=True)


def main():
    root_bounds()
    if '--quick' not in sys.argv:
        homogeneous_grids()
    normal_norms_and_rate()
    native_inputs()
    content_and_cycles()
    return finish()


if __name__ == '__main__':
    raise SystemExit(main())
