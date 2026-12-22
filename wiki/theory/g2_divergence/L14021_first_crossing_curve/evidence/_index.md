---
name: theory/g2_divergence/L14021_first_crossing_curve/evidence
desc: |
  Check the signed grid changes, the input cutoff and the
  strict predecessor loss by exact arithmetic.
tags: []
sources: []
created: 2026-12-16T18:17:26Z
updated: 2026-12-16T18:22:20Z
---

# theory/g2_divergence/L14021_first_crossing_curve/evidence

[[theory/g2_divergence/L14021_first_crossing_curve/_index|..]]

[[theory/g2_divergence/L14021_first_crossing_curve/evidence/main.py|main.py]]: ...

***

Run from the repository root.

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L14021_first_crossing_curve/evidence/main.py
uv run --no-sync python wiki/theory/g2_divergence/L14021_first_crossing_curve/evidence/main.py --quick
~~~

The full run checks all cell differences at dates 5 through
12, including the empty grid and ties at both endpoints.
It compares forward iteration with the reciprocal lattice
sum in [[theory/g2_divergence/L14021_first_crossing_curve/_proof|the proof, (8)]]
at five scales through date 8. It checks both predecessor
choices and the strict loss inequality for targets through
64 prime to three, with up to six steps before the predecessor.
The quick run samples three grid dates and shortens the other
ranges. Both runs take a few seconds or less and cover finite
identities only.
