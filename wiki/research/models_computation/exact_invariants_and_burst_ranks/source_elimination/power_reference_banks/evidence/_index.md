---
name: research/models_computation/exact_invariants_and_burst_ranks/source_elimination/power_reference_banks/evidence
title: "Power-reference bank evidence"
desc: "Exact ordinary kernels, fixed-input entry guards, complete terminal closures and explicitly bounded construction tests support the two reference results."
tags: []
sources: []
created: "2026-10-30T07:48:05Z"
updated: 2026-10-30T08:04:30Z
---

# Power-reference bank evidence

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/power_reference_banks/_index|..]]

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/power_reference_banks/evidence/main.py|main.py]]: ...

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/power_reference_banks/evidence/produce.py|produce.py]]: ...

***

This owner supports [[theory/models_computation/source_elimination/L13112_complete_power_reference_bound/_index|the complete odd-excess theorem]] and
[[theory/models_computation/source_elimination/L13113_first_integer_reference_entry/_index|the first-integer entry theorem]], together with the separately
scoped construction tests. It provides author checks, not independent review.

## Entry point and domains

```sh
uv run --no-sync python -O wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/power_reference_banks/evidence/main.py
```

Default is the full check. Optional groups are `core`, `entry`, `repairs`
and `guards`; a group declares reduced scope. Arithmetic is Python
integers and Fraction. There is no external solver, network dependency or
Lean requirement. Runtime is several minutes under2GiB on a comparable
host. All disposable JSON and logs are written to ignored `output/`.

- Core reconstructs all2032 ordinary reference trajectories,39 targets
  and the unique identity hit, then independently traverses the shadow
  and tests1285 literal reverse cuts. It replays the known distinct t*
  complete fiber and lifts24 ternary digits; the eighteen-E bank is
  explicitly finite and is not the unbounded theorem.
- Entry computes the complete100000-head panel and independently checks
  all10834 smaller ordinary trajectories,132 targets and the least
  admitted first integer. The actual mismatch depth and full first O
  guard are checked from modular powers of the fixed exponent.
- Repairs covers162604 positive references with reduced denominators
  through3^4; all terminal lengths at12 canonical head states; all
  fractional one-E-block repairs at14 initial O interruptions; and all
  preload/repetition counts for four fixed motifs. Each Hensel negative
  verdict requires the mathematical closing condition; exhausted
  precision fails the run. There are4800 small literal motif panels.
  The same group tests one donor through32768 matched anchor clocks
  and two E waits in1..32; these last two statements remain bounded.
- Guards exhausts735471 same-count words and checks seven distinct
  adaptive positive references. These finite results do not constitute
  a pointwise cover.

The head panel is regenerated before every consumer in the same invocation.
No prior output is accepted as a fresh success premise. Whole guards,
full-price signs and four positive control cycles use explicit checks
that survive optimized Python. `main.py` propagates every subprocess
failure through the shared Checker and a nonzero exit.

## Required inputs and mathematical bridge

All new words, finite bounds and formulas are in `util/`; no accepted
search witness is needed. The fixed exponent is reconstructed by the
sibling `ordinary_bank_reductions/evidence/util/fixed_input.py`. Its
compiler and paid calibration are also declared sibling dependencies.
`util/common.py` resolves that owner relative to its own file, so no
working-directory or private runtime path is required.

The infinite odd-excess statement uses the written complete-cut and
positive-reference transfer proof. The first-integer result uses the
written denominator cancellation and first-positive-state bound.
Successful finite checks alone do not prove either bridge.

## Optional discovery

```sh
uv run --no-sync python -O wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/power_reference_banks/evidence/produce.py cover
uv run --no-sync python -O wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/power_reference_banks/evidence/produce.py beam
```

These reproduce a capped sufficient-cylinder construction or a pruned
positive search. Their nonhits have no negative scope and they are not
inputs to the theorem checks. Required proposed witnesses would need
independent replay before use; the present complete theorem checks
derive their own finite inputs.
