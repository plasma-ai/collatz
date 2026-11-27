"""Complete scale-interval first test on the integral control cycles.

For 0<alpha<=1 and lift radius R, nearest(alpha*Q_i) changes only at
(2*n+1)/(2*Q_i). The exact scan uses these breakpoints, not a parameter grid.
No target enters the construction. Breakpoint values are right-continuous.
"""

import json
from fractions import Fraction as F
from pathlib import Path

from util.changed import cycle, gauge, need
from util.quotient import embed, image_cycles


def output_path(name):
    root = Path(__file__).resolve().parents[1] / "output"
    root.mkdir(parents=True, exist_ok=True)
    return root / name


def scan(w, m, d, radius):
    xs = cycle(w, m, d)
    pp, qq = gauge(w, xs)
    need(all(x.denominator == 1 and x > 0 for x in qq), "positive integer scale scan")
    qq = tuple(map(int, qq))
    breaks = sorted({F(0), F(1)} | {F(2 * n + 1, 2 * q) for q in qq for n in range(q)})
    intervals = {}
    for low, high in zip(breaks, breaks[1:]):
        alpha = (low + high) / 2
        ns = tuple(
            (2 * alpha.numerator * q + alpha.denominator) // (2 * alpha.denominator)
            for q in qq
        )
        images = []
        for n in ns:
            candidates = set()
            for lift in range(-radius, radius + 1):
                v = n - lift
                if v > 0:
                    candidates.add(v // (v & -v))
            images.append(candidates)
        for target in image_cycles(images, m, d):
            if m == 3 and abs(d) == 1 and len(target) == 1 and abs(target[0]) == 1:
                continue
            if (len(target), max(target)) >= (len(w), max(xs)):
                continue
            if embed(images, target) is None:
                continue
            key = tuple(sorted(target))
            if key not in intervals:
                intervals[key] = []
            if intervals[key] and intervals[key][-1][1] == low:
                intervals[key][-1] = (intervals[key][-1][0], high)
            else:
                intervals[key].append((low, high))
    return len(breaks) - 1, intervals


def run():
    # A cycle can disappear at a quantization breakpoint without a replacement.
    for alpha, expected in ((F(1023, 1024), True), (F(1017, 1024), False)):
        coordinates = [
            (2 * alpha.numerator * q + alpha.denominator) // (2 * alpha.denominator)
            for q in (52, 66, 83)
        ]
        images = [{v // (v & -v)} for v in coordinates]
        found = image_cycles(images, 5, 1)
        need(bool(found) == expected, "scale continuation counterexample")
        print("CONTINUATION", str(alpha), coordinates, "cycles", found, flush=True)
    results = []
    for label, w, m, d in [
        ("five_13", (1, 1, 5), 5, 1),
        ("five_17", (1, 3, 3), 5, 1),
        ("five_least", (1, 4), 5, 1),
        ("minus_17", (1, 1, 1, 2, 1, 1, 4), 3, -1),
        ("minus_5", (1, 2), 3, -1),
    ]:
        for radius in (0, 1):
            n, regions = scan(w, m, d, radius)
            row = dict(
                label=label,
                radius=radius,
                scale_cells=n,
                targets=[
                    dict(values=key, intervals=value) for key, value in regions.items()
                ],
            )
            results.append(row)
            print(
                "SCALE",
                label,
                "R",
                radius,
                "cells",
                n,
                "target count",
                len(regions),
                "first intervals",
                [
                    (tuple(map(str, key)), tuple(map(str, value[0])))
                    for key, value in regions.items()
                ],
                flush=True,
            )
    output_path("scale_cells.json").write_text(
        json.dumps(results, default=str, indent=2) + "\n"
    )
