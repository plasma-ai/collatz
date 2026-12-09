---
name: research/g1_tower/shared_break_ledger_l428/leads/one_injection_two_dresses/evidence
desc: |
  Fraction-exact verification of both bank identities on 3,004,416
  windows each and the bank-floor equivalence on 657,920 cases
  (643,242 antecedent-true); word and endpoint mutation controls both
  fire on one-step witnesses.
tags: []
sources: []
created: 2026-07-29T22:15:27Z
updated: 2026-12-09T06:58:27Z
---

# research/g1_tower/shared_break_ledger_l428/leads/one_injection_two_dresses/evidence

[[research/g1_tower/shared_break_ledger_l428/leads/one_injection_two_dresses/_index|..]]

[[research/g1_tower/shared_break_ledger_l428/leads/one_injection_two_dresses/evidence/FORMULATION|FORMULATION]]: The P3 formulation frozen before execution; P/Q notation repair recorded.

[[research/g1_tower/shared_break_ledger_l428/leads/one_injection_two_dresses/evidence/probe.py|probe.py]]: ...

***

The pack freezes its formulation before execution: FORMULATION states
P3 as tested, probe.py checks the odd-bank and even-bank identities
and the W-tameness/bank-floor equivalence with Fractions only, and
prints the counts as JSON. Both mutation controls must fire on their
one-step witnesses for a run to count; no run output is committed.

`probe.py` is an archived research probe with no `main.py` or
`# evidence: entry` declaration and is not run by `collatz evidence`.
