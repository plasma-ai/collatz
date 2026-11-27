---
name: theory/g1_tower/L3446_cofinal_pade_evaluation_rank/evidence
desc: Exact finite rank interfaces, rational controls and a lacunary multiplier-five example.
tags: []
sources: []
created: 2026-10-27T02:00:00Z
updated: 2026-10-27T02:18:18Z
---

# theory/g1_tower/L3446_cofinal_pade_evaluation_rank/evidence

[[theory/g1_tower/L3446_cofinal_pade_evaluation_rank/_index|..]]

[[theory/g1_tower/L3446_cofinal_pade_evaluation_rank/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3446_cofinal_pade_evaluation_rank/evidence/main.py
```

The driver reconstructs zero, geometric, factorial-supported, alternating and
bounded-digit carry series. For degrees 3 through 15 it compares the exact
dimension difference with evaluation rank at 1, -1, 2/3 and 256/6561. It also
checks the degree/order obstruction, the three rational constant-bank controls,
and the cross determinant of the abstract multiplier-five lacunary example at
three orders. The factorial profile distinguishes cofinal from eventual rank.

The declared repository environment supplies python-flint. Arithmetic is exact;
all checks use the shared Checker and remain active under python -O. The quick
option leaves these small grids unchanged. The run takes seconds. The
all-order theorem rests on the overlapping-space proof, not the finite grid.
No private input or cached output is required.
