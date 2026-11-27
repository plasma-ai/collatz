"""Exact failure witnesses and fixed fixture generators for the carry sketch."""

from __future__ import annotations

import json
from fractions import Fraction as F
from heapq import heapify, heappop, heappush
from importlib.util import module_from_spec, spec_from_file_location
from math import gcd
from pathlib import Path

from tools import Checker


def signed_difference(values: list[int], ids: list[int]) -> dict[int, int]:
    """Keep exact leaf signs during deterministic largest differencing."""
    heap = [(-values[i], i) for i in ids]
    heapify(heap)
    nodes = {}
    serial = len(values)
    while len(heap) > 1:
        left, right = heappop(heap), heappop(heap)
        nodes[serial] = (left[1], right[1])
        heappush(heap, (left[0] - right[0], serial))
        serial += 1
    signs = {}
    stack = [(heap[0][1], 1)]
    while stack:
        node, sign = stack.pop()
        if node in nodes:
            left, right = nodes[node]
            stack.extend(((left, sign), (right, -sign)))
        else:
            signs[node] = sign
    return signs


def run(wiki: Path, checker: Checker) -> None:
    """Reconstruct two scoped failures and the three coprime bridge fixtures."""

    def require(condition: object, label: str) -> None:
        if not checker.check(label, bool(condition)):
            raise ValueError(label)

    path = (
        wiki
        / 'theory/g0_cycles/L1064_one_carry_mechanical_cycle_exclusion/evidence/main.py'
    )
    spec = spec_from_file_location('retained_one_carry_interface', path)
    if spec is None or spec.loader is None:
        raise ValueError('Cannot load the retained exact norm implementation')
    interface = module_from_spec(spec)
    spec.loader.exec_module(interface)

    word = interface.mechanical(41, 65)
    word[11] += 1
    word[13] -= 1
    require(min(word) >= 1, 'two-prefix word admissible')
    delta, rs = interface.rotations(word)
    shell = interface.normalized_shell(word)
    product = [x - y for x, y in zip(interface.shift(shell, 1), shell)]
    expected = [F(0)] * 41
    expected[0] = F(1)
    for j in (39, 15):
        expected[j] -= 1
        expected[j + 1] += 1
    require(product == expected, 'literal two-prefix sparse polynomial')
    norm = abs(interface.norm(product))
    require(
        norm == 570974888453669833 > delta == 420491770248316829,
        'fixed sparse norm exceeds whole conductor',
    )
    require(min(rs) > delta, 'two-prefix witness has no small rotation')

    word = [1, 1, 1, 2, 2, 2, 1, 1, 1, 5, 1, 1, 2, 2]
    delta, rs = interface.rotations(word)
    require((len(word), sum(word)) == (14, 23), 'vanishing witness totals')
    require(delta // gcd(delta, rs[0]) == 79, 'vanishing witness denominator')
    values = [F(n, delta) for n in rs]
    indices = [0, 3, 4, 6, 7, 9]
    require(
        [79 * values[i] for i in indices] == [385, 1487, 1135, 673, 1049, 2459],
        'exact vanishing coordinates',
    )
    require(
        -rs[0] - rs[3] + rs[4] - rs[6] - rs[7] + rs[9] == 0,
        'even-support signed vanishing',
    )
    require(79 * sum(values) == 12986 < 2**14, 'finite pigeonhole regime')

    base = json.loads(
        (
            wiki
            / 'theory/g0_cycles/L1057_uniform_weighted_pair_certificate/evidence/assets/word.json'
        ).read_text()
    )
    for swap in (None, (195, 264), (155, 147)):
        word = base.copy()
        if swap is not None:
            i, j = swap
            word[i], word[j] = word[j], word[i]
        require(
            (sum(word), len(word), sum(e >= 2 for e in word)) == (485, 306, 110),
            'bridge fixture totals',
        )
        require(
            gcd(sum(word), len(word)) == 1,
            'nontrivial repeated-base parsing unavailable',
        )
        delta, rs = interface.rotations(word)
        require(
            delta > 0 and min(rs) > delta,
            'positive bridge fixture with all rotations above one',
        )
    words = [base]
    for blocks in (
        [(9, 2), (18, 18), (27, 12)],
        [(2301, 1346), (3631, 2124)],
        [(2301, 1346), (2301, 1346), (3631, 2124)],
    ):
        words.append([e for k, ell in blocks for e in [1] * (k - 1) + [ell + 1]])
    supports = []
    for word in words:
        delta, rs = interface.rotations(word)
        found = False
        drops = [None] if len(word) % 2 else list(range(min(12, len(word))))
        for drop in drops:
            ids = [i for i in range(len(word)) if i != drop]
            signs = signed_difference(rs, ids)
            require(
                set(signs) == set(ids) and set(signs.values()) <= {-1, 1},
                'signed leaves reconstruct support',
            )
            numerator = sum(signs[i] * rs[i] for i in ids)
            require(numerator % 2, 'odd-support differencing is nonzero')
            if abs(numerator) < delta:
                found = True
                supports.append(len(ids))
                break
        require(found, 'retained counterword has an exact signed certificate')
    require(supports == [305, 53, 5931, 8233], 'retained signed support sizes')
    print('Signed certificates on four fixed counterwords; supports:', supports)
    print(
        'Retained carry tests: exact two-prefix norm failure, signed vanishing, three coprime fixtures'
    )
