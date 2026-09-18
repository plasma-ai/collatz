---
name: theory/g2_divergence/div/L329_inblock_dwell_rigidity/evidence/verify/refutation_review_01e88d5a0/planted
desc: |
  The six planted controls of the L329 review: one-line-mutated copies of
  the frozen evidence/main.py at 01e88d5a0 with the reviewer's recorded
  quick-mode outputs -- b_j shifted by one, the W dynamic program's seed
  corrupted, the certificate loosened to 2^80 < 3^50, E_min raised by one,
  the no-222 bound tightened to 2^{j+5}, and the delta(20) bound tightened
  to 1/20000 -- each failing the harness with exit 1.
tags: []
sources: []
created: 2026-09-18T11:30:00Z
updated: 2026-09-18T11:30:00Z
---

# theory/g2_divergence/div/L329_inblock_dwell_rigidity/evidence/verify/refutation_review_01e88d5a0/planted

[[theory/g2_divergence/div/L329_inblock_dwell_rigidity/evidence/verify/refutation_review_01e88d5a0/_index|..]]

[[theory/g2_divergence/div/L329_inblock_dwell_rigidity/evidence/verify/refutation_review_01e88d5a0/planted/p1.out|p1.out]]: ...

[[theory/g2_divergence/div/L329_inblock_dwell_rigidity/evidence/verify/refutation_review_01e88d5a0/planted/p1.py|p1.py]]: ...

[[theory/g2_divergence/div/L329_inblock_dwell_rigidity/evidence/verify/refutation_review_01e88d5a0/planted/p2.out|p2.out]]: ...

[[theory/g2_divergence/div/L329_inblock_dwell_rigidity/evidence/verify/refutation_review_01e88d5a0/planted/p2.py|p2.py]]: ...

[[theory/g2_divergence/div/L329_inblock_dwell_rigidity/evidence/verify/refutation_review_01e88d5a0/planted/p3.out|p3.out]]: ...

[[theory/g2_divergence/div/L329_inblock_dwell_rigidity/evidence/verify/refutation_review_01e88d5a0/planted/p3.py|p3.py]]: ...

[[theory/g2_divergence/div/L329_inblock_dwell_rigidity/evidence/verify/refutation_review_01e88d5a0/planted/p4.out|p4.out]]: ...

[[theory/g2_divergence/div/L329_inblock_dwell_rigidity/evidence/verify/refutation_review_01e88d5a0/planted/p4.py|p4.py]]: ...

[[theory/g2_divergence/div/L329_inblock_dwell_rigidity/evidence/verify/refutation_review_01e88d5a0/planted/p5.out|p5.out]]: ...

[[theory/g2_divergence/div/L329_inblock_dwell_rigidity/evidence/verify/refutation_review_01e88d5a0/planted/p5.py|p5.py]]: ...

[[theory/g2_divergence/div/L329_inblock_dwell_rigidity/evidence/verify/refutation_review_01e88d5a0/planted/p6.out|p6.out]]: ...

[[theory/g2_divergence/div/L329_inblock_dwell_rigidity/evidence/verify/refutation_review_01e88d5a0/planted/p6.py|p6.py]]: ...

***

Each `p<n>.py` is the frozen `evidence/main.py` at `01e88d5a0` with one line
changed, and `p<n>.out` is the reviewer's recorded output of
`python3 p<n>.py --quick`. The copies carry the frozen program's own
docstring, which describes the unmutated checks. The mutation in each, by the
line of the copy:

- `p1.py`, line 71: `b_of` returns `(2 ** (j + 2) - 2) // 3 + 1` (b_j shifted
  by one); the letter dichotomy and the complement identity fail (2 of 21).
- `p2.py`, line 131: the W dynamic program's m = 1 seed reads
  `ends_1, ends_2, ends_22 = 1, 1, 1`; the four W checks fail (4 of 21).
- `p3.py`, line 259: the certificate reads `2**80 < 3**50`; that check fails
  (1 of 21).
- `p4.py`, line 179: `E_min` returns `m + m // 2 + 1`; the reference-orbit E
  bracket, the L*(12..16) table and the census fence fail (3 of 21), while the
  pin and R_j(L) legs of the same reference-orbit check stay green (report
  Finding 5).
- `p5.py`, line 113: the no-222 bound reads `2 ** (j + 5)`; the exclusions
  check fails (1 of 21).
- `p6.py`, line 256: the delta(20) comparison reads `86016 * 20000 < 3**19`;
  that check fails (1 of 21).

The copies import the shared package as the frozen program does, so they run
from the repository root with it importable:

```sh
PYTHONPATH=. python3 collatz/theory/g2_divergence/div/L329_inblock_dwell_rigidity/evidence/verify/refutation_review_01e88d5a0/planted/p1.py --quick
```

and likewise `p2.py` to `p6.py`. Each exits 1 and ends with a `FAILURES (k of
21 checks): ...` line naming the checks above, as its `.out` records; at this
filing all six reran with output identical to the filed files. The frozen
`evidence/main.py` they mutate is unchanged since `01e88d5a0`.
