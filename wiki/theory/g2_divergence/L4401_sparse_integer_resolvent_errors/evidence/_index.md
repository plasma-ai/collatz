---
name: theory/g2_divergence/L4401_sparse_integer_resolvent_errors/evidence
title: Reconstructing the sparse integer error example
desc: Exact finite parity, depth, reset, source, and residue-norm checks of the explicit construction, with its infinite conclusions left to the proof.
tags: []
sources: []
created: 2026-10-26T12:24:10Z
updated: 2026-10-26T12:24:10Z
---

# Reconstructing the sparse integer error example

[[theory/g2_divergence/L4401_sparse_integer_resolvent_errors/_index|..]]

[[theory/g2_divergence/L4401_sparse_integer_resolvent_errors/evidence/main.py|main.py]]: ...

***

From the repository root run
`uv run --no-sync python -O wiki/theory/g2_divergence/L4401_sparse_integer_resolvent_errors/evidence/main.py`.
The entry point uses Python integers and exact fractions and the
repository's shared checker. Every input is the deterministic grammar
and lift rule given in the
[[theory/g2_divergence/L4401_sparse_integer_resolvent_errors/_index|construction's
proof]]; no cached witness or private file is required. Runtime is
below two seconds on the tested environment. `--quick` runs the same
inexpensive domain, and the program writes no output files.

With Q=3 and a stopping threshold of 20,000, finishing the final
segment yields exactly 20,149 distinct positive integers from the
original source 767, in 690 exact segments with 689 nonzero resets.
The check verifies the prescribed parities, literal depths, exclusions
of repeated states, rounding bounds, and lower valuation bounds at
every reset. It also checks equality of the depths of the actual and
chosen successors at every transition, resets included.

There are 62 shallow anchors in the retained sequence. Their pd
comparisons are checked against the retained formal future. The
infinite-future pd assertion is proved by the stage scores, not by
this finite window. The finite source identity is checked as an
integer coefficient dictionary, with all errors and the terminal
monomial. Six spatial residue computations, at levels 1,2,3,4,5,8,
test the dyadic error-norm formula against coefficient Parseval.

Every failed obligation gives a nonzero exit, including under
`python -O`. There are no floating-point diagnostics or underflow
comparisons in the retained evidence. Infinite sparsity, growth,
nonregularity, and norm convergence use the accompanying mathematical
proof. No exact infinite Collatz orbit is asserted, and the checks
do not confer independent standing.
