"""First repair test: allow every seven-bit output with five odd steps.

Classify current-input-block affine maps with 0<alpha<1 and whole-cylinder
integrality. This changes the image class; it does not establish closure.
"""

from fractions import Fraction
from itertools import product
import json
from pathlib import Path


def output_path(name):
    path = Path(__file__).resolve().parents[1] / "output"
    path.mkdir(exist_ok=True)
    return path / name



def carry(word):
    a = c = 0
    for j, bit in enumerate(word):
        if bit:
            a += 1
            c = 3 * c + 2 ** j
    return c


words = [bits for bits in product((0, 1), repeat=7) if sum(bits) == 5]
out = {carry(bits): "".join(map(str, bits)) for bits in words}
cin = [287, 251]
res = [(-c * pow(243, -1, 128)) % 128 for c in cin]
rows = []
for a in range(1, 128):
    lo = -((-(a * min(cin) - 128 * max(out))) // 115)
    hi = (a * max(cin) - 128 * min(out)) // 115
    choices = [[b for b in range(lo, hi + 1) if (a * res[e] + b) % 128 == 0]
               for e in (0, 1)]
    for b0, b1 in product(*choices):
        b = [b0, b1]
        matrix = []
        good = True
        for e in (0, 1):
            row = []
            for f in (0, 1):
                num = 128 * b[f] - 243 * b[e] + a * cin[e]
                if num % 128 or num // 128 not in out:
                    good = False
                    break
                row.append(out[num // 128])
            matrix.append(row)
        if good:
            rows.append(dict(alpha=str(Fraction(a, 128)), beta=[str(Fraction(v, 128)) for v in b],
                             output=matrix,
                             positive_for_n_at_least=max((-v) // a + 1 for v in b)))
if not rows:
    raise RuntimeError("Known A/B calibrations missing")
for slope, offsets in [(Fraction(13, 16), [Fraction(-15, 16), Fraction(-11, 16)]),
                       (Fraction(17, 32), [Fraction(-75, 32), Fraction(-55, 32)])]:
    if not any(Fraction(row["alpha"]) == slope and list(map(Fraction, row["beta"])) == offsets for row in rows):
        raise RuntimeError("A/B calibration missing")
output_path("expanded_alphabet.json").write_text(json.dumps(rows, indent=2) + "\n")
print(json.dumps(dict(count=len(rows), minimum_alpha=rows[0]["alpha"], maps=rows), indent=2))
