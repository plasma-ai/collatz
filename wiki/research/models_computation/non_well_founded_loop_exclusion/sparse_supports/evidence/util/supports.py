"""Exhaust the stated three-dimensional Boolean support scope."""

from __future__ import annotations

from array import array
from collections import Counter, defaultdict
from itertools import combinations_with_replacement

from tools import Checker

IDENTITY, FULL = 273, 511
ROWS = [tuple((a >> (3 * i)) & 7 for i in range(3)) for a in range(512)]
PARTITIONS = (((0,), (1,), (2,)), ((0,), (1, 2)), ((1,), (0, 2)), ((2,), (0, 1)))


def multiplication_table() -> array:
    """Precompute all Boolean products with bit 3*i+j representing entry i,j."""
    unions = [
        tuple(
            (rr[0] if m & 1 else 0) | (rr[1] if m & 2 else 0) | (rr[2] if m & 4 else 0)
            for m in range(8)
        )
        for rr in ROWS
    ]
    table = array('H')
    for a in range(512):
        ra = ROWS[a]
        table.extend(
            unions[b][ra[0]] | (unions[b][ra[1]] << 3) | (unions[b][ra[2]] << 6)
            for b in range(512)
        )
    return table


def columns(a: int) -> int:
    """Return the set of columns used by a support."""
    return ROWS[a][0] | ROWS[a][1] | ROWS[a][2]


def diagonal_possible(a: int, f: int) -> bool:
    """Test the off-diagonal return sums after cancelling diagonal terms."""

    def bit(m: int, i: int, j: int) -> bool:
        return bool(m & (1 << (3 * i + j)))

    return all(
        any(bit(a, i, k) and bit(f, k, i) for k in range(3) if k != i)
        == any(bit(f, i, k) and bit(a, k, i) for k in range(3) if k != i)
        for i in range(3)
    )


def action(a: int, partition: tuple[tuple[int, ...], ...]) -> tuple[int, ...] | None:
    """Return a block permutation, if the support induces one."""
    targets = []
    for block in partition:
        out = 0
        for i in block:
            out |= ROWS[a][i]
        possible = [
            j
            for j, target in enumerate(partition)
            if out & ~sum(1 << i for i in target) == 0
        ]
        if len(possible) != 1:
            return None
        targets += possible
    return tuple(targets) if len(set(targets)) == len(partition) else None


def census(check: Checker) -> list[dict]:
    """Check all eligible unordered binary pairs and every row-NZ carry tuple."""
    table = multiplication_table()

    def mul(a: int, b: int) -> int:
        return table[(a << 9) + b]

    def irreducible(a: int) -> bool:
        reach = a | IDENTITY
        for _ in range(3):
            reach |= mul(reach, reach)
        return reach == FULL

    def semigroup(f: int, t: int) -> dict[int, str] | None:
        todo, words = [IDENTITY], {IDENTITY: ''}
        for p in todo:
            for bit, g in (('0', f), ('1', t)):
                q = mul(g, p)
                if q == FULL:
                    return None
                if q not in words:
                    words[q] = words[p] + bit
                    todo.append(q)
        return words

    matrices = [a for a in range(512) if all(ROWS[a])]
    stats: Counter = Counter()
    records = []
    for f, t in combinations_with_replacement(matrices, 2):
        if min(columns(f).bit_count(), columns(t).bit_count()) < 2:
            continue
        if not irreducible(f | t):
            continue
        words = semigroup(f, t)
        if words is None:
            continue
        kind = 'NZ' if columns(f) == columns(t) == 7 else 'zero'
        stats[kind + '_pairs'] += 1
        bs: dict = defaultdict(list)
        cs: dict = defaultdict(list)
        for b in matrices:
            bs[mul(b, f), mul(t, b)].append(b)
        for c in matrices:
            if mul(c, t) == mul(t, c):
                cs[mul(c, f), mul(f, c)].append(c)
        triples = [
            (a, b, c)
            for a in matrices
            if mul(a, f) == mul(f, a)
            for b in bs[mul(t, a), mul(a, t)]
            for c in cs[mul(f, b), mul(b, t)]
        ]
        stats[kind + '_before_triples'] += len(triples)
        stats[kind + '_before_pairs'] += bool(triples)
        filtered = [
            (a, b, c)
            for a, b, c in triples
            if diagonal_possible(a, f) and diagonal_possible(c, t)
        ]
        stats[kind + '_after_triples'] += len(filtered)
        stats[kind + '_after_pairs'] += bool(filtered)
        if not filtered:
            continue
        rectangles = [
            (w, ROWS[p][0]) for p, w in words.items() if len(set(ROWS[p])) == 1
        ]
        rectangle = (
            min(rectangles, key=lambda item: (len(item[0]), item[0]))
            if rectangles
            else None
        )
        phases = [
            part
            for part in PARTITIONS
            if action(f, part) is not None and action(t, part) is not None
        ]
        check.check(
            f'exclusive rectangle or phase {f},{t}', bool(rectangle) != bool(phases)
        )
        if rectangle:
            stats['rectangle'] += 1
        else:
            part = phases[0] if phases else ()
            if len(part) == 3:
                stats['three_phases'] += 1
            elif action(f, part) == action(t, part) == (1, 0):
                stats['both_swap'] += 1
            else:
                stats['one_swap'] += 1
        if (f, t) in ((74, 76), (75, 77)):
            check.check(f'unique carry support {f},{t}', triples == [(145, 273, 289)])
        records.append(
            {
                'F': f,
                'T': t,
                'triples': filtered,
                'rectangle': rectangle,
                'partitions': phases,
            }
        )
    expected = {
        'NZ_pairs': 38,
        'zero_pairs': 2133,
        'NZ_before_pairs': 38,
        'zero_before_pairs': 141,
        'NZ_before_triples': 3332,
        'zero_before_triples': 4944,
        'NZ_after_pairs': 38,
        'zero_after_pairs': 96,
        'NZ_after_triples': 2990,
        'zero_after_triples': 2211,
        'rectangle': 87,
        'three_phases': 14,
        'both_swap': 12,
        'one_swap': 21,
    }
    for key, value in expected.items():
        check.check(f'support census {key}', stats[key] == value, str(stats[key]))
    print('support scope:', dict(stats), flush=True)
    return records
