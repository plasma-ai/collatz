---
name: theory/models_computation/pair_trace/L10713_framed_hankel_recurrence/evidence
desc: "Native terminal counterexample, exhaustive small frames and paid periodicity thresholds."
tags: []
sources: []
created: 2026-10-29T04:16:06Z
updated: 2026-10-29T04:17:02Z
---

# theory/models_computation/pair_trace/L10713_framed_hankel_recurrence/evidence

[[theory/models_computation/pair_trace/L10713_framed_hankel_recurrence/_index|..]]

[[theory/models_computation/pair_trace/L10713_framed_hankel_recurrence/evidence/main.py|main.py]]: ...

***

The finite domain is all 1024 binary carry words of length ten in the
9/8 family (carries 5 and 7), at determinant orders 1 through 4. It checks
1048 maximal zero runs against the exact inner frame.
The native witness at source 1572859 checks both zero order-four minors,
the absence of any proper recurrence of order at most three on the entire
input, the repaired order-two frame, all 21 shortcut parity guards and the
terminal endpoint. Condensation is checked separately at every admissible
order up to three in this witness.

Additional fixed 80-block fixtures are Fibonacci, Thue–Morse, period-five
and pseudorandom tapes (Python Random seed 1) in each of the three native
families, at orders 2,3,4,6,8,12. Their 132 maximal zero runs include 15
instances meeting the finite-state periodicity threshold; the carry
recurrence, propagated period, positive pole and exact divisibility are
checked. None of these finite fixtures supplies an infinite ordinary source.

## Execution and limitations

Run `uv run --no-sync python wiki/theory/models_computation/pair_trace/L10713_framed_hankel_recurrence/evidence/main.py` from the repository root.
This is the full declared finite domain; there is no quick mode.
Python integers and Fraction, plus the project's python-flint dependency,
are used without floating-point decisions. Typical execution is under one
minute. The program uses `tools.Checker` for active checks, including under
`python -O`, and exits nonzero at the first failure. It reads no external
input. Diagnostic JSON is regenerated under `output/` and is not evidence
by itself. The finite checks do not confer independent review or establish
an untested asymptotic statement.
