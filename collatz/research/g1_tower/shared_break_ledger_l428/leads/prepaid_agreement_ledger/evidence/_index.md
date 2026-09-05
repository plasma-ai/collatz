---
name: research/g1_tower/shared_break_ledger_l428/leads/prepaid_agreement_ledger/evidence
desc: |
  Exhaustive odd starts below 2^16: 630,655 anchor hops, 2,326,026
  windows through four hops and 4,130,036 through eight, zero failures
  of the affine, center-sign, spend, and prepayment laws; both mutation
  controls fire; the flagship's 4,096 residues pass ride law and spend.
tags: []
sources: []
created: 2026-07-29T22:15:27Z
updated: 2026-09-05T00:54:50Z
---

# research/g1_tower/shared_break_ledger_l428/leads/prepaid_agreement_ledger/evidence

[[research/g1_tower/shared_break_ledger_l428/leads/prepaid_agreement_ledger/_index|..]]

[[research/g1_tower/shared_break_ledger_l428/leads/prepaid_agreement_ledger/evidence/FORMULATION|FORMULATION]]: The P2 formulation frozen before execution; the O(1) reading fixed word-by-word.

[[research/g1_tower/shared_break_ledger_l428/leads/prepaid_agreement_ledger/evidence/deep_output.json|deep_output.json]]: ...

[[research/g1_tower/shared_break_ledger_l428/leads/prepaid_agreement_ledger/evidence/output.json|output.json]]: ...

[[research/g1_tower/shared_break_ledger_l428/leads/prepaid_agreement_ledger/evidence/probe.py|probe.py]]: ...

***

The pack freezes P2 in FORMULATION before execution; probe.py
exhausts every odd start below 2^16 with exact integers, checking the
affine window law, center sign, spend and prepayment laws, and the
flagship residue exhaustion; output.json and deep_output.json record
the four-hop and eight-hop window censuses. Both controls must fire
for a run to count.
