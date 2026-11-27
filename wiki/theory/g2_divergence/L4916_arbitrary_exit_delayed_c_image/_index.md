---
name: theory/g2_divergence/L4916_arbitrary_exit_delayed_c_image
title: Complete delayed C-column image with an arbitrary actual exit
desc: |
  Complete delayed C-column image with an arbitrary actual exit.
tags: []
sources: []
id: L4916
statement: |
  At an actual first return y=2^e q, b=3^e, K=v2(bq-1), k=e+K,
  w=1+(bq-1)/2^K and L=2w-1, fix n>=1 with K>=n+1. Restrict
  integer coefficients to columns e,...,k and impose genuine evaluated
  zeros F_0(y)=...=F_(n-1)(y)=0. The actual future of w is unrestricted.
  Write 2^s w_s=a_s w+E_s, Delta_s=2^s w_s-(w-1)-2^s, and define
  r_i=((2^i-1)(w-1)-sum_(s=2..i)Delta_s*r_(i-s+1))/L for 1<=i<n.
  Let d_n be the least common multiple of their denominators, d_1=1,
  and J_n=d_n*(1+2^(n+1)(w-1)+sum_(s=2..n)
  (2^(s+1)-1-a_s-2E_s)*r_(n-s+1)). Then d_n and J_n are odd,
  J_n is nonzero, and the complete image is
  F_n=(bu,-2^e u+2^k v), u-2v=J_n*tau, u and tau odd,
  with F_0=b*d_n*tau*(1,-y). The exact next root conductor is
  d_(n+1)=d_n*L/gcd(L,J_n). The proof constructs a canonical c*
  and a price-six circuit D_n with earlier polynomial outputs zero,
  so c=tau*c*+((tau*u*-u)/2)*D_n realizes every target with
  B<=|tau|B(c*)+3|tau*u*-u|, while every preimage has
  B>=((2^K(w-1)+1)/(2^K-1))*d_n*|tau|.
  All full-original-content and odd-scalar lifts retain baseline
  precision T+k, with no automatic n-bit increment. The next realized
  delay requires its own additional-column hypothesis.
status: proved
tier: 0
depends_on: [L4915, L4917]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T01:25:00Z
---

# Complete delayed C-column image with an arbitrary actual exit

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4916_arbitrary_exit_delayed_c_image/_proof|_proof]]: Complete author argument with explicit scope, original prices and finite controls.

***

**Standing.** Author-recorded proof, tier 0. No independent examination
or Lean verification is asserted. The finite evidence does not certify
the universal argument or solve L528.

**How to verify.** Read [[theory/g2_divergence/L4916_arbitrary_exit_delayed_c_image/_proof|the complete argument]]
and run [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/unweighted_exit_images/evidence/_index|the declared exact evidence]].
The evidence page states its finite domains, input witnesses, command
and limitations.

**Dependency roles.** [[theory/g2_divergence/L4915_unweighted_actual_first_return_images/_index|L4915 supplies the actual return parameters, first-image formulas and full source pullback]]; [[theory/g2_divergence/L4917_double_zero_exit_circuit_repair/_index|L4917 supplies the specified second-zero quality bound used only in the long-E control]].

**Role.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/unweighted_exit_images/_index|The unweighted exit-image sketch]]
uses this as a local construction or scoped calibration. The original-source
useful-height occurrence step remains open.

## Roadmap

The stated local result is complete at author standing. The surrounding
L528 supplier has no same-source rate proved here; the research sketch
states the remaining joint selection and multiple-return obligations.
