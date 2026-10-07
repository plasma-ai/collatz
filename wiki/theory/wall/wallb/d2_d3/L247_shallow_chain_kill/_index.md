---
name: theory/wall/wallb/d2_d3/L247_shallow_chain_kill
desc: |
  GATE B RESOLVED — the whole displayed row survived fresh-context
  attack and the obsolete stale marker is removed at tier 0. L247 gives
  a conditional kill of the horizon class s1 at c = 1: alpha != 0 dies by
  L558's qualified slope rows (JUMP_X1 on t == 3 mod 4), while alpha = 0
  dies if the F-a chain-supply hypothesis holds. The seven finite
  exhibits are unconditional at their L559 validity-point thresholds,
  all below 2^85; F-a itself remains open. Map: T, q = 3.
tags: []
sources: []
id: L247
statement: |
  q = 3 throughout; T is the 2-branch map T(x) = (3x+1)/2 for odd
  x, x/2 for even x (the shared tools package fixes the map
  definitions). Setting as on L559: MARF R over (m, U_PRIMARY),
  horizon schedule k(x) = floor(log2 x) = bitlen(x) - 1,
  hop(x) = T^{k(x)}(x), certificate (R, delta > 0, n0) with
  R(hop(x)) - R(x) <= -delta for every x >= n0.
  KILL STATEMENT, quantifiers spelled out. For every alpha = 0
  horizon-MARF candidate — betas of ANY sign on U_PRIMARY, any
  table gamma on Z/2^m, any n0, any delta > 0 — and every hop
  chain above n0 of length r with both ends == 2 mod 4:
  r*delta <= osc(gamma) (the L559 shallow form). The candidate is
  therefore refuted by ANY such chain with r > osc(gamma)/delta.
  alpha != 0 is dead by L558's qualified slope rows: JUMP_X1 is
  restricted to the fixed class t == 3 mod 4 and JUMP_X supplies
  the opposite slope, so alpha = 0 is forced.
  SUPPLY HYPOTHESIS H_Fa. For every integer n0 >= 2 and r >= 1
  there is a length-r hop chain whose r validity points are at least
  n0 and whose two endpoints are 2 mod 4. CONDITIONAL CONSEQUENCE:
  if H_Fa holds, then the s1 c = 1 class — the door's only
  bar-passing schedule (registered rational c in (0,1) dies by
  Farkas closure, L196; c > 1 is parked by L200: at c = 2
  verification through guaranteed-population residue classes is
  vacuous, no kill claimed) — has no valid member. H_Fa is not
  proved here;
  the backward search below proves its step algebra and the
  same-itinerary landing lemma, while F-a records the remaining
  itinerary-divergence/z-ladder obligation.
  THE BACKWARD SEARCH SUPPORTING H_Fa. Backward
  T-steps from v: DOUBLING v -> 2v (T(2v) = v, always legal) and
  ODD BACKSTEP v -> u = (2v - 1)/3 (T(u) = v; legal iff
  v == 2 mod 3; u automatically odd; u is a unit mod 3 whenever
  v == 2 or 8 mod 9, and 2 cycles the units mod 9 with order 6,
  so a legal unit-child backstep is reachable from any unit v in
  <= 3 doublings). Stage invariant d := bitlen(v) - steps - 1:
  doubling preserves d; an odd backstep lowers d by exactly 1 or
  2. A stage LANDS at d = 0: then bitlen(x) = steps + 1, i.e.
  k(x) = steps and hop(x) = head EXACTLY. Exact facts carried
  live in every run: the deep/shallow dichotomy of the next odd
  backstep is doubling-invariant (the step is deep iff
  v <= 3*2^(bitlen(v) - 2), and shallow iff
  v >= 3*2^(bitlen(v) - 2) + 1); NO 3 CONSECUTIVE DEEP STEPS at
  b >= 5, even with interleaved steering doublings (the exact
  normalized deep map is mu -> (4/3)mu - 4/(3*2^(a+b)), and three
  deep steps force mu < 1 once b >= 5); at b <= 4 deep triples DO
  exist, every one of them passing through the state v = 1 — the
  1 -> 2 -> 1 loop realizes deep runs of every length — and all of
  them sit below the n0 = 2^60 floor the constructor never leaves;
  the X4 TRICK hop(4^l x) = hop(x) EXACTLY (2l prepended
  halvings, k grows by 2l) — a jammed stage (forced deep step at
  d = 1) is retried from the 4^l-bumped head; missed landing
  levels are isolated and never three-in-a-row two apart, so
  l in {0, 1, 2} lands whenever the bumped paths share their
  deep/shallow itinerary. This lemma does not show that the bumped
  paths share an itinerary. The chain end z is NEVER bumped (its
  2-mod-4 read is part of the kill statement); a z-ladder
  preserving z == 2 mod 4 and z unit mod 3 searches fresh
  itineraries on a jam; termination of that search is H_Fa's open
  obligation.
  COMMITTED EXHIBITS (every chain forward-verified hop by hop;
  both ends == 2 mod 4 with read vector (1, 0, 0, 0, 0); every
  element >= n0 = 2^60): backward chains r in {1, 2, 3, 5, 8, 12,
  16} with start bitlens 85, 131, 199, 445, 1372, 6193, 28836;
  forward cross-validation from deterministic 2-mod-4 starts of
  200/2001/20011 bits (longest both-ends-shallow segments,
  reproduced by L559's full evidence). Landing
  empirics across all committed stages: l-bumps <= 1, global max
  consecutive deep steps = 2 (the 27 < 32 lemma is sharp and
  live), z-ladder attempts <= 12. For the committed m = 4 table
  the r = 16 chain's response sum is +9/2 > 0: for that gamma NO
  delta > 0 exists at all; r*delta <= osc(gamma) quantifies every
  other gamma.
status: proved
tier: 0
depends_on: [L196, L200, L558, L559]
created: 2026-07-24T02:40:00Z
updated: 2026-10-07T22:44:06Z
---

# theory/wall/wallb/d2_d3/L247_shallow_chain_kill

[[theory/wall/wallb/d2_d3/_index|..]]

[[theory/wall/wallb/d2_d3/L247_shallow_chain_kill/_proof|_proof]]: Proof of the shallow-chain kill: alpha != 0 dies by L558's
qualified slope rows; alpha = 0 dies by L559's shallow ledger against
the backward construction, whose correctness (legality, stage
invariant, dichotomy, no-3-deep, X4 trick) is proved here.

[[theory/wall/wallb/d2_d3/L247_shallow_chain_kill/evidence/_index|evidence/]]: Fresh machine leg for the shallow-chain kill: backward-step
arithmetic (legality, unit classes, ord_9(2) = 6), dichotomy
invariance, the 27 < 32 no-3-deep recursion, the X4 trick, and
the kill exhibits rebuilt fresh (start bitlens match the
committed envelope; r = 12/16 starts reproduce the committed
sha256 digests; live no-3-deep assertion; osc/r ceilings).
Quick ~0.1 s (r <= 5); full ~0.8 s (r <= 16 + digests + the
m = 4 +9/2 datum). Exit 0 = green.

***

**Significance.** A conditional terminal kill of the growing-window door's
horizon program. The horizon schedule is the unique registered s1 rate that
passes the admission bar (rational c in (0,1) dies by Farkas closure,
L196; c > 1 is parked by L200, which shows only that at c = 2 the bar's
verification through guaranteed-population residue classes is vacuous and
claims no kill at c > 1), and [[theory/wall/wallb/d2_d3/L558_horizon_non_closure_repair/_index|L558]]
establishes that the registered fixed-template mechanism cannot close its cone
through class families. This claim closes the class anyway, by a NEW
mechanism: alpha = 0 is forced on L558's qualified rows, and the chain ledger
([[theory/wall/wallb/d2_d3/L559_chain_ledger_repair/_index|L559]]) bounds every
both-ends-shallow chain's drop by osc(gamma). If H_Fa supplies such
chains at every threshold and length, no candidate survives. The seven
committed exhibits do not by themselves establish that supply.

**Post-mortem (what was tried, why it died, which wall).** WHAT WAS
TRIED: the horizon schedule k(x) = floor(log2 x), its full MARF
class over U_PRIMARY — all beta signs, all finite gamma. WHY IT IS
CONDITIONALLY DEAD: the growth mechanism pays the +K(L3 - 1) climb gain ONLY by
zeroing alpha on L558's fixed JUMP_X1 class — and alpha = 0 removes the sole Archimedean
atom, leaving a pure 2-adic/congruence functional that cannot
decrease along composed windows: both-ends-shallow hop chains
telescope it to r\*delta <= osc(gamma); H_Fa would supply such chains at
every length. The escape from the fixed-template kill and the
exposure to the chain kill are THE SAME EVENT. WHICH WALL: not the
fixed-template LP (that scoped cone stays open — L558) but the CHAIN
LEDGER, new: certificate composition across growing windows. Growth
buys absorption of single-window recession families at the price of
chain-composability; the depth-budget law (L199) locates the chains
strictly beyond every start's pinnable range, which is why no
residue-class family argument sees them. WHAT ANY REPLACEMENT MUST
READ: an atom unbounded on the shallow boundary classes — data not
determined by any fixed residue class and not Archimedean-in-log2:
beyond-budget orbit data. That is value-reading — the wall program's
hunted object. The growing-window door does not route around the
wall; it opens INTO it.

**Conventions.** Map convention T (shortcut), q = 3 fixed; exact
arithmetic everywhere; the shared `tools` package fixes the map
definitions. The committed chain data is convention-sensitive: an
independent verification confirmed the exhibits under T and showed
they provably fail under the charter map C — replays must use T.

**Fences.**

- **F-a (margin events).** H_Fa ("chains exist at every (n0, r)") rests on
  the landing analysis (isolated misses + no-3-consecutive-deep +
  X4 shifts), which covers l in {0, 1, 2} EXCEPT when the l-bumped
  paths' deep/shallow itineraries diverge — possible only within
  O(2^-bitlen) of a dichotomy boundary ("margin events"; none
  observed on the constructor's own runs, though in-window l = 2
  events exist at every scale on the raw unit-head state space;
  every committed instance is UNCONDITIONAL at its L559
  validity-point threshold, verified forward end to end). The
  normalized mantissa recursion proves the no-3-deep lemma even with
  interleaved steering doublings. What
  remains is not that lemma but the unproved assertion that one of
  the bumped itineraries, or some rung of the z-ladder, lands. The
  all-(n0, r) supply is therefore a hypothesis, not a theorem.
  See the door `margin_events`.
- **F-b (finite U).** The kill is stated at U = U_PRIMARY. An
  unclaimed remark records the expected finite-U extension; see the
  door `finite_u_extension`.
- **F-c (q = 3).** Page convention. Heuristic aside, no claim: at
  q in {5, 9} the balanced-word per-step log2 change -1 + L_q/2 is
  positive (L_q > 2), so high chains should only be easier.
- **F-d (no re-arming).** Nothing here re-arms the fixed-template
  kill at c = 1: L558's scoped non-closure statement stands. The two kills
  are different mechanisms with different scopes; the door needed to
  escape BOTH, and escaped only the first.

**Scope.** The unconditional ingredients consume L558 (alpha = 0
forcing on a fixed JUMP_X1 class) and L559 (the shallow ledger). The
class-empty conclusion additionally assumes H_Fa. The "only bar-passing
schedule" clause consumes
[[theory/wall/wallb/d2_d3/L196_four_family_farkas/_index|L196]] (rational c in
(0,1) Farkas) and [[theory/wall/wallb/d2_d3/L200_beyond_horizon/_index|L200]]
(the c = 2 park: verification through guaranteed-population residue classes
is vacuous there; sporadic classes are not excluded and no kill at c > 1 is
claimed); those proved/tier-0 inputs are provisional and cap this consumer at
tier 0 until independently verified, but do not by themselves create a stale
edge.

**Area frame.** [[theory/wall/_index|The wall chapter's post-mortem contract
discharged in full: what was tried, why it died, and which wall — the
escape from the fixed-template kill and the exposure to the chain kill
proved to be the same event — with what any replacement must read stated
exactly: beyond-budget orbit data, the program's hunted value-reading
object]].

**Standing.** **GATE B RESOLVED; PROVED AT TIER 0.** The commissioning
grader graded the contract-complete whole-row report of the isolated
fresh-context verifier against these statement bytes frozen for the review of
2026-07-27. That revision is not in this repository's history; the frozen
pages are preserved as plain files under `evidence/assets/frozen_subject_2/`.
The mathematical verdict is **refutation-failed**. It verifies the displayed
implication \(H_{\rm Fa}\Rightarrow\) "no s1 \(c=1\) member"; it does not
prove \(H_{\rm Fa}\). Clause (e) is filed under both readings for L196, L200,
and L558; their current tier-0 readings fail and therefore warrant no tier
promotion. L559 read tier 1 at that grade and reads tier 0 on its live card
(lowered for want of a retained record of its own; as of 2026-09-18 it read
tier 1). The old L301/L246 invalidation has been replaced by live L558/L559
edges, so the commissioning grade removes the obsolete `standing: stale`
marker while retaining tier 0. On 2026-10-07 the statement's "only
bar-passing schedule" parenthetical was corrected from "c > 1 is vacuous,
L200" to "c > 1 is parked by L200: at c = 2 verification through
guaranteed-population residue classes is vacuous, no kill claimed", per the
L200 statement's CLAIM (c = 2), VERDICT and NOT-claimed clauses. On
2026-10-07 the proof's Landing paragraph gained the derivation of its
three-in-a-row step, which it had asserted with its reason only: missing
the bumped levels 0, -2 and -4 forces deep backsteps out of levels 1, -1
and -3, three in a row on the l = 2 path, which the no-3-deep lemma forbids.
On 2026-10-07 fence F-a's "none observed" was qualified to the
constructor's own runs, since the `margin_events` door records in-window
l = 2 events at every scale on the raw unit-head state space, and the
desc's unconditional exhibits were limited to their L559 validity-point
thresholds.

**Verification-surface pricing.** A necessary-only numeric pre-gate armed
for this door never received its input constants and never ran; because it
is necessary-only, its absence cannot hide a pass — recorded so the
verification surface is priced honestly.

## Roadmap

- [x] Gate A: repoint the invalidated premise chain to L558 and L559,
  with the JUMP_X1 fixed-class qualifier and exhibit thresholds explicit.
- [x] Gate B: the whole current conditional row survived fresh-context
  mathematical attack; the dual dependency grade is recorded, stale is
  resolved, and tier 0 is retained.

- [x] Author-recorded conditional kill: assuming H_Fa, s1 at c = 1 has no
  valid member — alpha != 0 dies by L558's qualified slope rows; every
  alpha = 0 candidate dies by L559's shallow ledger against the supplied
  chains.
- [x] Backward-search algebra proved (legality, stage invariant,
  dichotomy invariance, the interleaved no-3-deep lemma, the X4 trick);
  committed exhibits r up to 16, forward-verified end to end, every
  instance unconditional.
- [x] Evidence leg green: chains rebuilt fresh from the deterministic
  constructor, r = 12/16 starts reproducing the committed digests,
  the no-3-deep lemma asserted live.
- [x] Adversarially hardened: full-contract review and fresh-code
  confirmation with beyond-envelope probes (r = 20 at n0 = 2^60;
  r = 6 at n0 = 2^300) are survived attack surfaces; no prior
  scrutiny transfers as tier.
- [ ]
  [[research/wall/wallb/d2_d3/shallow_chain_kill_l247/doors/margin_events/_index|margin_events]]
  — fence F-a, the one theory gap: prove H_Fa by controlling bumped-itinerary
  divergence and z-ladder termination, or refute it; no committed instance
  encounters the obstruction.
- [ ]
  [[research/wall/wallb/d2_d3/shallow_chain_kill_l247/doors/finite_u_extension/_index|finite_u_extension]]
  — dormant F-b remark: the expected finite-U kill is unclaimed; formalize only
  if a downstream consumer appears.
- [ ] Tier re-grade: filed tier 0; L248's c = 1 amortized kill
  inherits this row. L559 deliberately makes no all-threshold claim.

**Next:**

1. Area verification ceremony — the kill is terminal for the door
   and already inherited in-cluster; the two frozen reports (with
   the map-convention hazard: the exhibits fail under charter map C)
   script the replay.
2. Close F-a: prove the O(2^-bitlen) divergence windows cannot cover
   l in {0, 1, 2} on every z-ladder rung (a quantitative
   equidistribution statement about (2v - 1)/3-orbits near the
   boundary 3*2^(b-2)), or construct a blocking z-ladder.
3. Leave F-b dormant until a certificate class over a larger finite
   read set is proposed; the walling mechanism would be the same
   ledger.

## Research

Approaches and exploratory work concerning L247 are collected in
[[research/wall/wallb/d2_d3/shallow_chain_kill_l247/_index|its research collection]].
