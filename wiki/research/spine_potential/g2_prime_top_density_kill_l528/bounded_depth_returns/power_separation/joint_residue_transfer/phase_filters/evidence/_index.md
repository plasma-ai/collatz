---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/phase_filters/evidence
title: Evidence for phase filters and repeated-word bounds
desc: Rebuilds both complete finite covers, the fixed histories, phase identities, logarithmic specializations and explicit controls without cached success inputs.
tags: []
sources: []
created: 2026-10-27T11:41:20Z
updated: 2026-10-27T11:47:57Z
---

# Evidence for phase filters and repeated-word bounds

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/phase_filters/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/phase_filters/evidence/main.py|main.py]]: ...

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/phase_filters/evidence/produce.py|produce.py]]: ...

***

Run this entry point in the prepared project environment:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/phase_filters/evidence/main.py
```

The default run is the full check; there is no quick mode. It uses integer
and rational arithmetic, with certified rational upper bounds for the
logarithms used in finite tests. The finite covers are essential evidence
for [[theory/g2_divergence/L4757_finite_exact_power_cover/_index|L4757]].
The universal proofs of
[[theory/g2_divergence/L4755_exact_power_repeated_future_bound/_index|L4755]] and
[[theory/g2_divergence/L4756_periodic_endpoint_immediate_exits/_index|L4756]]
are on their proof pages. The checker tests their specializations; it
does not prove the published Bugeaud--Laurent theorem.

The driver recomputes:

- Both full power-parameter covers through a=10^20, their maximum witness,
  population and absence of unresolved leaves; a small comparison against
  full ordinary-integer replay.
- All six stated periodic progressions through n=10^18, the uniform exit
  residues, the six literal first-boundary guards and the distinct slopes.
- The required exact powers, both retained nonpower endpoints, the 3x-1
  cycle and the literal 5x+1 prefix.
- Complete pair-product coefficients, dyadic annular sums and two-place
  decoder counts, with fixed terminal guards where required.
- The invariant interval, independence and height identities on 3,906
  finite prefix/period pairs; 389 fixed-power decompositions; 1,094
  periodic-past cases; separate exact checks of both dependent alternatives.
- A constructive nearby nonpower violating the power-insensitive repetition
  estimate, two finite repetition-avoidance censuses and the reciprocal-base
  rationality counterexample.

The reference cover and literal-periodic replay are loaded from the
retained evidence under `boundary_arithmetic/` and the parent
`joint_residue_transfer/`. The two nonpower assets are read from
`terminal_bank/evidence/assets/weak_fake.json` and `strong_fake.json`.
All paths are resolved from the executable's own location. No scratch
files, network data, saved success logs or source PDFs are required.

Fresh diagnostic records go to the ignored `output/` directory. Passing
this check awards no independent verification tier and does not settle
the open boundary, correlation or H2 statements.

The optional `evidence/produce.py --timeout-ms 30000` retains a bounded
integer-linear-arithmetic search for the separate 68/43 finite instance.
It uses fifty literal block equations and exact affine-carry ranges at
cuts 5,10,15,20,25. Its bounded first test returns unknown, which supplies
no satisfiability or exclusion conclusion. Any future satisfying model is
replayed on ordinary integers. This discovery script is not run by the
evidence driver and is not a premise of the proved claims.
