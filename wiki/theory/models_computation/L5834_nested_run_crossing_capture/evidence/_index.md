---
name: theory/models_computation/L5834_nested_run_crossing_capture/evidence
desc: "Literal affine and guard checks, a large integer certificate, exponent CRT, nested odd runs, and control cycles."
tags: []
sources: []
created: 2026-10-27T17:05:00Z
updated: 2026-10-27T17:28:41Z
---

# theory/models_computation/L5834_nested_run_crossing_capture/evidence

[[theory/models_computation/L5834_nested_run_crossing_capture/_index|..]]

[[theory/models_computation/L5834_nested_run_crossing_capture/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/models_computation/L5834_nested_run_crossing_capture/evidence/main.py`.
All inputs and witnesses are embedded. The base original has 6908269
binary digits and is constructed by a binary shift; its certificate
uses only ten forward and 34 inverse steps. Tests for r=2^h-1 keep
the original symbolic and verify its proven guard congruences instead.
Neither finite testing nor binary density is used as a universal
coverage assertion. Guard checks remain active under Python optimization.

The entry point also retains the finite affine-tail compiler that produces
the eleven-edge certificate. With the head PV and eight additional divisions,
strict slope improvement gives binary cost at most eleven for the tail.
The compiler retains every P,U,V choice within those costs, its exact offset,
and the resulting unit guard. This is a finite query, not an outer termination
theorem or a restriction on the complete inverse grammar.
