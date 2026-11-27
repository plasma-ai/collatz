---
name: theory/wall/drift/L111_superlog_crash_exclusion
desc: |
  L111 (super-logarithmic crash exclusion): along every divergent
  positive C-orbit, D_p >= -(log n_0 + 1/2 + (1/6) log p)/log 6
  for every p >= 1, hence liminf D_p/log p >= -1/(6 log 6); any
  golden-mean word with liminf D_p(w)/log p strictly below that
  threshold is the itinerary of NO divergent positive orbit --
  every super-logarithmic decay profile dies, not only linear.
  The threshold itself is out of reach: no exclusion within a
  bounded offset of it, no realizability claim above. Proved;
  map: C.
tags: []
sources: []
id: L111
statement: |
  Map: C, the charter map (n/2 on even n, 3n + 1 on odd n; the
  shared tools package fixes the definition). Conventions of L63:
  for an itinerary prefix of length p, k_p counts odd steps,
  alpha = log 2 / log 6, D_p = k_p - alpha p (prefix discrepancy);
  for a golden-mean word w, D_p(w) is word-intrinsic (k_p = ones
  among the first p symbols). Let (n_j) be a divergent positive
  C-orbit with initial value n_0. (i) FLOOR IN p: for every
  p >= 1, D_p >= -(log n_0 + 1/2 + (1/6) log p)/log 6.
  (ii) LIMINF THRESHOLD: liminf_{p -> inf} D_p / log p >=
  -1/(6 log 6); consequently a golden-mean word w with
  liminf_{p -> inf} D_p(w)/log p < -1/(6 log 6) is the itinerary
  of NO divergent positive orbit. (iii) SUPER-LOGARITHMIC
  EXCLUSION: in particular every word whose prefix discrepancy
  decays super-logarithmically (D_p(w)/log p -> -inf) is the
  itinerary of no divergent positive orbit -- e.g. D_p ~ -c p
  (linear, the exclusion stated at L63(iv)), -p/log p, -p^eps for
  any eps > 0, -(log p)^2. (iv) SCOPE: divergence enters only
  through distinct values, so (i)-(iii) hold verbatim for any
  non-eventually-periodic positive orbit. The threshold itself is
  out of reach of this argument: a word whose discrepancy stays
  within a bounded offset of the threshold line,
  D_p(w) >= -(1/(6 log 6)) log p - K for some constant K (in
  particular such a word with liminf D_p(w)/log p exactly
  -1/(6 log 6)), is NOT excluded: for every n_0 with
  (log n_0 + 1/2)/log 6 >= K the floor (i) is satisfied by D_p(w)
  at every p >= 1 (the n_0-dependent constant absorbs any fixed
  offset); and no realizability claim is made for words above the
  threshold
status: proved
tier: 1
depends_on: [L63]
created: 2026-07-23T20:20:00Z
updated: 2026-10-31T21:28:12Z
---

# theory/wall/drift/L111_superlog_crash_exclusion

[[theory/wall/drift/_index|..]]

[[theory/wall/drift/L111_superlog_crash_exclusion/_proof|_proof]]: Proof of L111 (super-logarithmic crash exclusion): (i) by
inserting k_p <= p into the L63 display; (ii) by dividing by
log p and a rational-pivot contradiction argument for the
exclusion; (iii) by specializing (ii); (iv) scope inherited from
L63's distinctness-only hypotheses, with the fence exhibited.

[[theory/wall/drift/L111_superlog_crash_exclusion/evidence/_index|evidence/]]: Machine evidence for L111: the floor-in-p display in certified
exact-rational form (LB = 20 < e^3) at every cut of long
verified-distinct rides including the pure-halving k_p = 0
branch, the e^3 lower-bound certificate by exact series, and
per-branch teeth probes on manufactured data. The liminf and limit
examples are calculus, named as unchecked.

***

**Significance.** This page is the full strength of the drift
floor's crash-stratum squeeze, stated at the exact rate it buys.
[[theory/wall/drift/L63_quantified_drift_floor/_index|L63]](iv) names the
linear-decay exclusion; its proof is a logarithmic floor, and a
floor kills everything that outruns it. Here the surplus is claimed
in whole: the liminf-rate threshold -1/(6 log 6) is the boundary of
what the packing floor kills, and every golden-mean word strictly
below it -- all super-logarithmic profiles, and the logarithmic
ones with rate constant beyond 1/(6 log 6) -- is the itinerary of
no divergent positive orbit.

**Why a separate claim.** Every display below is a rearrangement of the L63
display, and it is deliberately not folded into L63: statements never grow in
place. A claim's verified statement is the exact object scrutiny covered; a
strengthening -- even one the existing proof already yields -- is a successor
claim with its own id and its own scrutiny, never an in-place edit that would
inherit a warrant it was not examined for. The
[[research/wall/drift/quantified_drift_floor_l63/doors/sharpen_the_squeeze/_index|sharpen_the_squeeze]]
door on L63 records the continuation from the other side.

**Conventions.** C-side counts and discrepancies throughout. The
one constant, 1/(6 log 6) (approx 0.093, commentary only), is
exact; the machine evidence consumes only certified rational forms
of the displays.

**Fence.** The threshold itself is out of reach of this mechanism,
in both directions. At the threshold: the floor (i) permits
D_p = -(log n_0 + 1/2 + (1/6) log p)/log 6 itself, whose
D_p/log p -> -1/(6 log 6), for every n_0 -- the n_0-dependent
constant absorbs any fixed offset, so a word whose discrepancy
stays within a bounded offset of the threshold line,
D_p(w) >= -(1/(6 log 6)) log p - K, satisfies (i) for every n_0
with (log n_0 + 1/2)/log 6 >= K and is not excluded; (ii) cannot
be sharpened to equality by this argument. The fence stops there:
a threshold word whose offset below the line is unbounded is not
covered, and one such word is excluded by (i) for every n_0 (the
witness named in Standing). Above the threshold: nothing here
claims realizability -- the squeeze constrains the crash stratum,
it does not empty it, and it says nothing about window discrepancy
or any upper bound on D_p. Sharpening past the threshold needs
input this floor does not have (see the doors of
[[theory/wall/drift/L63_quantified_drift_floor/_index|L63]]).

**Area frame.** [[theory/wall/_index|The wall chapter frames this claim as
the drift family's full-strength crash brick: every
super-logarithmic decay profile is the itinerary of no divergent
positive orbit, with the threshold honestly out of reach]].

**Standing.** Proved (see [_proof.md](_proof.md)) -- every step is a
rearrangement of the L63 display plus one-line calculus (k_p <= p,
log monotonicity, division by log p > 0). Machine evidence green in
quick and full modes: the floor-in-p display checked in certified
exact-rational form at every cut of long verified-distinct rides
(both branches, k_p >= 1 and k_p = 0), the certificate for the
rational lower bound of e^3 it consumes, and per-branch teeth probes
showing the certified display is
falsifiable on manufactured data in both the k_p = 0 and k_p >= 1
branches. The limits in (ii)-(iii) are calculus with no
computational content to certify; the evidence page says exactly
what is and is not machine-checked.
Tier 1 on a filed record: the statement field in its bounded-offset fence
form, the body's Conventions and Fence paragraphs, `_proof.md`,
`evidence/_index.md` and `evidence/main.py` as of 2026-09-18T23:06:10Z
survived an independent fresh-context refutation-charge whole-claim review
(reviewer: fresh-context session, Claude Fable 5.1; `report.md`; verdict
**refutation-failed**; fifteen attacks, eight findings, none load-bearing),
graded **PASS** by a separately spawned fresh-context grader (Claude Fable
5.1; `grade.md`), distinct from author and reviewer, whose grade states:
"This grade is that acceptance for the frozen statement of L111 as of
2026-09-18T23:06:10Z: the `statement:` field in its bounded-offset fence
form, the Conventions and Fence paragraphs, `_proof.md`,
`evidence/_index.md` and `evidence/main.py` as read. The card records tier 1
citing this grade and the report, names the reviewer and grader by role and
model, and asserts no tier of its own." The record -- report, grade, the
reviewer's two legs and planted-control driver with their outputs, seven
planted controls filed as diffs beside the reviewer's outputs, and the
grader's third-route check -- is retained under
[[theory/wall/drift/L111_superlog_crash_exclusion/evidence/verify/refutation_review_2/_index|evidence/verify/refutation_review_2/]],
whose filing page names the subject by date and paths, the reviewer and
the grader by role and model, the grade's four conditions and the
dependency rows as read and as live; this card records the tier citing that
grade and the report, asserts no tier of its own, and the filing supplies
none. The review ran fifteen attacks -- (i) re-derived on both branches and
reproduced on data by a structurally different exact-rational chain
(identity, packing bound, C(k)^6 <= 20 k), a counterexample search over
every n_0 <= 20000 at every cut to the first repeated value (1,834,637
distinct-value cuts, no failure; the display failing on every orbit once a
value repeats), the liminf step and the rational pivot of (ii), the
golden-mean identification, the (iii) examples, the (iv) extension and the
fence arithmetic, an unbounded-offset threshold word excluded by (i) for
every n_0 and a bounded-offset word spared exactly at the statement's n_0
threshold, the evidence rerun, seven planted controls (each caught) and
the edge cases -- and the grader re-derived (i)-(iv) and the fence against
L63's statement, reran the evidence, the legs and the controls, checked
display (i) itself in the log domain at all 215,066 distinct-value cuts of
every n_0 <= 3000 by a third route (minimum slack exactly 1/2 nat, on the
k_p = 0 branch), and confirmed the witness named below. The eight findings,
none load-bearing, are recorded on the record page and as a Roadmap item
here; Finding 1 is applied and the others are not: evidence leg 3
(k_p <= p) of the reviewed `evidence/main.py` has no failing input from its
own data (Finding 1), and the leg is dropped (below); (iii)'s example parameters
admit vacuous instances, the logarithm base is unspecified (natural log, shared
with L63, is the reading the subject supports, and no standard base makes a
sentence false) and the fence's one-sided formula also admits words above the
line (Findings 2, 4, 7, each a statement edit if made); (iv)'s extension is a
restatement (Finding 5); the rides cannot discriminate the constants 1/2 and 1/6
(Finding 6); the evidence's `tools` import needs `typer` (Finding 8). The
current statement field, Conventions and Fence paragraphs and `_proof.md` are
the reviewed text of 2026-09-18T23:06:10Z, byte-identical. `evidence/main.py`
and `evidence/_index.md` (outside its `verify/` row) differ from it by exactly
the removal of leg 3 and its descriptions: the check "insertion step k_p <= p at
every cut" with its leg comments, docstring item 3 (the teeth probe renumbered
3, the insertion step named among the facts not machine-checked) and the
insertion step's words in the parser description, and the insertion step's words
in the evidence page's description and body, which name it as a counting fact;
this changes the examined code and evidence prose, touches no statement, proof
step or input, and is the repair the grade's ruling on Finding 1 names, a
disclosed post-review difference that leaves the acceptance in force (its
condition 4: such evidence edits "are disclosed post-review differences if made.
None affects this acceptance."). Apart from path moves and that removal, since
that date this folder has changed only in this card's `tier:` line, `updated:`
stamp, Standing and Roadmap; the description, standing prose, two record link
rows and `updated:` stamp of `evidence/verify/_index.md`; the `verify/` row and
`updated:` stamp of `evidence/_index.md`; the description, one citation, one
pointer sentence and `updated:` stamp of the earlier record's page, that
record's folder name and the dating of the identities in its pages; a
retained copy of the reviewed `evidence/main.py` under
`evidence/assets/frozen_subject/`, which both records' planted-control
reconstruction reads (path maintenance listed on their pages); and the added
record. Any further edit to the statement field, the Conventions or Fence
paragraph, `_proof.md`, `evidence/_index.md` or `evidence/main.py`, the
wording repairs above included, is a new frozen statement that record does
not warrant, disclosed here when made (the grade's condition 3), except the
evidence edits of Findings 1 and 8, which its condition 4 makes disclosed
post-review differences. The acceptance rests on L63, consumed as the
record reads it (clauses (i), (ii) with its distinctness parenthetical, and
(iv)), at tier 1 with no stale mark in the live ledger at this landing (the
ledger as of 2026-09-19, the tip this filing builds on, regenerated at this
landing), as on 2026-09-18T23:06:10Z; the grade is written conditional on
that tier (its condition 1), and under `docs/verification.md` "Grading and
claim standing" a grade written conditional on a premise's tier is governed
by its condition: if L63 later falls to tier 0 for want of a retained record
rather than by refutation, the acceptance stays in force and this card
discloses L63's live standing; a refutation of L63 would make L111 stale.
L29 is cited in the proof's (iv) as terrain and consumed by no step;
`depends_on: [L63]` is accurate (the grade's ruling). The reviewer
disclosed no exposure; the grade rules "independence holds; no exposure to
rule on". The earlier graded review of the text before the (iv) fence
repair is retained under
[[theory/wall/drift/L111_superlog_crash_exclusion/evidence/verify/refutation_review/_index|evidence/verify/refutation_review/]]:
as of 2026-09-18T14:25:53Z (the statement field with the body's
Conventions paragraph, `_proof.md`, `evidence/_index.md` and
`evidence/main.py`, with the statement fields of L63 and the proof-cited L29
and the L63 standing row) the reviewer (fresh-context session, Claude Fable
5.1; `report.md`) ran eleven attacks -- both branches of (i), the log base,
(ii) with its rational pivot, the (iii) profiles and their realizability,
the (iv) extension, the fence sentence, the certified form's derivation,
the evidence's coverage, a reproduction of (i) through the exact identity
n_p = n_0 M_p P_p on every start n_0 <= 3000 and five large starts, five
planted controls on the author harness, and a sanity check of the consumed
L63(ii) constant -- and returned **refutation-failed** with six findings,
none a disproof, the one of substance a precision defect in the statement's
(iv) fence sentence; the grader (separately spawned fresh-context session,
Claude Fable 5.1; `grade.md`) verified the extraction against the frozen
bytes, re-derived (i)-(iv) and the certified form, recomputed the fence
witness with certified 80-digit floors (`grader_spotcheck.py`), reran both
evidence modes, the reviewer's checks and the five planted controls, graded
the report **PASS**, and asserted tier 1 for the reviewed text, to be
recorded on the card only under its condition 1: the fence sentence
repaired to its bounded-offset form at filing and the difference disclosed
here. The repair was made at that filing; the earlier record read the
unrepaired text. The statement field differs from
the text reviewed on 2026-09-18T14:25:53Z by exactly the (iv) fence
sentence, which read "a word with liminf exactly -1/(6 log 6) is NOT
excluded (the n_0-dependent constant absorbs any fixed offset)" and since
that filing states that a word whose discrepancy stays within a bounded
offset of the threshold line, D_p(w) >= -(1/(6 log 6)) log p - K for some
constant K, is not excluded, since for every n_0 with (log n_0 + 1/2)/log 6
>= K the floor (i) is satisfied by D_p(w) at every p >= 1; `_proof.md`
differs from that text by exactly the matching repair of its (iv) fence
paragraph, whose conclusion "no word-intrinsic contradiction arises at
liminf exactly -1/(6 log 6) from this bound alone" carries the same
bounded-offset scope, with (i)-(iii) and the (iv) extension as reviewed
there. The universal reading of the sentence reviewed on
2026-09-18T14:25:53Z is false: the golden-mean word with k_p = floor(alpha p -
T log(p + 10) - sqrt(log(p + 10)) + 2), T = 1/(6 log 6), has liminf
D_p(w)/log p exactly -T, yet D_p(w) + T log p <= 2 - sqrt(log(p + 10)) ->
-inf, so (i) excludes it for every n_0 (that report's Finding 1, confirmed
by that grade's independent derivation and again by the grader of
`refutation_review_2/`; exact failing cuts n_0 = 4 at p = 1000 and n_0 = 20
at p = 10^7). Under the frozen-statement rule (`docs/verification.md`,
Grading and claim standing) that record warranted no tier for the repaired
statement: its tier-1 assertion was recorded on that record page and not
adopted, and the tier comes from the fresh blind review of the repaired
statement (`refutation_review_2/`, subject as of
2026-09-18T23:06:10Z). The earlier review's
Findings 2-6 (the (iv) extension vacuous as an enlargement; L29 cited as
terrain and not consumed, `depends_on: [L63]` accurate; (iii)'s "every
word" and the c > 0 of the -c p example; the data legs not exercising the
log p term, which the teeth probes do; the `tools` import chain's `typer`
requirement) are observations recorded on that record page, none applied.

## Roadmap

- [x] Tier 1: filed at `evidence/verify/refutation_review_2/` --
  the fresh blind refutation-charge review of the statement in its
  bounded-offset fence form: the subject revision and paths, the
  fresh-context reviewer's report with its restatement, fifteen attacks
  and verdict refutation-failed, two legs, the planted-control driver and
  seven planted controls filed as diffs with their outputs, the grader's
  third-route check, and the grade PASS by a grader distinct from author
  and reviewer, the tier-1 acceptance of the statement as repaired. The
  graded review of 2026-09-18T14:25:53Z under
  `evidence/verify/refutation_review/` (verdict
  refutation-failed; grade PASS, tier 1 conditional on the repair made at
  that filing) covers the text before the repair.
- [ ] The findings of the `refutation_review_2/` review: Finding 1 is
  applied, leg 3 dropped as the grade's ruling allows, a disclosed
  post-review difference (Standing); the rest are recorded and not
  applied: Findings 2, 4 and 7 are statement wording (the example
  parameters 0 < c <= alpha and 0 < eps < 1 in (iii); the logarithm base;
  the one-sided fence formula against "stays within a bounded offset"),
  each an edit to the statement field that refreezes the statement and
  needs its own review, disclosed in Standing when made; Finding 8 is an
  evidence edit (naming `typer` on the evidence page), a disclosed
  post-review difference if made; Findings 3, 5 and 6 are observations (the
  ambiguity of "cannot be sharpened to equality"; the (iv) extension a
  restatement; the rides' slack of about 50 against the constants). None affects
  the acceptance.
- [x] Machine evidence green in quick and full modes; the evidence page
  says exactly what is and is not machine-checked.

Nothing mathematical is open; the threshold is out of reach of this mechanism
by the claim's own fence, and the continuation past it is recorded on L63's
[[research/wall/drift/quantified_drift_floor_l63/doors/sharpen_the_squeeze/_index|sharpen_the_squeeze]]
door.
