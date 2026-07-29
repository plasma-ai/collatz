---
name: wall/wallb/d4_d5/L560_affine_collapse_repair/evidence/verify
desc: |
  Adopted keeper harness from the fresh-context whole-row
  verification of L560 (charged to refute; verdict
  refuted-as-stated): statement (iv)'s "the word<->class bijection
  is identical" is false — the 15 pairs of maps differ at s <= 4
  and the anchors differ mod 4 — while per-(q, c) bijectivity, the
  prices, the twin transport, and the off-E verdict survived. Exit
  0 = all legs pass, including the checks encoding the refutation.
tags: []
sources: []
created: 2026-07-27T16:35:11Z
updated: 2026-07-27T16:35:11Z
---

# wall/wallb/d4_d5/L560_affine_collapse_repair/evidence/verify

[[wall/wallb/d4_d5/L560_affine_collapse_repair/evidence/_index|..]]

[[wall/wallb/d4_d5/L560_affine_collapse_repair/evidence/verify/README.txt|README.txt]]:
provenance and rerun instructions: the pinned commit, per-leg summaries with
their structural-disjointness notes, and the leg 5 verbatim-rerun recipe.

[[wall/wallb/d4_d5/L560_affine_collapse_repair/evidence/verify/leg1_affine_stepwise.py|leg1_affine_stepwise.py]]:
clause (i) by a structurally disjoint route: label sequences rebuilt by the
one-step transport recurrence — never forming q^i or C_i — against true
orbits, both signs, all six (q, c); the closed form cross-checked on the same
orbits.

[[wall/wallb/d4_d5/L560_affine_collapse_repair/evidence/verify/leg2_ledger_unaligned.py|leg2_ledger_unaligned.py]]:
clause (ii): every layer class derived by its own modular solving and counted
on unaligned windows by definition-scan and closed-form floor arithmetic;
pairwise disjointness and the exact prices including 170 mod 512 and 13/512
at K = 1, T = 7; the refuted L204 figures fail by count.

[[wall/wallb/d4_d5/L560_affine_collapse_repair/evidence/verify/leg3_sign_family.py|leg3_sign_family.py]]:
clause (iv), the refutation leg: twin transport and the per-(q, c) anchor
sheet reproduced, then every one of the 15 pairs of distinct (q, c) word maps
exhibited differing at s <= 4 (the all-ones anchors already differ mod 4) —
the leg passes by encoding the refutation.

[[wall/wallb/d4_d5/L560_affine_collapse_repair/evidence/verify/leg4_noneating_aptail.py|leg4_noneating_aptail.py]]:
clause (iii): each layer type meets every residue class mod odd M exactly
once over unaligned w-intervals, and AP-tail instances sit in the 1/M band,
strictly positive, with the density-0 (perfect squares) probe to 10^12.

[[wall/wallb/d4_d5/L560_affine_collapse_repair/evidence/verify/report.txt|report.txt]]:
the graded whole-row verification report (verdict refuted-as-stated):
per-clause grades, the refutation locus, and the surviving clauses.

[[wall/wallb/d4_d5/L560_affine_collapse_repair/evidence/verify/run_all.sh|run_all.sh]]:
runner: legs 1-4 plus leg 5, the author evidence rerun verbatim from frozen
bytes at the pin; exit 0 = all legs pass.

***

**Provenance.** Written by an isolated fresh-context verifier
commissioned to refute the whole displayed L560 statement at frozen pin
`1daf126307b33f8a11b2d1582d6b5690043c82c0`, reading committed bytes only
(`git archive`/`git show` from the pin, never a working tree). Adopted
here by the commissioning manager (legs verbatim; the runner adapted
only to run from this corpus home with no machine-local paths); the
graded report is preserved beside the legs as `report.txt`.

**What it establishes.** The refutation locus, by exact enumeration:
the six word<->class maps on `Z/2^s` are each bijections onto `{0,1}^s`
(Lemma 8(a)'s bijectivity argument is correct) but are pairwise DISTINCT
— every one of the 15 pairs of distinct `(q, c)` differs at `s <= 4`,
witness `word(1)` at `s = 2` equal to `(1, 0)` under `(3, +1)` and
`(1, 1)` under `(5, +1)` — and the displayed sentence's own anchor
formula `-c inv(q - 2) mod 2^s` sends the all-ones word to classes that
differ across the six, so the sentence refutes itself. The evidence
module's cross-`(q, c)` comparison is a dead branch that can never fire
once bijectivity holds (the coverage note described a check the code
cannot perform). Every other clause survived: the finite-depth affine
transport (leg 1, structurally disjoint route), the exact ledger prices
and disjointness including `170 mod 512` and `13/512` at `K = 1, T = 7`
(leg 2), the twin transport and per-`(q, c)` anchor sheet (leg 3), the
AP-tail non-eating shares (leg 4), and the author evidence reruns green
from pinned bytes (leg 5). Family-uniformity of word-defined budgets is
rescuable from per-`(q, c)` bijectivity alone — the successor row
carries that repair.

**Running it.** `bash run_all.sh` (exit 0 = all legs pass; ints and
exact fractions only; per-leg rerun instructions in `README.txt`).
