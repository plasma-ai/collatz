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
  periodic point x_W (odd 2-adic unit; for a > 0 negative exactly
  when b > 0, the sign not load-bearing), and
  ANY prescribed finite depths d_1 < ... < d_N, the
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
depends_on: [L26]
created: 2026-07-23T12:30:00Z
updated: 2026-10-07T19:33:29Z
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
block. "n's orbit realizes u exactly" means v(x_j) = u_{j+1} for the first
|u| blocks. For |a| >= 3, expanding words exist inside every residue class
(supplied by L62's word constructions; existence context only, not
load-bearing here).

**The infinite boundary, stated exactly.** Between consecutive V-runs the
connector may be ANY finite valuation gap word, not just the single letter
c -- by (V1) every such U is still exactly one nonempty class, so the
class structure and the entry bounds >= m_i sigma + 1 > d_i run verbatim,
and the exactness clauses (interior entries exactly m_i sigma + v_1, exits
exactly v_1) run verbatim when the gap word's first letter exceeds v_1, as
c = v_1 + 1 does, and fail when it equals v_1 (on Syr_{3,1} with
V = (1, 2), m = (2, 3) and the gap (1, 1) the first entry has depth 8, not
7, and the exit depth 2, not 1). For an infinite generalized schedule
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
four demo constructions including a schedule-boundary edge case, and
mutation falsifiability of both checkers.

**Standing.** Stage 1 (fixed word) is proved by the self-contained argument in
[_proof.md](_proof.md); stage 2 (mixed words) is open, held by the
[[research/spine_potential/entry_sequence_realizer_l93/doors/mixed_word_stage_two/_index|mixed_word_stage_two]]
door. The family-line recurrence question downstream of the dual contract is
open on its deep-cofinal germ-(-1) face, held by the
[[research/spine_potential/entry_sequence_realizer_l93/doors/family_entry_recurrence/_index|family_entry_recurrence]]
door. Tier 1 on a filed record: the whole statement field, the three body
paragraphs (Conventions; the infinite boundary; Scope honesty),
[_proof.md](_proof.md), `evidence/_index.md` (outside its generated `verify/`
row and the sentence recounting the `refutation_review_2/` review, the
extraction's cut) and `evidence/main.py` as of 2026-09-19T02:44:11Z -- the text
repaired after the `refutation_review_2/` review -- survived an independent
fresh-context refutation-charge whole-claim review (reviewer: fresh-context
session, Claude Fable 5.1; `report.md`; twenty-one attacks and six planted
controls; verdict **refutation-failed**, written in full), graded **PASS** with
tier 1 asserted by a separately spawned fresh-context grader (Claude Fable 5.1;
`grade.md`), distinct from author and reviewer: "a PASS grade on a
refutation-charge whole-claim review whose verdict is refutation-failed is the
tier-1 acceptance. The card records tier 1 citing this grade and asserts none of
its own." The record -- report, grade, the reviewer's `independent_checks.py`
and `planted_controls.py`, the six controls as unified diffs against the frozen
`evidence/main.py` with their outputs, the grader's `grader_check.py`, and the
outputs captured at filing -- is retained under
[[theory/spine_potential/L93_entry_sequence_realizer/evidence/verify/refutation_review_3/_index|evidence/verify/refutation_review_3/]],
whose filing page names the subject by date and paths, the reviewer and the
grader by role and model, the grade's six conditions and how each is met, the
dependency rows as read and as live, the rerun line, interpreter and exit code
of each leg and control, the exposure disclosed (none) with the grader's ruling,
and the filing edits; this card records the tier citing that grade and report
and asserts none of its own, and the filing supplies none, the acceptance being
recorded at filing by the integrator, distinct from author, reviewer and grader.
The review, as the report reads: the (V1) induction step re-derived and the
closed-form class tested against brute force on 18 maps x 45 words (810 pairs,
including (3, -3), (3, 3), (7, -7), (1, +-1), (-1, +-1) and a < 0; the undefined
odd point never in a nonempty-word class); (V1) over Z_2 and x_W in its own V^m
class; (V2), (V3) on 480 random pairs on 8 maps plus 36 infinite-B pairs; (V4)
forcing on 500 pairs and 168 shadow-form checks; x_W's unit property,
periodicity, exact word V^3 and the rotation identity on 1845 (map, word) pairs
whether or not expanding; the sign sentence for a > 0; ENTRY, interior
exactness, EXIT, explicitness, last entry and positivity on 21642 (member,
clause) items over 16 maps x 12 words x 9 fixed schedules plus 200 random
schedules, six class members each including negative ones, with 13 realized
landings on (3, -1) and (3, -3) where the orbit follows W forever and every
earlier clause holds; blocks inside a run; d_1 <= v_1 schedules; the depth range
d_1 = 0 and non-integer depths; gap words, 1734 items, the card's example
reproduced exactly (entry 8, exit 2); the 2-adic nesting and the dual contract;
every leg of `main.py` read; both author modes rerun (`--quick` exit 0, first
line `V1 class battery: PASS (16 (3,1)-words + cousin words)`; full exit 0,
`43`; last line `L93 evidence: ALL CHECKS PASS`); six planted controls, each
exit 1; the dependency use; and the checklist sweep with the 2-adic conjugacy
item. The strongest attack aimed the exactness clauses at maps and words the
author's harness never touches (a < 0, a + b <= 0, v_1 >= 2, negative members,
boundary schedules) and failed because (V1) is a bijection count, (V3) a
one-line subtraction mod 2^{A+1} and (C5) the rotation identity, none reading
the sign of a or b, the size of a^P against 2^sigma or the integrality of x_W.
The grader checked the contract item by item, the extraction's fidelity against
the checkout of the repository as it stood on 2026-09-19T02:44:11Z and the
report against the excluded Standing and Roadmap (the content test), re-derived
by hand the (V1) induction step and (V3) at entry and exit, reran the author
evidence in place, the reviewer's leg and the six controls, and ran
`grader_check.py` by a third route -- complete residue sweeps on 528 (map, word)
pairs over 12 maps, 72 x_W congruence pairs, 459 (V2)/(V3) pairs including an
infinite B, 6555 (member, entry) items on 10 maps, the card's gap example, the
finding-2 example, both landing cases, and the
|a| = 1 and padded-construction checks -- agreeing with the reviewer's
severities finding by finding. Ten findings, none load-bearing and none a false
statement clause, recorded on the record page as the report numbers them: (1)
low, the depth domain unstated ("ANY prescribed finite depths" admits
nonpositive depths; for -sigma < d_i <= 0 every clause holds, for d_i <= -sigma
the word V^{m_i} has no meaning; "ill-formed, not false, on inputs that are not
depths"; a `statement:` field matter, on the Roadmap); (2) low, the
infinite-boundary sentence's case analysis covers g_1 > v_1 and g_1 = v_1 but
not g_1 < v_1 (on Syr_{3,1} with V = (2, 1), m = (2, 3) and the gap (1) the
first entry has depth 7 and the exit 1), nothing written false; (3) low,
"divergence" in the dual contract is a gloss whose exact reading, unbounded
re-entry depth, is true (on Syr_{3,-1} with V = (1), x_W = 1, and with V =
(1, 2), x_W = 5, a generalized gap word's intersection is {x_W} and its orbit
the cycle: integrality without divergence, refuting only a stronger gloss the
card does not state); (4) low, the Conventions' "Expanding words exist inside
every residue class" is false read map-generically for |a| = 1 and true for
|a| >= 3, existence context consumed by no step -- repaired by condition 4
(below); (5) low, L26's statement field is not consumed, the proof deriving
inline the affine window form it attributes to "L26's (B2)" (attribution, not a
load-bearing premise); (6) low, the evidence docstring's item 1 overstated the
cousin-map coverage against `leg_v1` -- repaired by condition 3 (below); (7)
low, the mutation leg (a) is decoration (after asserting
`v2(y - x) == e + min(A, B)` the check `!= e + max(A, B)` cannot fail), leg (b)
a genuine self-test, and the four legs each have failing inputs, so no demotion
follows; (8) low, the realizer legs are (3, 1)-only demonstrations, the proof,
not the harness, being the warrant, with the review's and the grader's batteries
now retained supplying the off-(3, 1) coverage; (9) an observation, no defect,
the intra-run depth profile at blocks p_i + k contradicts no clause; (10) low,
(V4)'s "e" in the statement field was last defined in (V3) and means the evens
of x's first j blocks, as the proof says. Two corrections outside the
`statement:` field, each required by a grade condition and made at this filing
exactly as its condition words it, are the places where the current text differs
from the reviewed text as of 2026-09-19T02:44:11Z: (i) `evidence/main.py`'s
docstring item 1 (condition 3), whose words "for the Syracuse map (3, 1) and --
map-genericity -- the cousin maps (3, -1) and (5, 1) --" read "for the Syracuse
map (3, 1), and -- map-genericity -- six short words (three under --quick) for
each cousin map (3, -1) and (5, 1) --", matching `leg_v1`; the rest of the
sentence is re-wrapped with words unchanged, one docstring line is added, no
code changed, and both modes rerun at this filing exit 0 printing the frozen
lines (disclosed also in `evidence/_index.md`); (ii) the Conventions paragraph's
last sentence (condition 4), which gains the prefix "For |a| >= 3, " with the
rest of the sentence unchanged apart from its first letter, "Expanding" written
"expanding" after the prefix -- a one-letter deviation from the condition's "the
rest of the sentence unchanged", made for the grammar of the sentence and
disclosed here -- and is re-wrapped, words unchanged. Under the rule of
`docs/verification.md` "Grading and claim standing", a correction confined to
reviewed bytes outside the `statement:` field, made exactly as the grade
specifies and disclosed on the card as the place where the current text differs
from the reviewed text, leaves the acceptance in force, while any change to the
`statement:` field would make a new frozen subject this record does not warrant.
The `statement:` field, [_proof.md](_proof.md), the infinite-boundary and Scope
paragraphs, `evidence/_index.md` outside its generated row and the disclosure
sentences beside its rerun line, and everything else the extraction conveyed are
byte-identical to their text of 2026-09-19T02:44:11Z; beyond the two
corrections, the `tier:` line (0 to 1), the `updated:` stamps, this Standing,
the Roadmap, the disclosure sentences of `evidence/_index.md` -- its earlier
sentence pinned by date ("`main.py` as of 2026-09-19 differs ..."), one sentence
added for condition 3, and its closing sentence now reading "Both changes are
disclosed", all in the tail after the rerun line that the extraction cut -- with
its generated `verify/` row, and the `evidence/verify/` pages, nothing else
changed (the diff of this folder against its text of 2026-09-19T02:44:11Z showed
exactly those at that filing). The optional addition condition 5 permits -- the
g_1 < v_1 case in the infinite-boundary paragraph (Finding 2) -- is not made and
stays on the Roadmap. The reviewer disclosed no exposure ("No excluded
communication reached this session and no search exposure occurred") and the
grader's content test found none ("Nothing in the report could only have come
from excluded material, and no attack's direction follows the earlier records
rather than the statement. Ruling: independence met; no exposure to rule on.").
L26, the one declared premise, read proved, tier 1, no stale mark as the record
read it as of 2026-09-19T02:44:11Z, as the grader read it in the live ledger
(then as of 2026-09-19T02:44:11Z) and in the live ledger at this landing
(`wiki/standing.md` as of 2026-09-19T03:36:12Z, the tip this filing builds
on, and as regenerated at this landing), the order L26 then L93; the grade is
written on that reading (its condition 2), so the sentence of
`docs/verification.md` "Grading and claim standing" applies in the
grade's own words: "Should L26 later fall to tier 0 for want of a record rather
than by refutation, the acceptance stays in force and the card discloses it; L26
is in any case not load-bearing for L93" -- the proof derives inline the affine
window form it attributes to L26's (B2) (Finding 5), and `depends_on` is
unchanged, the drop staying an open Roadmap item. L37 and L62 are context, cited
without declaration and consumed by no step, tier 0. Consumers: nothing was
refuted, so [[theory/spine_potential/L112_germ_channel_lockin/_index|L112]] (the
one `depends_on` dependent, consuming Lemma V (V1)-(V3) and x_W's unit property
and exact word), L329 and L335 (context citations of Lemma V's nonemptiness,
L329 also of the dual contract) need no stale mark (condition 6). The
declaration named in the `lean:` field, `Collatz.L93.claim`, exists in the
Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide). No `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are retained,
so the tier stays at 1 as recorded, resting on the `refutation_review_3/`
review and grade this card records.

The statement as it stood on 2026-09-18T14:25:53Z was **refuted-as-stated** on
two side clauses by an independent fresh-context refutation-charge whole-claim
review (reviewer: fresh-context session, Claude Fable 5.1; `report.md`), graded
**PASS** with no tier asserted by a separately spawned fresh-context grader
(Claude Fable 5.1; `grade.md`), distinct from author and reviewer; the record --
report, grade, the reviewer's attacks, probes and planted controls, the grader's
check, and the outputs captured at filing -- is retained under
[[theory/spine_potential/L93_entry_sequence_realizer/evidence/verify/refutation_review/_index|evidence/verify/refutation_review/]],
whose filing page names the subject by date and paths, the reviewer and the
grader by role and model, and the dependency rows as read and as live.
Refuted: the statement field's "negative exactly when b > 0", false for
a < 0 -- on Syr_{-3,1} with V = (1, 2) (expanding, 9 > 8) x_W = +1 with
b > 0, the cycle 1 -> -1 -> 1 having valuations (1, 2); the Conventions'
"rho shares b's sign" needs a > 0 -- and the proof page's theorem clause
"every orbit value is a positive integer" with its justification "Syr
preserves positivity on positive odd integers", false unless a > 0 and
a + b > 0 -- on Syr_{3,-7} with V = (1), d = (1, 2) the least positive member
n_0 = 3 of the class 3 mod 64 has window orbit 3, 1, -1, -5, -11, every
depth clause holding (entries 2 and 3 against thresholds 1 and 2, exit
1 = v_1) with x_{p_2} = -1. Survived: Lemma V (V1)-(V4) for all odd a, b
(including maps singular at some odd n), the one-nonempty-class structure
of U, ENTRY >= m_i sigma + 1 > d_i with interior exactness m_i sigma + v_1,
the conditional last-entry exactness, EXIT = v_1 exactly, the block indexes,
the explicit positive n_0, and the 2-adic-limit statements; the review's
closed-form class a^{-L}(2^e - rho_L) mod 2^{e+1} is an independent proof
of (V1), and its all-members replay found no member of any exact-U class
violating a depth clause on thirteen cases including negative a, b < -a and
non-expanding words. The grade's repairs are made at the landing of
2026-09-18T22:32:02Z, as a new revision and not as an edit of the reviewed
bytes, each exactly as its condition 2 specifies: the statement field differs
from the reviewed text as of 2026-09-18T14:25:53Z by exactly three edits -- the
sign remark restricted to a > 0 (the restriction branch of the condition);
"genuine consecutive re-entries at any finite schedule" qualified by d_1 > v_1,
genuine meaning the exit depth below every threshold (the review's Finding 3: on
Syr_{3,1} with V = (2, 1), d = (1, 2, 5) the exits [2, 2] are not below d_1 or
d_2 while the numerical clauses hold); and "all data explicit positive integers"
made unambiguous (the class, n_0, block indexes and depths explicit integers
computed exactly, n_0 positive, orbit values positive integers for a > 0 and
a + b > 0); the Conventions paragraph restricts its sign sentence to a > 0
with the (-3, 1) witness, and the infinite-boundary paragraph's "runs
verbatim" is qualified to the class structure and the >= bounds, the
exactness clauses running verbatim when the gap word's first letter
exceeds v_1 and failing when it equals v_1 (Finding 4: the gap (1, 1) on
Syr_{3,1} with V = (1, 2), m = (2, 3) gives first entry 8, not 7, and exit
2, not 1); [_proof.md](_proof.md) differs from the reviewed text by exactly
the theorem's sign remark and its EXPLICITNESS clause and positivity
sentence restricted likewise, the affine window form of (V1)'s induction
step derived inline for general odd (a, b) with
[[theory/spine_potential/L26_schema_v1_reduction/_index|L26]]'s (B2) cited
as its (3, 1) instance (Finding 5: L26's statement field states no affine
form, and its (B2) is written for 3^L n + rho), and the closing Remark
reconciled; `evidence/_index.md` and `evidence/main.py` were the reviewed
bytes at that filing. Under the frozen-statement rule
(`docs/verification.md`, Grading and claim standing) this card stayed
author-recorded pending a fresh blind refutation-charge review of the
repaired statement, its Roadmap's tier-1 item, now the `refutation_review_2/`
review below, which left it author-recorded; the reviewer's closing sentence
that such a statement "would be refutation-failed" is on the record and, as the
grade says, not pre-accepted; this card asserts no tier of its own. Findings
6 to 8 (informational: "expanding" is idle for Lemma V and the realizer; the
dual-contract glosses have no precise negation, and a stronger reading of
"one-directionally linked to divergence" would be false on admitted maps,
x_W = 35 on Syr_{3,-7} with V = (1, 2) being a positive-integer 2-cycle of
infinite depth; Syr is undefined at n = -b/a on maps with a + b = 0 and
similar, a partiality the statement does not mention) stand as findings on
the record page and as an open Roadmap item. L26, the one declared premise,
stood at tier 1 with no stale mark as of 2026-09-18T14:25:53Z and at the landing
of 2026-09-18T22:32:02Z; the review consumed it only for a fact it re-derived,
and the derivation now inline leaves the row idle for validity (`depends_on` is
unchanged here).
L37 is cited as terminology in the Remark and the Scope paragraph, tier 0,
not consumed and not declared; L62 is existence context. Consumers were
reassessed at the landing of 2026-09-18T22:32:02Z as the grade's condition 5
directs, from the statement and proof sites as well as `depends_on`:
[[theory/spine_potential/L112_germ_channel_lockin/_index|L112]] (the one
`depends_on` dependent) consumes Lemma V (V1)-(V3) and the grounding fact
that x_W is an odd 2-adic unit with exact v-word V repeated, both surviving;
L329 cites Lemma V's nonemptiness and the dual contract, and L335 Lemma V's
nonemptiness, each as context, and neither consumes anything; no consumer
reads the sign remark or the orbit-positivity clause, so no stale mark is
warranted. An earlier review described on this card through 2026-09-18T14:25:53Z
(a (V1) battery on the Syracuse map and four cousin maps, all with a > 0;
engineered transport pairs; a realizer replay on V = (1, 1, 2) with a
blindness control; an x_W sign audit on positive-a maps only) left no
retained record and conferred no tier; the text it described is part of
what this record reviewed, and its sign audit could not see the a < 0
failure. The Lean declaration named in the `lean:` field is described in
Standing above, and no tier is asserted on its account.

The statement as it stood on 2026-09-18T23:06:10Z -- the text repaired after
2026-09-18T14:25:53Z, unchanged between the two revisions apart from that repair
-- was reviewed afresh by an independent fresh-context refutation-charge
whole-claim review (reviewer: fresh-context session, Claude Fable 5.1;
`report.md`) whose verdict as written is **refutation-failed**, with Finding 1
filed as a real minor defect and its reading deferred to the grader; the review
was graded **FAIL** on the verdict category only (the report is not void) by a
separately spawned fresh-context grader (Claude Fable 5.1; `grade.md`), distinct
from author and reviewer, who ruled the explicitness side clause -- the
statement's "all data -- the class by its residue and modulus, n_0, the block
indexes and the depths -- explicit integers computed exactly" --
**refuted-as-stated** by the witnesses Syr_{3,-1}, V = (1), d = (3,), n_0 = 1
(n_0 = x_W; the exact-U class 1 mod 16; a + b = 2 > 0, inside the positivity
regime; x_{p_1} - x_W = 0) and Syr_{3,-3}, V = (2, 1), d = (2, 3), n_0 = 53
(class 53 mod 1024; orbit 53, 39, 57, 21, 15 with valuations 2, 1, 3, 2, 1;
interior entry depth 5 = m_1 sigma + v_1 and exit depth 2 = v_1, both exact as
claimed; x_{p_2} = 21 = x_W, the last entry of depth v2(0)): under the
statement's own hypotheses the last-entry depth v2(x_{p_N} - x_W) can be v2(0),
which the corpus treats as infinite and not an integer; no tier asserted.
Survived, in the grade's words: Lemma V, the class structure, every entry bound,
interior exactness, exit exactness, the ordering, positivity for a > 0, a + b >
0 and the dual-contract sentences; the review's closed-form class a^{-L}(2^e -
rho_L) mod 2^{e+1} and its 5280-run all-members realizer battery (11 maps; 1840
runs with non-expanding V, 1440 with a < 0) are on the record as an independent
confirmation of the surviving clauses, and the Conventions' "the entry depth ...
is well-defined and sign-blind" was ruled not disproved (it claims
well-definedness, not finiteness; v2(0) = +infinity is the standard value). The
record -- report, grade, the reviewer's leg and two witness scripts, the five
planted controls as diffs against the frozen `evidence/main.py` with the
reviewer's logs, the grader's check, and the outputs captured at filing -- is
retained under
[[theory/spine_potential/L93_entry_sequence_realizer/evidence/verify/refutation_review_2/_index|evidence/verify/refutation_review_2/]],
whose filing page names the subject by date and paths, the reviewer and the
grader by role and model, and the dependency rows as read and as live. The
grade's condition 3 repairs are made at the landing of 2026-09-19T02:44:11Z as a
new revision, not as an edit of the reviewed bytes, each exactly as the
condition specifies; the text as of 2026-09-19T02:44:11Z differs from the
reviewed text as of 2026-09-18T23:06:10Z in these four places, in one disclosure
sentence added to `evidence/_index.md` beside its rerun line, and -- beyond the
`updated:` stamps and this Standing, the Roadmap and the `evidence/verify/`
pages, none of which the extraction conveyed -- nowhere else.
The statement field differs by exactly one edit, its explicitness clause:
before, "all data -- the class by its residue and modulus, n_0, the block
indexes and the depths -- explicit integers computed exactly, n_0 positive, and
for a > 0, a + b > 0 every orbit value a positive integer"; after, "all data --
the class by its residue and modulus, n_0, the block indexes and the certified
depth values (m_i sigma + v_1 at interior entries, v_1 at exits, the bound m_N
sigma + 1 at the last entry) -- explicit integers computed exactly; the measured
last-entry depth is finite unless x_{p_N} = x_W, in which case the orbit has
landed on the periodic point and follows W forever; n_0 positive, and for a > 0,
a + b > 0 every orbit value a positive integer" (the grade's words; m_i, m_N,
sigma, v_1, x_{p_N}, x_W and W are the statement's own symbols).
[_proof.md](_proof.md) differs by exactly the theorem's (EXPLICITNESS) clause:
"the class, all block indexes p_i, q_i, and all depths are computed by exact
integer arithmetic" reads "the class, all block indexes p_i, q_i, and the
certified depth values (m_i sigma + v_1 at interior entries, v_1 at exits, the
bound m_N sigma + 1 at the last entry) are computed by exact integer arithmetic;
the measured last-entry depth v2(x_{p_N} - x_W) is finite unless x_{p_N} = x_W,
in which case the orbit has landed on the periodic point and follows W forever".
The Conventions paragraph differs by the added sentence "Here v2(0) =
+infinity." after its depth definition (the sentences after it re-wrapped, words
unchanged). `evidence/main.py` differs by exactly the zero guard on `v2`: after
its docstring, `if n == 0:` raising `ValueError('v2(0) is undefined (the
valuation is infinite).')`, the words of `tools/core/dyadic.py`, in place of
looping forever on a zero argument (disclosed also in `evidence/_index.md`);
both modes rerun at the landing of 2026-09-19T02:44:11Z exit 0 with the last
line `L93 evidence: ALL CHECKS PASS`, printing what the frozen file printed.
Under the frozen-statement rule (`docs/verification.md`, Grading and claim
standing) the repaired statement is a new frozen subject that this record does
not warrant at any tier (Lemma V and every load-bearing realizer clause survived
it). The tier-1 acceptance of the repaired statement is the fresh blind
refutation-charge review filed as the `refutation_review_3/` record above, whose
grader's PASS accepts the statement as of 2026-09-19T02:44:11Z; the
`refutation_review_2/` grade "does not pre-accept that outcome, although the
record supports it". Findings 2 to 8 (informational or low, none load-bearing:
L26 attribution only; L37 and L62 undeclared and unconsumed; "expanding" idle
for the depth clauses; the gap-word paragraph silent on a first letter below
v_1; the depth range not pinned to non-negative integers; evidence coverage
limited to (3, 1), the least member and a > 0; the dual-contract glosses without
a precise negation) stand on the record page and fold into the Roadmap's
findings item; its sub-item to guard the evidence's `v2` against a zero argument
is discharged by the repair. L26, the one declared premise, stood at proved,
tier 1, no stale mark as of 2026-09-18T23:06:10Z, in the live ledger the grader
read as of 2026-09-19T00:15:11Z, and at the landing of 2026-09-19T02:44:11Z; the
review consumed it only for a fact the proof derives inline (attribution;
`depends_on` is unchanged here, the grade's condition 6 leaving the drop to the
open Roadmap item). L37 and L62 are context, cited without declaration and
consumed by no step. Consumers were re-confirmed at the landing of
2026-09-19T02:44:11Z from the statement and proof sites as well as `depends_on`
(condition 5): [[theory/spine_potential/L112_germ_channel_lockin/_index|L112]]
(the one `depends_on` dependent) consumes Lemma V (V1)-(V3) and the grounding
fact that x_W is an odd 2-adic unit with exact v-word V repeated, both
surviving; L329 cites Lemma V's nonemptiness and the dual contract, and L335
Lemma V's nonemptiness, each as context; no consumer reads the explicitness
clause, no consumer states this claim at a tier other than 0, and no stale mark
is warranted. The reviewer disclosed that L37's and L62's statement fields
reached it as assignment text marked undeclared; the grader ruled that the
contract allows the assignment to carry claim statements and that independence
is met.

**Area frame.** [[theory/spine_potential/_index|The spine_potential chapter
places the stage-1 entry-sequence realizer in its entry-sequence family
line: the machinery of the one direction the impossibility theorems leave
live, a mechanism tracking the orbit's actual entry sequence]].

## Roadmap

- [x] Stage 1 (fixed word) proved by the self-contained argument in
  [_proof.md](_proof.md); the machine legs are green and both checkers
  mutation-falsifiable.
- [x] Tier 1: a fresh blind refutation-charge review of the statement as it now
  stands (the explicitness clause restricted to the certified depth values, with
  the measured last-entry depth finite unless x_{p_N} = x_W, and the
  Conventions' v2(0) = +infinity, from the repair at the landing of
  2026-09-19T02:44:11Z; the sign remark restricted to a > 0, the d_1 > v_1
  qualifier on genuine re-entries and orbit positivity for a > 0 and a + b > 0,
  from the earlier repair), under the verification contract, filed under
  `evidence/verify/refutation_review_3/`: the report (subject date
  2026-09-19T02:44:11Z, paths, scope, twenty-one attacks, independence section,
  parts (a)-(e)) with verdict refutation-failed, and a distinct grader's grade
  PASS with tier 1 asserted; the reviewer's leg `independent_checks.py`, the six
  planted controls as diffs against the frozen evidence with their outputs (each
  caught, exit 1) and the grader's check `grader_check.py` retained, with the
  outputs captured at filing. The graded review of 2026-09-18T23:06:10Z under
  `evidence/verify/refutation_review_2/` (verdict as written
  refutation-failed, Finding 1 deferred to the grader; grade FAIL on the verdict
  category only, the explicitness side clause ruled refuted-as-stated; no tier
  asserted) covers the text repaired after 2026-09-18T14:25:53Z, not the current
  text, and its grade "does not pre-accept that outcome, although the record
  supports it"; the earlier graded review of 2026-09-18T14:25:53Z under
  `evidence/verify/refutation_review/` (verdict refuted-as-stated on
  two side clauses; grade PASS, no tier asserted) covers the text before that
  repair.
- [ ] Items arising from the reviews' findings, not applied; an edit to a
  reviewed byte is disclosed in Standing when made: whether to drop "expanding"
  from the realizer's hypotheses, which Lemma V, ENTRY, EXIT and the class
  structure never use (the theorem holds on Syr_{3,1} with V = (2, 2), d =
  (5, 9): entries [10, 15], exit [2]; 1840 non-expanding battery runs held as of
  2026-09-18T23:06:10Z) and which enters only the sign remark and the divergence
  gloss (Finding 6 of `refutation_review/`, Finding 4 of `refutation_review_2/`;
  the `refutation_review_3/` report records it under its attack 5 as an extra
  hypothesis, not a defect); whether to give the dual contract's glosses a
  precise negation or state them as the tautology the infinite-boundary
  paragraph already carries (Finding 7 of `refutation_review/`, Finding 8 of
  `refutation_review_2/`, Finding 3 of `refutation_review_3/`, whose witness
  -- on Syr_{3,-1} with V = (1), x_W = 1, and with V = (1, 2), x_W = 5, a
  generalized gap word's intersection is {x_W} and its orbit the cycle --
  refutes only a stronger gloss the card does not state); whether to state the
  partiality of Syr at n = -b/a on maps with a + b = 0 and similar (Finding 8 of
  `refutation_review/`, noted in the `refutation_review_3/` restatement; its
  sub-item to guard the evidence's `v2` against a zero argument was discharged
  by the `refutation_review_2/` grade's condition 3 repair); whether to drop L26
  from `depends_on` now that the affine window form is derived inline (Finding 5
  of `refutation_review/`, Finding 2 of `refutation_review_2/`, Finding 5 of
  `refutation_review_3/`; the `refutation_review_2/` grade's condition 6
  permits either); whether to declare L37 and L62 or leave them as undeclared
  context (Finding 3 of `refutation_review_2/`; the `refutation_review_3/`
  report's part (e)); whether to state in the infinite-boundary paragraph that a
  gap word whose first letter g_1 is below v_1 also breaks the exactness
  clauses, the entry depth being m_i sigma + g_1 and the exit depth g_1 (Finding
  5 of `refutation_review_2/`, Finding 2 of `refutation_review_3/`; the
  `refutation_review_3/` grade's condition 5 permits the addition as a
  non-statement correction, disclosed in Standing if made, and
  does not require it); whether to pin the depths d_i to non-negative integers,
  d_1 = 0 giving m_1 = 0 and p_1 = q_1 (Finding 6 of `refutation_review_2/`,
  Finding 1 of `refutation_review_3/`: for d_i <= -sigma the word V^{m_i} has no
  meaning; a `statement:` field edit, which makes a new frozen subject); whether
  to define (V4)'s "e" in the statement field, last defined in (V3), as the
  evens of x's first j blocks (Finding 10 of `refutation_review_3/`; likewise a
  `statement:` field edit); the observation that the intra-run depth profile at
  blocks p_i + k, k not a multiple of P, is min(v_{k+1}, v_1) when v_{k+1} !=
  v_1 and contradicts no clause (Finding 9 of `refutation_review_3/`, no
  defect); and the author evidence's coverage limits the reviews name (three
  maps, all with a > 0 and b in {1, -1}; the least positive member only;
  (V2)/(V3) and the realizer demos on (3, 1) only; no leg for a < 0 or the sign
  remark; a near-tautological mutation leg; Finding 7 of `refutation_review_2/`,
  Findings 7 and 8 of `refutation_review_3/`; the sub-item on the
  docstring's item 1 reading as if the full word battery ran on the cousin maps,
  Finding 6 of `refutation_review_3/`, was discharged by that grade's condition
  3 at the filing of the `refutation_review_3/` record, and Finding 4 of
  `refutation_review_3/`, the Conventions' "Expanding words exist inside every
  residue class" being false for |a| = 1, by its condition 4 at the same
  filing). None affects the verdict.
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
