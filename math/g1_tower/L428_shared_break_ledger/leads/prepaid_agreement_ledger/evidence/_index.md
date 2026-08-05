---
name: g1_tower/L428_shared_break_ledger/leads/prepaid_agreement_ledger/evidence
desc: |
  Exhaustive odd starts below 2^16: 630,655 anchor hops, 2,326,026
  windows through four hops and 4,130,036 through eight, zero failures
  of the affine, center-sign, spend, and prepayment laws; both mutation
  controls fire; the flagship's 4,096 residues pass ride law and spend.
tags: []
sources: []
created: 2026-07-29T22:15:27Z
updated: 2026-07-29T22:23:12Z
---

# g1_tower/L428_shared_break_ledger/leads/prepaid_agreement_ledger/evidence

[[g1_tower/L428_shared_break_ledger/leads/prepaid_agreement_ledger/_index|..]]

[[g1_tower/L428_shared_break_ledger/leads/prepaid_agreement_ledger/evidence/FORMULATION|FORMULATION]]: The P2 formulation frozen before execution; the O(1) reading fixed word-by-word.

[[g1_tower/L428_shared_break_ledger/leads/prepaid_agreement_ledger/evidence/deep_output.json|deep_output.json]]: Eight-hop deepening: 4,130,036 windows, 975,333 supercritical,
zero failures; largest word constant 58.

[[g1_tower/L428_shared_break_ledger/leads/prepaid_agreement_ledger/evidence/output.json|output.json]]: Four-hop window census counts and outcomes.

[[g1_tower/L428_shared_break_ledger/leads/prepaid_agreement_ledger/evidence/probe.py|probe.py]]: Exact-integer exhaustion of odd starts below 2^16 (all reach 1
within 214 shortcut steps): affine window law, center formula and
sign, 2-adic contraction, spend and prepayment checks, flagship
residue exhaustion, and both controls (center-sign flip on a
supercritical witness; two-digit spend mutation fails at m = 15).

***

The pack freezes P2 in FORMULATION before execution; probe.py
exhausts every odd start below 2^16 with exact integers, checking the
affine window law, center sign, spend and prepayment laws, and the
flagship residue exhaustion; output.json and deep_output.json record
the four-hop and eight-hop window censuses. Both controls must fire
for a run to count.
