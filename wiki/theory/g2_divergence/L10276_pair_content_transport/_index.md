---
name: theory/g2_divergence/L10276_pair_content_transport
title: Transport and reset of original pair content
desc: Intervening deposits and endpoint phase mismatch bound the old odd content that a retuned pair can retain.
tags: []
sources: []
id: L10276
statement: |
  Use L4913's notation for original pairs, writing gamma_ij(d)
  for their prime-to-six content. For actual cuts i<j<k with
  s_i<s_j<s_k, gcd(gamma_ij(d),gamma_ik(e)) divides the
  intervening deposit C_jk, for every pair of integer weights d,e.
  In particular the contents are coprime if s_k-s_j=1.
  Now suppose X_i and X_j are odd and advance each cut by one
  T step. For the same d the new raw row is
  A'=3*A, B'=3*B+H_d, H_d=2^(N_i+d_+)-2^(N_j+d_-).
  Set k=d-(N_j-N_i). Then
  gcd(gamma_ij(d),gamma_i'j'(d)) =
  gcd(gamma_ij(d),2^abs(k)-1), taking the right side to be
  gamma_ij(d) at k=0. For every new weight e,
  gcd(gamma_ij(d),gamma_i'j'(e)) divides that right side.
  If k!=0, rho>=1, and epsilon=v3(2^abs(k)-1)<rho+1,
  then rho'=epsilon at the same weight. At k=0 the whole raw
  row is multiplied by 3 and its primitive row and quality are unchanged.
status: proved
tier: 0
depends_on: [L4913]
created: 2026-10-28T04:45:00Z
updated: 2026-10-28T05:00:54Z
---

# Transport and reset of original pair content

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L10276_pair_content_transport/_proof|_proof]]: Complete author argument with original-height costs and the precise scope of the obstruction.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is complete at its stated scope. No independent examination or formal verification is asserted.

**Dependency.** [[theory/g2_divergence/L4913_original_pair_content/_index|L4913]] supplies the original pair content used in this argument.

**How to verify.** Read the proof and replay the [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/original_pair_selection/evidence/_index|finite exact evidence]], including the original floor and full-future labels where claimed. Computation does not certify the universal proof or raise its standing.

## Roadmap

The stated proposition is complete at author standing. Its scope leaves source-dependent unbounded reselection open in the [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/original_pair_selection/_index|whole-target pair sketch]]. No divergent positive orbit is excluded by this proposition alone.
