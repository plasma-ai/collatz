---
name: theory/wall/wallb/d4_d5/L560_affine_collapse_repair/evidence/verify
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
updated: 2026-09-05T00:54:50Z
---

# theory/wall/wallb/d4_d5/L560_affine_collapse_repair/evidence/verify

[[theory/wall/wallb/d4_d5/L560_affine_collapse_repair/evidence/_index|..]]

[[theory/wall/wallb/d4_d5/L560_affine_collapse_repair/evidence/verify/README.txt|README.txt]]: ...

[[theory/wall/wallb/d4_d5/L560_affine_collapse_repair/evidence/verify/leg1_affine_stepwise.py|leg1_affine_stepwise.py]]: ...

[[theory/wall/wallb/d4_d5/L560_affine_collapse_repair/evidence/verify/leg2_ledger_unaligned.py|leg2_ledger_unaligned.py]]: ...

[[theory/wall/wallb/d4_d5/L560_affine_collapse_repair/evidence/verify/leg3_sign_family.py|leg3_sign_family.py]]: ...

[[theory/wall/wallb/d4_d5/L560_affine_collapse_repair/evidence/verify/leg4_noneating_aptail.py|leg4_noneating_aptail.py]]: ...

[[theory/wall/wallb/d4_d5/L560_affine_collapse_repair/evidence/verify/report.txt|report.txt]]: ...

[[theory/wall/wallb/d4_d5/L560_affine_collapse_repair/evidence/verify/run_all.sh|run_all.sh]]: ...

***

**Provenance.** Written by an isolated fresh-context verifier
commissioned to refute the whole displayed L560 statement at frozen pin
`1daf126307b33f8a11b2d1582d6b5690043c82c0`, reading committed bytes only
(`git archive`/`git show` from the pin, never a working tree). Adopted
here by the commissioning manager (legs verbatim; the runner adapted
only to run from this corpus home with no machine-local paths); the
graded report is preserved beside the legs as `report.txt`. The report
and `README.txt` are the verifier's documents, edited in place under
convention 9: the verifier and its branch are written by role, and the
report's independence and filing sections are reduced to their facts (no
incoming-message subscriptions, no message received, the four isolation
facts) without the original's messaging command names, counts, step names
and verdict-delivery line; the subject revision, paths, legs, findings
and verdict are the reviewed text.
Revision `1daf126307b33f8a11b2d1582d6b5690043c82c0` is not in the
repository's history. The reviewed pages at it are preserved as plain
files under `../assets/frozen_subject/`: `_index.md.txt`,
`_proof.md.txt`, `evidence__index.md.txt` and `evidence_main.py.txt`,
each mapped to its original path in `provenance.json` there; the author
program that leg 5 replays is the archive in
`../assets/frozen_author_rerun/`.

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
