---
name: theory/g1_tower/L3605_ordered_primitive_packing_obstruction/evidence
desc: Exact dyadic transfer counts establish the capped tile mean, with a separate refined-grid check on small partitions.
tags: []
sources: []
created: 2026-10-26T23:45:38Z
updated: 2026-10-26T23:45:38Z
---

# theory/g1_tower/L3605_ordered_primitive_packing_obstruction/evidence

[[theory/g1_tower/L3605_ordered_primitive_packing_obstruction/_index|..]]

[[theory/g1_tower/L3605_ordered_primitive_packing_obstruction/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3605_ordered_primitive_packing_obstruction/evidence/main.py
```

The retained finite input is W=24, T=16 and b=9,...,13. The program
recomputes all transition counts on the circle of length six using
unsigned integers, checks the exact mean and the rational margin above
one hundredth, and checks the transfer against refined-interval enumeration
on four smaller partitions. It uses no sampled statistics or cached output.
The proof supplies the passage from this finite integral to every fixed bank.

Expected runtime is under a minute and peak memory below two GiB. Count
and sum widths are justified explicitly. Failures return nonzero under
normal and optimized Python. The finite arithmetic supports author standing;
it is not an independent verification record.
