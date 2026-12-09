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
updated: 2026-12-09T06:58:27Z
---

# research/g1_tower/shared_break_ledger_l428/leads/prepaid_agreement_ledger/evidence

[[research/g1_tower/shared_break_ledger_l428/leads/prepaid_agreement_ledger/_index|..]]

[[research/g1_tower/shared_break_ledger_l428/leads/prepaid_agreement_ledger/evidence/FORMULATION|FORMULATION]]: The P2 formulation frozen before execution; the O(1) reading fixed word-by-word.

[[research/g1_tower/shared_break_ledger_l428/leads/prepaid_agreement_ledger/evidence/probe.py|probe.py]]: ...

***

The pack freezes P2 in FORMULATION before execution; probe.py
exhausts every odd start below 2^16 with exact integers, checking the
affine window law, center sign, spend and prepayment laws, and the
flagship residue exhaustion, and prints the four-hop and eight-hop
window censuses as JSON. Both controls must fire for a run to count;
no run output is committed.

`probe.py` is an archived research probe with no `main.py` or
`# evidence: entry` declaration and is not run by `collatz evidence`.
