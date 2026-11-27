---
name: theory/g0_cycles/L10598_four_phase_minimum_return
desc: "A source-selected minimum of six rotations gives a four-original-phase root, cancels 186793, and closes a lower five-cycle with conductor13."
id: L10598
statement: |
  Let x be the positive rational 3x+1 cycle of word
  (1,1,1,1,1,1,1,1,1,1,1,1,2,3,7), with conductor2428309=13*186793.
  Using the balanced rotation heights of L10595, take the minimum over
  J={0,2,5,7,10,12} and normalize its least height to zero. This gives
  h=(0,1,1,2,3,3,4,4,5,6,6,7,7,7,6), C_h=90594605=485*186793,
  and the primitive target word (2,1,2,2,1) with phases
  (485,367,557,421,319)/13. Its root is
  x_12+(-708*x_11+324*x_13+768*x_14)/13. Every literal target edge
  and the seam hold, its primitive rank is (5,557/13), below the
  original (15,2188171493/2428309), and its conductor is13. This
  is a rational construction in a known cycle class, not ordinary admission.
status: proved
tier: 0
depends_on: ["L10595"]
created: 2026-10-28T21:01:12Z
updated: 2026-10-28T21:01:12Z
---

# theory/g0_cycles/L10598_four_phase_minimum_return

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L10598_four_phase_minimum_return/_proof|_proof]]: A source-selected minimum of six rotations gives a four-original-phase root, cancels 186793, and closes a lower five-cycle with conductor13.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) has
not received independent whole-statement review. Its scope is the statement
above; no ordinary unit-source supplier or solution of L526 is asserted.

**Dependency role.**
[[theory/g0_cycles/L10595_rotation_minimum_return/_index|L10595]] supplies
the literal minimum return and its strict maximum bound. The displayed
source identity is an additional higher-support certificate; it is not
used in place of the target equations.

The [[research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/_index|height-selection sketch]] explains the role
of this result in the proposed ordinary-source descent and states the missing
input. Its [[research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/evidence/_index|evidence contract]] gives
the exact finite inputs and replay limits. From the repository root run
`uv run --no-sync python -O wiki/research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/evidence/main.py`. The checker uses exact arithmetic and remains active under
Python optimization; a finite check does not certify an infinite theorem.

## Roadmap

The stated result has no open clause. The positive ordinary unit-source
existence step remains open in the linked sketch.
