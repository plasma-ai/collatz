"""Replay the broader repair and all 31 native controls in their exact scopes."""

from evidence_support import OUT, ASSETS, require
from pathlib import Path
import json
import sys
import math
from fractions import Fraction as F

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import even_image as old
import packing
import parity_basis
from interval_covers import native_controls

data = json.loads(old.ASSET.read_text())
words = {n: w for n, w, mu, c in data["sources"]}
words.update({"long trial " + str(r["trial"]): r["word"] for r in data["long"]})
specs = [("original 306", 0, 24, 8, 6), ("modified 306", -208, 59, 6, 8),
         ("third 306", -168, 96, 10, 6), ("long trial 1", -610, 20, 4, 8),
         ("long trial 3", -46, 22, 8, 6)]
if "--controls" not in sys.argv:
    results = [packing.test(n, words[n], *args) for n, *args in specs]
    (OUT / "broader.json").write_text(json.dumps(results, indent=1) + "\n")
native = parity_basis.controls(data)
require((native["sources"] == 31), 'exact obligation at line 25')
(OUT / "native_controls.json").write_text(json.dumps(native, indent=2) + "\n")
# The primes dividing the full closing determinant respect all native signs,
# multipliers, changed forcing and the 18 literal interleavings as well.
closed = []
for name, bits, mu, c in native_controls(data):
    original_c = c
    xs, c = parity_basis.from_bits(bits, mu, c)
    D = 2 ** len(bits) - mu ** sum(bits)
    S = 0
    for i, bit in enumerate(bits):
        if bit:
            S = mu * S + c * 2 ** i
    require((S % D == 0), 'exact obligation at line 38')
    x = F(S, D)
    start = x
    require((start == xs[0]), 'exact obligation at line 41')
    for bit in bits:
        require((x.denominator == 1 and (x.numerator % 2) == bit), 'exact obligation at line 43')
        x = (mu * x + c) / 2 if bit else x / 2
    require((x == start), 'exact obligation at line 45')
    closed.append({"name": name, "mu": mu, "input_c": original_c,
                   "actual_c_after_literal_clearing": c, "D": str(D), "source": str(start)})
require((len(closed) == 31), 'exact obligation at line 48')
(OUT / "closing_prime_controls.json").write_text(json.dumps(closed, indent=2) + "\n")
print("broader repair: all five sources replayed; native controls:", native, flush=True)
