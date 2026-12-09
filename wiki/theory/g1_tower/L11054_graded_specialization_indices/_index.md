---
name: theory/g1_tower/L11054_graded_specialization_indices
desc: "Evaluation of the full integer polynomial kernel has an exact rank sequence but can retain odd index; a cheap inverse basis preserves the unpaid scalar contact problem."
tags: []
sources: []
id: L11054
statement: |
  Let A(u) be any integer polynomial matrix, K_L its kernel on tuples
  of coordinate degree at most L, and S_L={q(2):q in K_L}. With K_-1=0,
  the sequence 0 -> K_(L-1) --(u-2)--> K_L --evaluate2--> S_L -> 0
  is exact as abelian groups. It gives the rank difference, not saturation
  or a norm bound. If the Q(u)-kernel is one-dimensional and v(u) is
  its primitive integer polynomial generator, the entire Z[u]-kernel
  is Z[u]v(u). If evaluation preserves matrix rank, its evaluated image
  has index gcd_a(v_a(2)) in the scalar integer kernel. This index can
  be odd: the row [1+u+u^2,1+u^2+u^3+u^6] gives index7.
  Separately, for F(z)=1+sum_(i>=1)2^i z^S_i with integer exponents
  S_i>=ih, h>0,
  |[z^k]F^(-j)|<=2^j 6^(k/h) and |[z^k]F^j|<=(3/2)^j6^(k/h)
  for positive integers j. For n>=2 the polynomials z^a[F^(-j)]_<=n-2-a,
  0<=a<=n-2, form an integral unit triangular basis. Its inverse is
  multiplication by F^j modulo z^(n-1), so using every shift preserves
  the complete scalar contact kernel rather than selecting a nonroot class.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T02:20:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g1_tower/L11054_graded_specialization_indices

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L11054_graded_specialization_indices/_proof|_proof]]: Complete author proof and its exact scope.

***

**Standing.** Author-recorded, tier 0. No independent whole-statement review
or formal verification is claimed.

**Proof and scope.** [[theory/g1_tower/L11054_graded_specialization_indices/_proof|The proof record]] identifies the complete
argument and its exact limitations. Monic division by u-2 proves the exact sequence. Polynomial primitivity and Gauss divisibility give the rank-one generator and its complete specialization content. The inverse-series estimates use the disk of radius 6^(-1/h), where the absolute tail is at most 1/2. All shifts give inverse integral triangular matrices. The ten finite degree-four tests additionally distinguish the scalar coefficient index from the final original-polynomial image index; their table is not an all-order saturation or height theorem.

**Integrality and controls.** An eventual integer contradiction requires one
fixed positive ordinary source, a nonzero value, every coefficient and content
factor, and the same cofinal orders. A formal word or changing finite
realizers do not supply it. [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_source|The controls]] retain the
bounded nonliteral source, signed and quinary cycles, and the seed-seven root.

**How to verify.** Read the proof and the
[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/evidence/_index|portable evidence scope]]. From the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/evidence/main.py
```

Finite evidence checks the stated constructions; it supplies no cofinal
selected-height bound and no proof of L527.

## Roadmap

The stated exact rank sequence, odd-index retention, and inverse-basis properties are closed at author standing (tier 0; no independent review or Lean formalization). Discharging the unpaid scalar contact problem and obtaining a cofinal selected-height bound toward [[theory/spine_potential/L527_g1_tower_kill/_index|L527]] remain open.
