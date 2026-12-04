"""Exhaust every positive odd start below 1025 with exact accelerated steps."""

import json
from pathlib import Path

HERE = Path(__file__).resolve().parents[1] / "output"
edges = {}
longest = 0
for start in range(1, 1025, 2):
    x = start
    seen = set()
    while x != 1:
        if not (x > 0 and x % 2 and (x not in seen) and (len(seen) < 10000)):
            raise AssertionError("height_floor.py: obligation at source line 11")
        seen.add(x)
        y = 3 * x + 1
        while y % 2 == 0:
            y //= 2
        if x in edges:
            if not edges[x] == y:
                raise AssertionError("height_floor.py: obligation at source line 15")
        edges[x] = y
        x = y
    longest = max(longest, len(seen))
if not len(range(1, 1025, 2)) == 512:
    raise AssertionError("height_floor.py: obligation at source line 19")
out = {
    "odd_starts": 512,
    "exclusive_bound": 1025,
    "edges": len(edges),
    "maximum": max(edges),
    "longest": longest,
}
(HERE / "height_floor.json").write_text(json.dumps(out, indent=2) + "\n")
print(out)
