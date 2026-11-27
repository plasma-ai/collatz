---
name: theory/g2_divergence/L4751_shortcut_joint_count_consumer
title: Canonical shortcut cover and conditional exclusion
desc: A unique exact ternary past and a three-state Haar recurrence turn the open joint distortion bound into exclusion of every infinite positive no-EE/no-EOE orbit.
tags: []
sources: []
id: L4751
statement: |
  Let G be the shortcut parity language forbidding EE and EOE, in the
  coordinate z=x+1 with O:z->3z/2 and E:z->(z+1)/2. For each K>=2,
  the G words starting O with exactly K odd symbols number F_(K+2).
  Their counts by trailing-odd state q=0,1,2 are (F_K,F_(K-1),F_K).
  For any positive endpoint below 3^K there is at most one such
  integral positive past; it is recovered by the forced inverse in
  the proof. If the joint distortion estimate L4752 holds, there is
  no ordinary positive integer x whose infinite shortcut trajectory
  has parity word in G. This is a conditional exclusion; L4752 is
  not asserted. No bound on odd-run lengths is needed.
status: proved
tier: 0
depends_on:
- L4752
created: 2026-10-27T09:01:43Z
updated: 2026-10-27T09:11:49Z
---

# Canonical shortcut cover and conditional exclusion

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4751_shortcut_joint_count_consumer/_proof|_proof]]: Exact inverse uniqueness, Fibonacci growth, a three-state measure law and positive ordinary growth give the conditional exclusion.

***

**Standing.** Author-recorded conditional theorem, tier 0. The hypothesis
L4752 is open. No unconditional orbit exclusion or solution of L528 is
claimed, and no independent review or Lean warrant is attached.

The [proof](_proof.md) gives the unique inverse, Fibonacci past count,
exact future measure, positive entropy margin and ordinary-orbit band
coverage. Odd-run lengths may be arbitrarily large; switching and depth
are not bounded within this language.

**Dependency role.**
[[theory/g2_divergence/L4752_shortcut_joint_distortion/_index|L4752 is the unproved joint estimate used only as the antecedent of this implication]].
The conditional theorem does not infer independence from the separate
marginal recurrences.

## Roadmap

The implication is complete at author standing. Proving its antecedent and
covering all H2 histories remain separate obligations in
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/_index|the full proof sketch]].
The fixed bounded-depth alphabet of
[[theory/g2_divergence/L4753_bounded_depth_positive_joint_entropy/_index|L4753 prevents an automatic entropy extension to all H2 returns]].

**How to verify.** Read the proof and run the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/evidence/_index|canonical inverse, Haar and exact finite-census evidence]].
Finite success does not verify L4752.
