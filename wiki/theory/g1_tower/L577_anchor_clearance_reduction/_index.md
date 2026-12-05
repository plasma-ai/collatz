---
name: theory/g1_tower/L577_anchor_clearance_reduction
desc: |
  L577 (the anchor-clearance reduction): H1 restated exactly on the
  anchor stream THEOREM U governs — pd is an anchor-only positional
  record, the clearance Q_r = D3 at the block's even exit has a
  closed anchor form and an exact one-block carry/reset recursion,
  H1 holds iff Q_r tends to infinity along pd anchors, and pd anchors
  recur beyond every index (positivity alone). An exact
  reformulation, equivalent direction; bounds nothing. Map: T.
tags: []
sources: []
id: L577
statement: |
  THE ANCHOR-CLEARANCE REDUCTION — H1 restated exactly on THEOREM U's
  anchor stream. Setting: positive shortcut-T orbit x_k = T^k(n)
  (T(x) = (3x+1)/2 at odd x, x/2 at even), checkpoint depth
  a_k = v_2(x_k + 1), score B_k = 3a_k − 2k; D3(x_k) = max_{j>=k} B_j
  + 2k, an ATTAINED max (kernel-held on L527's statement module:
  d3_isGreatest), pd at k iff B_k = max_{j>=k} B_j; pd times recur
  beyond every index (exists_isPd_iterate_ge). THE RUN LAW (the
  sign-site): for odd x, v_2(T(x)+1) = v_2(x+1) − 1, so depth
  decrements by exactly one through an odd run; an ANCHOR is a
  maximal-odd-run start (a_r >= 1 and r = 0 or a_{r−1} = 0),
  occupying times r, …, r+d−1 at depths d, …, 1 with even exit
  e(r) = r + d; anchors are infinite and their blocks tile the times
  from the first anchor on. Then: (A) PD IS AN ANCHOR-ONLY RECORD:
  pd(k) iff B_k >= B_rho for every anchor rho > k; hence D3(x_k) =
  max(3a_k, max_{anchors rho>k}[3a_rho − 2(rho−k)]) — no non-anchor
  time carries information about D3, pd, H1 or H2. (B) CLOSED ANCHOR
  FORM OF THE CLEARANCE: for an anchor r with depth d and exit
  e = e(r), the clearance Q_r := D3(x_e) satisfies Q_r = max(0,
  max_{anchors rho>e}[3a_rho − 2(rho − e)]); restricted to anchors
  the pd predicate is POSITIONAL: rho_i is pd iff 3a_{rho_j} −
  3a_{rho_i} <= 2(rho_j − rho_i) for every later anchor rho_j. (C)
  ONE-BLOCK RECURSION (inclusive max; the branches can coincide): for
  consecutive anchors r < r' with d' = a_{r'}, gap g = r' − e(r) >= 1:
  Q_r = max(0, 3d' − 2g, Q_{r'} − 2(d' + g)) — the clearance RESETS to
  the next block's own demand, or is CARRIED with
  Q_{r'} = Q_r + 2(d'+g) exactly (two units per elapsed step); the two
  branches are NOT exclusive (they attain together at seed 27, anchor
  r = 18: d = 4, g = 1, d' = 1, Q_r = 1, Q_{r'} = 5, reset = carry = 1),
  so any argument splitting on cases gives reset tie priority — no
  statement here asserts "exactly one occurs". (D) THE STREAM IS THEOREM U'S
  STREAM: writing x_r + 1 = 2^d m_r (m_r odd), the block exits at
  x_{e(r)} = 3^d m_r − 1, g = v_2(3^d m_r − 1), and
  m_{r'}·2^{d'+g} = 3^d·m_r + (2^g − 1) — THEOREM U (L379,
  quantifier-free per hop) with v = g; the hop is AUTONOMOUS ((d, m)
  fixes (g, d', m')) and d' >= 1 always. (E) THE EXACT H1 DEMAND: a
  run point of depth a in a block is pd iff 5a >= Q_r; the minimum pd
  depth in a pd-anchor block is ceil(Q_r/5) when Q_r > 0; and H1 (the
  tower horn in its TENDING form — for every V, eventually every pd
  time is deeper than V) holds IFF Q_r -> infinity along pd anchors —
  equivalently: for every V there is R such that every pd anchor
  r >= R admits a later anchor rho with 3a_rho − 2(rho − e(r)) > V.
  (F) PD-ANCHOR RECURRENCE: for every index k there is a pd anchor
  rho >= k — pd anchors recur beyond every index; no hypothesis on
  the orbit beyond positivity is consumed (neither H1 nor
  divergence). FENCES, CARRIED VERBATIM. (1) INITIAL SEGMENT: the block tiling
  starts at the FIRST anchor; an even seed's opening even segment
  belongs to no block and can contain depth-zero pd times; every
  eventual quantifier above is read past the first anchor (legitimate
  exactly because H1 is an eventual statement); any argument needing
  the initial segment handles it separately. (2) QUANTIFIER
  DISCIPLINE: every display is the eventually-always TENDING form,
  matching the repaired horn the shell pins — a rate statement
  against merely-unbounded depths would overlap L528's H2 and
  register false progress (the do-not-weaken warning is
  load-bearing). (3) This claim BOUNDS NOTHING: it is an exact
  reformulation, equivalent direction, and leaves L527 exactly as
  open as it found it. (4) Freshness is NOT claimed: the anchor
  stream can freeze a mantissa (L378's zero law covers consecutive
  DEEP points only; witnesses 3 -> 1 and 23 -> 5); the priced
  replacement is the cofactor law gcd(m, m') | 2^g − 1 (L428's
  cofactor_divides_carry lead; the general window form is inside
  L381's proof). [map: T]
status: proved
tier: 0
lean: Collatz.L577.claim
depends_on: [L527]
created: 2026-07-29T14:35:00Z
updated: 2026-12-05T03:44:34Z
---

# theory/g1_tower/L577_anchor_clearance_reduction

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L577_anchor_clearance_reduction/_proof|_proof]]: Proof of L577: the run law as the sign-site, pd as an anchor-only
record, the closed anchor form and one-block carry/reset recursion
of the clearance, THEOREM U in anchor coordinates with hop
autonomy, the exact H1 iff on the clearance along pd anchors
with the initial-segment fence and quantifier discipline, and the
unconditional pd-anchor recurrence clause.

[[theory/g1_tower/L577_anchor_clearance_reduction/evidence/_index|evidence/]]: Machine evidence for the anchor-clearance reduction: exhaustive
exact-integer checks of the anchor-only record form of pd, the
closed anchor form and one-block recursion of the clearance, the
carry/reset dichotomy, THEOREM U's coordinates and hop autonomy,
and the minimum-pd-depth clause -- each paired with a mutation
control proving the check can fail -- plus a dedicated
scope-honest check of clause (F)'s pd-anchor recurrence.

***

**Area frame.** [[theory/g1_tower/_index|The g1_tower chapter frames the tower
program on the anchor stream this claim puts H1 onto]].

## Significance

The vocabulary bridge the tower front's rate program runs on. L527's horn is
stated over pd times, which need not be anchors — a positive-depth pd time can
sit strictly inside an odd run, as seed 3 does at time 1 — so rate arguments
had to cross from THEOREM U's
local hop carries to a global future-maximum potential, and the crossing had
never been written down. This claim removes the boundary: D3, pd, H1 and H2
are functions of the anchor stream alone, the pd predicate is positional along
that stream, and the clearance the horn actually measures obeys an exact
one-block recursion in the hop data of
[[theory/g1_tower/L379_break_rewrite_dissolved/_index|L379]]'s THEOREM U (cited,
never re-derived; its dagger set and E1 are cycle statements and it proves
nothing about divergent orbits). The rank-1 door of
[[theory/spine_potential/L527_g1_tower_kill/_index|L527]] states its demand law in
this claim's currency — on the clearance along pd anchors, never on the
depths: by the record-margin separation on
[[theory/g1_tower/L428_shared_break_ledger/_index|L428]]'s ladder, over the
structural anchor-hop laws taken as axioms "anchor depths tend to infinity"
does not entail H1's clearance form, and the all-anchors coset reading fails
the forward direction too; both witnesses are abstract schedules, not
T-orbits, so on actual orbits the relation between the depth formulations and
H1 is open.

## How to verify

The equivalence is elementary and proved whole in [_proof.md](_proof.md) —
six short arguments on L527's own definitions, consuming only the run law,
the two kernel-held facts of L527's Lean modules (`d3_isGreatest` in its
statement module, `exists_isPd_iterate_ge` in its auxiliary proof file, cited
as kernel facts), and THEOREM U's hop identity; clause (F)'s recurrence
consumes only (A), the infinitude of anchors, and `d3_isGreatest`.
`evidence/main.py` checks (A)–(E)'s finite content in exact integer
arithmetic on every seed in [1, 5000) — even seeds exercise the
initial-segment fence — plus a long-orbit sample, each check paired with a
mutation control that must fail.
`evidence/pd_anchor_recurrence.py` exercises clause (F) separately, with
its scope stated honestly: on a terminating orbit the terminal time is
always a pd anchor, so a finite census cannot falsify the clause — the run
demonstrates the bookkeeping and its discriminating control, and the proof
is what carries the claim for divergent orbits.

## Current standing

Proved, tier 0 — author-recorded. The pinned statement was reviewed by an
independent fresh-context reviewer charged to refute it, and the review's
verdict was refutation-failed. The independent grade of that review, of
2026-12-05, is **void**, so the record warrants no tier. The record is retained
under
[[theory/g1_tower/L577_anchor_clearance_reduction/evidence/verify/refutation_review/_index|evidence/verify/refutation_review/]].

**The review.** In the batch dependency-ordered verification (L577, L578, L579,
L580, the repaired L428), an isolated fresh-context reviewer reading bytes at
the pin of 2026-07-30 filed L577 refutation-failed — the only row of its
five-row batch to pass whole — with no L577(C)/(D) tripwire fired; its report
(verdict refutation-failed; "This verdict asserts no tier") and its
structurally disjoint leg `l577_disjoint.py` are filed there. The reviewer
received the whole card and card tree at the pin — its then standing, roadmap
and literature prose and the evidence pages' account of the pre-repair pass's
verdict — under the whole-card batch commission the verifier law then in force
allowed, and its verdict covered the card notes as well as the statement.

**The grade of 2026-12-05.** A separately started fresh-context grader (GPT-6),
distinct from the author and the reviewer and given only its grading
assignment, graded the review void (`grade.md`, with its program
`anchor_audit.py`). On its own derivations and an integer check of its own it
accepts **refutation-failed** for the `statement:` field, clauses (A)–(F) and
the four fences. It rejects the review's verdict for the whole package the
reviewer said survived: "Its strongest attack followed excluded directions, its
report used an earlier review's evidence, and it missed an unsupported
consequence in the commissioned card notes." Its grounds:

- **Exposure, ruled material.** The evidence pages of the pin disclosed the
  earlier review's verdict, route and controls, and the report attests to
  running that earlier program and matching its counts: "Use of the earlier
  program and its results satisfies the source test." The assignment singled
  out (C) and (D) and the saturation inputs, and the report says that its
  strongest attack targeted those sites: "The seed's direction of the strongest
  attack independently satisfies the second test". The grade found no proof
  step of L577 owed to the four other cards of the batch and no evidence that
  a later batch verdict was fed back.
- **Contract, part (b).** The report addresses the eight canonical items and
  the eight named patterns of its freeze. For the patterns added since, it
  "gives no explicit item verdicts and actually misses a composition defect";
  "The missing reviewer verdicts independently void part (b) for a tier
  assertion today."
- **A consequence the review passed.** At the pin the Significance paragraph
  called the depth formulations strictly weaker than H1 on the strength of a
  schedule separation, and the review's verdict said that the card notes
  survived. L428 expressly withholds integer-orbit realizability: "No starting
  integer or compatible infinite mantissa sequence has been exhibited. Moving
  that separation to positive T-orbits is the unsupported step." The grade
  rules that consequence about actual orbits **proof defective; statement
  unresolved**. It is no part of the `statement:` field: "The displayed
  equivalence has its own proof." The Significance paragraph above leaves
  actual orbits open.
- **Assignment.** A revision in place of a UTC freeze date; extraction by the
  reviewer, with every card note and the evidence trees inside it; orientation
  on the subjects, their standing and the downstream promotion at stake.

"L577 warrants **tier 0, status proved**, with its statement retained. A
repaired assignment and valid independent review are required for tier 1". The
grade did not rebuild Lean or assess the Lean declaration, authenticate the
run's private history, review the four other claims of the batch, audit the
downstream uses or verify literature priority, and it did not establish that
an infinite abstract separating schedule is realized by an integer orbit.

**Earlier judgments, kept in the record.** None is a grade under the tier law.
The author's node's own grade is filed as void. The parent node's non-author
grader (Claude Fable 5, `claude-fable-5`, as the countersign records; that
grader is the parent of the author's node; it did not author the claim, did
not commission the reviewer, and did not write the report) countersigned the
booking on 2026-07-31 and ASSERTED tier 1, after re-running the leg with equal
results and confirming the statement untouched against the pin; it is filed as
`countersign.md`. The grade finds that the countersign is "an addendum in the
commissioning author's parent's existing audit context", which "does not
establish a fresh grading context given only its own assignment", and that its
five steps "omit a contract-by-contract assessment and content test". A
separately spawned fresh-context grader (Claude Fable 5.1) tested the report's
content against the exposed text on 2026-09-18 and ruled the exposure
IMMATERIAL (`read_set_ruling.md`). The grade of 2026-12-05 agrees with that
ruling that the tie is in the statement field, that (F) received its own proof
and that the four-anchor enumeration differs from the author's computation. It
disagrees with the conclusion: the ruling set aside the assignment's tripwire
while acknowledging its effect on the choice of attack, and it treated the
earlier program as allowed evidence, which the extraction rule of today
excludes. Both rulings are kept, and the standing follows the grade of
2026-12-05. The tier was never asserted by the author.

**Where the text differs from the reviewed text.** The statement is
byte-identical to the pin. `_proof.md` differs from the reviewed text in three
`theory/` path prefixes (the page name and two wiki links), in its date and a
separator line, and in its opening paragraph's locator for
`exists_isPd_iterate_ge`, corrected from L527's statement module to its
auxiliary proof file; no mathematical text changed. The card notes were part of
what the reviewer was given and of what its verdict covered, and they differ:
the Significance paragraph states the non-entailment over the structural laws
that L428 states and leaves actual orbits open, where the reviewed text said
"strictly weaker than H1"; it gives an instance of a pd time inside an odd run,
where the reviewed text said "most", which has no stated counting domain; and
How to verify names the module of each kernel fact. `evidence/main.py` and
`evidence/pd_anchor_recurrence.py` are byte-identical to the pin. The keeper
`evidence/verify/main.py` has one added comment line; it is the earlier
pre-repair pass's harness, whose verdict on the then-statement was
refuted-as-stated (the seed-27 tie that the repaired clause (C) now states),
and it is not this row's record.

`depends_on` is L527 alone, cited for its definitions and kernel-held facts;
L379 is cited to identify (D)'s hop as THEOREM U, which the report re-derives
directly, and reads tier 1 in the live ledger, as it did at the pin. The grade
confirms the report's classification of that citation as identification, not
consumption, and finds part (e) satisfied for the six-clause statement; L378
and L381, named in fence (4) only, read tier 0 now, and neither demotion
removes a premise. The arguments originated on
L527's ladder (the `anchor_clearance_reduction` route, which points here) and
were walked whole on independent same-chain implementations before the pass.
The declaration named in the `lean:` field, `Collatz.L577.claim`, exists in the
Lean corpus and passes the axiom audit (propext, Classical.choice, Quot.sound;
no sorry, no native_decide); it states and proves every part (run law, setting,
anchor structure, (A)-(F) and the seed witnesses) for every positive orbit, and
its proof uses L527's statement and auxiliary proof modules for `D3`, pd, H1,
`d3_isGreatest` and `exists_isPd_iterate_ge`. No `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are retained, so
it lifts no tier.
Independent whole-statement verification remains an open obligation.

**Literature question requiring a primary-source check.** The
component run law is classical (Syracuse in x+1 coordinates; recorded as such
on L379's page); the novelty question concerns the assembled reduction — the
positional pd criterion, the clearance recursion, and the H1 iff — checked
against the parity-vector / 2-adic conjugacy / stopping-time classics. The two
flagged preprints (arXiv 2603.25753, arXiv 2605.13886, the latter withdrawn)
were read whole in a tier-0 report of facts, the
[[research/g1_tower/anchor_clearance_reduction_l577/leads/novelty_pass_2603_2605/_index|novelty_pass_2603_2605]]
lead, which finds both orthogonal to the reduction; the flag stays live, its
remaining exposure being Chang's companion arXiv 2603.11066 and
Rozier–Terracol arXiv 2502.00948 v5, neither yet read whole.

## Roadmap

- [x] Statement, proof, and runnable evidence filed; the source route on
  L527's ladder points here.
- [x] Consumers wired: L428's repaired headline, the rank-1 door's bar, the
  `clearance_rate_path` map, and the financing/recycling claims
  ([[theory/g1_tower/L578_clearance_financing_cap/_index|L578]],
  [[theory/g1_tower/L579_bounded_recycling_exclusion/_index|L579]]) all speak this
  claim's currency.
- [x] The CG threshold collapse composes clauses (A)/(B)/(C)/(E) with
  L578(a) into the clearance-grammar normal form — `CG(V)` ⟺ the threshold
  clause alone — recorded on the
  [[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/_index|break_ledger_rate]]
  door and consumed by the
  [[research/spine_potential/g1_tower_kill_l527/leads/clearance_conditioned_wall/_index|clearance_conditioned_wall]]
  lead.
- [x] Independent fresh-context review: refutation-failed under the batch
  dependency-ordered pass at the pin of 2026-07-30 (the batch's one whole-row
  pass); the report, the reviewer's leg, the countersign, the void
  author-node grade, the read-set ruling and the independent grade of the
  review, which is void, are retained under
  `evidence/verify/refutation_review/`.
- [ ] Tier 1 needs a repaired assignment and a valid independent review of the
  statement, with its grade. The existing review warrants no tier.
- [ ] Literature flag discharged by the primary-source literature pass.

**Next:**

1. Primary-source review of the assembled reduction.

## Research

Approaches and exploratory work concerning L577 are collected in
[[research/g1_tower/anchor_clearance_reduction_l577/_index|its research collection]].
