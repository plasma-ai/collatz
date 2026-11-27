"""Bounded exact test of ordered expansive G returns, not a universal proof."""
from itertools import combinations
import json
from math import comb
from pathlib import Path


def run(check):
    rows = []
    for t in range(1, 25):
        for o in range(1, t + 1):
            a, den = 3**o, 1 << t
            check((1 << (t-o)) * (a-(1 << o)) <= 3**t-2**t,
                  "all-odd word bounds every constant on the slice")
            delta = a - den
            if delta <= 0:
                continue
            cmin = a - (1 << o)
            cmax = cmin * (1 << (t - o))
            lo, hi = delta + cmin, (cmax - delta) // 27
            if lo > hi:
                continue
            powers = [3**(o-j-1) for j in range(o)]
            constants = {
                sum((1 << pos) * powers[j] for j, pos in enumerate(positions))
                for positions in combinations(range(t), o)
            }
            check(len(constants) == comb(t, o), "word constants are distinct on this fixed slice")
            found = [c for c in constants if lo <= c <= hi and c-delta in constants and 27*c+delta in constants]
            check(not found, f"no expansive ordered G return at t={t},o={o}")
            rows.append({"length": t, "odd_count": o, "constants": len(constants)})
    out = Path(__file__).resolve().parents[1] / "output"
    out.mkdir(exist_ok=True)
    (out / "word_constants.json").write_text(json.dumps({"length_cap": 24, "tested_slices": rows}, indent=2) + "\n")
