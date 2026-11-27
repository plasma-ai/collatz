"""Least-input queries by intersecting ordered guarded-map images.

Only previously retained minima are queried. There is no extension of
the endpoint census or a claim that this finite algorithm gives a
uniform asymptotic bound.
"""

from __future__ import annotations

import json
from bisect import bisect_left
from dataclasses import dataclass
from pathlib import Path

from .guarded_cf import complete_map, direct, driver
from .native import require


@dataclass
class OrderedMap:
    P: int
    Q: int
    corrections: tuple
    sign: int = 1

    def __post_init__(self):
        inv = pow(self.P, -1, self.Q)
        pairs = sorted(
            ((self.sign * r * inv) % self.Q or self.Q, r) for r in self.corrections
        )
        self.inputs = [x for x, _ in pairs]
        self.outputs = [(self.P * x - self.sign * r) // self.Q for x, r in pairs]
        require(
            self.outputs == sorted(set(self.outputs)),
            'self.outputs == sorted(set(self.outputs))',
        )
        require(min(self.outputs) > 0, 'min(self.outputs) > 0')
        require(
            self.outputs[-1] < self.outputs[0] + self.P,
            'self.outputs[-1] < self.outputs[0]+self.P',
        )

    @classmethod
    def from_full(cls, full, sign=1, prefix=False):
        if prefix:
            a = full.a
            return cls(
                4 * full.p,
                a * a * full.modulus,
                tuple(full.p * (a + 2) + a * a * r for r in full.corrections),
                sign,
            )
        return cls(full.p, full.modulus, full.corrections, sign)

    def domain_ceiling(self, bound):
        h = max(0, (bound - self.inputs[0]) // self.Q)
        index = bisect_left(self.inputs, bound - self.Q * h)
        if index == len(self.inputs):
            h += 1
            index = 0
        return self.inputs[index] + self.Q * h, self.outputs[index] + self.P * h

    def image_ceiling(self, bound):
        h = max(0, (bound - self.outputs[0]) // self.P)
        index = bisect_left(self.outputs, bound - self.P * h)
        if index == len(self.outputs):
            h += 1
            index = 0
        return self.inputs[index] + self.Q * h, self.outputs[index] + self.P * h


def first_composed(left, right, lower=1):
    x, value = left.domain_ceiling(lower)
    jumps = 0
    while True:
        accepted, end = right.domain_ceiling(value)
        jumps += 1
        if accepted == value:
            return x, value, end, jumps
        # The least remaining possibility must have its left-map output
        # at least the right domain's next accepted integer. Strict order
        # makes this a certified skipped interval, not a heuristic jump.
        x, value = left.image_ceiling(accepted)


def run():
    old = json.loads(
        (Path(__file__).resolve().parents[1] / 'assets' / 'expected.json').read_text()
    )['blocks']
    checked = 0
    for a, sign, cap in ((3, 1, 12), (3, -1, 12), (5, 1, 5)):
        for q in range(2, cap + 1):
            word = driver(a, q)
            whole = OrderedMap.from_full(complete_map(a, word), sign, True)
            for split in range(1, q):
                left = OrderedMap.from_full(complete_map(a, word[:split]), sign, True)
                right = OrderedMap.from_full(complete_map(a, word[split:]), sign)
                for lower in (1, whole.inputs[0] + 1, whole.Q + 17):
                    got = first_composed(left, right, lower)
                    wanted = whole.domain_ceiling(lower)
                    require(
                        got[0] == wanted[0] and got[2] == wanted[1],
                        'got[0] == wanted[0] and got[2] == wanted[1]',
                    )
                    checked += 1
    report = dict(exhaustive_small_composition_queries=checked, retained_minima=[])
    # At q=30 only 128+1024 branch corrections are materialized, instead
    # of 131072 complete corrections. The output is checked against the
    # existing complete census, not presented as a new census.
    for q, split in ((5, 2), (12, 5), (20, 12), (30, 12)):
        word = driver(3, q)
        left = OrderedMap.from_full(complete_map(3, word[:split]), prefix=True)
        right = OrderedMap.from_full(complete_map(3, word[split:]))
        y, middle, end, jumps = first_composed(left, right)
        require(
            y == old['3'][q]['minimum_plus_endpoint'],
            "y == old['3'][q]['minimum_plus_endpoint']",
        )
        z0 = (4 * y - 5) // 9
        native = direct(3, 1, z0, word)
        require(
            native[0][split] == middle and native[0][-1] == end,
            'native[0][split] == middle and native[0][-1] == end',
        )
        report['retained_minima'].append(
            dict(
                q=q,
                split=split,
                minimum_original_endpoint=y,
                branches_in_parts=len(left.inputs) + len(right.inputs),
                full_branches=len(left.inputs) * len(right.inputs),
                certified_order_jumps=jumps,
            )
        )
    return report
