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
updated: 2026-12-15T08:46:04Z
---

# theory/wall/smooth_flow/L178_stage2_annihilation_test/evidence

[[theory/wall/smooth_flow/L178_stage2_annihilation_test/_index|..]]

[[theory/wall/smooth_flow/L178_stage2_annihilation_test/evidence/main.py|main.py]]: ...

***

The double zeros of sin^2(pi x) preserve all integer values
and slopes by the algebra in proof (0). The suite checks the
exact endpoint identities and compares the integer formula with
the shortcut map T on a finite sample. It certifies the open
preconditions for f_h* (positive derivative, above-identity gap,
end-zone contraction/expansion certificates), re-proves the h = 0
stage-1 pins at deep-tail precision (the frozen floor and dip
margins), smokes the clock functional equations for f_h*, and
runs the kill cover: adaptive mean-value box enclosures of E_h*
over one full s0-period, each box accepted only below the width
tolerance, with U = sup - inf over the cover decided against the
frozen quotables by exact rational comparison in both unit
conventions. The positive undeformed pin uses the anchor -1/2.
The proof derives the independent-anchor bound from both signed
pins of L171(iii). Runtimes: --quick ~64 s (16 checks, 96 working bits,
cover stop 2^-20, pins at 224 bits / stop 2^-64); default full
adds a second pass at 160 bits, cover stop 2^-30, pins at 320
bits / stop 2^-96 (29 checks, ~6 min total).
