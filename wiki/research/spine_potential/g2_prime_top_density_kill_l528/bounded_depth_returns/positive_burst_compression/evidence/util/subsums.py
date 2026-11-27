"""Exact first tests of the distinguished-coordinate subsum repair.

Finite algebra checks, not a numerical certification of the Subspace Theorem.
All orbit tests realize finite words by ordinary positive integers and retain
the full source core. Different cylinders are not an infinite witness.
"""

from guards import OUTPUT, require
from collections import deque
from fractions import Fraction as F
from itertools import combinations, product
import json
from math import prod
from random import Random
from signed_groups import local_deposits
from bursts import bursts_from_z, contiguous_parts, core, product_direct, window_vectors


def solve(matrix, rhs):
    n = len(rhs)
    a = [[F(x) for x in row] + [F(b)] for row, b in zip(matrix, rhs)]
    for j in range(n):
        pivot = next((i for i in range(j, n) if a[i][j]), None)
        if pivot is None:
            return None
        a[j], a[pivot] = (a[pivot], a[j])
        scale = a[j][j]
        a[j] = [x / scale for x in a[j]]
        for i in range(n):
            if i != j and a[i][j]:
                scale = a[i][j]
                a[i] = [x - scale * y for x, y in zip(a[i], a[j])]
    return tuple((row[-1] for row in a))


def coordinates(vector, forms, basis):
    return solve(list(zip(*(forms[i] for i in basis))), vector)


def exchange_or_subsum(forms, weights):
    r = len(forms[0])
    ell = tuple((sum((a * f[j] for a, f in zip(weights, forms))) for j in range(r)))
    basis = next(
        (
            (0, *other)
            for other in combinations(range(1, len(forms)), r - 1)
            if coordinates(forms[0], forms, (0, *other)) is not None
        )
    )
    pivots = 0
    previous_distance = None
    while True:
        coeffs = [coordinates(f, forms, basis) for f in forms]
        lc = coordinates(ell, forms, basis)
        graph = [set() for _ in basis]
        for co in coeffs:
            support = [j for j, x in enumerate(co) if x]
            for a, b in combinations(support, 2):
                graph[a].add(b)
                graph[b].add(a)
        parent = {0: None}
        queue = deque([0])
        endpoint = None
        while queue:
            a = queue.popleft()
            if lc[a]:
                endpoint = a
                break
            for b in sorted(graph[a]):
                if b not in parent:
                    parent[b] = a
                    queue.append(b)
        if endpoint is None:
            indices = [i for i, co in enumerate(coeffs) if any((co[j] for j in parent))]
            require(0 in indices, 'subsums: 0 in indices')
            require(
                all(
                    (
                        sum((weights[i] * forms[i][j] for i in indices)) == 0
                        for j in range(r)
                    )
                ),
                'subsums: all((sum((weights[i] * forms[i][j] for i in indices)) == 0 for j in range(r)))',
            )
            return ('subsum', indices, pivots)
        path = [endpoint]
        while parent[path[-1]] is not None:
            path.append(parent[path[-1]])
        path.reverse()
        distance = len(path) - 1
        if previous_distance is not None:
            require(
                distance < previous_distance, 'subsums: distance < previous_distance'
            )
        if distance == 0:
            require(lc[0] != 0, 'subsums: lc[0] != 0')
            return ('basis', basis, pivots)
        before, last = path[-2:]
        witness = next((i for i, co in enumerate(coeffs) if co[before] and co[last]))
        require(
            all((coeffs[witness][j] == 0 for j in path[:-2])),
            'subsums: all((coeffs[witness][j] == 0 for j in path[:-2]))',
        )
        replacement = list(basis)
        replacement[last] = witness
        require(
            replacement[0] == 0 and len(set(replacement)) == r,
            'subsums: replacement[0] == 0 and len(set(replacement)) == r',
        )
        basis = tuple(replacement)
        previous_distance = distance
        pivots += 1


def algebra_tests():
    rng = Random(4460)
    counts = {
        'configurations': 0,
        'basis': 0,
        'subsum': 0,
        'pivots': 0,
        'max_pivots': 0,
    }
    examples = []
    for r in range(1, 5):
        for extra in range(4):
            for trial in range(120):
                forms = [tuple((int(i == j) for j in range(r))) for i in range(r)]
                for _ in range(extra):
                    while True:
                        v = tuple((rng.randrange(-2, 3) for _ in range(r)))
                        if any(v):
                            forms.append(v)
                            break
                weights = [rng.choice((-2, -1, 1, 2))] + [
                    rng.randrange(-2, 3) for _ in forms[1:]
                ]
                if trial % 4 == 0:
                    weights = [1] * len(forms)
                kind, witness, pivots = exchange_or_subsum(forms, weights)
                counts['configurations'] += 1
                counts[kind] += 1
                counts['pivots'] += pivots
                counts['max_pivots'] = max(counts['max_pivots'], pivots)
                ell = tuple(
                    (sum((a * f[j] for a, f in zip(weights, forms))) for j in range(r))
                )
                exchanges = []
                for rest in combinations(range(1, len(forms)), r - 1):
                    basis = (0, *rest)
                    lc = coordinates(ell, forms, basis)
                    if lc is not None and lc[0]:
                        exchanges.append(basis)
                require(
                    bool(exchanges) == (kind == 'basis'),
                    "subsums: bool(exchanges) == (kind == 'basis')",
                )
                if kind == 'subsum':
                    require(
                        all(
                            (
                                sum((weights[i] * forms[i][j] for i in witness)) == 0
                                for j in range(r)
                            )
                        ),
                        'subsums: all((sum((weights[i] * forms[i][j] for i in witness)) == 0 for j in range(r)))',
                    )
                if pivots >= 2 and len(examples) < 3:
                    examples.append(
                        {
                            'forms': forms,
                            'weights': weights,
                            'witness': witness,
                            'pivots': pivots,
                        }
                    )
    forms = [
        (1, 0, 0, 0),
        (0, 1, 0, 0),
        (0, 0, 1, 0),
        (0, 0, 0, 1),
        (1, 1, 0, 0),
        (0, 1, 1, 0),
        (0, 0, 1, 1),
    ]
    weights = [1, 2, 2, 2, -1, -1, -1]
    kind, witness, pivots = exchange_or_subsum(forms, weights)
    require(kind == 'basis' and pivots == 3, "subsums: kind == 'basis' and pivots == 3")
    counts['forced_three_pivot_case'] = {
        'forms': forms,
        'weights': weights,
        'basis': witness,
    }
    counts['examples'] = examples
    print(
        'exact basis/subsum checks',
        counts['configurations'],
        'pivots',
        counts['pivots'],
        flush=True,
    )
    return counts


def word_tests(max_length=10):
    counts = {'words': 0, 'groupings': 0, 'dominant_source': 0}
    for r in range(1, max_length + 1):
        for word in product((2, 3), repeat=r):
            ll = sum((k + 1 for k in word))
            nn = sum(word)
            _, signed = local_deposits(word)
            ee = signed[0, r - 1]
            modulus = 1 << ll + 1
            u0 = ((1 << ll) - ee) * pow(3**nn, -1, modulus) % modulus
            require(u0 > 0 and u0 % 2, 'subsums: u0 > 0 and u0 % 2')
            bb = bursts_from_z(3 * u0 - 1, 3, 1, r)
            require(
                [(b[1], b[3]) for b in bb[:-1]] == [(k, 1) for k in word],
                'subsums: [(b[1], b[3]) for b in bb[:-1]] == [(k, 1) for k in word]',
            )
            uu = [(b[0] + 1) // 3 for b in bb]
            require(
                all(((b[0] + 1) % 3 == 0 and u % 2 for b, u in zip(bb, uu))),
                'subsums: all(((b[0] + 1) % 3 == 0 and u % 2 for b, u in zip(bb, uu)))',
            )
            require(
                all((u % 3 == 2 and core(u, 3) == u for u in uu[1:])),
                'subsums: all((u % 3 == 2 and core(u, 3) == u for u in uu[1:]))',
            )
            qq = F(1)
            aa = ff = F(0)
            for k in word:
                if k == 2:
                    aa += qq / 9
                else:
                    ff += qq / 27
                qq *= F(1 << k + 1, 3**k)
            require(aa + 11 * ff == 1 - qq, 'subsums: aa + 11 * ff == 1 - qq')
            require(aa < 1 and ff < F(1, 11), 'subsums: aa < 1 and ff < F(1, 11)')
            xx = 3**nn * u0
            require(
                (1 << ll) * uu[-1] == xx + ee, 'subsums: (1 << ll) * uu[-1] == xx + ee'
            )
            for m in range(1, min(r, 3) + 1):
                for part in contiguous_parts(r, m):
                    groups = [
                        (1 << sum((k + 1 for k in word[:s])))
                        * 3 ** sum(word[t + 1 :])
                        * signed[s, t]
                        for s, t in part
                    ]
                    require(
                        xx + sum(groups) == (1 << ll) * uu[-1],
                        'subsums: xx + sum(groups) == (1 << ll) * uu[-1]',
                    )
                    require(
                        sum((-g for g in groups if g < 0)) < F(3**nn, 11),
                        'subsums: sum((-g for g in groups if g < 0)) < F(3 ** nn, 11)',
                    )
                    require(
                        max(xx, *(abs(g) for g in groups)) == xx,
                        'subsums: max(xx, *(abs(g) for g in groups)) == xx',
                    )
                    require(
                        xx - sum((-g for g in groups if g < 0)) > 0,
                        'subsums: xx - sum((-g for g in groups if g < 0)) > 0',
                    )
                    direct = F(
                        core(xx, 3) * prod((core(g, 3) for g in groups)), 1 << ll
                    )
                    local = F(
                        core(u0, 3) * prod((abs(signed[s, t]) for s, t in part)),
                        1 << ll,
                    )
                    require(direct == local, 'subsums: direct == local')
                    counts['groupings'] += 1
                    counts['dominant_source'] += 1
            counts['words'] += 1
    print(
        'actual finite cylinders',
        counts['words'],
        'exact grouped products',
        counts['groupings'],
        flush=True,
    )
    return counts


def fixed_prefix_tests():
    checks = 0
    rows = []
    for a in (6, 16, 46):
        zz = (28 * 16**a - 8) // 11
        bb = bursts_from_z(zz, 3, 1, a + 1)[1:]
        uu = [(b[0] + 1) // 3 for b in bb]
        word = [b[1] for b in bb[:-1]]
        require(
            all((k in (2, 3) and b[3] == 1 for k, b in zip(word, bb))),
            'subsums: all((k in (2, 3) and b[3] == 1 for k, b in zip(word, bb)))',
        )
        _, signed = local_deposits(word)
        for first in (1, 2, 3):
            lp = sum((k + 1 for k in word[:first]))
            np = sum(word[:first])
            ratio = F(
                (1 << lp) * core(uu[first], 3),
                core(uu[0], 3) * abs(signed[0, first - 1]),
            )
            hratio = F(uu[first], 3**np * uu[0])
            for end in range(first + 1, len(word) + 1):
                ll = sum((k + 1 for k in word[:end]))
                ee = abs(signed[first, end - 1])
                old = F(core(uu[0], 3) * abs(signed[0, first - 1]) * ee, 1 << ll)
                tail = F(core(uu[first], 3) * ee, 1 << ll - lp)
                require(tail / old == ratio, 'subsums: tail / old == ratio')
                oldh = 3 ** sum(word[:end]) * uu[0]
                tailh = 3 ** sum(word[first:end]) * uu[first]
                require(F(tailh, oldh) == hratio, 'subsums: F(tailh, oldh) == hratio')
                checks += 1
            rows.append(
                {
                    'a': a,
                    'first_block': first,
                    'source': str(uu[0]),
                    'product_ratio': str(ratio),
                    'height_ratio': str(hratio),
                }
            )
    print('fixed-original initial deletion', checks, flush=True)
    return {'checks': checks, 'families': rows}


def cycle_controls():
    rows = []
    for r in (8, 16, 32, 64):
        bb = bursts_from_z(4, 3, -1, r)
        require(
            all(((b[1], b[3]) == (2, 1) for b in bb[:-1])),
            'subsums: all(((b[1], b[3]) == (2, 1) for b in bb[:-1]))',
        )
        for m in (2, 3):
            cuts = [r * j // m for j in range(m + 1)]
            lengths = [b - a for a, b in zip(cuts, cuts[1:])]
            before = 0
            groups = []
            for length in lengths:
                ee = -(9**length - 8**length)
                groups.append(8**before * 9 ** (r - before - length) * ee)
                before += length
            xx = 9**r
            require(xx + sum(groups) == 8**r, 'subsums: xx + sum(groups) == 8 ** r')
            require(
                xx > sum((-g for g in groups)),
                'subsums: xx > sum((-g for g in groups))',
            )
            pp = F(prod((core(g, 3) for g in groups)), 8**r)
            rows.append(
                {
                    'control': '3x-1 n=5',
                    'bursts': r,
                    'groups': m,
                    'P': str(pp),
                    'H': str(xx),
                    'ND0': True,
                }
            )
        for n in (1, 13, 17):
            bb = bursts_from_z(3 * n + 1, 5, 1, r)
            for m in (2, 3):
                cut = [r * j // m for j in range(m + 1)]
                part = [(a, b - 1) for a, b in zip(cut, cut[1:])]
                xx, groups, total, _, _ = window_vectors(bb, 5, 1, part)
                require(
                    xx > 0 and all((g > 0 for g in groups)) and (total > 0),
                    'subsums: xx > 0 and all((g > 0 for g in groups)) and (total > 0)',
                )
                pp, _, _, _, _ = product_direct(bb, 5, 1, part)
                rows.append(
                    {
                        'control': '5x+1 n=' + str(n),
                        'bursts': r,
                        'groups': m,
                        'P': str(pp),
                        'H': str(max(xx, *groups)),
                        'ND0': True,
                    }
                )
    print('signed and multiplier-five cycle controls', len(rows), flush=True)
    return rows


def main():
    data = {
        'linear_algebra': algebra_tests(),
        'P5': word_tests(),
        'initial_deletion': fixed_prefix_tests(),
        'controls': cycle_controls(),
    }
    out = OUTPUT / 'subsums.json'
    out.write_text(json.dumps(data, indent=2) + '\n')
    print('saved', out.name, flush=True)


if __name__ == '__main__':
    main()
