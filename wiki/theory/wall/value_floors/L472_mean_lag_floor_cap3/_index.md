---
name: theory/wall/value_floors/L472_mean_lag_floor_cap3
desc: |
  L472 (mean-lag floor at cap 3): L312's Theorem ML extended to
  depth cap 3. Divergence with cofinal coasts under an eventual
  depth cap of 3 forces the exact ledger R3_J = (3c-4)L' - 6cJ' -
  4C + (4c-12)E to +infinity, so the inter-chain lag mean exceeds
  tau_3 = 6c/(3c-4) in the limsup; tau_3 < 14 is the cap-3
  floor-cell compare re-read; the exceptional l = 3 cell carries
  its own reader term (folding it into the ramp is unsound by
  exactly c); a deeper cap LOWERS the floor. Proved; map: T.
tags: []
sources: []
id: L472
statement: |
  Setting as on
  [[theory/wall/value_floors/L312_mean_lag_floor/_index|L312]] with the
  depth cap at 3; c = log2(124/41), carried exactly as integer
  pairs a + b c with signs decided by one big-integer compare;
  note 3c - 4 > 0 iff 124^3 = 1906624 > 1102736 = 41^3 2^4.
  THEOREM ML-3 (the mean-lag floor at cap 3). Hypotheses as in
  L312's Theorem ML with the cap at 3: a divergent T-orbit, coast
  times cofinal, eventually all depths <= 3, past the horizon
  where the cap holds and all values are >= 41. Segment classes
  by lag l: CHAIN (l = 1), with 4 Delta log2 x = -4 exactly;
  EXCEPTIONAL (l = 3, the cap-3 ramp's single exceptional cell,
  where O_max(3) = 1), with 4 Delta log2 x <= 4c - 12 -- and
  folding this class into the ramp formula would be UNSOUND by
  exactly c, the true ceiling 4c - 12 sitting strictly above the
  naive ramp value 3c - 12; RAMPED (l = 2 or l >= 4), with
  4 Delta log2 x <= (3c - 4) l - 6c by the factor bound composed
  with the cap-3 ramp 4O <= 3l - 6 (L299) -- the l = 2 case
  vacuous (an odd run is entry-gate-forbidden at l = 2, and O = 0
  would make the midpoint a coast, splitting the segment). Then:
  (a) the reader R3_J := (3c - 4) L'_J - 6c J'_J - 4 C_J +
  (4c - 12) E_J (L'/J' = ramped lag mass and count, C = chains,
  E = exceptional count; units of 4 x bits) satisfies R3_J >=
  4 log2(x_{s_J} / x_{s_0}), and divergence forces R3_J ->
  +infinity -- full limit, not limsup;
  (b) funded cap-3 segments need l >= 14 (the (9, 14) corridor
  floor cell, L300) and recur, so J'_J -> infinity and
  limsup_J L'_J / J'_J >= tau_3 := 6c / (3c - 4) (approximately
  12.13; display only) -- THE MEAN-LAG FLOOR AT CAP 3;
  (c) THRESHOLD IDENTITY: 14 (3c - 4) - 6c = 4 (9c - 14) exactly
  (pair identity (-56, 36)), so tau_3 < 14 iff 9c > 14 iff
  124^9 > 41^9 2^14 -- the cap-3 floor-cell certificate re-read:
  the corridor minimum clears the mean-lag line by exactly the
  per-segment slack 4(9c - 14) reader units;
  (d) TOLLS: each ramped re-issue tolls 6c/4 = 3c/2 bits of
  growth ceiling -- the per-length deficit d(l) = 3l -
  4 floor((3l - 6)/4) = 6 + ((3l - 6) mod 4) is minimized (= 6)
  exactly at l == 2 mod 4, including the floor cell l = 14 -- and
  each exceptional cell tolls (12 - 4c)/4 = 3 - c bits, positive
  iff 124 < 328: cheaper per event than a ramped re-issue, yet
  rationed harder;
  (e) RATIONING at the (9, 14) floor: 3 floor segments fund one
  chain ((-172, 108) positive iff 124^27 > 41^27 2^43) and 2 do
  not ((-116, 72) negative iff 124^18 < 41^18 2^29) -- 1-per-3
  alive, 1-per-2 dead; 4 floor segments fund one exceptional cell
  ((-236, 148) positive iff 124^37 > 41^37 2^59) and 3 do not
  ((-180, 112) negative iff 124^28 < 41^28 2^45) -- 1-per-4
  alive, 1-per-3 dead;
  (f) CROSS-CAP MONOTONICITY: tau_2 > tau_3 iff 3(3c - 4) -
  6(2c - 3) = (6, -3) is positive iff c < 2 iff 124 < 164: a
  deeper cap LOWERS the mean-lag floor -- faster
  re-certification becomes affordable as depth budget grows;
  (g) NOT a kill (loud): the floor is a necessary condition on
  divergence, not a bound on integral orbits. No cap-3 sup-lag
  round is run (no witness-stream analog of L312(i)), and
  M >= 4 constants are not claimed.
status: proved
tier: 0
depends_on: [L299, L300, L312]
created: 2026-07-23T23:55:00Z
updated: 2026-10-07T20:38:15Z
---

# theory/wall/value_floors/L472_mean_lag_floor_cap3

[[theory/wall/value_floors/_index|..]]

[[theory/wall/value_floors/L472_mean_lag_floor_cap3/_proof|_proof]]: Proof of L472 (mean-lag floor at cap 3): the three class
ceilings (chains exact, the exceptional cell with its soundness
gap, the ramped composition), the ledger summed and divergence
pigeonholed, the floor extracted through the (9, 14) floor
cell, the threshold identity 14(3c-4) - 6c = 4(9c-14), tolls
and rationing arithmetic, cross-cap monotonicity, and the
honest not-a-kill close.

[[theory/wall/value_floors/L472_mean_lag_floor_cap3/evidence/_index|evidence/]]: Machine evidence for L472: positivity and the threshold
identity both routes, the 8-word exceptional-cell
re-derivation with the soundness gap,
the cap-3 ramp re-verified exhaustively at word level
(l = 2..20, l = 3 the single exception), the four rationing
compares both routes, the deficit formula and tolls, cross-cap
monotonicity, and the in-vivo battery census pinning the lag-2
exclusion and reporting the realized control pair loud. Quick
~0.5 s, full ~1 s; exit 0 = green.

***

**Significance.** The mean-lag floor is not a cap-2 accident: the
same committed machinery -- factor bound, per-cap ramp, ledger,
pigeonhole -- prices re-certification at depth cap 3, with every
constant again carried by exact integer pairs in the SAME c. Two
facts are new in kind. The exceptional cell shows the pattern is
not blind composition: the cap-3 ramp admits one cell (l = 3)
where the ramp formula is wrong by exactly c, and soundness
demands that class carry its own reader term. And cross-cap
monotonicity gives the first comparison between floors: deepening
the cap from 2 to 3 LOWERS the mean-lag line, by one committed
compare (124 < 164). The threshold identity again lands on the
corridor's own certificate -- tau_3 < 14 IS the (9, 14)
floor-cell compare -- so one big-integer comparison carries both
the cap-3 funding fact and the mean-lag clearance.

**Conventions.** As on
[[theory/wall/value_floors/L312_mean_lag_floor/_index|L312]]; segments
and lags read the coast-anchor stream of
[[theory/wall/value_floors/L310_blindness_boundary/_index|L310]], and
everything is on the 3n+1 side. All verdict arithmetic is exact
-- integer-pair algebra a + b c and big-integer compares;
decimals are display only. "Funded" means the segment ends at
least as high as it starts with odd points >= 41; "ramped" means
inter-chain and not the exceptional cell, where the cap-3 ramp
applies.

**Scope.** Consumed committed inputs, cited not re-derived: the cap-3 ramp
4O <= 3l - 6 with its single exceptional cell l = 3
([[theory/wall/wallb/d1/L299_m3_ramp/_index|L299]]) and the cap-3 corridor funding
floor with its (9, 14) floor cell
([[theory/wall/wallb/d1/L300_m3_corridor/_index|L300]]) -- both stand in the wallb
corpus of this area, consumed here as cited and spot-verified where cheap (the
exceptional cell is an 8-word re-derivation in evidence; the ramp is re-verified
exhaustively at word level for l <= 20). The factor bound is L312's, derived on
its proof page. The floor is proved at cap 3 only; M >= 4 lives on the
[[research/wall/value_floors/mean_lag_floor_cap3_l472/doors/general_caps/_index|general_caps]]
door as coordinated conjecture. No cap-3 sup-lag round exists: the bounded-lag
witness question at cap 3 needs the cap-3 clause inventory beyond the ramp,
which is sibling terrain. Every divergent-side object is hypothesis-level; the
in-vivo battery census is a control datum on finite realized data -- on the
documented transparent battery the realized aggregate R3 pair is POSITIVE (the
battery's 41-fenced windows are chain-poor), and no sign on realized data is
part of any claim; the battery-stable anatomy leg is the lag-2 exclusion
(realized inter-chain lag-2 count is zero, by the midpoint-coast argument).
"Eventually" inherits the finite exception horizons of the hypotheses.

**Area frame.** [[theory/wall/_index|The wall chapter's floors lane
carries this claim as the proof that the mean-lag toll is a
mechanism, not a cap-2 accident: the same committed machinery
prices re-certification at cap 3 — with the exceptional cell
showing the composition is audited, not blind — and the cross-cap
compare says deeper budgets buy cheaper re-certification, graded
loud as not-a-kill]].

**Standing.** Proved (see [_proof.md](_proof.md)); the assembly is
self-contained given the two cited cap-3 inputs, and every
constant is machine-certified. Machine evidence green in quick
and full modes: positivity and the threshold identity are
verified by pair algebra AND direct big-integer compares; the
exceptional cell is re-derived exhaustively over all eight
length-3 words with the soundness gap pinned at (0, 1); the cap-3
ramp is re-verified exhaustively over the derived segment model
for l = 2..20 with l = 3 the single exception; the four rationing
compares run both routes; the deficit formula, tolls, and
cross-cap compare are exact; and the in-vivo census on the
documented battery pins the lag-2 exclusion and reports the
realized control pair loud. On 2026-10-07 depends_on was completed
from [L312] to [L299, L300, L312]: the proof consumes L299's cap-3
ramp with its exceptional cell O_max(3) = 1 and L300's (9, 14)
floor cell, both proved at tier 0.

## Roadmap

- [x] Proved: Theorem ML-3 with its three class ceilings (the
  exceptional l = 3 cell carrying its own reader term), the
  threshold identity, tolls and rationing, and cross-cap
  monotonicity tau_2 > tau_3, on [_proof.md](_proof.md); tier 0,
  author-recorded.
- [x] Machine evidence green in quick and full modes (both-route
  positivity and threshold, the 8-word exceptional-cell
  re-derivation, the ramp exhaustive to l = 20, the four rationing
  compares, the in-vivo census).
- [ ] The general-caps program -- per-cap floors tau_M with the deficit_M/(M+1)
  toll conjecture, and the missing cap-3 sup-lag round:
  [[research/wall/value_floors/mean_lag_floor_cap3_l472/doors/general_caps/_index|general_caps]]
  (dormant; two wake conditions recorded).

**Next:**
1. On a general-cap or cap-4 ramp stratum landing: run the
   mechanical composition, with the exceptional-cell audit as the
   one step needing care.
2. On the cap-3 clause inventory beyond the ramp landing: run the
   cap-3 sup-lag round, completing the cap-3 verdict split.

## Research

Approaches and exploratory work concerning L472 are collected in
[[research/wall/value_floors/mean_lag_floor_cap3_l472/_index|its research collection]].
