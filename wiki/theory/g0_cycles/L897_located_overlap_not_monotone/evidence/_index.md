---
name: theory/g0_cycles/L897_located_overlap_not_monotone/evidence
desc: |
  Exact reconstruction of the two first-split tables and their
  positive rational increments. Half-word composition is checked
  against the defining sum over positions; no floating arithmetic.
tags: []
sources: []
created: 2026-10-20T23:39:44Z
updated: 2026-10-20T23:39:44Z
---

# theory/g0_cycles/L897_located_overlap_not_monotone/evidence

[[theory/g0_cycles/L897_located_overlap_not_monotone/_index|..]]

[[theory/g0_cycles/L897_located_overlap_not_monotone/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python` followed by this folder's `main.py` path
from the repository root. Default and `--quick` check the same two
finite witnesses in a few seconds. The driver uses the standard library
and `tools.Checker`, writes no files, and retains its checks under
`python -O`.

`assets/first_splits.json` records the exact cell data, the counts in
each located half-law, and the two reduced fractions. The table columns
are `j,n_L,n_R,l_0,l_1,r_0,r_1`. Every row is regenerated from the
literal carry definition. Missing fibers, changed conductor offsets,
shifted split boundaries, or changed expected fractions fail the check.

The proof covers these finite counterexamples only. It gives no
eventual estimate, independent tier, or cycle exclusion.
