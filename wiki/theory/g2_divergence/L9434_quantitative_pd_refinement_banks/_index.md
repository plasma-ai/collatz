---
name: theory/g2_divergence/L9434_quantitative_pd_refinement_banks
title: "Quantitative actual-pd refinement banks"
desc: "A computable span and four adjacent refinements give full digit parity rank near every sufficiently late shallow pd endpoint without finite deposits."
tags: []
sources: []
id: L9434
statement: |
  Assume DIV/H2 for one positive shortcut Collatz integer orbit,
  with shallow-pd depth bound V and z_0=x_0+1. Fix M>=1 and choose the
  least h>=0 such that 3^h>=60(M+1)2^M. Put
  J=(M+1)(80*3^h*z_0+8). Choose coprime p,q with
  |log_3(2)-p/q|<1/q^2 and q>1200(J+V+1).
  At every sufficiently late original pd endpoint T of depth at most V,
  all four refinements h,...,h+3 exist on the relevant windows. The full
  actual-pd bank with starts in (T-q,T] contains a clean subset on which
  the joint aligned columns W^h,W^(h+1) have row rank M+1 over F_2;
  the digit columns D^h=W^(h+1)-3W^h have rank at least M-1; and the
  three digit layers D^h,D^(h+1),D^(h+2) have rank M+1. On that subset
  every digit entry is at most six. No finite-deposit hypothesis is used.
  The span is computable from M,z_0,V; the sufficiently late onset is
  unspecified. No cheap lift or unbounded primitive surplus is asserted.
status: proved
standing: stale
tier: 0
lean: Collatz.L9434.claim
depends_on: ["L4358", "L4361", "L4367", "L9433"]
created: 2026-10-28T03:48:09Z
updated: 2026-11-06T20:43:05Z
---

# Quantitative actual-pd refinement banks

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L9434_quantitative_pd_refinement_banks/_proof|_proof]]: A computable span and four adjacent refinements give full digit parity rank near every sufficiently late shallow pd endpoint without finite deposits.

***

**Standing.** Author-recorded proof, tier 0, stale. No independent examination,
keystone classification or proof of L528 is claimed. The declaration named in
the `lean:` field, `Collatz.L9434.claim`, exists in the Lean corpus and passes
the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). No `Fidelity.lean` pins and no independent whole-statement
fidelity audit of that declaration are retained, so the tier stays as
recorded.
It is stale because it rests on
[[theory/g2_divergence/L4358_adaptive_residue_normalization/_index|L4358, which is refuted as stated]],
and on L4367, which is stale for the same reason; only an independent
re-verification of the whole card lifts the mark.

Assume DIV/H2 for one positive shortcut Collatz integer orbit,
with shallow-pd depth bound V and z_0=x_0+1. Fix M>=1 and choose the
least h>=0 such that 3^h>=60(M+1)2^M. Put
J=(M+1)(80*3^h*z_0+8). Choose coprime p,q with
|log_3(2)-p/q|<1/q^2 and q>1200(J+V+1).
At every sufficiently late original pd endpoint T of depth at most V,
all four refinements h,...,h+3 exist on the relevant windows. The full
actual-pd bank with starts in (T-q,T] contains a clean subset on which
the joint aligned columns W^h,W^(h+1) have row rank M+1 over F_2;
the digit columns D^h=W^(h+1)-3W^h have rank at least M-1; and the
three digit layers D^h,D^(h+1),D^(h+2) have rank M+1. On that subset
every digit entry is at most six. No finite-deposit hypothesis is used.
The span is computable from M,z_0,V; the sufficiently late onset is
unspecified. No cheap lift or unbounded primitive surplus is asserted.

**Dependency roles.** [[theory/g2_divergence/L4358_adaptive_residue_normalization/_index|L4358 supplies the phase data]], which its refutation as stated leaves standing; [[theory/g2_divergence/L4367_clean_pd_bank_extraction/_index|only L4367's deposit-free score and suffix-count argument is used]]; [[theory/g2_divergence/L9433_ternary_refinement_character_law/_index|L9433 supplies the period laws]]. [[theory/g2_divergence/L4361_finite_deposit_shadow_alignment/_index|The Lean proof also uses L4361's orbit normalization and rotation block count]].

The [proof](_proof.md) gives the complete argument at this scope.
The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/quantitative_banks/evidence/_index|finite evidence owner]] states
its exact inputs, command and limits. From the repository root run
`uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/quantitative_banks/evidence/main.py`.
Finite checks do not replace the written all-order deductions.

## Roadmap

The bank theorem is complete at author standing. Its refinement costs M+O(log M) bits. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/quantitative_banks/short_intervals|The tested short-interval repair retains the open weighted near-resonance and source-height gaps]].

Lifting the stale mark needs an independent re-verification of the whole card, with L4358's clauses taken from [[theory/g2_divergence/L13250_divergent_adaptive_residue_normalization/_index|L13250, which states them with their divergence hypotheses]], once L4367 is re-verified.
