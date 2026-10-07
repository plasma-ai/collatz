---
name: theory/wall/wallb/d1/L296_recert_quantum
desc: |
  L296 (the re-certification quantum): every pd time issues a cone
  and each hop tightens it by a quantum Q = 2g - 3 Delta v >= 0
  telescoping to exactly 2N per segment; the certificate prices its
  own segment's head — at M = 2 the ramp 3O <= 2N - 3, three
  integer units below FR3's cap; funded M = 2 segments need O >= 17
  and N >= 27, first surviving cell (17, 27), FR3's density-2/3
  cell ramp-dead. Proved; map: T, q = 3.
tags: []
sources: []
id: L296
statement: |
  q = 3 throughout; no general-q claim. T is the 2-branch map
  T(x) = (3x+1)/2 for odd x, x/2 for even x (the shared tools
  package fixes the definitions); v(x) = v_2(x+1); D3(x) =
  max_{k>=0} (3 v(T^k(x)) - 2k), finite by certified stopping; pd
  iff D3 = 3v; COAST = pd with D3 = 0 (equivalently even pd); a
  1-run is a maximal block of odd steps; SEGMENT = the window
  between two CONSECUTIVE coast times (N steps, O odd steps);
  FUNDED = x_end >= x_start with every odd point >= 41. This claim
  works L295's open faces — the nested quiet cone at its first
  cross-certificate face (what one FR0 re-issue costs the segment
  that follows it) and the funded M = 2 corridor. Consumed inputs,
  cited: FR0/FR1(b)/FR2(a)/FR3 and the segment machinery (L295,
  in-cluster), CP1/CP2 (L294, in-cluster), RL1 (L265), OL1 (L241),
  M1 certified stopping (L304), the W2(i) recursion (L241).
  LEMMA RC0 (THE PD-CONE LEDGER; unconditional, any orbit):
  (a) EVERY pd time p issues a cone — 3 v(x_{p+k}) <= 3 v(x_p) + 2k
  for ALL k >= 0; a coast is exactly the v(x_p) = 0 instance (FR0).
  (b) For consecutive pd times p < p' at gap g = p' - p, the
  tightening quantum Q := 2g - 3 (v(x_{p'}) - v(x_p)) satisfies
  Q >= 0, and the cone re-issued at p' is TIGHTER than the p-cone
  shifted to p' by exactly Q at every future offset (OL1's pd-pair
  inequality re-read as cone algebra). (c) TELESCOPE: over the pd
  chain s = p_0 < p_1 < ... < p_r = s' of a segment,
  Sum_i Q_i = 2N EXACTLY — each segment distributes a total
  re-certification quantum of exactly 2N over its pd hops, none
  negative.
  THEOREM RC1 (THE RE-CERTIFICATION RAMP; M = 2 exact form): the
  starting coast's certificate prices its OWN segment's head:
  (i) the offset-1 point is EVEN (FR0 at k = 1: 3v <= 2 forces
  v = 0); (ii) a 1-run of length L entering at offset k has
  3L <= 2k (RL1 entry depth + FR0 at the entry offset) — so no run
  entry at offset 1 and no length-2 entry before offset 3.
  Consequently, on ANY segment with N >= 2 steps whose maximal
  1-runs all have length <= 2: 3O <= 2N - 3, equivalently
  O <= floor((2N - 3)/3), TIGHT at N == 0 mod 3 via the extremal
  word 0 1 0 (1 1 0)^* on the interior offsets — THREE integer
  units below FR3's M_seg = 2 cap 3O <= 2N. The maximum is
  DP-exhausted for N <= 60. Scope: on a pure-(III) tail with depth
  cap M = 2 the run hypothesis holds EVENTUALLY (FR2(a)); at any
  realized segment with M_seg <= 2 the bound is UNCONDITIONAL —
  only FR0 at the starting coast and RL1 are used, fundedness
  nowhere.
  THEOREM RC2 (THE CORRIDOR NARROWED AT M = 2; certificate-level):
  funded segments (FR1(b): 41^O 2^N <= 124^O) meeting the ramp
  3O <= 2N - 3 require O >= 17 AND N >= 27. Every cell (O, N) with
  N <= 26 is integer-killed (41^O 2^N > 124^O for every
  ramp-admissible O, including O = 0, where FR1(b) itself reads
  2^N <= 1); every O <= 16 is killed at its minimal
  ramp-admissible N = ceil((3O + 3)/2), with monotone worsening in
  N. The FIRST surviving cell is (O, N) = (17, 27):
  124^17 >= 41^17 2^27 exact, ramp TIGHT (51 = 51). Near the
  minimum the survivors form a sparse ladder — (17, 27), (19, 30),
  (21, 33) alive; (18, 29), (20, 32) dead — with exact committed
  near-miss margins (N = 24 at O = 15 misses by the exact integer
  894587120087883508034087944192; O = 16 at its minimal admissible
  N = 26 misses by 1154537616164860343122899341672448). FR3's
  certificate-level M = 2 aliveness arithmetic — the density-2/3
  block compare 15376 > 13448 at the (2, 3) cell — is RAMP-DEAD
  (3*2 = 6 > 3 = 2*3 - 3): the corridor narrows from "any
  density-2/3 word" to segments of >= 27 steps with >= 17 odd
  steps and cone-pinned heads.
  FORCED CONSEQUENCE (integral orbits): on any divergent integral
  T-orbit in the pure-(III) regime at depth cap M = 2, eventually
  every funded segment is >= 27 steps long and carries >= 17 odd
  steps; every segment head is cone-pinned (first step even; any
  offset-2 odd is an isolated depth-1 arrival; no length-2 run
  before offset 3); and funded segments recur infinitely often
  (FR1(c)) — the orbit pays the three-unit quantum 2N - 3O >= 3 at
  EVERY M_seg <= 2 segment, funded or not. M = 1 is impossible
  (FR3); the live floor M = 2 carries a 27-step minimum gauge.
  WHAT IS NOT CLAIMED (load-bearing): (1) NO kill on (III) at
  M = 2 — (17, 27) survives this claim's exact arithmetic; the
  corridor NARROWS, it does not close; no realization claim on any
  extremal word; L295's natural-battery fence stands (no funded
  M_seg <= 2 segment in-battery, so RC1's in-vivo leg runs on the
  36 UNFUNDED realized M_seg <= 2 segments and RC2 is
  certificate-level arithmetic). (2) M >= 3 ramps are NOT priced:
  the first depth-M entry obeys 3M <= 2k generally, but the exact
  deficit is computed only at M = 2 (named open; at M >= 3 the
  corridor is wide and a bounded deficit cannot close it — the
  honest expectation is a per-M minimum-N gauge, not a kill).
  (3) "Eventually" inherits FR2's exception horizon (finitely many
  deep pd times / sub-41 points / over-D0 chains); no uniformity
  over the orbit head. (4) The battery is convergent-or-engineered
  finite data — calibration, never divergence evidence; q = 3
  committed domain; every verdict is an integer compare, decimals
  appear nowhere in verdict arithmetic [map: T, q = 3]
status: proved
tier: 0
depends_on:
  - L294
  - L295
created: 2026-07-24T02:20:00Z
updated: 2026-10-07T21:10:04Z
---

# theory/wall/wallb/d1/L296_recert_quantum

[[theory/wall/wallb/d1/_index|..]]

[[theory/wall/wallb/d1/L296_recert_quantum/_proof|_proof]]: Proof of L296 (the re-certification quantum): RC0 from D3's
attained-sup identity and OL1 read as cone algebra, with the
exact 2N telescope from the coast endpoints; RC1 by the cone-head
facts (offset-1 even, entries 3L <= 2k) plus a block-covering
case split, tight via the constructed word 0 1 0 (110)^*; RC2 by
exact integer arithmetic on the funded form against the ramp.

[[theory/wall/wallb/d1/L296_recert_quantum/evidence/_index|evidence/]]: Machine evidence for L296: the pd-cone ledger (902 pd times,
apparatus-labeled) with the hop quantum and exact 2N telescope
(509 hops, 121 segments), the ramp DP with the constructed
extremal word and a brute-force cross-check over all interior
words N <= 14, the in-vivo cone-head facts (221 run entries, 36
M_seg <= 2 segments), the full RC2 certificate arithmetic, and
the constant-3 exactness probe. 13 checks, exact integers; quick
~0.3 s, full ~0.4 s, exit 0 = green.

***

**Significance.** The quantum round of the F2 face program (the chain
runs L266, L291, L292, then
[[theory/wall/wallb/d1/L293_manufacture_funnel/_index|L293]],
[[theory/wall/wallb/d1/L294_coast_pin/_index|L294]],
[[theory/wall/wallb/d1/L295_flat_return_ledger/_index|L295]], this claim,
and onward to L298, L307, L322). L295's wall statement names the
nested quiet cone: a pure-(III) divergent tail must re-issue the
global future-quiet certificate at cofinally many coasts. L294's pin
squeezed ONE coast-to-arrival gap; this claim reads consecutive
certificates against each other. The ledger is exact: every pd time
issues a cone, each pd hop tightens the standing cone by a
non-negative quantum Q = 2g - 3 Delta v, and a segment distributes a
total quantum of exactly 2N over its hops (RC0). The payoff is that
the certificate prices its own segment's head — the opening word of a
segment is cone-forced (first step even, run entries 3L <= 2k) — and
at depth cap M = 2 this sharpens FR3's density cap by three integer
units per segment: 3O <= 2N - 3 (RC1). Fed back into the funded
ledger, the exact integer arithmetic narrows the M = 2 corridor at
its live floor: funded segments need O >= 17 and N >= 27, FR3's
density-2/3 cell is ramp-dead, and the first surviving cell is
(17, 27) (RC2). The corridor narrows; it does not close.

**Conventions.** T is the 2-branch map; step counts are T-steps. pd,
D3, and the certified stopping rule are exactly those of
[[theory/wall/wallb/d1/L241_prepayment_ledger/_index|L241]]; coast = pd with
D3 = 0 = even pd (L293's AS0); segments, fundedness, and the segment
word are those of
[[theory/wall/wallb/d1/L295_flat_return_ledger/_index|L295]]. Interior
offsets of a segment [s, e] are 1..N-1 (offsets 0 and N are the
coasts, even). All verdict arithmetic is integer — the corridor forms
walk as 41^O 2^N vs 124^O, never as logarithms.

**Scope.** q = 3, integral T-orbits, committed domain of the door-1
program. RC0, RC1's ramp at realized M_seg <= 2 segments, and RC2's
certificate arithmetic are unconditional; the EVENTUAL readings of
RC1/RC2 and the forced consequence ride Theorem FN's hypotheses
through CP4-(III) and FR2(a)
([[theory/wall/wallb/d1/L294_coast_pin/_index|L294]],
[[theory/wall/wallb/d1/L295_flat_return_ledger/_index|L295]], in-cluster).
Consumed committed objects — FR0/FR1(b)/FR2(a)/FR3 + segment
machinery (L295), CP1/CP2 (L294), RL1 (L265), OL1 (L241, whose
pd-pair inequality is RC0(b)'s Q >= 0 re-read), M1 certified
stopping (L304, re-derived inside this claim's evidence evaluator) and
the W2(i) recursion (L241) — are cited, not re-proved. L291's road
structure enters only TRANSITIVELY, through L294's reliance on L293;
no object of L291 is consumed directly here.

**The repaired tightness leg (instructive).** A tightness check that
verifies only the FORMULA — that 3 divides 2N - 3 at N == 0 mod 3 —
is an arithmetic identity, true whether or not the ramp is tight: a
tautological check. The committed leg instead CONSTRUCTS the extremal
word 0 1 0 (110)^* per N, verifies it against every constraint
(offset-1 even, maximal runs <= 2, entries 3L <= 2k), and checks its
odd count against the independently DP-computed maximum — failable on
both sides (an illegal word, or a count short of the formula). The
general lesson — ask of each check "can this leg fail if the claim is
false?" — is part of the lane's record; RC0(a) is accordingly LABELED
an apparatus cross-check (it validates the evaluator against D3's
attained-sup identity and cannot refute RC0(a) itself).

**Area frame.** [[theory/wall/_index|The wall chapter's exact accounting at the
quantum grain: consecutive quiet-cone certificates are read against each
other, the re-certification cost telescopes to exactly 2N per segment,
and the corridor narrows at its live floor — graded honestly as a
narrowing, not a close, with cell (17, 27) surviving]].

**Standing.** Proved (see [_proof.md](_proof.md)); every displayed
inequality, certificate, and constant is exercised by this claim
folder's evidence in exact integer arithmetic — the cone ledger and
the exact 2N telescope at every realized segment, the ramp DP
exhaustively with the constructed extremal word and a brute-force
cross-check over all interior words at small N, the in-vivo cone-head
facts and the ramp at every realized M_seg <= 2 segment, the full
kill table, the first cell, the O-floor, the survivor ladder, the
exact near-miss margins, and the exactness of the three-unit constant
(a planted 2N - 4 ramp breaks at every tight cell). The open faces
are doors: the M >= 3 ramps (unpriced, per-M gauge expected) and the
corridor floor cell (17, 27), which survives this claim's arithmetic.
On 2026-10-07 the statement's citation "M1/W2 certified stopping (L304)"
was corrected to name W2's owner: plank M1 is L304's, and the W2(i)
recursion is L241's; no mathematics changed. On 2026-10-07 the
statement's RC0(a) identification of a coast was corrected from "the
offset-0 instance" (offset here is the step offset k, whose k = 0
instance is trivial) to "the v(x_p) = 0 instance", the cone anchored
at height zero, as _proof.md RC0(a) states.

## Roadmap

- [x] Proved: RC0 (every pd time issues a cone; hop quantum Q >= 0
  with the exact 2N telescope per segment), RC1 (the M = 2 ramp
  3O <= 2N - 3, tight, DP-exhausted to N = 60), RC2 (funded M = 2
  segments need O >= 17 and N >= 27; first surviving cell (17, 27),
  FR3's density-2/3 cell ramp-dead); tier 0, author-recorded.
- [x] Evidence green: 13 exact-integer checks, including the failable
  tightness leg (constructed extremal word against the independent DP)
  and the constant-3 exactness probe.
- [ ] [[research/wall/wallb/d1/recert_quantum_l296/doors/m3_ramps/_index|m3_ramps]]
  — the ramps at M >= 3 are unpriced here; the door records the face as it
  stands here (the pricing lives on its own rows — the M = 3 ramp and
  corridor and the M >= 4 saturation terminal, L299/L300/L532).
- [ ]
  [[research/wall/wallb/d1/recert_quantum_l296/doors/corridor_floor_cell/_index|corridor_floor_cell]]
  — (17, 27) survives this claim's exact arithmetic; the door records the face
  as it stands here (the later subcritical-pinch kill lives on its own row) and
  names what a further narrowing must read.
- [ ] Statement-scope rider: "eventually" inherits FR2's exception
  horizon — no uniformity over the orbit head.

**Next:**

1. Attack supercritical realization at the moved floor (19, 30) — the
   subcritical pinch (L307) kills (17, 27) and every subcritical census cell,
   and the surviving set's exact entry prices are the leverage for any
   realize-or-exclude verdict there; the re-entry toll (L322) prices
   consecutive tight re-entries.
2. The M >= 3 lane is priced terminal (L299/L300 at M = 3; L532's corridor is
   M-stationary at every M >= 4, no deeper depth to price); what remains there
   is independent fresh-context verification of the saturation row.

## Research

Approaches and exploratory work concerning L296 are collected in
[[research/wall/wallb/d1/recert_quantum_l296/_index|its research collection]].
