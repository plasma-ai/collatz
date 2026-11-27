---
name: theory/g2_divergence/L4915_unweighted_actual_first_return_images
title: Paid unweighted images at every positive-depth return
desc: |
  Paid unweighted images at every positive-depth return.
tags: []
sources: []
id: L4915
statement: |
  For an actual positive shifted shortcut anchor y=2^e q, e>=1 and q odd,
  put b=3^e,K=v2(bq-1),k=e+K,w=1+(bq-1)/2^K,L=2w-1,M=4w-3.
  Use F_i=sum_(j=0..k)c_j P_(j+i) and B=sum|c_j|. Every genuine
  F_0=s(1,-y), s odd, has B>=y/(2^k-2^e)>(w-1)/3^e.
  For K>=2 and early E aggregate S=sum_(j<e)3^j c_j=0, the complete
  first image is (bu,-2^e u+2^k v), u=rho+2c, v=c-2rho(w-1),
  where rho is odd and c is any integer. Its exact target minimum obeys
  (w|rho|+|c|)/3<=B_min<=(8w-5)|rho|+6|c| and
  B_min>=((2^K(w-1)+1)/(2^K-1))*|rho|.
  For K=1, the complete genuine image is (3U,2^e V),
  U=s-2*3^(e-1)r,V=r-3qs, with s odd and r integral; its exact
  price is q|s|+|r|+m_e(s(1+bq)-br), where m_e is minimum l1
  representation price in 1,3,...,3^(e-1), attained by truncated
  balanced ternary. At every actual original prefix each image has the
  explicit full-content and odd-scalar pullback formulas in the proof,
  representing every primitive odd-leading pair at its respective
  precision floor T+k or T+e. These are unweighted image statements,
  not useful-height occurrence estimates.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T01:25:00Z
---

# Paid unweighted images at every positive-depth return

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4915_unweighted_actual_first_return_images/_proof|_proof]]: Complete author argument with explicit scope, original prices and finite controls.

***

**Standing.** Author-recorded proof, tier 0. No independent examination
or Lean verification is asserted. The finite evidence does not certify
the universal argument or solve L528.

**How to verify.** Read [[theory/g2_divergence/L4915_unweighted_actual_first_return_images/_proof|the complete argument]]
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
