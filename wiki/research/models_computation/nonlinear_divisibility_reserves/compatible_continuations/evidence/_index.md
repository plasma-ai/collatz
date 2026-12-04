---
name: research/models_computation/nonlinear_divisibility_reserves/compatible_continuations/evidence
title: "Compatible continuation evidence"
desc: "Exact finite replay of level reserves, power-linked continuations, moving offsets, native cone failures and a symbolic convergence counterexample."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T05:00:56Z
---

# Compatible continuation evidence

[[research/models_computation/nonlinear_divisibility_reserves/compatible_continuations/_index|..]]

[[research/models_computation/nonlinear_divisibility_reserves/compatible_continuations/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/nonlinear_divisibility_reserves/compatible_continuations/evidence/main.py
```

Default and --quick run the same checks. They also work under python -O.
No optimizer, network or cached success result is used. Runtime is
seconds to tens of seconds. All failed obligations exit nonzero.

The maintained inputs are `assets/fixtures.json`, the explicit ranges
and native source formulas in `util/`, and two existing corpus owners.
Relative to `wiki/research/models_computation/nonlinear_divisibility_reserves/`,
these are `joint_energies/odd_core/evidence/util/readout.py` and
`finite_windows/evidence/assets/inputs.json`. The packet readout also
loads its declared ordinary corpus fixtures. Generated reports
go only to ignored `output/`; no previous report is an input.

The replay covers the four diagnostic scales on all 2046 odd sources
5..4095, 721 retained original sources including191 packet edges,
four literal signed/quinary controls, the run-cone witnesses and
normalization scope, exponential residue permutations through512,
joint creation/exit lifts, seven power-family histories and five
fixed-core thresholds. It also checks a finite prefix of the symbolic
harmonic counterexample. Required orbit caps fail when exhausted.

Infinite claims depend on the written proofs of
[[theory/models_computation/L9929_level_exit_reserve/_index|L9929]],
[[theory/models_computation/L9930_power_family_continuation/_index|L9930]],
[[theory/models_computation/L9931_moving_offset_core_bound/_index|L9931]]
and [[theory/models_computation/L9932_run_reserve_dominance/_index|L9932]].
The published Bugeaud--Laurent theorem in L9931 is an explicit
external premise; this program tests its specialization algebra
and actual examples, not the general theorem. No all-input Collatz
payment, block floor or independent verification is asserted.
