"""Replay signed affine budgets, exact rounding and paid source transport.

Every retained vector is a witnessed upper bound, not an optimum. Probes
are kept separate from the unchanged ordinary finite sources. No numerical
optimizer, lattice-reduction search or saved success verdict is used.
"""

import importlib.util
import json
import sys
from fractions import Fraction as F
from functools import reduce
from math import comb, gcd, lcm
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
RHO = F(2, 3)
CHECKS = Checker(quiet=True)


def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


PREFIX = load_module('signed_prefix_helpers', HERE.parent / 'prefix' / 'main.py')
PREFIX.CHECKS = CHECKS
conv = PREFIX.convolution
evaluate = PREFIX.evaluate
require = PREFIX.require


def anchor(c0, s=3, u=0):
    if u:
        require(s == 3, 'translated squared anchor is cubic')
        return [0, -3*c0*c0 + 4*u*c0 - u*u, 3*c0 - 2*u, -1, 0]
    return [0] + [(-1)**j * comb(s, j) * c0**(s-j) if j <= s else 0
                  for j in range(1, 5)]


def contact(q, ps, n, order=None):
    order = 2*n - 2 if order is None else order
    require(len(q) == 5 and all(len(p) == n for p in q), 'full polynomial vector')
    require(all(p[-1] == 0 for p in q[1:]), 'normal nonconstant degree defect')
    value = [0] * order
    for p, f in zip(q, ps):
        value = [x+y for x, y in zip(value, conv(p, f, order))]
    require(not any(value), 'complete exact formal contact')


def reconstruct(c, n, aa, x, t=1):
    ps = PREFIX.powers(c, 2*n - 2)
    cols = [(j, a) for j in range(1, 5) for a in range(2, n-1)]
    require(len(x) == len(cols), 'every correction coordinate retained')
    q = [[0] * n for _ in range(5)]
    for j in range(1, 5):
        q[j][0] = t * aa[j]
    for (j, a), v in zip(cols, x):
        q[j][a] = v
    for ell in range(n):
        q[0][ell] = -sum(q[j][a] * ps[j][ell-a]
                        for j in range(1, 5) for a in range(ell+1))
    contact(q, ps, n)
    return q, ps, cols


def budget(c, n, source, q, t=1, s=3, u=0):
    aa = anchor(c[0], s, u)
    x = [q[j][a] for j in range(1, 5) for a in range(2, n-1)]
    rebuilt, ps, cols = reconstruct(c, n, aa, x, t)
    require(rebuilt == q, 'prescribed anchor and determined constant component')
    baseline = sum(aa[j] * (-source)**j for j in range(1, 5)) - sum(
        sum(aa[j]*ps[j][ell] for j in range(1, 5)) * RHO**ell for ell in range(n))
    require(baseline > 0, 'positive complete anchor baseline')
    weights = [RHO**a * ((-source)**j - sum(ps[j][ell] * RHO**ell
                for ell in range(n-a))) for j, a in cols]
    positive = sum(max(0, v*w) for v, w in zip(x, weights))
    harmful = sum(max(0, -v*w) for v, w in zip(x, weights))
    value = F(sum(evaluate(p, n-1) * (-source)**j for j, p in enumerate(q)), 3**(n-1))
    require(value == t*baseline + positive - harmful, 'entire signed source identity')
    if harmful < t*baseline:
        require(value > 0, 'one-sided strict sign certificate')
    price = t + sum(abs(v) * RHO**a for (_, a), v in zip(cols, x))
    return baseline, positive, harmful, price, value, weights


def complete_index(c, n, s=3):
    ps = PREFIX.powers(c, 2*n-2)
    aa = anchor(c[0], s)
    cols = [(j, a) for j in range(1, 5) for a in range(2, n-1)]
    rows = [[ps[j][ell-a] for j, a in cols] + [sum(aa[j]*ps[j][ell] for j in range(1, 5))]
            for ell in range(n, 2*n-2)]
    basis = PREFIX.kernel(rows, len(cols)+1)
    return reduce(gcd, (v[-1] for v in basis), 0)


def check_forms(data, series):
    summaries, indices = [], {}
    expected = {(f, m) for f in ('unit', 'primitive', 'nonliteral_shift')
                for m in ('symmetric_descent', 'one_sided_descent')}
    require(len(data['one_sided']) == len(expected) and
            {(r['family'], r['method']) for r in data['one_sided']} == expected,
            'complete one-sided witness domain')
    for r in data['one_sided']:
        c, source = series[r['family']]
        require(source == int(r['actual_C']) and r['n'] == 32 and r['t'] == 1,
                'unchanged actual source and stated normal box')
        key = r['family'], 32, 3
        if key not in indices:
            indices[key] = complete_index(c, 32)
        require(indices[key] == 1, 'complete integral anchor index, without saturation')
        b, p, h, price, value, _ = budget(c, 32, source, r['Q'])
        integer = value * 3**31
        require(integer.denominator == 1 and integer % 2**62 == 0, 'actual-source integer floor')
        require(h/b == F(r['bad_ratio']) and p/b == F(r['good_ratio']) and
                price == F(r['price']), 'exact retained sign and size costs')
        require(integer // 2**62 == int(r['source_value_over_floor']), 'full source value')
        if h < b:
            require(b+p >= F(2**62, 3**31), 'complete one-sided arithmetic floor')
        if r['method'] == 'one_sided_descent':
            if r['family'] == 'unit':
                require(source.bit_length() == 327 and h/b < F(5, 10**102) and
                        p/b > 10**95 and price**100 < 2**29,
                        'unit actual-source displayed bounds')
                require(h < b < h+p, 'one-sided test succeeds while absolute test fails')
            elif r['family'] == 'primitive':
                require(source.bit_length() == 5152 and h == p == 0 and price == 1,
                        'primitive free cubic anchor')
            else:
                require(source == 6 and h/b < F(66, 1000) and 12 < p/b < 13 and
                        price**20 < 2**101 and integer == 2**62,
                        'nonliteral fixed suffix and exact integer floor')
        summaries.append({'family': r['family'], 'method': r['method'],
                          'harmful_ratio': str(h/b), 'helpful_ratio': str(p/b), 'price': str(price)})
    require(len(data['cone']) == 2 and {r['s'] for r in data['cone']} == {1, 3},
            'two primitive coefficient-cone witnesses')
    for r in data['cone']:
        require(r['family'] == 'primitive' and r['n'] == 32 and r['t'] == 1,
                'stated primitive cone domain')
        c, source = series['primitive']
        _, p, h, price, value, _ = budget(c, 32, source, r['Q'], s=r['s'])
        require(all((-1)**j*v >= 0 for j in range(1, 5) for v in r['Q'][j]),
                'entire nonconstant coefficient cone')
        require(h == 0 and p >= 0 and value > 0 and price == F(r['price']), 'cone sign and full price')
        require((value*3**31) % 2**62 == 0, 'cone actual-source divisibility')
        if r['s'] == 1:
            require(price**1000 < 2**537, 'displayed primitive linear price bound')
            require([r['Q'][j][11] for j in range(5)] == [9, -15, 16, -7, 1],
                    'displayed complete primitive linear factor coefficients')
    return summaries, indices


def check_rounding(data, series, indices):
    vertices = {}
    expected = {(f, n, 0) for f in ('unit', 'nonliteral', 'geometric') for n in (32, 48, 64)}
    expected |= {('native_cycle', n, 0) for n in (32, 64)}
    expected |= {('geometric', n, 1) for n in (32, 48, 64)}
    require(len(data['rational']) == len(expected) and
            {(r['family'], r['n'], r['u']) for r in data['rational']} == expected,
            'complete exact rational vertex domain')
    for r in data['rational']:
        family, n, u = r['family'], r['n'], r['u']
        c = series[family][0]
        x = list(map(F, r['exact_x']))
        q, _, _ = reconstruct(c, n, anchor(c[0], u=u), x)
        b, p, h, _, value, _ = budget(c, n, 3, q, u=u)
        denominator = reduce(lcm, (v.denominator for v in x), 1)
        require(denominator == int(r['vertex_denominator']), 'complete rational denominator')
        require((p+h)/b == F(r['exact_cost_ratio']) and value/b == F(r['exact_positive_ratio']),
                'rational contact and full source-error ratio')
        if family == 'geometric' and u == 0:
            bound, bits = {32: (F(1, 4), 66), 48: (F(72, 100), 620),
                           64: (F(92, 100), 1197)}[n]
            require((p+h)/b < bound and denominator.bit_length() == bits,
                    'displayed geometric rational bounds and paid denominators')
        vertices[family, n, u] = x
    expected = {(f, t) for f in ('unit', 'nonliteral', 'geometric') for t in (1, 16, 256)}
    require(len(data['rounded']) == len(expected) and
            {(r['family'], r['t']) for r in data['rounded']} == expected,
            'complete particular-class rounding domain')
    for r in data['rounded']:
        family, n, t = r['family'], r['n'], r['t']
        require(n == 32 and r['probe_C'] == 3, 'stated rounding probe and order')
        c, actual = series[family]
        key = family, n, 3
        if key not in indices:
            indices[key] = complete_index(c, n)
        require(indices[key] == 1, 'rounding uses the complete integral anchor class')
        b, p, h, _, value, weights = budget(c, n, 3, r['Q'], t)
        x = [r['Q'][j][a] for j in range(1, 5) for a in range(2, n-1)]
        error = sum(abs(v-t*w)*abs(d) for v, w, d in
                    zip(x, vertices[family, n, 0], weights))
        require((p+h)/(t*b) == F(r['cost_ratio']) and error/(t*b) == F(r['round_error_ratio'])
                and value/(t*b) == F(r['probe_value_ratio']), 'exact selected-class rounding costs')
        require(p+h <= t*sum(abs(v*d) for v, d in zip(vertices[family, n, 0], weights))+error,
                'particular-class triangle inequality')
        probe_i = value*3**31
        require((probe_i % 2**62 == 0) == r['probe_divisible'], 'probe is not silently an ordinary source')
        actual_i = sum(evaluate(q, 31)*(-actual)**j for j, q in enumerate(r['Q']))
        require(actual_i % 2**62 == 0, 'separate unchanged ordinary finite source')


def rational_cone(data, series):
    expected = {(f, n, s) for f in ('unit', 'primitive', 'nonliteral', 'geometric')
                for n in (24, 32, 48) for s in (1, 3)}
    expected -= {('primitive', 24, 1), ('nonliteral', 48, 1), ('nonliteral', 48, 3)}
    require(len(data) == len(expected) and {(r['family'], r['n'], r['s']) for r in data} == expected,
            'complete retained rational cone domain, without numerical absence claims')
    for r in data:
        c, n, s = series[r['family']][0], r['n'], r['s']
        require(r['T'] == 2, 'retained rational cone cutoff')
        x = list(map(F, r['x']))
        q, _, cols = reconstruct(c, n, anchor(c[0], s), x)
        require(all((-1)**j*v >= 0 for j in range(1, 5) for v in q[j]),
                'exact rational coefficient-cone signs')
        require(sum(abs(v)*RHO**a for (_, a), v in zip(cols, x)) == F(r['cost']),
                'full rational cone weighted price')
        require(reduce(lcm, (v.denominator for v in x), 1) == int(r['denominator']),
                'all rational cone denominator factors retained')


def dual_and_periodic():
    for r in (6, 20, 80):
        a, b = 2*(2**r-1), 2**(r+1)
        c = [1, 0, a] + [0]*7 + [b] + [0]*20
        ps = PREFIX.powers(c, 16)
        cols = [(j, ell) for j in range(1, 5) for ell in range(3, 7)]
        row = [ps[j][8-ell] for j, ell in cols]
        phi = [comb(j, 2) if ell == 4 else 0 for j, ell in cols]
        representative = [-F(j, a) if ell == 6 else 0 for j, ell in cols]
        require(all(F(v, a*a) == p-q for v, p, q in zip(row, phi, representative)),
                'short dual identity on the entire homogeneous kernel')
        q = [[0]*8 for _ in range(5)]
        q[0][4], q[0][6], q[1][4], q[1][6], q[2][4] = 1, a, -2, -a, 1
        contact(q, ps, 8)
        require(sum(phi[i]*q[j][ell] for i, (j, ell) in enumerate(cols)) == 1,
                'nonzero integral dual witness')
        base = [[0]*8 for _ in range(5)]
        base[0][3], base[0][5], base[1][3], base[1][5], base[2][3] = 1, a, -2, -a, 1
        separator = [conv(p, [-2, 3], 8) for p in base]
        contact(separator, ps, 8, 15)
        require(all(evaluate(p, 7) == 0 for p in separator) and
                sum(phi[i]*separator[j][ell] for i, (j, ell) in enumerate(cols)) == 3,
                'dual lies outside every source-evaluation span')
        cubic = [[0]*8 for _ in range(5)]
        cubic[0][0], cubic[0][6] = 1, a**3
        cubic[1][0], cubic[2][0], cubic[3][0] = -3, 3, -1
        contact(cubic, ps, 8)
        require(sum((q/RHO**ell)**2 for (_, ell), q in zip(cols, representative))
                == F(30, a*a*RHO**12), 'dual weighted Euclidean norm')
    n, k = 24, 11
    c = [2**(ell//2) if ell % 2 == 0 else 0 for ell in range(2*n-2)]
    q = [[0]*n for _ in range(5)]
    q[1][0], q[1][2*k] = -1, 2**k
    for i in range(k):
        q[0][2*i] = 2**i
    contact(q, PREFIX.powers(c, 2*n-2), n)
    value = F(sum(evaluate(p, n-1)*(-3)**j for j, p in enumerate(q)), 3**(n-1))
    require(value == (1-F(8, 9)**k)*12 > 0 and 2*n-2 > n-1+8,
            'mixed-sign periodic repair and positive-pole degree condition')


def paid_tail(r, source_record):
    e, o, n = r['E'], r['O'], r['tail_n']
    require((e, o, n, r['root_n']) == (1, 6, 32, 56), 'stated actual unit cut')
    source, tail_source = int(r['C']), int(r['Ce'])
    require(source == int(source_record['exit'])+1 and source+1 == 2**e*RHO**o*tail_source,
            'same original source in the return identity')
    tail_record = {'exit': str(tail_source-1), 'initial_depth': o, 'blocks': source_record['blocks'][1:]}
    tail_c, _ = PREFIX.literal_source(tail_record, 2*n-2)
    contact(r['tail_Q'], PREFIX.powers(tail_c, 2*n-2), n)
    d, k = n-1, 4
    degree = d+k*o
    rebuilt = [[0]*(degree+1) for _ in range(5)]
    for j, q in enumerate(r['tail_Q']):
        for ell in range(j+1):
            factor = comb(j, ell)*(-1)**(j-ell)*2**(e*(k-j))
            shift = o*(k-j)
            for a, v in enumerate(q):
                rebuilt[ell][a+shift] += factor*v
    require(rebuilt == r['root_H'], 'entire binomial return without a lost divisor')
    root_c, _ = PREFIX.literal_source(source_record, 2*(degree+1)-2)
    contact(rebuilt, PREFIX.powers(root_c, 2*(degree+1)-2), degree+1, 2*n-2+k*o)
    it = sum(evaluate(q, d)*(-tail_source)**j for j, q in enumerate(r['tail_Q']))
    ir = sum(evaluate(q, degree)*(-source)**j for j, q in enumerate(rebuilt))
    require(it % 2**62 == 0 and ir == 2**(k*(e+o))*it, 'paid binary and ternary evaluation return')
    nt = sum(tail_source**j*abs(v)*RHO**a for j, q in enumerate(r['tail_Q']) for a, v in enumerate(q))
    nr = sum(source**j*abs(v)*RHO**a for j, q in enumerate(rebuilt) for a, v in enumerate(q))
    require(nr <= (2**e*RHO**o)**k*nt, 'complete source-weighted norm return')
    require((2*n-2+k*o, 2*n-2+k*(e+o), 2*degree) == (86, 90, 110),
            'contact and valuation guarantees do not claim root normal contact')


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    sys.set_int_max_str_digits(0)
    summary, results = Checker(), {}
    try:
        data = json.loads((HERE / 'assets' / 'witnesses.json').read_text())
        sources = json.loads((HERE.parent / 'prefix' / 'assets' / 'witnesses.json').read_text())['sources']
        series = PREFIX.families(sources, 200)
        support = [0, 16]
        while support[-1] < 200:
            support.append(3*support[-1]//2)
        phases = [1] + [(3**a).bit_length()-1-a for a in support[1:]]
        blocks, previous = [], 0
        for j in range(len(support)-1):
            blocks.append([phases[j]-previous, support[j+1]-support[j]])
            previous = phases[j]
        require(data['geometric_source']['blocks'] == blocks and
                data['geometric_source']['initial_depth'] == 4, 'stated geometric literal prefix')
        series['geometric'] = PREFIX.literal_source(data['geometric_source'], 200)
        series['nonliteral_shift'] = (series['nonliteral'][0][1:], 6)
        require(series['nonliteral'][0][0] == 1 and
                (evaluate(series['nonliteral_shift'][0], 198)+6*3**198) % 2**199 == 0,
                'fixed suffix of the nonliteral dyadic source')
        results['one_sided'], indices = check_forms(data, series)
        check_rounding(data, series, indices)
        rational_cone(data['rational_cone'], series)
        dual_and_periodic()
        paid_tail(data['tail'], sources['unit'])
        sys.path.insert(0, str(HERE.parent))
        controls = load_module('signed_native_controls', HERE.parent / 'main.py')
        controls.native_controls()
        results['indices'] = [{'family': f, 'n': n, 's': s, 'index': str(v)}
                              for (f, n, s), v in indices.items()]
        summary.check('all exact signed-source witnesses and control identities', CHECKS.passed)
    except (ArithmeticError, ValueError, KeyError, RuntimeError) as error:
        summary.check('signed-source evidence completed', False, str(error))
    output = HERE.parent / 'output'
    output.mkdir(exist_ok=True)
    (output / 'signed.json').write_text(json.dumps(results, indent=2)+'\n')
    print(CHECKS.summary())
    return summary.finish()


if __name__ == '__main__':
    sys.exit(main())
