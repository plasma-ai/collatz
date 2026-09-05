---
name: theory/models_computation/L496_first_dip_automata/evidence
desc: |
  Machine evidence for L496: both construction routes rebuilt from
  the map definition with own trie construction and Moore
  minimization; checks C9-C13, the DC1 sign layers, the exact size
  tables, and three mutation-falsifiability legs. Exact integer
  arithmetic; quick ~0.2 s, full ~3.5 s.
tags: []
sources: []
created: 2026-07-23T17:55:59Z
updated: 2026-09-05T00:54:50Z
---

# theory/models_computation/L496_first_dip_automata/evidence

[[theory/models_computation/L496_first_dip_automata/_index|..]]

[[theory/models_computation/L496_first_dip_automata/evidence/main.py|main.py]]: ...

[[theory/models_computation/L496_first_dip_automata/evidence/verify/_index|verify/]]: Second-route check for L496, preserved from the fresh-context
adversarial verification round: three independent construction
routes for the fresh-dip family (direct class-row subtraction
with no automaton products, dip-within difference, running-union
event difference) with the verifier's own Hopcroft and Moore
minimizers: full statement size tables, C10c closure, oracle
bridge, survivor identity, horizon push, and Myhill-Nerode
minimality certificates in full mode. Exit 0 = green.

***

Machine evidence for L496: both construction routes rebuilt
from the map definition, C9-C13 plus DC1 and the exact size
tables, with mutation-falsifiability legs. Quick ~0.2 s, full
~3.5 s.
