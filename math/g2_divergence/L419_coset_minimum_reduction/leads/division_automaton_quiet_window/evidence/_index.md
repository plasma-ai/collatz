---
name: g2_divergence/L419_coset_minimum_reduction/leads/division_automaton_quiet_window/evidence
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
updated: 2026-07-27T13:48:59Z
---

# g2_divergence/L419_coset_minimum_reduction/leads/division_automaton_quiet_window/evidence

[[g2_divergence/L419_coset_minimum_reduction/leads/division_automaton_quiet_window/_index|..]]

[[g2_divergence/L419_coset_minimum_reduction/leads/division_automaton_quiet_window/evidence/main.py|main.py]]:
Probe C for the borrow-machine/quiet-window bridge at D = 7153. Computes the
complete B_D orbit of b0 = 13^{-1} mod D (period 1705, 843 odd carries) in
exact integers; checks (i) the emitted word satisfies b0 + D*w_n = 2^n*b_n at
every prefix, closes the full period, and has zero-run length v_2(b_t) at all
1705 cyclic offsets; (ii) B_D equals T_(1,+D) on every integer in (0,D), the
section and unit section are invariant, and every odd transition consumes
exactly +D (the sign-site); (iii) at all 1705 offsets, ten window lengths, and
fixed plus window-adapted floors -- 219257 thresholded windows, both true and
false event instances forced -- the direct windowed coset-minimum event holds
iff the B_D run visits no register below the floor. Deterministic, standard
library, sub-second.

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
