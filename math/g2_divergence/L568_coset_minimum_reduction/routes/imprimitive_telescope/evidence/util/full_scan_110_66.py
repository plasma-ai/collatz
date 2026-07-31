#!/usr/bin/env python3
"""Exhaustive (110,66) census: all 1,023,613 odd values of the deep domain.

Regenerate-on-demand (roughly 15-30 minutes of exact arithmetic); the fast
driver ../main.py pins the recorded root memberships and the domain size.
Importing main runs its checks first, then this scan enumerates the whole
domain and asserts the plus census is exactly {1, 180999, 294849} with the
twin census empty.  Outputs are never committed.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import main  # noqa: E402  (runs the pinned checks on import)

plus = [y for y in range(1, main.H110 + 1, 2)
        if main.diagonal_member(y, main.parts110)]
twin = [y for y in range(1, main.H110 + 1, 2)
        if main.diagonal_member((-y) % main.D110, main.parts110)]
assert plus == [1, 180999, 294849], plus
assert twin == [], twin
print(f"(110,66) exhaustive: {(main.H110 + 1) // 2} odd values scanned; "
      f"plus census exactly {plus}; twin empty -- two nonanchor roots, "
      f"law refuted")
print("FULL SCAN PASS")
