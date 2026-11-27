---
name: theory/g1_tower/L3384_formal_h1_full_source_rank/evidence
desc: |
  Exact rational determinant checks for the all-order quadratic-depth
  source-rank formula and the interior pd comparison.
tags: []
sources: []
created: 2026-10-26T15:40:00Z
updated: 2026-10-26T15:47:18Z
---

# theory/g1_tower/L3384_formal_h1_full_source_rank/evidence

[[theory/g1_tower/L3384_formal_h1_full_source_rank/_index|..]]

[[theory/g1_tower/L3384_formal_h1_full_source_rank/evidence/main.py|main.py]]: ...

***

Run from the repository root:

~~~sh
uv run --no-sync python wiki/theory/g1_tower/L3384_formal_h1_full_source_rank/evidence/main.py
~~~

The default run uses exact rational arithmetic from python-flint and
checks orders n=1,3,4,6,9,12 at c=3 and c=5. It also checks the
anchor-score formula and interior comparison for the first 30 runs.
It takes a few seconds and needs no retained data or output files.
Checks remain active under `python -O`. The all-order proof is on
the [proof page](../_proof.md); the finite checks alone do not prove
formal H1 or exclude a positive integer realizer.
