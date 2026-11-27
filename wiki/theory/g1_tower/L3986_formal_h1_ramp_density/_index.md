---
name: theory/g1_tower/L3986_formal_h1_ramp_density
desc: "A recurrent formal H1 and DIV* word has odd density two thirds, without an asserted integer realizer."
tags: []
sources: []
id: L3986
statement: |
  For the infinite parity word formed by blocks 1^(2n)0^n, n>=1,
  the pd offsets in block n>=2 are exactly 0 through floor((6n-6)/5)
  under B_t=3d_t-2t and pd(t) iff B_t>=B_u for all u>=t. Their depths
  are at least (4n+6)/5. Thus pd recurs and the word satisfies H1.
  Its odd density tends to 2/3 and its positional multiplier P_N tends
  to infinity, hence it satisfies DIV*. No positive integer realization
  is asserted; this is a counterexample only to stronger formal H1
  odd-density bounds such as 37/50.
status: proved
tier: 0
depends_on: [L601]
created: 2026-10-29T05:13:09Z
updated: 2026-10-29T05:27:10Z
---

# theory/g1_tower/L3986_formal_h1_ramp_density

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3986_formal_h1_ramp_density/_proof|_proof]]: A recurrent formal H1 and DIV* word has odd density two thirds, without an asserted integer realizer.

[[theory/g1_tower/L3986_formal_h1_ramp_density/evidence/_index|evidence/]]: Check all pd offsets and depth bounds in blocks 2 through 100; under one second. --quick has the same coverage.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) states the
scope and remaining limitations. No independent review or solution of
L527 is asserted.

**Dependency roles.** [[theory/g1_tower/L601_tape_infinitude_form/_index|L601 fixes the positional pd, H1 and DIV* conventions]].

The [executable evidence](evidence/_index.md) checks the stated finite
instances; the quantified theorem follows from the written argument.

## Roadmap

The stated result has no open proof step. The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/bounded_defect_lift/source_arithmetic/supplier_and_derivative_repairs|source-arithmetic repairs]]
retain the separate cofinal content, specialized-value, and arbitrary-H1 gaps.
