---
name: models_computation/L48_b_blindness_theorem/evidence
desc: |
  Machine evidence for L48: the conjugation identity on a two-sided
  sweep, the four-rig survivor sets with the exact negation identity,
  the m = 3 mod-4 disjointness with its k = 1 and m = 5 scope
  boundaries, the never-dipping T_{3,-1} cycle, exhaustive rho <= 0
  for b = -1, and two mutation-falsifiability legs. Exact integer
  arithmetic; quick ~0.1 s, full ~0.4 s.
tags: []
sources: []
created: 2026-07-23T16:43:53Z
updated: 2026-07-23T16:43:53Z
---

# models_computation/L48_b_blindness_theorem/evidence

[[models_computation/L48_b_blindness_theorem/_index|..]]

[[models_computation/L48_b_blindness_theorem/evidence/main.py|main.py]]: Six-leg
exact integer verifier (deterministic; ~0.1 s quick, ~0.4 s full): the
conjugation identity T_{m,-b}(-n) = -T_{m,b}(n) on a two-sided sweep over all
four rigs, the never-dipped class sets with the exact mod-2^k negation
identity, the m = 3 mod-4 disjointness with its k = 1 and m = 5 scope
boundaries, the never-dipping T_{3,-1} cycle 5 -> 7 -> 10, exhaustive
rho_p <= 0 for b = -1 with the b = +1 control, and two mutation probes both
required to be detected.

***

`main.py` (exact integer arithmetic, deterministic, exit 0 = green;
`--quick` ~0.1 s, full ~0.4 s) checks, in order: the conjugation
identity T_{m,-b}(-n) = -T_{m,b}(n) on a two-sided sweep for all four
rigs; the never-dipped class sets built from the actual maps with the
exact negation set identity and equal counts; the m = 3 mod-4
memberships, disjointness, and the k = 1 and m = 5 boundary controls;
the 5 -> 7 -> 10 cycle with its never-dip inequality to the mode
bound; rho <= 0 for b = -1 exhaustively over all words to the mode
length with the b = +1 control realized; and two mutations (refusing
to flip b; a shifted involution), both required to be detected.
