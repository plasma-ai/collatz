---
name: theory/wall/foundations/L289_exact_mahler_data/evidence/verify/refutation_review_2/grade
title: 'Grade of the second L289 (exact Mahler data) refutation-charge review'
desc: |
  Grade of the 2026-10-07 L289 refutation-charge whole-claim review by a
  separate fresh-context grader (Claude Opus 5.5): filed report confirmed
  identical to the returned text, contract and independence checks with a
  materiality ruling, reruns of the author evidence and the reviewer's legs,
  and the grader's own re-derivations and checks of the refuting witness.
  Grade: PASS on the verdict refuted-as-stated; no tier asserted.
tags: []
sources: []
created: 2026-10-07T23:29:40Z
updated: 2026-10-07T23:29:40Z
---

# Grade of the second L289 (exact Mahler data) refutation-charge review

***

Grader: separately spawned fresh-context session, Claude Opus 5.5. Role:
grader under the Collatz corpus verification contract, distinct from the author
of L289 and from the reviewer; spawned separately with only this grading
assignment. The reviewer was also a Claude Opus 5.5 session; the two are
distinct sessions with separate contexts.

- **Report graded:** `report.md` in this folder (reviewer: fresh-context
  session, Claude Opus 5.5; verdict **refuted-as-stated**), with its program
  `review_legs.py` and the reviewer's run `review_legs_output.txt` beside
  it.
- **Filing facts.** The reviewer's tooling did not allow it to write report
  files, so it returned the report's full text as its assignment asked. The
  commissioner filed that text as `report.md` here on 2026-10-07 at
  23:24Z, before this grade. I compared the filed file with the returned text
  kept in the commissioner's notes outside the repository: `diff` and
  `cmp` find them identical, byte for byte (391 lines, ending in one
  newline). The reviewer's working copy in ignored `tmp/review_L289/` is
  identical too. The reviewer wrote `review_legs.py` and
  `review_legs_output.txt` into this folder itself at 23:06Z.
- **Subject:** L289 (exact Mahler data) as frozen on 2026-10-07, read by the
  reviewer through the commissioner's extraction (built 22:58Z that day, in
  ignored `tmp/review_L289/subject.md`). Repository-relative paths: the
  `statement:` field, with its Conventions and Scope paragraphs, of
  `wiki/theory/wall/foundations/L289_exact_mahler_data/_index.md`;
  `wiki/theory/wall/foundations/L289_exact_mahler_data/_proof.md`; the
  evidence program
  `wiki/theory/wall/foundations/L289_exact_mahler_data/evidence/main.py`;
  the statement field and `wiki/standing.md` row of the one premise, L30
  (`wiki/theory/wall/foundations/L30_golden_mean_conjugacy/_index.md`). No
  library sources. The card file was last written at 22:58:54Z on
  2026-10-07, after the extraction; I diffed its statement field, its
  Conventions and Scope paragraphs and the proof page against the extraction
  at grading time, and they match exactly (the proof page differs only by its
  front matter, which the extraction drops). So the text the reviewer read is
  the text the tree holds.
- **Review kind:** single-claim refutation-charge whole-claim review, a fresh
  blind cycle on a repaired statement. L289 names no Lean declaration; tier 2
  is not in question.
- **Law read by the grader:** `docs/verification.md` whole and
  `docs/anatomy.md` "Tiers", both as of 2026-10-07. For the shape of this
  grade I also read the earlier grade
  `../refutation_review/grade.md`; the grader is not blind, and that record
  is discussed under "Relation to the 2026-09-18 record" below.

## Grade

**PASS.** The report meets every part of the contract, its independence record
holds, and its verdict, **refuted-as-stated**, is warranted by an exact
counterexample that I re-derived by hand and checked by a separate route.

## Tier asserted

**None.** The verdict is refuted-as-stated, so this record warrants no tier for
the statement frozen on 2026-10-07. Tier 2 is not applicable.

## (1) Assignment check

The assignment, as given to the reviewer, has all seven parts of
`docs/verification.md` "Independence and the assignment":

1. A refutation charge. Present.
2. The exact claim and its convention, with the consumed rows derived from
   the frozen bytes: {L30}. I scanned the extraction for ledger ids. It names
   L289 itself, L30 (in the Conventions, for the 2-adic extension and
   continuity of C) and L290 (twice, in the Scope, only as a downstream
   consumer). The proof cites no ledger row, only Mahler's and Kummer's
   theorems. {L30} is complete. The reviewer derived the same list.
3. The exact subject, frozen 2026-10-07, with the extraction path. The
   extraction follows the required cut: statement field, Conventions and
   Scope paragraphs, proof, the evidence program, the L30 statement field and
   standing row, and nothing else. It carries no Standing, Status, History,
   Roadmap, tier, evidence index or earlier review. Its heading says
   "re-verification", which the assignment's own item 7 already discloses.
4. The whole of `docs/verification.md` and `docs/anatomy.md` "Tiers".
5. The durable home, this folder.
6. Dependency standing at verdict filing.
7. "A fresh blind cycle on a repaired statement." This is right. A changed
   `statement:` field is a new frozen subject that takes a tier only from a
   fresh blind review ("Grading and claim standing"), so it is a first cycle
   on that subject, not a second cycle under item 7. No prior-cycle attacks
   were owed or supplied.

**Exclusions.** No author plans, notes, motivating narrative, sibling verdicts
or earlier reviews were supplied. The Scope paragraph's sentence about L290 is
card text that the cut carries; it is not advocacy. The assignment is clean.

## (2) Contract check

- **Subject block.** Present: reviewer role, independence facts and model;
  the frozen subject by repository-relative paths and date; the claim scope
  and convention; the code location and an exact rerun line. One gap: the
  subject files changed on the freeze date, and the report gives the date but
  not a UTC time. The extraction pins the text, and I confirmed above that the
  tree still holds exactly that text, so nothing about what was assessed is
  ambiguous. This grade supplies the time (extraction built 22:58Z). I rule
  this a record blemish, cured here, not a missing contract part.
- **Independence section.** Present and specific: separation, what was read,
  what was not read, subject unchanged, and exposure. See (3).
- **(a) Restatement.** Present, in the reviewer's own words, with every
  quantifier and scope condition: k >= 1 in (1), k >= 2 in (2), m >= 1 and
  0 <= r < 2^m in (3), the parenthesis on sharpness, and the four parts of (4).
  It also quotes each consequence sentence as a separate claim surface.
- **(b) Checklist verdicts.** Every one of the seven canonical failure modes,
  the Collatz-specific mode (2-adic conjugacy misuse) and all twelve named
  patterns has its own line with a verdict. Modes that do not apply are marked
  as not applicable, never left silent. The two neighbouring disciplines are
  reported where they apply: there is no statistical inference, and evidence
  coverage is discussed under the finite-verification line (F4) and the
  extremal-claims line.
- **(c) Weakest steps.** Three, re-derived in the reviewer's own words: the
  valuation induction, sharpness for all m by a Vandermonde argument, and
  the two consequence sentences of (3).
- **(d) Strongest attack.** Present, with exact witnesses, and it succeeded.
  The failed attacks on the core are also listed.
- **(e) Dependencies.** L30, read from the live `wiki/standing.md` and
  `wiki/lemmas.md` at filing: proved, tier 1, not stale. I read the same row
  at grading time: `| L30 | ... | wall | proved | 1 |  |`, with no stale
  mark on the L30 card. Satisfied.
- **Verdict words.** Written in full throughout. No abbreviation.
- **Identity.** The report names the reviewer by role and model only. It
  carries no commit, tree or blob id, no hash, and no person, seat, session
  or tooling name.
- **Durable code.** `review_legs.py` is standard library only, uses exact
  integers and Fractions, and has a stated failing input for each leg.

**Ruling on verbatim filing by the commissioner.** The contract requires that
the report exist with every part and be filed in the claim's durable home. It
does not require that the reviewer perform the file write. The filed bytes are
identical to the text the reviewer returned, the commissioner added nothing,
and the reviewer's code and output were written into this folder by the
reviewer before filing. The report's own statement that its writes went only
to this folder and to ignored `tmp/review_L289/` agrees with this. A report
written during the blind cycle and filed verbatim by the commissioner meets
the contract. The record's index page should state the filing facts (see the
conditions).

## (3) Independence check and materiality ruling

The reviewer is a fresh-context session given only the assignment. It is not
the author and had no prior context on L289. Its read set was the extraction,
the two law pages, the evidence program, the `collatz_c` docstring in
`tools/core/maps.py` and the opening of `tools/README.md`, and the L30 rows
of `wiki/standing.md` and `wiki/lemmas.md` with the `wiki/standing.md`
header. The `tools` reading is inside the subject: the statement's
`[map: ...]` tag and the Conventions paragraph both say that the shared
`tools` package fixes the map definitions. The ledger reading is what item 6
asks for.

The report discloses two small exposures:

- A directory listing of `evidence/verify/` showed two entry names, an
  `_index.md` and a folder `refutation_review`. Their contents were not
  opened.
- A one-line search of `wiki/standing.md` printed the first 20 characters of
  the L289 row: its id and part of its name, not its status or tier.

**Materiality ruling (content test): immaterial.** Nothing in the report could
only have come from these exposures. The entry names carry no mathematics, and
the existence of an earlier cycle was already in the assignment ("a repaired
statement"). The direction of the strongest attack, reading each consequence
sentence as its own claim, is required by the checklist item "Consequence
sentences are claim surfaces". Every finding is carried by its own witness or
argument, re-derived from the extraction. The strength of the refutation charge
did not follow the exposures. The reviewer's creation of the ignored `.venv/`
touches no subject path. No excluded communication reached the reviewer.

## (4) Reruns

All from the repository root of the worktree, on 2026-10-07.

- **Author evidence.**
  `PYTHONPATH=. python3 wiki/theory/wall/foundations/L289_exact_mahler_data/evidence/main.py`:
  24 checks, all `[ok]`, exit 0, under one second. The attainment counts
  for r = 0 and m = 1..4 are 199, 148, 145 and 140, as the report says.
- **Reviewer legs.**
  `python3 wiki/theory/wall/foundations/L289_exact_mahler_data/evidence/verify/refutation_review_2/review_legs.py`:
  exit 0, "ALL LEGS PASS". Its output is identical, line for line, to the
  filed `review_legs_output.txt`. These legs recompute everything and read
  no cache.
- **Grader checks.**
  `python3 wiki/theory/wall/foundations/L289_exact_mahler_data/evidence/verify/refutation_review_2/grader_checks.py`:
  exit 0, "ALL GRADER CHECKS PASS"; output kept as `grader_checks.log`
  beside it. Its primitives differ from the reviewer's: it reads cylinder
  coefficients off the closed generating function by series division, turns
  a head back into values by binomial inversion, and computes U entries from
  the explicit finite-difference sum. My first run of its upper-side check
  failed because I had included m' = 1, where 1_{2Z_2} + 1_{1+2Z_2} is the
  constant 1, of level 0. The reviewer's leg starts at m' = 2 for this
  reason. I fixed the range in my check; the claim and the reviewer's leg
  were not involved.

## (5) Re-derivations by the grader

**The refuting witness, F1.** The frozen statement says, in (3): "The level of
a locally constant function is therefore an invariant of the coefficient TAIL;
no finite set of Mahler coefficients constrains it." Take any locally constant
f : Z_2 -> Q_2 and M = 2^m. Suppose c_k(f) = (-1)^k for 0 <= k < M. Mahler's
expansion at a nonnegative integer j is the finite sum
f(j) = sum_{k<=j} binom(j,k) c_k(f). For j < M this gives
f(j) = sum_{k<=j} binom(j,k)(-1)^k = (1 - 1)^j, which is 1 at j = 0 and 0 for
0 < j < M. If f had level m' < m, it would be 2^m'-periodic on the integers, so
f(2^m') = f(0) = 1. But 0 < 2^m' < M, so f(2^m') = 0. That is a contradiction,
so f has level at least m. The function 1_{2^m Z_2} has exactly this head:
its generating function at r = 0 is (1+T)^(M-1) / ((1+T)^M - T^M), whose first
M coefficients agree with those of 1/(1+T), since the two differ by a factor
1/(1 - (T/(1+T))^M) = 1 + O(T^M). So for every m, a finite set of Mahler
coefficient values forces the level to be at least m, and some function
attains it. The simplest case is m = 1: c_1(f) = f(1) - f(0) != 0 makes f
non-constant. The sentence is false as written. `grader_checks.py` G1 checks
this for m <= 10 and over random Q-valued functions of every lower level for
m <= 6; the reviewer's Leg E checks it over all {0,1}-valued functions of level
<= 4. The argument above covers every Q_2-valued f, so the checks are
corroboration, not the proof.

**Reading of "constrains".** I rule the literal reading operative. To constrain
is to restrict, and a forced lower bound on the level is a restriction. The
page itself uses the word in this sense in its Scope paragraph: "no statement
here constrains which integers an orbit visits". The checklist item
"Consequence sentences are claim surfaces" says that such sentences are audited
on their own and that forcing phrasing "dies under attack". The true statement
nearby, that no finite head bounds the level from above and so no finite head
determines it, is a different sentence. Reading it into the frozen words would
be an in-place upgrade, which that checklist item forbids. The reviewer named
this charitable reading, showed it is true (G2 and Leg E, upper side), and
explained why it is not what the sentence says. I agree.

**F1 makes the whole statement refuted-as-stated.** The `statement:` field
is a conjunction of assertions, and this sentence is one of them. A false
conjunct makes the frozen statement false. This is a disproof of the frozen
statement by an exact counterexample, not merely a gap in the proof, so
refuted-as-stated is the correct verdict word, not "proof defective; statement
unresolved". The refutation touches only this gloss sentence (and the
degenerate case of F3). It does not touch any displayed formula.

**F3.** "No finite window is U-stable", in (4b). U_{0,m} =
binom(C(0), m) = binom(0, m) = [m = 0], so c_0(f o C) = f(0) = c_0(f) and the
window {c_0} is U-stable. For a window c_0..c_W with W >= 1, take k the
largest odd number <= W. In U_{k,3k+1} only j = k can contribute, since for
j < k we have C(j) <= 3(k - 1) + 1 < 3k + 1, so U_{k,3k+1} =
binom(k,k) binom(3k+1, 3k+1) = 1. As 3k + 1 > W, coefficient k of f o C
depends on a coefficient outside the window. The sentence is false at W = 0
and true, but unproved on the page, for W >= 1. G3 and the reviewer's Leg D
agree.

**F2.** "Therefore an invariant of the coefficient TAIL" is true. If locally
constant f and g share c_k for all k > K, then f - g is a polynomial of degree
<= K that is locally constant. It is constant on some ball, so it takes one
value at infinitely many integers, so it is constant. Then f and g have the
same level. The proved lower bound alone does not give this, and the proof page
has no such argument. I agree with the reviewer: an unsupported inference to a
true sentence.

**The core, spot-checked by hand.**

- (2): the coefficient of binom(x,k) in x pi_1(x) is k(a_{k-1} + a_k), with
  a_{k-1} + a_k = (-1)^(k-1) 2^(k-2). So c_k(C) = (5/2)(-1)^(k-1) k 2^(k-2)
  + (-1)^(k-1) 2^(k-1) = (-1)^(k-1) 2^(k-3)(5k + 4). Check at k = 2: the
  values C(0), C(1), C(2) are 0, 4, 1, so Delta^2 = 1 - 8 + 0 = -7, and the
  formula gives -(1/2)(14) = -7.
- (3), generating function: with z = T/(1+T),
  T^j/(1+T)^(j+1) = z^j/(1+T). Summing over j == r (mod M) gives
  z^r/((1+T)(1 - z^M)) = T^r (1+T)^(M-r-1) / ((1+T)^M - T^M).
- (3), valuation induction: the recurrence and Kummer's theorem reduce the
  step to m - v_2(i) >= ceil(2i/M) for 1 <= i < M, because the ceiling is
  subadditive. When i <= M/2 the left side is at least 1. When M/2 < i < M,
  i is not a power of 2, so v_2(i) <= m - 2 and the left side is at least 2.
  Terms with c_{k-i} = 0 drop out, and for k - i < M the bound is at most 0.
  The induction is sound.
- (3), sharpness: c_k = (1/M) sum_{zeta^M = 1} zeta^(-r) (zeta - 1)^k follows
  from 1_{j == r} = (1/M) sum_zeta zeta^(j-r) and the binomial theorem. The
  reviewer's Vandermonde argument then gives the exact slope 1/2^(m-1) for
  every m and r. This closes F4 in substance; it is not on the proof page.

**F4, F5, F6.** F4 is right: the Scope paragraph calls attainment by "natural
level-m observables" load-bearing, but the page proves it only for m = 1 and
calls sharpness load-bearing nowhere in the same paragraph. F5 is right: f o h
is undefined on 1 + 2Z_2 when f lives on Z_2, and the identity holds once
(1 - pi_1)(f o h) is read as 0 there. F6 is right: the author's attainment
count runs over 2^m <= k <= 200 but is labelled "of the first 200
coefficients", and ">= 140" holds in every reading (minimum 140). None of these
changes the verdict.

**Is anything in the report wrong?** I found no error in the report's
mathematics, its counts or its rerun lines.

## (6) Relation to the 2026-09-18 record

The earlier record `../refutation_review/` graded a different frozen subject,
L289 as it stood on 2026-09-18. Its reviewer flagged the same two sentences,
and its grader ruled the charitable readings operative ("determines or bounds
above" for the (3) sentence; windows with K >= 1 for (4b)) and passed that
review at tier 1. The frozen statement of 2026-10-07 still carries both
sentences word for word. My ruling on the literal reading differs from that
grader's ruling on the same words. Both judgments are preserved. This grade's
judgment governs the subject frozen on 2026-10-07; it does not regrade the
2026-09-18 record.

## Conditions

1. **Verdict and standing.** Carry the verdict in full as refuted-as-stated
   for the `statement:` field of L289 as frozen on 2026-10-07. This record
   warrants no tier. Under "Grading and claim standing", a changed
   `statement:` field takes a tier only from a fresh blind review, so the
   2026-09-18 acceptance does not warrant a tier for this statement either.
   The integrator corrects the card's status and tier to what the retained
   records warrant, and states the exact defect: the (3) sentence "no finite
   set of Mahler coefficients constrains it" is false, with the witness
   c_k = (-1)^k for k < 2^m forcing level >= m; and the (4b) sentence "no
   finite window is U-stable" is false at the window {c_0}. The card also
   states that the displayed core survived: (1), (2), the integrality,
   generating function and valuation lower bound of (3), (4a), (4c), the
   window formula of (4b) and the transforms of (4d).
2. **Conflict record.** Where the card or the verification index cites the
   2026-09-18 grade's reading of these two sentences, it also records this
   grade's contrary ruling and names, by role, the judgment that authorizes
   the resulting standing.
3. **Consumers.** The Scope says that L290 cites "the (3) gloss in prose".
   Reassess L290 by what its statement and proof actually read. If its
   verification relied on the reading that a finite set of coefficients
   carries no level information, it becomes stale. If it uses only the true
   reading (no finite head determines the level), record that.
4. **Repair.** Any repaired statement is a new frozen subject and needs a
   fresh blind review. The repair should replace the (3) sentence with its
   true form (no finite head determines the level; a head bounds it only from
   below), qualify (4b) to windows with W >= 1, and add to the proof page the
   polynomial argument for tail invariance (F2), the U_{k,3k+1} = 1 argument
   (F3), and either a proof of attainment for all m or a Scope sentence that
   no longer calls it load-bearing (F4). F5 and F6 are wording fixes.
5. **Record index.** Complete this folder's `_index.md`, which at grading
   time is a generated stub with placeholder descriptions. It names the report,
   this grade, `review_legs.py` with `review_legs_output.txt`, and
   `grader_checks.py` with `grader_checks.log`. It states the filing facts
   (returned text filed verbatim by the commissioner on 2026-10-07 at
   23:24Z, confirmed identical by the grader), the subject's UTC time
   (extraction built 22:58Z), and the exposure with this grade's
   immaterial ruling.
