---
name: theory/g2_divergence/L585_regular_variation_capacity_package/evidence/verify
desc: |
  Preserved structurally disjoint verifier leg for clauses 2a--2d, plus
  claim-local execution plumbing and pinned dependencies.
tags: []
sources: []
created: 2026-07-29T00:00:00Z
updated: 2026-09-17T13:24:44Z
---

# theory/g2_divergence/L585_regular_variation_capacity_package/evidence/verify

[[theory/g2_divergence/L585_regular_variation_capacity_package/evidence/_index|..]]

[[theory/g2_divergence/L585_regular_variation_capacity_package/evidence/verify/disjoint_verifier.py|disjoint_verifier.py]]: ...

[[theory/g2_divergence/L585_regular_variation_capacity_package/evidence/verify/grading_contract_check.py|grading_contract_check.py]]: ...

[[theory/g2_divergence/L585_regular_variation_capacity_package/evidence/verify/grading_record|grading_record]]: The commissioning chain's report-contract grading record for the
fresh-context pass covering clauses 2a--2d: per-claim contract
verdicts, the mechanical checker's rerun command against the
committed report, and the verdict inventory.

[[theory/g2_divergence/L585_regular_variation_capacity_package/evidence/verify/main.py|main.py]]: ...

[[theory/g2_divergence/L585_regular_variation_capacity_package/evidence/verify/report|report]]: Contract-complete independent verification report on the two subjects frozen at 000f274e3b86af8167b2a0700c6a80094d9da96b.

***

`disjoint_verifier.py` is the frozen verifier-authored leg (its checks
unchanged; the batch vocabulary of its docstring and of its printed pass
line edited under convention 9, and `main.py` matches the edited line).
Run the
mechanically specialized shared driver `main.py`.  Third-party pins are in
`assets/requirements.txt`.

`grading_record.md` is the commissioning chain's report-contract grading
record for the pass that covered clauses 2a--2d.
`grading_contract_check.py` is its mechanical checker; its rerun command is
inside the record. The checker's expected section headings and leg file
names follow the retained report's batch vocabulary and leg names, edited
in step with the report under convention 9; the current text is the
reviewed text, and the subject revision, paths and verdicts are unchanged.

The shared [report.md](report.md)'s Subject 1 artifact is preserved verbatim in
[L586's frozen obstruction_draft.md](../../../../wall/foundations/L586_recorded_transport_pair_form/evidence/verify/assets/frozen_subject/obstruction_draft.md);
[[theory/wall/foundations/L586_recorded_transport_pair_form/evidence/verify/_index|L586's verification index records its source provenance and unrecovered scratch-check limitation]].
This archive concerns the D1–D3 component verdicts. L585's tier-1 warrant
rests on Subject 2 clauses 2a–2d, as recorded in
[verification_record.md](../../verification_record.md).

The report is the verifier's document, edited in place under
convention 9: its header block names the verifier and the author branch
by role, names the subject-1 artifact by its retained copy under L586's
verification home, its adopted-leg paths and rerun commands are
written at the legs' present paths, and the pass line of the verifier's
own harness driver, which is not retained, is described rather than
quoted; the pinned commit, read sets, findings and verdicts are unchanged.
