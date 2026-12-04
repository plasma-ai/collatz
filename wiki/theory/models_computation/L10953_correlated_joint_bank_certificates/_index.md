---
name: theory/models_computation/L10953_correlated_joint_bank_certificates
title: "Exact certificates for joint correlated-reader tests"
desc: "Six scoped separators, a 405-row natural fit with ordinary counterexamples, and exact selected-bank certificates on 1294 literal rows."
tags: []
sources: []
id: L10953
statement: "On the exact 405-row and 1294-row ordinary-source tests defined in the proof, the named 68-column signed-statistic cone, 1190-column binary arithmetic-product cone and 4692-column two-radix arithmetic-product cone each have the retained exact nonnegative separating dual. A retained 14-term natural combination pays all 889 swap rows. In the specified 511-body branching arithmetic-product family a 264-term natural combination pays all 405 calibration rows but fails 458 of the 889 swap rows and 591 fresh unit edges below 4096, including 425->319. The retained 295-,400-,500-row fits and 726-,1026-column duals have precisely the finite scopes and full-bank escapes in the proof; no decision for the entire 1294-row branching cone is asserted."
status: proved
tier: 0
depends_on: ["L10952", "L10951"]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T02:33:44Z
---

# Exact certificates for joint correlated-reader tests

[[theory/models_computation/_index|..]]

[[theory/models_computation/L10953_correlated_joint_bank_certificates/_proof|_proof]]: A complete finite specification and exact primal-dual reduction, with ordinary counterexamples and open scopes.

[[theory/models_computation/L10953_correlated_joint_bank_certificates/evidence/_index|evidence/]]: Integer scalar replay of full row domains, six separators, four branching fits, selected-bank duals and literal failures.

***

**Dependency roles.**
[[theory/models_computation/L10952_literal_run_swap_constraints/_index|L10952 supplies the literal swap family used to enlarge the test]],
and [[theory/models_computation/L10951_complete_double_odd_product/_index|L10951 realizes the binary arithmetic products as finite natural readers]].
Neither input supplies payment outside the stated finite rows.

The unchanged GE core is always included in the 405- and 1294-row domains.
Dual weights, primal weights, scalar feature recurrences and exact failure
rows are retained with solver-free checks. Numerical solver statuses are not
premises. The binary products use the actual S(n) of the same n.
Ternary features are not asserted to have finite binary representations.

**Standing.** Author-recorded, tier 0. The argument and exact checks have not
received independent adversarial review or formal verification. No whole-target
solution or exclusion of all finite natural readers is asserted.

## Roadmap

The stated proposition is closed at author standing. The
[[research/models_computation/correlated_arithmetic_readouts|correlated-readout construction]]
records its role and the remaining all-unit payment and complete terminal-cone
obligations. The [proof](_proof.md) states the scope in full; the
[evidence page](evidence/_index.md) describes replay and its limits.
