---
name: theory/g1_tower/L3896_saturated_symmetric_powers/evidence
desc: "Exact symmetric Gram and companion quadratic checks on complete original-source contact lattices."
tags: []
sources: []
created: 2026-10-28T06:19:35Z
updated: 2026-10-28T06:19:35Z
---

# theory/g1_tower/L3896_saturated_symmetric_powers/evidence

[[theory/g1_tower/L3896_saturated_symmetric_powers/_index|..]]

[[theory/g1_tower/L3896_saturated_symmetric_powers/evidence/main.py|main.py]]: ...

***

From the repository root, run:

    uv run --no-sync python wiki/theory/g1_tower/L3896_saturated_symmetric_powers/evidence/main.py

The same command with `python -O` retains every check. Runtime is
seconds on a workstation. The shared full-prefix evidence uses Python
integers, reduced rationals, python-flint and the shared Checker. Paths
resolve from the retained files, with no private inputs.

The checked clauses are the tensor projection bound, symmetric Gram
matrix and shortest-root comparison through degree five at thirteen
actual normal cuts, for 520 exact tensor cases. Another 54 primitive
quadratic cases check the directional-derivative content divisor and
the root-aligned polynomial gain bound used in the research comparison.
The sources are positive-three seeds 27 and 6171, signed-three seed 17
and five's seed 7, with their full prefixes and unique weighted metrics.

The all-order index and norm theorem is proved in `_proof.md`; the
finite domain neither establishes a cofinal shortest-root premise nor
excludes a direct polynomial outside the induced lattice. Every failed
obligation produces a nonzero exit, including under optimization.
This is author evidence, not an independent tier.
