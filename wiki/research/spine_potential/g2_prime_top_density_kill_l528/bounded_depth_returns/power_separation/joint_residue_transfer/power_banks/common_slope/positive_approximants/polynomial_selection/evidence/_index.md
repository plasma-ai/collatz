---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/evidence
title: Exact polynomial selection and boundary evidence
desc: Fixed ordinary sources, retained coefficient witnesses, saturated quotient lattices, polynomial row generators and native signed and quinary controls.
tags: []
sources: []
created: 2026-10-28T11:53:37Z
updated: 2026-10-28T20:37:26Z
---

# Exact polynomial selection and boundary evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/evidence/filtered/_index|filtered/]]: Deterministic checks of filtered modules, prime-certified rows, exact cancellation, literal guards and retained irreducible source-zero witnesses.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/evidence/joint/_index|joint/]]: Deterministic replay of saturated rows, finite digit constraints, guarded shared-prefix spacing, unequal-order kernels and weighted Newton image indices.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/evidence/main.py|main.py]]: ...

***

This is finite author evidence for
[[theory/g2_divergence/L4786_paid_polynomial_sign/_index|the paid sign criterion]],
[[theory/g2_divergence/L4787_polynomial_approximation_module/_index|the polynomial module]]
and the [research sketch](../_index.md). It proves no uniform
coefficient supplier, arbitrary-language cover or H2 bridge.

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/evidence/main.py
```

The deterministic driver uses integer and rational arithmetic,
the shared Checker, and python-flint from the locked project
environment. Full mode checks all retained sources and witnesses;
there is no quick subset. Expected runtime is under a minute
on a typical development machine. Failed obligations raise an
exception and yield nonzero status even under Python optimization.

The assets are exact witnesses from polynomial-kernel construction
and reduction, retained as inputs rather than success logs.
`positive_pairs.json` fixes all 18 original exponents and
length-128 codes, with the selected coefficient rows at five cuts.
`negative_pairs.json` retains the adverse 64-bit Thue-Morse
lifts. The checker independently re-evaluates their polynomial
order, coefficient norms, signs, determinant, threshold and
source congruences. Counts describe these selected witnesses,
not optima over all possible bases.

The utilities retain the deterministic construction of the
integer kernel, selected reduced rows and module generators.
Boundary checks reuse the corpus's exact nonpower assets and
periodic-fixture constructor by repository path. The existing
nonpower cores and each original power remain fixed across cuts.
The native signed cycle and literal quinary prefix are replayed.
Larger formal quinary codes remain arithmetic controls only.

Disposable recomputed data goes only to `output/`.
The proof pages, rather than these finite checks, support
the general mathematical implications.

## Balanced orders and paid auxiliaries

The same entry point also runs twelve finite auxiliary legs for
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/_index|the balanced-order construction]].
They reconstruct the tested polynomial rows, so cached output is never
a substitute for a fresh run. The six unchanged sources selected from
the existing positive-pair asset are Thue-Morse and LCG-1 in each
alphabet, always at their original N and with the full 128-macro
literal word certified before its cuts.

The added checks cover the predicted balanced orders, nonlinear formal
orders and source divisibility, exact-power diagonal-support kernels,
unimodular saturation, value ideals and coefficient lifts, binary
parity and coset dictionaries, exact Cramer minors, source-preserving
shifts and blocks, and all mandatory bank controls. Intermediate
products under output/auxiliaries/ are overwritten by their producer
before any later check reads them. LLL produces witnesses, not certified
shortest vectors. The complete-digit nu=5,11,23 controls and the sparse
w_0=9264 control are specified exactly in the utilities.

The source kernels and evaluated rows are checked with explicit
exceptions, including under Python -O. Only selected finite orders
are covered; the 8^m supplier, GE_bin and all unrestricted coverage
claims remain open.

The [joint interpolation replay](joint/_index.md) has its own full entry point.
It checks guarded actual cuts, unequal precisions and evaluation image indices;
its finite scope does not supply an infinite coefficient estimate.
