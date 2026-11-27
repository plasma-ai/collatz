"""Exact author evidence for integer codes and their scoped obstructions.

From the repository root:
uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/integer_codes/evidence/main.py

Full and --quick run the same deterministic finite checks, normally in seconds.
Uses exact integers/Fraction, the adjacent input file and local util modules,
and tools.Checker/evidence_parser. No network, private files or cached verdicts.
Checks the complete prime-control graph and alignments, signed-row compiler,
seven actual weighted returns and inverses, relabeling controls, inverse-branch
arithmetic and 2520 mixed-residue basin witnesses. Written proofs separately
supply universal rigidity, compiler positivity and basin density. Neither this
program nor those results establish uniform ordinary target selection.
"""
import json
from fractions import Fraction as Q
from itertools import combinations
from math import gcd, isqrt
from pathlib import Path

from tools import Checker, evidence_parser
from util.compiler import compile_rows, evaluate
from util.cycles import bounded_cycles, edge, fixed, integer_cycle, require, valuation


def check_graph(data, checks):
    p, d, word = data['prime'], data['forcing'], data['source_word']
    require(d == 13 * p == 2**24 - 3**15, 'source forcing')
    require(all(p % r for r in range(2, isqrt(p) + 1)), 'prime certificate')
    require(pow(2, 46698, p) == 1 and pow(2, 6228, p) == 3, 'order identity')
    require(all(pow(2, 46698 // r, p) != 1 for r in (2, 3, 43, 181)),
            'proper order divisor')
    require(all((6228 * k) % 46698 > 22 * k for k in range(1, 15))
            and (6228 * 15) % 46698 == 24, 'order-period bound')
    Xq = fixed(word, d=d)
    require(all(x.denominator == 1 for x in Xq), 'native source integrality')
    X = list(map(int, Xq))
    require(len(set(X)) == 15 and min(X) == 14455403 and max(X) == 2188171493,
            'primitive source data')
    require(all(Q(x, d).denominator == d for x in X), 'source full conductor')
    bound = (max(X) + p - 1) // p
    require(bound == 11715, 'strict target bound')
    cycles = bounded_cycles(3, 13, bound)
    expected = [(1, 1), (1, 13)] + [(5, m) for m in (557, 653, 665, 761, 797, 905, 1121)] + [(15, 1853)]
    require([(len(c), max(c)) for c in cycles] == expected, 'complete graph cycles')
    delays = []
    for cycle in cycles:
        k = len(cycle)
        require(15 % k == 0, 'period divisor')
        candidates = []
        for off in range(k):
            Y = [p * cycle[(i + off) % k] for i in range(15)]
            target_edges = [edge(y, d=d) for y in Y]
            require(all(target_edges[i][0] == Y[(i + 1) % 15] for i in range(15)),
                    'aligned native edges')
            require(not all(z[1] >= e for z, e in zip(target_edges, word)),
                    'monotone image counterexample')
            if k > 1:
                h, _, _ = compile_rows(list(zip(X, Y)))
                require(h > 0, 'nonconstant nonexpansive image counterexample')
                candidates.append(h)
        if candidates:
            delays.append((max(cycle), min(candidates)))
    require(delays == [(557, 10), (653, 9), (665, 10), (761, 10),
                       (797, 9), (905, 9), (1121, 8), (1853, 7)], 'minimum target-only delays')
    checks.check('complete bounded graph and all aligned monotone/metric tests', True)
    return X, cycles, delays


def check_compilers(data, X, checks):
    p, d = data['prime'], data['forcing']
    controls = {}
    for m, forcing, seed in data['control_seeds']:
        for x in integer_cycle(seed, m, forcing)[0]:
            controls[x] = x
    require(len(controls) == 50 and not set(X).intersection(controls), 'control domain')
    Y = [p * (211, 323, 491, 743, 1121)[i % 5] for i in range(15)]
    require(valuation(X[1] - X[0]) == 12 and valuation(Y[1] - Y[0]) == 4,
            'eight-bit lower bound witness')
    for protected, expected_states in ((False, 328), (True, 480)):
        records = list(zip(X, Y)) + (list(controls.items()) if protected else [])
        h, roots, states = compile_rows(records)
        require(h == 8 and len(states) == expected_states, 'compiler size')
        require(all(evaluate(x, h, roots) == y for x, y in records), 'prescribed rows')
        samples = list(range(1, 4096, 2)) + [2**k - 1 for k in range(1, 130)]
        samples += [x + 2**k for x in X for k in (1, 7, 13, 31, 65)]
        require(all((y := evaluate(x, h, roots)) > 0 and y % 2 for x in samples),
                'positive integer evaluation')
        left = evaluate(int(edge(1, d=d)[0]), h, roots)
        right = edge(evaluate(1, h, roots), d=d)[0]
        require((left, right) == (1, 303539), 'global commutation scope witness')
    checks.check('delayed compiler, all signed controls and complete eventual tails', True)
    return list(controls.items())


def check_weights(data, X, controls, checks):
    p, d, word = data['prime'], data['forcing'], data['source_word']
    rows = []
    for i, j, h, c in data['weights']:
        q = 3**h
        require(0 <= i < j < 15 and 0 < c < q and gcd(c, 3) == 1, 'weight domain')
        seed = Q(c * X[i] + (q - c) * X[j], q)
        values, exponents, positions, z = [], [], {}, seed
        while z not in positions:
            require(0 < z < max(X) and len(values) < 100, 'actual return exceeded cap')
            positions[z] = len(values)
            values.append(z)
            z, e = edge(z, d=d)
            exponents.append(e)
        t = positions[z]
        targetq = values[t:]
        require(all(y.denominator == 1 for y in targetq), 'full native target integrality')
        target = list(map(int, targetq))
        k = len(target)
        require(t == 10 and k == 5 and len(set(target)) == k
                and (k, max(target)) < (15, max(X)), 'actual primitive rank')
        require(all(Q(y, d).denominator == 13 for y in target), 'full normalized conductor')
        recovered = Q(target[0])
        for e in reversed(exponents[:t]):
            recovered = (2**e * recovered - d) / 3
        require(recovered == seed, 'transient inverse')
        E, carry = 0, 0
        for e in word[i:j]:
            carry = 3 * carry + 2**E
            E += e
        coefficient = c * 2**E + (q - c) * 3**(j - i)
        source = (q * 2**E * recovered - (q - c) * d * carry) / coefficient
        require(source == X[i], 'source arc inverse')
        for r in range(15):
            require(source == X[(i + r) % 15], 'inverse phase')
            source, actual = edge(source, d=d)
            require(actual == word[(i + r) % 15], 'inverse source exponent')
        require(source == X[i], 'inverse source closure')
        best = None
        for off in range(k):
            Y = [target[(a + off) % k] for a in range(15)]
            records = list(zip(X, Y)) + controls
            delay, roots, states = compile_rows(records)
            require(all(evaluate(x, delay, roots) == y for x, y in records), 'joined rows')
            require(all(edge(Y[a], d=d)[0] == Y[(a + 1) % 15] for a in range(15)),
                    'joined native commutation')
            if best is None or delay < best[0]:
                best = delay, off, len(states)
        rows.append(dict(pair=[i, j], h=h, c=c, transient=t, transient_word=exponents[:t],
                         target=target, target_word=exponents[t:], maximum=max(target) // p,
                         delay=best[0], offset=best[1], states=best[2], inverse_coefficient=coefficient))
    require([(r['maximum'], r['delay']) for r in rows] ==
            [(797, 9), (905, 9), (665, 10), (1121, 8), (761, 10), (557, 10), (653, 10)],
            'seven weighted outputs')
    chosen = min(rows, key=lambda r: (len(r['target']), r['delay'], r['maximum']))
    require(chosen['maximum'] == 1121 and chosen['states'] == 480, 'guarded selection')
    checks.check('seven actual weighted returns, native closure and full decorated inverses', True)
    return rows


def check_auxiliary(data, checks):
    for residue in (1, 2, 4, 5, 7, 8):
        for lower in range(4, 21):
            require(any((2**a * residue) % 9 in (4, 7) for a in range(lower, lower + 6)),
                    'integer inverse branch availability')
    F = lambda x: x + (3 * x + 1) * (x - 1) // 2
    require(edge(F(3))[0] == 5 and F(int(edge(3)[0])) == 37, 'polynomial failure')
    require(Q(2 * 21 - 1, 3) == Q(41, 3), 'exponent relabel transient failure')
    expected = {(3, -1, 17): 6005, (5, 1, 13): 129, (5, 1, 17): 641,
                (3, 5, 19): 101, (3, 13, 211): 781, (3, 125, 1): 509}
    for m, d, seed in data['control_seeds']:
        _, w = integer_cycle(seed, m, d)
        image = fixed([e if e <= 2 else e + 2 for e in w], m, d)
        if (m, d, seed) in expected:
            require(image[0].denominator == expected[m, d, seed], 'relabel conductor')
    w = [e if e <= 2 else e + 2 for e in data['source_word']]
    require(fixed(w)[0].denominator == 254086549
            and fixed(w, d=data['forcing'])[0].denominator == 254086549,
            'prime relabel introduced conductor')
    for j in range(1, 7):
        e = 2 + 2 * 3**(j - 1)
        denominator = 2**e - 3
        require(denominator > 1 and pow(denominator, -1, 3**j) == 1,
                'finite three-adic chart noninteger control')
    for m, d, source, target in ((3, 5, 19, [37, 29, 23]),
                                  (5, 1, 13, [43, 27, 17])):
        X, _ = integer_cycle(source, m, d)
        require(all(edge(target[i], m, d)[0] == target[(i + 1) % 3] for i in range(3))
                and max(target) < max(X) and compile_rows(list(zip(X, target)))[0] == 0,
                'changed forcing source-only control')
    checks.check('inverse branches, nonlinear failures and changed-forcing controls', True)


def check_basin(checks):
    shortcut = lambda x: (3*x+1)//2 if x % 2 else x//2
    tables, count, largest = {}, 0, 0
    for a in range(6):
        for b in range(4):
            modulus = 2**a * 3**b
            for r in range(modulus):
                z, carry, k = r, 0, 0
                for i in range(a):
                    if z % 2:
                        carry = 3 * carry + 2**i
                        k += 1
                    z = shortcut(z)
                q = 3**(k+b)
                residue = (3**k * r + carry) * pow(2**a, -1, q) % q if q > 1 else 0
                if q not in tables:
                    table, w = {}, 1
                    for t in range(1, q + 1):
                        w = w * 4 % (3*q)
                        table[((w - 1)//3) % q] = t
                    require(len(table) == q, 'basin parameter coverage')
                    tables[q] = table
                t = tables[q][residue]
                target = (4**t - 1)//3
                x = (2**a * target - carry)//3**k
                require(x > 0 and x % modulus == r and 3**k*x + carry == 2**a*target,
                        'mixed residue witness')
                z = x
                for _ in range(a):
                    z = shortcut(z)
                require(z == target and 3*z+1 == 4**t, 'literal basin path')
                count += 1
                largest = max(largest, x.bit_length())
    require(count == 2520 and largest == 12876, 'basin test coverage')
    checks.check('all 2520 declared mixed-residue basin witnesses', True)


def check_charts(data, checks):
    sources = [fixed(data['source_word'])]
    for d, seed, length in ((5, 187, 17), (13, 131, 15), (125, 899, 74)):
        cycle, _ = integer_cycle(seed, 3, d)
        require(len(cycle) == length, 'chart source length')
        sources.append([Q(x, d) for x in cycle])
    candidates = []
    for k in range(1, 6):
        for total in range(k, 11):
            for cuts in combinations(range(1, total), k - 1):
                marks = (0,) + cuts + (total,)
                word = tuple(marks[i+1] - marks[i] for i in range(k))
                if word != min(word[i:] + word[:i] for i in range(k)):
                    continue
                values = fixed(word)
                if min(values) > 0 and len(set(values)) == k:
                    candidates.append(values)
    require(len(candidates) == 159, 'complete small chart window')
    residue_set = lambda values, j: {x.numerator * pow(x.denominator, -1, 3**j) % 3**j
                                     for x in values}
    for source, counts_at_nine in zip(sources, (3, 12, 14, 0)):
        counts = []
        for j in (1, 2, 3):
            matching = [values for values in candidates
                        if residue_set(values, j) == residue_set(source, j)]
            require(not any(all(x.denominator == 1 for x in values) for values in matching),
                    'unexpected ordinary chart match')
            counts.append(len(matching))
        require(counts == [120, counts_at_nine, 0], 'chart match counts')
    witness = fixed((1, 2, 3))
    require(witness[0] == Q(23, 37) and residue_set(witness, 2) == residue_set(sources[0], 2),
            'prime chart witness')
    checks.check('declared small three-adic phase-set matching window', True)


def main():
    evidence_parser('Check delayed integer codes and exact control obstructions.').parse_args()
    root = Path(__file__).resolve().parent
    data = json.loads((root/'assets/inputs.json').read_text())
    checks = Checker()
    X, cycles, delays = check_graph(data, checks)
    controls = check_compilers(data, X, checks)
    rows = check_weights(data, X, controls, checks)
    check_auxiliary(data, checks)
    check_basin(checks)
    check_charts(data, checks)
    output = root/'output'
    output.mkdir(exist_ok=True)
    (output/'results.json').write_text(json.dumps(dict(cycles=cycles, delays=delays, weights=rows), indent=2)+'\n')
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
