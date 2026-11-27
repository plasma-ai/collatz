"""Exact pair-only norm-gap refutation and cyclic-block selection tests.

Run from the repository root:
uv run --no-sync python -O wiki/theory/g0_cycles/L2301_pair_norm_gap_supplier/evidence/main.py

Reconstruct the held primitive positive rational word P; check all 46665
ordinary pairs and every gap between their distinct exact two-prime norms.
Check that all 4728720 canonical triangles are nonzero and nonstrict; replay
two explicit close-norm canonical triangles and a bounded four-point repair.
Check W1's entire one-step aligned-unit family on constant-block increments,
the all-exponent boundary equations and gcd identity on W1--W4, and the four
literal integer controls. All arithmetic deciding an obligation is exact.
Standard library, tools.Checker and the shared util/circuits.py. Inputs resolve
from this file; no scratch or search output is read. Expected runtime below
thirty seconds, memory below 128 MiB. No uniform selector or integer-cycle
exclusion is asserted. The block-pair test covers aligned unit sums/differences,
not arbitrary unit multipliers or iterated arithmetic.
"""
from fractions import Fraction
from itertools import combinations
from math import gcd, lcm
from pathlib import Path
import json
import sys

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
sys.path.insert(0, str(ROOT / 'wiki/research/g0_cycles/dyadic_hole_lifting/evidence'))
from util import circuits  # noqa: E402

CHECKER = Checker(quiet=True)


def need(ok, message):
    CHECKER.check(message, ok)
    if not ok:
        raise ArithmeticError(message)


def expand(runs):
    return [a for a, count in runs for _ in range(count)]


def load(name):
    if name == 'P':
        path = HERE / 'assets/pair_gap_word.json'
    else:
        claim = 'L2289_global_lowbit_selector' if name in ('W1', 'W2') else 'L2300_distinct_small_norm_supplier'
        path = ROOT / f'wiki/theory/g0_cycles/{claim}/evidence/assets/refuting_words.json'
    return expand(json.loads(path.read_text())[name])


def pair_refutation():
    w = load('P')
    need(len(w) == 306 and sum(w) == 485, 'P: period 306, total exponent 485')
    xs, us, ts = circuits.cycle(w)
    need(min(xs) > 1 and len(set(xs)) == 306, 'P: primitive positive literal source above one')
    d = lcm(*(x.denominator for x in xs))
    need(gcd(d, 6) == 1 and d.bit_length() == 476, 'P: reduced denominator has 476 bits and is prime to six')
    need(all(x.denominator == d for x in xs), 'P: every state has the common reduced denominator')
    ns = [int(x*d) for x in xs]
    values = {}
    count, ok = 0, True
    for i, j in combinations(range(len(w)), 2):
        v = ns[i]-ns[j]
        s = circuits.strip23(v)
        ok = ok and v != 0 and s >= d
        values.setdefault(s, (i, j))
        count += 1
    need(count == 46665 and ok, 'P: every ordinary pair is nonzero with norm at least one')
    ordered = sorted(values)
    need(len(ordered) >= 2, 'P: at least two distinct pair norms')
    gap, a, b = min((v-u, u, v) for u, v in zip(ordered, ordered[1:]))
    need(gap >= 2*d, 'P: every distinct pair-norm gap is at least two')
    need(Fraction(2739, 1000) < Fraction(gap, d) < Fraction(2740, 1000),
         'P: global smallest pair-norm gap lies in (2.739,2.740)')
    need(Fraction(6438, 1000) < Fraction(ordered[0], d) < Fraction(6439, 1000),
         'P: smallest pair norm lies in (6.438,6.439)')
    need([values[a], values[b]] == [(2, 4), (0, 14)], 'P: stated closest norm representatives')
    need(Fraction(1735) < min(xs) < Fraction(1736), 'P: minimum state lies in (1735,1736)')
    return {'pair_members': count, 'pair_classes': len(ordered),
            'minimum_norm': str(Fraction(ordered[0], d)), 'minimum_gap': str(Fraction(gap, d)),
            'minimum_norm_approx': float(Fraction(ordered[0], d)),
            'minimum_gap_approx': float(Fraction(gap, d))}


def block_tests(name, w, q=3, c=1, expected_states=None):
    xs, _, _ = circuits.cycle(w, q, c)
    if expected_states is not None:
        need(xs == expected_states, f'{name}: retained literal integer control')
    k = len(w)
    d = lcm(*(x.denominator for x in xs))
    ns = [int(x*d) for x in xs]
    starts = [i for i in range(k) if w[i] != w[(i-1) % k]]
    need(bool(starts), f'{name}: nonconstant exponent word')
    deltas = [xs[(i+1) % k]-xs[i] for i in range(k)]
    need(all(deltas), f'{name}: nonzero adjacent increments')
    for i in range(k):
        j, t = (i+1) % k, (i+2) % k
        v, z = ns[j]-ns[i], ns[t]-ns[j]
        need(gcd(v, ns[j]) == 1, f'{name}: reduced adjacent numerator coprimality')
        jump = abs(w[i]-w[j])
        need(circuits.strip23(gcd(v, z)) == circuits.strip23(gcd(v, (1 << jump)-1)),
             f'{name}: exact stripped boundary gcd')
    total = Fraction(0)
    for s, i in enumerate(starts):
        t = starts[(s+1) % len(starts)]
        r = (t-i) % k
        a, b = w[i], w[t]
        rho = Fraction(q, 1 << a)
        base = deltas[i]
        B = Fraction(0)
        for j in range(r):
            need(deltas[(i+j) % k] == rho**j * base, f'{name}: increment transport inside block')
            B += rho**j
        need(xs[t]-xs[i] == B*base, f'{name}: exact block endpoint displacement')
        total += B*base
        lhs = (q-(1 << a))*(1 << b)*deltas[t] - (q-(1 << b))*(1 << a)*rho**r*base
        need(lhs == c*((1 << b)-(1 << a)), f'{name}: affine boundary forcing with its sign')
    need(total == 0, f'{name}: full cyclic block sum including the closing seam')
    return xs, d, ns, starts


def larger_repairs():
    w = load('P')
    xs, us, ts = circuits.cycle(w)
    d = lcm(*(x.denominator for x in xs))
    un = [int(u*d) for u in us]
    ok, count, least = True, 0, None
    for triple in combinations(range(len(w)), 3):
        ids, cs = circuits.coefficients(triple, un, ts)
        v = sum(c*un[i] for c, i in zip(cs, ids))
        s = circuits.strip23(v)
        ok = ok and v != 0 and s >= d
        least = s if least is None else min(least, s)
        count += 1
    need(ok and count == 4728720, 'P: all 4728720 canonical triangles are nonzero and nonstrict')
    need(Fraction(1519, 1000) < Fraction(least, d) < Fraction(1520, 1000),
         'P: minimum canonical norm lies in (1.519,1.520)')
    records = []
    for triple, expected in (((8, 3, 14), [5, -1, -4]), ((302, 299, 12), [-31, -32, 63])):
        ids, cs = circuits.coefficients(triple, un, ts)
        need(ids == triple and cs == expected, 'P: the stated increasing-annular-value gap triangle')
        vector = {i: c*(1 << ts[i]) for i, c in zip(ids, cs)}
        v = sum(c*un[i] for i, c in zip(ids, cs))
        need(sum(vector.values()) == 0 and v != 0, 'P: a gap triangle is an actual nonzero odd zero-sum value')
        records.append((v, vector))
    (v, left), (z, right) = records
    A, B = circuits.strip23(v), circuits.strip23(z)
    need(0 < abs(A-B)*250 < d, 'P: the specified canonical norm gap is below 1/250')
    u, f = abs(v)//A, abs(z)//B
    p, q = (1 if v > 0 else -1)*f, -(1 if z > 0 else -1)*u
    vector = {i: p*left.get(i, 0)+q*right.get(i, 0) for i in left.keys() | right.keys()}
    value = sum(c*xs[i] for i, c in vector.items())
    need(sum(vector.values()) == 0 and value == Fraction(u*f*(A-B), d) and value != 0,
         'P: actual signed unit difference realizes the gap')
    need(circuits.norm(value) < 1, 'P: the broader canonical gap repair certifies')
    ids, cs = circuits.coefficients((10, 5, 0), un, ts)
    need(ids == (10, 5, 0) and cs == [-8, 15, -7] and ts[0] == ts[1],
         'P: canonical repair triangle and literal same-height pair')
    vector = {0: 1, 1: -1}
    for i, c in zip(ids, cs):
        vector[i] = vector.get(i, 0)+c
    need(vector == {0: -6, 1: -1, 5: 15, 10: -8} and gcd(*vector.values()) == 1,
         'P: the primitive bounded pair-plus-triangle vector')
    need(sum(vector.values()) == 0 and sum(c*(1 << ts[i]) for i, c in vector.items()) == 0,
         'P: both exact annular kernel equations')
    value = sum(c*us[i] for i, c in vector.items())
    need(value != 0 and circuits.norm(value) < Fraction(941, 1000),
         'P: bounded raw certificate has norm below 941/1000')
    return {'canonical_members': count, 'minimum_canonical_norm': float(Fraction(least, d)),
            'specified_canonical_gap': float(Fraction(abs(A-B), d)),
            'bounded_norm': float(circuits.norm(value))}


def prefix_coordinates(name, vector):
    w = load(name)
    xs, us, ts = circuits.cycle(w)
    k = len(w)
    b = {i: c*(1 << ts[i]) for i, c in vector.items()}
    need(sum(vector.values()) == sum(b.values()) == 0, f'{name}: held annular certificate equations')
    original = sum(c*us[i] for i, c in vector.items())
    need(original != 0 and circuits.norm(original) < 1, f'{name}: held strict value before compression')
    if name == 'W1':
        combined = -3*(xs[1]-xs[0])+2*(xs[3]-xs[2])+5*(xs[4]-xs[3])
        need(original == 3*(1 << 125)*combined and combined != 0 and circuits.norm(combined) < 1,
             'W1: the explicit three-block value has the same strict norm')
    starts = [i for i in range(k) if w[i] != w[(i-1) % k]]
    profiles = []
    for shift in (0, 1):
        order = starts[shift:]+starts[:shift]
        blocks = []
        for s, i in enumerate(order):
            t = order[(s+1) % len(order)]
            r = (t-i) % k
            rho, B, moment, mass = Fraction(3, 1 << w[i]), Fraction(0), Fraction(0), 0
            for j in range(r):
                coefficient = b.get((i+j) % k, 0)
                mass += coefficient
                moment += coefficient*B
                B = 1+rho*B
            blocks.append((i, B, moment, mass))
        total = Fraction(0)
        profile = {}
        for s, (i, B, moment, mass) in enumerate(blocks):
            gamma = B*sum(row[3] for row in blocks[s+1:])+moment
            need(gamma.denominator & (gamma.denominator-1) == 0,
                 f'{name}: cyclic prefix coefficient is dyadic')
            total += gamma*(xs[(i+1) % k]-xs[i])
            if gamma:
                profile[i] = str(gamma)
        need(total == original, f'{name}: complete prefix coefficients retain the actual value across the cut')
        profiles.append({'cut': order[0], 'nonzero_blocks': len(profile),
                         'first_coefficients': list(profile.items())[:6]})
    return profiles


def block_pair_failure():
    w = load('W1')
    xs, d, ns, starts = block_tests('W1', w)
    norm_reps = {}
    for i in range(len(w)):
        v = ns[(i+1) % len(w)]-ns[i]
        norm_reps.setdefault(circuits.strip23(v), (i, v))
    need(len(starts) == len(norm_reps) == 83, 'W1: 83 blocks and 83 increment norm classes')
    need(all(a >= d for a in norm_reps), 'W1: all increment classes are nonstrict')
    count, ok = 0, True
    for A, B in combinations(sorted(norm_reps), 2):
        i, v = norm_reps[A]
        j, z = norm_reps[B]
        u, f = abs(v)//A, abs(z)//B
        for eps in (-1, 1):
            # Actual signed integer-coefficient combination, before any
            # optional primitive division of its coefficient vector.
            p = (1 if v > 0 else -1)*f
            q = eps*(1 if z > 0 else -1)*u
            vector = {}
            for index, coefficient in (((i+1) % len(w), p), (i, -p),
                                        ((j+1) % len(w), q), (j, -q)):
                vector[index] = vector.get(index, 0)+coefficient
            vector = {index: coefficient for index, coefficient in vector.items() if coefficient}
            common = gcd(*vector.values())
            value = p*v+q*z
            ok = ok and sum(vector.values()) == 0 and value == u*f*(A+eps*B) and value != 0
            ok = ok and sum(coefficient*ns[index] for index, coefficient in vector.items()) == value
            ok = ok and circuits.strip23(common) == 1
            ok = ok and circuits.strip23(value//common) >= d
            count += 1
    need(ok and count == 6806, 'W1: all 6806 primitive aligned-unit sums/differences are nonstrict')
    return {'blocks': len(starts), 'increment_classes': len(norm_reps), 'aligned_values': count}


def controls():
    count = 0
    for q, c, states in ((3, -1, [5, 7]), (3, -1, [17, 25, 37, 55, 41, 61, 91]),
                         (5, 1, [13, 33, 83]), (5, 1, [17, 43, 27])):
        w = [((q*x+c) & -(q*x+c)).bit_length()-1 for x in states]
        name = f'{q}x{c:+} through {states[0]}'
        block_tests(name, w, q, c, states)
        values = {circuits.strip23(x-y) for x, y in combinations(states, 2)}
        need(all(v >= 1 for v in values), f'{name}: nonstrict pair norms')
        ordered = sorted(values)
        need(all(v-u >= 2 for u, v in zip(ordered, ordered[1:])), f'{name}: no strict pair-norm gap')
        count += 1
    return count


def main():
    evidence_parser(__doc__).parse_args()
    results = {'pair_refutation': pair_refutation(), 'block_pair_failure': block_pair_failure()}
    results['larger_repairs'] = larger_repairs()
    for name in ('W2', 'W3', 'W4'):
        _, _, _, starts = block_tests(name, load(name))
        results[name] = {'blocks': len(starts)}
    results['controls'] = controls()
    results['prefix_coordinates'] = {name: prefix_coordinates(name, vector) for name, vector in (
        ('W1', {0: 3, 1: -7, 2: -2, 5: 6}),
        ('W2', {0: -14, 4: 31, 1: -1, 10: -16}),
        ('W3', {0: 3, 2: -4, 3: 2, 5: -1}),
        ('W4', {1: 17, 2: -3, 4: -30, 9: 16}),
        ('P', {0: -6, 1: -1, 5: 15, 10: -8}),
    )}
    print(json.dumps(results, indent=2))
    return max(CHECKER.finish(), circuits.CHECKER.finish())


if __name__ == '__main__':
    raise SystemExit(main())
