---
name: wall/drift/L64_zero_state_carry_defect/evidence
desc: |
  Machine evidence for L64: the anchor count prefix, the exact
  mirror set identity at every depth, the 12-cell deviation table
  with uniform sign +1, the zero-state difference formula at every
  (l, j) in range, the order table for j = 1..8, stratum witnesses
  with exact power readback, fiber saturation, and (full mode) the
  j = 7 first-opportunity cell at l = 32 by the order argument.
tags: []
sources: []
created: 2026-07-23T20:29:28Z
updated: 2026-07-23T20:29:28Z
---

# wall/drift/L64_zero_state_carry_defect/evidence

[[wall/drift/L64_zero_state_carry_defect/_index|..]]

[[wall/drift/L64_zero_state_carry_defect/evidence/main.py|main.py]]:
Exhaustive exact verification of the claim's finite content on both
Terras rigs: the anchor counts, the mirror identities to l = 18, the
12-cell deviation table with the difference formula at every (l, j), the
order table, stratum witnesses, fiber saturation, and the j = 7 first
opportunity at l = 32.

***

`main.py` (exact integer arithmetic, deterministic, exit 0 = green;
`--quick` ~0.5 s, full ~0.5 s) checks, in order: the plus rig's
unreduced count prefix 2, 4, 7, 12, 21, 38 at l = 1..6 (the
statement's convention anchor); the mirror algebra (i) as an exact
set identity S_-(l) = psi(S_+(l) \ {(1,0)}) U {(1,0)} and count
identity at every l <= 18; the difference formula (ii) recomputed
independently at every (l, j) with l <= 18, j <= 6; the deviation
set equal to the 12 stated cells with every difference +1
(minus-count minus plus-count); the order table ord_{2^j}(3) = 1,
2, 2, 4, 8, 16, 32, 64 for j = 1..8 by direct exact computation
(j = 7, 8 are (iii)'s prediction inputs) and the column law on
every observed cell; stratum witnesses 3^a === 1 (mod 2^j) with
a >= 1, ord | a at every cell, the float log_3 index guess guarded
by exact re-exponentiation; and fiber saturation — the defect
vanishes wherever both (1,0) and (1,1) are reachable. Full mode
adds the j = 7 first-opportunity leg: each rig's all-odd class at
l = 32 = ord_{128}(3) rides 32 odd steps, A = 3^32 === 1 (mod 128),
and the psi pair (u === 0 on the plus rig, u === 1 on the minus)
puts the first j = 7 cell at exactly l = 32.
