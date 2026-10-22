---
name: theory/g0_cycles/L896_minimum_residue_stopping_equivalence
desc: |
  Coefficient stopping-time agreement is equivalent to a strict
  least-parity-residue gap above every positive rational cycle minimum
  greater than one. The equivalence does not prove either assertion.
tags: []
sources: []
id: L896
statement: |
  For T(n)=n/2 for even n and (3n+1)/2 for odd n, let t(n) be
  the first positive j with T^j(n)<n, and let tau(n) be the first
  positive j with 3^(k_j)<2^j, where
  k_j=#{i:0<=i<j and T^i(n) is odd}; use infinity when there is no such j.
  The following statements are equivalent. (CST) t(n)=tau(n)
  for every integer n>=2. (G) For every binary word w of length
  A and weight K>=1 with D=2^A-3^K>0, whose rational fixed
  point x=S(w)/D is the minimum of its rotation orbit and exceeds
  one, its least nonnegative parity residue r(w) modulo 2^A
  satisfies r(w)>x. Here S(w)=sum_{i:b_i=1}2^i3^(sum_{j>i}b_j),
  and r(w) is the representative in [0,2^A) having first A
  parities w. Either assertion implies that the only positive
  integer T-cycle is {1,2}; neither assertion is established here.
status: proved
tier: 0
depends_on: []
created: 2026-10-21T05:27:47Z
updated: 2026-10-21T05:27:47Z
---

# theory/g0_cycles/L896_minimum_residue_stopping_equivalence

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L896_minimum_residue_stopping_equivalence/_proof|_proof]]: A first coefficient crossing supplies a rational cycle minimum;
conversely a small least parity residue at such a minimum supplies
a first-crossing stopping-time counterexample.

***

**Standing.** Plasma AI's author-recorded proof of the equivalence
and the conditional implication, tier 0. The assertions `(CST)` and
`(G)` remain unproved here. In particular, this is not a proof of
coefficient stopping-time agreement or of L526.

The [_proof.md](_proof.md) gives both implication directions using
only the affine iterate formula. Definitions 1.1–1.2 and hypothesis
`(CST)` in
[[../library/rozier_terracol_2026_paradoxical_behavior/_index|Rozier–Terracol,
arXiv:2502.00948v5]] identify the source terminology; those definitions
were compared with the primary page images. No source proof or finite
verification range is used as a premise. The existing
[[theory/models_computation/L22_sigma_chi_agreement/_index|L22]]
has only its stated bounded coefficient-time scope.

The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/minimum_pinning/_index|minimum-pinning
analysis]] uses the equivalence to distinguish a known open supplier
from a new minimum argument. Its
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/conditional_flattening/minimum_pinning/evidence/_index|finite
checks]] test the affine and parity conventions and retain a
paradoxical segment that is not a first coefficient crossing.

## Roadmap

The equivalence is complete at author standing. An argument proving
either equivalent assertion, or a different integer obstruction
sufficient for L526, remains open.
