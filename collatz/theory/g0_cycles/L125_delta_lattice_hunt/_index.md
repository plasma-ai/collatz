---
name: theory/g0_cycles/L125_delta_lattice_hunt
desc: |
  L125 (the many-move delta-lattice hunt, honest negative): at the
  three named rungs of the 2^n - 3^k lattice (k = 971, 15601,
  190537) the window optima track the information floor D/3^|T| and
  the hunt found no box-shaped rows and no feasible nodes (calibrated
  negative; 37/37 window-exact reruns in the earlier record). The
  rung-lattice floor D(k) is this row's object, read sign-blind by
  the wall's batteries. Adopted row of record; rung arithmetic
  re-verified in-tree. Map: cycle-equation side.
tags: []
sources: []
id: L125
statement: |
  Setting: the cycle-equation rung lattice -- for odd-step count k,
  the RUNG-LATTICE FLOOR is D(k) = min_{n >= 1} |2^n - 3^k|,
  attained at n*(k) = round(k log2 3); delta(k) margins and the
  hunt-space parametrization are those of L120. CAMPAIGN OF RECORD
  (many-move delta-lattice hunt, v1 form; an honest negative): at
  all three named rungs -- k = 971 (n* = 1539, D(k) a 1530-bit
  integer), k = 15601 (n* = 24727, D(k) a 24712-bit integer), and
  k = 190537 (n* = 301994, D(k) a ~3.02e5-bit integer) -- over the
  campaign's sliding windows, the window optima TRACK THE
  INFORMATION FLOOR D/3^|T| (no anomalous concentration), and the
  hunt found NO box-shaped rows and NO feasible nodes (including
  the T48 deep-t checkpoint window k971_T48_s0: box_shaped_rows =
  0, nodes_feasible = 0); the full campaign is window-exact
  reproducible (37/37 at source) with the meet-in-the-middle
  coverage guarantee verified by independent production-width
  brute force. The LLL-embedding diagnosis of record: the hunt
  formalism embeds as a bounded-window lattice reduction, and its
  negative is calibrated (optima at the floor), not vacuous.
  [map: cycle-equation side; rung lattice 2^n - 3^k; windows and
  hunt space per L120's parametrization]
status: proved
tier: 0
depends_on:
  - L120
created: 2026-07-24T12:40:00Z
updated: 2026-09-05T00:54:50Z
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
the window-lattice hunt formalism as one of the four independent
quantifications of the sign datum's smallness. The row itself is a
calibrated negative: it records that the many-move lattice hunt,
run to depth at three rungs spanning five orders of magnitude in k,
found exactly what the information floor predicts and nothing
below it. The space it searched is not defined here:
[[theory/g0_cycles/L120_achievable_set_parametrization/_index|L120
parametrizes the rung's achievable rho-set]], and the recorded
hunt's windows, block-moves, and delta margins are that
parametrization's.

**Area frame.** [[theory/g0_cycles/_index|The g0_cycles chapter frames this row as the
cycle-equation side's calibrated negative: what a bounded-window
lattice hunt over the rung lattice does and does not find]].

**Statement notes (fidelity).** The row of record is the
delta-lattice hunt row of the earlier record (its registry id
L125, alias a2l_hunt_v0), verified there by a fresh-context
adversarial verification report (its Tier 1; the one confirmed finding
was a record defect, repaired there by syncing the statement to
the repaired row -- the form adopted here) -- standing this tree
records but cannot warrant. Retained in this repository: the rung
arithmetic and its program `evidence/main.py`. Not retained: the
hunt's artifacts (window data, MITM coverage runs, the T48
checkpoint); only their headline verdicts are adopted, as the
recorded hunt's verdicts of record.

**How to verify.** The rung arithmetic is exact:
`evidence/main.py` computes D(k) for k = 1..16 by direct
minimization (checking the minimum sits at n = round(k log2 3)
and at no other n), and for the three named rungs verifies with
exact big integers that n*(k) is as stated and that
|2^{n*} - 3^k| has exactly the stated bit-length (1530 bits at
k = 971; 24712 at k = 15601; 301971 bits at k = 190537, the
"~3.02e5" of the statement); runtime seconds. The hunt clauses are
adopted at recorded standing; re-running them means porting the
lll1 hunt harness -- the promotion path, not claimed here.

**Standing.** Rung arithmetic proved in-tree (exact); hunt
clauses adopted from the row of record at its recorded
standing. Recorded by the filing author (tier 0). Consumers: L333
(N2 stratum), L154 (formalism 4), the wall chapter's four-formalism
census.

## Roadmap

The proved rung arithmetic and the adopted hunt standing are
recorded in the prose above. One obligation remains:

- [ ] Promotion path: port the lll1 hunt harness and re-run the
  hunt clauses in-tree, converting adopted standing into
  standing this tree can warrant.

**Next:**

1. Port the hunt harness and re-run the hunt in-tree -- the row
   is tier 0 with named consumers (L333's N2 stratum, L154's
   formalism 4), so the in-tree re-run is the move that de-risks
   every consumer.
