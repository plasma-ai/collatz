---
name: theory/spine_potential/L93_entry_sequence_realizer
desc: |
  L93 (entry sequence realizer, stage 1): every finite valuation
  word is exactly one nonempty odd residue class, with exact
  divergence depth at the first differing block; hence for any
  fixed expanding word and any finite depth schedule an explicit
  positive integer orbit chains shadow entries at the prescribed
  depths with certified exits. Finite symbolic chaining is
  unobstructed. Stage 2 (mixed words) open; map: Syr.
tags: []
sources: []
id: L93
statement: |
  Let Syr_{a,b}(n) = (an + b)/2^{v(n)} on odd n, a and b odd. Lemma
  V: for any finite word u = (u_1, ..., u_L) of positive integers
  with e(u) = sum u_i, (V1) the odd integers whose orbit realizes u
  exactly form exactly one residue class mod 2^{e(u)+1}, and it is
  nonempty -- every valuation word occurs; (V2) odd 2-adic integers
  y, x sharing an exact v-word of e evens over j blocks satisfy
  Syr^j(y) - Syr^j(x) = a^j (y - x)/2^e; (V3) if their v-words
  first differ at block j+1 with valuations A != B after e shared
  evens, then v2(y - x) = e + min(A, B) exactly; (V4) conversely
  v2(y - x) >= e + 1 forces y to copy x's j-block word. Realizer
  (stage 1, fixed word): for any expanding periodic word W with
  v-labels V = (v_1, ..., v_P), sigma = sum v_i (a^P > 2^sigma),
  periodic point x_W (odd 2-adic unit; negative exactly when
  b > 0, the sign not load-bearing), and
  ANY prescribed finite depths d_1 < ... < d_N, the
  concatenated word U = V^{m_1} c V^{m_2} c ... c V^{m_N} with
  m_i = ceil(d_i/sigma) and connector c = v_1 + 1 is one nonempty
  class mod 2^{e(U)+1}, and EVERY positive odd n_0 in it enters the
  x_W-shadow at depth v2(x_{p_i} - x_W) >= m_i sigma + 1 > d_i at
  block p_i (interior entries exactly m_i sigma + v_1) with exits
  of depth exactly v_1 between entries -- genuine consecutive
  re-entries at any finite schedule, all data explicit positive
  integers. Dual contract: finite symbolic chaining is
  UNOBSTRUCTED (no impossibility claim may bar it; a sound
  obstruction must read value growth, cross-word handoff, or the
  infinite horizon); infinite generalized schedules pin unique
  2-adic limits whose INTEGRALITY question is one-directionally
  linked to divergence (existence side only; nothing is claimed
  from nonexistence). Stage 2 (mixed words) open [map: Syr]
status: proved
tier: 0
depends_on: [L26]
created: 2026-07-23T12:30:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/spine_potential/L93_entry_sequence_realizer

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L93_entry_sequence_realizer/_proof|_proof]]: Proof of L93 (entry sequence realizer, stage 1): Lemma V by
induction on word length and one-block transport algebra; the
realizer theorem by concatenation of exact valuation classes.

[[theory/spine_potential/L93_entry_sequence_realizer/evidence/_index|evidence/]]: Machine evidence for L93: Lemma V class enumeration including
cousin maps, transport and exact-divergence checks, periodic
point grounding, four realizer demos with exact entry/exit
depths plus a schedule-boundary edge case, and mutation
falsifiability.

***

**Significance.** This is the family line's falsifier rig: it settles what an
impossibility mechanism for repeated shadow entries is ALLOWED to claim. Lemma V
turns the valuation word -- the raw halving itinerary -- into exact 2-adic
coordinates: one word, one class, with the divergence depth between any two odd
2-adic integers read off exactly from where their words split. The realizer then
manufactures, for any fixed expanding word and any finite depth schedule, an
explicit positive integer whose orbit enters the shadow of the word's 2-adic
periodic point deeper than each prescribed threshold in turn, exiting genuinely
in between. Consequently finite symbolic chaining is unobstructed: any sound
mechanism against divergence-by-recurrent-deep-entry must read something the
finite realizer does not fix -- value growth along the orbit, cross-word handoff
structure, or the infinite horizon. The
[[research/spine_potential/entry_sequence_realizer_l93/doors/family_entry_recurrence/_index|family_entry_recurrence]]
door holds the open program that takes up exactly that boundary.

**The div-lane fence pair.** The g2_divergence DIV lane states the same
design law from its side, and neither side consumes the other:
[[theory/g2_divergence/div/L329_inblock_dwell_rigidity/_index|L329's fence (f)
proves no word-level dwell cap exists over the reals, routing every
bounded-dwell result through integer realizability]], and
[[theory/g2_divergence/div/L335_circle_pinning_run_count_law/_index|L335 fences
its real-arc counting as bounding integer realizers from above only]].
Lemma V supplies the integer half: every finite valuation word is
realized by explicit positive integers, so a div-lane dwell or
entry-count mechanism built on finite words alone is dead over the
integers too, position ignored. What the lane's theorems actually read
is the coupling the dual contract leaves readable -- the position/value
pricing of L329(c)'s Terras pinning, which
[[theory/g2_divergence/div/L343_dwell_cap_theorem/_index|L343 spent by suffix
composition to close the hover channel, leaving entry counts (the spray
residual) as the lane's sole open residual]].

**Conventions.** A periodic word W with v-labels V = (v_1, ..., v_P) and
sigma = sum v_i is expanding iff a^P > 2^sigma; its 2-adic periodic point
x_W = rho/(2^sigma - a^P) is a rational with odd denominator, hence an odd
2-adic unit (rho = b(a^{P-1} + even) is odd) -- negative exactly when
b > 0, since rho shares b's sign while the expanding denominator is
negative (Syr_{3,-1} with V = (1) gives x_W = +1). Only the unit property
is load-bearing: for odd n the entry depth
v2(n - x_W) := v2(n den(x_W) - num(x_W)) is well-defined and sign-blind.
x_W's own exact v-word is V repeated: its first block valuation is exactly
v_1 since a x_W + b = b 2^{v_1} u/(2^sigma - a^P) with u odd, and shift
invariance of the periodic point handles every later block. "n's orbit
realizes u exactly" means v(x_j) = u_{j+1} for the first |u| blocks.
Expanding words exist inside every residue class (supplied by L62's word
constructions; existence context only, not load-bearing here).

**The infinite boundary, stated exactly.** Between consecutive V-runs the
connector may be ANY finite valuation gap word, not just the single letter
c -- by (V1) every such U is still exactly one nonempty class, so the
construction runs verbatim. For an infinite generalized schedule
(d_i -> infinity) the classes nest with moduli -> infinity and intersect in
a SINGLE 2-adic integer n_infty realizing every entry. n_infty is NOT
claimed to be (and generically is not) a positive integer. A positive
integer in some intersection has an orbit entering the x_W-shadow at depths
d_i -> infinity, and conversely any such integer lies in the intersection
of the generalized-schedule classes read off its own itinerary ((V4) forces
the V-runs at each entry). About divergence only ONE direction is claimed:
such an integer, if one exists, is an orbit with unbounded re-entry depth
at x_W. Nonexistence for all schedules is NOT claimed to prove anything.

**Scope honesty (what stage 1 does not claim).** Mixed word sequences (the word
varying across entries -- cross-word phase compatibility at handoff) are stage
2, open: see the
[[research/spine_potential/entry_sequence_realizer_l93/doors/mixed_word_stage_two/_index|mixed_word_stage_two]]
door. No value-growth coupling along realized orbits is claimed (the evidence
tables report exact values as data; no theorem here relates d_i to log x_{p_i}).
Nothing is claimed about orbits not produced by the construction. The realizer
needs no joint (v, t)-grammar: Lemma V shows every raw valuation word is
realized -- the admissibility constraints of L37 bind the joint (v, t) reading;
valuations alone are free, which is why the connector c = v_1 + 1 needs no
admissibility check. The construction is map-generic (any odd a, b) and
certifies REACHABILITY, not decrease; no convergence conclusion transports.

**How to verify.** [_proof.md](_proof.md) is a self-contained induction on
word length (V1), one-block transport algebra (V2)-(V4), and the
concatenation argument for the realizer, using only the affine window
forms of [[theory/spine_potential/L26_schema_v1_reduction/_index|L26]]
((B1)/(B2), proved there). `evidence/main.py` verifies (V1) by raw
enumeration over a word
battery including cousin maps, (V2)/(V3) on engineered pairs, the
grounding facts, the realizer against the exact entry/exit formulas on
four demo constructions including a schedule-boundary edge case, and
mutation falsifiability of both checkers.

**Standing.** Stage 1 (fixed word) is proved by the self-contained argument in
[_proof.md](_proof.md); stage 2 (mixed words) is open, held by the
[[research/spine_potential/entry_sequence_realizer_l93/doors/mixed_word_stage_two/_index|mixed_word_stage_two]]
door. The family-line recurrence question downstream of the dual contract is
open on its deep-cofinal germ-(-1) face, held by the
[[research/spine_potential/entry_sequence_realizer_l93/doors/family_entry_recurrence/_index|family_entry_recurrence]]
door. Author-recorded at tier 0. An independent fresh-context refutation
review -- (V1) exhaustion over a 127-word battery on the Syracuse map plus
108 words on each of the cousin maps (3,-1), (5,1), (3,5), (7,3), with 4-lift
residue determination; engineered pairs stressing (V2), (V3), and (V4); a
realizer replay on the review's own word V = (1, 1, 2) at its own depths
(3, 5, 8, 13) including the sigma-divisible schedule boundary, the class
pinned with per-letter uniqueness to modulus 2^43; a self-designed
illegal-connector blindness control (a probe reading the connector letter
detects the exit break exactly where (V3) places it); generalized gap-word
connectors matching the single-letter construction; the L = 1 interface
tiling against
[[theory/spine_potential/L37_vt_transition_structure/_index|L37]] checked exactly; an
x_W grounding and sign audit; and three external evidence mutations, each
caught at exit 1 -- is described here as having failed to refute the claim
and as having confirmed that the dual contract reads existence-only; no
report, grade or verification record of that review is retained in this
repository, so it warrants no tier, and the claim stands as author-recorded
until a record is filed under `evidence/verify/`. The x_W sign
parenthetical is scoped exactly (negative exactly when b > 0; the sign is
not load-bearing) in the statement, conventions, and
[_proof.md](_proof.md), and the (V1) injectivity step is worded for general
subclass differences. No kernel formalization is named for this claim; no
Lean declaration for it exists in this tree, and no tier is asserted on any
such account.

**Area frame.** [[theory/spine_potential/_index|The spine_potential chapter
frames this claim as the family line's falsifier rig: the stage-1
realizer fixing what an impossibility mechanism against repeated
shadow entries is allowed to claim]].

## Roadmap

- [x] Stage 1 (fixed word) proved by the self-contained argument in
  [_proof.md](_proof.md); the machine legs are green and both checkers
  mutation-falsifiable.
- [ ] Tier 1: needs a record filed under `evidence/verify/` -- the subject
  revision and paths, an independent fresh-context reviewer's report with
  its restatement, attacks and verdict, and a grade by a grader distinct
  from author and reviewer; the review this card describes ((V1)
  exhaustion over word batteries on the Syracuse and four cousin maps,
  engineered transport pairs, a realizer replay with a blindness control)
  left none.
- [x] The stage-1 refutation route is walled -- the brick is a theorem
  ([[research/spine_potential/entry_sequence_realizer_l93/doors/refute_stage_one_exactness/_index|refute_stage_one_exactness]]).
- [ ] Stage 2, mixed word sequences: cross-word phase compatibility at handoff
  --
  [[research/spine_potential/entry_sequence_realizer_l93/doors/mixed_word_stage_two/_index|mixed_word_stage_two]]
  (dormant).
- [ ] The family-line entry-sequence recurrence program on its deep-cofinal
  germ-(-1) face --
  [[research/spine_potential/entry_sequence_realizer_l93/doors/family_entry_recurrence/_index|family_entry_recurrence]]
  (open).

**Next:**

1. Push the family_entry_recurrence door: run the one unrun weld it
   names -- the finite-cascade guard against this line's episode
   ledger -- on the deep-cofinal germ-(-1) face.
2. Take up stage 2 at the handoff boundary the dual contract exposes:
   a sound obstruction must read value growth, cross-word handoff, or
   the infinite horizon, and mixed words are where handoff structure
   first binds.

## Research

Approaches and exploratory work concerning L93 are collected in
[[research/spine_potential/entry_sequence_realizer_l93/_index|its research collection]].
