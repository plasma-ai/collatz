"""Exact evidence for moment closure and its remaining recurrence gap.

Run from the repository root:
uv run --no-sync python wiki/research/g0_cycles/shared_integer_values/moment_closure/evidence/main.py

Default coverage: literal integer controls; complete localized and signed
graphs; retained collision bases and population witnesses; a real interval
certificate; all stated small word cells; and the all-phase seed search.
Arithmetic is integer/Fraction only, using the standard library and tools.
Runtime is about ten seconds, memory below 512 MiB. No cached outputs or search
logs are inputs. The seed search is finite and supplies no uniform theorem.
The optional --section flag selects explicitly reduced coverage.
"""

import json
from fractions import Fraction as F
from math import comb, gcd
from pathlib import Path

from util.exact import (
    canonical,
    compositions,
    contains,
    cycle,
    graph,
    inside,
    lattice_index,
    normalize,
    prefix,
    rank_mod,
    record,
    require,
    step,
)

from tools import Checker, evidence_parser


def sources(data, check):
    records = {}
    maps = {
        'trivial': (3, 1),
        'minus5': (3, -1),
        'minus17': (3, -1),
        'five13': (5, 1),
        'five17': (5, 1),
        'offset59': (3, 59),
        'offset5_adjacent': (3, 5),
        'offset5_collision': (3, 5),
        'offset13': (3, 13),
        'offset47': (3, 47),
    }
    for row in data['integer_sources']:
        Y, word, m, c = row['values'], row['word'], row['multiplier'], row['offset']
        P, q = cycle(word, m, c)
        check.check(
            f'literal integer cycle {row["name"]}',
            maps.get(row['name']) == (m, c)
            and P == Y
            and q == 1
            and len(set(Y)) == len(Y)
            and all(y > 0 and y % 2 for y in Y)
            and all(
                step(y, m, c) == (Y[(i + 1) % len(Y)], word[i]) for i, y in enumerate(Y)
            ),
        )
        records[row['name']] = row
    check.check(
        'all ten named integer sources supplied exactly once',
        set(records) == set(maps) and len(data['integer_sources']) == 10,
    )
    return records


def terminal(data, check):
    source = record([1, 2, 1, 3], 3, 47)
    check.check(
        'terminal source and triangle',
        source['p'] == [85, 151, 125, 211]
        and source['q'] == 1
        and source['hull'] == [(85, 2), (125, 2), (211, 8)],
    )
    # Complete horizontal sections of that triangle at the only powers 2,4,8.
    sections = {1: [(F(85), F(125))], 2: [(F(127), F(461, 3))]}
    expected = [
        sections,
        {1: [(F(85), F(781, 9))], 2: [(F(127), F(151)), (F(461, 3), F(461, 3))]},
        {1: [(F(85), F(85)), (F(781, 9), F(781, 9))], 2: [(F(461, 3), F(461, 3))]},
        {1: [(F(781, 9), F(781, 9))], 2: []},
        {1: [], 2: []},
    ]
    history = [sections]
    for _ in range(4):
        targets = normalize([it for intervals in sections.values() for it in intervals])
        sections = {
            e: normalize(
                [
                    (max(a, ((1 << e) * c - 47) / 3), min(b, ((1 << e) * d - 47) / 3))
                    for a, b in intervals
                    for c, d in targets
                ]
            )
            for e, intervals in sections.items()
        }
        history.append(sections)
    check.check(
        'all-period terminal hull: exact four inverse-image rounds', history == expected
    )
    check.check(
        'top section forces precisely the source cycle',
        [step(y, 3, 47)[0] for y in [211, 85, 151, 125]] == [85, 151, 125, 211],
    )
    target = record([1, 2, 2, 2], 3, 47)
    W = [[F(w) for w in row] for row in data['terminal_signed_weights']]
    valid = target['p'] == [101, 175, 143, 119] and target['q'] == 1 and len(W) == 4
    Y, es = source['p'], source['word']
    for t, w in enumerate(W):
        z, power = target['points'][t]
        transported = [F(0)] * 4
        for i in range(4):
            transported[(i + 1) % 4] = w[i] * (1 << es[i]) / power
        correction = [W[(t + 1) % 4][i] - transported[i] for i in range(4)]
        valid &= (
            len(w) == 4
            and sum(w) == 1
            and sum(a * y for a, y in zip(w, Y)) == z
            and sum(a * (1 << e) for a, e in zip(w, es)) == power
            and all((9 * a).denominator == 1 for a in w)
            and sum(correction) == sum(a * y for a, y in zip(correction, Y)) == 0
            and min(Y) < z < max(Y)
        )
    check.check('signed mass-nine repair and exact balanced corrections', valid)
    check.check(
        'positive weights cannot represent two target rows',
        [p for p in target['points'] if not inside(source['hull'], p)]
        == [(F(175), 4), (F(119), 4)],
    )


def graphs_and_populations(data, records, check):
    expected = {
        'trivial': (1, [1]),
        'minus5': (2, [2]),
        'minus17': (20, [7]),
        'five13': (9, [3, 3]),
        'five17': (3, [3]),
        'offset59': (35, [6]),
        'offset5_adjacent': (3, [3]),
        'offset5_collision': (902, [17]),
        'offset13': (599, [5] * 7 + [15]),
    }
    expected_signed = {
        'minus5': (0, [2], [2]),
        'minus17': (8, [7], [2, 7]),
        'five13': (600, [3, 3], [3, 3]),
        'five17': (96, [3], [3]),
        'offset59': (16, [6], [1, 6]),
        'offset5_collision': (8, [17], [1, 3, 3, 17]),
        'offset13': (8, [5] * 7 + [15], [1] + [5] * 7 + [15]),
        'offset47': (16, [4, 4], [1, 4, 4, 7]),
    }
    for name, row in records.items():
        Y, es, m, c = row['values'], row['word'], row['multiplier'], row['offset']
        if name in expected:
            result = graph(Y, es, m, c, 'localized')
            check.check(
                f'all masses localized graph {name}',
                (result['vertices'], sorted(map(len, result['cycles'])))
                == expected[name],
            )
            if name == 'offset59':
                check.check(
                    'minimal face excludes exactly seventeen residue-five rows',
                    result['excluded'] == [(z, 1) for z in range(221, 350, 8)],
                )
        if name in expected_signed:
            result = graph(Y, es, m, c, 'signed')
            expanded = graph(Y, es, m, c, 'signed', lower=3)
            index = lattice_index(list(zip(Y, [1 << e for e in es])))
            check.check(
                f'all masses signed graphs {name}',
                (
                    index,
                    sorted(map(len, result['cycles'])),
                    sorted(map(len, expanded['cycles'])),
                )
                == expected_signed[name],
            )
            if name == 'offset5_collision':
                check.check(
                    'full odd interval has 1294 vertices and only source recurrence',
                    result['vertices'] == 1294
                    and len(result['cycles']) == 1
                    and set(result['cycles'][0]) == set(Y),
                )
    check.check(
        'both positive population witnesses supplied exactly once',
        sorted(row['source'] for row in data['population_cycles'])
        == ['five13', 'offset13'],
    )
    for example in data['population_cycles']:
        row = records[example['source']]
        Y, es, m, c = row['values'], row['word'], row['multiplier'], row['offset']
        r, Z, fs = example['mass'], example['values'], example['word']
        valid = (
            len(example['rows']) == len(Z) == len(fs)
            and r == {'offset13': 9, 'five13': 5}[example['source']]
        )
        for t, n in enumerate(example['rows']):
            valid &= (
                len(n) == len(Y)
                and all(isinstance(a, int) and a >= 0 for a in n)
                and sum(n) == r
                and sum(a * y for a, y in zip(n, Y)) == r * Z[t]
                and sum(a * (1 << e) for a, e in zip(n, es)) == r * (1 << fs[t])
                and step(Z[t], m, c) == (Z[(t + 1) % len(Z)], fs[t])
            )
        check.check(
            f'literal positive population construction {example["source"]}', valid
        )


def collisions(data, records, check):
    check.check('rank modulus 101 is prime', all(101 % q for q in (2, 3, 5, 7)))
    check.check(
        'both collision bases supplied exactly once',
        sorted(cert['name'] for cert in data['collision_bases'])
        == ['offset13', 'offset5_collision'],
    )
    for cert in data['collision_bases']:
        name, Y, r = cert['name'], cert['values'], cert['subset_size']
        check.check(
            f'collision source {name}',
            Y == records[name]['values']
            and cert['word'] == records[name]['word']
            and cert['modulus'] == 101
            and r == len(Y) // 2
            and cert['multiplier'] == records[name]['multiplier']
            and cert['offset'] == records[name]['offset'],
        )
        rows = []
        valid = True
        for pair in cert['witnesses']:
            plus, minus = pair['positive'], pair['negative']
            valid &= len(plus) == len(set(plus)) == len(minus) == len(
                set(minus)
            ) == r and all(0 <= j < len(Y) for j in plus + minus)
            require(valid, 'literal subset domains')
            v = [int(i in plus) - int(i in minus) for i in range(len(Y))]
            valid &= (
                sum(v) == sum(a * y for a, y in zip(v, Y)) == 0
                and sum(Y[i] for i in plus) == pair['sum']
            )
            rows.append(v)
        check.check(
            f'maximal balanced collision rank {name}',
            valid and len(rows) == len(Y) - 2 and rank_mod(rows, 101) == len(Y) - 2,
        )
    Y = records['offset5_collision']['values']
    check.check(
        'literal four-value zero survives',
        187 + 883 == 427 + 643 and all(y in Y for y in (187, 883, 427, 643)),
    )


def small_cells(check):
    classes = contained = failures = repaired = 0
    for K in range(2, 9):
        for E in range(K + 1, 2 * K):
            if (1 << E) <= 3**K:
                continue
            target = record([((j + 1) * E) // K - (j * E) // K for j in range(K)])
            sources_ = [record(w) for w in compositions(E, K) if canonical(w) == w]
            for source in sources_:
                classes += 1
                if contains(source, target):
                    contained += 1
                else:
                    failures += 1
                    repaired += any(
                        s['max'] < source['max'] and contains(source, s)
                        for s in sources_
                    )
    check.check(
        'complete same-clock geometric cells',
        (classes, contained, failures, repaired) == (1035, 983, 52, 23),
    )
    for m, maximum, ratio, expected in [(3, 8, 2, (1178, 789)), (5, 5, 3, (514, 60))]:
        count = tested = 0
        valid = True
        for K in range(2, maximum + 1):
            for E in range(K, ratio * K):
                for word in compositions(E, K):
                    if canonical(word) != word:
                        continue
                    count += 1
                    if not (
                        any(word[i] == word[(i + 1) % K] == 1 for i in range(K))
                        and any(
                            word[i] == 1 and word[(i + 1) % K] == 2 for i in range(K)
                        )
                    ):
                        continue
                    sign = 1 if (1 << E) > m**K else -1
                    P, q = cycle(word, m, sign)
                    valid &= (
                        min(P) > 0
                        and gcd(*P) == 1
                        and lattice_index(list(zip(P, [1 << e for e in word]))) == 8
                        and all(
                            m * P[i] + sign * q == (1 << e) * P[(i + 1) % K]
                            for i, e in enumerate(word)
                        )
                    )
                    tested += 1
        check.check(
            f'complete index-eight cells multiplier {m}',
            valid and (count, tested) == expected,
        )
    source = record([1, 1, 1, 1, 1, 2, 1, 1, 2, 1, 2, 3, 2, 1, 1, 1, 5], 3, 5)
    K, E = len(source['word']), sum(source['word'])
    target = record([((j + 1) * E) // K - (j * E) // K for j in range(K)], 3, 5)
    D = (1 << E) - 3**K
    check.check(
        'fixed-clock denominator obstruction for every weight representation',
        source['q'] == 1
        and contains(source, target)
        and target['max'] < source['max']
        and target['q'] == 1015513
        and D == 5077565
        and D == 5 * target['q'],
    )


def prefixes_and_gcd(check):
    tests = [
        (3, 5, w)
        for w in [[1], [4], [1, 1, 4, 1, 7], [4, 1, 1, 1, 1, 1], [7, 4, 1, 4, 7]]
    ]
    tests.append((7, 125, [1, 8, 1, 15, 1, 1, 8]))
    for delta, d, word in tests:
        P = prefix(delta, d, word)
        M = (1 << delta) - 1
        check.check(
            f'ordinary reduced prefix {delta}, {d}, {word}',
            len(P) == len(word) + 1
            and all(n > d and n % 2 and gcd(n, d) == 1 and (n + d) % M == 0 for n in P)
            and all(step(n, 3, d) == (P[i + 1], word[i]) for i, n in enumerate(P[:-1])),
        )
    u = [169, 32, 48, 72, 108, 162, 243]
    P = [14 * z - 5 for z in u]
    word = [4, 1, 1, 1, 1, 1]
    check.check(
        'odd-return contraction counterexample, with exit explicitly checked',
        u[-1] > u[0]
        and all(step(n, 3, 5) == (P[i + 1], word[i]) for i, n in enumerate(P[:-1]))
        and step(P[-1], 3, 5)[1] == 2
        and all(n > 5 and gcd(n, 5) == 1 and (n + 5) % 7 == 0 for n in P),
    )
    P, d = cycle([1, 1, 1, 1, 4])
    check.check(
        'all-phase near control fails exactly the denominator upper bound',
        P == [211, 323, 491, 743, 1121]
        and d == 13
        and min(P) > d
        and gcd(d, 42) == 1
        and all((n + d) % 7 == 0 for n in P)
        and d > 7,
    )
    P, d = cycle([1, 1, 1, 4])
    check.check(
        'second all-phase near control also exceeds the denominator bound',
        P == [65, 121, 205, 331]
        and d == 47
        and min(P) > d
        and gcd(d, 42) == 1
        and all((n + d) % 7 == 0 for n in P)
        and d > 7,
    )
    count, maximum, valid = 0, F(0), True
    for K in range(2, 9):
        for E in range(K + 1, 2 * K):
            if (1 << E) <= 3**K:
                continue
            for word in compositions(E, K):
                if canonical(word) != word:
                    continue
                P, d = cycle(word)
                if min(P) <= d:
                    continue
                G, H = gcd(*(n + d for n in P)), gcd(*(e - 1 for e in word))
                valid &= H > 0 and G % 2 == 0 and gcd(G, d) == 1
                require(H > 0, 'positive cycle is not the all-one word')
                valid &= 2 * ((1 << H) - 1) % G == 0
                maximum = max(maximum, F(G, 2 * d))
                count += 1
    check.check(
        'complete small shifted-gcd cells, no extrapolation',
        valid and count == 428 and maximum == F(3, 5),
    )
    check.check(
        'wide-strip exact block inequality',
        (1 << 20) < 3**13 < (1 << 21)
        and comb(13, 7) == 1716
        and comb(13, 8) == 1287
        and 1287**2 > 3**13,
    )
    check.check(
        'affine isometry does not preserve numerator valuation',
        cycle([1, 1, 3]) == ([19, 31, 49], 5)
        and 19 % 19 == 0
        and 31 % 19 != 0
        and 49 % 19 != 0,
    )


def comparison(check):
    pairs = visited = 0
    found = []
    for delta in range(3, 12):
        M = (1 << delta) - 1
        bound = M
        while bound % 3 == 0:
            bound //= 3
        for d in range(3, bound + 1, 2):
            if gcd(d, 6 * M) != 1:
                continue
            pairs += 1
            settled = set()
            for seed in range(1, 20001):
                if seed in settled:
                    continue
                path, positions = [], {}
                u = seed
                while u not in settled and u not in positions:
                    require(
                        len(path) < 10000 and u <= 10**15,
                        'comparison search guard exhausted',
                    )
                    positions[u] = len(path)
                    path.append(u)
                    A = 3 * M * u - d
                    require(A > 0, 'comparison numerator positive')
                    s = (A & -A).bit_length() - 1
                    if s % delta:
                        break
                    numerator = (A >> s) + d
                    require(numerator % (2 * M) == 0, 'all-phase successor integral')
                    v = numerator // (2 * M)
                    n, nn = 2 * M * u - d, 2 * M * v - d
                    require(
                        n > d
                        and nn > d
                        and n % 2
                        and nn % 2
                        and 3 * n + d == (1 << (s + 1)) * nn,
                        'shared all-phase row',
                    )
                    u = v
                else:
                    if u in positions:
                        found.append((delta, d, path[positions[u] :]))
                settled.update(path)
            visited += len(settled)
    check.check(
        'bounded all-phase search, every declared pair and seed, no truncations',
        pairs == 960 and visited == 25601342 and found == [],
    )


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument(
        '--section',
        choices=['all', 'terminal', 'collision', 'prefix', 'comparison'],
        default='all',
    )
    section = parser.parse_args().section
    check = Checker()
    data = json.loads((Path(__file__).parent / 'assets/witnesses.json').read_text())
    try:
        if section in ('all', 'collision'):
            records = sources(data, check)
            graphs_and_populations(data, records, check)
            collisions(data, records, check)
        if section in ('all', 'terminal'):
            terminal(data, check)
        if section == 'all':
            small_cells(check)
        if section in ('all', 'prefix'):
            prefixes_and_gcd(check)
        if section in ('all', 'comparison'):
            comparison(check)
    except (ValueError, KeyError, IndexError, TypeError, ZeroDivisionError) as exc:
        check.check('exact evidence obligation', False, str(exc))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
