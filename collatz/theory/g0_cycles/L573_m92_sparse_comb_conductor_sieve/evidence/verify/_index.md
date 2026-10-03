---
name: theory/g0_cycles/L573_m92_sparse_comb_conductor_sieve/evidence/verify
desc: |
  Independent verification instruments for L573: main.py contains the
  adversarial harness, frozen-pin author rerun, and planted controls;
  statement_surface_attack.py tests statement strength. report.md records
  the joint four-claim assessment against its frozen revision. These
  instruments assess that revision; corner_rescope/ holds the separate
  independent assessment of the repaired subject.
tags: []
sources: []
created: 2026-07-30T13:12:38Z
updated: 2026-10-02T23:49:13Z
---

# theory/g0_cycles/L573_m92_sparse_comb_conductor_sieve/evidence/verify

[[theory/g0_cycles/L573_m92_sparse_comb_conductor_sieve/evidence/_index|..]]

[[theory/g0_cycles/L573_m92_sparse_comb_conductor_sieve/evidence/verify/README|README]]: Rerun instructions for the independent L573 verifier -- the harness audits a frozen commit, imports no author code in its independent legs, runs the real legs plus every planted negative control, exhibits the statement-surface attack, and re-runs the frozen author evidence from committed bytes.

[[theory/g0_cycles/L573_m92_sparse_comb_conductor_sieve/evidence/verify/corner_rescope/_index|corner_rescope/]]: Independent five-leg harness preserved for L573 -- verify.py checks the Pocklington certificate at p = 17218217, the carry/crossing identity, all 337,650 exceptional classes by CRT subgroup logs, the 25 base floors, and the tail/count arithmetic, structurally disjoint from the author's route; author_reproduction.py re-runs the author evidence from the tree; dependency_attack.py and proof_surface_attack.py attack the dependency and proof surfaces.

[[theory/g0_cycles/L573_m92_sparse_comb_conductor_sieve/evidence/verify/corner_rescope_report|corner_rescope_report]]: Batch corner re-verification report; subject 2 carries the L573 verdict (refuted-as-stated on part (e) alone).

[[theory/g0_cycles/L573_m92_sparse_comb_conductor_sieve/evidence/verify/main.py|main.py]]: ...

[[theory/g0_cycles/L573_m92_sparse_comb_conductor_sieve/evidence/verify/report|report]]: Batch fresh-context verification report of record covering L573, L574, L575, and L618 -- pre-adjudication refuted-as-stated verdicts recording exactly which legs survived attack and which frozen assertions failed; adjudication belongs to the owning front; no tier motion is asserted.

[[theory/g0_cycles/L573_m92_sparse_comb_conductor_sieve/evidence/verify/statement_surface_attack.py|statement_surface_attack.py]]: ...

***

Independent verification record for L573. main.py is the adversarial
harness (frozen-pin author re-run plus planted controls) and
statement_surface_attack.py the statement-strength leg; report is the
batch four-claim report of record. corner_rescope/ preserves the later
independent five-leg harness, with corner_rescope_report carrying its
verdict — refuted-as-stated on part (e) alone.

report and corner_rescope_report are the verifier's documents, edited in
place under convention 9: the verifier and the author branch are named by
role, the batch vocabulary is written in the corpus's terms (subject,
batch), the scratch directories in the rerun commands are written as
neutral ignored `tmp/` paths, and each subject revision, path, date and
verdict is unchanged.

`main.py`'s author-rerun leg reads the frozen claim folder from
`../assets/frozen_subject_2026-07-30/`, the copy of the text of 2026-07-30
retained on 2026-10-03, not from the history.

`statement_surface_attack.py` exhibits the proof's method sentence as it
stood on 2026-07-30, since repaired; it is declared historical and is not
rerun.
