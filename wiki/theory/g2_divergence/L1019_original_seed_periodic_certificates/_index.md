---
name: theory/g2_divergence/L1019_original_seed_periodic_certificates
title: Periodic-continuation certificates at the original seed
desc: "Exact affine certificates keep the original seed, lose no dyadic precision on primitive division, and have valuation equal to the first mismatch with a specified periodic continuation."
tags: []
sources: []
id: L1019
statement: |
  For the shortcut 3x+1 map let v,u be binary words of lengths a>=0
  and p>=1, with odd counts O,o and ordinary affine deposits C_v,C_u.
  Put Delta=2^p-3^o, A_0=3^O Delta and B_0=Delta C_v-2^a C_u.
  The two-adic seed of vu^infinity is r=-B_0/A_0. The integer
  g=gcd(A_0,B_0)>0 is odd. With A=A_0/g and B=B_0/g, any tape with
  two-adic seed nu beginning vu^k, for an integer k>=1, has
  2^(a+kp) dividing A nu+B in the two-adic integers.
  If its first parity mismatch with vu^infinity is at time t, then
  v_2(A nu+B)=t. On a positive divergent integer realization n this
  form is nonzero. If 3^o>2^p, its root is negative, so it is nonzero
  at every positive integer without a divergence assumption.
  The raw height obeys |A_0|+|B_0|<=2*3^(a+p).
status: proved
tier: 0
lean: Collatz.L1019.claim
depends_on: []
created: 2026-10-24T23:20:58Z
updated: 2026-11-24T18:27:42Z
---

# Periodic-continuation certificates at the original seed

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L1019_original_seed_periodic_certificates/_proof|_proof]]: Exact affine certificates keep the original seed, lose no dyadic precision on primitive division, and have valuation equal to the first mismatch with a specified periodic continuation.

***

**Standing.** Author-recorded proof by Plasma AI, tier 0. The declaration
named in the `lean:` field, `Collatz.L1019.claim`, exists in the Lean corpus
and passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry,
no native_decide). No `Fidelity.lean` pins and no independent whole-statement
fidelity audit of that declaration are retained, so the card stays
author-recorded (tier 0). The whole L528 target remains open.

These forms explain the large sparse-source witnesses in
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/return_minors|the bordered-minor construction]]. They are one
specified family of certificates, not a characterization of all useful
joint forms. [[theory/g2_divergence/L1018_bounded_repetition_formal_h2/_index|L1018 refutes the proposed H2-only raw repetition supplier]].

## Roadmap

Exact affine certificates keep the original seed, lose no dyadic precision on primitive division, and have valuation equal to the first mismatch with a specified periodic continuation.

**How to verify.** Read the [proof](_proof.md). The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/evidence/_index|shared exact evidence]] checks the declared finite
identities and witnesses; the infinite conclusion rests on the written proof.
