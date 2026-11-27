---
name: theory/g2_divergence/L10270_complete_local_signed_price
title: Complete local normalization and signed original price
desc: |
  Exact bidirectional contents, row-to-local cost, bounded residual cores and the cheap-direction asymptotic.
tags: []
sources: []
id: L10270
statement: |
  For one ordinary positive shifted source z, let a_t=3^k_t,
  P_t=(a_t,E_t), C_t=E_t/a_t and rho_t=2^t/a_t. If (A,B) is primitive,
  A nonzero and V=Az+B nonzero, its primitive local pair at t is
  (2^t A,a_t B-AE_t)/h_t, where
  h_t=2^min(t+v2(A),v2(V)) 3^min(k_t,v3(A)).
  Conversely, for primitive local (alpha,beta), alpha>0 and
  S=alpha z_t+beta nonzero, the raw original (alpha a_t,alpha E_t+2^t beta)
  has complete content G=2^min(v2(alpha),t) 3^min(k_t,v3(S)).
  Writing v=v2(S), gamma=v3(S), u=abs(S)/(2^v 3^gamma),
  kappa=u 3^max(gamma-k_t,0) and delta=rho_t beta/alpha, its primitive
  original quality satisfies Q kappa=abs(z+C_t+delta)/(1+abs(C_t+delta)).
  Thus Q>=epsilon implies kappa<=z/epsilon. Every literal coefficient
  row translates to local coefficients and the paid maximum bound in the
  proof using both its output content and h_t. Under DIV, for any such local
  pairs of price max(alpha,abs(beta))=o(z_t), Q kappa tends to
  (z+C_infinity)/(1+C_infinity), interpreted as 1 at infinity.
  No existence of a good local pair or of two independent directions follows.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T02:29:51Z
---

# Complete local normalization and signed original price

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L10270_complete_local_signed_price/_proof|_proof]]: Complete author proof with original-source accounting and explicit controls.

***

**Standing.** Complete author argument, tier 0. No independent examination or
formal verification is asserted. No divergent positive orbit is excluded.

Read [[theory/g2_divergence/L10270_complete_local_signed_price/_proof|the proof with all normalizations and scope limits]].
The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/source_clock_selection/paid_selection/source_price_transport/signed_price_bodies/evidence/_index|finite evidence reconstructs the stated original rows and controls]].

**Role.** The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/source_clock_selection/paid_selection/source_price_transport/signed_price_bodies/_index|signed-price-body sketch separates representation and payment from the open source-dependent cofinal supplier]].

## Roadmap

The local statement is proved at author standing. The linked sketch states
the exact remaining implication toward L528; it is not a consequence of this
claim's finite tests.
