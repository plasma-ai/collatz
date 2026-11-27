---
name: research/g2_native_remainder/native_returns/evidence
title: Exact native-return and count/carry evidence
desc: Optimization-safe exact checks of finite native windows, complete return graphs, recurrent positive lifts, branching parity guards, and arithmetic controls.
tags: []
sources: []
created: 2026-10-28T15:40:00Z
updated: 2026-10-28T15:56:01Z
---

# Exact native-return and count/carry evidence

[[research/g2_native_remainder/native_returns/_index|..]]

[[research/g2_native_remainder/native_returns/evidence/main.py|main.py]]: ...

***

From the repository root, run:

    uv run --no-sync python wiki/research/g2_native_remainder/native_returns/evidence/main.py

The full and quick modes have the same coverage and run in seconds,
under 4 GiB. All proof checks use integers or exact fractions. Floating
point occurs only in diagnostic fields unused by any check. The shared
Checker records every obligation; optimization mode does not remove them.
Inputs and witnesses are generated from exact formulas in the maintained
helpers, without scratch files or cached success output.

The return leg checks 4983 zero endpoints for starts 2 through 301,
including 1290 qualifying certificates against complete actual depth
envelopes. A dynamic program ranges over every guarded word of length
at most 140 for five count budgets. Its state records one count,
unfinished run length, and the largest closed score; dominance for equal
states preserves all future guards and scores.

For the three exact inputs on the
[[research/g2_native_remainder/native_returns/supplier|supplier page]],
the program follows each smaller output to its first repeated state,
builds every qualifying return edge, and computes longest chains by
dynamic programming. It verifies literal source and output guards,
deposits, both switch directions, and the complete affine state.
The missing-zero and missing-gain controls check the theorem's hypotheses.

The state leg replays the
[[theory/g2_divergence/native_remainder/L9155_recurrent_carry_lifts/_index|recurrent-carry construction]]
at $N=1,2,5,10,20,50$, the two branching words from $(1,0)$, and
their 103-letter positive ordinary lift with its actual half-original.
It checks 9801 ordinary spacing prefixes, exact product-crossing clocks,
unbounded-exponent compact coefficients, and the balanced formal control.
The $3x-1$ and $5x+1$ cycles are literal exact control orbits.

These are author checks of finite statements and the exhibited witnesses.
The analytic proofs establish their stated infinite implications.
The computation proves neither infinite ordinary realization of a formal
word nor any original-paid infinite return supplier.
