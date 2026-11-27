---
name: theory/g2_divergence/native_remainder/L9159_finite_period_scale_barrier
title: L9159 Finite periodic tests cannot bound the recoding slope away from zero
desc: Every fixed finite set of periodic binary constraints admits arbitrarily small dyadic slopes using the known output periods; common state consistency remains an extra requirement.
tags: []
sources: []
id: L9159
statement: |
  Put p=243 and q=128. Fix any finite collection of nonempty periodic
  binary source words. For a word of length l, let
  D_l=p^l-q^l, C be its source period deposit with letter deposits
  172,136, and E its output period deposit from L9158's recoding.
  Let Q be the lcm of the D_l and take T>=1 with q^T=1 modulo Q.
  For every j>=1 the slope alpha_j=68/q^(1+jT) satisfies
  q^(1+jT) E = 68 C modulo D_l for every selected word and rotation.
  The resulting intercepts on each isolated periodic orbit are dyadic,
  and alpha_j tends to zero. Thus these periodic compatibility constraints
  alone cannot imply a positive uniform lower bound on recoding slopes.
  No common finite-state intercept function or legal ordinary infinite
  source is constructed.
status: proved
tier: 0
depends_on: [L9158]
created: 2026-10-28T20:43:00Z
updated: 2026-10-28T21:03:33Z
---

# L9159 Finite periodic tests cannot bound the recoding slope away from zero

[[theory/g2_divergence/native_remainder/_index|..]]

[[theory/g2_divergence/native_remainder/L9159_finite_period_scale_barrier/_proof|_proof]]: Every fixed finite set of periodic binary constraints admits arbitrarily small dyadic slopes using the known output periods; common state consistency remains an extra requirement.

***

The [[theory/g2_divergence/native_remainder/L9159_finite_period_scale_barrier/_proof|proof]]
records the stated conditional scope.

**Standing.** Author-recorded, tier 0. No independent examination or formal
verification is claimed. This result does not prove L528 or supply an
infinite chain of native returns.

**Research role.** The
[[research/g2_native_remainder/transported_defects/_index|transported-defect argument]]
explains how this result changes the source-payment problem and what remains
unproved.

**How to verify.** Read the proof and run the
[[research/g2_native_remainder/transported_defects/evidence/_index|exact finite controls]]:

    uv run --no-sync python wiki/research/g2_native_remainder/transported_defects/evidence/main.py

The executable checks the stated finite witnesses and arithmetic identities.
The analytic proof, rather than a finite search, supports the infinite
conditional statements.

## Roadmap

The stated result is closed at author standing. The research argument retains
the original-dependent renewal and future-height obligations.

**Dependency role.** [[theory/g2_divergence/native_remainder/L9158_anticipating_native_recoding/_index|L9158 supplies the known recoding and its period deposits]].
