---
name: theory/models_computation/pair_trace/L1411_cubic_landing_counterexample/evidence
desc: "Exact rational-series certificates for the exponents and constants of the symbolic cubic-payment counterexample."
tags: []
sources: []
created: 2026-10-25T00:00:00Z
updated: 2026-10-25T01:18:53Z
---

# theory/models_computation/pair_trace/L1411_cubic_landing_counterexample/evidence

[[theory/models_computation/pair_trace/L1411_cubic_landing_counterexample/_index|..]]

[[theory/models_computation/pair_trace/L1411_cubic_landing_counterexample/evidence/main.py|main.py]]: ...

***

Run `main.py` from the repository root with `uv run --no-sync python -O`.
It uses Python integers, `Fraction` and the repository checker, reads no
external data, and writes no files. Runtime is below one second on an
ordinary workstation. The 512-term positive logarithm series gives
rigorous upper and lower endpoints; cached numerical output is not used.

The checked inequalities certify the exponents and constants in the
written construction. They do not enumerate the parity word of length
greater than 10^100 or the positive integer it specifies. The residue
existence and first-descent claims use the written proof and its stated
dependency.
