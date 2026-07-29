---
name: models_computation/L496_first_dip_automata/evidence
desc: |
  Machine evidence for L496: both construction routes rebuilt from
  the map definition with own trie construction and Moore
  minimization; checks C9-C13, the DC1 sign layers, the exact size
  tables, and three mutation-falsifiability legs. Exact integer
  arithmetic; quick ~0.2 s, full ~3.5 s.
tags: []
sources: []
created: 2026-07-23T17:55:59Z
updated: 2026-07-28T10:09:56Z
---

# models_computation/L496_first_dip_automata/evidence

[[models_computation/L496_first_dip_automata/_index|..]]

[[models_computation/L496_first_dip_automata/evidence/main.py|main.py]]:
Certified minimal-DFA verification of the first-dip family at the rigs (3,+1),
(3,-1), (5,+1): two independent construction routes isomorphic at every level
(C9), partition and chain containment (C10), Beatty-staircase emptiness with
shortest-witness replays (C11), oracle agreement against fresh orbit simulation
(C12), the survivor complement identity against the published N3/N5 tables
(C13), the sign-blind drift layer (DC1), and the mutation legs. Full certifies
the exact size tables at horizons 18/18/12 (~3.5 s); `--quick` the same
structure at 8/8/6 (~0.2 s).

[[models_computation/L496_first_dip_automata/evidence/verify/_index|verify/]]:
Second-route check for L496, preserved from the fresh-context adversarial
verification round: three independent construction routes for the fresh-dip
family (direct class-row subtraction with no automaton products, dip-within
difference, running-union event difference) with the verifier's own Hopcroft and
Moore minimizers: full statement size tables, C10c closure, oracle bridge,
survivor identity, horizon push, and Myhill-Nerode minimality certificates in
full mode. Exit 0 = green.

***

Machine evidence for L496: both construction routes rebuilt
from the map definition, C9-C13 plus DC1 and the exact size
tables, with mutation-falsifiability legs. Quick ~0.2 s, full
~3.5 s.
