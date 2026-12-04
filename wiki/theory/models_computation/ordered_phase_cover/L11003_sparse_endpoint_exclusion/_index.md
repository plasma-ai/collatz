---
name: theory/models_computation/ordered_phase_cover/L11003_sparse_endpoint_exclusion
desc: "Sparse endpoint compression excludes every two-run binary lift set, with a qualified published bound for the infinite tail."
tags: []
sources: []
id: L11003
statement: |
  Let r>=2, r<A<2r, gcd(r,A)=1 and D=2^A-3^r>0. For a subset
  J of {1,...,A-r-1}, let b_j=floor((j+1)A/r)-floor(jA/r),
  k_j=1_J(Aj mod r), and a_j=b_j+k_j-k_{j+1} cyclically.
  If J has m>=1 maximal nonempty intervals, its signed endpoint polynomial
  has n=2m+1 terms. Let G be their largest cyclic gap in temporal coordinates
  j=A^{-1}q mod r. If 3^G>1046*n*r^(133/10), then D does not divide the
  original cyclic numerator C_0. In particular this nondivisibility holds
  for every J with exactly two maximal intervals, at every period.
  The infinite bound consumes the published-source-qualified measure L328.
status: proved
tier: 0
depends_on: ["L10996", "L328"]
created: 2026-10-29T01:37:55Z
updated: 2026-10-29T01:46:18Z
---

# theory/models_computation/ordered_phase_cover/L11003_sparse_endpoint_exclusion

[[theory/models_computation/ordered_phase_cover/_index|..]]

[[theory/models_computation/ordered_phase_cover/L11003_sparse_endpoint_exclusion/_proof|_proof]]: Proof with full original conductor, exact hypotheses and control scope.

***

Let r>=2, r<A<2r, gcd(r,A)=1 and D=2^A-3^r>0. For a subset
J of {1,...,A-r-1}, let b_j=floor((j+1)A/r)-floor(jA/r),
k_j=1_J(Aj mod r), and a_j=b_j+k_j-k_{j+1} cyclically.
If J has m>=1 maximal nonempty intervals, its signed endpoint polynomial
has n=2m+1 terms. Let G be their largest cyclic gap in temporal coordinates
j=A^{-1}q mod r. If 3^G>1046*n*r^(133/10), then D does not divide the
original cyclic numerator C_0. In particular this nondivisibility holds
for every J with exactly two maximal intervals, at every period.
The infinite bound consumes the published-source-qualified measure L328.

**Standing:** proved, tier 0 (author-recorded). No independent examination
or kernel construction is claimed. Published-source qualifications in the
proof remain part of this warrant.

**Significance:** Sparse endpoint compression excludes every two-run binary lift set, with a qualified published bound for the infinite tail.

**Dependency roles.** [[theory/models_computation/ordered_phase_cover/L10996_band_three_lift_sets/_index|L10996]] supplies the weighted band word and its full-conductor endpoint congruence; [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]] supplies the qualified effective logarithmic bound.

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
