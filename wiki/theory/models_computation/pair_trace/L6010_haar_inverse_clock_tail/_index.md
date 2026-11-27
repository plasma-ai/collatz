---
name: theory/models_computation/pair_trace/L6010_haar_inverse_clock_tail
desc: "The formal ternary inverse clock is almost surely attained and has Haar upper tail t to the minus two, without independence between its branches."
tags: []
sources: []
id: L6010
statement: |
  For the shortcut 3x+1 affine maps, let C_v be the carry of a binary
  word v of length M and odd count P. For xi in the 3-adic integers,
  let K(xi) be the supremum of 3^P/2^M over words satisfying
  3^P | 2^M xi-C_v, including the empty word. For normalized Haar
  measure mu, K is finite and attained at a finite word almost surely,
  mu{K>=t}<=t^(-2) for t>=1, and E[K^p]<=2/(2-p) for 0<p<2.
  No assertion of a matching lower tail or of a bound for every
  positive integer follows from this statement.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T14:00:00Z
updated: 2026-10-26T14:13:10Z
---

# theory/models_computation/pair_trace/L6010_haar_inverse_clock_tail

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L6010_haar_inverse_clock_tail/_proof|_proof]]: A summable word moment gives almost-sure attainment, and a tilted prefix-free stopping line gives the sharp upper-tail exponent two.

[[theory/models_computation/pair_trace/L6010_haar_inverse_clock_tail/evidence/_index|evidence/]]: Exact first-crossing cylinder unions and model-control arithmetic, with no independence assumption on arithmetic branches.

***

The [proof](_proof.md) uses the measure of each complete ternary cylinder
and a prefix-free binary stopping line. It makes no independence
assumption about arithmetic inverse branches. The measure is Haar
measure on the ternary integers, not counting measure on a bounded pool
of positive integer sources.

## Verification

Author-recorded proof, tier 0; no independent review or formal verification.
The [evidence](evidence/_index.md) checks exact finite cylinder unions,
their overlaps, and the controls used in the model comparison. These
finite checks do not establish the infinite theorem in place of the proof.

## Roadmap

The stated upper bound is proved at author standing. The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/inverse_clock_models|model comparison]]
separates this theorem from the independent branching model and explains
why conditioning on one bounded positive source leaves the JOIN supplier open.
