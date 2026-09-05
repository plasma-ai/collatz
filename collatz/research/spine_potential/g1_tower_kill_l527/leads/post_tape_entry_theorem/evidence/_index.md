---
name: research/spine_potential/g1_tower_kill_l527/leads/post_tape_entry_theorem/evidence
desc: |
  Executable face of THEOREM W: main.py Hensel-computes the steering
  constant u*, checks the family's finite content (W2)-(W4) by modular
  arithmetic at a ladder of thresholds, fully executes small members
  against (W1)-(W6), fires mutation controls, and demonstrates the
  m-block conditional chain at V=1; util/mersenne_witnesses.py
  independently verifies the constructed Mersenne k=2 witnesses and
  the hijack window bound. Exact integers throughout, no third-party
  imports.
tags: []
sources: []
created: 2026-07-30T19:05:28Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/g1_tower_kill_l527/leads/post_tape_entry_theorem/evidence

[[research/spine_potential/g1_tower_kill_l527/leads/post_tape_entry_theorem/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/leads/post_tape_entry_theorem/evidence/main.py|main.py]]: ...

***

main.py is THEOREM W's executable face: it Hensel-computes the 2-adic
steering constant u* and validates the valuation identity behind (W3),
checks the family's finite content (W2)-(W4) by modular arithmetic at a
ladder of thresholds (no orbit needed, so q can be astronomical), fully
executes small members' orbits against (W1)-(W6) with the observed —
not claimed — fate of link 2, runs mutation controls, and demonstrates
the m-block conditional chain at V=1. util/mersenne_witnesses.py is an
independent re-verification of the constructed Mersenne k=2 witnesses
and the hijack window bound; output/ holds the driver's regenerable
status JSON.
