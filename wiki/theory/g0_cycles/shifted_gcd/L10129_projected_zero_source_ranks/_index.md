---
name: theory/g0_cycles/shifted_gcd/L10129_projected_zero_source_ranks
title: "L10129: Polynomial ranks after projecting finer zero sources"
desc: "Forgetting the fine radius still leaves unbounded ordinary sources on every fixed coarse edge, forcing every such polynomial rank to be constant."
tags: []
sources: []
id: "L10129"
statement: "For the binary common-coast map of L10120, fix a radius j. On each radius-j extension edge, project the least ordinary CRT representatives of all radius-J windows extending it, for every J>=j+1. These projected sources are unbounded on every edge, even after any additional fixed finite compatible physical lookahead is prescribed. If a real polynomial is assigned to each radius-j context and is nonincreasing along every sufficiently large such projected edge, all assigned polynomials are the same constant. This does not assert reachability from zero in the full fine-radius graph or from zero at radius j. The full zero-source graphs at radii zero through five have no outgoing nonnegative integral edge."
status: "proved"
tier: 0
depends_on: ["L10120", "L10124", "L10126"]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T18:36:03Z
---

# L10129: Polynomial ranks after projecting finer zero sources

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L10129_projected_zero_source_ranks/_proof|_proof]]: Forgetting the fine radius still leaves unbounded ordinary sources on every fixed coarse edge, forcing every such polynomial rank to be constant.

[[theory/g0_cycles/shifted_gcd/L10129_projected_zero_source_ranks/evidence/_index|evidence/]]: The checker enumerates all zero sources through radius five, tests every coarse edge at seven specified pairs of radii, and verifies the physical source congruence and exact carry equation. Expected runtime: about ten seconds.

***

The [proof](_proof.md) gives the argument and its exact scope.
The [executable evidence](evidence/_index.md) checks its finite numerical obligations.

**Dependency roles.** The [[theory/g0_cycles/shifted_gcd/L10120_common_coast_normal_form/_index|normal form]] restores physical ordinary source rows; [[theory/g0_cycles/shifted_gcd/L10124_common_coast_phase_packing/_index|two-sided CRT contexts]] supply the least representatives; [[theory/g0_cycles/shifted_gcd/L10126_common_coast_polynomial_ranks/_index|complete high rational cycles containing every fixed context]] force equality of the eventual polynomial signs.

**Standing.** Author-recorded, tier 0. No independent examination or
formal verification is asserted. This result does not settle the rational
shifted-gcd bound or the unbounded ordinary closing problem.

## Roadmap

The stated result is established at this standing. The
[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/zero_exit_returns|complete closing problem and remaining repairs]]
retain their unresolved obligations.
