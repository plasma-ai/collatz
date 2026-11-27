---
name: theory/g0_cycles/nonlinear_supported_generation/L12422_variable_count_minimum_supplier
desc: "Four free affine identities supply a recurrent minimum dip for an infinite variable-count cyclic language."
tags: []
sources: []
id: "L12422"
statement: "Put P=1^4 2^4, Q=1^3 2^6 and R_r=P^r Q for r>=1, with powers denoting word repetition. Let X be a nontrivial positive ordinary odd Collatz cycle such that a rotation of a positive repetition of its exponent word parses as R_(r_1) R_1 ... R_(r_s) R_1, where s>=1 and every r_j>=1. The four literal substitutions in the proof, with boundary maps H_0=(8x-17)/9, H_1=8x-13 and H_2=(16x-67)/3, produce a closed nontrivial positive odd integer target having a state strictly below min(X). Therefore no globally least-minimum nontrivial ordinary cycle has this parse. No universal coverage, frozen support, original primitive-rank descent or maximum bound is asserted."
status: "proved"
tier: 0
depends_on: ["L9130"]
created: 2026-10-29T11:16:16Z
updated: 2026-10-29T11:19:00Z
---

# theory/g0_cycles/nonlinear_supported_generation/L12422_variable_count_minimum_supplier

[[theory/g0_cycles/nonlinear_supported_generation/_index|..]]

[[theory/g0_cycles/nonlinear_supported_generation/L12422_variable_count_minimum_supplier/_proof|_proof]]: Literal identities, all-count closure, and the minimum selector for L12422.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) gives the
all-count grammar and its minimum selector. There is no independent
whole-statement review or claim to L526.

**Dependency roles.** [[theory/g0_cycles/nonlinear_supported_generation/L9130_free_minimum_run_supplier/_proof|L9130 supplies free closed transfer and the least-minimum consumer]].
The four identities and the all-count minimum selector are proved here.

## How to verify

Read the proof and, from the repository root, run:

    uv run --no-sync python -O wiki/research/g0_cycles/nonlinear_supported_generation/minimum_suppliers/cyclic_selection/evidence/main.py --quick

The [[research/g0_cycles/nonlinear_supported_generation/minimum_suppliers/cyclic_selection/evidence/_index|evidence scope]]
separates exact identities and witnesses from finite searches and the
unbounded deductions in the proof.

## Roadmap

There is no open link at this restricted statement's scope. The
[[research/g0_cycles/nonlinear_supported_generation/minimum_suppliers/cyclic_selection/_index|actual-source selection problem]]
still needs coverage of arbitrary ordinary source words. The smaller target
may leave the source language, so this is a supplier to the global
least-minimum consumer, not an iteration confined to the language.
