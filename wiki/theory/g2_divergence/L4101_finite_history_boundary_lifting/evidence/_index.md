---
name: theory/g2_divergence/L4101_finite_history_boundary_lifting/evidence
title: Finite checks for simultaneous boundary realization
desc: |
  Optimization-safe exact constructions, literal rooted histories, residue coverage and rational certificates for all 26 boundary classes.
tags: []
sources: []
created: 2026-10-26T05:59:18Z
updated: 2026-10-26T05:59:18Z
---

# Finite checks for simultaneous boundary realization

[[theory/g2_divergence/L4101_finite_history_boundary_lifting/_index|..]]

[[theory/g2_divergence/L4101_finite_history_boundary_lifting/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/g2_divergence/L4101_finite_history_boundary_lifting/evidence/main.py
```

The driver uses the standard library and the repository Checker harness,
writes no files, and takes a few seconds on a typical development machine.
Every mathematical obligation uses an explicit exception or Checker call,
so optimization does not remove it. The default runs the full finite suite;
there is no reduced quick mode.

The universal claim is
[[theory/g2_divergence/L4101_finite_history_boundary_lifting/_index|L4101]].
Its proof, not a numerical sample, supplies arbitrary prefixes and futures.
The bounded evidence covers:

- The exact roots, greedy words, classes and zero futures of 1292,
  14756 and 1109431400; the two residue sets modulo 1056 and their
  largest cyclic gap 264; and the 3x-1 inverse fixed point.
- Every one of the thirteen rational band-margin cases, over the full
  specified coefficient and real-phase intervals, with errors bounded
  by 5/27^10 and 1/27^10. These are the finite arithmetic cases in the
  proof, not sampled intervals.
- All 26 classes, each with root-prefix empty, 2, 3 or 232 and all
  compatible futures of zero, one or two blocks with terminal depth
  two or three: 728 constructions. Each construction retains the
  root formula, exact exponent, future residue, band and threshold
  data. Independent modular iteration checks every departure of the
  fixed tail and the future, as well as its terminal depth.
- The narrower tail family for all 48 prefixes of total odd count
  at most 12 and all futures of at most three blocks with either
  terminal depth: 1440 constructions, including 147 full integer
  greedy-history checks where the exponent is at most 2000.
- The last-depth-three family W_a for all future words of at most
  four blocks, both terminal depths and both band decrements: 124
  constructions. The fixed-m=1,2 two-run obstruction is also replayed.

The largest exponent in the all-class suite is 21831451797590.
Large endpoints are represented by exact exponential expressions and
modular residues. Bands are certified by rational bounds for logarithms:
for t=(x-1)/(x+1), sum the first 90 terms of
`2 sum t^(2j+1)/(2j+1)` and bound the positive remainder by its
geometric majorant. Phase arguments are normalized to x in [1,2);
logarithms of two and three use the same justified formula. Exhausting
the bounded search for a phase fails the check.

The coefficient and parameter are constructed afresh; no cached success
is read. These finite tests supply no estimate on
futures of length comparable to the endpoint's dyadic scale. The
last-three family and the failed fixed-m proposal are explained in
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/boundary_arithmetic/general_boundaries/two_run_histories|the two-run arithmetic note]].
