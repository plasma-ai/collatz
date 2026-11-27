---
name: theory/g1_tower/L3467_pd_anchor_height_growth/evidence
desc: Exact valuation-tail counts and bounded and critical formal multiplier schedules.
tags: []
sources: []
created: 2026-10-27T20:00:00Z
updated: 2026-10-27T20:12:53Z
---

# theory/g1_tower/L3467_pd_anchor_height_growth/evidence

[[theory/g1_tower/L3467_pd_anchor_height_growth/_index|..]]

[[theory/g1_tower/L3467_pd_anchor_height_growth/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/g1_tower/L3467_pd_anchor_height_growth/evidence/main.py`
from the repository root. The full check takes less than a second and
uses integer and rational arithmetic, the standard library and the
shared `Checker`. It verifies 55 exact valuation-tail identities and
300 blocks of each of the two schedules defined in the
[[research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/source_branch_bounds|source-branch argument]].
Integer bit lengths define the logarithmic floors, with no floating
rounding. All obligations remain active under `python -O`.
Regenerated rational products go to ignored `output/`.

The asymptotic height conclusion rests on the proof, not the finite
count range. Neither formal schedule is asserted to have an infinite
positive integer realization.
