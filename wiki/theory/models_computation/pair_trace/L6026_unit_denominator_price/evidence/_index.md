---
name: theory/models_computation/pair_trace/L6026_unit_denominator_price/evidence
desc: "Exact unit clearing, finite envelope equality, failed-unit prepends and both control maps."
tags: []
sources: []
created: 2026-10-27T02:50:00Z
updated: 2026-10-27T03:09:13Z
---

# theory/models_computation/pair_trace/L6026_unit_denominator_price/evidence

[[theory/models_computation/pair_trace/L6026_unit_denominator_price/_index|..]]

[[theory/models_computation/pair_trace/L6026_unit_denominator_price/evidence/main.py|main.py]]: ...

***

Run the complete deterministic check from the repository root:

```sh
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6026_unit_denominator_price/evidence/main.py
```

Both default and quick mode run the full stated finite check. It uses
Python integers and exact fractions, normally finishes within seconds,
and writes no output files. Failure is nonzero even under Python `-O`.
The shared local implementation is in the guarded-head research
owner's `evidence/util/` directory; no private paths or source
transcriptions are executable inputs.

The check covers all 13797 positive-unit endpoint/word pairs with
endpoint at most 40 and length at most 8, every unit suffix cut,
finite-cap envelope equality, and five prepended words per failed-unit
case. It also checks 1778 minus-three and 2032 plus-five pairs and
the minus-cycle repetition formula. These finite grids supplement
the universal algebraic proof; no all-start donor theorem is tested.

These are author checks. They confer no independent tier; infinite
quantifiers and all-length reductions use the written argument.
