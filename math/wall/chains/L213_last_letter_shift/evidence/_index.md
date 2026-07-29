---
name: wall/chains/L213_last_letter_shift/evidence
desc: |
  Machine evidence for L213: Lemma L verified to r <= 6, the shift
  isomorphism chain-by-chain on all 422 in-cap chains (every tower
  level transferring; 89 unblocked / 333 blocked split), Direction
  A equality on all in-range and extended-cap pairs, the r = 1
  case, and the blocked-undercut hunt (555 blocked +1 chains at
  the 9 high classes, 0 undercuts).
tags: []
sources: []
created: 2026-07-23T20:15:09Z
updated: 2026-07-23T20:15:09Z
---

# wall/chains/L213_last_letter_shift/evidence

[[wall/chains/L213_last_letter_shift/_index|..]]

[[wall/chains/L213_last_letter_shift/evidence/main.py|main.py]]: Exact-integer
verification of Lemma L at r <= 6, Theorem S chain by chain on the 422
backward-walk chains at r <= 4, E <= 20 (the down-shifted and blocked splits,
both signs), the 60 in-range Theorem S+ table pairs, and the exact r = 1 case;
full mode adds the 319310-word extended tower sweep with the zero-undercut
blocked hunt. `--quick` ~0.11 s, full ~0.41 s; r = 5 sits beyond every cap
checked here.

***

`main.py` (exact integer arithmetic, deterministic, exit 0 = green;
`--quick` ~0.11 s, full ~0.41 s -- the full-mode extra is the
319310-word extended tower sweep) checks, in order: Lemma L at
r <= 6 (the solution AP of 2^x == -1 mod 3^r and the level transfer
2^{delta_3(r)} == -1 mod 3^s, s <= r); Theorem S chain-by-chain on
the 422 backward-walk chains at r <= 4, E <= 20 (the shifted word
passes the realization tower at the flipped sign with every level's
congruence transferring, rho preserved, the shifted chain
forward-replayed; the split into 89 unblocked chains whose
down-shift realizes and 333 blocked chains all with
rho >= 2^{E - delta_3(r)}); Theorem S+ in-table (all 29 +1-source
pairs equal) with the Direction B evidence face (all 31 -1-source
pairs equal; 60 pairs total); the exact r = 1 case; and in full
mode the extended sweep over the proved tower predicate (caps
r = 2: E <= 40, r = 3: E <= 40, r = 4: E <= 45; 319310 words, 7187
realized, 74 evenly-sampled forward replays as belt), the +1-side
positivity bound rho <= 2^E - 3^r everywhere, Direction A equal on
all 71 in-cap +1-source pairs (11 at r = 4) and all 74 -1-source
pairs (13 at r = 4), the 9 pinned high classes, and the
blocked-undercut hunt (555 blocked +1 chains examined at high-class
partners, 0 undercuts). r = 5 (delta = 81) is checked nowhere --
the fence is printed by the run.
