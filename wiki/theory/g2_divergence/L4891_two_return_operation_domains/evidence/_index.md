---
name: theory/g2_divergence/L4891_two_return_operation_domains/evidence
title: "Exact return-operation evidence"
desc: "Exact integer and rational checks with finite scopes and optimization-safe failure predicates."
tags: []
sources: []
created: 2026-10-28T10:30:16Z
updated: 2026-10-28T10:43:29Z
---

# Exact return-operation evidence

[[theory/g2_divergence/L4891_two_return_operation_domains/_index|..]]

[[theory/g2_divergence/L4891_two_return_operation_domains/evidence/main.py|main.py]]: ...

***

From the repository root run:

    uv run --no-sync python -O wiki/theory/g2_divergence/L4891_two_return_operation_domains/evidence/main.py

Expected runtime is under a minute. The entry point uses tools.Checker;
helpers raise explicit errors that are not removed by -O.
No output files are written. Ordinary-history resource bounds fail closed.

The six literal controls are 27,703,5535,17023,23547,357917631.
All nonzero-carry positive-weight return windows before either paired
track first reaches 1 are enumerated. The all-power candidate bounds
have no arbitrary exponent cutoff. Small powers 1..4 separately test
candidate completeness; rational examples are replayed on both tracks.
Every valid nonzero commutator is replayed with all four domains.
A separate 1666-source test covers 7<=n<10000, n=3 mod4, n!=2 mod3,
at the same first-1 stopping rule. Counts are checked against the stated
tables. The signed and quinary cycles and 267->75 join are literal controls.
All inputs are in util/ source; no cached verdict or scratch file is read.

This is author evidence and awards no independent tier.
