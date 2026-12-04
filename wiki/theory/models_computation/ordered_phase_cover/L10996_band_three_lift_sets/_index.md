---
name: theory/models_computation/ordered_phase_cover/L10996_band_three_lift_sets
desc: Ordinary cycles of range at most three are exact weighted subsets; rational realizations require unboundedly many original-rank pieces.
tags: []
sources: []
id: L10996
statement: |
  For a primitive positive odd integer 3x+1 cycle with h>2 and M<=3h+1,
  put t=A-r. Then gcd(r,A)=1, r<A<2r, and at the minimum its exact word is
  a_j=b_j+1_J(Aj mod r)-1_J(A(j+1) mod r), where
  b_j=floor((j+1)A/r)-floor(jA/r) and J is a subset of {1,...,t-1}.
  These native letters lie in {1,2,3}. With T_j=3^{r-1-j}2^{floor(jA/r)},
  C_0=sum T_j-(1/2)sum_{Aj mod r in J}T_j. If sr+vA=1 and
  Y=(2^s3^v)^{-1} modulo D, then
  F_J=1+(Y-1)sum_{q in J}Y^q has gcd(D,F_J)=gcd(D,C_0).
  For every coprime cell 0<A-r log_2(3)<1/r, every such J gives a
  positive rational profile with exactly these ranks and labels and M<3h+1.
  Among positive rational profiles with M<3h, the number of maximal
  constant-letter original-rank intervals on which the successor is a
  translation is unbounded.
status: proved
tier: 0
depends_on: ["L10995"]
created: 2026-10-28T23:00:00Z
updated: 2026-10-28T23:17:48Z
---

# theory/models_computation/ordered_phase_cover/L10996_band_three_lift_sets

[[theory/models_computation/ordered_phase_cover/_index|..]]

[[theory/models_computation/ordered_phase_cover/L10996_band_three_lift_sets/_proof|_proof]]: Proof with exact scope, original-unit arithmetic, and control checks.

***

For a primitive positive odd integer 3x+1 cycle with h>2 and M<=3h+1,
put t=A-r. Then gcd(r,A)=1, r<A<2r, and at the minimum its exact word is
a_j=b_j+1_J(Aj mod r)-1_J(A(j+1) mod r), where
b_j=floor((j+1)A/r)-floor(jA/r) and J is a subset of {1,...,t-1}.
These native letters lie in {1,2,3}. With T_j=3^{r-1-j}2^{floor(jA/r)},
C_0=sum T_j-(1/2)sum_{Aj mod r in J}T_j. If sr+vA=1 and
Y=(2^s3^v)^{-1} modulo D, then
F_J=1+(Y-1)sum_{q in J}Y^q has gcd(D,F_J)=gcd(D,C_0).
For every coprime cell 0<A-r log_2(3)<1/r, every such J gives a
positive rational profile with exactly these ranks and labels and M<3h+1.
Among positive rational profiles with M<3h, the number of maximal
constant-letter original-rank intervals on which the successor is a
translation is unbounded.

**Standing:** proved, tier 0 (author-recorded). No independent examination
or kernel construction is claimed. Any published-source qualification in the
proof remains part of this warrant.

**Significance:** Ordinary cycles of range at most three are exact weighted subsets; rational realizations require unboundedly many original-rank pieces.

The [proof](_proof.md) states the hypotheses and limitations. Reproduce the
finite checks from the repository root with
`uv run --no-sync python wiki/research/models_computation/ordered_phase_cover/evidence/main.py`.
The [[research/models_computation/ordered_phase_cover/evidence/_index|shared evidence]] specifies its full and quick scopes.

## Roadmap

The stated result is closed at author level. The
[[research/models_computation/ordered_phase_cover/sketch|complete cycle-exclusion sketch]] distinguishes this result from
its missing all-source arithmetic consumer.
