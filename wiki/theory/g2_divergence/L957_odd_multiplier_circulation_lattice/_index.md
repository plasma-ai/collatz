---
name: theory/g2_divergence/L957_odd_multiplier_circulation_lattice
desc: |
  The input and output circulation lattice of an odd binary multiplier
  has finite index in all equal-length circulation pairs. Its input
  projection is onto, and a common positive circulation preserves both
  profiles. The proof is uniform in the finite binary memory.
tags: []
sources: []
id: L957
statement: |
  Let a>=3 be odd, K>=1 and M=2^K. Let G_M have vertices 0,...,M-1
  and edges I=0,...,2M-1, from I mod M to floor(I/2). Let H_(a,M)
  have vertices 0,...,aM-1 and edges R=0,...,2aM-1, from R mod aM
  to floor(R/2). The input edge projection is floor(R/a), the output
  edge projection is R mod 2M, and the corresponding vertex
  projections are floor(r/a) and r mod M. Write C_G and C_H for
  their integral circulation lattices and ell for total edge count.
  The joint image L of C_H in C_G x C_G has finite index in
  D={(u,v):ell(u)=ell(v)}. Its input projection is all of C_G.
  Both graphs are strongly connected. The all-one H edge vector is
  a positive circulation and each of its two projected edge vectors
  is the constant vector a. These assertions concern signed integer
  circulations; positive path realization additionally requires the
  stated boundary balance and connectivity. [map: binary multiplication]
status: proved
tier: 0
lean: Collatz.L957.claim
depends_on: []
created: 2026-10-21T11:55:37Z
updated: 2026-11-05T19:35:16Z
---

# theory/g2_divergence/L957_odd_multiplier_circulation_lattice

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L957_odd_multiplier_circulation_lattice/_proof|_proof]]: An elementary jump calculation gives the complete real annihilator
of paired carry circulations. Rational rank gives finite lattice
index; periodic binary words give integral input surjectivity.

[[theory/g2_divergence/L957_odd_multiplier_circulation_lattice/evidence/_index|evidence/]]: Exact finite graph, carry, incidence and annihilator-rank controls for
odd multipliers. The all-memory finite-index and surjectivity proofs
are analytic, not extrapolated from this grid.

***

The graph describes the finite binary carry machine for multiplication
by the odd integer `a`. The result supplies a lattice calculation for
the [[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/_index|SAT
word-bound sketch]]. It is not an assertion that arbitrary circulations
are positive integer words. The boundary and realization argument in
[[theory/g2_divergence/L958_finite_binary_profile_rank_obstruction/_index|L958
uses the common positive circulation to construct actual finite words]].

The [[theory/g2_divergence/L957_odd_multiplier_circulation_lattice/_proof|proof]]
is elementary and uniform in `a,K`. Its central step identifies every
linear relation between input and output cycle profiles by examining
jumps of finite step functions. No outside cohomology theorem or solver
infeasibility certificate is a premise.

## Standing

Proved, tier 0: author-recorded by Plasma AI. The declaration named in
the `lean:` field, `Collatz.L957.claim`, exists in the Lean corpus and
passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry,
no native_decide). No `Fidelity.lean` pins are retained and no
independent whole-statement fidelity audit is retained, so the tier
stays as recorded (tier 0). Signed lattice freedom alone does not supply
a Collatz orbit, a termination rank, or a divergence exclusion.

## Roadmap

The stated lattice result has no remaining proof gap. Its application
to finite-window ranks is L958; order-sensitive word maps remain a
separate construction problem in the SAT sketch.
