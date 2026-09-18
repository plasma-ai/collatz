---
name: theory/g1_tower/L611_ess_uniform_count_import_row/evidence/verify
desc: |
  L611's verification lane: refutation_review_73184abac/ holds the
  retained record of the independent post-repair pass on the repaired
  row (report with verdict refutation-failed, the reviewer's disjoint leg
  with its run sheet and text inputs, the separately spawned grader's
  grade PASS asserting tier 1, the root seat's countersign of the earlier
  booking); main.py is the keeper harness of the earlier pre-repair pass,
  whose verdict on the then-card was refuted-as-stated on the carrier-seam
  note, and not this row's record.
tags: []
sources: []
created: 2026-07-30T19:22:50Z
updated: 2026-09-18T04:50:52Z
---

# theory/g1_tower/L611_ess_uniform_count_import_row/evidence/verify

[[theory/g1_tower/L611_ess_uniform_count_import_row/evidence/_index|..]]

[[theory/g1_tower/L611_ess_uniform_count_import_row/evidence/verify/main.py|main.py]]: ...

[[theory/g1_tower/L611_ess_uniform_count_import_row/evidence/verify/refutation_review_73184abac/_index|refutation_review_73184abac/]]: The retained record of L611's independent post-repair verification at
subject revision 73184abac, copied from git history: the reviewer's
report on the five-row batch (L611 third; verdict refutation-failed)
with its structurally disjoint L611 leg, run sheet and regenerated text
inputs, and the separately spawned grader's grade (PASS, tier 1
asserted under five refiling conditions, met here); the author's node's
own earlier booking of tier 1 on the same report is recorded as void,
and the root seat's countersign of that booking is retained as the
earlier non-author confirmation.

***

The verification lane for L611. `refutation_review_73184abac/` is the
record of the independent post-repair pass on the repaired row at subject
revision `73184abac139bc17170eb233fae1fc499986b086`; its filing page names
the paths read, quotes the verdict and the grade, identifies the reviewer
and the grader by role and by model where disclosed, gives the rerun lines
of the reviewer's leg `verify_l611_repair.py` with their exit codes, records
the author's node's own earlier grade as void and the root seat's
countersign of that booking as the earlier non-author confirmation, and
records the dependency reading. `main.py` beside it is the keeper harness
delivered by the earlier pass on the PRE-repair card (freeze pin 837cce4d),
whose verdict on the then-card was refuted-as-stated on the carrier's eq
(1.3) index-set note -- the frozen Evertse 2004 carrier prints {1..r}, not
{1..n}, so the card's "same nondegeneracy convention" note was false --
while the ESS Theorem 1.1 import, the Evertse–Győry precursor, the B_W
specialization and the count-only scope survived; the repaired card
consumed those findings, and the pass of record also reran this keeper at
the pin with its advertised counts. It checks the same finite seams on a
disjoint route (prime-factor synthesis and a balanced product tree,
fraction-free rank elimination, closed-form anchor generation) and warrants
nothing by itself for the current row.

Exact rerun of the keeper from this directory:

```sh
python3 main.py --saturation-max-n 2000 --max-factor-w 4
```

GREEN prints `checks: 9/9` and `RESULT PASS` with exit code 0, listing
all twelve saturation rows 2^N-1, 2^N-3, 2^N-5 for
N in {64, 257, 1024, 2000}. The named failing inputs — `--mutation
rank-two` (advertise rank two at W=1), `--mutation n-ge-3` (impose the
forbidden n >= 3 restriction), `--mutation carry-sign` (reverse the
normalized Mersenne carry) — each print `RESULT FAIL` and exit nonzero.
All decisions use exact `int` or `fractions.Fraction`.
