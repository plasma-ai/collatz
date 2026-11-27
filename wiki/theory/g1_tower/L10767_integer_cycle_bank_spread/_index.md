---
name: theory/g1_tower/L10767_integer_cycle_bank_spread
desc: |
  Every native unit-toll integer cycle at large depth has superlinear logarithmic bank spread.
tags: []
sources: []
id: L10767
statement: |
  Let d>=2048 and let positive integers m_i and K_i>=1 satisfy 2^K_i m_(i+1)=3^d m_i+1 cyclically. Put R=max(m_i)/min(m_i). Then R>3^d/(4d)^16 and ln(R)>d^2/(720 ln(d)), for every period. For the toll -1 on positive integer cycles, the corresponding bounds are R>3^d/[3(4d)^16] and ln(R)>d^2/(1440 ln(d)).
status: proved
tier: 0
depends_on: [L10762, L328]
created: 2026-10-28T21:43:06Z
updated: 2026-10-28T21:43:06Z
---

# theory/g1_tower/L10767_integer_cycle_bank_spread

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10767_integer_cycle_bank_spread/_proof|_proof]]: Author proof of L10767, with integrality and control scope explicit.

***

## Statement

Let d>=2048 and let positive integers m_i and K_i>=1 satisfy 2^K_i m_(i+1)=3^d m_i+1 cyclically. Put R=max(m_i)/min(m_i). Then R>3^d/(4d)^16 and ln(R)>d^2/(720 ln(d)), for every period. For the toll -1 on positive integer cycles, the corresponding bounds are R>3^d/[3(4d)^16] and ln(R)>d^2/(1440 ln(d)).

This rules out every construction whose logarithmic bank spread is only linear in depth, uniformly over the period. It does not bound the permitted spread of the target family from above.

**Dependency roles.** [[theory/g1_tower/L10762_unit_toll_exact_closure/_index|L10762 supplies the exact one-residue-class prefix constraint]]; [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 supplies the effective measure for the cycle's total clock]].

**Standing.** Proved, tier 0: an author-recorded argument, with deterministic exact counterexample checks. No independent whole-statement examination or Lean verification is claimed.

**How to verify.** Read [_proof.md](_proof.md), then run from the repository root `uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/periodic_structure/evidence/main.py`. The shared evidence page states its finite coverage; the computations do not certify the all-parameter theorem.

## Roadmap

The stated proof has no remaining mathematical gap. [[research/spine_potential/g1_tower_kill_l527/periodic_structure/_index|The periodic-construction sketch]] records the broader open supplier and the exact scope of this result.
