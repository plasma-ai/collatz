---
name: theory/g2_divergence/L4309_cofinal_comb_precision
title: Cofinal genuine comb banks with arbitrary primitive precision
desc: |
  Every infinite set of distinct integer orbit values supplies chronological nested-contact banks whose genuine first-failure coset has arbitrarily high primitive dyadic precision.
tags: []
sources: []
id: L4309
statement: |
  Let z_t be one nonrepeating positive integer shifted shortcut 3x+1
  orbit and T any infinite set of its times. For every lower cutoff
  H and integer K>=0 there exist H<tau_0<tau_1<tau_2<tau_3 in T
  with k=v2(z_(tau_0)-z_(tau_1))>=K,
  k'=v2(z_(tau_1)-z_(tau_2))>k and
  k''=v2(z_(tau_2)-z_(tau_3))>k'.
  Use the full initial scale N=tau_3 and the genuine relation
  coset of L4308. Its first mismatch isolates tau_0. The full
  initial kernel generator d and the generator d_del after deleting
  tau_0 at scale N are odd; q>0, d_del/d is odd,
  v2(q)=k'-k and 2^(k'-k) divides r.
  For every J>=k'-k there is a balanced integer relation with
  initial polynomial d(Z-z_0), all shifted evaluations zero
  through k, and nonzero evaluation at shift k+1. Its complete
  first-failure polynomial has odd coefficient content, and its
  primitive normalization has exact evaluation valuation N+k+J.
  If T consists of pd cuts of bounded depth, every selected cut
  retains that property. No bound on precision minus log-height,
  or on return gaps, is asserted.
status: proved
tier: 0
depends_on: [L4308]
created: 2026-10-26T18:15:00Z
updated: 2026-10-26T18:25:23Z
---

# Cofinal genuine comb banks with arbitrary primitive precision

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4309_cofinal_comb_precision/_proof|_proof]]: An infinite binary residue tree gives chronological combs; an odd latest coefficient forces genuine relations and preserves dyadic precision after full content division.

***

**Standing.** Complete author-recorded proof, tier 0. The theorem is a
qualitative occurrence and precision statement, not a proof of L528.

**Dependency roles.**
[[theory/g2_divergence/L4308_singleton_relation_coset/_index|L4308 supplies the complete coset, minors and coefficient spacing]]
after the nested-contact construction selects the cuts.
The [proof](_proof.md) supplies that construction and the parity argument
ensuring that normalization preserves the precision.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/evidence/_index|Finite evidence]]
checks twelve globally-pd selections from convergent integer histories,
including repeated choices of the same bank, at four precisions each.
These checks do not replace the written infinite-set argument.

## Roadmap

The qualitative bank-existence obligation is closed at author standing.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/_index|Quantitative selection among moving banks]]
remains open. Arbitrarily high precision within a fixed bank need not
give an unbounded primitive surplus.
