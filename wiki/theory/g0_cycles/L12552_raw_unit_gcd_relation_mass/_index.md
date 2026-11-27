---
name: theory/g0_cycles/L12552_raw_unit_gcd_relation_mass
desc: "A unit-gcd native source has no nonzero raw relation of positive or negative coefficient mass below five."
tags: []
sources: []
id: L12552
statement: |
  Let e be the primitive exponent word of a positive integer 3x+c cycle,
  K>=2, D=2^A-3^K>0, rho=sum_i 3^(K-1-i)*2^(sum_{j<i}e_j), and
  G=gcd(D,rho)=1. Use its least positive integral forcing c=D and phases
  x_i=rho(rotation_i(e)). Let M have rows (Mx)_i=2^e_i x_(i+1)-3x_i.
  Every nonzero integer relation epsilon dot x=0 has an integral dual
  z=(M^T)^(-1)epsilon with sum z_i=0. The positive coefficient mass
  sum max(epsilon_i,0) and negative mass sum max(-epsilon_i,0) are each
  at least five. No nonzero relation has all |epsilon_i|<=1, and sums
  of multisets of each fixed size at most four are injective. Five is
  sharp: the native c=5 cycle (19,31,49), word (1,1,3), satisfies
  3*19+2*49=5*31. Ordinary sources have G=D instead, so this theorem
  does not assert their dual integrality or dissociation.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T20:48:16Z
updated: 2026-10-29T20:48:16Z
---

# theory/g0_cycles/L12552_raw_unit_gcd_relation_mass

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L12552_raw_unit_gcd_relation_mass/_proof|_proof]]: Complete author argument and qualifications for L12552.

***

**Standing.** Author-recorded, tier 0. The retained argument and exact computations have not received independent review.

The [_proof.md](_proof.md) gives the complete argument at the stated scope.



The [[research/g0_cycles/source_context_carries/_index|context-carry sketch]] explains the use of this auxiliary result and the remaining ordinary selection gap.

**How to verify.** Read the proof and run the full exact evidence:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/source_context_carries/evidence/main.py
```

## Roadmap

This result supplies its stated auxiliary conclusion. Useful ordinary carry selection and L526 remain open.
