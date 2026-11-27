"""Bounded counterexample tests for the two newly derived exact laws."""

from __future__ import annotations

from itertools import combinations
from math import gcd

from .repeated_blocks import audit_cycle, compositions
from .smooth_spread import inspect
from .transfer_checks import data, literal


def run():
    count = repeat_tests = rigid_cases = 0
    signs = {'positive': 0, 'negative': 0}
    for m in (3, 5):
        for length in range(2, 5):
            for exponent in range(length + 1, length + 5):
                family = tuple(compositions(exponent, length))
                x, y = (1 << exponent, m**length)
                for blocks in combinations(family, 2):
                    cs = [data(w, m)[0] for w in blocks]
                    spread = max(cs) - min(cs)
                    for indices in (
                        (0, 1),
                        (0, 0, 1),
                        (0, 0, 0, 1),
                        (0, 0, 1, 1),
                        (0, 1, 0, 1),
                    ):
                        word = sum((blocks[j] for j in indices), ())
                        c, d = data(word, m)
                        q = d // gcd(c, d)
                        ns = literal(word, q, m)
                        rec = dict(
                            blocks=blocks,
                            indices=indices,
                            m=m,
                            q=q,
                            X=x,
                            Y=y,
                            boundary_states=ns[::length],
                            spread_test=abs(q) * spread < max(x, y) ** 2,
                        )
                        repeats = audit_cycle(rec)
                        law = inspect(rec)
                        repeat_tests += len(repeats)
                        rigid_cases += law['rigid']
                        count += 1
                        signs['positive' if q > 0 else 'negative'] += 1
    out = dict(
        cycles=count,
        repeated_runs=repeat_tests,
        smooth_rigid_cases=rigid_cases,
        offset_signs=signs,
    )
    return out
