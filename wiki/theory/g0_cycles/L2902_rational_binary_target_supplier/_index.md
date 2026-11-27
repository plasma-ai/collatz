---
name: theory/g0_cycles/L2902_rational_binary_target_supplier
desc: "A complete forcing-59 graph refutes universal smaller binary targets even when all rational source states exceed three."
tags: []
sources: []
id: L2902
statement: |
  Every primitive positive rational 3x+1 cycle whose accelerated exponents
  are positive integers, whose states all exceed 3 and which has an exponent
  greater than 2 admits a nontrivial positive rational 3x+1 cycle with all
  accelerated exponents in {1,2}, reduced state denominators dividing the
  source's reduced denominator q, and strictly smaller largest state.
status: refuted
tier: 0
depends_on: []
created: 2026-10-26T06:06:41Z
updated: 2026-10-26T06:06:41Z
---

# theory/g0_cycles/L2902_rational_binary_target_supplier

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2902_rational_binary_target_supplier/_refutation|_refutation]]: A literal source and a complete graph rank rule out every smaller nontrivial binary target of admissible denominator.

***

The [refutation](_refutation.md) uses the primitive rational cycle
(217,355,281,451,353,559)/59, with exponents (1,2,1,2,1,3).
Every possible smaller target whose denominator divides 59 lies in one
explicit 279-vertex graph. Its binary subgraph has only the trivial cycle.
There is no target-period cutoff.

**Standing.** Author-recorded refutation, tier 0. The counterexample is
rational, so it leaves integer-specific binary reduction and
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]] open.
The [[research/g0_cycles/changing_mass_trace/binary_targets|binary reduction sketch]] retains the
failed fixed-cell repair and the exact integer-core equations.

**Verification.** Run `uv run --no-sync python -O wiki/research/g0_cycles/changing_mass_trace/evidence/main.py` and read the finite-graph bridge
in the refutation. The [[research/g0_cycles/changing_mass_trace/evidence/_index|shared evidence]] verifies
every source edge and all 279 target vertices by a rank certificate and a
separate functional-graph traversal.

## Roadmap

The stated rational supplier is false. A replacement must use full integer
membership beyond denominator preservation; no such construction is supplied
by this counterexample.
