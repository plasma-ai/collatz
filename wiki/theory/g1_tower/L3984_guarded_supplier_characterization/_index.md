---
name: theory/g1_tower/L3984_guarded_supplier_characterization
desc: "Guarded suppliers characterize exclusion of a positive integer source; full gcd division is charged exactly."
tags: []
sources: []
id: L3984
statement: |
  For xi in Z_2, there exists a sequence of nonzero polynomials P_n in Z[X],
  none with a positive integer root, such that for every fixed B>=1,
  v2(P_n(xi))-log2||P_n||_1-deg(P_n)log2 B tends to infinity,
  with v2(0)=infinity, if and only if xi is not a positive integer.
  The suppliers can be chosen primitive and of degree one. If xi is
  irrational they can also have nonzero source values and a nonzero
  constant residue class modulo three. A reduced congruence-lattice basis
  need not consist of ambient primitive coefficient vectors.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T05:13:09Z
updated: 2026-10-29T05:27:10Z
---

# theory/g1_tower/L3984_guarded_supplier_characterization

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3984_guarded_supplier_characterization/_proof|_proof]]: Guarded suppliers characterize exclusion of a positive integer source; full gcd division is charged exactly.

[[theory/g1_tower/L3984_guarded_supplier_characterization/evidence/_index|evidence/]]: Check the nonprimitive reduced lattice basis and its modular guard; under one second. --quick has the same finite coverage.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) states the
scope and remaining limitations. No independent review or solution of
L527 is asserted.

The proof is elementary and self-contained. L3979 is a related fixed-image
criterion with an actual-nonzero-value requirement, rather than a premise here.

The [executable evidence](evidence/_index.md) checks the stated finite
instances; the quantified theorem follows from the written argument.

## Roadmap

The stated result has no open proof step. The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/bounded_defect_lift/source_arithmetic/supplier_and_derivative_repairs|source-arithmetic repairs]]
retain the separate cofinal content, specialized-value, and arbitrary-H1 gaps.
