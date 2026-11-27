"""Check exact path counts, cut weights and least-period arithmetic controls.

Default: eight complete word cells, explicit witnesses, prefix tests and
complete least-period checks. --quick omits only the last two word cells.
All arithmetic is integral or Fraction; no cached computation is consumed.
"""

import json
from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd
from pathlib import Path

from tools import evidence_parser
from util.arithmetic import (
    CHECKER, cell, compositions, cycles_of_length, decode, interior_weights, jacobi,
    lattice, normalized_path, numerator, periodic_paths, prefix_residue, profile, require, rho, trajectory,
)


def check_boundary_actions(t, a, d):
    totals = Counter()
    for word in compositions(2 * a, 2 * t):
        if d * rho(word) % (2 ** (2 * a) - 3 ** (2 * t)):
            continue
        p = profile(word)
        H, alpha = p['H'], p['alpha']
        if len(set(H)) == 1:
            continue
        choices = [sorted({0, h}) for h in H] + [sorted({0, H[0]})]

        def complement(q):
            return tuple(H[i % t] - v for i, v in enumerate(q))

        def legal(q):
            return all(alpha[i] + q[i + 1] - q[i] >= 1 for i in range(t))

        paths = [q for q in product(*choices) if legal(q) and legal(complement(q))]

        def pairs(forcing):
            return {(q, r) for q in paths for r in paths
                    if q[0] == r[-1] and q[-1] == r[0]
                    and forcing * (numerator(p, q) + numerator(p, r)) % p['D'] == 0
                    and forcing * (numerator(p, q) - numerator(p, r)) % p['M'] == 0}

        sigma = pairs(d)
        require(bool(sigma), 'source contributes a boundary full pair')
        require(all((r, q) in sigma and (complement(r), complement(q)) in sigma
                    for q, r in sigma), 'two commuting boundary involutions close')
        require(all(q != r and complement(q) != q for q, r in sigma),
                'no target fixed term and free product involution')
        require(all(q == complement(r) for q, r in sigma),
                'all changed-forcing terms are twisted fixed terms')
        require(not pairs(1), 'corresponding literal-unit full pair domain is empty')
        if H[0]:
            s00 = sum(q[0] == q[-1] == 0 for q, r in sigma)
            s0h = sum(q[0] == 0 and q[-1] == H[0] for q, r in sigma)
            totals[(s00, s0h)] += 1
        else:
            totals['zero_height'] += 1
    expected = Counter({(0, 1): 14, (0, 2): 8, 'zero_height': 8}) if d == 59 else Counter({(0, 1): 6, 'zero_height': 2})
    require(totals == expected, 'complete boundary fixed-term and parity census')


def check_pairs(inputs):
    for key in ('unit_pair', 'nonclosed_reversal'):
        example = inputs[key]
        d = example.get('d', 1)
        e, f = tuple(example['e']), tuple(example['f'])
        x, y = example['starts']
        xp, ew = trajectory(x, len(e), d)
        yp, fw = trajectory(y, len(f), d)
        h = (sum(e) - sum(f)) // 2
        require(ew == e and fw == f, f'{key}: exact itinerary')
        require([xp[-1], yp[-1]] == example['ends'], f'{key}: endpoints')
        require(x + 2**h * y == 2**h * xp[-1] + yp[-1] == example['S'],
                f'{key}: normalized sum')
        require(len(set(xp[:-1] + yp[:-1])) == 2 * len(e), f'{key}: disjoint')
        row = lattice(e + f, d)
        if key == 'unit_pair':
            require((row['pairs'], row['reversals'], row['kappa']) == (1, 0, 0),
                    'inhabited unit pair cell, with no reversal')
            require((row['lo'], row['hi']) == (Fraction(127, 2), Fraction(5251, 81)),
                    'inhabited unit pair reversal interval')
            tail = e[1:] + f[1:]
            p = profile(tail)
            F = sum(c * (1 + 2**h) for c, h in zip(p['coeff'], p['H']))
            require((F, p['D']) == (623, 47), 'deleted pair loses ordinary S')
            require(xp[1] + 4 * yp[1] == 193 and 4 * xp[-1] + yp[-1] == 127,
                    'deleted pair retains a nonzero endpoint-sum defect')
        else:
            require((row['pairs'], row['reversals'], row['kappa']) == (29, 1, 28),
                    'nonclosed forcing-187 reversal count')
            require(xp[-1] != y and yp[-1] != x, 'reversal pair is not a cycle')
            require((x - y, xp[-1] - yp[-1]) == (12, -60), 'strict reversal')
    coarse = lattice((4, 1, 1, 1, 2, 1))
    require((coarse['S'], coarse['r'], coarse['L'], coarse['reversals'])
            == (27, 37, 128, 0), 'full itinerary rejects coarse boundary candidate')
    require(coarse['lo'] < 13 < coarse['hi'] and 13 % 4 == 1,
            'coarse boundary residue admits 13')
    require(trajectory(13, 1)[1] == (3,), '13 has the wrong first exponent')


def check_prefixes():
    tested = 0
    for t, a in ((3, 5), (4, 7), (5, 8)):
        D = 2**a - 3**t
        for word in compositions(2 * a, 2 * t):
            if sum(word[:t]) < a:
                continue
            B = rho(word[:t]) + 2 ** (sum(word[:t]) - a) * rho(word[t:])
            for d in range(1, 20, 2):
                if d * B % D:
                    continue
                tested += 1
                first = prefix_residue(word[:t], d)[2]
                second = prefix_residue(word[t:], d)[2]
                if not any(first + second):
                    require(lattice(word, d, check_paths=False)['reversals'] == 0,
                            'finite test of the no-addition repair')
    require(tested == 5975, 'prefix test exact domain coverage')
    controls = ((3, -1, (1, 2), 5), (3, -1, (1, 1, 1, 2, 1, 1, 4), 17),
                (5, 1, (1, 1, 5), 13), (5, 1, (1, 3, 3), 17))
    for m, d, word, start in controls:
        r, modulus, additions = prefix_residue(word, d, m)
        values, actual = trajectory(start, len(word), d, m)
        require(actual == word and values[-1] == start
                and len(set(values[:-1])) == len(word), 'natural primitive control')
        require(start % modulus == r and not any(additions),
                'natural control also has no prefix addition')
        require(len(word) % 2 or sum(word) % 2,
                'natural control primitive totals outside even-even domain')


def check_interiors(inputs):
    for case in inputs['interior_controls']:
        p, K, rows, targets, false = interior_weights(tuple(case['word']), case['d'])
        require((K, len(rows), len(targets))
                == (case['K'], case['paths'], case['targets']), 'complete interior strip')
        require(len({row[1] for row in rows}) == len(rows), 'numerator labels are injective')
        require(all(decode(p, n) == q for q, n, _, _ in rows),
                'exact inverse recovers every periodic path')
        if case['d'] == 47:
            q, n, b, W = next(row for row in targets
                              if row[0][:-1] == (0, 0, 1, 0, 1, 0, 0, 0))
            require((n, b, W) == (29887, 439, -2907608), 'interior target witness')
            require(47 * n // p['D'] == 143, 'literal positive target value')
            for q, _, _, _ in targets:
                forces = [1 + 2**h - 2**qi for h, qi in zip(p['H'], q)]
                require(any(v <= 0 or v & (v - 1) for v in forces),
                        'pointwise complement is not a target forcing')
        if case['d'] == 1753:
            require(gcd(K, p['D']) == 5 and len(false) == 4,
                    'dropping K gives exactly four false positives')
            row = next(row for row in false if row[0][:-1] == (1, 2, 0, 0, 0, 1))
            require(row[1:] == (4366, Fraction(142210, 3), Fraction(-18991156, 3)),
                    'false cancellation witness')


def check_decoder_controls(inputs):
    source = Path(__file__).resolve().parents[2] / 'evidence' / 'assets' / 'near_source_words.txt'
    words = [tuple(map(int, line.split(':')[1].split()))
             for line in source.read_text().splitlines() if line.strip()]
    require(len(words) == 19, 'retained near-source word coverage')
    words += [tuple(row['word']) for row in inputs['interior_controls'][:3]]
    checked = 0
    for word in words:
        p = profile(word)
        F = sum(c * (1 + 2**h) for c, h in zip(p['coeff'], p['H']))
        require(F % p['D'] == 0, 'decoder control has ordinary unit sum')
        S = F // p['D']
        for R in range(1, S):
            checked += 1
            require(decode(p, p['D'] * R) is None, 'complete unit target inverse has no hit')
    require(checked == 171041, 'complete finite decoder candidate coverage')


def check_leastness_and_characters(inputs):
    expected_bounds = {
        59: [59, 59, 337, 162, 1877, 337],
        1753: [1753, 1753, 10028, 4821, 55769, 10028,
               6230, 20764, 10028, 55769, 16110, 10028],
    }
    for d, bounds in expected_bounds.items():
        last = None
        for n, expected in enumerate(bounds, 1):
            bound, cycles = cycles_of_length(n, d)
            require(bound == expected, 'least-period minimum bound')
            if n == 1:
                require(cycles == [((d,), (2,))], 'only fixed point below cutoff')
            elif n < len(bounds):
                require(not cycles, 'no shorter primitive nontrivial cycle')
            else:
                last = cycles
        expected_count, total = (6, 10) if d == 59 else (25, 20)
        require(len(last) == expected_count and all(sum(w) == total for _, w in last),
                'complete first nontrivial primitive-period cell')
    control = inputs['jacobi_cycle']
    d, values, word = control['d'], control['values'], tuple(control['word'])
    actual_values, actual_word = trajectory(values[0], len(word), d)
    require(actual_values == tuple(values + [values[0]]) and actual_word == word,
            'all-Jacobi-one connected primitive cycle')
    require(len(set(values)) == 12 and min(values) > d, 'primitive positive control')
    require(len(set(profile(word)['H'])) > 1, 'nonconstant control height')
    for x, y, exponent in zip(values, values[1:] + values[:1], word):
        require(gcd(x, y) == 1 and jacobi(d, x) == 1, 'forcing symbol is one')
        require(jacobi(y, x) == jacobi(2, x)**exponent
                and jacobi(x, y) == jacobi(-3, y), 'both unit-style local identities')
    require(all(d * rho(v) % 295 for v in compositions(10, 6)),
            'all 126 half words fail ordinary integrality')
    require(trajectory(1, 2, 11) == ((1, 7, 1), (1, 5)),
            'forcing-11 eight-cycle is not globally least')


def check_failures(inputs):
    for control in inputs['order_controls']:
        paths = [normalized_path(control['alpha'], control['H'], start)
                 for start in control['starts']]
        require([p[0][-1] for p in paths] == control['ends']
                and all(p[2] == control['S'] for p in paths), 'literal unit order reversal')
        if control['distinct']:
            require(len(set(paths[0][1] + paths[1][1])) == 58,
                    'disjoint ordinary unit order reversal')
            require(sum(control['starts']) != control['S'],
                    'order reversal does not have complementary sum')
    first, ew = trajectory(2037, 6)
    second, fw = trajectory(2039, 6)
    require((first[-1], second[-1], sum(ew), sum(fw)) == (1457, 1453, 10, 10),
            'equal exponent totals do not imply order')
    alpha, height, S = (1, 1, 3, 2), (1, 1, 1, 0), (5, 9, 15, 6)
    require(all(Fraction(3 * S[i] + 1 + 2**height[i], 2**alpha[i])
                == S[(i + 1) % 4] for i in range(4)), 'center-rounding sum profile')
    require(Fraction(3 * (S[3] // 2) + 1, 2**alpha[3]) == Fraction(5, 2),
            'forced final centered state has no integer successor')
    base = (1, 1, 2, 2, 1, 1, 3, 3)
    repeated = base * 3
    p = profile(repeated)
    require(11 * rho(repeated) % (p['D'] * p['M']) == 0
            and repeated[:12] != repeated[12:] and len(set(p['H'])) > 1,
            'twisted full words need not be primitive')
    values, _ = trajectory(11 * rho(base) // (2**sum(base) - 3**len(base)), 8, 11)
    require(values[0] == values[-1] and len(set(values[:-1])) == 8,
            'twisted repetition has primitive period eight, not twenty-four')
    for t, a, d, expected_full in ((3, 5, 59, 36), (4, 7, 11, 8),
                                   (3, 5, 1, 0), (4, 7, 1, 0)):
        full = sum(d * rho(w) % (2 ** (2 * a) - 3 ** (2 * t)) == 0
                   for w in compositions(2 * a, 2 * t))
        half = sum(d * rho(v) % (2**a - 3**t) == 0 for v in compositions(a, t))
        require((full, half) == (expected_full, 0), 'complete full/half cell control')


def check_minimum_and_size():
    word = (1, 1, 2, 2, 2, 2)
    values, actual = trajectory(221, 6, 59)
    require(actual == word and values[-1] == values[0] and min(values) == 221,
            'minimum-rooted forcing-59 control')
    p = profile(word)
    F = sum(c * (1 + 2**h) for c, h in zip(p['coeff'], p['H']))

    def twisted_labels(prof):
        H, alpha, t = prof['H'], prof['alpha'], prof['t']
        labels = []
        for initial in product(*(sorted({0, h}) for h in H)):
            q = (*initial, H[0] - initial[0])
            other = tuple(H[i % t] - v for i, v in enumerate(q))
            if all(alpha[i] + path[i + 1] - path[i] >= 1
                   for path in (q, other) for i in range(t)):
                labels.append((q, numerator(prof, q)))
        return labels

    oriented = [(n, F - n) for q, n in twisted_labels(p) if q[0] == 0 and n < F - n]
    require(sorted(oriented) == [(29, 46), (37, 38)],
            'minimum-rooted source does not force a single oriented term')
    word = (1, 1, 1, 2, 1, 2, 3, 1, 2, 2)
    values, actual = trajectory(8797, 10, 499)
    p = profile(word)
    U = 2 ** p['lower'][0] * values[0] - 2 ** p['upper'][0] * values[5]
    require(actual == word and values[-1] == 8797 and min(values) == 8797 and U == 17,
            'cycle minimum does not force negative normalized difference')
    alpha, height = (4, 3, 1, 1, 1, 1), (3, 2, 0, 3, 3, 3)
    p = dict(t=6, a=11, D=1319, M=2777, alpha=alpha, H=height,
             coeff=[3 ** (5 - i) * 2 ** sum(alpha[:i]) for i in range(6)])
    F = sum(c * (1 + 2**h) for c, h in zip(p['coeff'], height))
    gs = {F - 2 * n for _, n in twisted_labels(p)}
    paths = list(periodic_paths(p))
    require(F == 59355 and F % p['D'] == 0 and len(paths) == 105
            and all(numerator(p, q) % p['D'] for q in paths),
            'ordinary-S profile has an empty target strip')
    require(gs == {-36235, -28459, 28459, 36235}
            and all(abs(g) > p['M'] for g in gs),
            'uniform absolute g bound fails at ordinary-S scope')
    for t, a, expected in ((4, 7, Fraction(265739, 9823)),
                            (6, 10, Fraction(17965567, 103427))):
        bound = Fraction(3 ** (2 * t - 1)
                         + 2 ** (2 * a - 2 * t + 1)
                         * (3 ** (2 * t - 1) - 2 ** (2 * t - 1)),
                         2 ** (2 * a) - 3 ** (2 * t))
        require(bound == expected and bound < 2**a - 3**t,
                'conditional single-cut size obstruction')


def main():
    args = evidence_parser(__doc__).parse_args()
    inputs = json.loads((Path(__file__).parent / 'assets' / 'witnesses.json').read_text())
    for case in inputs['cells'][:6 if args.quick else 8]:
        result = cell(case['t'], case['a'], case['d'])
        require(result == case['counts'], 'complete oriented path-cell census')
        print(f"cell {case['t'], case['a'], case['d']}: {result}", flush=True)
    check_pairs(inputs)
    check_prefixes()
    check_interiors(inputs)
    check_decoder_controls(inputs)
    check_leastness_and_characters(inputs)
    check_failures(inputs)
    check_minimum_and_size()
    check_boundary_actions(3, 5, 59)
    check_boundary_actions(4, 7, 11)
    print('Coverage: exact witnesses, prefix tests, full/half controls and least-period bounds.')
    print('Finite tests do not establish the open unit zero-count assertion.')
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
