---
name: theory/g2_divergence/c2/L132_rd_entailment_elimination
desc: |
  L132 (R-d entailment elimination): the parity-of-E-runs axiom
  (ix)_par -- the parity-rigidity candidate for what R1 "forgets"
  -- is ENTAILED by R1's (E)/(O) laws at every level, both signs,
  every schedule; as an enrichment it is empty: the parity/word
  channel is killed. Corollary: the class per-depth ceiling
  self-improves by ~2^d. The missing-ingredient hunt narrows to the
  value/anchor channel. Proved; map: R1 element models (abstract),
  uniform in level and sign.
tags: []
sources: []
id: L132
statement: |
  Work with element models in the sense of Definition R1 (the
  realization frame, L88; the (E)/(O) laws restated in _proof.md) at
  any level k >= 1 and sign eps in {+1, -1}. Let (ix)_par be the
  candidate enrichment axiom: for every element n there is
  p(n) in {0, 1}, depending only on cl(n) mod 3 (and eps), such
  that O(E^t n) defined implies t == p(n) (mod 2). Then:
  (a) ENTAILMENT: every R1 element model -- every level, both
  signs, every lift schedule -- satisfies (ix)_par, with the parity
  function forced explicitly: O(E^t n) is defined iff
  (-1)^t cl(n) == 2 eps (mod 3), so cl(n) == 2 eps (mod 3) forces t
  even, cl(n) == eps (mod 3) forces t odd, and cl(n) == 0 (mod 3)
  admits no t (the mod-3-dead cone; vacuous there). This is the
  true tree's parity function exactly. The law binds PRE-O runs
  (t enters only through O(E^t n)); terminal E-runs are
  unconstrained. Consequently (i)-(vii) + (ix)_par is the same
  model class as (i)-(vii): the parity candidate is eliminated as
  an enrichment -- by promotion to a theorem of the class, not by
  refutation -- and in particular every realization witness
  satisfies it by theorem. (b) CEILING SELF-IMPROVEMENT: for every
  R1 element model, element n, x >= 1 and d >= 1, with Sk_d(n) the
  elements reachable from n by applicable words with exactly d
  O-steps ending in O, #{v in Sk_d(n) : size(v) <= x} <=
  (d + floor(floor(log2 x)/2) + 1)^d -- improving the transported
  per-depth base 2d + floor(log2 x) + 1 by ~2 per slot (~2^d
  overall), so the R1-internal log2(x)-coefficient matches the true
  tree's; the residual delta is an O(d) base term from the per-O
  slot budget. (c) RESCOPE: the enrichment-axiom hunt for the
  missing ingredient narrows away from word-side/parity constraints
  (class-blind, entailed) toward the value/anchor channel
  (value-pinned anchoring, depth-uniform anchor control). [map: R1
  element models (abstract); uniform in level and sign]
status: proved
tier: 0
depends_on: [L88]
created: 2026-07-23T21:55:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/g2_divergence/c2/L132_rd_entailment_elimination

[[theory/g2_divergence/c2/_index|..]]

[[theory/g2_divergence/c2/L132_rd_entailment_elimination/_proof|_proof]]: Proof of L132: the parity-of-E-runs candidate axiom (ix)_par is
entailed by the R1 class laws (two lines from (E)/(O)), the pre-O
scoping that makes the entailment exact, and the free-standing
ceiling corollary that halves the per-depth slot base class-wide.

[[theory/g2_divergence/c2/L132_rd_entailment_elimination/evidence/_index|evidence/]]: Machine evidence for L132: forced parity on the shunt-ray spine
and the true tree (both signs), the free-word negative control,
schedule-independence on level-9 R1 fragments, and the ceiling
slot combinatorics. Exact arithmetic; ~0.05 s quick, ~0.1 s full.

***

**Significance.** This is the parity-channel kill: the theorem cited
wherever the barrier program needs "word-side enrichments add
nothing". The R-d question of the realization frame
([[theory/g2_divergence/realization/L88_shunt_ray_realization/_index|L88]],
whose Definition R1 supplies the (E)/(O) laws this claim's entailment
consumes as its only input) asks what a true
tree has that abstract R1 witnesses lack; the front-runner candidate
was parity rigidity -- in the true tree, each odd step's E-run length
has parity forced by the parent's class mod 3, and the word-bound
transport
([[theory/g2_divergence/c1/L107_word_bound_transport/_index|L107]]) appeared
to lose a factor of exactly that size. This
claim closes the candidate from both ends. The entailment lemma shows
R1 already carries the parity law -- two lines from the (E)/(O)
clauses, uniform over levels, signs, and schedules -- so the axiom is
empty as an enrichment. The corollary banks the quantitative content:
re-inserting the entailed parity into the transported ceiling halves
every slot, bringing the class ceiling's log2(x)-coefficient into
exact agreement with the true tree's per-depth bound
([[theory/g2_divergence/c1/L56_anchored_ray_family/_index|L56]]). What
survives of R-d is thereby rescoped: the missing ingredient, if it
exists, lives in the value/anchor channel
([[theory/g2_divergence/c2/L57_quantified_anchor_barrier/_index|L57]]'s
quantified pin floor is the sharpest statement there), not in
class-blind word structure. The claim is consumed in exactly this
rescoping role by the missing-ingredient characterization (L151, this
theme).

**How to verify.** [_proof.md](_proof.md) is self-contained: the
(E)/(O) clauses restated, the two-line entailment lemma with its
pre-O scoping, and the free-standing three-step ceiling proof (slot
bound, parity per slot, words onto elements) with no load-bearing
external citation. `evidence/main.py` corroborates with exact integer
checks: the forced-parity law on the shunt-ray spine (both signs),
the true tree's matching parity function on odd values to a bound
(both signs, with the mod-3-dead cone empty), the free-word negative
control (a non-R1 device violates (ix)_par -- the availability law is
load-bearing), schedule-independence on breadth-first level-9 R1
fragments under three adversary lift schedules, and the exact slot
combinatorics of the ceiling.

**Honesty.** The lemma is elementary -- its value is program-level
(the mandatory entailment check executed on a named candidate before
it could be adopted as an enrichment) and quantitative (the ~2^d
ceiling improvement). Machine checks corroborate a theorem; none
substitutes for a proof step. The improved ceiling is an upper bound
only: nothing here addresses R1-internal tightness or lower bounds.
The residual O(d) base delta between the improved class ceiling and
the true tree's bound is open, recorded behind
[[research/g2_divergence/c2/rd_entailment_elimination_l132/doors/entail_the_slot_budget_delta/_index|the entail-the-slot-budget-delta door]]
with the prior expectation (accounting, not enrichment) stated.

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L132 as the barrier program's parity-channel kill: the front-runner
enrichment candidate eliminated by promotion to a class theorem,
narrowing the missing-ingredient hunt to the value/anchor channel]].

**Standing.** Proved by the self-contained argument in
[_proof.md](_proof.md): the entailment consumes only Definition R1's
(E)/(O) text, and the corollary's proof inlines in full the two steps
it shares with the transported bound's argument, so no external
citation is load-bearing. The sole `depends_on` row, L88, reads tier 0
in the live ledger (at 6c1c2eefb it read tier 1); this page consumes
only its Definition R1 text, not its theorem, so the review finding
below that no Tier-0 cite is load-bearing still holds. The pre-O
scoping sentence -- terminal E-runs are unconstrained, and everything
this page asserts reads "pre-O E-run" -- entered under adversarial
scrutiny of the original argument and is kept as part of the
statement. Machine evidence green end to end.

Recorded by its author (tier 0). This card describes a fresh-context
refutation review -- the filed statement matched to the row (the
entailment with the exact forced formula, the pre-O scoping
in-statement, the framing as eliminated by promotion rather than
refutation, the ceiling self-improvement with the transported base
named, the value/anchor rescope; the free-standing corollary repair
honored with no Tier-0 cite load-bearing; depends_on [L88] minimal),
both theorem legs re-derived hostilely (the availability law verified to
be the true tree's exactly -- O's built-in doubling makes O(E^t m) the
odd child of 2^(t+1) m, which exists iff the R1 formula holds -- and the
ceiling's prefix-conditioned slot induction checked sound), both
evidence modes green with a free-word negative control and red-fast
mutation teeth, and five original attacks (the availability law verified
from scratch on odd m <= 2001 both signs, parity forcing and dead cone
exhaustively per class, an independent free-word violation device, the
ceiling exercised on the real tree by backward enumeration from roots
both signs -- a leg the filed evidence runs only on abstract fragments
-- and the ~2^d improvement confirmed strictly real) -- that failed to
refute the claim. No second-route keeper was flagged: the claim is
elementary and the evidence adequate. No record of that review
(revision, scope, verdict, grade) is retained under `evidence/verify/`,
so it confers no tier.

## Roadmap

- [ ]
  [[research/g2_divergence/c2/rd_entailment_elimination_l132/doors/entail_the_slot_budget_delta/_index|entail_the_slot_budget_delta]]
  -- is the residual O(d) base delta accounting slack or a genuine enrichment
  axis?
- [ ] Tier 1 needs a retained record under `evidence/verify/`: a report
  of an independent fresh-context refutation review naming its subject
  revision, paths and verdict, graded by a separate grader. The review
  described in Standing has none.

**Next:**
1. Re-do the slot bound with the telescoped size product along the
   word (the door's route): if the correction terms are
   class-controlled, the O(d) delta dies as a second self-improvement.
2. Otherwise exhibit a worst-case-realizing schedule -- and run the
   resulting candidate through the same mandatory entailment check
   this claim's lemma executed on the parity candidate.

## Research

Approaches and exploratory work concerning L132 are collected in
[[research/g2_divergence/c2/rd_entailment_elimination_l132/_index|its research collection]].
