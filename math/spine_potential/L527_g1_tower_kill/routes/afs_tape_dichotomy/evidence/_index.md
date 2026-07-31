---
name: spine_potential/L527_g1_tower_kill/routes/afs_tape_dichotomy/evidence
desc: |
  The div-by-2 edit-profile probe behind the gate's dichotomy verdict:
  base-3/2 words computed by the EVG25 convention (append-1 law
  verified on odd controls), edit profiles of the halving action across
  size bands and orbit positions -- global edits, empty common
  suffixes.
tags: []
sources: []
created: 2026-07-31T08:45:00Z
updated: 2026-07-31T08:45:00Z
---

# spine_potential/L527_g1_tower_kill/routes/afs_tape_dichotomy/evidence

[[spine_potential/L527_g1_tower_kill/routes/afs_tape_dichotomy/_index|..]]

***

- [util/div2_edit_profile.py](util/div2_edit_profile.py) —
  self-contained (python3, exact integers): builds `⟨n⟩_{3/2}` by the
  EVG25 convention (a₀ = 2n mod 3, n₁ = (2n−a₀)/3; append-1 law
  checked on 20 odd controls before use), then computes common-prefix,
  common-suffix, and edit-region profiles of `⟨2m⟩` vs `⟨m⟩` over 200
  odd `m` in eight size bands plus the even positions of three real
  shortcut orbits; prints the per-band medians behind the route's
  edit-global verdict.
