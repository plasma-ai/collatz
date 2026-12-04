"""Exact author evidence for L9647--L9650 and the closure-arithmetic failures.

The full default run checks fixed source/center data, modular transport,
literal original-conductor costs, retained flows, completion completeness on
bounded boxes, the five-input classification, and all native controls.
No solver verdict or cached success is consumed. No universal cycle exclusion
is tested or inferred. All arithmetic is integer or rational.
"""

import json
import sys
from fractions import Fraction
from itertools import combinations, product
from math import gcd, prod
from pathlib import Path
from random import Random

from sympy import n_order
from tools import evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))

from checks import CHECKER, require
from completion import completions
from coprime import audit, christoffel
from depth import analyze, source
from flows import (
    brute_completion,
    first_boundary,
    orbit,
    replay_paths,
    replay_weighted,
    verify,
)
from phase import phase_transport
from product_atoms import enumerate_atoms


def load(name):
    return json.loads((HERE / 'assets' / name).read_text())


def native_depths():
    charts = load('native_charts.json')
    require(len(charts) == 9, 'nine explicit native chart inputs')
    counts = []
    for row in charts:
        for center in (0, Fraction(1, 3), -17):
            result = analyze(
                tuple(row['word']),
                tuple(row['prefix']),
                row['cut'],
                row['weights'],
                center,
            )
            require(
                result['beta_star'] >= max(e['depth_needed'] for e in result['edges']),
                'quantitative depth bounds every bad pair',
            )
            if center == 0 and len(row['word']) == 3:
                counts.append(
                    ([e['bad_pairs'] for e in result['edges']], result['beta_star'])
                )
    require(
        counts == [([0, 3, 2], 10), ([0, 0, 6], 12)],
        'native calibration bad-pair counts',
    )
    print('Native depth: nine complete words at three fixed centers.')


def transport_checks():
    exhaustive = 0
    for k in range(2, 8):
        for word in product(range(1, 5), repeat=k):
            if audit(word) is not None:
                exhaustive += 1
    require(exhaustive == 16478, 'coprime finite transport domain')
    rng = Random(9647)
    for _ in range(500):
        k = rng.randrange(10, 260)
        audit(tuple(rng.randrange(1, 7) for _ in range(k)))
    literal = 0
    for k in range(2, 100):
        for a in range(k + 1, 2 * k):
            if gcd(k, a) != 1 or 2**a - 3**k <= 1:
                continue
            word = christoffel(k, a)
            D, rho, anchor, Dp, J, coefficients, omega = audit(word)
            require(
                anchor == 0 and coefficients == [1] + [0] * (k - 1),
                'Christoffel unit jump',
            )
            x = Fraction(rho[0], D)
            t = 2 * ((Dp * x) // 2) + 1
            vector = [0] * k
            vector[0] = Dp
            j = word.index(1)
            vector[j] += 3 * t
            vector[(j + 1) % k] -= 2 * t
            numerator = sum(v * r for v, r in zip(vector, rho))
            require(
                sum(vector) % 2 == 0 and 0 < abs(numerator) < D,
                'literal Christoffel gap',
            )
            require(sum(bool(v) for v in vector) <= 3, 'Christoffel support')
            require(
                sum(abs(v) for v in vector) <= abs(Dp) + 5 * abs(t), 'Christoffel mass'
            )
            require(
                max(abs(v) for v in vector) <= abs(Dp) + 3 * abs(t),
                'Christoffel height',
            )
            require(
                abs(Dp) + 5 * abs(t) <= 6 * abs(Dp) * x + 5,
                'Christoffel mass in source height',
            )
            literal += 1
    require(literal == 1247, 'Christoffel finite literal domain')
    rng = Random(9648)
    phases = 0
    for k in range(2, 81):
        for _ in range(50):
            a = rng.randrange(k + 1, 2 * k + 1)
            if gcd(k, a) == 1:
                continue
            cuts = sorted(rng.sample(range(1, a), k - 1))
            word = tuple(y - x for x, y in zip([0] + cuts, cuts + [a]))
            if phase_transport(word) is not None:
                phases += 1
    require(phases == 1538, 'full-phase finite domain')
    words = load('transport_words.json')
    row = phase_transport(tuple(words['phase_erasure']))
    require(
        row['D'] == 295 and row['phase_erasure_wrong'], 'phase erasure counterexample'
    )
    row = phase_transport(tuple(words['nonunit_multiplier']))
    require(
        row['dp'] == 5 and row['dpp'] == 1631 and row['dp_gcd'] > 1,
        'a single neighboring multiplier loses conductor information',
    )
    D, rho, anchor, Dp, J, coefficients, omega = audit(tuple(words['short_order_fold']))
    require(D == 5077565 and D == 5 * 71 * 14303, 'full short-fold conductor')
    orders = [int(n_order(omega % p, p)) for p in (5, 71, 14303)]
    require(orders == [4, 35, 7151], 'full prime-power orders')
    require(
        gcd(D, rho[0]) == 5 and min(rho) > 3 * D and rho[0] == 720692765,
        'all short folds vanish without full closure',
    )
    word = tuple(words['unpaired_parent'])
    D, rho = source(word)
    require(
        (len(word), sum(word)) == (17, 27) and min(rho) > 3 * D,
        'binary parser counterexample is a positive thin complete source',
    )
    require(
        any(word[i] == word[(i + 1) % len(word)] == 1 for i in range(len(word))),
        'canonical expanding-parent pairing fails at the first level',
    )
    require(1 not in christoffel(2, 5), 'exponent-one cost needs its stated scope')
    print(
        'Transport: 16478 coprime words, 1538 full-phase words, 1247 literal costs and exact failures.'
    )


def completion_checks():
    cases = [
        (203, 451, 43, 287, 'Q2', 700),
        (17, 55, 11, 85, 'Q2', 127),
        (37, 55, 11, 185, 'Q01', 400),
        (7, 31, 11, 47, 'Q01', 127),
    ]
    small = [5, 7, 11, 13, 17, 19, 23, 25, 29, 31, 35, 37, 41]
    for i, quad in enumerate(combinations(small, 4)):
        if i >= 100:
            break
        a, c, b, d = quad
        cases.append((a, b, c, d, 'Q01' if i % 2 else 'Q2', 127))
    for a, b, c, d, kind, height in cases:
        expected = brute_completion(
            a, b, c, d, kind, height, minimum=5, avoid_three=True
        )
        actual = {
            (aa, bb)
            for aa, bb in completions(a, b, c, d, kind, minimum=5, avoid_three=True)
            if max(aa[2:] + bb[2:]) <= height
        }
        require(
            actual == expected,
            ('bounded independent completion comparison', a, b, c, d, kind),
        )
        p, q, p1, q1 = a * b, c * d, (a + 1) * (b + 1), (c + 1) * (d + 1)
        F, G = q * p1 - p * q1, q * (p1 - q1)
        require(
            F * c + G == -c * (c + 1) * (a - d) * (b - d),
            'first exact zero-fibre factor',
        )
        require(
            F * d + G == -d * (d + 1) * (a - c) * (b - c),
            'second exact zero-fibre factor',
        )
    # Also test the full positive-odd scope, including 1 and multiples of 3.
    for kind in ('Q2', 'Q01'):
        for a, b, c, d in ((1, 9, 3, 7), (3, 11, 5, 9), (1, 15, 5, 11)):
            expected = brute_completion(a, b, c, d, kind, 79)
            actual = {
                (aa, bb)
                for aa, bb in completions(a, b, c, d, kind)
                if max(aa[2:] + bb[2:]) <= 79
            }
            require(actual == expected, 'full positive-odd compiler scope')
    aa, bb = (29, 23, 1007, 1241), (17, 53, 551, 1679)
    require(
        (aa, bb) in set(completions(29, 23, 17, 53, 'Q01')), 'Q01 algebraic completion'
    )
    verify(aa, bb, 'Q01')
    require(
        orbit(29)[0] == 11
        and orbit(11)[0] == 17
        and orbit(23)[0] == 35
        and orbit(35)[0] == 53,
        'two fixed native paths',
    )
    boundary = set(aa) | set(bb)
    require(
        first_boundary(1007, boundary)[-1] == 17
        and len(first_boundary(1007, boundary)) - 1 == 29,
        'first missing join fails at 17',
    )
    require(
        first_boundary(1241, boundary)[-1] == 17
        and len(first_boundary(1241, boundary)) - 1 == 8,
        'second missing join fails at 17',
    )
    print(
        'Completion: 110 independent bounded comparisons and the failed native joining witness.'
    )


def controls():
    for multiplier, offset, word in (
        (3, -1, (1, 2)),
        (3, -1, (1, 1, 1, 2, 1, 1, 4)),
        (5, 1, (1, 1, 5)),
        (5, 1, (1, 3, 3)),
        (3, 1, (2,)),
    ):
        D, rho = source(word, multiplier, offset)
        xs = [Fraction(r, D) for r in rho]
        require(
            all(x.denominator == 1 and x > 0 and x % 2 for x in xs),
            'native odd integer controls',
        )
        xs = list(map(int, xs))
        ys = [orbit(x, multiplier, offset)[0] for x in xs]
        require(ys == xs[1:] + xs[:1], 'complete native control closure')
        verify(xs, ys, 'Q2')
        verify(xs, ys, 'Q01')
        audit(word, multiplier, offset)
        for i in range(len(word)):
            if word[(i - 1) % len(word)] <= 1:
                continue
            k = 1
            while word[(i + k - 1) % len(word)] == 1:
                k += 1
            q = Fraction((multiplier - 2) * xs[i] + offset, 2**k)
            require(
                q.denominator == 1 and q > 0 and q % 2, 'native block quotient is odd'
            )
    for k in range(2, 9):
        row = phase_transport((2,) * k)
        require(row['J0'] == row['J1'] == 0, 'terminal repetition retains exact zero')
    for k in range(2, 201):
        a = (3**k).bit_length()
        word = (1,) * (k - 1) + (a - k + 1,)
        D, rho = source(word)
        require(rho[0] == 3**k - 2**k and D > 0, 'dilute original numerator')
        row = phase_transport(word)
        require(row['J0'] != 0 or row['J1'] != 0, 'finite dilute joint nonvanishing')
        r = 2 * (Fraction(rho[0], D) // 2) + 1
        vector = [1 + 3 * r, -2 * r] + [0] * (k - 2)
        N = sum(v * x for v, x in zip(vector, rho))
        require(sum(vector) % 2 == 0 and 0 < abs(N) < D, 'finite dilute literal gap')
        require(
            sum(map(abs, vector)) <= 1 + 5 * abs(r)
            and max(map(abs, vector)) <= 1 + 3 * abs(r),
            'finite dilute coefficient costs',
        )
    print('Controls: four native cycles, terminal repetitions and 199 dilute words.')


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    native_depths()
    transport_checks()
    replay_paths(load('distinct_paths.json'))
    flows = load('weighted_flows.json')
    require(len(flows) == 7, 'seven retained weighted and distinct flow inputs')
    for witness in flows:
        replay_weighted(witness)
    positive_inputs = [25, 19, 29, 55, 83]
    positive_outputs = [orbit(n)[0] for n in positive_inputs]
    require(
        prod(positive_inputs) == prod(positive_outputs)
        and sum(positive_outputs) - sum(positive_inputs) == 56,
        'opposite-sign five-edge product-balanced witness',
    )
    verify((17, 55, 5, 91), (11, 85, 7, 65), 'Q2')
    verify((37, 55, 5, 371), (11, 185, 7, 265), 'Q01')
    print('Flows: exact 46-edge counterexample and seven earlier arithmetic failures.')
    completion_checks()
    atoms = enumerate_atoms(5, 8)
    require(
        atoms['complete'] and len(atoms['atoms']) == 5601,
        'complete five-input classification',
    )
    require(
        sum(len(row['starts']) == 4 for row in atoms['atoms']) == 771,
        'four-boundary five-input count',
    )
    require(
        max(max(row['ns']) for row in atoms['atoms']) == 3367070022745,
        'five-input maximum height',
    )
    require(
        not any(row['moments'][:2] == [0, 0] for row in atoms['atoms']),
        'no five-input Q2 configuration',
    )
    require(
        not any(
            row['moments'][0] == 0 and row['shift1'] == [1, 1] for row in atoms['atoms']
        ),
        'no five-input Q01 configuration',
    )
    controls()
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
