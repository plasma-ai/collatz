---
name: research/g1_tower/shared_break_ledger_l428/routes/dlog_linear_forms_trichotomy/evidence/absorption_brackets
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
updated: 2026-12-09T06:58:27Z
---

# research/g1_tower/shared_break_ledger_l428/routes/dlog_linear_forms_trichotomy/evidence/absorption_brackets

[[research/g1_tower/shared_break_ledger_l428/routes/dlog_linear_forms_trichotomy/evidence/_index|..]]

[[research/g1_tower/shared_break_ledger_l428/routes/dlog_linear_forms_trichotomy/evidence/absorption_brackets/02_c2_constants_check.py|02_c2_constants_check.py]]: ...

[[research/g1_tower/shared_break_ledger_l428/routes/dlog_linear_forms_trichotomy/evidence/absorption_brackets/baseline.json|baseline.json]]: ...

[[research/g1_tower/shared_break_ledger_l428/routes/dlog_linear_forms_trichotomy/evidence/absorption_brackets/bracket_audit.py|bracket_audit.py]]: ...

[[research/g1_tower/shared_break_ledger_l428/routes/dlog_linear_forms_trichotomy/evidence/absorption_brackets/mutate_cbit.json|mutate_cbit.json]]: ...

[[research/g1_tower/shared_break_ledger_l428/routes/dlog_linear_forms_trichotomy/evidence/absorption_brackets/mutate_ratio.json|mutate_ratio.json]]: ...

[[research/g1_tower/shared_break_ledger_l428/routes/dlog_linear_forms_trichotomy/evidence/absorption_brackets/run_mutation_audit.sh|run_mutation_audit.sh]]: ...

***

The pack pairs a route-side certified-bracket script with an
independent directed-rounding Decimal audit: baseline.json holds the
certified enclosures, the two mutate_*.json files plant violations
just past each decisive margin, and run_mutation_audit.sh runs the
baseline plus both plants and audits the exit statuses — each plant
must fail exactly its named check.

The Python scripts in this subdirectory are archived research probes with no
`main.py` or `# evidence: entry` declaration and are not run by
`collatz evidence`.
