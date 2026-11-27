"""Declared finite controls for Abel cones, projected images and odd lifting."""

import json
from fractions import Fraction as F
from itertools import combinations
from math import gcd, lcm, log2
from pathlib import Path

from flint import fmpz_mat

from .checks import require
from .finite import (common_image, data, integer_partials, kernel, partials,
                     pullback, record)
from .lifting import case_data, odd_lift
from .words import affine, orbit_tape, stage, valuation


def paired(bits):
    return [[int(v) for v in ('1101110' if bit == 0 else '1110110')]
            for bit in bits]


def actual_data(source, r, a=3):
    tape, states = orbit_tape(source, 10*r, a)
    blocks = [tape[i:i+10] for i in range(0, len(tape), 10)]
    odd = round(sum(tape)/r)
    if F(2)**10 >= F(a)**odd:
        odd += 1
    return data(blocks, 10, odd, a), states


def counterexamples(inputs):
    base = [int(x) for x in '0111101010010000']
    weights = [-3, -7, -9, -7, -4]
    for stretch in (1, 2, 4, 8):
        bits = [v for v in base for _ in range(stretch)]
        ws = [v for v in weights for _ in range(stretch)]
        increments = [sum(ws[j]*(bits[t+j+1]-bits[t+j])
                          for j in range(5*stretch)) for t in range(11*stretch)]
        require(min(increments) > 0, 'nonnegative-kernel strict separator')
        if stretch == 1:
            require(increments == [1, 3, 6, 1, 2, 2, 1, 1, 1, 2, 4],
                    'displayed strict separator values')
    repaired = []
    require([z['stretch'] for z in inputs['stretched_repairs']] == [1, 2, 4],
            'all retained stretch repairs')
    for case in inputs['stretched_repairs']:
        bits = [0]+[v for v in base for _ in range(case['stretch'])]
        q = case['Q']
        d = data(paired(bits), 7, 5)
        rec = record(q, d, len(q)-1, len(bits))
        require(rec['cone'] and max(map(abs, q)) == 789, 'full-cone signed repair')
        repaired.append(rec['precision']-log2(rec['A']+rec['B']))
    d = data(paired([0, 1, 1, 0]), 7, 5)
    basis = kernel(d, 2, 4)
    q = [251, -538, 251]
    require(len(basis) == 1 and basis[0] in (q, [-v for v in q]),
            'entire four-block kernel has the displayed generator')
    require(partials(q, d['alpha']) == [F(251), F(-7871, 243), F(2199731, 59049)],
            'four-block weighted partial sums')
    rec = record(q, d, 2, 4)
    require(not rec['cone'] and rec['nv'], 'full cone fails but NV holds')
    require((rec['A'], rec['B'], rec['precision']) == (2199731, 5805151, 28),
            'four-block primitive image and precision')
    deposits = [affine(w)[1] for w in d['blocks']]
    require(deposits == [287, 251, 251, 287], 'paired block deposits')
    filt = [-6*deposits[t]+7*deposits[t+1] for t in range(3)]
    require(filt == [35, 251, 503] and
            all(128*filt[t+1] >= 243*filt[t] for t in range(2)),
            'four-block increasing dual filter')
    fixed = record(inputs['four_block_degree_three'], d, 3, 4)
    require(fixed['cone'] and F(2)**fixed['precision'] > 200*(fixed['A']+fixed['B']),
            'same-word degree-three repair has gain above 200')
    return dict(stretch_surpluses=repaired,
                four_block_surplus=rec['precision']-log2(rec['A']+rec['B']),
                degree_three_surplus=fixed['precision']-log2(fixed['A']+fixed['B']))


def image_controls(inputs):
    results = []
    for source, a in [(n, 3) for n in (1, 3, 27, 21845, 2**30)]+[(13, 5)]:
        d, _ = actual_data(source, 20, a)
        basis = kernel(d, 12, 20)
        pairs, precision = common_image(basis, d, 12, 20)
        require(fmpz_mat(pairs).rank() == 1, 'whole control image has rank one')
        require(all(A*source+B == 0 for A, B in pairs),
                'every control kernel vector vanishes at the fixed source')
        for q in basis:
            record(q, d, 12, 20, source)
        results.append(dict(source=source, multiplier=a, dimension=len(basis),
                            precision=precision, normalization_odd=d['odd']))
    for case in inputs['signed_cone']:
        source = int(case['source'].split('_')[-1])
        require(source in (-5, -17), 'declared negative signed-cycle control')
        tape, _ = orbit_tape(source, 200)
        signed, _ = orbit_tape(-source, 200, 3, -1)
        require(tape == signed, 'signed cycle reflection')
        d = data([tape[i:i+10] for i in range(0, 200, 10)], 10, 7)
        rec = record(case['Q'], d, 12, 20, source)
        require(rec['cone'] and rec['A']*source+rec['B'] == 0,
                'negative-source zero form survives cone certificate')
    require(len(inputs['signed_cone']) == 2, 'both signed cycle certificates')
    d, states = actual_data(1410123943, 32)
    basis = kernel(d, 19, 32)
    pairs, _ = common_image(basis, d, 19, 32)
    require(fmpz_mat(pairs).rank() == 2, 'distinct actual control image has rank two')
    rows = [list(row) for row in zip(*[integer_partials(q, d['alpha']) for q in basis])]
    rows = [[x//gcd(*row) for x in row] if any(row) else row for row in rows]
    weights = [F(v) for v in inputs['actual_dual']]
    require(len(weights) == len(rows)-1 and min(weights) >= 0,
            'nonnegative actual-control dual weights')
    require(all(sum(w*row[j] for w, row in zip(weights, rows[:-1]))+rows[-1][j] == 0
                for j in range(len(basis))), 'exact full-cone infeasibility identity')
    require(len(set(states)) == len(states) and states[-1] == 10354333904774
            and max(states) == 3562942561397226080, 'stated distinct finite history')
    for case in inputs['lifts']:
        if case['label'] not in ('random23', 'five_7'):
            continue
        d, prefix = case_data(case)
        basis = kernel(d, case['p'], case['r'])
        pairs, precision = common_image(basis, d, case['p'], case['r'], prefix)
        index = gcd(*(abs(x[0]*y[1]-x[1]*y[0]) for x, y in combinations(pairs, 2)))
        require(gcd(*(x for pair in pairs for x in pair)) == 1,
                'primitive common image entries')
        expected = 3*2**(139 if case['r'] == 20 else 223)
        if case['label'] == 'five_7':
            expected = 5**6*2**320
        require(index == expected, 'exact displayed image lattice index')
        results.append(dict(label=case['label'], r=case['r'],
                            index=str(index), precision=precision))
    return results


def growth_and_gauge():
    checked = []
    for source in (1, 3, 27, 21845, 2**30, 1410123943, 70141259775,
                   1980976057694848447):
        tape, states = orbit_tape(source, 1600)
        seen, normalized, odd, count = set(), F(source), 0, 0
        for bit, state in zip(tape, states):
            if state in seen:
                break
            seen.add(state)
            if bit:
                normalized *= 1+F(1, 3*state)
                odd += 1
            require(normalized**9 <= 3**9*source**9*max(1, odd),
                    'exact polynomial bound on a distinct prefix')
            count += 1
        checked.append(dict(source=source, distinct_steps=count))
    for k in (0, 1, 10):
        d = data([[1], [1], [0]], 1, 1+k)
        basis = [[1, 0, 0], [0, 1, -3**k]]
        for q in basis:
            record(q, d, 2, 3)
        require(len(kernel(d, 2, 3)) == 2, 'raw-balance example has rank-two kernel')
    transported = 0
    for source, a in ((27, 3), (1410123943, 3), (7, 5)):
        d, _ = actual_data(source, 20, a)
        basis = kernel(d, 12, 20)
        for de, do in ((0, -1), (0, 1), (1, 0), (-1, 0), (1, 1)):
            new = data(d['blocks'], d['ell']+de, d['odd']+do, a)
            kappa = F(a)**do/F(2)**de
            for q in basis:
                raw = [F(v)*kappa**i for i, v in enumerate(q)]
                denominator = lcm(*(v.denominator for v in raw))
                qq = [int(v*denominator) for v in raw]
                before = record(q, d, 12, 20, source)
                after = record(qq, new, 12, 20, source)
                require(before == after, 'primitive image precision and certificates are gauge invariant')
                transported += 1
    return dict(distinct_prefixes=checked, transported_forms=transported)


def formal_controls(inputs):
    cases = inputs['formal_forms']+[z for z in inputs['lifts'] if z['label'] == 'square']
    require([z['label'] for z in cases] == ['L4901_k1', 'L4901_k2', 'square'],
            'all three formal functional controls')
    results = []
    for case in cases:
        d, prefix = case_data(case)
        word = prefix+[v for block in d['blocks'] for v in block]
        family = 'L4902' if case['label'] == 'square' else case['label']
        canonical = [v for j in range(2*case['r']+2) for v in stage(j, family)]
        require(word == canonical[:len(word)], 'complete canonical formal fixture prefix')
        rec = pullback(record(case['cone_point'], d, case['p'], case['r']),
                       prefix, d['a'], d['b'])
        require(rec['cone'] and [rec['A'], rec['B']] == list(map(int, case['target'])),
                'formal cone point and original primitive image')
        A0, B0, modulus = affine(word)
        residue = (-B0*pow(A0, -1, modulus)) % modulus
        value = rec['A']*residue+rec['B']
        require(value == 0 or valuation(value) >= rec['precision'],
                'formal original-prefix divisibility without an infinite realizer')
        results.append(dict(family=family, r=case['r'], prefix_length=len(prefix),
                            precision=rec['precision'],
                            surplus=rec['precision']-log2(rec['A']+rec['B'])))
    return results


def run():
    path = Path(__file__).resolve().parents[1]/'assets'/'cone_inputs.json'
    inputs = json.loads(path.read_text())
    require([(z['label'], z['r']) for z in inputs['lifts']] ==
            [('random23', 20), ('random23', 32), ('tm23', 32), ('square', 20),
             ('actual_1410123943', 20), ('five_7', 32)], 'complete six-image input domain')
    for case in inputs['lifts']:
        require(case['grid_primes'] == ([3, 5] if case['label'] == 'five_7' else [3]),
                'exact declared odd-grid coverage')
    results = dict(counterexamples=counterexamples(inputs),
                   images=image_controls(inputs), growth_gauge=growth_and_gauge(),
                   formal_controls=formal_controls(inputs))
    results['lifts'] = [odd_lift(case, prime)
                        for case in inputs['lifts'] for prime in case['grid_primes']]
    require(len(results['lifts']) == 7, 'all seven odd-grid lifts completed')
    return results
