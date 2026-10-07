---
name: theory/wall/wallb/connector/L332_theorem_aw_anchored_depth_law
desc: |
  L332 (THEOREM AW, the anchored depth law): at every K-local
  Phi-anchor of depth d >= 2 (x_p >= 13, K >= p + d - 1) the climb
  is pd-free, C_p sits in the tight-future window (3d - 5, 3d], and
  the repay is within slack 4 of saturation -- depth escalation at
  rate 2/3 forced; the zero-premium face d > r is empty (d = r the
  single boundary word); the twin pd instrument collapses on pole
  orbits. Anchored dichotomy: shallow premium horn vs deep ladder
  horn. Proved; map: T, q = 3.
tags: []
sources: []
id: L332
statement: |
  Setting (the shortcut map T, both signs; the shared tools package
  fixes the definitions): for c in {+1, -1}, T_c(x) = (3x + c)/2 at
  odd x, x/2 at even x. Depth v_c(x) := v_2(x + c) at odd x (c = -1
  has the pole at x = 1, where v_2(0) = +infinity);
  D3_c(x) := max_{k >= 0} (3 v_c(T_c^k x) - 2k) (the sup is attained,
  certificate 3^3 < 2^5); x is pd iff D3_c(x) = 3 v_c(x);
  Phi(x) := x^24 2^{5 D3(x)}, and the v-form
  Phi_v(x) := x^24 2^{15 v_c(x)} agrees with Phi exactly at pd
  points. A K-LOCAL ANCHOR is a pd time p with
  Phi(x_p) <= Phi(x_k) for every pd k in [p, K]; a FREE ANCHOR is
  the K = infinity case. For a pd point p of depth d >= 2 the
  BEYOND-CLIMB DISCOUNTED DEPTH is
  C_p := sup { 3 v(x_k) - 2(k - p) : k >= p + d, x_k odd } (attained;
  even points never bind). Supporting lemmas, both signs: (AW-1)
  odd x with v_c(x) = d >= 2 has T_c(x) odd with v_c(T_c x) = d - 1;
  odd x with v_c(x) = 1 has T_c(x) even -- a depth-d entry funds
  exactly d - 1 forced odd steps and then a cash step landing even.
  (AW-2) At a climb step, Phi_v strictly descends for every odd
  x >= 13 on c = +1 (failing exactly at x in {3, 7, 11}; certificate
  (3x + 1)/x <= 40/13 with 40^8 < 13^8 2^13, cubed), and for every
  x >= 1 off-pole on c = -1 (certificate 3^8 < 2^13, cubed). (AW-3,
  the mid-climb pd criterion) For a pd point p of depth d >= 2 and
  j = 1, ..., d - 1: D3(x_{p+j}) = max(3(d - j), C_p + 2j), so
  x_{p+j} is pd iff C_p <= 3d - 5j.

  THEOREM AW (c = +1; the twin statement is identical with threshold
  x >= 3, its hypothesis set being empty on pole orbits). Let p be a
  K-local anchor of a plus orbit with depth d = v(x_p) >= 2,
  x_p >= 13, and K >= p + d - 1. (Every pd point the proof compares
  is odd, so the theorem holds verbatim under the weaker hypothesis
  quantifying only over ODD pd k in [p, K], and a fortiori for
  full-pd K-local anchors and free anchors.) Then:
  (i) no pd time occurs in (p, p + d - 1] -- the climb is pd-free;
  (ii) 3d - 5 < C_p <= 3d -- the tight-future window, width 5 in
  3v-units;
  (iii) the attainment k* of C_p satisfies: x_{k*} is pd,
  k* >= p + d, and 3 v(x_{k*}) >= 3d - 4 + 2(k* - p); with both
  endpoints pd, 2(k* - p) - 4 <= 3(v(x_{k*}) - d) <= 2(k* - p) -- a
  deep anchor pins its future to within slack 4 (in 3v-units) of
  saturation: depth escalation at rate 2/3 per T-step, forced by
  anchor-minimality alone;
  (iv) the next K-local anchor is >= p + d + 1 (p + d, being even,
  is never pd), so the inter-anchor window carries r >= d odd
  steps: the zero-premium face d > r is EMPTY at real anchors, and
  d = r is the single boundary word (climb plus cash and nothing
  else).

  POLE SHARPENING (twin side): on any twin orbit reaching x = 1,
  every pre-pole point has D3_{-1} = +infinity (the pole term
  3 v_2(0) - 2K), hence NO pre-pole point is pd: the twin pd/anchor
  instrument has no finite pd time at all on the orbits realizing
  its root; twin cycles avoiding 1 (the 5-cycle and the 17-cycle)
  keep finite D3 and realized pd times.

  ANCHORED DICHOTOMY: along any divergent plus orbit read at its
  free anchors (cofinal there: pd times are cofinal on any orbit by
  L265's run ledger -- RL-defer's unconditional D3-attainment-times-
  are-pd clause and RL3a's s* existence -- and on a divergent orbit
  Phi -> infinity along pd times, since bounded pd values would
  recur, forcing eventual periodicity against divergence, and
  Phi >= x^24 at pd points; cofinal suffix-minima of a sequence
  tending to infinity then give the free anchors. All anchors
  eventually have x_p >= 13), every anchor window is exactly one
  of: (SHALLOW, the premium horn) d <= 1, no germ discount on the
  window's entry-read floor -- in L316's vocabulary: the entry-read
  floor is the germ-located premium floor above the blind bar, and
  the GERM DISCOUNT is its depth-funded reduction, the premium
  2^d bar_3(r - d) falling as the entry germ d deepens and
  vanishing at d >= r; a d <= 1 window keeps the full shallow
  premium -- quantifying a positive premium rate on this horn is
  the named open gap; (DEEP, the ladder horn) d >= 2, where the
  theorem forces the tight-future window and the slack-4 saturated
  repay.
  The horns are exhaustive and exclusive at every anchor. No kill on
  divergence is claimed. [map: T, q = 3 committed domain, both signs
  as stated]
status: proved
tier: 0
depends_on:
  - L265
created: 2026-07-23T22:25:58Z
updated: 2026-10-07T22:43:33Z
---

# theory/wall/wallb/connector/L332_theorem_aw_anchored_depth_law

[[theory/wall/wallb/connector/_index|..]]

[[theory/wall/wallb/connector/L332_theorem_aw_anchored_depth_law/_proof|_proof]]: Proof of L332 (THEOREM AW): AW-1 by two lines of 2-adic
arithmetic on x + c, AW-2 by one per-step ratio bound plus a
strict integer certificate per sign, AW-3 by splitting the
defining max of D3 at a mid-climb point into present, within-climb,
and beyond-climb terms; the theorem's four clauses fall out of
AW-1/AW-2/AW-3 plus anchor-minimality alone. Twin transport,
pole sharpening, and the dichotomy close the page.

[[theory/wall/wallb/connector/L332_theorem_aw_anchored_depth_law/evidence/_index|evidence/]]: Machine evidence for L332: certificates, exhaustive AW-1/AW-2
sweeps on both signs (climb-point exception census exactly
{3, 7, 11}), the AW-3 biconditional on battery mid-climb slots,
the four theorem clauses at realized K-local window anchors, the
backward D3 recurrence identity, and the twin pole/cycle legs.
Exact integer arithmetic; ~0.1 s --quick, ~0.3 s full; exit 0 =
green.

***

**Significance.** The anchored depth law is the orientation surrogate of the
anchored-W2 lane: it replaces any appeal to a root orientation by Phi-minimality
at pd times, and extracts from that minimality alone a forced structure — a
pd-free climb, a width-5 tight-future window on the beyond-climb supremum, and a
repay point escalating depth at rate 2/3. Clause (iv) collapses the zero-premium
face of the anchored window calculus: at real anchors the face d > r is empty
and d = r is a single boundary word, so a divergent orbit read at its anchors
cannot escape through zero-premium windows — it must either run the shallow
premium horn or ride the deep ladder. The deep horn's ladder structure is mined
by the deep-horn ladder law
[[theory/wall/wallb/connector/L334_theorem_dl_deep_horn_ladder/_index|L334]] and priced
by the undercut ledger
[[theory/wall/wallb/connector/L336_theorem_uc_undercut_ledger/_index|L336]]; the
[[research/spine_potential/entry_sequence_realizer_l93/doors/family_entry_recurrence/_index|family_entry_recurrence]]
door of the spine-potential area consumes this row's statement as stated.

**Conventions.** The map is the shortcut T (T(x) = (3x + 1)/2 at odd
x, x/2 at even x; the shared tools package fixes charter C, shortcut
T, and Syracuse, and step counts are never compared across maps). The
domain constant q = 3 marks the committed domain of the admission-bar
lane this theorem belongs to; nothing in the proof consumes it beyond
the map definition. Depth is read at the shift c: v(x) = v_2(x + 1)
on the plus lane. The twin-side definitions (D3_{-1}, pd on c = -1,
with v_2(0) = +infinity at the pole) are this claim's own
constructions; the plus-side D3, pd, and Phi are the committed
instrument stack of the wallb lane, defined on the run-ledger row
[[theory/wall/wallb/d1/L265_run_ledger/_index|L265]] and read with the
same definitions on the dip-ledger row
[[theory/wall/wallb/d1/L291_dip_ledger/_index|L291]]. The
two-form bookkeeping is load-bearing and stated once: Phi = Phi_v
exactly at pd points, every anchor-side comparison happens at pd
points and transports between the forms exactly, and the descent
lemma AW-2 is a Phi_v statement.

**Scope.** The theorem quantifies over K-local anchors with the
stated hypotheses (d >= 2, x_p >= 13, K >= p + d - 1); free anchors
are the K = infinity case. On a convergent plus orbit no deep true
anchor exists at all (Phi(1) = 2^15 undercuts x^24 >= 3^24 for every
x >= 3), so realized in-vivo terrain is K-local; on a divergent orbit
free anchors are cofinal and the K = infinity statement is the live
one. The AW-3 max formula never uses pd-ness of the base point — the
pd hypothesis selects which p the theorem speaks about and enters
nowhere in the display's algebra; this is why no odd-pd versus
full-pd ambiguity can bite (the display is convention-free). Sound
evaluation of D3 on twin pole-bound orbits requires the
absorber-based backward recurrence — scan forward to the
absorber, then evaluate D3(x) = max(3v, D3(Tx) - 2) backward, with
infinity propagating from the pole; forward stopping-rule evaluators
are unsound there, because the certificate majorant dies at v_2(0).
The pole sharpening is stated relative to exactly these twin
definitions.

**On the dichotomy's horns.** The shallow horn's premium rate is deliberately
not claimed: naming that gap is part of the claim's content, and the
[[research/wall/wallb/connector/theorem_aw_anchored_depth_law_l332/doors/v2_gap_shallow_premium/_index|v2_gap_shallow_premium]]
door records it. Every interior climb point of a deep anchor is strictly
future-dominated (by the AW-3 max formula with C_p > 3d - 5), i.e. a tail-loud
step in the window-calculus sense; the anchor itself is pd, so the climb-level
shorthand "a climb is tail-loud iff its entry is fd-or-tied" does not apply at
the anchor — the tail-loudness lives strictly inside the climb. The label
"tail-loud" is used here to avoid a collision with the unrelated H1 hypothesis
naming used by the divergence decomposition
([[theory/spine_potential/L315_reaching_one_iff_kills/_index|L315]]).

**Area frame.** [[theory/wall/_index|The wall chapter's orientation
surrogate for the anchored lane: Phi-minimality at pd times replaces
any appeal to a root orientation, the zero-premium escape face
collapses at real anchors, and a divergent orbit read at its anchors
is forced onto exactly two horns — the deep ladder with its 2/3
escalation law, or the shallow premium horn whose rate is the
dichotomy's one honestly unpriced half]].

**Standing.** Proved; the argument is rewritten in full on
[[theory/wall/wallb/connector/L332_theorem_aw_anchored_depth_law/_proof|_proof]].
Author-recorded (tier 0): this card describes an independent adversarial
adjudication charged to refute the claim that returned NOT REFUTED with three
concerns confirmed and dispositioned (cofinality sourcing, met by adding L265 to
`depends_on`; two lane terms defined; the clause (iv) sharpening filed), the
fixes folded into the page afterwards; the reviewer's legs A/B are retained
runnable under
[[theory/wall/wallb/connector/L332_theorem_aw_anchored_depth_law/evidence/verify/_index|evidence/verify/]]
as reviewer legs. No report of that adjudication (subject revision, paths,
scope, verdict, independence section), no grade by a separate grader and no
promotion record is retained, and the statement was repaired after the
described pass, so the description confers no tier. The one consumed premise,
L265, reads tier 0 in the live ledger.
Machine evidence re-derives the climb mechanics exhaustively below 2^16 on both
signs and on grid members to ~2^180, certifies the descent certificates and the
exact plus-side exception list {3, 7, 11}, checks the AW-3 criterion as a
biconditional on thousands of realized mid-climb slots, verifies the theorem's
four clauses at realized K-local window anchors (realized C_p values inside
(3d - 5, 3d] at every one), and exercises the twin side on cycles and pole
orbits with the backward evaluator. Realized anchor batteries live on
convergent-prefix terrain and carry depths d in {2, 3}; the deep-d regime rides
the analytic proof, and engineered deep-anchor terrain is the subject of the
[[research/wall/wallb/connector/theorem_aw_anchored_depth_law_l332/doors/deep_anchor_terrain/_index|deep_anchor_terrain]]
door.

## Roadmap

- [x] Proved: AW-1/AW-2/AW-3 and the theorem's four clauses, the
  twin transport with pole sharpening, and the anchored dichotomy,
  rewritten in full on
  [[theory/wall/wallb/connector/L332_theorem_aw_anchored_depth_law/_proof|_proof]].
- [x] Adversarially adjudicated NOT REFUTED, three concerns
  dispositioned (cofinality sourcing folded in via
  [[theory/wall/wallb/d1/L265_run_ledger/_index|L265]], the consumed
  dependency row; the two lane terms defined; the clause (iv)
  sharpening filed); the reviewer's legs are preserved runnable under
  evidence/verify/; no report or grade is retained.
- [ ] Tier 1 needs a retained record under `evidence/verify/`: a report
  of an independent fresh-context refutation review naming its subject
  revision, paths and verdict, graded by a separate grader, with the
  dependency L265 reading tier at least 1 at filing (it reads tier 0 in
  the live ledger). The adjudication described in Standing left only its
  legs there.
- [x] Machine evidence green (exhaustive AW-1/AW-2 sweeps on both
  signs with the exact exception census {3, 7, 11}, the four
  clauses at realized K-local anchors).
- [ ] The shallow horn's premium rate — the dichotomy's unpriced horn:
  [[research/wall/wallb/connector/theorem_aw_anchored_depth_law_l332/doors/v2_gap_shallow_premium/_index|v2_gap_shallow_premium]].
- [ ] Engineered deep-anchor terrain — realized batteries stop at d = 3, so the
  deep-d regime rides the analytic proof alone:
  [[research/wall/wallb/connector/theorem_aw_anchored_depth_law_l332/doors/deep_anchor_terrain/_index|deep_anchor_terrain]].

**Next:**
1. A quantitative shallow-premium lemma: a positive rate per shallow
   window, uniform enough to integrate along a divergent orbit read
   at its free anchors, surviving the lane's admission discipline.
2. Build engineered deep-anchor populations at depths d in
   [4, 64] with full per-K predicate filtering; the Terras
   parity-word lift is the candidate route, its reported reach of
   d = 4..40 an unretained probe report: any law failure on
   realized terrain refutes the theorem; all-pass yields the
   sharpness map and the undercut lane's test bench.

## Research

Approaches and exploratory work concerning L332 are collected in
[[research/wall/wallb/connector/theorem_aw_anchored_depth_law_l332/_index|its research collection]].
