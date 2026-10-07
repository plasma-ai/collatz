---
name: theory/g2_divergence/c1/L107_word_bound_transport
desc: |
  L107 (word-bound transport): the anchored-ray per-depth polylog
  ceiling and the depth-divergence obstruction hold verbatim over
  the entire element-model class of Definition R1, uniformly in
  level k, sign eps, and schedule/lift choice -- the proofs consume
  only R1's size laws, so no class member escapes: positive density
  drawn from depths <= D(x) forces D(x) >= c log x / log log x.
  Proved; element-model conventions in-statement.
tags: []
sources: []
id: L107
statement: |
  Element-model conventions, named in-statement: fix an integer
  k >= 1 and a sign eps in {+1, -1}. An element model (Definition
  R1, the class specification whose size laws are restated here in
  full) is a tuple M = (X, size, cl, E, O) with size : X -> Q_{>=1}
  (every size at least 1), E : X -> X total and injective with
  size(E n) = 2 size(n), and O partial and injective with
  size(O n) = (2 size(n) - eps)/3; cl (class data mod 3^k) and the
  remaining R1 laws are carried by the model but never enter the
  claim or its proof. A word w is a finite string in {E, O}
  applicable to n in X (each O applied only where defined); E(w)
  and |w|_O are its E- and O-counts. For d >= 1 the depth-d
  O-skeleton of n is Sk_d(n) = {w(n) : w applicable to n,
  |w|_O = d, w ends in O}, and Sk_0(n) = {n}. Claim -- for every
  element model M (any k >= 1, any eps, any lift/structure choice,
  in particular any schedule of any adversary game played over the
  class), every n in X, every rational x >= 1, and every integer
  d >= 1: (a) (exponent ceiling) every applicable word w from n
  with |w|_O = d whose endpoint has size <= x has
  E(w) <= 2d + floor(log2 x). (b) (schedule-independent per-depth
  word bound) #{v in Sk_d(n) : size(v) <= x} <=
  (2d + floor(log2 x) + 1)^d; sharper,
  binom(2d + floor(log2 x) + d, d). (c) (transported residual
  obstruction) for every D >= 1 the D-truncation with its E-rays
  satisfies #{E^t v : v in Sk_d(n), d <= D, t >= 0, size <= x} <=
  (floor(log2 x) + 1) (D + 1) (2D + floor(log2 x) + 1)^D, polylog
  in x for fixed D; consequently if a family drawn from depths
  <= D(x) of a single element -- or of at most polylog-many source
  elements -- has counting function >= delta x at scale x for some
  delta > 0, then D(x) >= c(delta) log x / log log x for an
  explicit c(delta) > 0 and all large x. Scope: the bounds are
  upper laws only (no tightness inside the class is claimed);
  Definition R1 is consumed as a specification, never as a
  theorem. [map: R1 element models; E/O word calculus]
status: proved
tier: 0
depends_on: [L56, L88]
created: 2026-07-23T21:50:00Z
updated: 2026-10-07T22:39:57Z
---

# theory/g2_divergence/c1/L107_word_bound_transport

[[theory/g2_divergence/c1/_index|..]]

[[theory/g2_divergence/c1/L107_word_bound_transport/_proof|_proof]]: Proof of L107 (word-bound transport): the size-trajectory
inequality behind the exponent ceiling (E doubles, O multiplies
by at least 1/3 on sizes >= 1), the tuple-counting word bound via
a surjection from E-run tuples onto skeleton elements, and the
ray-multiplicity sum with the two-case logarithm split giving the
class-wide depth divergence; a closing section on what the proof
does not use (k, cl, schedules) and where tightness stands.

[[theory/g2_divergence/c1/L107_word_bound_transport/evidence/_index|evidence/]]: Machine evidence for L107: exhaustive word enumeration on two
concrete size-law devices (integer device with true-tree O
availability; free-word device), both signs and several anchors,
verifying the exponent ceiling, the per-depth word bound with
its sharper binomial form, the decorated-truncation bound, and
the free-device near-attainment of the combinatorics. Exact
arithmetic only.

***

**Significance.** The anchored-ray bounds of
[[theory/g2_divergence/c1/L56_anchored_ray_family/_index|L56]] -- the
per-depth polylog ceiling (d) and the depth-divergence obstruction
(e) -- are facts about the true backward tree. This claim transports
them to the whole element-model class: every abstract model
satisfying Definition R1's size laws, at every level k, either sign,
under every schedule an adversary could play, obeys the same
per-depth ceiling and the same forced divergence
D(x) >= c log x / log log x under positive density. The proof
consumes only the two size laws (E doubles, O maps s to
(2s - eps)/3 on sizes >= 1), which is exactly why nothing in the
class escapes: realization hunts can discard bounded-depth
constructions a priori, and any exact-cover certificate shape built
over R1-expressible recursions inherits the depth requirement by
design. In the missing-ingredient frame, depth-uniform anchor
control is a class fact, not a true-tree fact.

**Conventions.** Definition R1 is the element-model class
specification introduced on
[[theory/g2_divergence/realization/L88_shunt_ray_realization/_index|L88]]'s
page (the dependency is that specification alone); it
is a definition, so citing it carries no tier load, and the size
laws the proof uses are restated in full in-statement -- this page
is readable without it. The true-tree counterparts (d), (e) live on
[[theory/g2_divergence/c1/L56_anchored_ray_family/_index|L56]], whose proof
shape part (c) follows; nothing from L56 is consumed as a premise.
The class data cl and R1's remaining laws never enter: k-uniformity
and schedule-independence are corollaries of that absence, not extra
hypotheses.

**Honesty.** Three points. First, tightness: (b) is an upper law and
is known NOT tight inside the class -- R1's class law for E together
with the exact text of the O-domain law entails the parity of every
pre-O E-run (a class-entailment result recorded under the claim
number L132), which self-improves the base of (b) to roughly
d + floor(log2 x)/2 inside the class; parts (a)-(c) are unaffected
(their proofs never used E-run freedom), and (b) stays correct as
stated, non-tight by about 2^d. Second, the true-tree comparison:
the true backward tree satisfies the base
floor((d + floor(log2 x))/2) + 4 of L56 (d)(ii) -- half of (b)'s
log2(x)-coefficient and a quarter of its d-coefficient (each true
odd step's exponent has fixed parity, determined by the parent's
class mod 3) -- so against the parity-improved class base the
residual true-versus-class gap is an O(d) slot-budget term, not a
parity channel; the
missing-ingredient hunt this transport feeds accordingly narrows to
the value/anchor channel (the offset calculus of
[[theory/g2_divergence/c1/L153_offset_sum_telescope/_index|L153]] is that
channel's exact form). Third, the evidence is hygiene, not proof:
the checks certify the accounting on concrete size-law devices and
show the combinatorial count in (b) is near-attained (within a
constant factor per fixed d) on a free-word device that is NOT an
R1 model -- R1-internal tightness is open (see the
r1_internal_tightness door).

**How to verify.** [_proof.md](_proof.md) is self-contained: (a) is a
size-trajectory inequality (each E doubles, each O multiplies by at
least 1/3 on sizes >= 1), (b) is tuple-counting under (a) with a
surjection from words onto skeleton elements (injectivity never
needed), and (c) is a ray-multiplicity sum plus a two-case
logarithm split. `evidence/main.py` enumerates every applicable
word on two concrete devices (an integer device with true-tree O
availability and a free-word device), both signs, and verifies (a),
(b) with its sharper binomial form, (c), and the near-attainment of
(b)'s combinatorics, in exact arithmetic.

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L107 as the realization program's class-wide transport: the anchored-ray
depth obstruction lifted from the true tree to every R1 element model,
so bounded-depth constructions die a priori]].

**Standing.** Proved by the self-contained argument in
[_proof.md](_proof.md), the accounting machine-certified on concrete
devices by the evidence.

Recorded by its author (tier 0). This card describes a fresh-context
refutation review -- the filed (a)/(b)/(c) matched exactly to the
old statement of record with the superseded parity-rigidity framing
correctly folded and the withdrawn candidate-axiom offer verified
absent, the in-statement R1 restatement checked verbatim against
L88's Definition R1 (the carried-but-unused laws genuinely never
enter the proof), all three parts re-derived hostilely (the
trajectory inequality, the E-run tuple encoding and surjection,
stars-and-bars, the ray-multiplicity two-case log split), the
charged dependency declarations verified accurate (L56 reading-scope
only with the proof genuinely self-contained; L88's R1 consumed as a
definition with zero tier load), both evidence modes green with live
mutation teeth (the size-law violation detector convicts under
strong corruption; the three surviving greens traced by exact
accounting to genuine mathematical slack), and three original
attacks (a genuine k = 2 R1 element model with adversarial rotating
lift choices -- a class member no filed device touches --
exhaustively enumerated with size-only pruning both signs; an
independent sharper elementary ceiling from the size codomain alone;
an independent DP recount of the weak-compositions identity) -- that
failed to refute the claim. The review's one precision finding is
recorded on the r1_internal_tightness door (the 2d constant is
structurally slack for eps = +1 by a mechanism cheaper than the
parity entailment), and its k = 2 adversarial-lift harness -- the
only leg anywhere exercising k >= 2 and schedule choice -- is
retained under
[[theory/g2_divergence/c1/L107_word_bound_transport/evidence/verify/_index|evidence/verify/]]
with one declared repair to its leg [3], as a reviewer leg without a
report or grade, so it confers no tier.

## Roadmap

- [ ] The exact R1-internal per-depth ceiling ((b) stands but is non-tight by
  about 2^d) -- the
  [[research/g2_divergence/c1/word_bound_transport_l107/doors/r1_internal_tightness/_index|r1_internal_tightness]]
  door, which also carries the review's precision finding (the 2d constant
  structurally slack for eps = +1).
- [ ] Tier 1 needs a retained record under `evidence/verify/`: a report
  of an independent fresh-context refutation review naming its subject
  revision, paths and verdict, graded by a separate grader. The review
  described in Standing has none; the reviewer harness retained there is
  a leg, not a report.

**Next:**

1. Kill-or-confirm at the door: construct an R1 member attaining the
   parity-improved base, or prove a further class entailment
   shrinking the ceiling to the true tree's.
2. Route the depth-channel outcome into the missing-ingredient hunt
   -- the value/anchor channel is separate and carried by the offset
   calculus of
   [[theory/g2_divergence/c1/L153_offset_sum_telescope/_index|L153]].

## Research

Approaches and exploratory work concerning L107 are collected in
[[research/g2_divergence/c1/word_bound_transport_l107/_index|its research collection]].
