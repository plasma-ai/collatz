---
name: theory/g0_cycles/L574_corner_unit_interval_certificate/evidence/verify
desc: |
  Independent verification instruments for L574: main.py contains the
  adversarial harness, frozen-pin author rerun, and planted controls;
  statement_surface_attack.py tests statement strength. report.md records
  the joint four-claim assessment against its frozen revision. These
  instruments assess that revision; corner_rescope/ holds the separate
  independent assessment of the repaired subject.
tags: []
sources: []
created: 2026-07-30T13:12:38Z
updated: 2026-09-05T00:54:50Z
---

# theory/g0_cycles/L574_corner_unit_interval_certificate/evidence/verify

[[theory/g0_cycles/L574_corner_unit_interval_certificate/evidence/_index|..]]

[[theory/g0_cycles/L574_corner_unit_interval_certificate/evidence/verify/README|README]]: Rerun instructions for the independent L574 verifier -- the harness audits a frozen commit, imports no author module in its independent legs, runs the real legs plus every planted negative control, exhibits the statement-surface attack, and re-runs the frozen author evidence from committed bytes.

[[theory/g0_cycles/L574_corner_unit_interval_certificate/evidence/verify/corner_rescope/_index|corner_rescope/]]: Independent harness preserved for L574 -- verify.py re-derives the repaired displayed-rational floor, the 2,015,538-word inventory, all 2,014,585 positive-Delta words, the exact 139 threshold and the staircases, the depth-two partition, and the off-integer bases in exact Fraction arithmetic with verdict-flipping controls; dependency_attack.py, staircase_attack.py, and surface_attack.py probe the claim's dependency, staircase, and proof surfaces.

[[theory/g0_cycles/L574_corner_unit_interval_certificate/evidence/verify/corner_rescope_report|corner_rescope_report]]: Batch corner re-verification report; subject 3 carries the L574 verdict (refuted-as-stated; exact-tail theorem survived).

[[theory/g0_cycles/L574_corner_unit_interval_certificate/evidence/verify/main.py|main.py]]: ...

[[theory/g0_cycles/L574_corner_unit_interval_certificate/evidence/verify/report|report]]: Batch fresh-context verification report of record covering L573, L574, L575, and L618 -- pre-adjudication refuted-as-stated verdicts recording exactly which legs survived attack and which frozen assertions failed; adjudication belongs to the owning front; no tier motion is asserted.

[[theory/g0_cycles/L574_corner_unit_interval_certificate/evidence/verify/statement_surface_attack.py|statement_surface_attack.py]]: ...

***

Independent verification record for L574. main.py is the adversarial
harness (frozen-pin author re-run plus planted controls) and
statement_surface_attack.py the statement-strength leg; report is the
batch four-claim report of record. corner_rescope/ preserves the later
independent harness, with corner_rescope_report carrying its verdict —
refuted-as-stated, the exact-tail theorem surviving.

report and corner_rescope_report are the verifier's documents, edited in
place under convention 9: the verifier and the author branch are named by
role, the batch vocabulary is written in the corpus's terms (subject,
batch), the scratch directories in the rerun commands are written as
neutral ignored `tmp/` paths, and each subject revision, path, date and
verdict is unchanged.

`main.py`'s depth-two leg reads the author table from `../assets/depth2.tsv`,
byte-identical to the table as it stood on 2026-07-30 (checked on
2026-10-03), not from the history.

`statement_surface_attack.py` exhibits the refutation page's 2^30 sentence
as it stood on 2026-07-30, since repaired to 2^58; it is declared historical
and is not rerun.
