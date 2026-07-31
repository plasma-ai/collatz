# L601 fidelity record

The verdict is filed in `REPORT.md` — and stands REFUTED in part by the
attached audit (`memory/audits.md`, 85.1 entry): the report's
missing-certificates ground is false (the three offered declarations exist in
the frozen `Collatz.G1Tower.L601_TapeInfinitudeForm.Minimal` module; audit
probe `tmp/audit/AuditCheckMinimal.lean`, output
`tmp/audit/audit_check_minimal.out`). The report awaits re-filing; until
then its verdict-bearing sections are read together with the audit entry.

- Overall verdict as filed: `REPORT.md#overall-verdict` —
  `fidelity-defect`; verify-channel verdict `refuted-as-stated`
  (ground (2) refuted by audit; ground (1) survived audit re-derivation).
- Vacuity defect and repair shape (audit-survived):
  `REPORT.md#attack-point-6--the-vacuity-convention-seam`.
- Offered-certificates finding (audit-REFUTED as nonexistence):
  `REPORT.md#surface-reduction` and `REPORT.md#disclosure-audit`, read with
  `memory/audits.md`.
- Structurally disjoint reproduction leg:
  `harness/l601_statement_attack.py`.
- Exact rerun command and printed output:
  `REPORT.md#strongest-attack`; execution snapshot
  `tmp/execute/l601_statement_attack.out`; audit rerun (byte-identical)
  `tmp/audit/harness_rerun.out`.
- Incremental stamped work record:
  `tmp/execute/RECORD.md`.

No mathematical, wiki, helm, or Lean source was edited. The report
adjudicates statement fidelity only and moves no tier.
