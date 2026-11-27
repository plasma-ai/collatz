---
name: theory/models_computation/L9492_regular_bounded_odd_height
title: "Regular numeral sets at bounded odd height are finite"
desc: "Binary significands of a pumped mixed-radix lasso contradict a compact countable set forced by bounded odd height."
tags: []
sources: []
id: L9492
statement: "For the shortcut Collatz map halted at 1, let H_K be the positive integers reaching 1 with at most K odd steps. For every integer radix b>=2 that is not a power of 2, and every integer K>=0, each base-b regular subset of H_K is finite. Consequently, a nonnegative integer matrix readout in such a radix that is weakly decreasing on unit shortcut edges and drops by at least 1 on odd unit edges has finite unit sublevel sets."
status: proved
tier: 0
lean: Collatz.L9492.claim
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-11-10T01:57:08Z
---

# Regular numeral sets at bounded odd height are finite

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9492_regular_bounded_odd_height/_proof|_proof]]: Binary significands of a pumped mixed-radix lasso contradict a compact countable set forced by bounded odd height.

[[theory/models_computation/L9492_regular_bounded_odd_height/evidence/_index|evidence/]]: Literal integer identities and matrix inequalities calibrate the analytic argument.

***

**Statement.** For the shortcut Collatz map halted at 1, let H_K be the positive integers reaching 1 with at most K odd steps. For every integer radix b>=2 that is not a power of 2, and every integer K>=0, each base-b regular subset of H_K is finite. Consequently, a nonnegative integer matrix readout in such a radix that is weakly decreasing on unit shortcut edges and drops by at least 1 on odd unit edges has finite unit sublevel sets.

**Standing.** Author-recorded, tier 0. The [analytic proof](_proof.md) is complete as recorded; independent adversarial examination is absent. The declaration named in the `lean:` field, `Collatz.L9492.claim`, exists in the Lean corpus and passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no native_decide); it proves both the finiteness of base-b regular subsets of H_K and the matrix-readout consequence, with the readout stated for both digit orders. No `Fidelity.lean` pins and no independent whole-statement fidelity audit of that declaration are retained, and the tier stays 0. The [finite calibration](evidence/_index.md) checks identities and controls, not the infinite argument.

[[research/models_computation/base_six_costs/_index|The associated construction]] still seeks universal payment outside the excluded classes. No convergence or divergence conclusion is asserted.

## Roadmap

The finite-height statement and its matrix consequence are closed at author standing. The infinite-lasso argument does not assert finiteness for arbitrary sparse subsequences. Independent scrutiny should check the significand compactness, canonical pumping formula, and truncation of nonnegative integer registers.
