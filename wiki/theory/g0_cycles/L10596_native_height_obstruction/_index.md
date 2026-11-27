---
name: theory/g0_cycles/L10596_native_height_obstruction
desc: "The ordinary 3x+5 cycle through 347 defeats radius-one and all minimum/positive-cover repairs, while a radius-two signed construction succeeds."
id: L10596
statement: |
  For the ordinary 3x+5 source with primitive word
  (1,1,1,1,3,1,1,1,1,2,2,4,1,2,1,2,2), counts (17,27), root347
  and maximum3397, the unique smaller-maximum ordinary cycle at the
  same presented counts is the primitive cycle through187, maximum2773.
  No rotation of its height profile lies in the class of all shifted
  rotation minima of L10595. Its minimum cumulative height oscillation
  relative to the source's actual-value band word
  (2,1,2,2,1,2,1,2,1,2,2,1,2,1,2,2,1) is three, excluding any
  radius-one correction even after a common height shift. For each
  target rotation, a phase of every nonnegative source-rotation forcing
  majorant (Ac>=q, c>=0, in L10597's notation) has normalized value
  at least5098, exceeding3397.
  Nevertheless the radius-two profile
  (2,2,2,3,3,1,2,2,3,5,5,4,1,1,4,4,3) satisfies full-D admission,
  closes to that lower cycle, and has a signed dyadic source majorant
  whose normalized values are all at most12429/4<3397. These are
  claims about this native forcing-five source, not unit-source coverage.
status: proved
tier: 0
depends_on: ["L10595", "L10597"]
created: 2026-10-28T21:01:12Z
updated: 2026-10-28T21:01:12Z
---

# theory/g0_cycles/L10596_native_height_obstruction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L10596_native_height_obstruction/_proof|_proof]]: The ordinary 3x+5 cycle through 347 defeats radius-one and all minimum/positive-cover repairs, while a radius-two signed construction succeeds.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) has
not received independent whole-statement review. Its scope is the statement
above; no ordinary unit-source supplier or solution of L526 is asserted.

**Dependency roles.**
[[theory/g0_cycles/L10595_rotation_minimum_return/_index|L10595]] supplies
the complete minimum-class membership test.
[[theory/g0_cycles/L10597_signed_source_majorant/_index|L10597]] supplies
the signed majorant rank consumer used in the explicit repair.

The [[research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/_index|height-selection sketch]] explains the role
of this result in the proposed ordinary-source descent and states the missing
input. Its [[research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/evidence/_index|evidence contract]] gives
the exact finite inputs and replay limits. From the repository root run
`uv run --no-sync python -O wiki/research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/evidence/main.py`. The checker uses exact arithmetic and remains active under
Python optimization; a finite check does not certify an infinite theorem.

## Roadmap

The stated result has no open clause. The positive ordinary unit-source
existence step remains open in the linked sketch.
