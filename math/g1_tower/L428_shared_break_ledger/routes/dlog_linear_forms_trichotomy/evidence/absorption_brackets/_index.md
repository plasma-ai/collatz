---
name: g1_tower/L428_shared_break_ledger/routes/dlog_linear_forms_trichotomy/evidence/absorption_brackets
desc: |
  Certified brackets for the trichotomy's constants (widths < 1e-18)
  and the absorption lemma's two decisive margins (C_bit <= 15,835;
  threshold ratio < 2.1), plus the independent directed-rounding
  Decimal audit whose planted violations (15,834 / 2.09) each fail
  exactly their named check: route-side script + log, audit script,
  baseline and mutation JSON, run log.
tags: []
sources: []
created: 2026-07-30T13:37:07Z
updated: 2026-07-30T13:37:07Z
---

# g1_tower/L428_shared_break_ledger/routes/dlog_linear_forms_trichotomy/evidence/absorption_brackets

[[g1_tower/L428_shared_break_ledger/routes/dlog_linear_forms_trichotomy/evidence/_index|..]]

[[g1_tower/L428_shared_break_ledger/routes/dlog_linear_forms_trichotomy/evidence/absorption_brackets/02_c2_constants_check.log|02_c2_constants_check.log]]: its run log (all sections PASS).

[[g1_tower/L428_shared_break_ledger/routes/dlog_linear_forms_trichotomy/evidence/absorption_brackets/02_c2_constants_check.py|02_c2_constants_check.py]]: route-side certified-bracket script (constants, crossover, seam section D, dependent faces H, plus-form scan J).

[[g1_tower/L428_shared_break_ledger/routes/dlog_linear_forms_trichotomy/evidence/absorption_brackets/baseline.json|baseline.json]]: certified enclosures of C_bit and the threshold ratio with margins.

[[g1_tower/L428_shared_break_ledger/routes/dlog_linear_forms_trichotomy/evidence/absorption_brackets/bracket_audit.py|bracket_audit.py]]: independent directed-rounding Decimal audit of the two decisive margins.

[[g1_tower/L428_shared_break_ledger/routes/dlog_linear_forms_trichotomy/evidence/absorption_brackets/mutate_cbit.json|mutate_cbit.json]]: planted violation 15,834: fails exactly cbit_upper_below_limit.

[[g1_tower/L428_shared_break_ledger/routes/dlog_linear_forms_trichotomy/evidence/absorption_brackets/mutate_ratio.json|mutate_ratio.json]]: planted violation 2.09: fails exactly ratio_upper_below_limit.

[[g1_tower/L428_shared_break_ledger/routes/dlog_linear_forms_trichotomy/evidence/absorption_brackets/mutation_audit.log|mutation_audit.log]]: the audit's run log (exit statuses and failure names).

[[g1_tower/L428_shared_break_ledger/routes/dlog_linear_forms_trichotomy/evidence/absorption_brackets/run_mutation_audit.sh|run_mutation_audit.sh]]: harness running baseline + both planted violations, exit-status-audited.

***

The pack pairs a route-side certified-bracket script with an
independent directed-rounding Decimal audit: baseline.json holds the
certified enclosures, the two mutate_*.json files plant violations
just past each decisive margin, and run_mutation_audit.sh runs the
baseline plus both plants and audits the exit statuses — each plant
must fail exactly its named check.
