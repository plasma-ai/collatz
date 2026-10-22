"""Exact original-mass checks for adaptive radix packets.

Enumerate each fixed-weight half law, with no sampling or closure conditioning.
The retained records specify four complete crossing laws and one mixed starting
precision. Score each residue class by q times its number of original pairs.
Use integer arithmetic and explicit Boolean checks, including under python -O.
"""

from __future__ import annotations

from collections import Counter, defaultdict
from collections.abc import Iterable
from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations
from math import comb
from typing import Any


@dataclass
class Node:
    """Original address multiplicities in one coarse cell and residue class."""

    q: int
    left: Counter[int]
    right: Counter[int]

    @property
    def score(self) -> int:
        """Return the unnormalized overlap with its precision factor."""
        return self.q * self.left.total() * self.right.total()

    @property
    def atoms(self) -> int:
        """Count actual equal-address pairs, retaining all multiplicities."""
        return sum(n * self.right[x] for x, n in self.left.items())


def fixed_carries(length: int, weight: int) -> Iterable[int]:
    """Direct sum over one positions, distinct from the discovery recurrence."""
    coefficients = [3**i for i in reversed(range(weight))]
    for positions in combinations(range(length), weight):
        yield sum((1 << p) * c for p, c in zip(positions, coefficients))


def split(node: Node, new_q: int) -> list[Node]:
    """Partition both margins by the finer residue without reweighting."""
    left: dict[int, Counter[int]] = defaultdict(Counter)
    right: dict[int, Counter[int]] = defaultdict(Counter)
    for x, count in node.left.items():
        left[x % new_q][x] += count
    for y, count in node.right.items():
        right[y % new_q][y] += count
    return [Node(new_q, left[r], right[r]) for r in left.keys() & right.keys()]


def initial_nodes(left: Iterable[int], right: Iterable[int], width: int,
                  q: int = 1) -> tuple[list[Node], int, int, int]:
    """Generate both laws fully; retain only common coarse cells afterward."""
    lc: dict[int, Counter[int]] = defaultdict(Counter)
    rc: dict[int, Counter[int]] = defaultdict(Counter)
    left_count = right_count = atom_count = 0
    for x in left:
        lc[x // width][x] += 1
        left_count += 1
    for y in right:
        right_count += 1
        cell = y // width
        if cell in lc:
            rc[cell][y] += 1
            atom_count += lc[cell][y]
    nodes = [child for cell in rc
             for child in split(Node(1, lc[cell], rc[cell]), q)]
    return nodes, left_count, right_count, atom_count


def refine(nodes: list[Node], width: int, block: int,
           capture_round: int = 0) -> tuple[dict[str, Any], bool, list[tuple[int, int, int]]]:
    """Choose a radix per node; break equal-score ties by the smaller radix."""
    root = sum(node.score for node in nodes)
    atoms = sum(node.atoms for node in nodes)
    radices = [2**e * 3**(block - e) for e in range(block + 1)]
    stages = []
    frozen = frozen_atoms = 0
    valid = True
    captured = []
    while nodes:
        active = []
        for node in nodes:
            if node.q < width:
                active.append(node)
            else:
                frozen += node.score
                frozen_atoms += node.atoms
                valid &= (len(node.left) == len(node.right) == 1
                          and node.left.keys() == node.right.keys()
                          and node.q < 3**block * width)
        if not active:
            break
        globals_ = [0] * len(radices)
        choices = [0] * len(radices)
        following = []
        variation = 0
        for node in active:
            plans = [split(node, node.q * radix) for radix in radices]
            scores = [sum(child.score for child in plan) for plan in plans]
            for e, score in enumerate(scores):
                globals_[e] += score
            selected = min(range(len(radices)), key=lambda e: (scores[e], radices[e]))
            choices[selected] += 1
            following.extend(plans[selected])
            if block == 1:
                variation += abs(scores[0] - scores[1])
        before = sum(node.score for node in active)
        after = sum(node.score for node in following)
        valid &= after <= min(globals_)
        if block == 1:
            valid &= 2 * after == sum(globals_) - variation
        valid &= frozen_atoms + sum(node.atoms for node in following) == atoms
        stages.append({'before': before, 'global': globals_, 'after': after,
                       'variation': variation, 'nodes': len(active),
                       'next_nodes': len(following), 'choices': choices, 'frozen': frozen})
        if len(stages) == capture_round:
            captured = sorted((node.q, x, y) for node in following
                              for x in node.left for y in node.right)
        nodes = following
    valid &= width * atoms <= frozen
    valid &= frozen < 3**block * width * atoms if atoms else frozen == 0
    return {'root': root, 'stages': stages, 'final': frozen}, valid, captured


def terminal_control(laws: list[tuple[Fraction, list[int], list[int]]],
                     d: int, width: int, block: int, atom: Fraction) -> bool:
    """Check an entire weighted mixture against a separately counted atom."""
    terminal = Fraction()
    actual = Fraction()
    valid = sum(p for p, _, _ in laws) == 1
    for p, left, right in laws:
        nodes, nl, nr, count = initial_nodes(left, right, width)
        result, good, _ = refine(nodes, width, block)
        valid &= good and nl == len(left) and nr == len(right)
        actual += Fraction(d * count, nl * nr) * p
        terminal += Fraction(d * result['final'], width * nl * nr) * p
    return (valid and actual == atom and atom <= terminal
            and (terminal < 3**block * atom if atom else terminal == 0))


def crossing_record(row: dict[str, Any], capture_round: int = 0
                    ) -> tuple[dict[str, Any], bool, list[tuple[int, int, int]]]:
    """Recompute every adaptive round of a retained original crossing law."""
    a, k, s, t, h, block = (row[key] for key in ('A', 'K', 's', 't', 'h', 'block'))
    m, j = a // 2, k // 2
    d, width, q = 2**a - 3**k, 2**(a - s), 2**t * 3**h
    left = (3**(k - j) * (6 * su + 2**(m - 1)) % d
            for su in fixed_carries(m - 2, j - 1))
    right = (-2**m * sv % d for sv in fixed_carries(m, k - j))
    nodes, nl, nr, atoms = initial_nodes(left, right, width, q)
    complete_atoms = sum(node.atoms for node in nodes) == atoms
    result, valid, captured = refine(nodes, width, block, capture_round)
    valid &= (complete_atoms and nl == comb(m - 2, j - 1) and nr == comb(m, k - j)
              and (result['final'] == 0) == (atoms == 0))
    if (a, k) != (12, 6):
        valid &= 7 * k > 4 * a and 2 * 3**k <= 2**a
    return ({'A': a, 'K': k, 's': s, 't': t, 'h': h, 'block': block,
             'D': d, 'width': width, 'N': nl * nr, **result}, valid, captured)


def direct_carry(word: str) -> int:
    """Evaluate a retained full word from the literal carry formula."""
    return sum(2**i * 3**word[i + 1:].count('1')
               for i, bit in enumerate(word) if bit == '1')


def retained_checks(data: dict[str, Any]) -> dict[str, bool]:
    """Verify the finite gain, both contraction failures, and word witnesses."""
    valid = True
    actual_rows = []
    witnesses = []
    for row in [data['global_failure'], *data['local_trials']]:
        capture = 2 if (row['A'], row['K'], row['block']) == (48, 28, 4) else 0
        actual, good, captured = crossing_record(row, capture)
        valid &= good and actual == row
        actual_rows.append(actual)
        if capture:
            witnesses = captured

    global_failure = actual_rows[0]['stages'][0]
    global_ok = (global_failure['before'] == 4968
                 and min(global_failure['global']) == 5184
                 and global_failure['after'] == 0
                 and 23 * min(global_failure['global']) == 24 * global_failure['before'])
    first = actual_rows[2]['stages'][0]
    variation_ok = (first['before'] == 5850 and first['global'] == [5856, 5872]
                    and first['variation'] == 7676 and first['after'] == 2026)
    later = actual_rows[3]['stages'][1]
    growth_ok = (later['before'] == 936 and later['after'] == 1152
                 and 13 * later['after'] == 16 * later['before']
                 and actual_rows[3]['stages'][2]['after'] == 0)
    expected = sorted((r['q'], r['x'], r['y']) for r in data['four_survivors'])
    witness_ok = witnesses == expected and len(witnesses) == 4
    d, width = 2**48 - 3**28, 2**24
    for row in data['four_survivors']:
        word, x, y, q = row['word'], row['x'], row['y'], row['q']
        witness_ok &= (len(word) == 48 and word.count('1') == 28
                       and word[0] == '0' and word[23] == '1'
                       and word[:24].count('1') == 14
                       and x == 3**14 * direct_carry(word[:24]) % d
                       and y == -2**24 * direct_carry(word[24:]) % d
                       and x // width == y // width and (x - y) % q == 0
                       and x != y and q < width)
    return {
        'complete original crossing laws reproduce all retained adaptive packet decisions': valid,
        'every global four-digit plan grows at (40,23), while local choices separate all': global_ok,
        'the exact one-digit variation credit exceeds both global choices at (40,23)': variation_ok,
        'local four-digit choice still grows by 16/13 at (48,28)': growth_ok,
        'four surviving word witnesses retain their literal full-conductor addresses': witness_ok,
    }
