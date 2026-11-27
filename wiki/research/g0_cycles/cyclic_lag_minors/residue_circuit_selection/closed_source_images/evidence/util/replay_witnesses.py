"""Replay retained witnesses independently of their search and parsing routines."""

from evidence_support import OUT, ASSETS, require
import json
import math
import sys
from fractions import Fraction as F
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import even_image as support


def native(n, mu=3):
    n = abs(n)
    if not n:
        return 0
    g = 1
    for p in (2, mu):
        while n % p == 0:
            n //= p
            g *= p
    return g


def norm(x):
    x = F(x)
    require((x), 'exact obligation at line 27')
    return F(abs(x.numerator) // native(x.numerator), x.denominator // native(x.denominator))


data = json.loads(support.ASSET.read_text())
words = {name: w for name, w, mu, c in data["sources"]}
words.update({"long " + str(item["trial"]): item["word"] for item in data["long"]})

# Exact coefficients, not the discovery solver's Boolean success field.
w = words["long 1"]
D, nums = support.source(w)
cut = min(range(len(w)), key=nums.__getitem__)
w = w[cut:] + w[:cut]
D, nums = support.source(w)
bits = support.shortcut(w)
bit_string = "".join(map(str, bits))
require(((bit_string + bit_string).find(bit_string, 1) == len(bits)), 'exact obligation at line 43')
z = F(nums[0], D)
q = z.denominator
lo, hi = support.mass_bins(w, 16)
record = json.loads((ASSETS / "rank_two_witness.json").read_text())[0]
coeff = {int(i): int(c) for i, c in record["coefficients"]}
rows = support.affine_rows(bits, sorted(set(coeff) | {i + 1 for i in coeff}))
r, Q = support.root_class(bits, -629, 24)
require(((str(r), str(Q)) == tuple(record["class"])), 'exact obligation at line 51')
require(((str(lo), str(hi)) == tuple(record["paid_interval"])), 'exact obligation at line 52')
odd = {i: c for i, c in coeff.items() if bits[i % len(bits)]}
require((len(odd) == 2 and sorted(odd.values()) == [-1, 1]), 'exact obligation at line 54')
require((sorted(odd) == [-604, -507]), 'exact obligation at line 55')
left = {}
right = {}
for i, c in coeff.items():
    u, v, _ = support.context_residues(bits, i, 4, 8)
    left[u] = left.get(u, 0) + c
    right[v] = right.get(v, 0) + c
require((not any(left.values()) and not any(right.values())), 'exact obligation at line 62')
values = []
for shift in (0, 1):
    a = sum(c * rows[i + shift][0] for i, c in coeff.items())
    b = sum(c * rows[i + shift][1] for i, c in coeff.items())
    image = (a * r + b, a * Q)
    require((all(x.denominator == 1 for x in image)), 'exact obligation at line 68')
    g = native(math.gcd(*(int(x) for x in image)))
    require((max(abs(a * lo + b), abs(a * hi + b)) < g), 'exact obligation at line 70')
    value = a * z + b
    values.append(value)
    require((value and (q * value).denominator == 1 and norm(q * value) >= 1), 'exact obligation at line 73')
    # Full changed-forcing ordinary class, not just the smaller sublattice qC.
    rq = q * r % Q
    cleared_image = (a * rq + q * b, a * Q)
    require((all(x.denominator == 1 for x in cleared_image)), 'exact obligation at line 77')
    require((native(math.gcd(*(int(x) for x in cleared_image))) == g), 'exact obligation at line 78')
    require((q * max(abs(a * lo + b), abs(a * hi + b)) >= g), 'exact obligation at line 79')
require((2 * values[1] == values[0] + 2 * sum(c * (rows[i][0] * z + rows[i][1]) for i, c in odd.items())), 'exact obligation at line 80')

# Directly recompute every retained token, without prefix-order comparisons or DP.
rooted = json.loads((ASSETS / "ordered_core_rooted.json").read_text())["rooted_parsings"]
rooted += json.loads((ASSETS / "ordered_core_short.json").read_text())
for record in rooted:
    w = words[record["name"]]
    D, nums = support.source(w)
    cut = record["source_rotation"]
    require((nums[cut] == min(nums) and F(nums[cut], D) > F(43289, 1909)), 'exact obligation at line 89')
    w = w[cut:] + w[:cut]
    state = record["initial_and_final_state"]
    require((state == 0 and w[0] == 1 and w[-1] >= 2), 'exact obligation at line 92')
    r = L = M = end = 0
    for i, j, kind in record["tokens"]:
        require((i == end and i < j <= len(w)), 'exact obligation at line 95')
        end = j
        if kind == "one":
            require((j == i + 1 and w[i] == 1), 'exact obligation at line 98')
            r += state == 0
            L += 1
            state = 1
        else:
            require((kind == "core" and j - i <= record["h"]), 'exact obligation at line 103')
            S = B = 0
            for exponent in w[i:j]:
                S = 3 * S + 2 ** B
                B += exponent
            d = 2 ** B - 3 ** (j - i)
            require((d > 0 and 1909 * S <= 43289 * d), 'exact obligation at line 109')
            require((25 * 3 ** (j - i) < 24 * 2 ** B), 'exact obligation at line 110')
            M += 1
            state = 0
    require((end == len(w) and state == record["initial_and_final_state"]), 'exact obligation at line 113')
    require(((r, L, M) == (record["r"], record["L"], record["M"])), 'exact obligation at line 114')
    require((r <= (55 if record["h"] == 2048 else 64)), 'exact obligation at line 115')
print("PASS: exact long-first coefficients, native divisors, changed-forcing clearing, and all five minimum-rooted core certificates")
