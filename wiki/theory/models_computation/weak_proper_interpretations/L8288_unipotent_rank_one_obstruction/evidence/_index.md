---
name: theory/models_computation/weak_proper_interpretations/L8288_unipotent_rank_one_obstruction/evidence
desc: "Exact initialized-carry identities, rank-one polynomial interfaces, and the matched-prefix transfer."
tags: []
sources: []
created: 2026-10-27T21:10:00Z
updated: 2026-10-27T21:13:39Z
---

# theory/models_computation/weak_proper_interpretations/L8288_unipotent_rank_one_obstruction/evidence

[[theory/models_computation/weak_proper_interpretations/L8288_unipotent_rank_one_obstruction/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L8288_unipotent_rank_one_obstruction/evidence/main.py|main.py]]: ...

***

Run `main.py` from the repository root with `uv run --no-sync python`.
The entry point uses the standard library and the shared evidence harness,
has no quick subset, and normally finishes in seconds.

It checks the initialized-carry formula on all mixed blocks of lengths
3, 5 and 7, positive prefixes through 7, and repeat counts through 4.
The transfer is checked directly against shortcut iteration, digit
statistics, and affine state evaluation in examples where the odd map
is a translation only after the first zero. Exact finite differences
check the polynomial interfaces on explicit unipotent matrices of
dimensions two through four. Bounded control cycles are checked too.

These finite interfaces support the written all-parameter argument;
they are neither an independent examination nor a finite search claimed
to prove boundedness. No solver, private artifact or cached output is used.
