---
name: theory/g0_cycles/L13142_native_height_repairs
desc: "An eighteen-letter binary obstruction has a height-two repair; a seventeen-letter peak obstruction has a nonpeaked repair."
tags: []
sources: []
id: L13142
statement: |
  For the multiplier-three native source with word
  (1,2,2,1,2,2,1,1,2,2,1,2,2,1,2,2,2,2), counts (18,30),
  forcing 7493, G=91595 and minimum 27095, there are 13823
  proper anchored legal binary profiles and none is admitted
  modulo the full G. A normalized height-two profile nevertheless
  gives a same-forcing integer target of minimum 13291 and
  maximum 138145. For the native source
  e=(1^8,2,2,1^5,3,7), counts (17,27), forcing 14303,
  G=355 and minimum 386593, no normalized legal admitted profile
  with H_0=max H>0 exists. A nonpeaked profile with H_0=2,
  max H=4 instead gives a same-forcing integer target of
  minimum 385057 and maximum 38863411.
status: proved
tier: 0
depends_on: ["L13141"]
created: 2026-10-30T12:02:00Z
updated: 2026-10-30T12:12:20Z
---

# theory/g0_cycles/L13142_native_height_repairs

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13142_native_height_repairs/_proof|_proof]]: An eighteen-letter binary obstruction has a height-two repair; a seventeen-letter peak obstruction has a nonpeaked repair. Complete argument and exact finite domain.

***

**Standing.** Complete author argument with exact finite evidence, tier 0.
No independent examination or proof of L526 is claimed.

The [proof](_proof.md) establishes the stated scope. The
[[research/g0_cycles/source_context_carries/profile_selection/_index|profile-selection sketch]] gives its role in
ordinary minimum descent; the
[[research/g0_cycles/source_context_carries/profile_selection/evidence/_index|portable evidence]] gives the complete
declared input domains and command.

## Roadmap

Both native obstructions and repairs are complete. Ordinary-only
binary selection is not refuted by a native source. The nonpeaked
ordinary and repeated-source existence questions remain open.
