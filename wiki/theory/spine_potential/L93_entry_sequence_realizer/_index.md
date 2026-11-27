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
  evens, then v2(y - x) = e + min(A, B) exactly; (V4) conversely, with
  e the evens of x's first j blocks, v2(y - x) >= e + 1 forces y to
  copy x's j-block word. Realizer
  (stage 1, fixed word): for any expanding periodic word W with
  v-labels V = (v_1, ..., v_P), sigma = sum v_i (a^P > 2^sigma),
  periodic point x_W (odd 2-adic unit; for a > 0 negative exactly
  when b > 0, the sign not load-bearing), and
  ANY prescribed finite depths 0 <= d_1 < ... < d_N, the
  concatenated word U = V^{m_1} c V^{m_2} c ... c V^{m_N} with
  m_i = ceil(d_i/sigma) and connector c = v_1 + 1 is one nonempty
  class mod 2^{e(U)+1}, and EVERY positive odd n_0 in it enters the
  x_W-shadow at depth v2(x_{p_i} - x_W) >= m_i sigma + 1 > d_i at
  block p_i (interior entries exactly m_i sigma + v_1) with exits
  of depth exactly v_1 between entries -- consecutive re-entries
  at any finite schedule, genuine (the exit depth below every
  threshold) when d_1 > v_1; all data -- the class by its residue
  and modulus, n_0, the block indexes and the certified depth
  values (m_i sigma + v_1 at interior entries, v_1 at exits, the
  bound m_N sigma + 1 at the last entry) -- explicit integers
  computed exactly; the measured last-entry depth is finite unless
  x_{p_N} = x_W, in which case the orbit has landed on the periodic
  point and follows W forever; n_0 positive, and for a > 0,
  a + b > 0 every orbit value a positive integer. Dual contract:
  finite symbolic chaining is
  UNOBSTRUCTED (no impossibility claim may bar it; a sound
  obstruction must read value growth, cross-word handoff, or the
  infinite horizon); infinite generalized schedules pin unique
  2-adic limits whose INTEGRALITY question is one-directionally
  linked to divergence (existence side only; nothing is claimed
  from nonexistence). Stage 2 (mixed words) open [map: Syr]
status: proved
tier: 1
lean: Collatz.L93.claim
depends_on: []
created: 2026-07-23T12:30:00Z
updated: 2026-11-11T19:08:04Z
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
in between (for schedules starting above v_1). Consequently finite symbolic
chaining is unobstructed: any sound mechanism against
divergence-by-recurrent-deep-entry must read something the finite realizer
does not fix -- value growth along the orbit, cross-word handoff structure, or
the infinite horizon. The
[[research/spine_potential/entry_sequence_realizer_l93/doors/family_entry_recurrence/_index|family_entry_recurrence]]
door holds the open program that takes up exactly that boundary. Lemma V (V1)
is classical in its positive-integer (3, 1) case: read through the shortcut-map
parity vector (1 0^{u_1-1} ... 1 0^{u_L-1} 1) of length e(u) + 1, it is
[[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras's (1976)
Theorem 1.2 with Corollary 1.3 -- attribution only]], and on the positive
integers prime to 6, one class mod 6 at a time, it is the single-progression
case d = 2 of
[[../library/kontorovich_sinai_2002_structure_theorem_dgh_maps/_index|Kontorovich
and Sinai's (2002) Structure Theorem 1.2 -- attribution only]]. Both sources are
read at claims checked; the induction in [_proof.md](_proof.md) re-derives (V1)
for every odd (a, b), over the odd integers and the odd 2-adic integers, and
consumes nothing from either.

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
2-adic unit (rho = b(a^{P-1} + even) is odd) -- for a > 0 negative exactly
when b > 0, since rho = b (a^{P-1} + a^{P-2} 2^{v_1} + ... + 2^{sigma - v_P})
then shares b's sign while the expanding denominator is negative
(Syr_{3,-1} with V = (1) gives x_W = +1); for a < 0 that sum can be
negative and b does not fix the sign (Syr_{-3,1} with V = (1, 2),
expanding since 9 > 8, gives x_W = +1 with b > 0). Only the unit property
is load-bearing: for odd n the entry depth
v2(n - x_W) := v2(n den(x_W) - num(x_W)) is well-defined and sign-blind.
Here v2(0) = +infinity. x_W's own exact v-word is V repeated: its first
block valuation is exactly v_1 since a x_W + b = b 2^{v_1} u/(2^sigma - a^P)
with u odd, and shift invariance of the periodic point handles every later
block. "n's orbit realizes u exactly" means v(x_j) = u_{j+1} for the first |u|
blocks. For |a| >= 3, for every odd r and k >= 1 some expanding word has
x_W = r (mod 2^k): take the first blocks of the v-word of a member of the
class, with at least k - 1 evens, and append letters 1 until a^P > 2^sigma
(existence context only, not load-bearing here).

**The infinite boundary, stated exactly.** Between consecutive V-runs the
connector may be ANY finite valuation gap word, not just the single letter
c -- by (V1) every such U is still exactly one nonempty class, so the
class structure and the entry bounds >= m_i sigma + 1 > d_i run verbatim,
and the exactness clauses (interior entries exactly m_i sigma + v_1, exits
exactly v_1) run verbatim when the gap word's first letter exceeds v_1, as
c = v_1 + 1 does, and fail when it equals v_1 (on Syr_{3,1} with
V = (1, 2), m = (2, 3) and the gap (1, 1) the first entry has depth 8, not
7, and the exit depth 2, not 1). When the first letter is g < v_1, the entry
is exactly m_i sigma + g and the exit exactly g, so exactness fails there
too. For an infinite generalized schedule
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
concatenation argument for the realizer; the affine window form of the odd
iterates on an exact class that (V1)'s step uses is derived there for
general odd (a, b), and is
[[theory/spine_potential/L26_schema_v1_reduction/_index|L26's (B2), stated
and proved there for (3, 1)]]. `evidence/main.py` verifies (V1) by raw
enumeration over a word
battery including cousin maps, (V2)/(V3) on engineered pairs, the
grounding facts, the realizer against the exact entry/exit formulas on
four demo constructions including a schedule-boundary edge case, and a
mutation self-test of the realizer checker (the broken connector c = v_1
must destroy the certified exits); the companion leg on the divergence
formula can fail only when the (V3) check fails too and is decoration
(Finding 7 of `refutation_review_3/`, Finding F9 of `refutation_review_4/`).

**Standing.** Stage 1 (fixed word) is proved by the self-contained argument in
[_proof.md](_proof.md); stage 2 (mixed words) is open, held by the
[[research/spine_potential/entry_sequence_realizer_l93/doors/mixed_word_stage_two/_index|mixed_word_stage_two]]
door. The family-line recurrence question downstream of the dual contract is
open on its deep-cofinal germ-(-1) face, held by the
[[research/spine_potential/entry_sequence_realizer_l93/doors/family_entry_recurrence/_index|family_entry_recurrence]]
door. L93 stands at tier 1 on the acceptance at
[[theory/spine_potential/L93_entry_sequence_realizer/evidence/verify/refutation_review_4/grade|`evidence/verify/refutation_review_4/grade.md`]],
a **PASS** grade by a fresh-context grader (Claude Opus 5.5) on the
refutation-charge whole-claim review at
[[theory/spine_potential/L93_entry_sequence_realizer/evidence/verify/refutation_review_4/report|`evidence/verify/refutation_review_4/report.md`]]
by a fresh-context reviewer (Claude Opus 5.5), verdict **refutation-failed**;
the grade is the acceptance, and the card asserts no tier of its own. The
subject is the `statement:` field, the three body paragraphs (Conventions; the
infinite boundary; Scope honesty), [_proof.md](_proof.md), `evidence/_index.md`
through its rerun sentence, `evidence/main.py` with the shared
`tools/core/harness.py` it imports, and the statement fields and ledger rows of
L26, L37 and L62, as frozen at 2026-11-11T00:49:26Z and preserved at
`evidence/assets/frozen_subject_3/`. The scope is the whole claim: Lemma V
(V1)-(V4), the stage-1 realizer with every side clause, the dual contract and
the stage-2 tag, with the proof and the evidence program. The record page,
[[theory/spine_potential/L93_entry_sequence_realizer/evidence/verify/refutation_review_4/_index|evidence/verify/refutation_review_4/]],
gives the attacks, the findings with the grade's rulings, the independence
record (no exposure), the dependency rows and the reruns.

The acceptance reads the dual contract as the grade's condition C1 states it:
"INTEGRALITY question is one-directionally linked to divergence" is accepted
only in the infinite-boundary paragraph's exact sense, that a positive integer
in an intersection is an orbit with unbounded re-entry depth at x_W. The
stronger reading, that a positive integral limit has a divergent orbit, is not
accepted and is false for generalized schedules (the review's Finding F1): on
Syr_{3,-1} with V = (1), x_W = 1, the generalized schedule d_i = i with gap
word (1) has n_infty = 1, whose orbit is the fixed point 1; with V = (1, 2) and
gap word V, n_infty = x_W = 5, on the cycle 5 -> 7 -> 5. The reviewer's
proposition that an integral limit of a stage-1 schedule has |x_k| -> infinity
is not part of L93 and has no tier. The `statement:` field stays as reviewed
(condition C2): rewording "divergence" (F1) or defining v(n) = v2(an + b) in
the field (F6) would make a new frozen subject that needs a fresh blind
review, and both stay on the Roadmap. The review's Finding F2: at d_1 = 0,
m_1 = 0 and p_1 = q_1 = 0, so the reviewed proof's ordering sentence
"p_i < q_i < p_{i+1} = q_i + 1" is false at i = 1 (on Syr_{3,1} with
V = (1, 2) and d = (0, 5), the class 505 mod 512 has entries of depth 1 and 7
and an exit of depth 1); no step uses it, and correction (i) below corrects
it.

The current text differs from the reviewed text in exactly three places, each a
correction outside the `statement:` field made exactly as the grade's section 10
words it: (i) correction R1 (Finding F2): [_proof.md](_proof.md)'s "Ordering:
p_i < q_i < p_{i+1} = q_i + 1." reads "Ordering: p_i <= q_i < p_{i+1} = q_i + 1,
with p_1 = q_1 exactly when d_1 = 0."; (ii) correction R2 (Findings F4 and G2):
the Conventions paragraph's last sentence, "For |a| >= 3, expanding words exist
inside every residue class (supplied by L62's word constructions; existence
context only, not load-bearing here).", reads "For |a| >= 3, for every odd r and
k >= 1 some expanding word has x_W = r (mod 2^k): take the first blocks of the
v-word of a member of the class, with at least k - 1 evens, and append letters 1
until a^P > 2^sigma (existence context only, not load-bearing here)."; (iii)
correction R3 (Finding F5): the infinite-boundary paragraph gains, after "and
the exit depth 2, not 1).", the sentence "When the first letter is g < v_1, the
entry is exactly m_i sigma + g and the exit exactly g, so exactness fails there
too." The lines around each are re-wrapped, words otherwise unchanged. Under
`docs/verification.md` "Grading and claim standing" a correction confined to
reviewed bytes outside the `statement:` field, made exactly as the grade
specifies and disclosed here, leaves the acceptance in force. The `statement:`
field, the Scope paragraph and `evidence/main.py` are the reviewed bytes. The
grade's optional correction R4 to `evidence/main.py`'s docstring (Finding F8) is
a program change; it is not made here and stays open on the Roadmap. For the
Scope sentence's "the evidence tables report exact values as data" (Finding F7),
the grade has the integrator check whether any committed evidence prints such
tables: `evidence/main.py` prints only check lines and a summary line, but the
review records under `evidence/verify/` print exact realized-orbit values run by
run (`refutation_review/attacks.out` leg [D],
`refutation_review/grader_check.out` leg [4]), so the sentence needs no
correction.

No ledger row is consumed (the report's part (e); the grade's section 8): the
proof derives inline the affine window form it attributes to
[[theory/spine_potential/L26_schema_v1_reduction/_index|L26]]'s (B2), so L26
is attribution only; L37 is context and comparison; L62 is cited only in the
reviewed Conventions sentence, which correction R2 replaces, so the current
text does not cite it. L26 reads proved, tier 1, and L37 and L62 proved,
tier 0, with no stale mark, in the frozen ledger, at the reviewer's and the
grader's live readings (2026-11-11T01:25:58Z and 2026-11-11T01:59:12Z) and at
the record's filing; no premise promotion order applies. Consumers: nothing was
refuted, so [[theory/spine_potential/L112_germ_channel_lockin/_index|L112]]
(the one `depends_on` dependent, consuming Lemma V (V1)-(V3) and the grounding
fact that x_W is an odd 2-adic unit with exact v-word V repeated), L329 and
L335 (context citations of Lemma V, L329 also of the realizer and the dual
contract) and L379 (a comparison citation of (V1)) need no stale mark. The
declaration named in the `lean:` field, `Collatz.L93.claim`, exists in the
Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide). No `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are retained,
so the tier stays at 1, resting on the `refutation_review_4/` acceptance
above.

The three earlier records under `evidence/verify/` examined earlier statement
wording and are not reviews of this statement; each record's page names its
subject, verdict, grade, findings and the repairs made after it.
[[theory/spine_potential/L93_entry_sequence_realizer/evidence/verify/refutation_review/_index|evidence/verify/refutation_review/]]
examined the text as of 2026-09-18T14:25:53Z: verdict **refuted-as-stated** on
two side clauses (the x_W sign remark, false for a < 0, and orbit positivity,
false unless a > 0 and a + b > 0), with Lemma V and every depth clause
surviving; grade **PASS**, no tier asserted.
[[theory/spine_potential/L93_entry_sequence_realizer/evidence/verify/refutation_review_2/_index|evidence/verify/refutation_review_2/]]
examined the repaired text as of 2026-09-18T23:06:10Z: the verdict as
written, **refutation-failed**, with its Finding 1 deferred to the grader;
grade **FAIL** on the verdict category only, the explicitness side clause
ruled **refuted-as-stated** (the last-entry depth can be v2(0)); no tier
asserted.
[[theory/spine_potential/L93_entry_sequence_realizer/evidence/verify/refutation_review_3/_index|evidence/verify/refutation_review_3/]]
examined the text as of 2026-09-19T02:44:11Z: verdict **refutation-failed**;
grade **PASS**, with tier 1 asserted for that text. Each of these texts differs
from the next in its `statement:` field, so each later text is a new frozen
subject; the text as of 2026-09-19T02:44:11Z differs from the one
`refutation_review_4/` reviewed in the depth domain 0 <= d_1 < ... < d_N and
(V4)'s definition of e as the evens of x's first j blocks, which repair that
review's Findings 1 and 10.

**Area frame.** [[theory/spine_potential/_index|The spine_potential chapter
places the stage-1 entry-sequence realizer in its entry-sequence family
line: the machinery of the one direction the impossibility theorems leave
live, a mechanism tracking the orbit's actual entry sequence]].

## Roadmap

- [x] Stage 1 (fixed word) proved by the self-contained argument in
  [_proof.md](_proof.md); the machine legs are green, and the realizer
  checker is mutation-falsifiable (the divergence checker's mutation leg is
  decoration, an open item below).
- [x] A fresh blind refutation-charge review of the statement as it stood on
  2026-11-11T00:49:26Z (the depth domain 0 <= d_1 < ... < d_N and (V4)'s e
  defined as the evens of x's first j blocks), under the verification
  contract, filed under `evidence/verify/refutation_review_4/` with its
  subject preserved at `evidence/assets/frozen_subject_3/`: the report
  (subject date 2026-11-11T00:49:26Z, paths, scope, independence section,
  parts (a)-(e)) with verdict refutation-failed and ten findings, none a
  counterexample; a distinct grader's grade PASS, the tier-1 acceptance under
  conditions C1 to C3, with optional corrections R1 to R4, of which R1 to R3
  are made; an earlier VOID grade of the same record, made before its report
  was filed; and the reviewer's `independent_check.py`, `negative_controls.py`
  and `author_mutation_probe.py` and the grader's `math_check.py`,
  `math_check_controls.py`, `rerun_reviewer.py` and commission-time
  `commission_check.py`, retained with their outputs.
- [x] Earlier reviews of earlier texts. A fresh blind refutation-charge review
  of the statement as it stood on 2026-09-19T02:44:11Z, which granted tier 1
  for that text (the explicitness clause restricted to the certified depth
  values, with the measured last-entry depth finite unless x_{p_N} = x_W, and
  the Conventions' v2(0) = +infinity, from the repair at the landing of
  2026-09-19T02:44:11Z; the sign remark restricted to a > 0, the d_1 > v_1
  qualifier on genuine re-entries and orbit positivity for a > 0 and a + b > 0,
  from the earlier repair), under the verification contract, filed under
  `evidence/verify/refutation_review_3/`: the report (subject date
  2026-09-19T02:44:11Z, paths, scope, twenty-one attacks, independence section,
  parts (a)-(e)) with verdict refutation-failed, and a distinct grader's grade
  PASS with tier 1 asserted; the reviewer's leg `independent_checks.py`, the six
  planted controls as diffs against the frozen evidence with their outputs (each
  caught, exit 1) and the grader's check `grader_check.py` retained, with the
  outputs captured at filing; it covers the text before the repair of its
  Findings 1 and 10, not the current text. The graded review of
  2026-09-18T23:06:10Z under `evidence/verify/refutation_review_2/` (verdict as
  written refutation-failed, Finding 1 deferred to the grader; grade FAIL on
  the verdict category only, the explicitness side clause ruled
  refuted-as-stated; no tier asserted) covers the text repaired after
  2026-09-18T14:25:53Z, and its grade "does not pre-accept that outcome,
  although the record supports it"; the earlier graded review of
  2026-09-18T14:25:53Z under `evidence/verify/refutation_review/` (verdict
  refuted-as-stated on two side clauses; grade PASS, no tier asserted) covers
  the text before that repair.
- [ ] The `evidence/main.py` docstring correction R4 of the
  `refutation_review_4/` grade (Finding F8): replace "(which never breaks the
  match, so no genuine exit occurs)" with "(the exit is then no longer exactly
  v_1: on V = (1, 2) the match breaks one block later, at exit depth 2)", and
  after "every word of length <= 3 over letters {1, 2, 3}" insert " (the first
  12 of these 39 under --quick)"; no check changes. A program change, not made;
  made exactly as the grade words it and disclosed in Standing, it leaves the
  acceptance in force.
- [x] The Scope sentence's "the evidence tables report exact values as data"
  (Finding F7 of `refutation_review_4/`), checked as the grade directs:
  `evidence/main.py` prints only check lines and a summary line, but the review
  records under `evidence/verify/` print exact realized-orbit values run by run
  (`refutation_review/attacks.out` leg [D], `refutation_review/grader_check.out`
  leg [4]), so committed evidence prints such tables and the sentence stands as
  reviewed.
- [ ] Items arising from the reviews' findings, not applied; an edit to a
  reviewed byte is disclosed in Standing when made, and an edit to the
  `statement:` field makes a new frozen subject that needs a fresh blind review
  (the `refutation_review_4/` grade's condition C2): whether to drop
  "expanding" from the realizer's hypotheses, which Lemma V, ENTRY, EXIT and
  the class structure never use (the theorem holds on Syr_{3,1} with
  V = (2, 2), d = (5, 9): entries [10, 15], exit [2]; 1840 non-expanding
  battery runs held as of 2026-09-18T23:06:10Z, and 3360 non-expanding runs in
  the `refutation_review_4/` grader's check) and which enters only the sign
  remark and the divergence gloss (Finding 6 of `refutation_review/`, Finding 4
  of `refutation_review_2/`; the `refutation_review_3/` report records it under
  its attack 5 as an extra hypothesis, not a defect; Finding F10 of
  `refutation_review_4/`, an observation); whether to give the dual contract's
  glosses a precise negation or state them as the tautology the
  infinite-boundary paragraph already carries, and whether to reword
  "divergence" in the `statement:` field as "unbounded re-entry depth at x_W"
  (Finding 7 of `refutation_review/`, Finding 8 of `refutation_review_2/`,
  Finding 3 of `refutation_review_3/`, whose witness -- on Syr_{3,-1} with
  V = (1), x_W = 1, and with V = (1, 2), x_W = 5, a generalized gap word's
  intersection is {x_W} and its orbit the cycle -- refutes only a stronger
  gloss the card does not state; Findings F1 and F3 of `refutation_review_4/`,
  the first with the same witnesses against the strong reading, which the
  acceptance does not cover, the second reading the obstruction list and the
  stage-2 tag as commentary); whether to define v(n) = v2(an + b) in the
  `statement:` field and state the partiality of Syr at n = -b/a on maps with
  a + b = 0 and similar (Finding 8 of `refutation_review/`, noted in the
  `refutation_review_3/` restatement, Finding F6 of `refutation_review_4/`; its
  sub-item to guard the evidence's `v2` against a zero argument was discharged
  by the `refutation_review_2/` grade's condition 3 repair); whether to
  declare L37 or leave it as undeclared context (Finding 3 of
  `refutation_review_2/`, which also named L62; part (e) of the
  `refutation_review_3/` and `refutation_review_4/` reports, which find no
  row consumed); the observation that the intra-run depth profile at blocks
  p_i + k, k not a multiple of P, is min(v_{k+1}, v_1) when v_{k+1} != v_1 and
  contradicts no clause (Finding 9 of `refutation_review_3/`, no defect); and
  the author evidence's coverage limits the reviews name (three maps, all with
  a > 0 and b in {1, -1}; the least positive member only; (V2)/(V3) and the
  realizer demos on (3, 1) only; no leg for a < 0 or the sign remark; a
  near-tautological mutation leg; Finding 7 of `refutation_review_2/`,
  Findings 7 and 8 of `refutation_review_3/`, Finding F9 of
  `refutation_review_4/`, whose grade requires no action). Sub-items
  discharged at filings: the docstring's item 1 reading as if the full word
  battery ran on the cousin maps (Finding 6 of `refutation_review_3/`), by that
  grade's condition 3, and the Conventions' "Expanding words exist inside
  every residue class" being false for |a| = 1 (Finding 4 of
  `refutation_review_3/`), by its condition 4, both at the filing of the
  `refutation_review_3/` record; and, at the filing of the
  `refutation_review_4/` record, by that grade's corrections, the proof's
  "p_i < q_i" at d_1 = 0 (Finding F2), by R1, the Conventions' side clause and
  its attribution to L62 (Findings F4 and G2), by R2, and the infinite-boundary
  paragraph's silence on a gap word whose first letter is below v_1 (Finding 5
  of `refutation_review_2/`, Finding 2 of `refutation_review_3/`, Finding F5
  of `refutation_review_4/`), by R3. None affects the verdict.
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
