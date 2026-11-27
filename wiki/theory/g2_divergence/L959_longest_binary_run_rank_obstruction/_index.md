---
name: theory/g2_divergence/L959_longest_binary_run_rank_obstruction
desc: |
  Exact positive 110 families preserve both longest binary runs and
  any fixed low residue while increasing every sufficiently large
  binary length by one. No coercive readout of these ordered statistics
  can decrease on all depth-two guarded steps.
tags: []
sources: []
id: L959
statement: |
  Let ell(n) be canonical binary length and Z(n),O(n) the lengths of
  its longest zero and one runs, with a missing run assigned zero.
  Fix s>=1. There is no real-valued function
  R(n)=F(ell(n),Z(n),O(n),n mod 2^s) tending to plus infinity with n
  and satisfying R(T(n))<=R(n) on every positive n>=2 with
  v_2(n+1)<=2. There is also no strict well-founded rank of these
  statistics decreasing on every such step. More precisely, put
  S=max(s+3,10) and r=S-2. For every L>=5S+28 there is a positive
  integer n with ell(n)=L, ell(T^3(n))=L+1, both endpoints having
  Z=O=r and residue -5 modulo 2^s, and actual input parities 110
  with depths two, one and zero. The construction consists of finite
  positive integers, not one divergent orbit. The rank-class
  obstruction applies to every larger cap as well. [map: shortcut T]
status: proved
tier: 0
lean: Collatz.L959.claim
depends_on: []
created: 2026-10-21T11:55:37Z
updated: 2026-11-05T19:35:16Z
---

# theory/g2_divergence/L959_longest_binary_run_rank_obstruction

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L959_longest_binary_run_rank_obstruction/_proof|_proof]]: Four explicit multiplication-by-nine blocks set equal longest runs
on both sides. Two length-three and length-four carry loops then
supply every large length, and the complete carry flush adds one bit.

[[theory/g2_divergence/L959_longest_binary_run_rank_obstruction/evidence/_index|evidence/]]: Exact finite controls replay four parameterized carry blocks and
600 positive 110 segments with equal run maxima and low residues.
Changed depth guards and an omitted carry bit are rejected.

***

Longest-run statistics can distinguish words that have the same
fixed-window transition counts. They therefore provide a concrete
ordered alternative outside the hypotheses of
[[theory/g2_divergence/L958_finite_binary_profile_rank_obstruction/_index|L958]].
This [[theory/g2_divergence/L959_longest_binary_run_rank_obstruction/_proof|direct
construction]] tests that alternative on actual positive integers,
without consuming L957's lattice theorem or L958's profile matching.

The scope includes every nonlinear readout of the displayed four
statistics, arbitrary finite maxima of such costs, and arbitrary
dependence on the fixed low residue. It does not include general
ordered word products, other positional statistics, or a restriction
proved only for a hypothetical whole-future positive language.

## Standing

Proved, tier 0: author-recorded by Plasma AI. The
[[theory/g2_divergence/L959_longest_binary_run_rank_obstruction/evidence/_index|exact
controls]] check the blocks, all guards and selected finite families.
The uniform proof is analytic. The declaration named in the `lean:` field,
`Collatz.L959.claim`, exists in the Lean corpus and passes the axiom
audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). No `Fidelity.lean` pins and no independent
whole-statement fidelity audit are retained, so the tier stays as
recorded. No independent review or bounded-depth divergence exclusion
is asserted.

## Roadmap

The stated ordered-statistic obstruction has no remaining proof gap.
The [[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/ordered_word_bounds/_index|ordered
SAT sketch]] must avoid factoring through either the finite-window
profile alone or the displayed run statistics alone, or prove an actual
whole-future restriction. A joint readout of the profile and longest
runs is not excluded by these two separate obstructions.
The general ordered construction at every finite cap remains open.
