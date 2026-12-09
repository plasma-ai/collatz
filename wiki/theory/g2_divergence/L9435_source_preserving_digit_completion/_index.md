---
name: theory/g2_divergence/L9435_source_preserving_digit_completion
title: "Source-preserving digit completion"
desc: "An odd digit minor corrects a prescribed original source with exact full content and critical height; free targets reconstruct the ordinary prefix lattice after the source charge."
tags: []
sources: []
id: L9435
statement: |
  Assume a legal original-pd bank has an odd (m+2)-square digit minor C
  with entries between zero and six. Let T be an original pd endpoint
  containing all starts, S=3^k_T, and U its refinement-zero aligned window.
  For any odd integer r solve C lambda=v-rU, with
  v_s=3^K_s 2^(m-s) for 0<=s<=m and v_(m+1)=0. Its least common
  reduced denominator D is odd and divides |det C|. The expanded
  original selector has pair D(rS,2^(T+m)-z_0 rS), entire content D,
  zero first m innovations, odd next innovation and primitive precision
  T+m. The proof charges every coefficient by determinant and Cramer
  bounds. Under DIV/H2, L9434 supplies these banks for each m.
  Choose positive odd r nearest 2^(T+m)/((z_0+1)S), once this ratio
  is at least one. The primitive height lies between 2^(T+m)/(z_0+1)
  and that quantity plus z_0 S, with S/2^(T+m)<3*2^(-m).
  The max-norm surplus therefore approaches log_2(z_0+1).
  A primitive pair (a,b) with az_0+b=2^(T+m)R_eval for an integer R_eval is reconstructed as
  DS(a,b) by target S R_eval v and source multiplier a, with entire content DS.
  A source-zero digit completion alone has primitive precision zero.
status: proved
standing: stale
tier: 0
depends_on: ["L9434"]
created: 2026-10-28T03:48:09Z
updated: 2026-12-08T22:53:40Z
---

# Source-preserving digit completion

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L9435_source_preserving_digit_completion/_proof|_proof]]: An odd digit minor corrects a prescribed original source with exact full content and critical height; free targets reconstruct the ordinary prefix lattice after the source charge.

***

**Standing.** Author-recorded proof, tier 0, stale. No independent examination,
keystone classification or proof of L528 is claimed.
It is stale because it rests on
[[theory/g2_divergence/L4358_adaptive_residue_normalization/_index|L4358, which is refuted as stated]],
and on L9434, which is stale for the same reason; only an independent
re-verification of the whole card lifts the mark.

Assume a legal original-pd bank has an odd (m+2)-square digit minor C
with entries between zero and six. Let T be an original pd endpoint
containing all starts, S=3^k_T, and U its refinement-zero aligned window.
For any odd integer r solve C lambda=v-rU, with
v_s=3^K_s 2^(m-s) for 0<=s<=m and v_(m+1)=0. Its least common
reduced denominator D is odd and divides |det C|. The expanded
original selector has pair D(rS,2^(T+m)-z_0 rS), entire content D,
zero first m innovations, odd next innovation and primitive precision
T+m. The proof charges every coefficient by determinant and Cramer
bounds. Under DIV/H2, L9434 supplies these banks for each m.
Choose positive odd r nearest 2^(T+m)/((z_0+1)S), once this ratio
is at least one. The primitive height lies between 2^(T+m)/(z_0+1)
and that quantity plus z_0 S, with S/2^(T+m)<3*2^(-m).
The max-norm surplus therefore approaches log_2(z_0+1).
A primitive pair (a,b) with az_0+b=2^(T+m)R_eval for an integer R_eval is reconstructed as
DS(a,b) by target S R_eval v and source multiplier a, with entire content DS.
A source-zero digit completion alone has primitive precision zero.

**Dependency roles.** [[theory/g2_divergence/L9434_quantitative_pd_refinement_banks/_index|L9434 supplies the odd digit minor on the original orbit]]; the content calculation is elementary exact arithmetic.

The [proof](_proof.md) gives the complete argument at this scope.
The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/quantitative_banks/evidence/_index|finite evidence owner]] states
its exact inputs, command and limits. From the repository root run
`uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/quantitative_banks/evidence/main.py`.
Finite checks do not replace the written all-order deductions.

## Roadmap

The specified correction is complete at author standing. Selection of unbounded primitive surplus from growing original-paid banks remains open.

Lifting the stale mark needs an independent re-verification of the whole card, with L4358's clauses taken from [[theory/g2_divergence/L13250_divergent_adaptive_residue_normalization/_index|L13250, which states them with their divergence hypotheses]], once L9434 is re-verified.

- [ ] The proof takes its deposit-free normalization data from L4358, which
  is refuted as stated, and Standing says this claim rests on it, but
  `depends_on` lists L9434 alone. Declaring the edge would close this: to
  L4358, or to L13250 once the proof cites L13250 instead.
