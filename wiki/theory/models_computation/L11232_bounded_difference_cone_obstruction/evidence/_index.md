---
name: theory/models_computation/L11232_bounded_difference_cone_obstruction/evidence
title: "Evidence for the bounded-difference cone obstruction"
desc: "Complete binary words, exact dual samples and fully paid sparse repairs for three members of the quantified obstruction family."
tags: []
sources: []
created: 2026-10-29T06:05:16Z
updated: 2026-10-29T06:05:16Z
---

# Evidence for the bounded-difference cone obstruction

[[theory/models_computation/L11232_bounded_difference_cone_obstruction/_index|..]]

[[theory/models_computation/L11232_bounded_difference_cone_obstruction/evidence/main.py|main.py]]: ...

***

From the repository root run
`uv run --no-sync python wiki/theory/models_computation/L11232_bounded_difference_cone_obstruction/evidence/main.py`.
It constructs the entire words for d=2,3,4 with lengths517,20320,1017907,
checks every digit and every sparse repair residual, tests the dual identity
at the stated boundary and interior columns, and checks every specified
difference order at both boundaries. Expected runtime is about a minute.

Native endpoint replay and full primitive pricing are performed only at
d=2,3. The d=4 native existence follows from the written CRT proof;
no million-step native endpoint replay is asserted. The general generating
identity supplies all untested columns and all d. Finite sampling is not
the proof of the quantified obstruction.

The common implementation is retained in
[[research/models_computation/source_arithmetic_tools/logarithms/evidence/_index|the research evidence that also checks repairs outside the excluded cones]].
It needs only repository paths, tools and python-flint, uses integer and
rational arithmetic, and remains active under optimized Python. No
independent tier or uniform useful-row supplier follows.
