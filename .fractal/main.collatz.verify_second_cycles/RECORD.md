# Verdict record

- Lot A — ALET: **refuted-as-stated**.
- Verdict-bearing section: `REPORT.md`, “Lot A — ALET”, especially
  “(d) Strongest attack” and “Verdict”.
- Exact refutation certificate:
  `verify/lot_a/anchor_mantissa_counterexample.py`.
- Structurally disjoint retained-fragment reproduction:
  `verify/lot_a/repro_disjoint.py`.
- Author-evidence mutation audit: `verify/lot_a/mutation_teeth.py`.
- Fixed-before-disclosure attack record:
  `verify/lot_a/attack_list_prefreeze.md`; first-cycle comparison:
  `verify/lot_a/first_cycle_comparison.md`.
- Priority-6 finding notice sent to `main.collatz`: radio UUID `D89F223B`,
  subject `second cycle refuted-as-stated: ALET`.
- Lot B — PERTIF: **refuted-as-stated**.
- Verdict-bearing section: `REPORT.md`, “Lot B — PERTIF”, especially
  “(d) Strongest attack” and “Verdict”.
- Exact refutation certificate:
  `verify/lot_b/semantic_contradiction.py`.
- Structurally disjoint retained-fragment reproduction:
  `verify/lot_b/linear_system_reproduction.py`.
- Author-evidence clause-blindness mutation:
  `verify/lot_b/page_mutation_blindness.py`.
- Fixed-before-disclosure attack record:
  `verify/lot_b/attack_list_prefreeze.md` (SHA-256
  `dea242edb3f003cc43d0395340793a7de8ee03c518611e1acf4ccb5cd827b0f8`);
  first-cycle comparison: `verify/lot_b/first_cycle_comparison.md`.
- Live-ledger classification: `verify/lot_b/dependency_check.md`; literature
  direction check: `verify/lot_b/literature_check.md`.
- Completion radio: not yet sent at the EXECUTE boundary; COMMIT sends it only
  after the independent AUDIT and final gates.
