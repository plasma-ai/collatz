---
name: theory/g2_divergence/L4682_compensated_center_variation
title: Compensated center variation detects the same output divergence
desc: Bounded real local centers have finite bare pullback variation, while compensation retains the unresolved output comparison.
tags: []
sources: []
id: L4682
statement: |
  Let n be a divergent ordinary positive shortcut original and m any
  positive original, with fixed a0>0. At any strictly increasing cofinal
  cuts t_i choose negative odd-denominator rational centers xi_i with
  uniformly bounded real magnitude. They may be required to match any
  prescribed finite input precisions. Put zeta_i=xi_i/P_n(t_i)-beta_(t_i),
  C_m(t)=(L_m(t)-(m+1))/a0, and chi_i=zeta_i+C_m(t_i).
  The bare sequence zeta has finite real total variation. The sequence chi
  has finite real total variation if and only if the same original m
  diverges. If it does, lim chi_i=q0+(Lambda(m)-a0*Lambda(n))/a0,
  where q0=n-(m+1)/a0. No H2 conclusion is asserted.
status: proved
tier: 0
depends_on: [L4676]
created: 2026-10-27T23:40:00Z
updated: 2026-10-27T23:43:51Z
---

# Compensated center variation detects the same output divergence

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4682_compensated_center_variation/_proof|_proof]]: Bounded real local centers have finite bare pullback variation, while compensation retains the unresolved output comparison.

***

The statement and [proof](_proof.md) are author-recorded, tier 0.
No independent verification or resolution of L528 is asserted.

**Dependency role.** [[theory/g2_divergence/L4676_completed_carry_excess/_index|L4676 supplies normalized completion and its positive-integer divergence criterion]], at its retained author standing.

**Area frame.** [[theory/g2_divergence/_index|The divergence chapter fixes ordinary positive originals and their complete futures]].

## How to verify

Read the proof, including its hypotheses and limitations. The
[[theory/g2_divergence/L4680_original_center_transport/evidence/_index|shared exact original-center evidence]]
checks finite instances, primitive factors, whole-word guards and native controls.
It does not evaluate any hypothetical divergent orbit.

## Roadmap

The stated result is complete at author standing.
[[research/g2_original_source_carry/center_accounting|The coupled original-source continuation charge remains open]].
