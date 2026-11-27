---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/root_potentials/ordered_banks/periodic_targets/evidence
title: "Evidence for paid periodic targets"
desc: "Literal cut and product checks, original-power and periodic-boundary fixtures, and exact finite checks of the run and strip obstructions."
tags: []
sources: []
created: 2026-10-27T20:36:00Z
updated: 2026-10-27T20:36:00Z
---

# Evidence for paid periodic targets

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/root_potentials/ordered_banks/periodic_targets/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/root_potentials/ordered_banks/periodic_targets/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/root_potentials/ordered_banks/periodic_targets/evidence/main.py
```

The entry point uses the repository environment and optimization-safe
Checker guards. Its default runs every listed check. Required input paths
are resolved from the script, and disposable output goes only to the
ignored output directory. No private workspace or saved success output
is an input. The large exact-power fixtures dominate runtime; allow a few
minutes for a full run on a workstation.

## Inputs and scope

The retained `root_potentials/evidence/assets/ordinary_roots.json` supplies
30 exact source integers and their exit-inclusive words. Direct replay
removes the first block leaving D, checks 268 continuing run cuts and
424 periodic comparisons, and pins source 136674472 at accepted time 41
and exit-inclusive time 44. Exactly ten retained records have accepted
time at least (7/5)log_2(source), checked with integer powers. This list
is a collection of individual witnesses, not an exhaustive 96-bit census.

The fixed fixtures are Z_40806, Z_1778076, the first 64 accepted blocks
of both nonpower controls in `terminal_bank/evidence/assets`, and seven
periodic pasts. The existing literal guard in
`joint_residue_transfer/evidence/util/cuts.py` checks the same original
root, repeated past, canonical endpoint and first-boundary conditions.
Periods 23 at (n,C)=(58,68),(59,76), 223 at (151,268),(149,352),(213,940),
and 233 at (33,2512),(37,2044) retain their distinct slopes and actual
future words. Empty futures are not supplied with hypothetical cuts.

At every tested periodic comparison, the original coefficients and
power are fixed. The checker verifies the five-coordinate identity,
its complete coefficient charge, the reduced two-coordinate identity,
and the target transport. It compares the normalized product directly
with the paid formula when coordinates have fewer than 4096 bits;
larger known powers of three are stripped symbolically to avoid repeated
factorization. Floating logarithms appear only in diagnostic margins;
the certificate identities and inequality checks use integers or exact
fractions. No zero-constant separation is asserted from a margin.

The formal height example checks 4096 runs and 49086 windows of lengths
one through twelve using rational bounds for log_2(3). Six restored
ordinary cylinders have 2,4,8,16,32,64 runs. Each has its own fixed root
through all cuts; roots from different tests are not joined into an
infinite chain. Equal-slope words through ten blocks supply 1981 adjacent
offset comparisons at each of multipliers three and five. Their minimal
offset gaps are 36 and 300. The signed fixed point z=4 has zero periodic
numerator, and the literal quinary prefix 332223 runs from 14743768 to
214550063188.

These checks support the displayed identities and finite first tests for
L4770--L4771 and the research obstructions. They do not prove the imported
classical Subspace Theorem, certify an ineffective uniform constant,
establish arbitrary switching or unrestricted H2 coverage, or confer an
independent verification tier.
