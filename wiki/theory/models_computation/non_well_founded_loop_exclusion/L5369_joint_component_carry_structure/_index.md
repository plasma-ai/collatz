---
name: theory/models_computation/non_well_founded_loop_exclusion/L5369_joint_component_carry_structure
desc: "Weak nonnegative mixed-base carries are exact on joint components, whose binary aggregate is completely reducible."
tags: []
sources: []
id: L5369
statement: |
  Let F,T,A,B,C be finite square nonnegative real matrices satisfying
  AF>=FA, BF>=TA, CF>=FB, AT>=TB, BT>=FC and CT>=TC entrywise.
  Put S=F+T, V=A+B+C and W=S+V. Order the strongly connected
  components of the row graph of W topologically. All five letters
  are block upper triangular in that order. On each diagonal block,
  all six carries are exact, and the restriction of S is permutation
  similar to a block diagonal matrix of irreducible blocks and zero
  singletons. Thus an S-edge between distinct S-components cannot
  lie inside one W-component. No boundary or output hypothesis is needed.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T07:08:42Z
---

# theory/models_computation/non_well_founded_loop_exclusion/L5369_joint_component_carry_structure

[[theory/models_computation/non_well_founded_loop_exclusion/_index|..]]

[[theory/models_computation/non_well_founded_loop_exclusion/L5369_joint_component_carry_structure/_proof|_proof]]: Perron pairing on the joint graph makes the diagonal carries exact and removes internal binary coupling.

***

The [proof](_proof.md) applies Perron pairing to the union of all five
letters. This supplies a common block structure for the
[[research/models_computation/non_well_founded_loop_exclusion/reducible_couplings|remaining coupled certificate problem]].
It leaves carry slack between distinct joint components unrestricted.

The full binary letters can have positive row sums while a diagonal
block has zero rows. Consequently this theorem does not grant the
internal positivity required by a blockwise entropy or reset argument.
Equal binary spectral rates do not prohibit off-diagonal slack; an
explicit weak certificate in the proof demonstrates that boundary case.

## Standing and verification

Author-recorded, tier 0. The proof is elementary finite-dimensional
Perron theory and stationary-flow balance. It has no computational
premise and no independent review or Lean verification.

## Roadmap

No gap remains in the stated structural theorem. Controlling the
off-diagonal couplings and their dynamic strictness remains open.
