---
name: research/g0_cycles/trace_integrality/source_transport/evidence
desc: "Exact self-contained evidence for L2644-L2647, all retained source words and complete declared finite transport domains."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T16:55:54Z
---

# research/g0_cycles/trace_integrality/source_transport/evidence

[[research/g0_cycles/trace_integrality/source_transport/_index|..]]

[[research/g0_cycles/trace_integrality/source_transport/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/trace_integrality/source_transport/evidence/main.py
```

The default checks every declared domain; no quick mode is supplied.
Runtime is below five minutes and memory below four GiB in the
prepared environment. Arithmetic uses exact Python integers and
fractions. tools.Checker and evidence_parser keep obligations active
under optimized Python, and failure exits nonzero. No installation,
network access, external working tree or disposable input is needed.

The [[research/g0_cycles/trace_integrality/source_transport/tests|owner
page]] specifies complete domains, samples and controls. Helpers in
util/ reconstruct source rows, unit blocks, unbounded-family instances,
fixed-residual bounds, full algebra multipliers, signed mass equations,
trace rows, word decoding and original rank. Every output consumed
by another helper is unconditionally regenerated earlier in the same
run. Outputs under output/ are ignored and are never acceptance input.

The exact retained inputs are assets/controls.json (13 literal source
words), assets/near_sources.json (three complete larger words and
their exact expected data), and assets/finite_counts.json (aggregate
finite expectations and exact arithmetic witnesses). Every asserted
value is recomputed, not read as a success receipt. The multilevel
rank sampling uses a declared deterministic seed; it is not described
as exhaustive.

The proof pages of L2644-L2647 supply the unbounded arguments and
the limitations of each conclusion. This checker does not prove the
ordinary-source target supplier or warrant an independent tier.
