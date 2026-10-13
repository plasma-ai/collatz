---
name: theory/g2_divergence/div/L278_welded_lp_feasibility_verdict
desc: |
  L278 (E5 verdict on the welded divergence LP family, terminal):
  all 28 registered c=+1 occupation LPs over renewal blocks are
  FEASIBLE with exact-rational ghost certificates; the surviving
  ghost is the constant-itinerary (1,2,0) spiral, priced by nothing
  beyond cell-existence floors and the elementary V-floor; the twin
  (5,7) control passed row-by-row before any c=+1 read. Death of
  the family, recorded plainly, with the successor doors named.
  Proved (certificate-checked).
tags: []
sources: []
id: L278
statement: |
  Setting (registered E5 family): work with T_c and the certified
  basin bounds of L271; a renewal block of a basin-avoiding c=+1
  orbit is a maximal K-climb run (K >= 0) followed by its
  terminating depth-D crash (D >= 2); occupation cells are (K, D, s)
  with slack stratum s = floor(log2((3n+1)/(V 2^D))) at the crash
  value n, bucketed into {0, 1, 2, 3+}; cell caps K <= 34, D <= 42
  carry explicit aggregate tail cells (loud, never silent); a
  window is w consecutive renewal blocks, w in {16, 64, 256}, plus
  a closed cycle stratum; rows R1-R7 are renewal conservation, the
  L92 identity row, slack floors (L271(iii)), ghost anchors,
  corridor demand, the L142 wedge row (c=+1 side), and
  anti-collision stratum counts, in variants A/B and types P/D; the
  family OF RECORD is the 28 c=+1 systems (grid per V in
  {2^32, 2^40}: {A, B} x ({P, D} x open windows {16, 64, 256} +
  type-P closed stratum); the V = 2^32 copy serialized
  deterministically by the evidence assembler from its certified
  tables, the V = 2^40 copy re-assembled in memory with the same
  assembler). VERDICT (pre-registered outcome 3, DEATH,
  S*-ghost-no-new-pricing): (a) all 28 registered c=+1 LPs are
  FEASIBLE, each certified by an exact-rational occupation point
  satisfying every assembled row; (b) the surviving open-window
  ghost is the single-cell constant-itinerary spiral
  (K, D, s) = (1, 2, 0) -- an S*-type schedule of the L34 shape --
  and NO assembled row prices it (R2 margin 0.1699 per block, R6
  slack, R7 non-binding, rows omitted exactly where they cannot
  bind, R5 vacuous at every registered window): its entire pricing
  is the cell-existence floors carrying the ghost-class minima
  framing of L108 plus the elementary V-floor of L271(iii); (c)
  twin control, gate-checked BEFORE any c=+1 verdict was read: the
  explicit (5, 7) occupation point satisfies all 8 registered c=-1
  type-P LPs row-by-row -- no wall violation; (d) closed-stratum
  ghost = a drift-balanced two-cell mix at L_hi with R2.closure
  margin exactly 2(L_hi - L_lo) = 1/10594047737 (control, no
  claim). The weld adds nothing at the ghost. [map: T_c as in L271;
  V-floors per L271; family of record = the assembled 28 LPs]
status: proved
tier: 0
depends_on:
  - L34
  - L92
  - L108
  - L142
  - L271
created: 2026-07-24T06:40:00Z
updated: 2026-10-07T22:47:23Z
---

# theory/g2_divergence/div/L278_welded_lp_feasibility_verdict

[[theory/g2_divergence/div/_index|..]]

[[theory/g2_divergence/div/L278_welded_lp_feasibility_verdict/_proof|_proof]]: Proof of L278 (certificate argument): the registered family is
finite and deterministic, feasibility of each of the 28 LPs is
exhibited by an exact-rational occupation point checked against
every serialized row, the twin gate is mechanical, and the
pricing clauses are exact margin computations at the ghost. The
heavy steps are machine-checked; this page fixes the logic.

[[theory/g2_divergence/div/L278_welded_lp_feasibility_verdict/evidence/_index|evidence/]]: Machine evidence for L278: the frozen E5 chain re-run in the
registered order -- deterministic table rebuild (21 checks), LP
serialization (14 c=+1 and 14 c=-1 systems at V = 2^32, the 8
c=-1 type-P ones the controls), the (5,7) twin gate (9 checks),
independent row-by-row re-verification of every committed
exact-rational certificate point, the V = 2^40 c=+1 copy
re-assembled in memory (6 checks), and the pricing
account at the surviving ghost (9 checks). Orchestrated by
main.py; certificates under assets/, frozen legs under util/.

***

**Significance (a terminal verdict, kept because death must be
citable).** This row closes the welded divergence LP program: the
hope that assembling every certified per-block constraint (renewal
conservation, the
[[theory/spine_potential/L92_renormalized_value_identity/_index|L92]] identity,
slack floors, ghost anchors, corridor demand, the
[[theory/spine_potential/L142_syracuse_wedge_price/_index|L142]] wedge, and
anti-collision counts) into one LP over occupation measures would
make basin-avoidance infeasible at some registered window. It does
not: every one of the 28 registered c=+1 systems is feasible, and
feasibility is exhibited -- not estimated -- by exact-rational
occupation points checked row-by-row against the serialized LPs.
The surviving ghost is not new: it is the constant-itinerary
(1, 2, 0) spiral, the S*-type schedule already isolated by
[[theory/g2_divergence/b2/L34_ghost_ray_divergence/_index|L34]], and clause (b)
records that the weld prices it by NOTHING beyond the elementary
cell-existence floors (the ghost-class minima framing of
[[theory/models_computation/L108_denominator_realization/_index|L108]])
and the V-floor of
[[theory/g2_divergence/div/L271_taut_crash_absorption/_index|L271]] (iii).
That is the mathematical content of DEATH: at these windows, the
welded family contains no pricing pressure on the S* ghost that the
corpus did not already own.

**Wall discipline.** Clause (c) is the sign control that makes the
death honest: the identical assembly at c = -1 (type P) must be --
and is -- satisfied by the real basin-avoiding witness, the (5, 7)
cycle of L271(iv), row-by-row on all 8 registered c=-1 type-P
systems, and this gate was checked mechanically before any c=+1
verdict was read (the solver refuses to run without the control's
PASS stamp). An infeasible twin would have convicted the row set of
overreach, not the orbits of convergence.

**What survives for successors.** The verdict's named next moves
-- (n1) the pair-transition run cap (the integer certificate
9^6 > 2 * 8^6 caps consecutive spiral blocks at 6 per octave
against the w the registered windows demand, twin-compliant: m = 5
is the c=-1 block-map fixed point, the sign entering via the +c
correction) and (n3) feasible-w anchoring (the sound corridor row
first bites near w ~ 2^40.5, vacuous at every registered window)
-- live as the door set on
[[theory/g2_divergence/div/L271_taut_crash_absorption/_index|L271]]
(run_cap_rows, corridor_anchoring, occupation_refinements,
bs4_cadence), where their post-verdict standing (walled-for-kill
realization arguments, the one open shape) is maintained; this
claim carries no door of its own. None of them was run inside the
registered row set, by pre-registration discipline.

**How to verify.** The family of record is deterministic:
`evidence/util/lp5_build.py` rebuilds and re-certifies the cell
tables (21 internal checks), `evidence/util/lp5_assemble.py`
serializes from them the 14 c=+1 and 14 c=-1 LPs at V = 2^32,
`evidence/util/lp5_twin_control.py`
re-runs the (5, 7) twin gate (9 checks) and stamps the tables hash,
`evidence/util/lp5_verify.py` re-checks every committed certificate
point (`evidence/assets/lp5_certs.json`, `_v40.json`) against every
row -- the V = 2^32 points against the serialized rows with
independent evaluation arithmetic, the V = 2^40 points against an
in-memory re-assembly through the assembler's own row check -- plus
spot re-derivations of the R2/R6/R7 coefficients (6 checks), and
`evidence/util/lp5_price.py` re-establishes clause (b)'s pricing
analysis at the ghost (9 checks). `evidence/main.py` orchestrates
the full chain in that order inside `output/` and fails on any
missed check; exact rational arithmetic decides everything (floats
appear only inside the builder's enclosure hunter, certified
exactly afterward). The frozen leg filenames are preserved
(sibling imports pin them).

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L278 as the citable death of its welded LP lane: all 28 registered
systems feasible, the surviving ghost priced by nothing the corpus did
not already own]].

**Standing.** Proved in the certificate sense: feasibility of each
registered finite LP is exhibited by an explicit exact-rational
point verified against every row, and the clause (b)/(d) margins
are re-derived by the pricing leg. The claim is terminal -- it
records a negative program outcome, and its value is the fence plus
the named successor doors. Statement scope note: the registered
family (caps, windows, buckets, row set) is quantified exactly and
only over the assembled systems the evidence rebuilds
deterministically; no claim is made outside the registered grid.
Recorded by its author (tier 0); awaiting independent verification.
On 2026-10-07 the statement's grid gloss was corrected from "V in
{2^32, 2^40} x {A, B} x {P, D} x open windows {16, 64, 256} + closed
stratum", serialized by the evidence assembler (readable as 32
systems, all serialized), to the grid per V of {A, B} x ({P, D} x
open windows + type-P closed stratum), 2 x 7 = 14 per V, the
V = 2^32 copy serialized and the V = 2^40 copy re-assembled in
memory, with "serialized" read as "assembled" in clause (a), the map
tag and the scope note above (source: `evidence/util/lp5_assemble.py`
`registered_lps` and `main`, `evidence/util/lp5_verify.py` part 4,
as `_proof.md` Step 1 states).

## Roadmap

- [ ] Tier 0 only: awaiting independent fresh-context verification.

**Next:**
1. Independent verification: the verdict is the citable death of
   the program, so a result that comes to rest on the fence makes
   it eligible for review; citing it is not by itself a trigger
   (`docs/anatomy.md` "Tiers").
2. Direct all successor pressure through L271's doors
   (corridor_anchoring is the one open shape); by pre-registration
   discipline nothing more is run inside this claim's registered
   grid.
