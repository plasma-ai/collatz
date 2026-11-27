---
name: theory/spine_potential/paid_excursion/L9004_primitive_predecessor_cylinder_mass
desc: "Primitive inverse cylinders have total mass at most 7/12, without an integer-height conclusion."
tags: []
sources: []
id: L9004
statement: |
  For native-three primitive words as defined in L9003, let o_W count
  odd letters and rho=sum_W 3^(-o_W). Then rho<=7/12. Every
  primitive endpoint cylinder is a ternary unit class. The union of
  primitive endpoint cylinders equals the union from all nonempty live
  words and leaves ternary-unit Haar measure at least 1/12 uncovered.
  The union of endpoint cylinders of N concatenated primitive words
  has Haar measure at most rho^N for every positive integer N.
status: proved
tier: 0
depends_on: [L9003]
created: 2026-10-28T07:13:00Z
updated: 2026-10-28T07:43:22Z
---

# theory/spine_potential/paid_excursion/L9004_primitive_predecessor_cylinder_mass

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L9004_primitive_predecessor_cylinder_mass/_proof|_proof]]: Proof of L9004.

***

**Dependency role.** [[theory/spine_potential/paid_excursion/L9003_primitive_predecessor_rank/_index|L9003 supplies the primitive-word convention]].
The mass bound refutes full ternary-unit coverage by live predecessors.
It does not establish [[theory/spine_potential/paid_excursion/L9005_primitive_rank_height_price/_index|the endpoint-height price]]; every
integer count still owes the complete lattice boundary.

## Verification

Author-recorded proof, with the dependencies stated below; no independent
verification tier or whole-target conclusion beyond the stated implication
is asserted. Read [the argument](_proof.md). The
[[research/spine_potential/paid_excursion/primitive_rank/evidence/_index|exact evidence]] checks the retained finite
objects, comparisons and native controls, not unproved infinite statements.
From the repository root run
`uv run --no-sync python -O wiki/research/spine_potential/paid_excursion/primitive_rank/evidence/main.py`.
The optional `--quick` reduces only the rank and cylinder-cover ranges.

## Roadmap

The stated proposition has no open proof obligation at author standing. The [[research/spine_potential/paid_excursion/primitive_rank/_index|rank route]] retains its open integer-height supplier.
