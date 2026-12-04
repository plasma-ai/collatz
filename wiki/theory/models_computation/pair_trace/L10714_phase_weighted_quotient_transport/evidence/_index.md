---
name: theory/models_computation/pair_trace/L10714_phase_weighted_quotient_transport/evidence
desc: "Saturated phase lattices retain terminal prices and zero-value lifts in exact update tests."
tags: []
sources: []
created: 2026-10-29T04:16:06Z
updated: 2026-10-29T04:17:02Z
---

# theory/models_computation/pair_trace/L10714_phase_weighted_quotient_transport/evidence

[[theory/models_computation/pair_trace/L10714_phase_weighted_quotient_transport/_index|..]]

[[theory/models_computation/pair_trace/L10714_phase_weighted_quotient_transport/evidence/main.py|main.py]]: ...

***

The finite domain includes the same sources 27 and 31 at horizons 22,55,
100,200, with windows (M,h)=(8,14),(22,33),(40,60),(80,120), and a shifted
window k=20,M=14,h=21. The 3x-1 sources 5 and 17, 5x+1 sources 13 and 17,
and translated all-odd starts at horizons 12,22,55 are controls.
Every computed row retains its complete original-source pair, its full gcd,
the phase weights and terminal recurrence. Short rows are checked for zero
endpoint value; a low norm alone is not accepted as a contradiction.

The second domain checks 23 adjacent row updates, including 27/31 with
h=33 and M=20,21,22,23,24,30,40, and seven column extensions:
(6,2,2), (27,8,14), (31,8,14), (27,22,33), (31,22,33), (27,40,60),
(31,40,60), listed as (source,M,new h).
The kernel is saturated using a unimodular Hermite transform of the
transpose. The quotient and zero-value sublattice are separated by another
unimodular transform. Exact weighted nearest-plane and weighted-median
passes improve representatives; their prices are upper bounds, with no
optimality assertion. The source-six price comparison is exact because its
old zero-value freedom has rank one and its new kernel has rank one.

## Execution and limitations

Run `uv run --no-sync python wiki/theory/models_computation/pair_trace/L10714_phase_weighted_quotient_transport/evidence/main.py` from the repository root.
This is the full declared finite domain; there is no quick mode.
Python integers and Fraction, plus the project's python-flint dependency,
are used without floating-point decisions. Typical execution is under one
minute. The program uses `tools.Checker` for active checks, including under
`python -O`, and exits nonzero at the first failure. It reads no external
input. Diagnostic JSON is regenerated under `output/` and is not evidence
by itself. The finite checks do not confer independent review or establish
an untested asymptotic statement.
