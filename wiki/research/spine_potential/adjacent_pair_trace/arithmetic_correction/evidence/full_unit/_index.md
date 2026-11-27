---
name: research/spine_potential/adjacent_pair_trace/arithmetic_correction/evidence/full_unit
desc: "Exact finite unit transports, failed landing corrections, signed annulus accounting and bounded-range witnesses."
tags: []
sources: []
created: 2026-10-25T00:00:00Z
updated: 2026-10-25T01:18:53Z
---

# research/spine_potential/adjacent_pair_trace/arithmetic_correction/evidence/full_unit

[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/evidence/_index|..]]

[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/evidence/full_unit/main.py|main.py]]: ...

***

From the repository root run
`uv run --no-sync python -O wiki/research/spine_potential/adjacent_pair_trace/arithmetic_correction/evidence/full_unit/main.py`.

The deterministic full run uses Python integers and rational numbers.
It checks unit transport for x=1,...,20000, the two-step landing
family at j=5,10,20,40,80, the active upper start 2^32-5, the complete
N=16 signed removal account through time 60 with original-order
coalescence, and critical threefold-cage words of lengths 8,65,485,24727.
It also checks the five-step exit statement for m=2,...,10000.
The tail-count checks enumerate the N=4 multiplier-majorant residue
sets through length 16, verify sign reflection and autocorrelations,
and certify that eight low-frequency pairs cannot account for their
one-integer oriented difference. The 3x-1 control's cycle is replayed
through 240 steps.
All inputs are embedded in the code, no files are written, and a failed
check exits nonzero even with Python optimization enabled. Expected
runtime is a few seconds, with memory below 1 GiB.

These are finite checks of the
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/full_unit_transport|full-unit
and survivor-payment argument]], not independent verification or a
uniform survivor estimate. The page supplies the infinite proofs;
L1410's chains and modulus extension have separate evidence.

The optional [cubic search source](assets/cubic_search.c) is an
exploratory finite census, separate from the exact main entry point.
Compile it with a C compiler supporting unsigned 128-bit integers and
link libm where required; its single argument is the largest start.
For example, compile to a scratch executable and pass 100000000.
Even starts and starts congruent to one modulo four are paid by every
positive increasing cubic logarithm without a search; the program
checks the other residue class. Integer overflow or the explicit
first-descent step cap exits nonzero. Long-double comparisons are not
certified log enclosures, so a reported candidate needs exact follow-up.
The source records a finite test of a rule refuted by L1411 at a much
larger symbolic integer. It is not a proof of any infinite landing or
prefix bound.
