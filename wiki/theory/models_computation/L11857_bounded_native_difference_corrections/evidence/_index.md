---
name: theory/models_computation/L11857_bounded_native_difference_corrections/evidence
desc: "Exact bounded-correction games and fixed positive alternating sources for eight correction budgets."
tags: []
sources: []
created: 2026-10-29T07:08:08Z
updated: 2026-10-29T07:08:08Z
---

# theory/models_computation/L11857_bounded_native_difference_corrections/evidence

[[theory/models_computation/L11857_bounded_native_difference_corrections/_index|..]]

[[theory/models_computation/L11857_bounded_native_difference_corrections/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/models_computation/L11857_bounded_native_difference_corrections/evidence/main.py`.
The same command with `python -O` retains every check. No files, network or
extra dependencies are required beyond the repository's `tools` package.
Both default and `--quick` check B=0,1,4,16,64,256,1024,4096, with exact
integers and fractions, in about a second on one thread.

For each budget the program checks the explicit obstruction inequality,
enumerates every bounded correction state and constructs one unchanged
positive native source for the complete alternating window. It also checks
the two-phase divisibility obstruction. It does not prove infinite native
exclusion; the uniform correction statement has the separate written proof.
