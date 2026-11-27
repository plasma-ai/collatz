---
name: research/models_computation/exact_invariants_and_burst_ranks/evidence
desc: "Exact rational partial-chart margins, complete outgoing trajectory closure and finite equal-successor quotient checks."
tags: []
sources: []
created: 2026-10-26T06:09:39Z
updated: 2026-10-26T06:09:39Z
---

# research/models_computation/exact_invariants_and_burst_ranks/evidence

[[research/models_computation/exact_invariants_and_burst_ranks/_index|..]]

[[research/models_computation/exact_invariants_and_burst_ranks/evidence/main.py|main.py]]: ...

***

The input `assets/partial_affine_chart.json` is the exact rational table
found by finite linear feasibility on odd units at most 63. The checker
uses no solver: it reads every coefficient as a fraction, verifies the
nonnegative-ray conditions, enumerates all 255 nonterminal sources with
run lengths one through eight, and checks all 95 covered inequalities.
It explicitly counts the 160 omitted edges, including 127->1093.

Every original source is then iterated to 1 with a failure guard at 256
bursts. Exhausting the guard fails the check and classifies nothing. The
actual maximum is 40, and the union has 610 source edges and 370 units.
The seven-burst affine obstruction is checked as part of that union.

The quotient check reconstructs all 479 observed source classes and directly
iterates all 1454 representatives of those classes. The general quotient
identity is the algebraic argument in the research page; the finite census
checks only this exact panel. The path 27->31->121->91 additionally checks
the failure of a correction depending only on run length.

From the repository root:

    uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/evidence/main.py

Runtime is a few seconds or less. Dependencies are the standard library and
shared evidence harness. No generated output is required or written, checks
remain active under Python optimization, and partial feasibility is not
extrapolated to a global rank.
