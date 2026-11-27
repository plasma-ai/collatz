"""Exact finite evidence for cyclic arithmetic exchanges and return obstructions.

From the repository root:
uv run --no-sync python wiki/research/models_computation/arithmetic_frieze/evidence/main.py

Checks the complete symbolic cyclic LP patterns in ranks 2--4, unit relays
and terminal polygons, terminal-exit formulas, independent-set mutations
through rank 6, native seam controls and the integer eligibility bound through
length 10000, complete local-unit and coupled-gate sweeps, 4352 short-Plucker
incidences, positive geometric witnesses, and exact overshift trajectories.
Inputs are embedded or in assets/plucker_29.json. Arithmetic is integer,
Fraction, or symbolic rational arithmetic over Z[m], using SymPy. No source
PDF, private path, network, numerical solver, or cached output is needed.
Expected runtime: a few minutes. Finite symbolic checks do not prove the
general-rank statements; the claim proofs supply those arguments. No check
establishes the general LP Laurent property or an integer-cycle descent.
"""

from contextlib import redirect_stdout
from fractions import Fraction as Q
from io import StringIO
from itertools import combinations
import json
from math import prod
from pathlib import Path

import sympy as s
from tools import Checker, evidence_parser
from util import (check_aux_returns, gate_calibrations, seam_decoder,
                  terminal_exit_wall, unit_relay, valuation_cover)
from util.lp import calibration, check_pattern, mutate
from util.plucker import det_small, search


FIXTURES = (
    (3, -1, (5, 7), (1, 2), -1),
    (3, -1, (17, 25, 37, 55, 41, 61, 91), (1, 1, 1, 2, 1, 1, 4), -139),
    (5, 1, (13, 33, 83), (1, 1, 5), 3),
    (5, 1, (17, 43, 27), (1, 3, 3), 3),
    (3, 1, ('19/5', '31/5', '49/5'), (1, 1, 3), 5),
    (3, 1, ('5/7', '11/7'), (1, 3), 7),
    (3, 1, (1, 1, 1), (2, 2, 2), 37),
)


def require(ok, message):
    if not ok:
        raise ValueError(message)


def odd_step(x, m=3, c=1):
    x = Q(x)
    require(x > 0 and x.numerator % 2 and x.denominator % 2, 'positive odd input')
    y, exponent = m*x+c, 0
    require(y > 0, 'positive numerator')
    while y.numerator % 2 == 0:
        y /= 2
        exponent += 1
    require(exponent >= 1, 'positive exponent')
    return y, exponent


def check_finite_pattern():
    for n, count in ((2, 5), (3, 10), (4, 19)):
        result = check_pattern(n)
        require(result['clusters'] == count, ('cluster coverage', n))
        require(result['directed_mutations'] == n*count, ('edge coverage', n))


def check_controls():
    for m, c, raw, exponents, determinant in FIXTURES:
        values = list(map(Q, raw))
        for i, x in enumerate(values):
            y, a = odd_step(x, m, c)
            require((y, a) == (values[(i+1) % len(values)], exponents[i]),
                    ('actual native edge', m, c, x))
        data = calibration(values, m, c)
        require(Q(data['D']) == determinant, ('closure determinant', raw))
    source = [31, 47, 71, 107, 161, 121, 91, 137, 103]
    data = calibration(source)
    require(data['D'] == '797' and not data['unit_variables'], 'nonunit frieze')
    require(data['all_positive_integral'], 'integral frieze')
    require([(3*x+1)//source[(i+1) % len(source)] for i, x in enumerate(source)]
            == [2, 2, 2, 2, 4, 4, 2, 4, 10], 'nondyadic fixture')
    require(odd_step(Q(103))[0] == 155, 'fixture is not a Collatz cycle')


def check_paths_and_product_sweeps():
    for values in ([7, 11, 17], [11, 17, 13], [7, 11, 17, 13]):
        n = len(values)-1
        m, start = s.symbols('m start')
        slots = s.symbols('z:'+str(n))
        polys = tuple(m*(start if i == 0 else slots[i-1])+1 for i in range(n))
        current = list(map(s.Integer, values[1:]))
        for i in range(n):
            polys, expression = mutate(polys, slots, m, i)
            current[i] = s.cancel(expression.subs(
                {m: 3, start: values[0], **dict(zip(slots, current))}, simultaneous=True))
            require(current[i] == Q(3*values[i]+1, values[i+1]), 'literal path divisor')
    m = s.Symbol('m')
    slots = s.symbols('z:4')
    polys = tuple([m*slots[3]*slots[(i-1) % 3]+1 for i in range(3)]
                  + [prod(slots[:3])+1])
    for source, coefficient, expected in (
        ([13, 33, 83], 5, [2771, 1081, 36257, 235112]),
        ([17, 43, 27], 5, [1169, 461, 20177, 32042]),
        ([1, 1, 1], 3, [5, 5, 49, 76]),
    ):
        current, _ = evaluate_word(polys, slots, m, source+[1], coefficient,
                                    [3, 0, 1, 2, 3])
        require(current == expected, 'complete single product-gate sweep')


def evaluate_word(polys, slots, m, source, coefficient, word):
    values = list(map(s.Rational, source))
    for i in word:
        polys, expression = mutate(polys, slots, m, i)
        values[i] = s.cancel(expression.subs(
            {m: coefficient, **dict(zip(slots, values))}, simultaneous=True))
    return values, polys


def check_local_and_coupled_gates():
    m = s.Symbol('m')
    slots = s.symbols('z:6')
    xx, uu = slots[:3], slots[3:]
    base = tuple([m*uu[i]*xx[(i-1) % 3]+1 for i in range(3)]
                 + [x+1 for x in xx])
    cases = (([13, 33, 83], 5, [33, 3, 67, 32, 2, 3]),
             ([17, 43, 27], 5, [9, 3, 19, 8, 2, 3]),
             ([1, 1, 1], 3, [5, 5, 53, 4, 4, 37]))
    word = [j for i in range(3) for j in (3+i, i, 3+i)]
    for source, coefficient, expected in cases:
        values, _ = evaluate_word(base, slots, m, source+[1]*3, coefficient, word)
        require(values == expected, ('local-unit sweep', source))
        require((coefficient*values[0]+1)/values[1] not in (2, 4, 8, 16, 32),
                'failed first native edge')
    values, _ = evaluate_word(base, slots, m, [13, 33, 83, 1, 1, 1], 5,
                              [3, 4, 5, 0, 1, 2, 3, 4, 5])
    require(values == [33, 3, 172, 163, 67, 3], 'layered sweep')

    slots = s.symbols('z:5')
    xx, u, v = slots[:3], slots[3], slots[4]
    base = tuple([m*u*v*xx[(i-1) % 3]+1 for i in range(3)]
                 + [prod(xx)+1, xx[0]+xx[1]])
    cases = (([13, 33, 83], 5, [17, 43, 27]),
             ([17, 43, 27], 5, [33, 107, 35]),
             ([1, 1, 1], 3, [17, 637, 5]),
             ([Q(19, 5), Q(31, 5), Q(49, 5)], 3,
              [Q(39, 5), Q(189, 5), Q(43, 5)]))
    for source, coefficient, expected in cases:
        values, _ = evaluate_word(base, slots, m, source+[1, 1], coefficient,
                                  [1, 2, 3, 0])
        decoded = [values[3], values[0], 1+values[1]*(values[3]-values[1]*values[2])]
        require(decoded == expected, ('coupled decoder', source))
        if source[0] == 13:
            require(all(odd_step(Q(x), 5)[0] == Q(decoded[(i+1) % 3])
                        for i, x in enumerate(decoded)), 'whole native control output')
            require(max(decoded) < max(source) and not set(decoded) & set(source),
                    'strict disjoint control descent')
        else:
            require(odd_step(Q(decoded[0]), coefficient)[0] != Q(decoded[1]),
                    'explicit failed native decoder edge')
    values, _ = evaluate_word(base, slots, m, [13, 33, 83, 1, 1], 5, [4, 1])
    require(values[1] == 27, 'third decoded label occurs in the same LP object')


def check_geometry():
    expected = {(3, 0): 0, (3, 1): 48, (3, 2): 320,
                (4, 0): 48, (4, 1): 640, (4, 2): 1120}
    total = 0
    for k in (3, 4):
        for new in (0, 1, 2):
            for data in ((7, 11, 2, 17, 2), (11, 17, 2, 13, 4)):
                count, conflicts, statuses = search(k, *data, new_count=new)
                require(count == expected[k, new], ('incidence coverage', k, new))
                require(statuses == ({'interval_refuted': count} if count else {}),
                        ('interval refutations', k, new))
                require(count > 0 or conflicts > 0, 'empty incidence census')
                total += count
    require(total == 4352, 'total distinct compatible incidences')
    asset = json.loads((Path(__file__).parent/'assets/plucker_29.json').read_text())
    columns = {int(k): v for k, v in asset['columns'].items()}
    minors = {a: det_small([[columns[j][i] for j in a] for i in range(3)])
              for a in combinations(range(7), 3)}
    require(len(minors) == 35 and min(minors.values()) >= 1, 'positive 29-prefix witness')
    require(all(minors[tuple(a)] == value for a, value in asset['fixed']),
            'prescribed two diamonds in the positive witness')
    columns = ((1, 0, 0), (0, 1, 0), (0, 0, 1), (1, -5, 8), (1, -2, 3))
    minors = {a: det_small([[columns[j][i] for j in a] for i in range(3)])
              for a in combinations(range(5), 3)}
    require(min(minors.values()) > 0 and len(minors) == 10, 'even middle-label counterexample')


def check_monodromy_and_rank_two():
    b0, b1, b2 = [s.Matrix(a) for a in
                  ([[2, 7], [3, 11]], [[2, 11], [3, 17]], [[4, 17], [3, 13]])]
    gamma = b0.inv()*b2
    require(gamma == s.Matrix([[23, 96], [-6, -25]]), 'full-basis transition')
    require(gamma.det() == 1 and s.trace(gamma) == -2, 'unequal exponents not hyperbolic')
    require(b0*gamma == b2, 'decoder is full matrix multiplication')
    require((b0.inv()*b1)*(b1.inv()*b2)*(b2.inv()*b0) == s.eye(2), 'telescoping closure')
    require(Q(23*7+96, -6*7-25) == Q(-257, 67), 'fractional-linear action is not the decoder')
    for source, expected in (([13, 33, 83], Q(-43, 11869)),
                             ([17, 43, 27], Q(-29, 6579))):
        shear = -sum(Q(1, x*source[(i+1) % 3]) for i, x in enumerate(source))
        require(shear == expected, 'nonintegral forced shared-arc monodromy')
    for m, a, b, coefficient, expected in ((3, 2, 1, 4, [2, 1, 2, 7, 26, 97]),
                                          (5, 3, 2, 3, [3, 2, 3, 7, 18, 47])):
        values = [a, b]
        for _ in range(4):
            a, b = b, coefficient*b-a
            require(a*a+b*b+m == coefficient*a*b, 'preserved rank-two invariant')
            values.append(b)
        require(values == expected, 'frozen-coefficient maximum stagnation')


def overshift(source, m):
    source = list(map(Q, source))
    exponents = [odd_step(x, m)[1] for x in source]
    require(all(odd_step(x, m)[0] == source[(i+1) % len(source)]
                for i, x in enumerate(source)), 'overshift source is a whole cycle')
    determinant = 2**sum(exponents)-m**len(source)
    b, residue = 1, 2 % determinant
    while residue != 1:
        require(b < 100000, 'multiplicative-order bound exhausted')
        b, residue = b+1, 2*residue % determinant
    t = (2**b-1)//determinant
    x = source[0]+t*2**sum(exponents[:-1])
    path, seen = [], {}
    while x not in seen:
        require(len(path) < 512 and max(abs(x.numerator).bit_length(),
                                      x.denominator.bit_length()) <= 4096,
                'native-return probe exhausted its bound')
        seen[x] = len(path)
        path.append(x)
        x = odd_step(x, m)[0]
    return path, path[seen[x]:]


def check_overshifts():
    cases = ((['19/5', '31/5', '49/5'], 3, ['23/5', '37/5', '29/5']),
             (['23/5', '37/5', '29/5'], 3, ['1/5']),
             (['5/7', '11/7'], 3, ['5/7', '11/7']),
             ([13, 33, 83], 5, [17, 43, 27]),
             ([17, 43, 27], 5, [33, 83, 13]),
             ([1, 1, 1], 3, [1]))
    for source, m, expected in cases:
        path, cycle = overshift(source, m)
        require(cycle == list(map(Q, expected)), ('actual overshift return', source))
        if source == [1, 1, 1]:
            require(path[0] == 29716530481 and len(path) == 88, 'terminal overshift witness')


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    legs = (
        ('complete finite LP patterns in ranks 2--4', check_finite_pattern),
        ('whole native controls and nondyadic frieze', check_controls),
        ('literal path gadgets and complete product-gate sweeps', check_paths_and_product_sweeps),
        ('unit-moving pentagons', unit_relay.run),
        ('full terminal pentagon, hexagon, octagon', check_aux_returns.run),
        ('terminal-exit symbolic formulas and exact inequalities', terminal_exit_wall.run),
        ('independent-set symbolic normalization through rank 6', valuation_cover.run),
        ('native seam decoder and eligibility through length 10000', seam_decoder.run),
        ('complete local and coupled gate sweeps', check_local_and_coupled_gates),
        ('literal prefixes, rational and signed gate calibrations', gate_calibrations.run),
        ('4352 exact Plucker refutations and positive witnesses', check_geometry),
        ('telescoping and frozen-coefficient controls', check_monodromy_and_rank_two),
        ('all six overshift trajectory first tests', check_overshifts),
    )
    for name, run in legs:
        print('Checking:', name, flush=True)
        try:
            with redirect_stdout(StringIO()):
                run()
        except Exception as exc:
            checker.check(name, False, repr(exc))
        else:
            checker.check(name, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
