---
name: research/models_computation/nonlinear_divisibility_reserves/compatible_continuations/inverse_series
title: "Exponent drift does not ensure real inverse-series convergence"
desc: "An exact symbolic word has divergent drift and a harmonic lower bound for its inverse series; ordinary integer realization is not asserted."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: "2026-10-29T00:00:00Z"
---

# Exponent drift does not ensure real inverse-series convergence

***

For a symbolic parity sequence e_i in {0,1}, let o_i be the number
of odd symbols before i. A real inverse series has nonzero terms
e_i 2^i/3^(o_i+1). The condition o_i log3-i log2 tending to
infinity makes individual terms small, but is not sufficient for
their sum to converge.

Define exactly

```text
o_i=floor(log_3(2^i(i+1))), e_i=o_(i+1)-o_i.
```

The first increment is one; all subsequent underlying ratios are
in (2,3], so every e_i is zero or one. Every two-step ratio is
greater than4, so every two consecutive e's include a one. Also

```text
(i+1)/3 < 3^o_i/2^i <= i+1.
```

The exponent drift therefore tends to infinity. At each odd symbol,
the inverse-series term lies between 1/[3(i+1)] and 1/(i+1),
with the upper endpoint strict. Bounded gaps between odd symbols
give a divergent harmonic lower bound, proving the claimed failure.
The evidence constructs 1024 symbols with exact integer comparisons
against powers of3 and checks the paired harmonic bound as a Fraction.

This is a symbolic counterexample to the analytic implication. It
is neither a single infinite ordinary-positive orbit nor an assertion
that such an orbit exists. A geometric positive lower drift would
instead give convergence; a native trajectory would need an additional
proved summability estimate. The ordinary-integer compatibility gap
in the [real-band account](../finite_windows/real_bands.md) remains.
