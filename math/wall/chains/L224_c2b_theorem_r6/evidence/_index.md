---
name: wall/chains/L224_c2b_theorem_r6/evidence
desc: |
  Machine evidence for L224: engine calibration against the L245
  objects, the Lemma R invariance grid at r = 6, the exact V-table
  over Z/486 (486/486 witnessed, V_max = 35957, the 2^20 exactness
  gate), the census cross-check, the complete very-high census,
  the five window closures (11 peel-certified candidates plus a
  positive control), witness replays, the tail-family and
  trailing-one-ladder support checks, and the small-r one-line
  C2'b cross-check.
tags: []
sources: []
created: 2026-07-23T20:48:22Z
updated: 2026-07-23T20:48:22Z
---

# wall/chains/L224_c2b_theorem_r6/evidence

[[wall/chains/L224_c2b_theorem_r6/_index|..]]

[[wall/chains/L224_c2b_theorem_r6/evidence/main.py|main.py]]:
Exact-integer calibration against the committed r = 3..5 tables, the
r = 6 Lemma R invariance grid, the from-scratch 486-residue V-table
(V_max = 35957), census cross-checks, the complete very-high census with
its five window closures by greedy 2-adic peel, witness replays, the
tail-family identity, and the ladder data.

***

`main.py` (exact integer arithmetic, deterministic, exit 0 = green;
~0.5 s in `--quick` mode, ~0.6 s full) checks, in order: engine
calibration — the r = 3..5 V-tables rebuilt from scratch must
reproduce the committed L245 numbers (18/54/162 residues, V_max =
329/2011/8807) before any r = 6 statement is made; the Lemma R
invariance grid at r = 6 (54432 (P, e, c) points in full mode, zero
period-486 violations); the r = 6 V-table rebuilt at prefix cap 20
with every residue witnessed (486/486) and V_max(6) = 35957 < 2^20
(the exactness gate); the census cross-check at r = 6 (mu >= V on
every realized class, equality with realization whenever 2^E > V;
E <= 30 in full mode); the complete very-high census (bar (6,6) plus
the five non-bar classes with their exact minima, the gate 2^E <= V
at each, and E <= 15 from 2^E <= 35957); the five window closures
(the (6,8) window empty by alignment, the 11 candidates at the other
four all killed by the complete greedy peel, plus a positive control
peeling every census witness back to its own prefix sums); the six
witness replays (bar chain and five non-bar minima: stated words and
v_0, forward replay to 1, margin identity, level-0 congruence,
oddness); the tail-family identity at r = 3..6 (remark support); the
trailing-one ladder on the six inherited minima with non-bar counts
2/4/5 (door-data support, observed not claimed); and the one-line
C2'b cross-check on all realized r <= 3 classes with both partners
inside the cap, both directions. FENCES: the Theorem W floor at
r = 6 is proof-only (partner classes at E + 243, zero sweep
instances); nothing at r >= 7 is checked. `--quick` shrinks only the
grid and census caps; every load-bearing numeral is recomputed in
both modes.
