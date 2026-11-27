---
name: theory/g1_tower/L10763_balanced_unit_toll_denominator
desc: |
  Primitive balanced exponent words have no numerator cancellation, with complete three/five control classifications.
tags: []
sources: []
id: L10763
statement: |
  Let Q>=3 be odd, N>=t>=1, and w_i=floor((i+1)N/t)-floor(iN/t). Set g=gcd(N,t), N0=N/g, t0=t/g. The rational periodic point of w, for either unit toll, has reduced denominator |2^N0-Q^t0|. Consequently for Q=3^d and toll +1 the only positive integer balanced cycle is d=1, word (2), bank 1; for toll -1 the primitive possibilities are d=1, word (1), bank 1; d=1, word (1,2), banks (5,7); and d=2, word (3), bank 1. Rotations and repetitions are allowed. For Q=5^d and toll +1 there are none.
status: proved
tier: 0
depends_on: [L10762]
created: 2026-10-28T21:43:06Z
updated: 2026-10-28T21:43:06Z
---

# theory/g1_tower/L10763_balanced_unit_toll_denominator

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10763_balanced_unit_toll_denominator/_proof|_proof]]: Author proof of L10763, with integrality and control scope explicit.

***

## Statement

Let Q>=3 be odd, N>=t>=1, and w_i=floor((i+1)N/t)-floor(iN/t). Set g=gcd(N,t), N0=N/g, t0=t/g. The rational periodic point of w, for either unit toll, has reduced denominator |2^N0-Q^t0|. Consequently for Q=3^d and toll +1 the only positive integer balanced cycle is d=1, word (2), bank 1; for toll -1 the primitive possibilities are d=1, word (1), bank 1; d=1, word (1,2), banks (5,7); and d=2, word (3), bank 1. Rotations and repetitions are allowed. For Q=5^d and toll +1 there are none.

This excludes the entire balanced growing-period family, without an irrationality-measure premise. Local perturbations require a separate argument.

**Dependency roles.** [[theory/g1_tower/L10762_unit_toll_exact_closure/_index|L10762 supplies rotation invariance and the integral closure criterion]].

**Standing.** Proved, tier 0: an author-recorded argument, with deterministic exact counterexample checks. No independent whole-statement examination or Lean verification is claimed.

**How to verify.** Read [_proof.md](_proof.md), then run from the repository root `uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/periodic_structure/evidence/main.py`. The shared evidence page states its finite coverage; the computations do not certify the all-parameter theorem.

## Roadmap

The stated proof has no remaining mathematical gap. [[research/spine_potential/g1_tower_kill_l527/periodic_structure/_index|The periodic-construction sketch]] records the broader open supplier and the exact scope of this result.
