---
name: theory/g2_divergence/z/L313_critical_line_residue_routing
desc: |
  L313 (the lock's F1 routing): the critical-line residue of the
  wall's F1 face -- divergent tail words at density 1/L3, uncapped
  at every fixed rational subcritical slope -- partitions exactly
  into the zero-entropy corner (-> F3), the pinch band (-> the H2
  corridor terrain, straddle certified by integer compares), and
  cofinal supercritical excursions (-> F2). Five not-capped
  exhibits mark where the certificates are tight. Routes the face,
  does not close it. Proved.
tags: []
sources: []
id: L313
statement: |
  Conventions: T is the shortcut Collatz map (T(x) = (3x+1)/2 for x
  odd, x/2 for x even); the parity word of an orbit records 1 at odd
  steps, 0 at even steps; L3 = log2 3 (irrational: 2^a != 3^b for
  positive integers, by parity). For a binary word, ones(m) is the
  ones-count of the length-m prefix; a factor is a contiguous
  subword; a word of length m with k ones is subcritical iff
  3^k <= 2^m and supercritical iff 3^k > 2^m; the word is
  (alpha, D)-upper-capped (alpha rational, D >= 0) iff ones(m) <=
  alpha m + D for every prefix length m; the prefix defect is
  delta(m) = m/L3 - ones(m); e(n) = max{j : 3^j <= 2^n} =
  floor(n/L3); the canonical mechanical word is W(n) = e(n+1) - e(n)
  (so ones(m) = e(m) on every prefix). F1, F2, F3 name the residual
  faces of the wall's sign-asymmetry partition of divergent-orbit
  tail words, and s* the anchored tail start (supplier registry ids,
  plain-text pins: L261 for the face naming and the quasi-cycle
  scope line, L304 for the anchored divergence dichotomy whose
  second horn H2 is the pinch and for the anchor's existence): F1 =
  near-critical subcritical near-periodic words, F2 = the
  positive-entropy supercritical bulk, F3 = the all-scale
  continued-fraction condition on the zero-entropy corner. THE
  REDUCED OBJECT: F1's residue after the wall's anchored
  discrepancy kill and vanishing value-floor collar (registry id
  L265) -- tail words on [s*, infinity) of divergent T-orbits at
  the critical line: window density -> 1/L3 and not
  (alpha, D)-upper-capped at any fixed rational subcritical slope;
  every such word is aperiodic (an eventually periodic tail forces
  a cycle by realizer rigidity, registry id L260, and cycles are
  bounded). THEOREM (certified reduction): the residue partitions
  exactly by two binary splits -- Split 1: either (S) some suffix
  has every factor subcritical, or (X) supercritical factors occur
  cofinally; Split 2, on branch (S) with delta measured on the
  all-subcritical suffix: either (S-i) delta is bounded, or (S-ii)
  delta is unbounded (and o(m), at critical density) -- and each
  cell routes onto a named committed object: (S-i) -> F3, the
  zero-entropy corner, whose canonical member is the mechanical
  word (ones(m) = e(m), exact bracket 3^e(m) <= 2^m < 3^(e(m)+1),
  delta(m) in (0, 1)); (S-ii) -> the H2 pinch band = corridor
  terrain, with the geometric contact CERTIFIED: the critical line
  1/L3 lies strictly inside the flat-return density corridor
  [1/log2(124/41), 2/3] (the M = 2 cell, supplier registry id L295)
  by the integer compares 124 > 3*41 (lower edge) and 2^3 < 3^2
  (upper edge), strictness witnessed by 63/100 strictly between the
  edges (2^100 * 41^63 < 124^63 and 3^63 < 2^100); (X) -> F2
  (supercritical-side windows are F2 terrain by the quasi-cycle
  scope line, L261). KILLED COMPLEMENT (why the residue is the
  critical line, not a band): words (alpha, D)-upper-capped at any
  fixed rational subcritical slope are dead on divergent tails --
  the exact value telescope x_(s*+m) 2^m = x_s* 3^ones(m)
  prod (3x+1)/(3x) over the odd points (registry id L304, Theorem
  AF(i)), priced at odd points >= 41 (all but finitely many on a
  divergent orbit), drives x below 1 under any prefix cap below
  the certified wall 39168/62539 (subcritical by
  3^39168 < 2^62539; 62539/39168 > L3 + log2(124/123) by L265's
  certificates, whose RL3a kills only the stronger factor-wise
  cap), extended to every fixed rational subcritical slope by the
  vanishing collar (pricing at points >= X0 with
  c(X0) = log2(1 + 1/(3 X0)) -> 0; certified instance
  c(2^20) < 1/8192, committed integer form
  (3*2^20 + 1)^8192 < 2*(3*2^20)^8192). RESIDUE MEMBERSHIP (the
  corner is not vacuous): the mechanical word is not capped at
  certified subcritical slopes -- five exhibits, rows
  (alpha = a/b, D, m*, e(m*), slack = e(m*)*b - a*m* - D*b):
  (5/8, 1, 338, 213, +6), (5/8, 10, 1856, 1171, +8),
  (41/65, 1, 12460, 7861, +40), (41/65, 5, 37379, 23583, +31),
  (306/485, 1, 1042835, 657955, +180), each slope certified
  subcritical by its own integer power compare, the 306/485 row
  riding the exact margin identity 15601*485 - 306*24727 = 23 from
  the certified convergent bound 3^15601 < 2^24727; supercritical
  control: the cap (2/3, 2) never fires on the mechanical word.
  HONESTY CLAUSE ON-ROW: the reduction ROUTES the face onto
  committed terrain, it does NOT close it -- F1's closure = the
  closures of F2/F3/H2 on the routed pieces. [map: T (shortcut),
  orbits priced through parity words; all certificates are exact
  integer compares]
status: proved
tier: 0
depends_on: []
created: 2026-07-24T01:40:00Z
updated: 2026-10-07T20:39:11Z
---

# theory/g2_divergence/z/L313_critical_line_residue_routing

[[theory/g2_divergence/z/_index|..]]

[[theory/g2_divergence/z/L313_critical_line_residue_routing/_proof|_proof]]: Proof of L313: the residue is exactly the critical line (capped
words die by the wall's anchored kill plus collar; critical-line
words are uncapped by the o(m)-vs-linear defect argument); the
two-split partition is an exact trichotomy; the three routes with
the corridor straddle certificates derived; the not-capped
exhibit table with its integer slack identity; the aperiodicity
corollary; and two folded waypoints -- the face audit and the F2
routing with the schedule-side interface theorem.

[[theory/g2_divergence/z/L313_critical_line_residue_routing/evidence/_index|evidence/]]: Machine evidence for L313: the straddle, wall, collar, and margin
certificates (E-block), the mechanical-word bracket to horizon
with flip controls (W-block), the five not-capped exhibit rows
with exact integer slacks plus the supercritical control
(N-block), the per-scale kill-cell replay with no-kill control
(Z-block), the run-length = entry-depth join (R-block), and the
folded schedule facts at (17, 27) and (19, 30) (F-block). Exact
integers; no floats; ~1 s in both modes.

***

**Significance.** The wall's sign-asymmetry partition leaves three
residual faces on divergent-orbit tail words, and F1 -- the
near-critical subcritical face, the one the positivity floor cannot
read -- is where the sign asymmetry bites hardest. This claim is the
lock's carrier row: it proves that after the wall's anchored
discrepancy kill, what survives of F1 is exactly the critical line,
and that the critical-line residue partitions exactly -- by two
binary splits, with every cell routed onto a named committed object:
the zero-entropy corner to F3 (the all-scale continued-fraction
condition), the pinch band to the H2 corridor terrain (with the
geometric contact certified by one-line integer compares), and the
cofinal supercritical excursions to F2. The reduction ROUTES the
face; nothing here closes it. Its value is exactness: F1's closure
becomes the closures of the three routed pieces, each of which has a
named owner and a named missing statement -- readable from this
claim's doors.

**Provenance (census).** This claim is the registry row of the
lock's face audit page; two same-page inline verdicts are folded
here as unminted waypoints (see _proof.md appendices): the FACE AUDIT
(the per-face exact missing statements, touching objects, and sign
ledgers -- an instrument row, never separately minted) and the F2
ROUTING with the SCHEDULE-SIDE INTERFACE (the floor-word schedule
kill and its census consequence). Consumption trigger, both
appendices: any load-bearing citation of a folded waypoint from
another claim mints it a row first. The third same-page verdict --
the F3 partial closing theorem -- is its own claim,
[[theory/g2_divergence/z/L441_cf_lock_partial_closing_theorem/_index|L441]]
(minted from the same census), and this page's f3_residual door
points there rather than restating it.

**Statement repairs (explicit, vs the statement of record).** None substantive.
Two recorded precision repairs from the source page's own review are preserved
as filed: the condition-C notation names rung
word-lengths, not denominators; and the (S-ii) route names the component split
-- the corridor chain reads the coast component of a pinch-band word, the
non-coast component rides the score-horn roads. One prose-level correction is
carried on this page rather than silently dropped: the source page's G2'-Z
conditional paragraph claimed any finite irrationality measure for L3 would
close the corner at all scales; that claim did not survive the exact derivation,
and the correction (a finite measure serves rung availability only) lives with
the derivation on
[[research/g2_divergence/z/cf_lock_partial_closing_theorem_l441/doors/r_a_canonical_availability/_index|L441's
availability door]].

**How to verify.** [_proof.md](_proof.md) is the complete argument,
self-contained: the killed-complement and membership lemmas are
elementary defect arithmetic against the wall's pinned kill
theorems; the partition is an exact trichotomy; the routing
certificates are one-line integer compares, each derived in place.
`evidence/main.py` re-verifies every certificate and exhibit in
exact integer arithmetic (quick and full modes differ only in scan
horizons), plus the folded schedule facts and the per-scale
kill-cell replay.

**Fences.** (a) A reduction row: F1 is not closed here, and no new
kill content is contributed to F2/F3/H2 beyond the routing
certificates. (b) Branch (S) quantifies over suffixes -- tail
statements only; no uniform-window claim is made (the wall's 0^100
witness blocks any, registry id L265). (c) Corner-membership
exhibits are about the canonical mechanical word; no claim that
(S-i) contains an integral-orbit realization -- that is exactly what
F3 would decide. (d) The corridor and its cells are the wall's
(registry ids [[theory/wall/wallb/d1/L295_flat_return_ledger/_index|L295]],
[[theory/wall/wallb/d1/L296_recert_quantum/_index|L296]] and kin); this claim consumes
their statements at their committed rows and certifies only the geometric
contact. (e) All machine windows are stated loud in the evidence;
nothing rests on absence beyond them.

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L313 as the routing theorem of its z lane: the divergence face split
exactly along the critical line, every residue certified by integer
compares]].

**Standing.** Proved (see [_proof.md](_proof.md)); machine evidence green in
quick and full modes, exact integers throughout, floats nowhere. The wall
suppliers this claim consumes are filed in the wall's
[[theory/wall/wallb/d1/_index|wallb/d1]] lane (_proof.md's supplier block links each
row at its committed statement); the statement's own supplier citations predate
those filings and remain by registry id. The face's live frontier is exactly
this claim's doors: the
[[research/g2_divergence/z/critical_line_residue_routing_l313/doors/f1_pinch_closure/_index|f1_pinch_closure]]
door carries F1's own central wall (the H2 pinch kill -- the exact missing
statement whose proof, joint with the committed H1 branch, closes divergence
outright); the
[[research/g2_divergence/z/critical_line_residue_routing_l313/doors/f2_corridor_closure/_index|f2_corridor_closure]]
door carries F2's residual (wall-owned corridor terrain, with the delineation
stated); the
[[research/g2_divergence/z/critical_line_residue_routing_l313/doors/f3_residual/_index|f3_residual]]
door points to
[[theory/g2_divergence/z/L441_cf_lock_partial_closing_theorem/_index|L441]], where the
corner's per-scale kill is extended to every value scale b0 <= 23683 and the
all-scale residual is named exactly as (R-a) availability and (R-b) timing; and
the
[[research/g2_divergence/z/critical_line_residue_routing_l313/doors/schedule_switching/_index|schedule_switching]]
door carries the folded interface theorem's consequence -- escaping corridor
walks must switch tight-cell words cofinally, making the census multiplicity
data load-bearing for the corridor endgame. On 2026-10-07 the
statement's killed-complement clause was corrected from "the anchored
discrepancy kill at the certified wall" (L265's RL3a, which is stated for
the factor-wise cap, not the prefix cap defined here) to the exact value
telescope of L304 Theorem AF(i) priced at L265's certified constants, which
kills the prefix cap at the same wall and, with the vanishing collar, at
every fixed rational subcritical slope; the conclusion is unchanged. On
2026-10-07 the proof's sections 2.1, 5 and 8 were repaired to match: section
5 now derives the kill from that telescope in place of citing RL3a.

**Standing addendum (verification pass).** Author-recorded (tier 0): no
independent verification record (subject date, paths, verdict, grade) is
retained under `evidence/verify/`. This card describes an independent
fresh-context refutation review -- the statement and both provenance-ridered
appendices verified against the rows of record; every load-bearing step
re-derived by hand (all E-certs, the killed-complement defect arithmetic in both
directions, the literal-negation trichotomy, the aperiodicity syllogism with its
pinned supplier, all five slack identities with the margin identity, and the
appendix off-by-one and fixed-point integrality logic), with the full residue
characterization honestly pinned rather than over-derived; both evidence modes
green with negative controls on every E-cert and four mutation probes convicting
red and fast; all four doors matched to the source face-audit record with the
unexecuted (19, 30) rotation scan honestly declared; and four original attacks
-- an independent e-oracle over all five rows, all 27 rotation constants of the
(17, 27) floor word recomputed by affine-map composition (a different method
than the closed-form sum), the rung profile rebuilt as a Christoffel word with
an independent engine, and a firing-phase analysis showing the b0 = 60 kill
fires at exactly the min-defect phase (so the replay is sound under the
strictest per-alignment reading) -- as having failed to refute the claim. The
review's two findings need no page change: the W2 flip controls are
demonstrative but covered in practice through W1 (the verifier's own
word-generator mutant convicts), and the empty depends_on across the z lane is
the corpus-wide plain-text-pin convention for the wall suppliers, not a defect
of this page. The review's harness is retained verbatim as
[[theory/g2_divergence/z/L313_critical_line_residue_routing/evidence/verify/_index|verify]]
evidence, a reviewer leg without a report or grade, so it confers no tier. A
graded report alone could not put a tier-1 acceptance in force while a
load-bearing wall supplier stands at tier 0: of the statement's plain-text
pins, L261 (which read tier 2 until it was lowered on 2026-09-18), L260
(realizer rigidity, the aperiodicity step), L265 (the anchored kill and collar),
L304 (the anchor) and L295 (the M = 2 corridor cell) all stand at tier 0 in the
live ledger, and a grader decides under the dependency check which of these
are load-bearing citations and which definitional material.

## Roadmap

- [ ]
  [[research/g2_divergence/z/critical_line_residue_routing_l313/doors/f1_pinch_closure/_index|f1_pinch_closure]]
  -- F1's own central wall: the H2 pinch kill, joint with the committed H1
  branch closing divergence outright.
- [ ]
  [[research/g2_divergence/z/critical_line_residue_routing_l313/doors/f2_corridor_closure/_index|f2_corridor_closure]]
  -- F2's residual, wall-owned corridor terrain.
- [ ]
  [[research/g2_divergence/z/critical_line_residue_routing_l313/doors/f3_residual/_index|f3_residual]]
  -- pointer to L441's (R-a)/(R-b) doors.
- [ ]
  [[research/g2_divergence/z/critical_line_residue_routing_l313/doors/schedule_switching/_index|schedule_switching]]
  -- the dwell bound and the unexecuted (19, 30) rotation scan.
- [ ] Tier 1: an independent fresh-context refutation review under the
  verification contract, with its report (subject date, paths, verdict)
  and a distinct grader's grade retained under `evidence/verify/`; the
  retained reviewer harness there is a leg, not a report, and the acceptance
  is in force only once the tier-0 wall suppliers the statement pins -- L261
  (the face naming and the quasi-cycle scope line), L260 (realizer rigidity,
  the aperiodicity step), L265 (the anchored kill and collar), L304 (the
  anchor) and L295 (the M = 2 corridor cell) -- stand at tier 1 or above
  wherever a grader reads them as load-bearing citations rather than
  definitional material.

**Next:**

1. [[research/g2_divergence/z/critical_line_residue_routing_l313/doors/schedule_switching/_index|schedule_switching]]
   -- run the 30-rotation scan at the (19, 30) floor (declared unexecuted);
   cheap and it hardens the interface theorem's census consequence.
2. [[research/g2_divergence/z/critical_line_residue_routing_l313/doors/f1_pinch_closure/_index|f1_pinch_closure]]
   -- the highest-value target: press corridor-cell narrowing on the routed
   coast component (the pinch class is word-realizable, so closure needs
   orbit/value input).
3. [[research/g2_divergence/z/critical_line_residue_routing_l313/doors/f3_residual/_index|f3_residual]]
   -- advance via L441's (R-a) availability and (R-b) timing doors.

## Research

Approaches and exploratory work concerning L313 are collected in
[[research/g2_divergence/z/critical_line_residue_routing_l313/_index|its research collection]].
