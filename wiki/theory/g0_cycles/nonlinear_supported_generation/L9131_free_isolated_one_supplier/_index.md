---
name: theory/g0_cycles/nonlinear_supported_generation/L9131_free_isolated_one_supplier
desc: "A commuting affine substitution descends in minimum for every binary cyclic source with isolated ones."
tags: []
sources: []
id: "L9131"
statement: "Let X be a nontrivial positive ordinary odd Collatz cycle whose exponent word contains a 1 and has every 1 isolated, hence has a cyclic parse into 2^a followed by 1 with a>=1. The common map H(x)=(11x-13)/18 with targets 21 to 12 and 2^a 1 to 11 2^(a-2) 3 for a>=2 gives a closed nontrivial positive odd integer target having an element strictly below min(X). Such a source cannot have globally least minimum among nontrivial ordinary cycles. No universal parse, target-language invariance or frozen-support claim is asserted."
status: "proved"
tier: 0
depends_on: ["L9130"]
created: 2026-10-29T09:52:27Z
updated: 2026-10-29T09:52:27Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9131_free_isolated_one_supplier

[[theory/g0_cycles/nonlinear_supported_generation/_index|..]]

[[theory/g0_cycles/nonlinear_supported_generation/L9131_free_isolated_one_supplier/_proof|_proof]]: Free closed transfer, exact substitution and minimum dip for L9131.

***

**Dependency roles.** [[theory/g0_cycles/nonlinear_supported_generation/L9130_free_minimum_run_supplier/_index|L9130 supplies the free closed-transfer and least-minimum consumer arguments]]; the new commuting identity supplies this language.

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
