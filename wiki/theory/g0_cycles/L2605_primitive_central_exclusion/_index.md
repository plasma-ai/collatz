---
name: theory/g0_cycles/L2605_primitive_central_exclusion
desc: A primitive positive offset-871429 cycle refutes central-profile exclusion based on unit congruence and a minimum above the forcing.
tags: []
sources: []
id: L2605
statement: |
  Proposed assertion: let distinct positive odd integers Y_i form one
  connected cycle 2^e_i*Y_(i+1)=3*Y_i+c, with c>0, min(Y)>c and
  gcd(c,Y_0,...,Y_(K-1))=1. For an integer d>=1 with c=1 modulo 12d,
  let sigma order Y increasingly, put h0_sigma(j)=3+2j,
  a0=(Y_sigma(0)-3)/2, aj=(Y_sigma(j)-Y_sigma(j-1))/2-1,
  (Pv)_sigma(j)=sum_(l<=j)v_l and h_(2s)=h0+2P*rho_s(a), where
  rho_s is coordinatewise least residue modulo s.
  Then h_(4d)=h_(6d)=h_(12d) forces h_(12d)=Y.
status: refuted
tier: 0
depends_on: []
created: 2026-10-27T23:35:00Z
updated: 2026-10-27T23:37:07Z
---

# theory/g0_cycles/L2605_primitive_central_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2605_primitive_central_exclusion/_refutation|_refutation]]: A primitive positive offset-871429 cycle refutes central-profile exclusion based on unit congruence and a minimum above the forcing.

***

The [refutation](_refutation.md) gives the exact argument and its scope.

**Standing.** Complete author-recorded refutation, tier 0. No independent
review, formal verification or weaker-keystone ruling is claimed.

[[research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/mixed_residual_area/cyclic_intervals/evidence/_index|Exact executable evidence]] checks the retained
identities and witnesses; its finite tests do not replace the symbolic argument.

## Roadmap

The proposed all-scale primitive exclusion is false. The dyadic-only
version remains unproved. The stronger total-residue budget in
[[theory/g0_cycles/L2606_joint_rank_residuals/_index|L2606]] survives these
counterexamples and is the central branch of the repaired construction.
