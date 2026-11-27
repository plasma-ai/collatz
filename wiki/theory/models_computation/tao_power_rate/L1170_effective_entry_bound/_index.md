---
name: theory/models_computation/tao_power_rate/L1170_effective_entry_bound
title: 'L1170: an effective two-entry depth inequality'
desc: A direct specialization of Matveev bounds one actual entry depth by conductor loss and core heights; cumulative
  height control stays open.
tags: []
sources: []
id: L1170
statement: For successive stopped entries in L1154, let N_i=n-2c_i+2, d_i=l_i-e_i, D_i=l_(i+1)-l_i=d_(i+1)+g_i>0,
  g_i=e_(i+1)-l_i>0, and rho_i the odd core with |rho_i|<=epsilon 3^N_i 2^(-d_i), 0<epsilon<1. Then rho_i-2^D_i
  rho_(i+1)=h_i 3^N_(i+1) for a nonzero odd h_i and |h_i|<=epsilon(3^(N_i-N_(i+1))2^(-d_i)+2^g_i). Put N=N_(i+1),
  B=max(D_i,N,3), H=max(1,log|rho_(i+1)|,log|h_i|), K_0=2^40. Then |rho_i|>=(|h_i|3^N/2)exp(-K_0 H(1+log B)) and
  d_i<=log_2(3)(N_i-N)+(K_0/log 2)H(1+log B)+1.
status: proved
tier: 0
depends_on:
- L1154
created: '2026-10-24T19:38:39Z'
updated: 2026-10-24T19:49:20Z
---

# L1170: an effective two-entry depth inequality

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L1170_effective_entry_bound/_proof|_proof]]: The exact transition and a degree-one specialization of Matveev give an explicit pairwise depth bound.

***

## Statement

Use the actual stopped entries and odd cores of
[[theory/models_computation/tao_power_rate/L1154_entry_budget_recurrence/_index|L1154's exact entry recurrence]].
For successive entries, set N=N_(i+1), D=l_(i+1)-l_i,
g=e_(i+1)-l_i>0. The transition integer is nonzero and odd, and

    rho_i-2^D rho_(i+1)=h 3^N,
    |h|<=epsilon(3^(N_i-N)2^(-d_i)+2^g).

With B=max(D,N,3), H=max(1,log|rho_(i+1)|,log|h|), and K_0=2^40,

    |rho_i|>=(|h|3^N/2)exp(-K_0 H(1+log B)),
    d_i<=log_2(3)(N_i-N)+(K_0/log 2)H(1+log B)+1.

The coefficient depends on the vertical entry gap g, not on a
deterministic replacement of that gap by the mean random-walk height.

## Standing and verification

**Proved application of a published theorem, author-recorded (tier 0).**
The [proof](_proof.md) applies
[[../library/matveev_2000_linear_forms/_index|Corollary 2.3 of Matveev (2000)]]
at degree one to two or three nonzero real logarithms. The source's
statement and constants are checked against printed page 1219; its proof
is not reconstructed here. No independent review or Lean proof of this
application is retained. Verification consists of the displayed source
substitution and elementary inequalities; no finite numerical checker
purports to establish the logarithmic-form theorem.

## Roadmap

The pairwise inequality has no remaining author-level gap. The
[[research/models_computation/tao_power_rate/arithmetic_limits|arithmetic account]]
explains why its uncontrolled cumulative core heights do not close
the growing-entry budget, and retains the fixed-description count and
failed potential simplification.
