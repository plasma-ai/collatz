---
name: theory/g0_cycles/L125_delta_lattice_hunt
desc: |
  L125 (the many-move delta-lattice hunt, honest negative): the rung
  arithmetic of the 2^n - 3^k lattice at the three named rungs
  (k = 971, 15601, 190537) -- the minimizing exponents n* and the
  exact bit-lengths of D(k) -- is proved in-tree by exact big-integer
  computation. Open, not proved in this tree (author-recorded): the
  hunt verdict -- window optima tracking the information floor
  D/3^|T|, no box-shaped rows, no feasible nodes, all 37 windows
  reproduced on the recorded rerun -- and the LLL-embedding
  diagnosis. The rung-lattice floor D(k) is this row's object, read
  sign-blind by the wall's batteries. Map: cycle-equation side.
tags: []
sources: []
id: L125
statement: |
  Setting: the cycle-equation rung lattice -- for odd-step count k,
  the RUNG-LATTICE FLOOR is D(k) = min_{n >= 1} |2^n - 3^k|,
  attained at n*(k) in {floor(k log2 3), ceil(k log2 3)} (equal to
  round(k log2 3) at the three named rungs, not in general: at
  k = 6, n = 9 gives 217 and round(6 log2 3) = 10 gives 295);
  delta(k) margins and the hunt-space parametrization are those of
  L120. The three named rungs are k = 971 (n* = 1539, D(k) a
  1530-bit integer), k = 15601 (n* = 24727, D(k) a 24712-bit
  integer), and k = 190537 (n* = 301994, D(k) a ~3.02e5-bit
  integer).
  OPEN (not proved in this tree; author-recorded, the hunt harness
  and window data not held here): THE RECORDED HUNT (many-move
  delta-lattice hunt; an honest negative): at all three named
  rungs, over the hunt's sliding windows, the window optima TRACK
  THE INFORMATION FLOOR D/3^|T| (no anomalous concentration), and
  the hunt found NO box-shaped rows and NO feasible nodes
  (including the T48 deep-t checkpoint window k971_T48_s0:
  box_shaped_rows = 0, nodes_feasible = 0); the full hunt is
  window-exact reproducible (all 37 windows reproduced on the
  recorded rerun) with the meet-in-the-middle coverage guarantee
  verified by independent production-width brute force. The
  LLL-embedding diagnosis: the hunt formalism embeds as a
  bounded-window lattice reduction, and its negative is calibrated
  (optima at the floor), not vacuous. [map: cycle-equation side;
  rung lattice 2^n - 3^k; windows and hunt space per L120's
  parametrization]
status: proved
tier: 0
depends_on:
  - L120
created: 2026-07-24T12:40:00Z
updated: 2026-10-08T03:14:28Z
---

# theory/g0_cycles/L125_delta_lattice_hunt

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L125_delta_lattice_hunt/evidence/_index|evidence/]]: Machine evidence for L125's rung arithmetic: D(k) =
min_n |2^n - 3^k| verified against brute-force minimization for
k = 1..16, and the three named rungs' minimizing exponents and
exact bit-lengths (1539/1530, 24727/24712, 301994/301971)
verified by big-integer computation.

***

**Significance.** This is the filed target for two standing reads:
the wall's consumption battery
[[theory/wall/wallb/excursion/L333_consumption_battery/_index|L333]] reads
the rung-lattice floor D(k) as its N2 stratum (blind by type: the
read's input signature has no sign slot), and the signed-term
stress test
[[theory/wall/sign_datum/L154_signed_term_stress_test/_index|L154]] cites
the window-lattice hunt formalism as the fourth of the four
formalisms through which it puts the signed term, one that cannot
read the term, so its prediction there is floor-tracking. The row's
open part, author-recorded, is a calibrated negative: it records that the many-move
lattice hunt, run to depth at three rungs spanning more than two
orders of magnitude in k (971 to 190537), found exactly what the
information floor predicts and nothing below it. The space it searched is not defined here:
[[theory/g0_cycles/L120_achievable_set_parametrization/_index|L120
parametrizes the rung's achievable rho-set]], and the recorded
hunt's windows, block-moves, and delta margins are that
parametrization's.

**Area frame.** [[theory/g0_cycles/_index|The g0_cycles chapter frames this row as the
cycle-equation side's calibrated negative: what a bounded-window
lattice hunt over the rung lattice does and does not find]].

**Statement notes (fidelity).** Retained in this repository: the
rung arithmetic and its program `evidence/main.py`. Not retained:
the hunt's artifacts (window data, MITM coverage runs, the T48
checkpoint); only their headline verdicts are recorded, as the
hunt's author-recorded verdicts.

**How to verify.** The rung arithmetic is exact:
`evidence/main.py` computes D(k) for k = 1..16 by direct
minimization and checks that a band of exponents around the
bit-length of 3^k attains the brute-force minimum (it does not
check that the minimizer is round(k log2 3), which fails at k = 6,
where n = 9 gives 217 and round(6 log2 3) = 10 gives 295), and for
the three named rungs verifies with exact big integers that n*(k)
is as stated and that |2^{n*} - 3^k| has exactly the stated
bit-length (1530 bits at k = 971; 24712 at k = 15601; 301971
bits at k = 190537, the "~3.02e5" of the statement); runtime
seconds. The hunt clauses are author-recorded; re-running them
means porting the hunt harness, which is not held here -- the
promotion path, not claimed here.

**Standing.** Rung arithmetic proved in-tree (exact); hunt clauses
author-recorded, their artifacts not held here. The statement was
re-scoped to the rung arithmetic the tree proves, with the hunt
clauses in its open part, because the tree holds neither the hunt
harness nor the window data those clauses rest on and so cannot
re-run them; the row's status judges the rung arithmetic only.
Recorded by the filing author (tier 0). Consumers: L333 (N2
stratum), L154 (formalism 4), the wall chapter's four-formalism
census. On 2026-10-07 the statement's minimizer clause was
corrected from "attained at n*(k) = round(k log2 3)" to "attained
at n*(k) in {floor(k log2 3), ceil(k log2 3)}", the rounding
holding at the three named rungs but not in general (direct
computation: |2^9 - 3^6| = 217 < 295 = |2^10 - 3^6|, as How to
verify records).

## Roadmap

The proved rung arithmetic and the author-recorded hunt standing
are recorded in the prose above. One obligation remains:

- [ ] Promotion path: port the hunt harness and re-run the hunt
  clauses in-tree, converting author-recorded standing into
  standing this tree can warrant.

**Next:**

1. Port the hunt harness and re-run the hunt in-tree -- the row
   is tier 0 with named consumers (L333's N2 stratum, L154's
   formalism 4), so the in-tree re-run is the move that de-risks
   every consumer.
