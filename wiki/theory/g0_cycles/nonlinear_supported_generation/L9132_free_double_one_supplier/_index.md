---
name: theory/g0_cycles/nonlinear_supported_generation/L9132_free_double_one_supplier
desc: "A commuting affine substitution descends in minimum for two-one runs preceded by at least three twos."
tags: []
sources: []
id: "L9132"
statement: "Let X be a nontrivial positive ordinary odd Collatz cycle whose cyclic exponent word is a concatenation of 2^a followed by 11, with arbitrary integers a>=3. The common map H(x)=(73x-161)/216 and targets 2^a 11 to 111 2^(a-3) 14 give a closed nontrivial positive odd integer cycle having an element strictly below min(X). Therefore no globally least-minimum nontrivial ordinary cycle has this parse. Short two-runs mixed into the source, variable one-run lengths, universal coverage and frozen target support are not included."
status: "proved"
tier: 0
depends_on: ["L9130"]
created: 2026-10-29T09:52:27Z
updated: 2026-10-29T11:19:00Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9132_free_double_one_supplier

[[theory/g0_cycles/nonlinear_supported_generation/_index|..]]

[[theory/g0_cycles/nonlinear_supported_generation/L9132_free_double_one_supplier/_proof|_proof]]: Free closed transfer, exact substitution and minimum dip for L9132.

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
The [[research/g0_cycles/nonlinear_supported_generation/minimum_suppliers/cyclic_selection/run_extensions|clock-ratio feasibility argument]]
excludes every nontrivial positive ordinary source in this language already:
each block has $A/n\ge8/5$, forcing a minimum at most 31, and those
ordinary odd starts reach 1. The conditional affine identities remain
valid, but this source language alone does not enlarge ordinary coverage.
The [[research/g0_cycles/nonlinear_supported_generation/minimum_suppliers/_index|source-conditioned selection sketch]] keeps arbitrary
ordinary cyclic coverage, support and the other descent consumers distinct.
