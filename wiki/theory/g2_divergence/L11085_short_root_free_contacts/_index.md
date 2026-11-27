---
name: theory/g2_divergence/L11085_short_root_free_contacts
title: "Short contact polynomials with nonzero real evaluation"
desc: "Short contact polynomials with nonzero real evaluation. Exact scope and author standing."
tags: []
sources: []
id: L11085
statement: |
  Let a>b>=2 be coprime integers and K>=1 with b^K>(2K+1)^2.
  For every binary word of length 3K+1 there are an integer t>=0
  with a^t<=2K+1 and a primitive nonzero C in Z[X], of declared
  degree h'=2K-t, having K'=K+t contacts through the same endpoint
  ell=3K+1, such that q'=a^h' C(b/a)!=0 and
  ||C||_1<=(2K+1)^2/(a-b)^t. For M>0, c=M/(a-b) and Xi>0,
  its full price is at most
  (2K+1)^2/[a(a-b)]^t * [Xi*(a/b)^(2K+1)/b^K+c/a^K].
  This tends to zero when b^3>a^2. Any hypothetical fixed positive
  ordinary infinite binary source then forces all sufficiently cheap
  supplied pairs to have the same pin -M*p'/(a*q')=y_0.
  The root-peeling operation preserves content and improves this norm
  envelope, but need not preserve a cheap original-source class.
status: proved
tier: 0
depends_on: ["L11084"]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T11:00:56Z
---

# Short contact polynomials with nonzero real evaluation

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L11085_short_root_free_contacts/_proof|_proof]]: Complete argument, controls and exact limitations.

***

**Standing.** Complete author argument, tier 0. No independent review or
Lean warrant is claimed. This result does not settle L528 or any whole
literal language.

Read the [complete argument](_proof.md). The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/weighted_content/selected_source_price/evidence/_index|shared evidence reconstructs the exact finite witnesses and source prices]].
The written argument, rather than finite enumeration, carries the universal
and limiting deductions.

**Research role.** The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/weighted_content/selected_source_price/_index|selected-source sketch retains the missing nonzero quotient price and unrestricted-H2 bridge]].

## Roadmap

The stated result is closed at author standing. The general ordinary-source
supplier remains open.
