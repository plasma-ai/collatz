---
name: theory/g2_divergence/L4864_fixed_expanding_phase_budget
title: "An original-source budget for finitely many expanding phases"
desc: "Conditional on the rational Subspace Theorem, fixed positive centers and a fixed ordinary lattice bound total expanding phase time by almost the binary size of the original."
tags: []
sources: []
id: L4864
statement: |
  Assume the finite-place rational Subspace Theorem in the linked source.
  Fix m>=1, positive rational c_1,...,c_m and an integer Q>=1.
  Let x_0=n be a positive integer and x_j positive elements of (1/Q)Z.
  Suppose x_j+c_j=(3^p_j/2^a_j)(x_(j-1)+c_j), with integer
  0<=p_j<=a_j and 3^p_j>2^a_j for every 1<=j<=m.
  For every epsilon>0 there is C, depending only on m,Q,c_j,epsilon,
  such that sum_j a_j<=(1+epsilon)log2(n+1)+C.
  The same conclusion, up to fixed additive time, holds for actual prefixes
  consisting of a fixed finite list of expanding Collatz words, each repeated
  arbitrarily often, separated by fixed words. The constant is ineffective
  here and is not uniform in the number of phases or in their centers.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T17:10:00Z
updated: 2026-12-04T02:09:24Z
---

# An original-source budget for finitely many expanding phases

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4864_fixed_expanding_phase_budget/_proof|_proof]]: Complete argument, hypotheses and limitations.

[[theory/g2_divergence/L4864_fixed_expanding_phase_budget/evidence/_index|evidence/]]: Re-runnable exact finite checks, with their mathematical scope and limitations.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md)
establishes the stated implication at its explicit hypotheses. No independent
examination, formal verification or proof of L528 is claimed.

**Dependency roles.** The linked published Subspace Theorem is the only imported theorem. All height bounds, forms, signed-offset reductions and exceptional-plane exclusions are derived in the proof. The return words of L4860 are comparison examples, not a premise for the general phase theorem.

## Roadmap

The stated result is complete at author standing. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/variable_gap_returns|source-preserving sketch]] retains the separate original-price,
actual-occurrence and terminal obligations. Its hardest open supplier is not
claimed to be strictly weaker than L528.
[[theory/models_computation/tao_power_rate/L13521_low_depth_stretch_defect_bound/_index|L13521 (tier 0) states one case of the last clause, the expanding word `110` with the fixed words `10` and `0` between its repeats, at most k of them, and derives it from a theorem on sums of S-units, not from this claim]].

## How to verify

Read the complete statement and [proof](_proof.md), including the controls
and the limits of its application.

From the repository root:

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L4864_fixed_expanding_phase_budget/evidence/main.py
```

The [[theory/g2_divergence/L4864_fixed_expanding_phase_budget/evidence/_index|evidence scope]] states the finite domains
and the infinite assertions that computation does not establish.
