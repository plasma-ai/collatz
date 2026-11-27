---
name: theory/models_computation/tao_power_rate/L1150_twisted_mixing_power_density
title: "L1150: twisted exponential mixing gives a power density bound"
desc: "Conditional theorem converting uniform exponential size-twisted Fourier decay into a power bound for odd bad-start harmonic mass."
tags: []
sources: []
id: "L1150"
statement: "If the joint Fourier hypothesis (H) in the shared offset-size notation holds, then there exist C, theta > 0 such that for every K,X >= 2, the sum of 1/N over odd positive N <= X with Syr_min(N) > K, divided by log X, is at most C K^(-theta)."
status: "proved"
tier: 0
depends_on: []
created: 2026-10-24T10:51:25Z
updated: 2026-10-24T10:51:25Z
---

# L1150: twisted exponential mixing gives a power density bound

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L1150_twisted_mixing_power_density/_proof|_proof]]: Fourier-to-oscillation transfer, Gaussian renewal, uniform integer CRT counting, and power-error telescoping under (H).

***

## Statement

Assume **(H)** in [[theory/models_computation/tao_power_rate/notation|the joint offset-size notation]]. Then
there exist $C,\theta>0$ such that for every real $K,X\geq2$,

$$\frac1{\log X}\sum_{\substack{N\leq X\text{ odd}\\
 \operatorname{Syr}_{\min}(N)>K}}\frac1N\leq CK^{-\theta}.$$

The constants are not made effective. This is an implication, with (H)
unproved. In particular it does not establish a power density rate
unconditionally, or constrain an individual positive orbit.

## Standing and verification

**Proved, author-recorded (tier 0).** The
[[theory/models_computation/tao_power_rate/L1150_twisted_mixing_power_density/_proof|complete conditional proof]] gives the head-tail Fourier
transfer, Gaussian renewal estimate, finite integer first-passage comparison,
and telescoping argument. No independent review or Lean proof is retained.
Verification is a mathematical reading of those four links, particularly the
uniform CRT bounds and the order of the finite-time and coarse-residue steps.
There is no numerical premise or executable evidence for this implication.

The source framework is
[[../library/tao_2019_almost_all_orbits/_index|Tao's logarithmic-density and first-passage method]].
Its valuation-cylinder input is reconstructed in the proof. No Mazur
predecessor theorem, verified starting range, or unrefereed premise is used.

## Roadmap

- [x] Remove window-edge losses with fixed-margin Gaussian windows and a scalar renewal identity.
- [x] Retain a finite predecessor range until residue coarsening; bound the integer-counting tails.
- [ ] Prove (H), for example through [[theory/models_computation/tao_power_rate/L1153_sparse_crossing_mixing_bridge/_index|the sparse-crossing mixing bridge]] and [[theory/models_computation/tao_power_rate/L1152_sparse_crossing_budget/_index|its open hypothesis]].
- [ ] Independently examine the conditional proof before substantial downstream use.

The [[research/models_computation/tao_power_rate/_index|research sketch]] separates the density target from
the stronger predecessor-counting route to convergence.
