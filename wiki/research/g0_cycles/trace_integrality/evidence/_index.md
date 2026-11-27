---
name: research/g0_cycles/trace_integrality/evidence
desc: "Re-runnable exact trace, rank, singular-source and finite conditional-residue evidence."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T08:44:40Z
---

# research/g0_cycles/trace_integrality/evidence

[[research/g0_cycles/trace_integrality/_index|..]]

[[research/g0_cycles/trace_integrality/evidence/main.py|main.py]]: ...

***

From the repository root run

```text
uv run --no-sync python -O wiki/research/g0_cycles/trace_integrality/evidence/main.py
```

The default runs every retained finite check. It uses the repository Python
environment, SymPy exact rational polynomials, and a C++17 compiler for the
bounded word census. The native program is compiled afresh into ignored
output storage. No external data or private path is required. Expected time
is under a few minutes on a contemporary workstation; memory is below 4 GiB.

The checker verifies all 126 signed target solutions, scalar cancellation at
every target phase, the eight named sign/multiplier controls, the primitive
singular source, the three prescribed-cell counterexamples, and five complete
rank certificates. It checks every possible odd minimum using the proved
uniform bounds, including same-period maximum comparisons. It also checks
the coprime literal density-changing example, the full finite closing-window
domains for the rank witnesses and named controls, and all 792 same-cell
words for the coprime 233 control.

The 28-cell native census and the exact equal-half and unmodified-subsequence
domains are recomputed; stored counts are claimed mathematical outputs to be
matched, not cached success. The Python driver certifies the native integer
bounds before execution and checks coverage against binomial coefficients.

Assets hold complete accepted source words and states (`support.json`,
`ranks.json`, `coprime.json`) and the declared finite observations
(`census.json`, `probes.json`). Witnesses were found by bounded exponent-word
and changed-forcing cycle searches. The verifier establishes the needed
properties directly and does not need those discovery searches. None of the
stored output summaries or executable caches is used as a success warrant.

The [[research/g0_cycles/trace_integrality/finite_tests|finite-test page]]
states the domains and conclusions. The universal trace, scalar-lattice,
closing-window and twisted-order statements rest on their written proofs.
This is author evidence, not an independent verification or a proof of L526.
