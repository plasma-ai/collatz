---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/ghost_recovery/evidence
title: "Exact ghost-family and coefficient-space evidence"
desc: "Explicit Gaussian rows, dipole counterexamples and literal center witnesses are checked with exact polynomial and integer arithmetic."
tags: []
sources: []
created: 2026-10-28T22:00:00Z
updated: 2026-10-28T22:06:22Z
---

# Exact ghost-family and coefficient-space evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/ghost_recovery/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/ghost_recovery/evidence/main.py|main.py]]: ...

***

Run the full deterministic check from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/ghost_recovery/evidence/main.py
```

Dependencies are the repository environment, python-flint and the shared
Checker. The check uses exact integers and rational polynomials, normally
completes in seconds, writes no output files, and works under python -O.
The assets contain integer polynomial coefficients in ascending order.
The thue_morse_six.json fixture retains a separate paid order-six family
for the fixed word epsilon_j=popcount(j) modulo two, with full original
prefix price above 202 bits.
center_five.json retains the selected order-five rows. center_six.json
retains the expensive reduced basis, selected paid rows, a primitive complete
coefficient-kernel basis V and its six quotient equations C. They were
constructed by exact polynomial elimination, Hermite transforms and lattice
reduction; the replay independently checks their required properties.

The replay checks constant and edge families for n=2,3,4,6,12,24, the two
order-three dipole failures, full original-prefix integer pairs for the center
fixtures, degree-33 module membership, coefficient dimensions, primitive
completeness, the six quotient equations and exact paid/unpaid comparisons.
It also retains full quinary denominator prices and six native cycles.
The universal arguments remain the prose proofs of L9962 and L9963. These
finite checks establish L9964's finite clauses and no cofinal conclusion.
