#!/usr/bin/env python3
"""Refutation review 4 of L115, leg V: the m = 5, E = 32 upper
certificate in the claim's own units.

The frozen statement records the upper certificate 2/1 at m = 5,
E = 32, L = 256 and says "L = 256 is too short to separate from 2".
This leg rebuilds maxcol_32 by the forward route of r4_windows.py and
reports, exactly, (a) that 2/1 passes (maxcol < 2^256), (b) that the
threshold ladder's next entry 511/256 fails, and (c) that a rational
strictly below 2 off the ladder, 1999/1000, passes, giving the
non-vacuous all-k bound S_32(k) <= (2000/1999)^256 (1999/1000)^k by
the statement's own part (ii) theorem. So the window at L = 256 does
separate the E = 32 fragment from rate 2; only the ladder's resolution
does not.

Rerun from the repository root:
    uv run --no-sync python \
      wiki/theory/models_computation/L115_bounded_excess_fragments/evidence/verify/refutation_review_4/r4_vacuity.py
Exit 0 iff (a), (b) and (c) all hold as stated. Runtime a few seconds.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from r4_windows import forward_colsums, rate, windows  # noqa: E402

L, E = 256, 32
blocks = windows(5, L, 1024)
assert len(blocks) == L + 1
mx = max(max(forward_colsums(w, E)) for w in blocks)
a = mx < 2 ** L
b = not (mx * 256 ** L < 511 ** L)
c = mx * 1000 ** L < 1999 ** L
print(f'maxcol_32^(1/256) = {rate(mx, L):.8f}; 2^256 - maxcol has '
      f'{(2 ** L - mx).bit_length()} bits')
print(f'(a) 2/1 passes: {a}; (b) 511/256 fails: {b}; '
      f'(c) 1999/1000 passes: {c}')
sys.exit(0 if a and b and c else 1)
