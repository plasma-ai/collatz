---
name: theory/g2_divergence/L4305_generic_pair_surplus_barrier
title: Generic expanding H2 tapes defeat every late pair-return supplier
desc: |
  An elementary all-window content bound completes the almost-sure negative surplus theorem for individual pair forms.
tags: []
sources: []
id: L4305
statement: |
  Let a binary tape have independent Bernoulli(rho) bits, where
  log(2)/log(3)<rho<1, and put gamma=rho*log2(3)-1.
  For its prefix maps F_t(z)=P_t z+R_t, put Y_t=P_t+R_t.
  For t<s whose word w contains a one, define g_w as in L4304,
  c=min(O_t,v3(2^s*(R_s-R_t))), v as the length of the common forward
  tails at t and s, K=abs(P_s-P_t)+abs(R_s-R_t), and
  S(t,s)=v+c*log2(3)+log2(g_w)-log2(K).
  Almost surely P_t=2^(gamma*t+o(t)), Y_t/P_t has a finite positive
  limit, sum_t 1/Y_t is finite, and cofinally many present-dominated
  cuts have one fixed finite depth. Almost surely all forward contacts
  are finite and lim_s max_{0<=t<s,O_[t,s)>=1} S(t,s)/s=-gamma.
  Depth is the length of the leading one-run at a cut; present domination
  means 3*d_(t+h)-2h<=3*d_t for every h>=0.
  This is a formal-tape theorem, with no assertion for a prescribed
  positive integer seed or for general linear combinations of pair forms.
status: proved
tier: 0
depends_on: [L4304]
created: 2026-10-26T14:51:00Z
updated: 2026-10-26T15:10:20Z
---

# Generic expanding H2 tapes defeat every late pair-return supplier

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4305_generic_pair_surplus_barrier/_proof|_proof]]: Complete author argument for L4305, with its scope and controls.

***

**Standing.** Complete author-recorded argument, tier 0. No independent
whole-statement review or Lean warrant is retained. This does not prove L528.


**Dependency role.** [[theory/g2_divergence/L4304_random_word_content_tail/_index|L4304]]
supplies the uniform all-window numerical content bound, including every
prime and every formal factor. The other estimates are proved directly.
The obstruction applies to a formal pair supplier, not to L528.


The [proof](_proof.md) states the conventions and all deductions.
The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/evidence/_index|shared finite evidence]] checks
the declared exact fixtures and controls. The infinite conclusion rests on
the written argument, not on an extrapolation from those checks.

## Roadmap

The stated proposition is closed at author standing.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/_index|The whole-target sketch]] retains the unresolved
same-integer occurrence and nonzero-height obligation.
