"""Structured attacks on the proposed all-time terminal height price.

The inverse families end in specified small odd states. Negative-cycle lifts
and sparse-bit families test long legal near-control prefixes. All reported
passes complete both actual positive orbits; an iteration cap is unresolved.
"""

import math
import random

from .price import test


def main():
    cases = {}

    def add(r, family):
        if r >= 4 and r % 2 == 0:
            cases.setdefault(r, family)

    for k in range(2, 513):
        for c in (0, 2, 4, 6, 8, 10, 12, 26, 28, 52, 54):
            add((1 << k) + c, "power-plus-small")
            add((1 << k) - c, "power-minus-small")
        for a in (1, 3, 5, 7, 9, 13, 17, 27, 41, 73, 115, 243):
            add(a * (1 << k), "scaled-power")
        for target in (1, 5, 7, 13, 17, 23, 25, 31, 41, 47, 73, 97):
            if ((1 << k) * target - 1) % 3 == 0:
                add(((1 << k) * target + 2) // 3, "odd-predecessor")
        for negative in (-4, -6, -9, -13, -20, -30):
            add((1 << k) + negative, "negative-cycle-lift")
        for j in (1, k // 4, k // 2, 3 * k // 4, k - 1):
            if 0 < j < k:
                add((1 << k) + (1 << j), "two-bits")
                add((1 << k) - (1 << j), "bit-run")
    random.seed(5284)
    seeds = [28, 54, 98, 704, 871, 6171, 77031, 837799, 670617279, 9780657631]
    for seed in seeds:
        for k in range(0, 64):
            for d in (-6, -4, -2, 0, 2, 4, 6):
                add(2 * (seed << k) + d, "record-perturbation")
    top = []
    failures = []
    unresolved = []
    family_counts = {}
    for idx, (r, family) in enumerate(cases.items()):
        m, bad, done = test(r, 30000)
        family_counts[family] = family_counts.get(family, 0) + 1
        score = math.log(m[0]) / math.log(r)
        entry = dict(
            r=r,
            family=family,
            height=m[0],
            t=m[1],
            K=m[2],
            z=m[3],
            y=m[4],
            exponent=score,
        )
        if len(top) < 15 or score > top[-1]["exponent"]:
            top.append(entry)
            top.sort(key=lambda a: a["exponent"], reverse=True)
            top = top[:15]
        if bad is not None:
            failures.append(dict(r=r, family=family, witness=bad))
        if not done:
            unresolved.append(r)
    result = dict(
        cases=len(cases),
        completed=len(cases) - len(unresolved),
        families=family_counts,
        fifth_power_failures=failures,
        unresolved=unresolved,
        top=top,
    )
    return result
