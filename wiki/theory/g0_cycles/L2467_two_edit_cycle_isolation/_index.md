---
name: theory/g0_cycles/L2467_two_edit_cycle_isolation
desc: "Positive ordinary 3x+1 cycles are isolated from unequal-length traversals at at most two exponent-row edits."
tags: []
sources: []
id: L2467
statement: |
  Two positive ordinary 3x+1 periodic orbits with different point
  sets have no cyclic exponent traversals related by at most two
  site edits, where a site edit substitutes, inserts, or deletes one
  odd-row exponent. In particular, an unequal-length traversal
  obtained from a nontrivial ordinary source by at most two site
  edits cannot be ordinary, even if it is allowed to represent the
  same point set. Repeated presentations are allowed. Equal-length
  delete-and-insert rotations and repeated trivial presentations
  are not excluded. The proof uses the all-height sector bound
  L2921 and a complete exact small remainder.
status: proved
tier: 0
depends_on: [L2921]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T06:36:52Z
---

# theory/g0_cycles/L2467_two_edit_cycle_isolation

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2467_two_edit_cycle_isolation/_proof|_proof]]: Integer common-window spacing, an all-phase ceiling, and exact finite and infinite two-edit comparisons.

[[theory/g0_cycles/L2467_two_edit_cycle_isolation/evidence/_index|evidence/]]: Rational logarithm intervals, continued-fraction coverage, exact finite height comparisons, small ordinary descents, and supplemental rational profile controls.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md)
combines integer common-window spacing with a cycle ceiling and exact
finite certificates. The [evidence](evidence/_index.md) regenerates
the finite certificates. This is a restriction on possible ordinary
surgery targets, not a proof of L526.

**Dependency roles.**
[[theory/g0_cycles/L2921_uniform_sector_cycle_minimum/_index|L2921's
all-height one-sided sector estimate]] supplies the large-period
logarithm lower bound. Its author standing is inherited. No external
unreviewed result is silently substituted for that input.

The [[research/g0_cycles/integral_return_folding/layered_selection|source-height
and selection sketch]] explains why growing edit support remains live.

## Roadmap

The stated two-edit restriction has no remaining obligation at author
standing. It supplies no exclusion of arbitrary coordinated surgery.
