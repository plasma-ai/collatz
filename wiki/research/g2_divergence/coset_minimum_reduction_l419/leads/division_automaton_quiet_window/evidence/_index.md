---
name: research/g2_divergence/coset_minimum_reduction_l419/leads/division_automaton_quiet_window/evidence
desc: |
  Machine support for the lead's identifications (i)-(iii) at the
  (19,12) conductor D = 7153: one complete B_D orbit from the plus
  hover anchor b0 = 13^{-1} mod D, the 2-adic word identity and
  zero-run law at every cyclic offset, exact agreement with
  T_(1,+D) on the whole finite section with every odd carry
  consuming exactly +D, and the windowed coset-minimum event
  checked equivalent to quiet-window visitation in both
  directions over a nonvacuous family of windows and floors.
tags: []
sources: []
created: 2026-07-27T13:48:59Z
updated: 2026-09-05T00:54:50Z
---

# research/g2_divergence/coset_minimum_reduction_l419/leads/division_automaton_quiet_window/evidence

[[research/g2_divergence/coset_minimum_reduction_l419/leads/division_automaton_quiet_window/_index|..]]

[[research/g2_divergence/coset_minimum_reduction_l419/leads/division_automaton_quiet_window/evidence/main.py|main.py]]: ...

***

main.py is deterministic, standard library only, and runs in under a
second; exit 0 = every exact assertion holds and both implication
directions of the bridge survived a nonvacuous check. Scope, stated
in the file header and repeated here: the finite run proves the
identifications only at D = 7153 from the single anchor b0 and at
the stated window lengths and floors; quotient residues are
recomputed directly rather than recycled from the machine array, and
the mod-D vanishing of the carry is why (iii) compares section
representatives, not quotient rotation alone. Ladder-grade support
for an open lead, not a claim of record. Nothing here bears on the
missing all-conductor lower bound that the lead names as its open
obligation.
