---
name: theory/g0_cycles/L2110_recursive_pair_coverage/evidence
desc: "Exact rational replay and a complete reverse-grammar enumeration certify the finite source outside both pair grammars."
tags: []
sources: []
created: 2026-10-26T10:22:00Z
updated: 2026-10-26T10:22:00Z
---

# theory/g0_cycles/L2110_recursive_pair_coverage/evidence

[[theory/g0_cycles/L2110_recursive_pair_coverage/_index|..]]

[[theory/g0_cycles/L2110_recursive_pair_coverage/evidence/main.py|main.py]]: ...

***

Run
`uv run --no-sync python -O wiki/theory/g0_cycles/L2110_recursive_pair_coverage/evidence/main.py`.
The input `assets/recursive_pair_control.json` and helper are retained in
the coupled-excursion research evidence. The input specifies the three B
run lengths; the program reconstructs the affine coefficients and both
physical exponent words without cached rational orbit values.

The finite certificate checks all 456 paired states, the 912-step closure,
the full word's primitive period, ordinary integer differences, odd rational
valuations, the initial noninteger sum, and the exact seed positions. It
then considers every cyclic macro cut and every possible two-run split.
Memoized reverse reductions decide the full concatenation-and-power grammar;
the prose refutation proves completeness and termination of this decision
procedure. Two passing control words exercise both grammars.

Every obligation runs through `tools.Checker` and remains active under
optimized Python. The computation takes seconds. It refutes exactly the
rational coverage statement, and proves no ordinary integer countercycle.
