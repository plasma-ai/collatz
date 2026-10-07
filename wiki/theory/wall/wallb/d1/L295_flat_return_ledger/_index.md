---
name: theory/wall/wallb/d1/L295_flat_return_ledger
desc: |
  L295 (the flat-return ledger): a coast is a global future-quiet
  certificate (unconditional IFF); the subsidy-free segment ledger
  — funded flat-to-flat growth is raw value growth, 41^O 2^N <=
  124^O; pure-(III) is a bounded-alphabet unbounded-value walk;
  the density corridor with integer boundary certificates — M = 1
  impossible by 124 < 164, M = 2 alive by 15376 > 13448; the
  honest wall statement names the nested quiet cone. Proved; map:
  T, q = 3.
tags: []
sources: []
id: L295
statement: |
  q = 3 throughout; no general-q claim. T is the 2-branch map
  T(x) = (3x+1)/2 for odd x, x/2 for even x (the shared tools
  package fixes the definitions); v(x) = v_2(x+1); D3(x) =
  max_{k>=0} (3 v(T^k(x)) - 2k), finite by certified stopping; pd
  iff D3 = 3v; COAST = pd with D3 = 0 (equivalently even pd); a
  1-run is a maximal block of odd steps; L3 = log2 3. A SEGMENT is
  the window between two CONSECUTIVE coast times (N steps, O odd
  steps). This claim works L294's open face — CP4-(III)
  bounded-storage coasting on a divergent T-orbit under Theorem
  FN's hypotheses. Consumed inputs, cited: OL0(a)/OL2/OL3(iv) and
  the constant identity L3 + log2(124/123) = log2(124/41) (L241),
  RL1 and RL-defer(b) (L265), CP1/CP2/CP4 (L294, in-cluster), the
  horn structure of L242 (the coast-endpoint closure re-derived
  here), M1 (L304).
  LEMMA FR0 (COAST = FUTURE-QUIET CERTIFICATE; unconditional, any
  orbit): D3(x_s) = 0 if and only if 3 v(x_{s+k}) <= 2k for EVERY
  k >= 0. A coast time is a GLOBAL statement about the entire
  future: the depth profile from s never crosses the 2/3-line
  anchored at s. The boundary is realized in vivo (equality
  3v = 2k at some k >= 1 at 20 of the 128 battery coasts): the
  certificate is a cap the orbit touches, not slack.
  THEOREM FR1 (SUBSIDY-FREE SEGMENT LEDGER): (a) at coast times
  R_A1 = log2 x EXACTLY (D3 = 0), so over any segment
  Delta R_A1 = Delta log2 x exactly and the checkpoint depth
  change is Delta v = 0: funding at coast anchors is RAW VALUE
  GROWTH, and L242's depth-growth horn is STRUCTURALLY CLOSED at
  coast endpoints — on segments the dichotomy is
  descend-or-density, no tower channel. (b) a FUNDED segment
  (x_end >= x_start) whose odd points are all >= 41 satisfies the
  integer inequality 41^O 2^N <= 124^O, hence odd density
  O/N >= 1/log2(124/41) = delta*_41. (c) on a divergent integral
  orbit with cofinal coasts, funded segments occur infinitely
  often (log2 x diverges along the coast subsequence; a series
  with divergent partial sums has divergent positive part).
  THEOREM FR2 (PURE-(III) IS A BOUNDED-ALPHABET WALK): on a
  divergent orbit in case (III) with storage cap D0 that avoids
  case (II) — some M has only finitely many pd times of depth > M
  — EVENTUALLY (past explicit finite exception sets): (a) every
  1-run has length <= M; (b) every pd-free gap g <= floor(3M/2);
  (c) every coast-to-first-pd gap k <= floor((3M+2)/2), the
  arrival depth PINNED at floor(2k/3), AND the first 1-run after
  each maximal chain PINNED at length floor(2k/3) — the RUN-ENTRY
  LEMMA: the first pd after a maximal chain is its 1-run's entry,
  because an in-run odd predecessor at distance i < k would carry
  v = floor(2k/3) + (k - i) by RL1 descent while the exit coast's
  cone caps 3v <= 2i, and with 3 floor(2k/3) = 2k - c, c in
  {0, 1, 2}, the two force 5k - c <= 5i, i.e. i >= k — absurd;
  (d) every chain exit depth <= ceil(D0/2). Depths, runs, pd-gaps,
  and coast-exit data are ALL uniformly bounded while
  log2 x -> infinity.
  THEOREM FR3 (THE DENSITY CORRIDOR): segments begin and end at
  coasts (even points), so with M_seg the segment's maximal 1-run
  length, O(M_seg + 1) <= M_seg N. Combined with FR1(b) and
  FR2(a): on a pure-(III) divergent tail, eventually every funded
  segment's odd density lies in the closed corridor
  [1/log2(124/41), M/(M+1)], with INTEGER-CERTIFIED boundaries:
  M = 1 corridor EMPTY — 124 < 164 = 4*41, so isolated-1 words
  never fund and PURE-(III) WITH M = 1 IS IMPOSSIBLE; M = 2
  corridor NONEMPTY — 124^2 = 15376 > 13448 = 8*41^2; M >= 2
  nonempty by monotonicity. The corridor kill lands EXACTLY at
  M = 1 and nowhere else.
  COROLLARY FR-c (unconditional; elementary, recorded for ledger
  completeness, no novelty staked): every divergent tail with
  points >= 41 carries 1-runs of length >= 2 — equivalently
  germ(-1) arrivals of depth >= 2 — cofinally; certificate
  62 < 82 = 2*41.
  THE WALL STATEMENT (honest): every wall this lane has committed
  — windowed density dichotomies, run caps, gap floors, arrival
  pins, storage anatomy, per-anchor event demands — reads WINDOWED
  or PER-ANCHOR data that bounded-alphabet high-density words
  satisfy. The residual object is FR0's global statement: a
  pure-(III) divergent tail must RE-CERTIFY the entire-future cap
  3 v(x_{s+k}) <= 2k (all k >= 0) at cofinally many anchors while
  its value diverges — THE NESTED QUIET CONE. A re-certification
  is not a windowed demand; no committed wall reads it. Named, not
  killed.
  WHAT IS NOT CLAIMED (load-bearing): (1) NO kill on (III) at
  M >= 2 — whether a divergent tail can walk the corridor is open;
  FR3 kills the M = 1 corner only. (2) The corridor constrains
  FUNDED segments only; unfunded (descending) segments are
  unconstrained by FR1(b) — realized: 116 of the battery's 121
  segments descend. (3) FR2's bounds are EVENTUAL, past explicit
  finite exception sets; no head uniformity. (4) The battery is
  convergent-or-engineered finite data — calibration, never
  divergence evidence; natural batteries realize NO funded
  M_seg <= 2 segment (minimum realized funded max-run is 4), so
  in-battery the M = 2 aliveness is certificate-level arithmetic —
  the existence side is settled by engineered witnesses, per the
  realized-witness addendum in the standing prose: the funded
  floor-segment predicate at cell (19, 30) is realized by five
  explicit integers, while natural batteries stay funded-M<=2-
  empty at 10^7 realized segments. (5) FR-c is elementary and
  carries its exact certificate only. (6) q = 3 committed domain
  throughout; display decimals appear nowhere in verdict
  arithmetic. Every quantitative leg is machine-checked in exact
  integer arithmetic by this claim's evidence [map: T, q = 3]
status: proved
tier: 0
depends_on:
  - L241
  - L265
  - L293
  - L294
  - L304
created: 2026-07-24T02:05:00Z
updated: 2026-10-07T21:08:50Z
---

# theory/wall/wallb/d1/L295_flat_return_ledger

[[theory/wall/wallb/d1/_index|..]]

[[theory/wall/wallb/d1/L295_flat_return_ledger/_proof|_proof]]: Proof of L295 (the flat-return ledger): FR0 definitionally from
D3's attained sup; FR1 by the two coast identities, the OL2
ledger with 62/41 odd-factor caps, and the pigeonhole divergence
argument; FR2 by RL1/OL0 attainment, RL-defer, the pin, and the
run-entry cone algebra; FR3 by the run-grouping cap plus the
integer certificates 124 < 164 and 15376 > 13448; FR-c by the
per-pair form 62 < 82.

[[theory/wall/wallb/d1/L295_flat_return_ledger/evidence/_index|evidence/]]: Machine evidence for L295: FR0 both directions at every windowed
battery point (128 coasts, 1,517 converse witnesses, 20 boundary
hits), the ledger identity and funded-density form at all 121
segments (5 funded, 116 violating unfunded), the RL1 replay and
display-constant tables, the run-entry lemma (exhaustive k <
5000 + 71 chain exits), the corridor certificates with the
synthetic M = 1 kill, and FR-c. 14 checks, exact integers; quick
~1 s, full ~1.2 s, exit 0 = green.

***

**Significance.** The ledger round of the F2 face program (the chain
runs L266, L291, L292, then
[[theory/wall/wallb/d1/L293_manufacture_funnel/_index|L293]],
[[theory/wall/wallb/d1/L294_coast_pin/_index|L294]], this claim, L296, and
onward to L298, L307, L322). L294 leaves bounded-storage coasting as
the residual coast face; this claim prices what a walk confined to
that face must pay. The instrument is the coast itself: anchoring
segments at coasts makes the ledger exactly subsidy-free — zero depth
at both endpoints, so funded flat-to-flat growth is raw value growth
with no tower channel (FR1(a) structurally closes L242's depth-growth
horn at coast endpoints). The funded-density inequality then confines
pure-(III) divergence to a closed density corridor whose boundaries
are integer-certified, and the corridor kill lands exactly at M = 1:
a pure-(III) walk on isolated 1s is impossible, while the M = 2 cell
is alive at certificate level. The round's verdict is the honest wall
statement: what any (III)-kill must additionally read is not windowed
data but the RE-CERTIFICATION of FR0's nested quiet cone — a global,
entire-future statement no committed wall reads. Pricing one
re-certification is the next round
([[theory/wall/wallb/d1/L296_recert_quantum/_index|L296]]).

**Conventions.** T is the 2-branch map; step counts are T-steps. pd,
D3, and the certified stopping rule are exactly those of
[[theory/wall/wallb/d1/L241_prepayment_ledger/_index|L241]]; coast = pd with
D3 = 0 = even pd (L293's AS0). Segments run between CONSECUTIVE coast
times on an orbit; their parity word covers the N steps [s, e), and
funded means x_end >= x_start with every odd point >= 41. R_A1 =
log2 x + (5/24) D3 is the door-1 candidate; delta*_41 =
1/log2(124/41). All verdict arithmetic is integer — the density forms
walk as 41^O 2^N vs 124^O, never as logarithms.

**Scope.** q = 3, integral T-orbits, committed domain of the door-1
program. FR0 and FR-c are unconditional any-orbit statements; FR1 is
unconditional segment arithmetic; FR2 and FR3's corridor confinement
ride Theorem FN's hypotheses through CP4-(III) (L294, in-cluster).
Consumed committed objects — OL0(a)/OL2/OL3(iv) with the constant
identity (L241), RL1/RL-defer(b) (L265), CP1/CP2/CP4
([[theory/wall/wallb/d1/L294_coast_pin/_index|L294]]), M1 (L304) — are
cited, not re-proved; the coast-endpoint closure of L242's horn is
re-derived here as FR1(a)'s two identities.

**The run-entry lemma (instructive).** FR2(c)'s pin on the first
post-chain 1-run needs more than the pin on its entry: CP1 + RL1 +
CP2(c) pin the run by its ENTRY depth and so cover only the case
where the first pd IS the entry. The closing step is a two-line cone
computation — an odd point of the same run strictly earlier than the
first pd would carry v = floor(2k/3) + (k - i) by RL1's in-run
descent, while the exit coast's cone caps 3v <= 2i; writing
3 floor(2k/3) = 2k - c with c in {0, 1, 2} the two combine to
5k - c <= 5i, forcing i >= k. The lemma is checked exhaustively
(k < 5000) and in vivo at every realized chain exit; the general
lesson — ask of each cited lemma which case of the clause it actually
covers — is part of the round's record.

**Realized witnesses (addendum, post-verification).** Recorded
after this claim's original verification freeze, which
covered the frozen statement only. The in-battery posture "no funded
M_seg <= 2 segment exists" is SUPERSEDED on the existence side: five
integers realize the full pure-(III) funded floor-segment predicate
in vivo at cell (O, N) = (19, 30) — x_0 = 6,442,450,916 ->
x_30 = 6,973,568,792 (gain +531,117,876), and x_0 = 10,737,418,212 /
27,917,287,396 / 32,212,254,692 / 45,097,156,580 — both endpoints
certified coasts, interior coast-free, single parity word
0010110110110110110110110110110 (31-point convention: 19 odd points,
30 steps), funded strictly with all odd points >= 41. The countersign
is this claim folder's second evidence route, an independent replay
using T and D3 only (no word machinery). The CONSISTENT PAIR: natural
batteries stay funded-M<=2-EMPTY at 10^7 realized segments — the
regime is engineered-only at accessible scales, and the fence datum
stays a fence datum (the natural-battery emptiness leg is the
original survey's, not re-run here). The corridor's first realized
inhabitants sit exactly at the supercritical floor cell (19, 30)
named by the chain's later corridor work.

**Area frame.** [[theory/wall/_index|The wall chapter's pricing of a residual
face: bounded-storage coasting pays raw value growth with no tower
channel, its divergence is confined to an integer-certified density
corridor whose M = 1 cell is killed — and the wall statement names what
any further kill must read, the nested quiet cone no committed wall
reads]].

**Standing.** Proved (see [_proof.md](_proof.md)); author-recorded
(tier 0). The original verification named under Realized witnesses
left no retained report, grade or promotion record (`evidence/verify/`
holds only the second evidence route), so it confers no tier. Every
displayed inequality, certificate, and constant is exercised by this claim
folder's evidence in exact integer arithmetic — the certificate cone
and its converse at every windowed battery point (both directions of
FR0, with the boundary-tightness census), the ledger identity and
funded-density form at every realized segment with the unfunded
negative control, the RL1 replay and display-constant case tables,
the run-entry lemma exhaustively and in vivo, the corridor
certificates and the synthetic M = 1 kill, and FR-c's certificate.
The five realized witnesses are replayed by the independent second
route. The open faces are doors: the nested quiet cone (the wall
statement's residual) and the M >= 2 corridor (the funded-segment
face the next round narrows). On 2026-10-07 `depends_on` was completed
from [L293, L294] to [L241, L265, L293, L294, L304]: the statement
names OL0(a)/OL2/OL3(iv) (L241), RL1 and RL-defer(b) (L265) and M1
(L304) as consumed inputs, the proof consumes OL2 in FR1(b), OL0(a)
and RL1 in FR2(a), RL-defer(b) in FR2(b), and M1's totality of D3 in
FR0's attained sup, and all three rows stand proved at tier 0, as
this card does.

## Roadmap

- [x] Proved: FR0 (coast = global future-quiet certificate), the
  subsidy-free segment ledger FR1, the pure-(III) bounded-alphabet
  bounds FR2 with the run-entry lemma, the density corridor FR3 with
  the integer-certified M = 1 kill, and FR-c; tier 0, author-recorded.
- [x] Evidence green: 14 exact-integer checks — both directions of FR0,
  the ledger at all 121 segments, the run-entry lemma exhaustive and in
  vivo, the corridor certificates.
- [x] The funded floor-segment predicate realized by five engineered
  witnesses at cell (19, 30), replayed by the independent second
  evidence route; natural batteries stay funded-M<=2-empty.
- [ ]
  [[research/wall/wallb/d1/flat_return_ledger_l295/doors/nested_quiet_cone/_index|nested_quiet_cone]]
  — the wall statement's residual: what one re-certification of the
  entire-future cap costs, and whether the cumulative cost is payable.
- [ ]
  [[research/wall/wallb/d1/flat_return_ledger_l295/doors/m2_corridor/_index|m2_corridor]]
  — whether a divergent tail can walk the funded M >= 2 corridor.

**Next:**

1. Push the nested quiet cone past its first priced edge (the
   per-segment quantum of L296): price cumulative re-certification
   along a divergent tail.
2. Work the M = 2 corridor at its live floor — the quantum pricing
   narrows the corridor without closing it, and the walk question is
   the door's open face.

## Research

Approaches and exploratory work concerning L295 are collected in
[[research/wall/wallb/d1/flat_return_ledger_l295/_index|its research collection]].
