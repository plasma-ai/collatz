---
name: wall/foundations/L94_entry_chaining_rigidity/evidence
desc: |
  Machine evidence for L94: the chaining/sharp-horizon protocol at
  the germs -1 and -5, the two-germ decomposition at ordered germ
  pairs, the zero-hit forbidden-region sweep with its armed tie
  channel, the same-cycle phase-match realization, the exhaustive
  period <= 9 height table, the 27-orbit anchor, the corrected
  trichotomy classifier with both same-cycle tie witnesses pinned,
  and the 5x+1 map-genericity control.
tags: []
sources: []
created: 2026-07-23T20:37:46Z
updated: 2026-07-23T20:38:13Z
---

# wall/foundations/L94_entry_chaining_rigidity/evidence

[[wall/foundations/L94_entry_chaining_rigidity/_index|..]]

[[wall/foundations/L94_entry_chaining_rigidity/evidence/main.py|main.py]]:
Exact verification of the chaining ledger and sharp horizon, the
two-germ decomposition, forbidden-region emptiness, the same-cycle
clause, the exhaustive period <= 9 height table, the 27-orbit tie
anchor, the corrected run trichotomy on real orbits, and the 5x+1
falsifier control.

***

`main.py` (exact integer/Fraction arithmetic on the shared tools
harness, deterministic, exit 0 = green; ~0.2 s in both `--quick` and
full modes) checks, in order: the chaining ledger and sharp horizon
at w = 10 and w = 10100 over exact-depth entry sweeps; the two-germ
decomposition (min at non-ties, >= lead + 1 at ties) for the ordered
pairs (10, 10100) and (10100, 10); the forbidden-region zero-hit
sweep (entries at -1 of depths 8..20 against all five -5-cycle
points: every beyond-height in-horizon arrival is a tie, with over a
thousand ties realized as the armed control); same-cycle phase-match
arrivals at -14 at full residual depth for d = 4..29; the exhaustive
height table (exactly 4 realizable expanding cycles of period <= 9,
all 12 ordered pairs finite, all-phases maximum 8 at the pair
(-38/11, -146/49), H(10 -> -5) = 2); the 27-orbit anchor (31's
depth-5 horizon against -5 with its single tie at value 107); the
corrected trichotomy classifier over the orbits of 27, 15099, and
exact-depth entries near -5, with all three classes realized and the
two same-cycle tie witnesses pinned; and the 5x+1 control (ledger,
decomposition toward -1/3, cross height 1).
