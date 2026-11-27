---
name: theory/g2_divergence/pole_excursions/L10372_certified_completion_return_compactness
title: "Certified completion-cap returns select one fixed ordinary original"
desc: "A finite-certificate reduction for nonmerging competitors, with exact finite source exclusions separating certification from acquisition."
tags: []
sources: []
id: L10372
statement: |
  For the positive shortcut 3x+1 map put P_t(m)=3^O(m,t)/2^t
  and K_t(m)=(T^t(m)+1)/P_t(m). Fix a rational B>0 and an integer
  D>=0. Suppose that for every integer H>=0 there are a positive integer m,
  t>=H, and h>=0 such that K_t(m)<=B, and, writing y_j=T^(t+j)(m),
  3*v2(y_j+1)-2j<=D for 0<=j<=h and
  (y_h+1)^3<=2^(D+2h). Then one fixed positive integer m has a
  divergent orbit, completion kappa(m)<=B, and H2. The displayed
  finite depth certificate exists for a given m,t,D if and only
  if its full envelope D_m(t)<=D. For a divergent minimum n the
  choice B=n+1 is strictly below kappa(n), so the hypothesis
  would contradict that minimum; the existence of such returns
  is not proved. Certification alone supplies no profitable
  history: n=27 has full depth 9, certified at offset 3, and no
  positive history of multiplier greater than P_u(n) into T^u(n)
  for any 0<=u<=58; n=703 has the analogous exclusion through
  u=80 and full depth 18 certified at offset 9. All prefix
  multipliers in these two target windows are at least one.
status: proved
tier: 0
depends_on: [L3924, L4506, L8390]
created: 2026-10-28T12:03:20Z
updated: 2026-10-31T21:28:12Z
---

# Certified completion-cap returns select one fixed ordinary original

[[theory/g2_divergence/pole_excursions/_index|..]]

[[theory/g2_divergence/pole_excursions/L10372_certified_completion_return_compactness/_proof|_proof]]: Finite full-depth certification, ordinary-source compactness, exact finite exclusions, and the signed and quinary controls.

***

**Standing.** Author-recorded proof, tier 0. This is a conditional
reduction and two exact finite exclusions. It supplies neither a
nonmerging competitor nor the fixed-original residue required for L528.

**Argument.** [The proof](_proof.md) combines a finite full-envelope
certificate with monotonicity of completion and finiteness of ordinary
positive sources below a cap. Its finite exclusions exhaust every
possible competing source and all of each source's future.

**Dependency roles.** [[theory/g2_divergence/L4506_depth_envelope_h2_transfer/_index|L4506 identifies cofinal bounded full envelopes with H2]].
[[theory/g1_tower/L3924_uniform_completion_comparison/_index|L3924 gives finite completion on a divergent ordinary orbit]].
[[theory/g2_divergence/pole_excursions/L8390_merging_ancestor_floors/_index|L8390 supplies the minimum and the common-future price comparison used in the application]].

## How to verify

Read the proof and run
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/gap_trades/source_surgery/evidence/_index|the exact full-envelope certificates, all-source exclusions, and native controls]].
The compactness conclusion follows from the written finite-set argument.

## Roadmap

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/gap_trades/source_surgery/fixed_companions|The unresolved input is arbitrarily late certified returns under one strict cap, for one of finitely many actual ordinary companions]].
