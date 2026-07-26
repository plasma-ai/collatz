---
name: wall/wallb/d2_d3/L247_shallow_chain_kill
desc: |
  STALE VERIFICATION — L301 and L246, both load-bearing here, were
  refuted as stated; stale is not refuted and the statement stands.
  L247 (the shallow-chain kill): the horizon class s1 at c = 1 —
  the door's only bar-passing schedule — has NO valid member.
  alpha != 0 dies by the L301 slope rows; every alpha = 0
  candidate satisfies r*delta <= osc(gamma) against any
  both-ends-shallow hop chain (L246), and a backward construction
  supplies such chains at every (n0, r). The door's terminal kill;
  the escape from the fixed-template kill and the exposure to the
  chain kill are the same event. Map: T, q = 3.
tags: []
sources: []
id: L247
statement: |
  q = 3 throughout; T is the 2-branch map T(x) = (3x+1)/2 for odd
  x, x/2 for even x (the shared tools package fixes the map
  definitions). Setting as on L246: MARF R over (m, U_PRIMARY),
  horizon schedule k(x) = floor(log2 x) = bitlen(x) - 1,
  hop(x) = T^{k(x)}(x), certificate (R, delta > 0, n0) with
  R(hop(x)) - R(x) <= -delta for every x >= n0.
  KILL STATEMENT, quantifiers spelled out. For every alpha = 0
  horizon-MARF candidate — betas of ANY sign on U_PRIMARY, any
  table gamma on Z/2^m, any n0, any delta > 0 — and every hop
  chain above n0 of length r with both ends == 2 mod 4:
  r*delta <= osc(gamma) (the L246 shallow form). The candidate is
  therefore refuted by ANY such chain with r > osc(gamma)/delta.
  Such chains exist at every (n0, r) [the backward construction;
  fence F-a records the one theory gap]. alpha != 0 is dead by
  the L301 slope rows (alpha = 0 forced). THEREFORE the s1 c = 1
  class — the door's only bar-passing schedule (c < 1 dies by
  Farkas closure, L196; c > 1 is vacuous, L200) — has NO valid
  member: s1 at c = 1 is DEAD.
  THE BACKWARD CONSTRUCTION (chains of every length). Backward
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
  backstep is doubling-invariant (all forms reduce to
  v >= 3*2^(bitlen(v) - 2) + 1); NO 3 CONSECUTIVE DEEP STEPS (two
  further deep steps after a deep step at v <= 3*2^(b-2) force,
  by the exact backstep recursion, v <= 27*2^(b-6) + 5/4 against
  v >= 2^(b-1) = 32*2^(b-6): contradiction from 27 < 32, b >= 6);
  the X4 TRICK hop(4^l x) = hop(x) EXACTLY (2l prepended
  halvings, k grows by 2l) — a jammed stage (forced deep step at
  d = 1) is retried from the 4^l-bumped head; missed landing
  levels are isolated and never three-in-a-row two apart, so
  l in {0, 1, 2} lands whenever the bumped paths share their
  deep/shallow itinerary. The chain end z is NEVER bumped (its
  2-mod-4 read is part of the kill statement); a z-ladder
  preserving z == 2 mod 4 and z unit mod 3 drives fresh
  itineraries on a jam.
  COMMITTED EXHIBITS (every chain forward-verified hop by hop;
  both ends == 2 mod 4 with read vector (1, 0, 0, 0, 0); every
  element >= n0 = 2^60): backward chains r in {1, 2, 3, 5, 8, 12,
  16} with start bitlens 85, 131, 199, 445, 1372, 6193, 28836;
  forward cross-validation from deterministic 2-mod-4 starts of
  200/2001/20011 bits (longest both-ends-shallow segments). Landing
  empirics across all committed stages: l-bumps <= 1, global max
  consecutive deep steps = 2 (the 27 < 32 lemma is sharp and
  live), z-ladder attempts <= 12. For the committed m = 4 table
  the r = 16 chain's response sum is +9/2 > 0: for that gamma NO
  delta > 0 exists at all; r*delta <= osc(gamma) quantifies every
  other gamma.
status: proved
tier: 0
depends_on: [L301, L246]
created: 2026-07-24T02:40:00Z
updated: 2026-07-24T02:38:12Z
---

# wall/wallb/d2_d3/L247_shallow_chain_kill

[[wall/wallb/d2_d3/_index|..]]

[[wall/wallb/d2_d3/L247_shallow_chain_kill/_proof|_proof]]: Proof of the
shallow-chain kill: alpha != 0 dies by the L301 slope rows; alpha = 0 dies by
the L246 shallow ledger against the backward construction, whose correctness
(legality, stage invariant, dichotomy, no-3-deep, X4 trick) is proved here.

[[wall/wallb/d2_d3/L247_shallow_chain_kill/doors/_index|doors/]]: Doors on the
shallow-chain kill: the F-a margin-event gap in the all-(n0, r) chain-existence
clause (open) and the F-b finite-U extension remark (dormant, unclaimed).

[[wall/wallb/d2_d3/L247_shallow_chain_kill/evidence/_index|evidence/]]: Fresh
machine leg for the shallow-chain kill: backward-step arithmetic (legality, unit
classes, ord_9(2) = 6), dichotomy invariance, the 27 < 32 no-3-deep recursion,
the X4 trick, and the kill exhibits rebuilt fresh (start bitlens match the
committed envelope; r = 12/16 starts reproduce the committed sha256 digests;
live no-3-deep assertion; osc/r ceilings). Quick ~0.1 s (r <= 5); full ~0.8 s
(r <= 16 + digests + the m = 4 +9/2 datum). Exit 0 = green.

***

**Significance.** The terminal kill of the growing-window door's
horizon program. The horizon schedule is the unique s1 rate that
passes the admission bar (c < 1 dies by Farkas closure, L196; c > 1
is vacuous, L200), and [[wall/wallb/d2_d3/L301_horizon_non_closure/_index|L301]]
established that the fixed-template kill cannot close its cone
through class families. This claim closes the class anyway, by a NEW
mechanism: alpha = 0 is forced (L301), the chain ledger
([[wall/wallb/d2_d3/L246_chain_ledger/_index|L246]]) bounds every
both-ends-shallow chain's drop by osc(gamma), and the backward
construction supplies such chains at every length — so no candidate
survives. The class is empty; the door is dead.

**Post-mortem (what was tried, why it died, which wall).** WHAT WAS
TRIED: the horizon schedule k(x) = floor(log2 x), its full MARF
class over U_PRIMARY — all beta signs, all finite gamma. WHY IT
DIED: the growth mechanism pays the +K(L3 - 1) climb gain ONLY by
zeroing alpha (L301) — and alpha = 0 removes the sole Archimedean
atom, leaving a pure 2-adic/congruence functional that cannot
decrease along composed windows: both-ends-shallow hop chains
telescope it to r\*delta <= osc(gamma), and such chains exist at
every length. The escape from the fixed-template kill and the
exposure to the chain kill are THE SAME EVENT. WHICH WALL: not the
fixed-template LP (that cone stays open — L301 stands) but the CHAIN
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

- **F-a (margin events).** "Chains exist at every (n0, r)" rests on
  the landing analysis (isolated misses + no-3-consecutive-deep +
  X4 shifts), which covers l in {0, 1, 2} EXCEPT when the l-bumped
  paths' deep/shallow itineraries diverge — possible only within
  O(2^-bitlen) of a dichotomy boundary ("margin events"; none
  observed; every committed instance is UNCONDITIONAL, verified
  forward end to end). Sharpened form: the no-3-deep exact recursion
  is for UNDOUBLED backstep triples; interleaved doublings perturb
  the comparison by O(2^-b) relative — exactly this fence — and the
  lemma is asserted live inside every constructor stage, so a
  violation cannot pass silently. The all-(n0, r) statement modulo
  margin events is the claim's one theory gap; the z-ladder makes
  margin events non-blocking in practice. A fence datum, not a
  non-existence datum. See the door `margin_events`.
- **F-b (finite U).** The kill is stated at U = U_PRIMARY. An
  unclaimed remark records the expected finite-U extension; see the
  door `finite_u_extension`.
- **F-c (q = 3).** Page convention. Heuristic aside, no claim: at
  q in {5, 9} the balanced-word per-step log2 change -1 + L_q/2 is
  positive (L_q > 2), so high chains should only be easier.
- **F-d (no re-arming).** Nothing here re-arms the fixed-template
  kill at c = 1: L301's non-closure statement stands. The two kills
  are different mechanisms with different scopes; the door needed to
  escape BOTH, and escaped only the first.

**Scope.** The unconditional headline consumes L301 (alpha = 0
forcing, in-cluster) and the "only bar-passing schedule" clause
(L196 c < 1 Farkas and L200 c > 1 vacuity, sibling rows cited in
prose — the headline's reach is conditional on those two verdicts,
which own their own statements).

**Area frame.** [[wall/_index|The wall chapter's post-mortem contract
discharged in full: what was tried, why it died, and which wall — the
escape from the fixed-template kill and the exposure to the chain kill
proved to be the same event — with what any replacement must read stated
exactly: beyond-budget orbit data, the program's hunted value-reading
object]].

**Standing.** **STALE VERIFICATION — not refuted.** Its headline and proof
consume L301's `alpha = 0` forcing and L246's beta-free shallow ledger;
both source rows were refuted as stated by the wallb_verify2 grade.
The statement remains author-recorded at status `proved`, tier 0, but its
verification chain is invalidated and the row may not be cited until it is
independently re-verified or its dependency chain is re-established.  Stale
does not assert that the proposition is false.

**Verification-surface pricing.** A necessary-only numeric pre-gate armed
for this door never received its input constants and never ran; because it
is necessary-only, its absence cannot hide a pass — recorded so the
verification surface is priced honestly.

## Roadmap

- [ ] Re-establish the invalidated dependency chain before any new
  citation or verification claim.

- [x] Proved: s1 at c = 1 has no valid member — alpha != 0 dies by
  the L301 slope rows; every alpha = 0 candidate dies by the L246
  shallow ledger against the backward construction.
- [x] Backward construction proved (legality, stage invariant,
  dichotomy invariance, the 27 < 32 no-3-deep lemma, the X4 trick);
  committed exhibits r up to 16, forward-verified end to end, every
  instance unconditional.
- [x] Evidence leg green: chains rebuilt fresh from the deterministic
  constructor, r = 12/16 starts reproducing the committed digests,
  the no-3-deep lemma asserted live.
- [x] Adversarially hardened: full-contract review and fresh-code
  confirmation with beyond-envelope probes (r = 20, n0 = 2^300) are
  survived attack surfaces; no prior scrutiny transfers as tier.
- [ ]
  [[wall/wallb/d2_d3/L247_shallow_chain_kill/doors/margin_events/_index|margin_events]]
  — fence F-a, the one theory gap: the all-(n0, r) chain-existence clause holds
  modulo margin events; none observed.
- [ ]
  [[wall/wallb/d2_d3/L247_shallow_chain_kill/doors/finite_u_extension/_index|finite_u_extension]]
  — dormant F-b remark: the expected finite-U kill is unclaimed; formalize only
  if a downstream consumer appears.
- [ ] Tier re-grade: filed tier 0; L246's corollary clauses and
  L248's c = 1 amortized kill inherit this row.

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
