---
name: theory/wall/wallb/d1/L265_run_ledger
desc: |
  L265 (the run ledger, F1 round-1): maximal 1-runs of the parity
  word ARE the germ(-1) climbs (RL1); (alpha, D)-upper-capped words
  cap every 1-run at D/(1 - alpha) (RL2); deferring the pd
  reckoning by g steps manufactures an arrival of depth >= (2/3) g
  (RL-defer); THEOREM RL3a: no divergent T-orbit's tail word from
  its min-Phi anchor is (alpha, D)-upper-capped at any rational
  alpha < 39168/62539 — and the residual collar to 1/log2(3)
  vanishes on late tails. Proved; map: T, q = 3 only.
tags: []
sources: []
id: L265
statement: |
  q = 3 throughout; no general-q claim. T is the 2-branch map
  T(x) = (3x+1)/2 for odd x, x/2 for even x (the shared tools
  package fixes the definitions); germ(-1) depth v(x) := v_2(x+1);
  L3 := log2 3; D3(x) := max_{k>=0} (3 v(T^k x) - 2k) (attained;
  certified stopping rule from 3^3 < 2^5); x is pd iff
  D3(x) = 3 v(x); Phi(x) := x^24 2^{5 D3(x)}; the parity word of an
  orbit has letter 1 at odd points. Every committed sign decision
  is an integer power comparison; all decimals are display-only.
  DEFINITION (one-sided cap): for rational alpha in (0, 1) and
  D >= 1, a word is (alpha, D)-UPPER-CAPPED iff every factor of
  length ell has ones-count <= alpha ell + D. One-sided by design:
  under-dense factors are unconstrained, and this is load-bearing —
  no lower discrepancy bound is hypothesized anywhere.
  LEMMA RL1 (depth <-> run identity): at any odd x_s with
  v(x_s) = d >= 1, steps s..s+d-1 are odd with v(x_{s+j}) = d - j
  and x_{s+j} + 1 = 3^j (x_s + 1) / 2^j (0 <= j <= d), and x_{s+d}
  is even. Hence maximal 1-runs are exactly the climbs: a maximal
  1-run of length r is entered at depth exactly r, and the word's
  1-run profile IS the arrival-depth profile.
  LEMMA RL2 (run cap): an (alpha, D)-upper-capped word has every
  1-run of length r <= D/(1 - alpha) (the factor 1^r gives
  r <= alpha r + D). Calibration: the mechanical words at the CF
  slopes flanking 1/L3 — 5/8, 41/65, 306/485 (subcritical, the last
  by 3^306 < 2^485) and 665/1054 (supercritical by ~4e-8:
  3^665 > 2^1054) — are all (alpha, 1)-upper-capped with max run
  exactly 2.
  LEMMA RL-defer (deferral payment; unconditional, any orbit): the
  D3(x_s)-attainment time a >= s is pd with
  3 v(x_a) = D3(x_s) + 2(a - s) >= 2(a - s); equivalently the first
  pd time after a pd-free stretch of length g carries depth
  >= (2/3) g, so by RL1 a 1-run of length >= (2/3) g starts there:
  deferring the pd reckoning is paid in manufactured arrivals at
  exchange rate 2/3.
  CERTIFIED CONSTANTS: L3 > 84/53 (2^84 < 3^53, N1); L3 < 485/306
  (3^306 < 2^485, N2); c41 := log2(124/123) < 3/256
  (124^256 < 2^3 123^256, N3; note 124/123 = 1 + 1/(3*41));
  K_up := 485/306 + 3/256 = 62539/39168 > L3 + c41; the DEMAND WALL
  1/K_up = 39168/62539; certified collar
  306/485 - 39168/62539 = 140454/30331415.
  THEOREM RL3a (anchored discrepancy kill, tail form): let (x_k) be
  a divergent T-orbit (unbounded = divergent), s0 past its last
  point < 41, s* the min-Phi pd time >= s0 (exists
  unconditionally). Then for every rational alpha < 39168/62539 and
  every D >= 1, the parity word on [s*, infinity) is NOT
  (alpha, D)-upper-capped; the demand crossing is
  N*(alpha, D) = (15 CAP + 24 D K_up)/(24 (1 - alpha K_up)) with
  CAP = D/(1 - alpha). Headlines (exact rationals; decimals
  display-only): N*(62/100, 1) = 120612050/374129 ~ 322 and
  N*(53/100, 1) = 538733300/28304951 ~ 19; the no-deferral position
  bound N** = N* + (5/2) CAP + 2 evaluates to
  123821683/374129 ~ 331 and 745901452/28304951 ~ 26.
  LOCALIZED FORM: with k* the first pd time past s* + N*(alpha, D),
  the violating structure lands by k* + CAP + 1 — an over-dense
  factor of [s*, k*) or a 1-run longer than CAP at k*; if k* is
  reached through a pd-free stretch of length g that run has length
  >= (2/3) g. UNIFORM-WINDOW IMPOSSIBILITY: the all-zeros window
  0^100 realized by x_0 = 2^100 y, y = 3 2^300 - 1 is
  (alpha, D)-capped for every (alpha, D), pd-free throughout, with
  its payment (the depth-300 arrival at k* = 100) strictly beyond
  the horizon: no bound in (alpha, D) alone localizes the violation
  inside a fixed window — fd-deferral is the one escape and
  RL-defer prices it (the witness and the pricing are one finding).
  VANISHING-COLLAR REFINEMENT: the only 41-dependent constant is
  c41; at points >= X0 the chain runs with
  c(X0) = log2(1 + 1/(3 X0)) and wall 1/(L3 + c(X0)) -> 1/L3.
  Certified instance: c(2^20) < 1/8192 (by
  (3 2^20 + 1)^8192 < 2 (3 2^20)^8192), giving
  collar(2^20) < (1/8192)(53/84)^2 < 1/12000. A divergent orbit
  eventually exceeds every X0, so the kill runs at EVERY fixed
  rational alpha < 306/485 on a late-enough tail: the true
  surviving face is the critical line itself.
  CONSEQUENCE: the bounded-discrepancy subcritical corner of the F1
  face is closed UNCONDITIONALLY IN VALUE (all Sturmian/mechanical/
  periodic-with-defect-budget words at slopes below the wall, at
  all scales — in contrast to the per-scale kill of the exact
  critical word, which carries window-value caps; L261). Survivors:
  (i) critical-line words (density -> 1/L3 from below); (ii)
  run-unbounded words — and RL1 makes (ii) quantitative: past every
  anchor the word must manufacture 1-runs (= germ(-1) arrivals)
  beyond every fixed cap, with postponement priced at rate 2/3.
  WHAT IS NOT CLAIMED: (1) no frequency/density floor — violation
  events are cofinal only (anchors exist past every index; a
  per-step manufacture-frequency floor is not claimed); (2) a late
  interior capped stretch not containing its tail's anchor is not
  killed by this row — it is value-funded terrain (the CL2 exchange
  regime); (3) the critical line and unbounded-discrepancy words
  are untouched here; (4) tail statement only, eta~ priced at odd
  points >= 41 (the tail past s0 grants it) — the >= 41 hypothesis
  is load-bearing: the pricing certificate holds at 41
  (124^256 < 2^3 123^256) and its analog fails at 39
  (118^256 > 2^3 117^256). Every quantitative leg above is
  machine-checked in exact integer arithmetic by this claim's
  evidence [map: T, q = 3]
status: proved
tier: 0
depends_on: [L29, L241, L304]
created: 2026-07-24T01:10:00Z
updated: 2026-10-07T21:09:54Z
---

# theory/wall/wallb/d1/L265_run_ledger

[[theory/wall/wallb/d1/_index|..]]

[[theory/wall/wallb/d1/L265_run_ledger/_proof|_proof]]: Proof of L265 (the run ledger): RL1 by the odd-step value form
T(x) + 1 = 3(x+1)/2; RL2 by pricing the factor 1^r against the
cap; RL-defer by attainment algebra on the D3 recursion; RL3a by
running the anchored depth demand against the run cap below the
certified wall; the localized form, the 0^100 uniform-window
witness, and the vanishing-collar refinement.

[[theory/wall/wallb/d1/L265_run_ledger/evidence/_index|evidence/]]: Machine evidence for L265: the RL1 climb/value/census battery
(engineered members to ~2^180), the RL2 mechanical-word cap scan
with side certificates, the RL-defer attainment and stretch scans
with the 0^100 witness, every certified constant (N1/N2/N3, K_up,
wall, collar, the 39-vs-41 boundary, the 2^20 collar), the exact
N*/N** headline rationals, and the in-vivo product/anchor/chain
legs. Quick and full both < 1 s, exit 0 = green.

***

**Significance.** The F1 face of the door-1 program is the class of
subcritical near-periodic parity words — the words a divergent orbit
could ride while staying invisible to density floors. This claim is
the run ledger that closes that face's bounded-discrepancy corner.
The mechanism is an exact dictionary: RL1 identifies the parity
word's maximal 1-runs with the orbit's germ(-1) climbs, so a
combinatorial cap on runs (RL2, forced by any upper discrepancy cap)
is a cap on arrival depths; the anchored depth demand at a min-Phi
pd anchor grows linearly in the horizon whenever the word's
ones-density sits below the certified wall 39168/62539; a capped word
cannot pay it, and RL-defer closes the one escape route — deferring
the reckoning manufactures, at exchange rate 2/3, exactly the deep
arrival the cap forbids. The kill is unconditional in value (no
window-value caps, unlike the per-scale critical-word kill of L261),
and the vanishing-collar refinement pushes the wall to the critical
line itself on late tails: after this claim, divergence can live only
on the critical line or on run-unbounded words, and the second
survivor is priced — manufacture beyond every cap, postponement at
rate 2/3. The F2 program (the every-horizon demand
[[theory/wall/wallb/d1/L266_every_horizon_demand/_index|L266]] and its
successors) is the systematic pursuit of that priced survivor.

**Conventions.** T is the 2-branch map, q = 3 committed domain (the
shared tools package fixes the definitions); step counts are T-steps
and never comparable across maps. Divergence means unbounded; the
equivalence unbounded = divergent is consumed in T-orbit form (proved
for the charter map C as L29(i); the transfer is trivial and
kernel-closed via the map-generic transport atom). The anchor
machinery — D3's attained max with its certified stopping rule (M1),
the pd predicate, the unconditional existence of a min-Phi pd time on
every tail (M3), and the anchored inequality AF(i) — is the terrain
of L304, consumed here as stated; the pd-recurrence and product
identities are [[theory/wall/wallb/d1/L241_prepayment_ledger/_index|L241]]'s
OL0/W2(i) and OL2. Phi-comparisons are exact integer comparisons of
x^24 2^{5 D3(x)}; the D3 evaluator stops under the certified majorant
and fails loud at its cap.

**Scope.** q = 3, integral T-orbits, tail statements from the tail's
own anchor. The one-sided cap definition is load-bearing (no lower
bound hypothesized). The >= 41 floor enters only through the eta~
pricing constant c41 and is machine-confirmed load-bearing (the
analogous certificate fails at 39); the vanishing-collar refinement
re-prices at any floor X0 with the same one-line argument. The
calibration slope 665/1054 is supercritical (an upper CF convergent
of 1/L3, 3^665 > 2^1054): RL2's run cap holds at every slope
regardless of side, and the battery carries side certificates so the
labels are themselves checked. Consumed as committed, cited bare:
L194 (the candidate's admission record), L29(i), L304 (AF(i)/M3/M1),
L261 (the CF rung certificates, replayed not assumed), and the
arrival-atlas and chain-ledger data rows of the d1l5 lane (constants
replayed not assumed — the CL2 coupling below).

**Area frame.** [[theory/wall/_index|The wall chapter's grading of survivors
run on the F1 face: after this row's unconditional-in-value kill of the
bounded-discrepancy corner, divergence can live only on the critical
line or on run-unbounded words — and the second survivor is not merely
left standing but priced, manufacture past every cap at deferral rate
2/3]].

**Standing.** Proved (see [_proof.md](_proof.md)); every certificate,
headline rational, witness, and chain step in the statement is
exercised by this claim folder's evidence in exact integer
arithmetic. The frozen statement's machine leg is restated here by
content and re-homed into this folder — the original record
additionally cross-checked its window primitives against an external
canonical checker verdict-for-verdict (88/88); the rebuilt leg is
self-contained and re-establishes the same window verdicts from its
own primitives. Two display repairs are folded into the statement
above and disclosed here: a headline decimal corrected to ~19, and the
665/1054 slope relabeled supercritical with side certificates added
to the battery (instructive: 665/1054 is an upper convergent of
1/L3 — supercritical by about 4e-8 — and the run-cap calibration is
side-independent, so the battery deliberately brackets the wall). A
verification of this claim is described as re-deriving AF(i) from
the value ledger, so that its verdict did not rest on the anchor
machinery's row (L304, the standing home of the machinery); no
record of that verification is retained, and it confers no tier.
The CL2 coupling is a two-ledger read: capped
subcritical stretches are value-funded per the chain-ledger exchange
rate (the headline alpha*(1/10) in (7/9, 4/5) reproduces from the
rung certificates alone, replayed in evidence) and depth-starved per
RL3a from the anchor; the two ledgers meet on the manufacture events
RL1 names. On 2026-10-07 the `depends_on` field, which was empty, was
completed with L304 (M1, the M3 anchor and AF(i)), L241 (OL0, W2(i)
and OL2) and L29(i), which the proof consumes as the conventions above
record. The open faces are doors: the critical line and the
run-unbounded (F2) residue.

## Roadmap

- [x] Proved as stated: RL1/RL2/RL-defer, the anchored kill RL3a
  with its certified wall 39168/62539, the localized form, the
  0^100 uniform-window witness, and the vanishing-collar
  refinement, every certificate and headline rational
  machine-checked in exact integer arithmetic (quick and full
  both < 1 s, exit 0).
- [x] The bounded-discrepancy subcritical corner of F1 is closed
  unconditionally in value; both display repairs (the ~19 headline,
  the 665/1054 supercritical relabel with side certificates)
  disclosed in Standing.
- [x] Tier 0, author-recorded; a described verification that
  re-derived AF(i) from the value ledger has no retained record.
- [ ] The critical line —
  [[research/wall/wallb/d1/run_ledger_l265/doors/critical_line/_index|critical_line]]:
  the one slope the run ledger cannot price.
- [ ] The run-unbounded residue —
  [[research/wall/wallb/d1/run_ledger_l265/doors/run_unbounded_words/_index|run_unbounded_words]]:
  priced (manufacture past every cap, deferral at rate 2/3) but no frequency
  floor claimed.

**Next:**
1. Chase the frequency floor on the run-unbounded face through the
   F2 program: L266's every-horizon demand, then the dip ledger
   (L291), three-roads (L292), and the manufacture funnel (L293) —
   the door closes when some road gives a floor or an
   unrealizability theorem at unbounded scale.
2. On the critical line, control the second-order term — how the
   density approaches 1/L3 — since the first-order demand chain has
   exactly zero slope there; the line merges into the AF(ii) pinch
   terrain (L304).

## Research

Approaches and exploratory work concerning L265 are collected in
[[research/wall/wallb/d1/run_ledger_l265/_index|its research collection]].
