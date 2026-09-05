---
name: research/spine_potential/g1_tower_kill_l527/leads/integrality_sole_address/evidence
desc: |
  The finite-window exchange-rate check: the source class of every depth
  word at g = 1 is a residue class mod 2^L in the anchor (L the raw
  prefix length), so its least member has at most L bits and realizes
  the word — 775 words exhaustive over 1–3 hops plus four large rays,
  zero violations. Realized-word counting equals positional counting.
tags: []
sources: []
created: 2026-07-30T11:04:09Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/g1_tower_kill_l527/leads/integrality_sole_address/evidence

[[research/spine_potential/g1_tower_kill_l527/leads/integrality_sole_address/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/leads/integrality_sole_address/evidence/main.py|main.py]]: ...

***

The driver is deterministic, standard-library-only, and exact. It derives
the source class from the composed `g = 1` hop equations (THEOREM U per
hop: `m'·2^{d'+1} = 3^d·m + 1`), takes the class's least odd member,
replays `T` itself for the full raw prefix length, and confirms the
realized parity word is exactly the prescribed one with the realizer below
`2^L` — exhaustively over all 775 depth words of 1–3 hops with coordinates
in `{1..5}`, and on four large rays (both the linear and the `⌈3d/2⌉`
families, raw lengths to 2074). Exits 0 iff there are no violations.
