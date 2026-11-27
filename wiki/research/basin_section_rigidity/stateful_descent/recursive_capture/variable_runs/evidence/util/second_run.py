"""Match a second variable odd run inside the zero-offset language.

B_s=u o**s E and D_s=J o**(s+t) F have equal zero offsets when
F(0)=E(0), d=a_E-a_F, t=d-v, and J(0)=3**v*2**(d-v-2).
The zero-head gain is a_J-v-1. Only exact dyadic targets are queried.
"""
from paths import OUT, ASSETS
import json
import sys
from fractions import Fraction as F
from pathlib import Path
base = OUT
from heads import heads
rows = []
for d in range(-16, 13):
    best = None
    for v in range(129):
        z = F(3) ** v * F(2) ** (d - v - 2)
        for aj, bj, J in heads(z, 0):
            gain = aj - v - 1
            cand = (gain, -len(J), d, v, J, bj)
            if best is None or cand > best:
                best = cand
    if best:
        rows.append(dict(d=d, gain=best[0], v=best[3], J=best[4], bj=best[5], t=d - best[3], s_min=max(1, best[3] - d)))
(base / 'second_run.json').write_text(json.dumps(rows, indent=1))
print(json.dumps(rows, indent=1))
