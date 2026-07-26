---
name: g0_cycles/L282_degree2_quadratic_alias_verdict/evidence
desc: |
  Machine evidence for L282: the full decision layer re-implemented
  from scratch -- registered basis, lex branch tree, float-finder /
  exact-Motzkin-reconstruction split, independent certificate
  re-verification, and provenance pins to the recorded verdict table.
  Quick mode decides the four m = 0 instances K <= 4; full mode
  decides all sixteen.
tags: []
sources: []
created: 2026-07-23T19:03:50Z
updated: 2026-07-25T00:56:51Z
---

# g0_cycles/L282_degree2_quadratic_alias_verdict/evidence

[[g0_cycles/L282_degree2_quadratic_alias_verdict/_index|..]]

[[g0_cycles/L282_degree2_quadratic_alias_verdict/evidence/main.py|main.py]]:
Standalone re-decision of Lemma D2-1 (deterministic, exit 0 = green;
--quick decides the four m = 0 instances K <= 4, --full all sixteen):
registers the family basis and verifies it on a grid, closes the lex
branch tree at every instance with zero feasible or undecided leaves
(all sixteen DEATH), verifies every dead leaf's exact Motzkin
certificate over Q(L3) twice (construction-time plus an independent
rebuild pass), pins dead-leaf counts to the recorded verdict table,
and checks the alias reading (q = a_L attains the linear bar exactly).
Floats only propose; every verdict-bearing step is exact.

***

`main.py` is the whole warrant: deterministic, exits 0 = green,
`--quick` (default) decides the m = 0 band K <= 4, `--full` all
sixteen instances at documented cost.
