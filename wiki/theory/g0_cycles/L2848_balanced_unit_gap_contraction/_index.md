---
name: theory/g0_cycles/L2848_balanced_unit_gap_contraction
desc: "Strict gap contraction fails on filtered sum-closed ordinary unit paths even when the complete half cell is empty."
tags: []
sources: []
id: L2848
statement: |
  Let e,f be positive t-letter words of the same total a with
  3^t<2^a<4^t, describing positive ordinary 3x+1 paths
  x -> X and y -> Y with x<y and x+y=X+Y. Assume all 2t initial
  path values are distinct and greater than one, neither x nor y
  is divisible by three, ef is primitive, and the absolute cyclic
  half-height |sum of t successive letters of ef - a| is nonconstant.

  If there is no positive ordinary cycle word of length t and total a,
  then |X-Y|<|x-y|.
status: refuted
tier: 0
depends_on: []
created: 2026-10-27T18:17:12Z
updated: 2026-10-27T18:17:12Z
---

# theory/g0_cycles/L2848_balanced_unit_gap_contraction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2848_balanced_unit_gap_contraction/_refutation|_refutation]]: Strict gap contraction fails on filtered sum-closed ordinary unit paths even when the complete half cell is empty.

***

Strict gap contraction fails on filtered sum-closed ordinary unit paths even when the complete half cell is empty.

**Standing.** Complete author-recorded refutation, tier 0.
No independent review or formal verification is claimed. The
[argument](_refutation.md) supplies the exact statement's warrant.
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/inverse_digits/_index|The inverse-digit sketch]] explains the role and
retains the open ordinary-source-to-target implication. Its
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/inverse_digits/evidence/_index|exact executable evidence]] reconstructs the
witnesses, complete control cells and explicitly bounded tests.

## Roadmap

The local contraction statement is refuted. A replacement must use the actual cyclic seam or a stronger source-dependent input; these open paths do not refute the restricted supplier.
