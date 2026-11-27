---
name: theory/g0_cycles/L2955_affine_context_lattice
desc: "A forcing-augmented affine lattice reaches the exact ordinary-context ceiling with every index charged."
tags: []
sources: []
id: L2955
statement: >-
  For a residue class r+Delta*Z with Delta>0, the rational affine functions integral on the class are exactly t+s*(m-r)/Delta with s,t integers. On a nonempty compact real interval J, two linearly independent such functions both have absolute value strictly below one everywhere on J if and only if J contains no point of the class. For the literal 98-step window [-10,88] about phase 252 of the retained 306-exponent word, the two L2952 normalized forms Z1,Z2 have optimal strict common height endpoint H*=637282570953597729454471849913950184935/18490347199815764475210615016122841 in their integer span. Adjoining the unit forcing constant gives index two in the full affine integer-valued lattice and the pair F=(m-r)/(Delta/2), F+1, where r=3639550989010292687592927908168966960575 and Delta=9811197990387937172387112887811758358528. This pair excludes every ordinary designated value 1<=m<r; m=r is an ordinary strict-minimum realization of the same open window. No uniform closed-source context or height coverage is asserted.
status: proved
tier: 0
depends_on: [L2952]
created: 2026-10-27T16:20:00Z
updated: 2026-10-27T16:35:26Z
---

# theory/g0_cycles/L2955_affine_context_lattice

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2955_affine_context_lattice/_proof|_proof]]: A forcing-augmented affine lattice reaches the exact ordinary-context ceiling with every index charged.

***

**Standing.** Author-recorded, tier 0. No independent verification or
formalization is claimed. The statement has the hypotheses and scope in
[the proof](_proof.md); it does not prove or refute L526.

**Dependency role.** [[theory/g0_cycles/L2952_two_sided_context_certificates/_index|L2952]] supplies exactly the integrality and affine coefficients of the two specified input forms; the lattice argument retains their full index.

## How to verify

Read the proof and run the [[research/g0_cycles/cyclic_lag_minors/closed_context_repairs/evidence/_index|shared exact evidence]]
from the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/cyclic_lag_minors/closed_context_repairs/evidence/main.py
```

The evidence reconstructs the finite witnesses and indices; the general
identities use the written argument. No cached output is a premise.

## Roadmap

The stated scoped result is complete at author standing. The
[[research/g0_cycles/cyclic_lag_minors/closed_context_repairs/_index|closed-source context and height cover]] remains open.
