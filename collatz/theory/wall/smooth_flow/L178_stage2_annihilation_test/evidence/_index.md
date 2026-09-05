---
name: theory/wall/smooth_flow/L178_stage2_annihilation_test/evidence
desc: |
  Machine evidence for L178: exact admissibility identities,
  certified preconditions for f_h*, the h = 0 stage-1 regression,
  clock smokes, and the kill cover (adaptive mean-value box
  enclosures of E_h* over one s0-period) deciding the frozen
  quotables by exact rational comparisons.
tags: []
sources: []
created: 2026-07-23T22:59:46Z
updated: 2026-09-05T00:54:50Z
---

# theory/wall/smooth_flow/L178_stage2_annihilation_test/evidence

[[theory/wall/smooth_flow/L178_stage2_annihilation_test/_index|..]]

[[theory/wall/smooth_flow/L178_stage2_annihilation_test/evidence/main.py|main.py]]: ...

***

The suite proves admissibility of the deformation exactly (h*'s
double zeros at the integers as rational identities, agreement
with the shortcut map T on the integers), certifies the open
preconditions for f_h* (positive derivative, above-identity gap,
end-zone contraction/expansion certificates), re-proves the h = 0
stage-1 pins at deep-tail precision (the frozen floor and dip
margins), smokes the clock functional equations for f_h*, and
runs the kill cover: adaptive mean-value box enclosures of E_h*
over one full s0-period, each box accepted only below the width
tolerance, with U = sup - inf over the cover decided against the
frozen quotables by exact rational comparison in both unit
conventions. Runtimes: --quick ~64 s (16 checks, 96 working bits,
cover stop 2^-20, pins at 224 bits / stop 2^-64); default full
adds a second pass at 160 bits, cover stop 2^-30, pins at 320
bits / stop 2^-96 (29 checks, ~6 min total).
