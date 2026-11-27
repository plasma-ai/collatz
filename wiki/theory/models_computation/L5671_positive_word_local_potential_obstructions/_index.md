---
name: theory/models_computation/L5671_positive_word_local_potential_obstructions
desc: "Four exact obstructions to local carry potentials with positive whole-word initial constraints."
tags: []
sources: []
id: L5671
statement: |
  Define g(e,k)=(-k*2^(-e)) mod 3, I(e)=(e,2^(e-1)-2), and
  F(a,b)=(e_b,(k_b+2^e_b*g(b))/3-g(a)). The four systems specified
  in the proof have no real solution: (i) length 2 densities on the
  least overlap closure over {1,2}, initial words of length at most 8;
  (ii) length 2 densities on actual rows of positive primitive {1,2,3}
  words of length at most 8 at times 0 through 31; (iii) length 3
  densities on actual rows of positive primitive {1,2} words in the
  same ranges; (iv) length 2 overlap-closure densities over {1,2}
  indexed by remaining scale 0 through 9, with positive primitive
  initial words of length at most 41 and physical height scale at most 9.
  All initial words are primitive, have D>0, are nonterminal, and must have sum of their cyclic
  initial densities at least one. Densities vanish on zero-carry blocks.
  Unclocked transitions require h(F(R))-h(R[1:]) >= f(R[:-1])-f(R[1:]);
  clocked transitions require h_(s-1)(F(R))-h_s(R[1:]) >=
  f_s(R[:-1])-f_s(R[1:]). Initial clocked density uses the word's exact
  height T=min{t:2*3^t>max rho_i/D}. Nonnegative rational combinations
  of respectively 149, 587, 940 and 681 inequalities give 0>=1.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T08:30:00Z
updated: 2026-10-27T08:49:43Z
---

# theory/models_computation/L5671_positive_word_local_potential_obstructions

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5671_positive_word_local_potential_obstructions/_proof|_proof]]: Four exact obstructions to local carry potentials with positive whole-word initial constraints.

[[theory/models_computation/L5671_positive_word_local_potential_obstructions/evidence/_index|evidence/]]: Exact reproducible checks for L5671.

***

The [proof](_proof.md) establishes the stated result. The
[exact checks](evidence/_index.md) have the finite scope described there.

**Standing.** Author-recorded proof and exact author checks, tier 0. No
independent examination or Lean proof is claimed. The checks do not prove
noncollision for arbitrary positive-conductor words.

## Roadmap

The stated result is established at author standing. Its role and remaining
limitations are explained in the
[[research/models_computation/constructive_cycle_residuals/whole_word_reachability|whole-word cycle-exclusion sketch, whose noncollision link remains open]].
