---
name: theory/g2_divergence/L966_output_degree_separation
title: Finite separation between minimum-degree and larger integral outputs
desc: |
  L966: a complete saturated normal-degree output plane misses its
  actual-degree allowance, while a larger slice of the same literal
  source has a short full span. A second prefix admits directly paid
  normal-degree outputs. These are finite controls, not forced-line cases.
tags: []
sources: []
id: L966
statement: |
  Use the two literal binary prefixes in the simultaneous-output
  evidence assets lower_degree_prefix.json and degree_freedom_prefix.json,
  respectively with (r,s,N)=(129,194,388) and (171,257,514).
  Put d=2r, n=d+1, S_j=sum_{i<j}eta_i, b_j=(2/3)^{S_j},
  F=sum b_j X^j mod X^N, a=d+ceil(r/2),
  m=min_{0<=k<=d}(S_{a-k}-S_{d-k}),
  L_k=2^{S_a-S_{a-k}}3^{S_{a-k}-m}, x=512/729, C=729X-512.
  Let Lambda_D consist of pairs (Q,P) of degree at most D with
  QF-P=0 mod X^N and all [X^k]Q/L_k integral, zero-padded
  in the original degree-d lift. Norm means max_k|[X^k]Q/L_k|.
  Both s are normal. For r=129 the minimum nonzero norm in
  Lambda_s lies strictly between 2^1463 and 2^1466, and two
  independent outputs of norms below 2^1466 have independent
  evaluations at x. Their K=1,c=0 actual-degree allowance
  n^16 3^{4r}729^{d-s} lies in [2^1554,2^1555).
  For r=171 every nonzero member of Lambda_s has norm greater
  than 2^2183; two independent members have norms below 2^2187.
  Its same allowance lies in [2^2027,2^2028), so no nonzero
  output in this entire minimum-degree plane fits that allowance.
  On the first prefix, 66 retained members of Lambda_226 of norms
  below 2^41 span its full rational slice; on the second prefix,
  84 retained members of Lambda_298 of norms below 2^50 span its
  full rational slice. Each family has evaluated rank two, and every
  member fits its own actual-degree allowance. For both prefixes the
  span of the entire degree-D0 Hmid short family is the full slice,
  where D0=s+floor((d-s)/2) and Hmid=n^7 3^{ceil(7r/4)}.
  In particular its determinant multiplicity at C is zero. Each
  prefix has a positive literal 222/322 cylinder with actual
  individual depths and one even shortcut after each depth.
status: proved
tier: 0
lean: Collatz.L966.claim
depends_on: []
created: 2026-10-21T17:15:01Z
updated: 2026-11-05T19:35:16Z
---

# Finite separation between minimum-degree and larger integral outputs

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L966_output_degree_separation/_proof|_proof]]: Exact order-module reduction and a primitive integral splitting
certify both full normal-degree lattices. Gauss inequalities give
whole-lattice lower bounds; retained larger slices give the replacement.

***

**Standing.** Author-recorded finite result by Plasma AI, tier 0.
The [_proof.md](_proof.md) supplies the reduction from the exact
calculations to the whole normal-degree lattices, including every
prime. The retained checker replays the inputs and all clauses.
The declaration named in the `lean:` field, `Collatz.L966.claim`,
exists in the Lean corpus and passes the axiom audit (propext,
Classical.choice, Quot.sound; no sorry, no native_decide). No
`Fidelity.lean` pins and no independent whole-statement fidelity
audit of that declaration are retained, and no independent
examination is claimed, so the card stays author-recorded (tier 0).

**Scope.** The negative covers every integral centered pair in
the indicated degree-s slice, not merely a chosen normal basis.
It concerns the finite bound K=1,c=0. It gives no lower bound
on the larger J_e, no failure of an eventual fixed K n^c bound,
and no counterexample satisfying the hypothetical fixed-source
forcing condition. Both actual short families have evaluated
rank two and e_mid=0. A changing finite cylinder anchor supplies
none of the infinite positive-realizer assumptions.

**Dependency roles.** The finite proof reconstructs the order
module, original coordinates, numerator integrality, evaluation
and positive cylinders directly from the literal assets. No
external theorem or provisional source-level exclusion is used.

**How to verify.** Read the proof and run the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/simultaneous_output_selection/evidence/_index|simultaneous-output
evidence]]. The claim's exact two input assets and checker are
closed within that folder.

## Roadmap

The [[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/simultaneous_output_selection/_index|output
route]] retains degree freedom and prices actual integral outputs.
This finite separation refutes the all-prefix K=1,c=0 version
of minimum-degree compression. The uniform escaping-class
estimate in the forced-line setting remains open.
