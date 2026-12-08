---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13654_erdos_szemeredi/evidence
desc: |
  Structural checks for L13654: exact h-fold sumset and product-set sizes on
  arithmetic and geometric progressions, 0 in A edge case for ManyTerms, and
  tower-9 inner-argument formulas.
tags: []
sources: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13654_erdos_szemeredi/evidence

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13654_erdos_szemeredi/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13654_erdos_szemeredi/evidence/main.py|main.py]]: Runnable structural and instance checks for L13654.

***

Run from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13654_erdos_szemeredi/evidence/main.py
```

Exit status 0 means every check passed. The script reads no external files and writes no files.

**What is checked.**

1. Exact `sums_h(A)` and `prods_h(A)` cardinalities on an arithmetic progression `{1, ..., k}` (small sumset, large product set) and a geometric progression `{2^0, ..., 2^(k-1)}` (small product set, large sumset).
2. Edge case `A = {0}` and `A = {0, 1, 2, 4}` for `ManyTerms`, verifying `max(|sums_h(A)|, |prods_h(A)|) >= 1` and non-collapse.
3. Exact inner arguments of `tower(9, ...)` for `ThreeSets` and `ManyTerms`.

**What the run cannot show.** `L13654` is a provisional statements-only import whose proof is unreleased; finite checks verify only the definitions and small test sets.
