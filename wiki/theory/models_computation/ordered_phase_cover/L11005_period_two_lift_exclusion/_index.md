---
name: theory/models_computation/ordered_phase_cover/L11005_period_two_lift_exclusion
desc: "Entire odd-rank and even-rank lift patterns are excluded, even when their number of lift runs grows linearly with the period."
tags: []
sources: []
id: L11005
statement: |
  Let r>=2, r<A<7r/4, gcd(r,A)=1 and D=2^A-3^r>0. Set
  t=A-r and let J be either all odd or all even ranks in {1,...,t-1}.
  For the complete native word a_j=b_j+1_J(Aj mod r)-1_J(A(j+1) mod r),
  b_j=floor((j+1)A/r)-floor(jA/r), D does not divide its original
  cyclic numerator C_0. Thus no nonterminal positive ordinary source
  with M<=3h+1 has either of these lift patterns. The infinite tail
  consumes the published-source-qualified measure L328.
status: proved
tier: 0
depends_on: ["L10996", "L11003"]
created: 2026-10-29T01:37:55Z
updated: 2026-10-29T01:46:18Z
---

# theory/models_computation/ordered_phase_cover/L11005_period_two_lift_exclusion

[[theory/models_computation/ordered_phase_cover/_index|..]]

[[theory/models_computation/ordered_phase_cover/L11005_period_two_lift_exclusion/_proof|_proof]]: Proof with full original conductor, exact hypotheses and control scope.

***

Let r>=2, r<A<7r/4, gcd(r,A)=1 and D=2^A-3^r>0. Set
t=A-r and let J be either all odd or all even ranks in {1,...,t-1}.
For the complete native word a_j=b_j+1_J(Aj mod r)-1_J(A(j+1) mod r),
b_j=floor((j+1)A/r)-floor(jA/r), D does not divide its original
cyclic numerator C_0. Thus no nonterminal positive ordinary source
with M<=3h+1 has either of these lift patterns. The infinite tail
consumes the published-source-qualified measure L328.

**Standing:** proved, tier 0 (author-recorded). No independent examination
or kernel construction is claimed. Published-source qualifications in the
proof remain part of this warrant.

**Significance:** Entire odd-rank and even-rank lift patterns are excluded, even when their number of lift runs grows linearly with the period.

**Dependency roles.** [[theory/models_computation/ordered_phase_cover/L10996_band_three_lift_sets/_index|L10996]] supplies the exact band lift polynomial and native word; [[theory/models_computation/ordered_phase_cover/L11003_sparse_endpoint_exclusion/_index|L11003]] supplies the five-term size comparison and its qualified infinite tail.

The [proof](_proof.md) gives the argument and its exact limits. The
[[research/models_computation/ordered_phase_cover/evidence/_index|shared exact replay]] retains the complete words,
all required integer vectors, the finite reductions and native controls.
Run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/ordered_phase_cover/evidence/main.py
```

## Roadmap

The stated result is closed at author level. The
[[research/models_computation/ordered_phase_cover/sketch|complete cycle-exclusion sketch]] keeps the uniform
filter-existence, all-height and ordinary-unit descent obligations open.
