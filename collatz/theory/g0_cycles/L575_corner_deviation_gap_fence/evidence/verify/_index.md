---
name: theory/g0_cycles/L575_corner_deviation_gap_fence/evidence/verify
desc: |
  Independent verification instruments for L575: main.py contains the
  adversarial harness, frozen-pin author rerun, and planted controls;
  statement_strength_attack.py tests statement strength. report.md records
  the joint four-claim assessment against its frozen revision. These
  instruments assess that revision; corner_rescope/ holds the separate
  independent assessment of the repaired subject.
tags: []
sources: []
created: 2026-07-30T13:12:38Z
updated: 2026-09-05T00:54:50Z
---

# theory/g0_cycles/L575_corner_deviation_gap_fence/evidence/verify

[[theory/g0_cycles/L575_corner_deviation_gap_fence/evidence/_index|..]]

[[theory/g0_cycles/L575_corner_deviation_gap_fence/evidence/verify/README|README]]: Rerun instructions for the independent L575 verifier -- the harness audits a frozen commit, imports no author module in its independent legs, runs the real legs plus every planted negative control, exhibits the statement-strength attack, and re-runs the frozen author evidence from committed bytes.

[[theory/g0_cycles/L575_corner_deviation_gap_fence/evidence/verify/corner_rescope/_index|corner_rescope/]]: Independent harness preserved for L575 -- verify.py runs five exact-integer legs (G2 endpoints at the 138/139 threshold, the strict 4c guard, the frozen author rerun, the window-floor cap s_1 <= 72, and the core cap reproduction), each with a verdict-flipping control; reproducibility_attack.py and twin_consequence_attack.py attack the reproducibility and twin-consequence surfaces. No floating-point value enters a verdict.

[[theory/g0_cycles/L575_corner_deviation_gap_fence/evidence/verify/corner_rescope_report|corner_rescope_report]]: Batch corner re-verification report; subject 1 carries the L575 verdict (refuted-as-stated; mathematical core survived).

[[theory/g0_cycles/L575_corner_deviation_gap_fence/evidence/verify/main.py|main.py]]: ...

[[theory/g0_cycles/L575_corner_deviation_gap_fence/evidence/verify/report|report]]: Batch fresh-context verification report of record covering L573, L574, L575, and L618 -- pre-adjudication refuted-as-stated verdicts recording exactly which legs survived attack and which frozen assertions failed; adjudication belongs to the owning front; no tier motion is asserted.

[[theory/g0_cycles/L575_corner_deviation_gap_fence/evidence/verify/statement_strength_attack.py|statement_strength_attack.py]]: ...

***

Independent verification record for L575. main.py is the adversarial
harness (frozen-pin author re-run plus planted controls) and
statement_strength_attack.py the statement-strength leg; report is the
batch four-claim report of record. corner_rescope/ preserves the later
independent harness, with corner_rescope_report carrying its verdict —
refuted-as-stated, the mathematical core surviving.
Both reports are their verifiers' documents, edited in place under
convention 9, keeping their subject revisions, paths, scope, dates and
verdicts, naming each verifier by role, writing the batch vocabulary
in the corpus's terms (subject, batch) and writing the scratch directories
in the rerun commands as neutral ignored `tmp/` paths.

`main.py`'s author-rerun leg runs the frozen entry point from
`../assets/frozen_subject_2026-07-30/`, the copy of the text of 2026-07-30
retained on 2026-10-03, not from the history.

`statement_strength_attack.py` exhibits the vacuity sentence of
`evidence/util/gap_bound.py` as it stood on 2026-07-30, since removed; it is
declared historical and is not rerun.
