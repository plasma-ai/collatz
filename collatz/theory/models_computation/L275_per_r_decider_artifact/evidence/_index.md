---
name: theory/models_computation/L275_per_r_decider_artifact/evidence
desc: |
  Machine evidence for L275 (3): a bounded exhaustive census of
  cyclic parity words with m <= 7 odd steps and length n <= 24
  (--full: 28), both signs -- integer cycles found at exactly the
  three known c = -1 cycles and the trivial c = +1 cycle.
tags: []
sources: []
created: 2026-07-24T12:16:04Z
updated: 2026-09-05T00:54:50Z
---

# theory/models_computation/L275_per_r_decider_artifact/evidence

[[theory/models_computation/L275_per_r_decider_artifact/_index|..]]

[[theory/models_computation/L275_per_r_decider_artifact/evidence/main.py|main.py]]: ...

***

`main.py` (deterministic, exact integers, exit 0 = green;
~10 s quick, ~2 min full) enumerates every rotation-fixed parity
word in range, solves the cycle equation exactly, keeps solutions
whose orbits realize the word, and compares the surviving cycle
supports against the known inventory (C1, C2).
