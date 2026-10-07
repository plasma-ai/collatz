---
name: theory/wall/wallb/d2_d3/L199_depth_budget_law/evidence/verify
desc: |
  Adopted keeper harness from the fresh-context whole-row
  verification of L199 (charged to refute; verdict refutation-failed,
  contract met — the acceptance of 2026-07-27): explicit inverse
  construction of the word/endpoint bijection, closed-form budget-floor
  counting, the
  anchor family at every orbit step, exhaustive depth-forcing attack
  over every coarser modulus, and a word-side DFS census reproducing
  every pinned count against the author's start-side route. Exit 0 =
  all legs green.
tags: []
sources: []
created: 2026-07-27T14:40:00Z
updated: 2026-10-07T22:08:35Z
---

# theory/wall/wallb/d2_d3/L199_depth_budget_law/evidence/verify

[[theory/wall/wallb/d2_d3/L199_depth_budget_law/evidence/_index|..]]

[[theory/wall/wallb/d2_d3/L199_depth_budget_law/evidence/verify/leg_a_bijection_inverse.py|leg_a_bijection_inverse.py]]: ...

[[theory/wall/wallb/d2_d3/L199_depth_budget_law/evidence/verify/leg_b_budget_floor.py|leg_b_budget_floor.py]]: ...

[[theory/wall/wallb/d2_d3/L199_depth_budget_law/evidence/verify/leg_c_anchor.py|leg_c_anchor.py]]: ...

[[theory/wall/wallb/d2_d3/L199_depth_budget_law/evidence/verify/leg_d_horizon_forcing.py|leg_d_horizon_forcing.py]]: ...

[[theory/wall/wallb/d2_d3/L199_depth_budget_law/evidence/verify/leg_e_census_words.py|leg_e_census_words.py]]: ...

[[theory/wall/wallb/d2_d3/L199_depth_budget_law/evidence/verify/leg_f_schedule.py|leg_f_schedule.py]]: ...

[[theory/wall/wallb/d2_d3/L199_depth_budget_law/evidence/verify/leg_h_author_rerun.sh|leg_h_author_rerun.sh]]: ...

[[theory/wall/wallb/d2_d3/L199_depth_budget_law/evidence/verify/refutation_review/_index|refutation_review/]]: The 2026-10-07 tier-1 refutation review of L199's statement as frozen
that day: a fresh-context reviewer's report (verdict refuted-as-stated:
a residue-class family realizes horizon endpoint depth growing with the
scale, and horizon deep-enders of every depth exist), four exact legs
with their outputs, and a distinct grader's grade (PASS, verdict upheld,
no tier), filed by path and date.

[[theory/wall/wallb/d2_d3/L199_depth_budget_law/evidence/verify/report.txt|report.txt]]: ...

[[theory/wall/wallb/d2_d3/L199_depth_budget_law/evidence/verify/run_all.sh|run_all.sh]]: ...

[[theory/wall/wallb/d2_d3/L199_depth_budget_law/evidence/verify/statement_comparison/_index|statement_comparison/]]: The narrow blind review that restores L199's tier after the statement
field's rewording of 2026-09-17: a fresh-context comparer's report
(verdict identical in meaning) and a distinct grader's grade (PASS), both
of 2026-10-02, filed by path and date.

***

**Provenance.** Written by an isolated fresh-context verifier
commissioned to refute the whole displayed L199 statement at the pin frozen for
the review of 2026-07-27, reading committed bytes only (`git archive` from the
pin, never a working tree), without consuming author communications or other
agents' output. Adopted here verbatim by the commissioning manager, with one
location-adaptation in `leg_h_author_rerun.sh`: the repo root is
resolved via `git rev-parse --show-toplevel` where the seed layout used
a relative climb. The current launcher also puts the live repository root on
`PYTHONPATH` for the flat `tools` package; the frozen author bytes and graded
verdict are unchanged. The graded report is preserved beside the legs as
`report.txt`; it and the `run_all.sh` header are the verifier's documents,
edited in place under convention 9 to name the author branch and the
verification vehicle by role and to reduce the report's independence
section to its facts (no incoming-message subscriptions, no message received,
the four isolation facts) without the original's messaging command names,
counts and step names, with their subject revision, paths, read scopes,
findings and verdict unchanged.
That revision is not in the repository's history. The reviewed pages at it are
preserved as plain files under `../assets/frozen_subject/`: `_index.md.txt`,
`_proof.md.txt`, `doors__index.md.txt`,
`doors_sporadic_deep_enders__index.md.txt`, `evidence__index.md.txt` and
`evidence_main.py.txt`, each mapped to its original path in `provenance.json`
there; the author program that leg H replays is the archive in
`../assets/frozen_author_rerun/`.

**What it re-establishes.** The bijection lemma by explicit inverse
construction (leg A); the budget iff by closed-form floor counting
against exhaustive enumeration (leg B); the anchor family's word, orbit
descent congruence, and one-member-per-block sharpness at every n to 24
(leg C); the strongest attack — depth-forcing without word-pinning over
EVERY modulus 2^B, B <= n - 1, at four scales — finding zero forcing
classes, exactly as the row's free-letter argument predicts (leg D); the
census numbers 65359/33018/16395, the depth-15 singleton, and the
2^(n-1) totals by a structurally disjoint word-side DFS with affine
lifting, no orbit iteration on the counting path (leg E); and the author
evidence green from pinned bytes, full and quick (leg H).

**Verdict context.** Refutation-failed with the report contract met and
the dependency check clean — the only consumed premise is L167 at
tier 1; the SETTING import is definitional with the definition displayed
inline. This is the harness behind the tier-1 grade of the statement as
frozen at the pin; the grading record is quoted on the claim card and
the graded report is `report.txt`. Leg D searched only moduli coarser
than the scale, the every-class case, so it could not see the single
classes past the boundary that refute the corollary sentence.

**Statement rewording after the audit.** The claim's `statement:` field
was reworded once after this verification, to remove the bare predecessor
claim identifier that finding F2 of `report.txt` names: the clause now
reads "the realization hypothesis of L167's recession reduction (P7 of
its proof)", the repointing that finding asked for. The audited text is
the statement as frozen for the review of 2026-07-27 (preserved as
`../assets/frozen_subject/_index.md.txt`, identical to the statement as
it stood on 2026-09-17T16:57:11Z, the last text before the rewording).
The rewording landed on 2026-09-17. Under the frozen-statement rule
(`docs/verification.md`, Grading and claim standing) the reworded field
was a new frozen subject that this record alone did not warrant, and the
card was author-recorded at tier 0 from that date until 2026-10-02, when
a blind fresh-context comparison of the preserved statement with the
reworded one, graded PASS by a grader distinct from the comparer, found
the two identical in meaning; that comparison and its grade are filed
under `statement_comparison/`, and together with this record they
warranted the field as it stood from 2026-09-17 at tier 1 until
2026-10-07. That no hypothesis, conclusion, quantifier, convention or
constant changed is the comparison's finding, not this record's.

**Refutation of 2026-10-07.** A tier-1 refutation review of the
statement as frozen on 2026-10-07, filed under `refutation_review/`,
returned refuted-as-stated, and its grade (PASS) upheld the verdict and
asserted no tier. The refuted sentences (the corollary's "ZERO depth
budget: no residue-class family realizes endpoint nu2-depth growing
with the scale" and the fence's "existence at unbounded scale is OPEN
... open both ways") stand verbatim in the statement this record
examined, under the same Conventions definition of class-guaranteed, so
the same witness refutes that statement: this record's verdict
refutation-failed no longer warrants a tier for any version of L199.

**Running it.** `bash run_all.sh` (exit 0 = all legs pass; exact integer
arithmetic in every leg; per-leg rerun instructions in each header).
