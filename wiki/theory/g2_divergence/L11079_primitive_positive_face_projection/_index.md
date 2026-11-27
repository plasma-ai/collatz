---
name: theory/g2_divergence/L11079_primitive_positive_face_projection
title: "Primitive projection and source-nonzero basis selection"
desc: "An exact author result with its full primitive content and source scope."
tags: []
sources: []
id: L11079
statement: |
  For one positive ordinary sparse path of L11065 and integers
  h>=1, K>=0, D>=1, let
  H_(k,m)=e_(m+1+k)-e_(m+k), 0<=k<K, 1<=m<=h. A bank of first
  differences and any eligible higher differences (m,d), with
  1<=d<=D, m>=1 and m+d<=h+1, is H*P with P=[I|P_high].
  Its integral kernel splits into ker_Z H and ker_Z P; a complete basis
  has mass M_intrinsic+sum_(m,d;d>1)(1+2^(d-1)), the latter sum at most
  h*(D+2^D-3). The map A to B=(1-X)A preserves coefficient gcd.
  A nonzero nonnegative real contact vector using positive actual source
  differences makes the source functional nonzero on the rational span
  of its projected feasible face. Any complete basis of that span's
  saturated integer lattice has a source-nonzero row z. For L=||z||_1,
  its full price is at most L*(xi*(r-1)*r^h/b^K+c/a^K), r=a/b,
  c=M/(a-b). A selected maximum basis norm rate
  log L<=K*(log b-lambda*log r-epsilon), h/K<=lambda+o(1), epsilon>0,
  at unbounded K therefore contradicts the nonzero ordinary integer
  charge. This is a conditional implication, not a supplied rate.
status: proved
tier: 0
depends_on: ["L11065", "L11074"]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T07:09:13Z
---

# Primitive projection and source-nonzero basis selection

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L11079_primitive_positive_face_projection/_proof|_proof]]: The complete author argument and its exact limits.

***

**Standing.** Complete author argument by Plasma AI, tier 0. No independent review or Lean warrant is claimed.

**Dependency roles.** [[theory/g2_divergence/L11065_complete_weighted_source_price/_index|L11065 supplies the full integer consumer and source price]]. [[theory/g2_divergence/L11074_positive_difference_lifts/_index|L11074 supplies complete-basis positive rounding]].

**How to verify.** Read the [complete argument](_proof.md) and run the [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/weighted_content/selected_source_price/evidence/_index|exact finite evidence]]. The evidence checks finite identities and witnesses; the displayed infinite deductions require the written proof.

**Research role.** The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/weighted_content/selected_source_price/_index|selected-source price sketch]] retains the missing ordinary-source inequality, all three literal exclusions and unrestricted-H2 coverage.

## Roadmap

The stated result is closed at author standing. Its consuming infinite supplier remains open.
