"""Finite certificates for returns and exact sparse residual identities."""
from itertools import combinations
import json

from arithmetic import MODEL_HOME, SOURCES, T, evaluate, load, orbit, require, rows, trits


def value(word):
    return sum(d << i for i, d in enumerate(word))


def word(code):
    length = code.bit_length() - 1
    return tuple((code >> i) & 1 for i in range(length))


def returns():
    pairs, words = set(), set()
    records = load('clique18_replayed.json')
    for rec in records:
        u, v = map(tuple, rec['pair'])
        suffix = tuple(rec['common_suffix'])
        w, z = map(tuple, rec['words'])
        a, b = rec['tops']
        p, q = rec['paths']
        require(a >= 1 and b >= 1 and a != b, 'positive distinct tops')
        require({u + suffix, v + suffix} == {w, z}, 'suffix provenance')
        require((p[0], p[-1]) == (value(w) + (a << len(w)), value(w) + (b << len(w))),
                'first literal return')
        require((q[0], q[-1]) == (value(z) + (b << len(z)), value(z) + (a << len(z))),
                'opposed literal return')
        orbit(p)
        orbit(q)
        pair = tuple(sorted((u, v)))
        require(pair not in pairs, 'distinct clique pairs')
        pairs.add(pair)
        words.update((u, v))
    expected = {tuple(map(int, w)) for w in
                '000 010 0011 0110 01111 101 111 1000 1001 1100 1101 1110 11011 11100 11110 11111 111110 111111'.split()}
    require(words == expected, 'the stated eighteen words')
    require(pairs == {tuple(sorted(p)) for p in combinations(words, 2)},
            'all 153 clique pairs')
    require(max(max(p) for r in records for p in r['paths']) == 638468,
            'largest integer')
    require(max(len(p) - 1 for r in records for p in r['paths']) == 78,
            'longest path')
    model = load('three_cycle_congruence.json')
    table, start = model['transitions'], model['start']
    require(len(table) == model['state_count'] == 7243, 'DFA state count')
    require(0 <= start < len(table), 'DFA initial state')
    require(all(len(row) == 2 and all(0 <= q < len(table) for q in row) for row in table),
            'complete DFA')

    def run(w):
        q = start
        for d in w:
            q = table[q][d]
        return q

    constraints = load('pair_constraints.json')
    require(len(constraints) == model['pair_count'] == 37158, 'finite constraint count')
    for a, b in constraints:
        require(run(word(a)) != run(word(b)), 'retained pair separation')
    cycle = load('return_three_cycle.json')['three_cycle']
    ws, tops = cycle['words'], cycle['tops']
    require(len({run(w) for w in ws}) == 1, 'three merged diagonal states')
    require(tops == [1, 2, 3, 1], 'stated top cycle')
    for w, a, b, p in zip(ws, tops, tops[1:], cycle['paths']):
        orbit(p)
        require((p[0], p[-1]) == (value(w) + (a << len(w)), value(w) + (b << len(w))),
                'actual cycle leg')


def candidates():
    def model(params):
        def leaves(x):
            if isinstance(x, list):
                for y in x:
                    yield from leaves(y)
            else:
                yield x
        require(all(x in (-1, 0, 1, 2, 3, 4) for x in leaves(params)), 'template costs')
        return lambda n: tuple(evaluate(p, n) for p in params)

    weak = load('weak_coordinates.json')
    require(len(weak) == 31, 'thirty-one weak proposals')
    for rec in weak:
        f = model(rec['parameters'])
        require(all(f(n)[0] >= f(T(n))[0] for n in SOURCES), 'weak coordinate')
        if 'strict_sources' in rec:
            require(rec['strict_sources'] == [n for n in SOURCES if f(n)[0] > f(T(n))[0]],
                    'strict source list')
        else:
            require(rec['equality_sources'] == [n for n in SOURCES if f(n) == f(T(n))],
                    'exact equality packet')
    params = load('five_state_parameters.json')
    f = model(params)
    require(len(SOURCES) == 43 and all(f(n) > f(T(n)) for n in SOURCES),
            'five-state finite fit')
    packet = json.loads((MODEL_HOME / 'literal_packet_sources.json').read_text())
    require(all(n % 3 for n in packet), 'literal packet is in the unit domain')
    require(len(packet) == 191 and sum(f(n) <= f(T(n)) for n in packet) == 66,
            'complete literal packet')
    require(f(71) == (4, 0) and f(107) == (4, 6), 'native failure')
    require(all(f(n) > f(T(n)) for n in range(2, 71) if n % 3), 'first unit failure')
    expected_rows = [[4, None, 7, 7, 36], [None, 8, 8, None, 36]]
    for p, expected in zip(params, expected_rows):
        require(rows(p, (2, 0, 2, 0)) == rows(p, (2, 2, 0, 0)) == expected,
                'exact full terminal rows')
    paths = load('composition_paths.json')
    require([(p[0], p[-1]) for p in paths] == [(263, 251), (297, 425), (500, 244)],
            'three composed paths')
    for p in paths:
        orbit(p)
    require(f(263) == f(251) == (4, 8), 'composed endpoint collision')
    base, slope = 297, 512
    for n in paths[1][:-1]:
        require(base % 2 == n % 2 and slope % 2 == 0, 'all-parameter composition guard')
        base, slope = ((3 * base + 1) // 2, 3 * slope // 2) if base % 2 else (base // 2, slope // 2)
    require((base, slope) == (425, 729) and 512 * base - 729 * 297 == 1087,
            'literal affine composition')
    unit_paths = load('unit_composition_paths.json')
    require([(p[0], p[-1]) for p in unit_paths] == [(263, 251), (446, 425), (500, 244)],
            'unit composition sources')
    for p in unit_paths:
        orbit(p)
        require(all(n % 3 for n in p), 'each whole segment stays in the unit domain')
    require(unit_paths[1] == paths[1][1:] and T(297) == 446, 'exact nonunit entry')
    require(256 * 425 == 243 * 446 + 422, 'unit-entry affine block')
    repaired = load('unit_composition_parameters.json')
    g = model(repaired)
    require(all(g(n) > g(T(n)) for n in SOURCES), 'support-changing native fit')
    require(all(g(p[0]) > g(p[-1]) for p in unit_paths), 'all three corrected unit compositions')
    require(g(67) == g(101) == (6, 0), 'support-changing equality failure')
    require(all(g(n) > g(T(n)) for n in range(2, 67) if n % 3), 'first failed unit is 67')
    require(sum(g(n) <= g(T(n)) for n in packet) == 70, 'repaired fit still fails full packet')
    require(all(rows(p, (2, 0, 2, 0)) != rows(p, (2, 2, 0, 0)) for p in repaired),
            'old terminal-row collision is repaired')


def old_sparse():
    params = next(m['parameters'] for m in json.loads((MODEL_HOME / 'models.json').read_text())
                  if m['name'] == 'sparse')
    inf = float('inf')
    expected = [[6, 6, 4, 20], [4, 6, 6, 20]]
    for p, row_expected in zip(params, expected):
        seed, mats, final = p
        size = len(final)
        for w in ((2, 0, 2, 0), (2, 2, 0, 0)):
            row = [inf if x < 0 else x for x in final]
            for d in w:
                row = [min(row[i] + (inf if mats[d][i][j] < 0 else mats[d][i][j])
                           for i in range(size)) for j in range(size)]
            require(row + [5 * len(w)] == row_expected, 'old sparse terminal identity')
        for n in (263, 251):
            ds = trits(n)
            v = [inf if x < 0 else x for x in seed[ds[0] - 1]]
            for d in ds[1:]:
                v = [min(v[j] + (inf if c < 0 else c) for j, c in enumerate(r)) for r in mats[d]]
            require(min([5 * len(ds)] + [a + c for a, c in zip(v, final) if c >= 0]) == 6,
                    'old sparse endpoints')


def controls():
    for a, b, cycle in ((3, -1, [5, 7, 10, 5]),
                        (5, 1, [13, 33, 83, 208, 104, 52, 26, 13])):
        require(all(T(n, a, b) == m for n, m in zip(cycle, cycle[1:])), 'native control cycle')
    for k in range(2, 12):
        xs = [9 ** j * 8 ** (k - j) - 10 for j in range(k + 1)]
        for j, (x, y) in enumerate(zip(xs, xs[1:])):
            require(x > 1 and x % 2 == 0 and T(x) % 2 == T(T(x)) % 2 == 1,
                    'EOO guard')
            require(T(T(T(x))) == y, 'same integer block')
            require((x + 10) & -(x + 10) == 2 ** (3 * (k - j)), 'remaining budget')
