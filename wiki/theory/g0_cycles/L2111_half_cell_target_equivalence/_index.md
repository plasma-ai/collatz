---
name: theory/g0_cycles/L2111_half_cell_target_equivalence
desc: "For a primitive nontrivial even-even integer source, the restricted selector is exactly half-cell occupancy; period decrease and changed values follow automatically."
tags: []
sources: []
id: L2111
statement: |
  Let C be a nontrivial positive odd 3x+1 cycle with least period 2t and
  exponent total 2a. A positive integer odd cycle represented by a word
  of length t and total a automatically has primitive period less than
  2t, contains neither 1 nor any value of C, and satisfies literal +1
  forcing with exact valuations. Thus the restricted target assertion
  is equivalent to occupancy of the (t,a) cell. Equivalently, writing
  g=gcd(2t,2a), it is equivalent to an occupied same-slope cell
  (2tj/g,2aj/g) for some positive divisor j of g/2. Given such existence,
  finite enumeration supplies a target word. This equivalence applies
  in particular when the source has nonconstant absolute half heights.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T12:54:00Z
updated: 2026-10-26T13:03:47Z
---

# theory/g0_cycles/L2111_half_cell_target_equivalence

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2111_half_cell_target_equivalence/_proof|_proof]]: Determinism gives disjoint values and strict primitive-period decrease; word repetition gives the divisor-level equivalence.

***

The [proof](_proof.md) is elementary. It identifies the remaining conclusion
of the [[research/g0_cycles/coupled_height_excursions/_index|coupled selector]];
it does not prove that the half cell is occupied.

**Standing.** Author-recorded, tier 0. The argument uses only deterministic
odd dynamics, a cycle product, and finite word reconstruction. There is no
independent verification or assertion of strict weakness relative to whole
cycle exclusion. The unrestricted shorter same-slope assertion permits
levels that do not divide g/2; no converse from that assertion is proved.

## Roadmap

The unknown implication remains: a primitive nontrivial positive integer
source with even totals and nonconstant absolute half heights forces an
occupied half cell. Choosing an affine correction is one proposed method
for proving it. A common-conductor division is an obligation of that method,
not an additional condition on every possible target.
