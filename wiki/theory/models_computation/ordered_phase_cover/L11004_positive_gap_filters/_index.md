---
name: theory/models_computation/ordered_phase_cover/L11004_positive_gap_filters
desc: "Positive twisted phase gaps prove nonvanishing for every nonzero nonnegative cumulative filter; size remains a separate obligation."
tags: []
sources: []
id: L11004
statement: |
  Let a positive rational 3x+1 word have r>=2, r<A<2r,
  gcd(r,A)=1, D>0 and actual minimum-anchored dyadic phases U_q in
  strict increasing order U_0<...<U_(r-1)<2U_0, with temporal coordinate
  q=Aj mod r and transformed original input P_q=2^(-k_q).
  In Q[Y]/(Y^r-1/2), let R be nonzero with nonnegative dyadic
  coefficients, Q=(1-Y)R, H=PQ and V=((1-Y)U)R. For any containing
  temporal arc [s,s+ell], 0<=ell<=r-1, the exact compression N satisfies
  3^(r-1-ell)N=D*V_(As mod r)>0. After dyadic clearing, D|C_0
  implies D|N. If the integer H has l1 norm B and temporal complement
  G=r-ell with 3^G>1046*B*r^(133/10), then D does not divide C_0.
  The size criterion consumes the qualified published bound L328.
status: proved
tier: 0
depends_on: ["L10995", "L10999", "L328"]
created: 2026-10-29T01:37:55Z
updated: 2026-10-29T01:46:18Z
---

# theory/models_computation/ordered_phase_cover/L11004_positive_gap_filters

[[theory/models_computation/ordered_phase_cover/_index|..]]

[[theory/models_computation/ordered_phase_cover/L11004_positive_gap_filters/_proof|_proof]]: Proof with full original conductor, exact hypotheses and control scope.

***

Let a positive rational 3x+1 word have r>=2, r<A<2r,
gcd(r,A)=1, D>0 and actual minimum-anchored dyadic phases U_q in
strict increasing order U_0<...<U_(r-1)<2U_0, with temporal coordinate
q=Aj mod r and transformed original input P_q=2^(-k_q).
In Q[Y]/(Y^r-1/2), let R be nonzero with nonnegative dyadic
coefficients, Q=(1-Y)R, H=PQ and V=((1-Y)U)R. For any containing
temporal arc [s,s+ell], 0<=ell<=r-1, the exact compression N satisfies
3^(r-1-ell)N=D*V_(As mod r)>0. After dyadic clearing, D|C_0
implies D|N. If the integer H has l1 norm B and temporal complement
G=r-ell with 3^G>1046*B*r^(133/10), then D does not divide C_0.
The size criterion consumes the qualified published bound L328.

**Standing:** proved, tier 0 (author-recorded). No independent examination
or kernel construction is claimed. Published-source qualifications in the
proof remain part of this warrant.

**Significance:** Positive twisted phase gaps prove nonvanishing for every nonzero nonnegative cumulative filter; size remains a separate obligation.

**Dependency roles.** [[theory/models_computation/ordered_phase_cover/L10995_dyadic_successor_cover/_index|L10995]] supplies the actual ordered coordinates and their transformed input; [[theory/models_computation/ordered_phase_cover/L10999_coupled_conductor_filters/_index|L10999]] supplies the original full-conductor evaluation; [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]] supplies the qualified size bound.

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
