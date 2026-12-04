---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/current_rows/formal_shadows/evidence
desc: "Reproducible exact shadow and root-specific direction comparisons."
tags: []
sources: []
created: 2026-10-27T15:56:59Z
updated: 2026-12-04T04:00:12Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/current_rows/formal_shadows/evidence

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/current_rows/formal_shadows/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/current_rows/formal_shadows/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/normalized_tail/current_rows/formal_shadows/evidence/main.py`.
The full run recomputes nineteen shadow cuts and seventeen finite
direction searches. The latter test primitive combinations with both
coordinates in -3..3 in a reduced two-row basis; they do not certify
a global cone minimum. Every checked lift, source congruence, full
price and actual-root test uses exact Fraction/python-flint arithmetic.
The canonical source and kernel helpers are retained with L3356/L3353.
Expected runtime is seconds to a minute. `--quick` keeps the actual
direction controls and omits all formal-word shadow and direction cuts.
No cached output is read; detailed rational roots are written only to
ignored `output/`. Finite profiles establish no asymptotic irrationality
or height claim.

The bank-free identity, corrected one-deposit shadow and exact backward
source-price scaling are also checked by
[[theory/g1_tower/L3359_formal_h1_source_price/evidence/_index|the retained identity battery]].
Their universal statements use the displayed algebra.

`util/README.md` describes the files in `util/`.
