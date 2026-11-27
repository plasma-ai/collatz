---
name: theory/g1_tower/L8900_quadratic_denominator_precision
title: "Quadratic root denominators and dyadic clustering"
desc: "The nonzero integral discriminant bounds simultaneous dyadic root proximity only after every algebraic root denominator and the complex root separation are paid."
tags: []
sources: []
id: L8900
statement: |
  Let V(Z)=aZ^2+bZ+c be an integer polynomial with a!=0 and
  Delta=b^2-4ac!=0, and let alpha_1,alpha_2 be its two roots.
  The least positive integer A for which both A alpha_i are algebraic
  integers satisfies, at each prime p,
  v_p(A)=max(0,v_p(a)-v_p(b),ceil((v_p(a)-v_p(c))/2)), with
  v_p(0)=infinity and negative-infinite entries ignored. If in an algebraic
  closure of Q_2 both roots have v_2(alpha_i-eta)>=K for one eta,
  then 2^K<=A_odd |alpha_1-alpha_2|_C, where A_odd=A/2^v_2(A)
  and the complex distance is between the two complex roots of V.
  The nonzero-discriminant assumption is essential.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T10:15:00Z
updated: 2026-10-28T10:22:16Z
---

# Quadratic root denominators and dyadic clustering

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L8900_quadratic_denominator_precision/_proof|_proof]]: The nonzero integral discriminant bounds simultaneous dyadic root proximity only after every algebraic root denominator and the complex root separation are paid.

***

The nonzero integral discriminant bounds simultaneous dyadic root proximity only after every algebraic root denominator and the complex root separation are paid.

**Standing.** Author-recorded proof, tier 0. No independent review or Lean
proof is claimed. The [proof](_proof.md) states the complete argument.

## How to verify

Read the proof and the [[research/spine_potential/g1_tower_kill_l527/branching_specialization/specialized_arithmetic|complete-word specialization argument]]
for its exact role and the remaining original-bank escape gap. The
[[research/spine_potential/g1_tower_kill_l527/branching_specialization/evidence/_index|portable evidence]] checks finite witnesses and
controls; it does not establish infinite quantifiers by extrapolation.

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/branching_specialization/evidence/main.py
```

## Roadmap

The stated proposition has no remaining gap at its author-recorded standing.
Cofinal escape from the original integer bank remains a separate open input.
