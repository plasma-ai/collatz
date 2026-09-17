---
name: research/spine_potential/g1_tower_kill_l527/leads/corridor_family_dimension/evidence/verify
desc: |
  Independent verification legs adopted from the corridor-packages
  verifier (its third to fifth subjects, pin 009a3af4): disjoint exact
  rebuilds of LEMMA A's control family with THEOREM B's free-bit arithmetic and the
  COROLLARY C isometry, the density law's sharpness and covering bound
  with THEOREM D's admissibility sweep, and the desert word w_D from
  the prose rule alone. Named red inputs --phi1=110,
  --criterion-shift=1, --gap-plus=7.
tags: []
sources: []
created: 2026-08-05T00:00:00Z
updated: 2026-09-17T13:24:44Z
---

# research/spine_potential/g1_tower_kill_l527/leads/corridor_family_dimension/evidence/verify

[[research/spine_potential/g1_tower_kill_l527/leads/corridor_family_dimension/evidence/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/leads/corridor_family_dimension/evidence/verify/verify_density_law.py|verify_density_law.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/leads/corridor_family_dimension/evidence/verify/verify_desert_word.py|verify_desert_word.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/leads/corridor_family_dimension/evidence/verify/verify_dimension_floor.py|verify_dimension_floor.py]]: ...

***

## The adopted keeper legs

Three legs from the corridor-packages verifier (the independent
fresh-context verifier, judged at pin
`009a3af42b189bd38eb6cf0a99a102c5c69b9313`), adopted whole and preserved
runnable; the checks are never edited (a check that needs changing gets
a new leg). Each is stdlib-only, imports no author evidence module, and
decides every structural verdict in exact integers or
`fractions.Fraction`. Run each directly; exit 0 = green.

- `verify_dimension_floor.py` — LEMMA A's control family, THEOREM B's free-bit
  arithmetic, and COROLLARY C's residue isometry rebuilt: greedy cell
  counts by monotone binary search, pd by a full suffix scan inspecting
  every future position, the prefix-count claim by exhaustive
  single-slot flips, the isometry by exact first-difference valuations
  and levelwise round trips on own-seed words (seed `33527106`). Named
  red input `--phi1=110` (a non-isolated-ones cell, breaking LEMMA A's
  hypothesis) must exit nonzero at `cell-zone-run`.
- `verify_density_law.py` — the `DIV*` density law's sharpness decided by
  exact integer power comparisons at every position (no float density,
  no burn-in), the covering bound re-proved as a two-step exact
  `Fraction` chain on an own grid, THEOREM D's admissibility reduced to
  the exact integer comparison `3^(3c+2l) < 2^(5l)` and cross-checked
  at 50 digits, the least-admissible-depth column re-derived. Named red
  input `--criterion-shift=1`.
- `verify_desert_word.py` — the desert word `w_D` rebuilt from the pinned
  prose rule alone, runs-encoded through block 12 with exact
  big-integer/`Fraction` arithmetic, corroborated by a literal
  64,570,081-letter prefix through the block-5 anchor whose pd scan is
  a streaming reverse pass carrying the tail supremum exactly; peaks,
  troughs, re-anchor ratios, THEOREM E witnesses for all 9,747 desert
  zeros of blocks 1–3, and the 3/2-tightening exhibit are all exact.
  Named red input `--gap-plus=7`.
