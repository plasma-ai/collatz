---
name: theory/g0_cycles/nonlinear_supported_generation/L9130_free_minimum_run_supplier
desc: "A free literal substitution gives a smaller-minimum ordinary target on four-two runs with one to six ones."
tags: []
sources: []
id: "L9130"
statement: "Let X be a nontrivial positive ordinary odd Collatz cycle whose cyclic exponent word is a concatenation of 2222 followed by t ones, where 1<=t<=6. The affine map H(x)=(121x+7)/384 and the six target words listed in the proof give a closed nontrivial positive odd integer cycle having an element strictly below min(X). Consequently no nontrivial positive ordinary cycle with globally least minimum has this cyclic parse. No universal parse, frozen target support, primitive-rank descent or maximum bound is asserted."
status: "proved"
tier: 0
depends_on: []
created: 2026-10-29T09:52:27Z
updated: 2026-10-29T09:52:27Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9130_free_minimum_run_supplier

[[theory/g0_cycles/nonlinear_supported_generation/_index|..]]

[[theory/g0_cycles/nonlinear_supported_generation/L9130_free_minimum_run_supplier/_proof|_proof]]: Free closed transfer, exact substitution and minimum dip for L9130.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) has no
independent whole-statement review. This is a restricted supplier, not L526.

## How to verify

Read the proof and run from the repository root:

    uv run --no-sync python -O wiki/research/g0_cycles/nonlinear_supported_generation/minimum_suppliers/evidence/main.py --quick

The [[research/g0_cycles/nonlinear_supported_generation/minimum_suppliers/evidence/_index|evidence scope]] states what is checked and
which unbounded deductions use the written proof.

## Roadmap

The stated supplier has no open mathematical link at its stated scope.
The [[research/g0_cycles/nonlinear_supported_generation/minimum_suppliers/_index|source-conditioned selection sketch]] keeps arbitrary
ordinary cyclic coverage, support and the other descent consumers distinct.
