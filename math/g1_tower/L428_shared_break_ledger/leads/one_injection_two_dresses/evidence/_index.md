---
name: g1_tower/L428_shared_break_ledger/leads/one_injection_two_dresses/evidence
desc: |
  Fraction-exact verification of both bank identities on 3,004,416
  windows each and the bank-floor equivalence on 657,920 cases
  (643,242 antecedent-true); word and endpoint mutation controls both
  fire on one-step witnesses.
tags: []
sources: []
created: 2026-07-29T22:15:27Z
updated: 2026-07-29T22:23:12Z
---

# g1_tower/L428_shared_break_ledger/leads/one_injection_two_dresses/evidence

[[g1_tower/L428_shared_break_ledger/leads/one_injection_two_dresses/_index|..]]

[[g1_tower/L428_shared_break_ledger/leads/one_injection_two_dresses/evidence/FORMULATION|FORMULATION]]: The P3 formulation frozen before execution; P/Q notation repair recorded.

[[g1_tower/L428_shared_break_ledger/leads/one_injection_two_dresses/evidence/output.json|output.json]]: Window counts, equivalence counts, and control outcomes.

[[g1_tower/L428_shared_break_ledger/leads/one_injection_two_dresses/evidence/probe.py|probe.py]]: Fraction-only check of the odd-bank and even-bank identities on
every window of length ≤ 24 over 512 seeds × 256 steps, the
W-tameness ⟺ bank-floor equivalence for W ≤ 4, and the two
controls (O ↦ O+1 word mutation; endpoint swap).

***

The pack freezes its formulation before execution: FORMULATION states
P3 as tested, probe.py checks the odd-bank and even-bank identities
and the W-tameness/bank-floor equivalence with Fractions only, and
output.json records the counts. Both mutation controls must fire on
their one-step witnesses for a run to count.
