#!/usr/bin/env python3
"""Leg D of refutation review 3 of L335: does the author's (b) leg fail
on a wrong map? (checklist: a harness leg with no failing input is
decoration).

Plant. In a temporary copy of the author's evidence program
(../../main.py, read from the tree by path), the forward map f_apply
is replaced by a doubling map on B_j, x -> 2^j + (2 (x - 2^j) mod 2^j),
whose region coding has exponentially many itineraries. The backward
helper f_preimage is left as written, as a bug confined to one helper
would leave it.

Expected and asserted (exit 0 iff both hold):
  D1 the author's check "complexity (b): p_j(m) <= m+1" still reports
     ok on the mutant, because its count is bounded by the number of
     arcs of the cut chain by construction (decoration finding F3);
  D2 a direct itinerary count for the same doubling map, by exact
     sampled points (every sampled itinerary is realized, so the count
     is a lower bound of p_j(m)), already exceeds m + 1: a count of
     realized itineraries, as in leg A, fails on the wrong map.

Rerun: python3 leg_d_decoration.py   (needs the repository's .venv
python for the author's `tools` import; ~2 s). The temporary copy is
written under the system temporary directory and removed.
"""

import os
import subprocess
import sys
import tempfile
from fractions import Fraction
from pathlib import Path

here = Path(__file__).resolve().parent
author = here.parent.parent / "main.py"
root = here
while not (root / "pyproject.toml").exists():
    root = root.parent

source = author.read_text()
original = """def f_apply(j, x):
    # the region-forced continuation map on B_j (exact rationals)
    if x < gamma_of(j):
        return Fraction(3 * x + 1, 2)
    return Fraction(3 * x + 1, 4)
"""
mutant = """def f_apply(j, x):
    # PLANTED: doubling map on B_j
    return 2**j + (2 * (x - 2**j)) % (2**j)
"""
if original not in source:
    print("author program text changed; plant site not found")
    sys.exit(2)

with tempfile.TemporaryDirectory() as tmp:
    planted = Path(tmp) / "main_planted.py"
    planted.write_text(source.replace(original, mutant))
    env = dict(os.environ, PYTHONPATH=str(root))
    run = subprocess.run(
        [sys.executable, str(planted), "--quick"],
        capture_output=True, text=True, env=env, cwd=str(root),
    )
lines = [line for line in run.stdout.splitlines() if "complexity (b)" in line]
d1 = len(lines) == 1 and "[ok]" in lines[0]
print("author leg on planted doubling map:", lines[0].strip() if lines else run.stderr[-400:])


def doubling_cylinders(j, m_max):
    lo, hi = Fraction(2**j), Fraction(2 ** (j + 1))
    gamma = Fraction(2 ** (j + 2) - 1, 3)

    def g(x):
        return lo + (2 * (x - lo)) % (2**j)

    # lower bound of p_j(m): itineraries of the exact grid points of
    # mesh 2^{j - m_max}; each one is realized by its grid point
    mesh = Fraction(2**j, 2**m_max)
    words = set()
    x = lo
    while x < hi:
        word, y = [], x
        for _ in range(m_max):
            word.append(1 if y < gamma else 2)
            y = g(y)
        words.add(tuple(word))
        x += mesh
    return len(words)


p = doubling_cylinders(3, 10)
d2 = p > 11
print(f"sampled lower bound of p_j(m) for the doubling map, j = 3, m = 10: {p} (> 11: {d2})")
print("D1 author (b) leg passes on the wrong map:", d1)
print("D2 an itinerary count fails on the wrong map:", d2)
print("LEG D:", "PASS" if d1 and d2 else "FAIL")
sys.exit(0 if d1 and d2 else 1)
