---
name: theory/g1_tower/L3161_contiguous_grouping_obstruction/evidence
desc: |
  Exact boundary-pole cancellation and primitive normalization over
  contiguous partitions, with restart and finite-gain controls.
tags: []
sources: []
created: 2026-10-26T05:36:04Z
updated: 2026-10-26T05:37:46Z
---

# theory/g1_tower/L3161_contiguous_grouping_obstruction/evidence

[[theory/g1_tower/L3161_contiguous_grouping_obstruction/_index|..]]

[[theory/g1_tower/L3161_contiguous_grouping_obstruction/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3161_contiguous_grouping_obstruction/evidence/main.py
```

The full domain also runs under `python -O`, using the shared `Checker` and
exact integers and rational numbers. There are no assets, random inputs,
external processes or required output files. Runtime is a few seconds.
Failure gives a nonzero exit. There is no reduced mode.

At each q=2,...,12, enumerate all 2^q-1 nontrivial contiguous partitions
of the q+1 compressed coordinates, including those that merge the leading
term. The 8,177 partitions test the exact coefficient content, retained
boundary denominators, signed values, prefix restart and common dyadic
factor. The partitions with the leading coordinate separate also check the
fixed-Y evaluation-gcd restriction, exact primitive outside product and
coarse valuation-spread bound. A legal finite realizer includes an extra
plateau so that the restart's look-ahead condition is actually tested.

The denominator separation calculation checks every pair of depths from
2 through 81. A mutation guard verifies that omitting the retained pole
h_3=11 changes the coefficient gcd. The finite-gain screen at
(q,j)=(4,2),(6,3),(8,4),(10,5) constructs two exact positive realizers of
the SAME finite word, with outside common divisor respectively 1 and the
full carry-only factor. It replays the resets after the CRT adjustment.
The full factors have bit lengths 35,74,128,196.

Bounded-depth reset cycles of 3x+1, 3x-1 and 5x+1 are preserved. The
complete checker records 60,839 named checks; this count includes local
identity checks and does not measure the strength of the mathematical
conclusion.

The owner is [[theory/g1_tower/L3161_contiguous_grouping_obstruction/_index|L3161's uniform grouping obstruction]].
The dense-boundary lcm estimate and the infinite minimization theorem are
proved in prose, not inferred from the finite table. The evidence does not
certify the h=3 seed's integrality or irrationality, a moving-start supplier,
arbitrary signed coordinate transformations, or L527.
