---
name: theory/g1_tower/L10764_paired_doubling_cofactor_obstruction
desc: |
  Paired complementary doubling cannot close nonidentical equal-clock seeds after two levels.
tags: []
sources: []
id: L10764
statement: |
  Let Q>=3 be odd and let distinct positive-letter words A,B have the same length u and sum n. Define U0=A,V0=B and U_(r+1)=U_r V_r, V_(r+1)=V_r U_r. For every r>=2 neither rational periodic point of U_r or V_r is integral, for either unit toll. The assertion is uniform in Q,u,n and the seeds. If A=B, the substitution only repeats A.
status: proved
tier: 0
depends_on: [L10762]
created: 2026-10-28T21:43:06Z
updated: 2026-10-28T21:43:06Z
---

# theory/g1_tower/L10764_paired_doubling_cofactor_obstruction

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10764_paired_doubling_cofactor_obstruction/_proof|_proof]]: Author proof of L10764, with integrality and control scope explicit.

***

## Statement

Let Q>=3 be odd and let distinct positive-letter words A,B have the same length u and sum n. Define U0=A,V0=B and U_(r+1)=U_r V_r, V_(r+1)=V_r U_r. For every r>=2 neither rational periodic point of U_r or V_r is integral, for either unit toll. The assertion is uniform in Q,u,n and the seeds. If A=B, the substitution only repeats A.

This is a uniform obstruction to one growing-period substitution, not an obstruction to all repunit cancellation. Nonperiodic cancellation at the first level does occur.

**Dependency roles.** [[theory/g1_tower/L10762_unit_toll_exact_closure/_index|L10762 supplies the block composition and closure formulas]].

**Standing.** Proved, tier 0: an author-recorded argument, with deterministic exact counterexample checks. No independent whole-statement examination or Lean verification is claimed.

**How to verify.** Read [_proof.md](_proof.md), then run from the repository root `uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/periodic_structure/evidence/main.py`. The shared evidence page states its finite coverage; the computations do not certify the all-parameter theorem.

## Roadmap

The stated proof has no remaining mathematical gap. [[research/spine_potential/g1_tower_kill_l527/periodic_structure/_index|The periodic-construction sketch]] records the broader open supplier and the exact scope of this result.
