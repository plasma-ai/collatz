---
name: theory/g2_divergence/L4914_ecce_exit_paid_primitive_image
title: A complete paid primitive image across an ECCE exit
desc: |
  A complete paid primitive image across an ECCE exit.
tags: []
sources: []
id: L4914
statement: |
  Let K>=3 and w>=2 be even, with y=(2^(K+4)(w-1)-2)/9 a positive
  integer. Its actual shifted shortcut word is ECCE C^K. Put k=K+4,
  P_j(y)=2^j y_j and F_i=sum_(j=0..k)c_j P_(j+i), B=sum|c_j|.
  For every odd integer u and integer v, the constraints
  F_0=9(1,-y), F_1=(9u,2u+2^k v) have an integer preimage, and their
  minimum original price satisfies (w+|u|+|v|)/13<=B_min<=112w+17|u|+40|v|.
  For any actual original positive source z with prefix (a_T,E_T) to y,
  put m=9a_T,C=9E_T+2^(T+1),D=2^(T+k). The full pullback is
  (mu,Cu+Dv), evaluating to D((w-1)u+v). Writing g0=gcd(u,v),
  u0=u/g0,v0=v/g0, its entire content is g0*gcd(m,Cu0+Dv0).
  Every primitive pair (A,B'), A odd and D dividing Az+B', occurs after
  the odd scalar t=m/gcd(m,A), with an explicit paid preimage.
  The scalar t gives the all-scalar minimum price up to the same absolute
  comparison constants, but need not minimize its exact integer value.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T01:25:00Z
---

# A complete paid primitive image across an ECCE exit

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4914_ecce_exit_paid_primitive_image/_proof|_proof]]: Complete author argument with explicit scope, original prices and finite controls.

***

**Standing.** Author-recorded proof, tier 0. No independent examination
or Lean verification is asserted. The finite evidence does not certify
the universal argument or solve L528.

**How to verify.** Read [[theory/g2_divergence/L4914_ecce_exit_paid_primitive_image/_proof|the complete argument]]
and run [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/unweighted_exit_images/evidence/_index|the declared exact evidence]].
The evidence page states its finite domains, input witnesses, command
and limitations.

**Role.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/unweighted_exit_images/_index|The unweighted exit-image sketch]]
uses this as a local construction or scoped calibration. The original-source
useful-height occurrence step remains open.

## Roadmap

The stated local result is complete at author standing. The surrounding
L528 supplier has no same-source rate proved here; the research sketch
states the remaining joint selection and multiple-return obligations.
