---
name: theory/g0_cycles/shifted_gcd/L10119_common_coast_closing_divisor/evidence
title: "Evidence"
desc: "Exact contracting thresholds and cyclic-divisor tests."
tags: []
sources: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T12:14:26Z
---

# Evidence

[[theory/g0_cycles/shifted_gcd/L10119_common_coast_closing_divisor/_index|..]]

[[theory/g0_cycles/shifted_gcd/L10119_common_coast_closing_divisor/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python
wiki/theory/g0_cycles/shifted_gcd/L10119_common_coast_closing_divisor/evidence/main.py`
from the repository root. Runtime is about five seconds. Both modes check
all one- and two-return contracting words and, for each m from 1 through
1000, the exact largest contracting total coast and the failed necessary
size inequality. Floating point seeds a search only; integer comparisons
certify all decisions. `assets/thresholds.json` records those exact inputs
and is checked against recomputation. The proof supplies the cyclic
rotation and divisibility reduction. No unbounded-length result follows.
