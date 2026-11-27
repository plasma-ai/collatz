---
name: research/models_computation/tao_power_rate/evidence/overlap_continuation
title: Exact counts for the overlap continuation
desc: Integer conditional word counts and transported pair colors through conductor 1024; finite diagnostics only.
tags: []
sources: []
created: '2026-10-25T00:07:03Z'
updated: 2026-10-25T00:07:36Z
---

# Exact counts for the overlap continuation

[[research/models_computation/tao_power_rate/evidence/_index|..]]

[[research/models_computation/tao_power_rate/evidence/overlap_continuation/main.py|main.py]]: ...

***

The owner is the
[[research/models_computation/tao_power_rate/overlap_continuation|continuation argument and finite table]].
Run from the repository root:

    uv run --no-sync python wiki/research/models_computation/tao_power_rate/evidence/overlap_continuation/main.py

The default run checks M=8,16,32,64,128, or n=64 through 1024, at
E=7. The --quick option checks M=8,16; both modes retain all 1,736
small-word enumerations. The run uses one thread, less than 6 GiB,
and normally finishes within a minute. Dependencies are the standard
library and the repository's Checker harness.

The dynamic program counts ordered positive compositions with pair weight
b-1 and increments the white count only for b=3. Two prefix sums evaluate
the convolution exactly. Separate block origins transport the conductor,
height and frequency. Checks compare small shifted blocks with direct word
enumeration, original and restarted coordinates at M=8,16, the earlier
unshifted recurrence, binomial normalizations and lower-tail inclusions.
All failed obligations raise or return nonzero, including under python -O.

Colors, residues, composition counts and comparisons use exact integers.
The printed probabilities and logarithms use floating arithmetic solely for
presentation. Inputs are the formulas and parameter ranges in main.py;
there is no private or external input. Recomputed exact numerators and
denominators are written to ignored output/diagnostics.json and are never
read as a cached certificate. No finite result establishes an asymptotic
mixing rate, the proposed quotient-core estimate, or the power-density win.
