---
name: library/terras_1976_stopping_time_problem/evidence/verify/source_fidelity_1743/source_map
desc: |
  Printed-page mapping and reproducible Poppler image instructions for the Terras source-fidelity review.
tags: []
sources: []
created: 2026-09-11T01:51:24Z
updated: 2026-09-11T01:51:40Z
---

# library/terras_1976_stopping_time_problem/evidence/verify/source_fidelity_1743/source_map

This map accompanies [the review](_index.md). It identifies the Terras article within the
held seven-sheet PDF and the source images used for the focused comparison.
The article is Riho Terras, *A stopping time problem on the positive integers*,
*Acta Arithmetica* 30 (1976), 241-252.

Canonical source:
`collatz/library/terras_1976_stopping_time_problem/terras_1976_stopping_time_problem.pdf`

SHA-256:
`2b9c296a05541c5b52f63482a09982519546eba36f581bddd853af6ca014bf89`

Every Terras page in this table was visually inspected from an independent
Poppler rendering at 180 dpi. Neighboring-article halves were not used as
mathematical source material.

| PDF sheet (one-based) | Left half | Right half | Relevant Terras material |
| --- | --- | --- | --- |
| 1 | Neighboring article, printed 240 | Terras printed 241 | Article identity; N, X, T, T^0; Definition 0.1; chi(0), chi(1); introductory F definition |
| 2 | Terras 242 | Terras 243 | X_i; Theorem 1.1; encoding; Theorem 1.2 and proof; Corollaries 1.3-1.4; equation (3); Definition 1.5 |
| 3 | Terras 244 | Terras 245 | Fixed-coset statements; Theorem 1.9; Definition 1.10; Theorem 1.11 and proof; equation (6); Definitions 1.12-1.13; Theorem 1.14 |
| 4 | Terras 246 | Terras 247 | Theorem 1.14 proof; Corollaries 1.15-1.16; Theorem 1.17 and proof; equations (12)-(14); Table A; Theorem 2.1 begins |
| 5 | Terras 248 | Terras 249 | Theorem 2.1 word construction; Table B; Theorem 2.2; Corollary 2.3; Theorem 2.4 greedy sequence |
| 6 | Terras 250 | Terras 251 | Corollary 2.5; extremizing encoding; Theorem 2.6; Corollaries 2.7-2.8; Conjecture 2.9; Theorem 2.10; Table C |
| 7 | Terras 252 | Neighboring article | Finite agreement discussion, loops, history, references |

Printed pp. 241-252 were searched for an explicit all-ones-word identification
with -1 modulo 2^k and an explicit v_2(z+1) = k run-start statement. The result
was not located within these pages, as explained in the report. No broader
literature-absence claim is made.

## Reproduce the images

From the repository root, with Poppler installed, choose an output directory
outside tracked content and render the canonical source. For example:

```sh
mkdir -p tmp/terras_source_fidelity_1743
pdftoppm -png -r 180 \
  collatz/library/terras_1976_stopping_time_problem/terras_1976_stopping_time_problem.pdf \
  tmp/terras_source_fidelity_1743/terras_sheet
```

The separate larger inspections used PDF sheet 3 at 300 dpi with the following
crop coordinates. Coordinates are pixels from the top-left corner of the
rendered full sheet; W and H are crop width and height. These are inspection
crops, not complete article pages.

| Crop | x | y | W | H | Purpose |
| --- | --- | --- | --- | --- | --- |
| Definition 1.10 / Theorem 1.11 | 160 | 1490 | 1530 | 785 | Confirm the finite mass, sampling interval, and survival inequality in equation (5) |
| Equation (6) | 1900 | 360 | 1500 | 330 | Confirm >= on tau, strict > on lambda, denominator 2^k, and last index k-1 |

To reproduce a crop, supply those coordinates with `-f 3 -l 3 -singlefile
-png -r 300 -x X -y Y -W W -H H` to `pdftoppm`, followed by the same source PDF
and an output prefix in the chosen directory. No OCR or author-created images
are needed. Source-image hashes are not mathematical inputs: the identified
primary PDF and this mapping suffice to reproduce the inspected content.
