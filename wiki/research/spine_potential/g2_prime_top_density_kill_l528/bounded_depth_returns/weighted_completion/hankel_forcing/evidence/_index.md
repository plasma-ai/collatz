---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/hankel_forcing/evidence
title: Exact evidence for Hankel lattice forcing
desc: "Deterministic checks of lattice covolumes, binary determinant bounds, normal-order jumps, the finite source constants and the control maps."
tags: []
sources: []
created: 2026-10-28T08:03:30Z
updated: 2026-10-28T08:03:30Z
---

# Exact evidence for Hankel lattice forcing

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/hankel_forcing/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/hankel_forcing/evidence/main.py|main.py]]: ...

***

From the repository root run
`uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/hankel_forcing/evidence/main.py`.
Default and `--quick` run the same short suite, normally within a
minute. Python integers, SymPy rational matrices and python-flint
integer Hermite forms provide exact arithmetic. Checks remain active
under Python optimization.

The required orbit witness is the neighboring
`integer_defects/evidence/assets/first_carry.json`; the checker resolves
it from this directory and replays its digits and all shortcut branches.
It checks saturated integer kernels, image divisibility and the
covolume identity, including a rank-one kernel. It also checks the
bordered-sign determinant inequality, a deterministic sample of normal
order jump identities, the two exact large endpoint inequalities of
L9445, and the finite recurrence witness in the scope page.

Controls include the denominator-two map, the changed quinary
multiplier, the fixed points, the source-null full-digit seed-four
filter and the positive signed cycles. Finite tests of the universal
quadratic coefficient equations cover memory lengths zero through
five. They calibrate the written finite-memory proof, not all selected
nonlinear constructions.

No census through 2^2000 is performed. The universal finite exclusion
rests on the written proof. The scripts confer neither independent
verification nor a solution of L528. Optional `--outdir` writes only
disposable diagnostic data to the supplied working location.
