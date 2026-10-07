---
name: theory/g2_divergence/c2/L132_rd_entailment_elimination/_proof
desc: |
  Proof of L132: the parity-of-E-runs candidate axiom (ix)_par is
  entailed by the R1 class laws (two lines from (E)/(O)), the pre-O
  scoping that makes the entailment exact, and the free-standing
  ceiling corollary that halves the per-depth slot base class-wide.
tags: []
sources: []
created: 2026-07-23T21:55:00Z
updated: 2026-10-07T22:39:57Z
---

# theory/g2_divergence/c2/L132_rd_entailment_elimination/_proof

***

## 1. Setting and the candidate axiom

Work with element models in the sense of Definition R1 (the
realization frame, L88): a model M = (X, size, cl, E, O) at level k,
sign eps, with size : X -> Q_{>=1}, cl : X -> Z/3^k, and in
particular the two clauses this page consumes:

- (E) E : X -> X injective, with cl(E n) = 2 cl(n) and
  size(E n) = 2 size(n);
- (O) O a partial map defined EXACTLY on the available elements
  {m : cl(m) == 2 eps (mod 3)}, with
  size(O n) = (2 size(n) - eps)/3.

Nothing else about R1 -- no schedule, no level beyond the mod-3
reduction, no lift choice, no anchor -- enters the lemma.

The **candidate axiom** arises from the word-bound transport of the
backward-tree program (L107, where the per-depth word bound moves
from the true tree to the whole R1 class at base
2d + floor(log2 x) + 1, against the true tree's base
floor((d + floor(log2 x))/2) + 4 of
[[theory/g2_divergence/c1/L56_anchored_ray_family/_index|L56]]). L107's
earlier statement of record framed the delta as the parity rigidity
the abstract class forgets, a framing L107's card records as
superseded, citing this claim's entailment: in the true tree, each
odd step's E-run length has fixed parity determined by the parent's
class mod 3, and the candidate enrichment for the R-d question (does
some enrichment separate R1 witnesses from true-tree behavior) is:

**(ix)_par (parity of E-runs).** For every element n there is
p(n) in {0, 1}, depending only on cl(n) mod 3 (and eps), such that
O(E^t n) defined implies t == p(n) (mod 2).

## 2. Lemma (entailment)

**Lemma.** Every R1 element model -- every level k >= 1, both signs,
every lift schedule -- satisfies (ix)_par, with the parity function
forced explicitly:

O(E^t n) is defined iff (-1)^t cl(n) == 2 eps (mod 3).

Consequently cl(n) == 2 eps (mod 3) forces t even;
cl(n) == eps (mod 3) forces t odd; and cl(n) == 0 (mod 3) admits no
t at all (the mod-3-dead cone, where (ix)_par is vacuous). This is
the true tree's parity function exactly.

*Proof.* The (E) law gives cl(E^t n) = 2^t cl(n) in Z/3^k, hence mod
3. The (O) domain is exactly {m : cl(m) == 2 eps (mod 3)}. So
O(E^t n) is defined iff 2^t cl(n) == 2 eps (mod 3); since
2 == -1 (mod 3), 2^t == (-1)^t (mod 3), and the displayed condition
follows. For fixed cl(n) mod 3 in {2 eps, eps, 0} this forces t
even / t odd / no t respectively. QED

**Scoping (pre-O runs).** The law binds PRE-O runs: t enters only
through O(E^t n), so an E-run FOLLOWED BY an O-application has
forced parity, while a terminal E-run (no O after it) is
unconstrained by (ix)_par -- which is also all (ix)_par itself
asserts ("O(E^t n) defined implies ..."). Wherever this page says
"every E-run", read "every pre-O E-run". The corollary of section 3
is unaffected: its words end in O by definition, so every slot is
pre-O; terminal-run and ray multiplicity is a separate factor, not
touched here.

**Consequence for the enrichment hunt.** Because the proof consumes
only the (E)/(O) class laws, ALL realization witnesses satisfy
(ix)_par -- the shunt-ray model of L88, the steered witnesses of L89
and L113, and every future R1 model -- by theorem rather than by
per-witness computation. As an enrichment axiom (ix)_par is
therefore EMPTY: "(i)-(vii) + (ix)_par" is the same model class as
(i)-(vii), and (ix)_par can exclude no witness and force no positive
exponent. The front-runner R-d candidate is eliminated -- by
promotion to a theorem of the class, not by refutation. The
availability law is exactly the load-bearing clause: a device with O
available everywhere (the free-word comparison device of L107's own
audit trail, which is NOT an R1 model) violates (ix)_par (machine
evidence, the negative control).

## 3. Corollary (the class ceiling self-improves by ~2^d)

For an R1 element model M, an element n, and d >= 1, let Sk_d(n) be
the set of elements reachable from n by applicable words containing
exactly d O-steps and ENDING IN O (so every E-run is pre-O).

**Corollary.** For every R1 element model, every n, every x >= 1 and
d >= 1, with B = 2d + floor(log2 x):

#{v in Sk_d(n) : size(v) <= x} <= (d + floor(floor(log2 x)/2) + 1)^d.

This improves the transported per-depth base 2d + floor(log2 x) + 1
by a factor of ~2 per slot (~2^d overall): each slot's count drops
from B + 1 to floor(B/2) + 1 = d + floor(floor(log2 x)/2) + 1.

*Proof* (free-standing against Definition R1's laws; the two steps
shared with the transported bound's own argument are inlined in full
so that no external citation is load-bearing).

Step 1 (slot bound). Sizes have codomain Q_{>=1}; E doubles size
exactly; O maps s to (2s - eps)/3 >= (2s - 1)/3 >= s/3 for s >= 1.
So along an applicable word w from n with E-count E(w) and O-count
d, size(w(n)) >= 2^{E(w)} 3^{-d} size(n) >= 2^{E(w)} 3^{-d}. If
size(w(n)) <= x then 2^{E(w)} <= 3^d x < 4^d 2^{floor(log2 x) + 1},
whence the integer E(w) satisfies E(w) <= B = 2d + floor(log2 x),
and each run length g_i <= E(w) <= B.

Step 2 (parity per slot). By the Lemma, the parity of g_i is a
function of the class of the element the i-th run starts at
(whatever the schedule chose so far; every slot of an ending-in-O
word is pre-O) -- so each slot ranges over one parity class within
[0, B], at most floor(B/2) + 1 integers. Since 2d is even,
floor(B/2) = d + floor(floor(log2 x)/2).

Step 3 (words onto elements). A word with d O-steps ending in O is
determined by its E-run tuple (g_1, ..., g_d); every counted element
of Sk_d(n) is w(n) for at least one applicable word, whose runs obey
Steps 1-2 because its endpoint is the counted element. So the
element count is at most the tuple count (floor(B/2) + 1)^d. QED

## 4. What the class now provably remembers, and what R-d becomes

With the corollary, the R1-internal per-depth base is
d + floor(floor(log2 x)/2) + 1 against the true tree's
floor((d + floor(log2 x))/2) + 4
([[theory/g2_divergence/c1/L56_anchored_ray_family/_index|L56]], the
per-depth word bound this ceiling is compared to): the
log2(x)-coefficients now AGREE (1/2 on both sides); the residual
delta is the d-coefficient (1 vs 1/2), an O(d) base term traceable
to the per-O slot budget (Step 1 charges 2 slots per O-step from the
worst-case size factor 1/3; the true tree's telescope charges about
log2(3)/2, roughly 0.79). Three consequences:

- **The parity rigidity is NOT what R1 forgets -- R1 remembers it.**
  What the transported ceiling forgot was in the BOUND, not the
  class; section 3 restores it.
- **R-d rescope.** The window-cap-enriched realization question of
  L88 stands unchanged, but the enrichment-axiom hunt for the
  missing ingredient should stop looking at word-side and parity
  constraints (class-blind, entailed or nearly so) and look at the
  VALUE/ANCHOR channel -- where every surviving candidate already
  lives: value-pinned anchoring
  ([[theory/g2_divergence/c2/L57_quantified_anchor_barrier/_index|L57]],
  the quantified threshold), and depth-uniform anchor control (the
  missing-ingredient statement of
  [[theory/g2_divergence/c1/L56_anchored_ray_family/_index|L56]]).
- **The remaining O(d) delta is a candidate for the same
  treatment:** is the per-O size-factor slack (worst case 1/3
  against the true tree's effective 2/3-ish) an enrichment axis, or
  also entailed or absorbable? OPEN; recorded behind
  [[research/g2_divergence/c2/rd_entailment_elimination_l132/doors/entail_the_slot_budget_delta/_index|the entail-the-slot-budget-delta door]]. R1's size law
  size(O n) = (2 size(n) - eps)/3 is already the true tree's exact
  relation, so any residual looseness lives in the accounting, not
  the class -- the prior expectation is a second self-improvement,
  not an enrichment.

## 5. Scope and honesty

- The Lemma is elementary; the claim's value is program-level (a
  named enrichment candidate eliminated by the mandatory entailment
  check, executed on the class's own laws) and quantitative (the
  ~2^d class-wide ceiling improvement).
- The proof consumes Definition R1's (E)/(O) text and nothing else.
  L107 and L56 are cited as the source of the candidate and as the
  compared bounds only -- no step of this page loads on them.
- Machine evidence corroborates; no check substitutes for a proof
  step.
- The improved ceiling says nothing about lower bounds or
  R1-internal tightness (open, now with the parity structure known
  to be forced).
