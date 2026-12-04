"""Read exact retained inputs and verify their literal mathematical obligations."""
from fractions import Fraction as F
import json
from pathlib import Path

from checks import require

BASE = Path(__file__).resolve().parents[1]


def load(name):
    return json.loads((BASE / "assets" / name).read_text())


edges = {int(n): (q, y) for n, (q, y) in load("height_edges.json").items()}
for n, (q, y) in edges.items():
    require(n > 0 and n % 2 and y > 0 and y % 2, "positive odd edge")
    require(q >= 2 and q & (q - 1) == 0 and q * y == 3 * n + 1, "exact dyadic edge")
expected = [(255, 46, 4373), (1023, 65, 83501), (4095, 87, 425645), (16383, 101, 9038141)]
for B, depth, height in expected:
    actual_depth, actual_height = 0, 1
    for start in range(1, B + 1, 2):
        n, count, seen = start, 0, set()
        while n != 1:
            require(n not in seen and n in edges, "certificate path ends at one")
            seen.add(n)
            actual_height = max(actual_height, n)
            n = edges[n][1]
            count += 1
        actual_depth = max(actual_depth, count)
    require((actual_depth, actual_height) == (depth, height), "finite depth and whole-height scope")

for profile in load("excursion_witnesses.json"):
    aa, A, r = profile["word"], profile["A"], profile["r"]
    require(len(aa) == r and sum(aa) == A and min(aa) >= 1, "word coverage")
    C, prefix = 0, 0
    for a in aa:
        C = 3 * C + 2**prefix
        prefix += a
    x = F(C, 2**A - 3**r)
    require(str(x) == profile["fixed_point"] and x.denominator > 1, "rational fixed point")
    for witness in profile["shadows"]:
        J, n = witness["repetitions"], int(witness["source"])
        start, values = n, [n]
        for a in aa * J:
            require((3 * n + 1) % 2 ** (a + 1) == 2**a, "literal exact valuation")
            n = (3 * n + 1) >> a
            values.append(n)
        require(str(n) == witness["endpoint"], "literal endpoint")
        require(str(max(values)) == witness["maximum"] and str(min(values)) == witness["minimum"], "whole-height extrema")
        require(start.bit_length() == witness["source_bits"], "original input bit length")
        require(9228 ** (r * J) > 3075 ** (r * J) * 2 ** (A * J), "normalized weight is heavy")
        for j in range(J):
            lap_start = values[j * r]
            require(values[(j + 1) * r] < lap_start, "lap descends")
            require(all(v > lap_start for v in values[j * r + 1:(j + 1) * r]), "first descent")

slopes = load("equal_slope_witnesses.json")
require({row["r"] for row in slopes["first"]} == set(range(2, 17)), "coarsening length coverage")
require(len(slopes["above_cut"]) == 10, "above-cut witness coverage")
for row in slopes["first"] + slopes["above_cut"]:
    aa = row["word0"] + row["word1"]
    path = row["path"]
    require(len(path) == len(aa) + 1 and path[0] == row["source"], "full path retained")
    for n, y, a in zip(path, path[1:], aa):
        require(3 * n + 1 == 2**a * y and n % 2 and y % 2, "coarsening witness edge")
    require(sum(row["word0"]) == sum(row["word1"]) == row["A"], "equal total slopes")
    require(row["word0"] != row["word1"] and row["C0"] != row["C1"], "different intercepts")
    require(2 ** row["A"] > 3 ** row["r"], "contracting slope")
    require(row["source"] <= 2 ** (row["A"] + 1), "violation of coarse height claim")
for row in slopes["above_cut"]:
    require(min(row["path"]) >= 1025, "whole path above cutoff")

record = load("first_visit_profiles.json")
fresh = json.loads((BASE / "output" / "first_visit_certificate.json").read_text())
for key in ("B", "edge", "profiles", "scaled_power_bits", "exponent_interval"):
    require(record[key] == fresh[key], "regenerated first-visit input profiles")
require(F(fresh["rigorous_reversal_margin"]) > F(1, 4000), "infinite-tail reversal margin")
print("Exact retained words, paths, heights, first-visit profiles, and coverage verified.")
