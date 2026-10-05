---
name: research/spine_potential/g1_tower_kill_l527/routes/afs_tape_dichotomy/evidence
desc: |
  The div-by-2 probes behind the gate's state: the edit-profile probe
  (base-3/2 words by the EVG25 convention, append-1 law verified on
  odd controls; global edits, empty common suffixes) and the
  five-state rational halving relation (carry closure {0,1,2},
  transition tables, exact replay on the same corpus) that meets the
  wall branch's reopening condition at probe level.
tags: []
sources: []
created: 2026-07-31T08:45:00Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/g1_tower_kill_l527/routes/afs_tape_dichotomy/evidence

[[research/spine_potential/g1_tower_kill_l527/routes/afs_tape_dichotomy/_index|..]]

***

- [util/div2_edit_profile.py](util/div2_edit_profile.py) —
  self-contained (python3, exact integers): builds `⟨n⟩_{3/2}` by the
  EVG25 convention (a₀ = 2n mod 3, n₁ = (2n−a₀)/3; append-1 law
  checked on 20 odd controls before use), then computes common-prefix,
  common-suffix, and edit-region profiles of `⟨2m⟩` vs `⟨m⟩` over 200
  odd `m` in eight size bands plus the even positions of three real
  shortcut orbits; prints the per-band medians behind the route's
  edit-global verdict.
