---
name: research/spine_potential/adjacent_pair_trace/arithmetic_correction/evidence
desc: "Exact reservoir, parameter, stopped-window, first-descent and original-annulus certificates."
tags: []
sources: []
created: 2026-10-24T19:10:00Z
updated: 2026-10-26T06:07:30Z
---

# research/spine_potential/adjacent_pair_trace/arithmetic_correction/evidence

[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/_index|..]]

[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/evidence/arithmetic_profile/_index|arithmetic_profile/]]: Exact first descents and rational logarithm bounds for the multiplier-gap profile and its remaining carry condition.

[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/evidence/conditioned_tail/_index|conditioned_tail/]]: Recomputed original-annulus survivor counts, exact binary projections, and positive and negative affine height cutoffs.

[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/evidence/full_unit/_index|full_unit/]]: Exact finite unit transports, failed landing corrections, signed annulus accounting and bounded-range witnesses.

[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/evidence/literal_survival/_index|literal_survival/]]: A complete annular census and exact reference masses test literal survival transport with the original starts.

[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/evidence/main.py|main.py]]: ...

***

Run from the repository root:

~~~sh
uv run --no-sync python -O wiki/research/spine_potential/adjacent_pair_trace/arithmetic_correction/evidence/main.py
~~~

The full check uses exact integers and fractions and the shared Checker.
It closes the explicitly named finite witnesses, constructs their rational
geometric sums, and encloses logarithms with the atanh series and an
explicit remainder. It also checks the finite all-discount run-prefix
certificate, the nine positive lifts used for matrix transport, the raw
scheduled-discount sign reversal and the n=6 skipped horizon. All required
inputs occur in the program and [the supporting calculus](../reservoir_calculus.md).
No external data or solver is needed, and no files are written. Expected
runtime is a few seconds and memory below 1 GiB. There is no reduced mode;
failed checks return nonzero under Python -O.

The executable does not prove the limiting statements or verify the
alternative coefficient argument independently. Those remain author-recorded.

The full run also checks the witnesses and finite calibrations in
[the stopped-payment argument](../descent_stopped_payments.md), using
`util/descent_payments.py`: the three specified window jumps; all
surviving upper-233 gates; eight active-reset window tests; common-odd
prefixes; the collision and five affine lifts; the N=16 one-step
failure before and after coalescence stopping; explicit cyclic controls;
the surplus witness and seven conditional-budget fixtures; and every
time on the dyadic annuli N=2,...,65536. The annular computation stops
only after every original upper start has descended, and a trace cap
fails rather than returning an incomplete check. These are finite tests,
not proofs of any of the open all-start inequalities.

Optional discovery sources `util/window_search.c` and
`util/surplus_search.c` reproduce larger finite searches. They are not
called by the evidence entry point. Compile each with `cc -O3 <source>
-lm -o <scratch_executable>` and run the window program with arguments
`1000000000 0 0` for L1408 at beta=0 or `1000000000 2 2` for Usharp;
run the surplus program with `1000000000`. Use a memory limit of at
least 3 GiB for the latter, which stores a two-byte entry per start;
both are single-threaded. Exact record comparisons use integers and
overflow or trace-limit exhaustion returns nonzero. Printed logarithmic
ratios are diagnostics, not certified inequalities. No saved success
output substitutes for replay. The retained positive witnesses suffice
for the stated failed constants without repeating these searches.
