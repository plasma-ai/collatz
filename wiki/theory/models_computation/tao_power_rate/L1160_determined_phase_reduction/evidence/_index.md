---
name: theory/models_computation/tao_power_rate/L1160_determined_phase_reduction/evidence
title: Exact evidence for the determined-phase reduction
desc: Global binary blocks, counterexamples, independent positive-word sums, and finite enclosures for three marked weights.
tags: []
sources: []
created: '2026-10-24T15:44:18Z'
updated: 2026-12-04T04:00:12Z
---

# Exact evidence for the determined-phase reduction

[[theory/models_computation/tao_power_rate/L1160_determined_phase_reduction/_index|..]]

[[theory/models_computation/tao_power_rate/L1160_determined_phase_reduction/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L1160_determined_phase_reduction/evidence/main.py

The standard library performs every obligation with integers or rational
numbers. Full mode takes under a minute and uses below 100 MiB. `--quick`
keeps every small check and the four level-40 rows. Failed obligations
raise an error or fail `Checker`, including under optimized Python.

The finite domain is 16,040 block identities at levels one through six,
all primitive frequencies, all columns, block lengths two and eight, and
the two heights at the global cutoff and two above it. Both exact
counterexamples in the phase-reading page are checked. Sixty independent
positive-word enumerations compare the dynamic program in its three modes
for levels four through eight, frequencies `1,2,5,31`, total height at
most sixteen, and `epsilon=1/16`.

The asset `assets/phase_weight_samples.json` records eighteen exact-input
rows and dyadic enclosures described in
[[theory/models_computation/tao_power_rate/L1160_determined_phase_reduction/finite_samples|the finite sample account]]. The check reconstructs
each frequency, recomputes every numerator and tail, and checks four
central-prefix-atom lower bounds. It does not read cached success output.
The input asset can be audited directly from its integer fields; no
floating number or external file is needed. The proof of the truncation
bound and recurrence is given in that account.

These are author-level exact finite checks of
[[theory/models_computation/tao_power_rate/L1160_determined_phase_reduction/_index|the reduction's identities and examples]]. They do not
establish an all-level exponential bound or independently review its proof.

`assets/README.md` describes the files in `assets/`.
