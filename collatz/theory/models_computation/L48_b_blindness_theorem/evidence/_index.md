---
name: theory/models_computation/L48_b_blindness_theorem/evidence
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
updated: 2026-09-18T07:10:00Z
---

# theory/models_computation/L48_b_blindness_theorem/evidence

[[theory/models_computation/L48_b_blindness_theorem/_index|..]]

[[theory/models_computation/L48_b_blindness_theorem/evidence/main.py|main.py]]: ...

[[theory/models_computation/L48_b_blindness_theorem/evidence/verify/_index|verify/]]: Independent verification records for L48: refutation_review_c031baa02/
holds the fresh-context refutation-charge whole-claim review at
c031baa02 (verdict refutation-failed; grade PASS, tier 1 under the
accepted-together ordering rule, effective once L47 stood at tier 1,
which this landing met in the order L47, L48); the record L48's tier 1
cites.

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
