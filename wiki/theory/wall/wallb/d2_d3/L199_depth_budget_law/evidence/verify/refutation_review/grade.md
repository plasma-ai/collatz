---
name: theory/wall/wallb/d2_d3/L199_depth_budget_law/evidence/verify/refutation_review/grade
title: L199 refutation review grade
desc: |
  Grade of the 2026-10-07 tier-1 refutation review of L199 by a
  fresh-context grader (Opus 5.5) distinct from author and reviewer:
  assignment checked against the exclusions, verbatim filing confirmed,
  every contract part and the independence record checked, the evidence
  and all four legs rerun, the deep-ender theorem and the family witness
  re-derived. Grade PASS; verdict refuted-as-stated upheld; no tier.
tags: []
sources: []
created: 2026-10-07T21:59:42Z
updated: 2026-10-07T21:59:42Z
---

# L199 refutation review grade

***

**Grader.** A fresh-context grader, model Opus 5.5, distinct from the
claim's author and from the reviewer, given only the grading assignment.
It had no part in constructing L199, in commissioning the review or in
writing the report. Date of the grade: 2026-10-07 (UTC).

## Report graded and filing facts

The report graded is
`wiki/theory/wall/wallb/d2_d3/L199_depth_budget_law/evidence/verify/refutation_review/report.md`
(created 2026-10-07T21:32:41Z), with its four legs
`leg_a_lemma_boundary.py`, `leg_b_census.py`, `leg_c_deep_enders.py`,
`leg_d_fixed_vector.py`, their `*_output.txt` files and `run_all.sh` in
the same folder. Its verdict is **refuted-as-stated**.

The session's tool harness did not let the reviewer write the report
file, so the reviewer returned the report's full text and the commissioner
filed that text verbatim on 2026-10-07T21:38Z, before this grade. I
compared the filed `report.md` byte for byte with the reviewer's returned
text kept outside the repository by the commissioner; the two are
identical. The leg programs and their outputs were written into the
record folder during the review (2026-10-07, 21:30Z to 21:35Z).

**Ruling on the filing route.** A report written during the blind cycle
and filed verbatim by the commissioner after the verdict meets the
contract. The contract governs the report's content, the reviewer's
independence and the record's durability, not which party writes the
bytes to disk. The filing happened after the verdict, so it carried no
content into the blind review, and the byte comparison shows the
commissioner added, removed and changed nothing. The record's index page
should state this filing route.

## Subject

The frozen subject of 2026-10-07: the `statement:` field of
`wiki/theory/wall/wallb/d2_d3/L199_depth_budget_law/_index.md` with its
Conventions and Scope paragraphs;
`wiki/theory/wall/wallb/d2_d3/L199_depth_budget_law/_proof.md`; the
evidence program `wiki/theory/wall/wallb/d2_d3/L199_depth_budget_law/evidence/main.py`
with `evidence/assets/` (the evidence index and `evidence/verify/`
excluded); the statement field and standing row of the premise L195; no
library sources. The commissioner's extraction is
`tmp/review_L199/subject.md` (ignored scratch, 2026-10-07). By program I
confirmed that its statement field equals the card's `statement:` field
as it stands on 2026-10-07 (last changed 2026-10-07T21:09:10Z, before
the freeze), that its proof equals the body of `_proof.md`, and that its
Conventions and Scope paragraphs equal the card's.

## Checks

**Assignment against the exclusions.** The assignment carries all seven
parts: a refutation charge; the claim with its in-statement convention
and the commissioner's premise list (L195); the exact subject, its paths,
date and extraction path, with the card's Standing, Status, History,
Roadmap, tier, the evidence index and every earlier review or grade
excluded; `docs/verification.md` whole and `docs/anatomy.md` "Tiers";
the durable home; the dependency reading; and the single-claim fresh
cycle. It supplies no plans, advocacy, sibling verdicts or earlier
review text. One imperfection: the asset metadata that travel with
`evidence/assets/` (`frozen_subject/provenance.json`,
`frozen_author_rerun/README.txt`) say that an earlier fresh-context
review reviewed a 2026-07-27 subject and that its graded report sits in
`evidence/verify/`. They state no verdict. The reviewer disclosed this.

**The premise list.** The commissioner listed L195 only. The frozen
bytes also name L167, L196, L200 and L301. I rule as the reviewer
proposed: L195 supplies definitions only (the MARF potential, the
growing-window certificate, the window data and the s1 schedule, each an
explicit formula), and no step of the lemma, budget, anchor or corollary
uses any of L195's asserted results. L167 is the identification target
of the corollary's consequence sentence, L196 and L200 are pointers, and
L301 is a motivational mention. None is a premise on which the law's
validity rests, so the list is not defective for this verdict. The
classification does not affect the verdict, which turns on sentences
that use none of these claims.

**Report contract, part by part.**

- Subject block: present. It gives the reviewer's role, fresh context and
  model, the frozen paths and their 2026-10-07 freeze date, scope and
  convention, the four legs with rerun instructions, and exact
  arithmetic.
- Independence section: present. It records separation from authorship,
  what was read (the extraction, `docs/verification.md`, `docs/anatomy.md`
  "Tiers", the evidence program run verbatim, the `Checker` and
  `evidence_parser` sources, the asset metadata, and standing rows),
  that the subject stayed unchanged, and two exposures.
- (a) Restatement: present and faithful. It keeps every clause,
  quantifier and the Conventions definition of "class-guaranteed".
- (b) Checklist: all seven canonical failure modes, all twelve named
  patterns and the Collatz 2-adic item carry an explicit verdict;
  inapplicable items are marked.
- (c) Weakest steps: three, each re-derived in the reviewer's words.
- (d) Strongest attack: present, with an exact witness family and leg.
- (e) Dependencies: present, read from the live `wiki/standing.md` at
  verdict filing, with each row's role.
- Verdict words are written in full throughout.

**Exposure ruling (materiality, by the content test).** Two exposures
were disclosed. (1) The asset metadata say that an earlier review of a
2026-07-27 subject exists and that one of its legs reran the author
program. (2) One directory listing of `evidence/verify/` showed file
names only. Nothing in the report could only have come from either
source. The decisive attacks (the backward deep-ender construction and
the one-class-per-scale family) appear in no file name or metadata
sentence. The exposures gave no verdict, and the earlier review's
existence could only push toward agreement, while the report reached the
opposite verdict. I rule both exposures **immaterial**. The record's
index page and the card's Standing should state both and this ruling.

**Reruns.** From the repository root on 2026-10-07:

- `sh .../refutation_review/run_all.sh`: all four legs pass (6, 4, 5 and
  2 checks) in under 2 s, and each leg's output matches its filed
  `*_output.txt` exactly. The leg B docstring's "about a minute" is a
  stale overestimate; the report's "a few seconds" is correct.
- `uv run --no-sync python .../evidence/main.py`: 17 checks pass in
  under 1 s.

Each leg can fail. Leg C fails if any constructed start misses depth D
or its window length, or if a lift breaks the class guarantee. Leg B
fails on any histogram mismatch. Leg A fails if the boundary, the
anchor or the restricted corollary fails at any instance. Leg D fails if
a second datum appears.

## Re-derivations

I re-derived the load-bearing steps myself, with my own scratch code
(not retained; the retained legs carry the record).

**The deep-ender theorem (finding 2, and the input to finding 1).** For
D >= 1 and residue a mod 2^D, choose o with 3^o >= 2^(D+3). The
interval [5*3^o/4, 2*3^o) has length at least 6*2^D, so it holds three
consecutive members of a mod 2^D. These are distinct mod 3, since 2^D is
prime to 3, so one, y, is prime to 3. Backward from v prime to 3: pick
a0 in {0, 1} with 2^(a0) v == 2 mod 3. Multiplying by 4 permutes
{1, 4, 7} mod 9, so of a' in {a0, a0 + 2, a0 + 4} at most one gives
2^(a'+1) v == 1 mod 9. Some a' <= 3 therefore gives
w = (2^(a'+1) v - 1)/3 that is odd and prime to 3, with
T(w) = 2^(a') v. After o such steps, 2^j y = 3^o x0 + c with
c = sum_r 3^(o-r) 2^(p_r) and p_r <= j - 1 - (o - r). Each term of
c/(3^o 2^j) is at most 3^(-r)/2, so 0 < c/(3^o 2^j) < 1/4. Then
x0/2^j = y/3^o - c/(3^o 2^j) lies in (1, 2), floor(log2 x0) = j, and the
c = 1 horizon window from x0 is exactly the walk, ending at y. Doubling
keeps the endpoint (T(2x) = x, one more window step), so the maximum
horizon depth over block n is nondecreasing and at least
floor(log2 3 * floor((n-1)/4)) - 3. The argument is complete. I checked
it computationally by a different route: a generic depth-first search of
the inverse tree (predecessors 2v and (2v-1)/3, no mod-9 choice rule)
found and replayed deep-enders for every D = 1..40 (for example depth
40 at scale 60). I also replayed the reviewer's printed D = 80 witness
with my own forward code: k0 = 115, endpoint depth exactly 80.

**The family witness (finding 1).** Let x_n be a deep-ender of block n
with horizon depth d_n >= 1, and let K_n be its class mod
2^((n-1)+d_n). By the lemma, every member of K_n has the same
(n-1)-letter word and endpoint == -1 mod 2^(d_n). Since
x_n < 2^n <= 2^((n-1)+d_n), x_n is the least residue of K_n and its only
member in the block. This is the same shape as the anchor C_n (d = 1),
which the statement itself says "class-guarantees" its word and endpoint
with one member at every scale. I checked the lift guarantee at n = 60,
d = 40 on lifts up to 2^50 times the modulus.

**Restricted corollary (weakest step 2).** For M <= n - 1, a class mod
2^M contains 2^(n-M) classes mod 2^n. By the lemma at (k, d) = (n-1, 1)
their (word, endpoint parity) pairs are distinct, while only
2^(n-1-M) words can occur, so both parities occur. My block-free scan
(two full periods mod 2^n, one shifted by 2^40, n = 2..14) agrees. One
point the report leaves implicit: the restricted statement is about all
members read with the fixed window n - 1, as the statement uses
"class-guarantees". Restricted to block-n members only it fails at
n = 2 (both 2 and 3 have odd endpoints). This does not affect the
verdict.

**Census and the lemma.** My own forward census at n = 18 gives leads
65359, 33018, 16395, maximum depth 15 with one member, matching the
statement, the author program and leg B. The lemma's induction is
correct as re-derived in the report's weakest step 1.

**Finding 4.** By hand, x0 = 10, 42, 170 (j = 3, 5, 7) have horizon
windows of length j ending at 4, with o = 1, cp = 2, D_x = 1 and the
other increments 0. The finding is correctly marked PLAUSIBLE, since
"increment vector" is not defined in the subject.

**Finding 5.** Confirmed in `evidence/main.py`: check 4 asserts only the
s1 window values, and the boundary checks labeled "(sporadic, not
class-forced)" assert only the one-member bound. The labels also keep
"the 2^(n-1-d) heuristic", which the 2026-10-07 statement replaced.

## Ruling on the verdict

The verdict **refuted-as-stated** is upheld for the statement as frozen
on 2026-10-07. The corollary sentence "no residue-class family realizes
endpoint nu2-depth growing with the scale" is false under the
Conventions definition of "class-guaranteed" and under the statement's
own use of that word for the anchor C_n beyond the boundary. The
witness is the family {K_n}, proved above and replayed by leg C. The
only reading that saves the corollary limits class-guaranteed families
to moduli at most 2^(n-1). The subject does not state that limit, and
the statement's anchor clause contradicts it. Under that reading the
fence's "existence at unbounded scale is OPEN" and the NOT-claimed "open
both ways" are contradicted by the complete proof of the deep-ender
theorem. Either way, the frozen statement field does not stand as
written. The lemma, the every-class membership boundary, the anchor and
its mod 2^(n+e) variant, the c < 1 remark and the census figures
survive. The consequence "L167's jump directions are class-unrealizable
at c = 1" falls with the corollary sentence under the same reading. The
report rightly does not claim that the jump directions are re-armed,
since P7's full requirements lie outside the read set.

## Grade

**PASS.** The assignment meets the exclusions apart from the asset
metadata exposure, which I ruled immaterial. The report meets every
contract part and its independence record is complete. The filed text is
the reviewer's returned text. The refutation carries a complete proof
and rerunnable exact witnesses.

**Tier assertion: none.** Refutation succeeded, so this record warrants
no tier for the statement as frozen on 2026-10-07.

## Filing conditions

1. The card must not record tier 1 for the current statement field on
   the strength of this record or of the 2026-07-27 acceptance carried by
   the 2026-10-02 comparison. The `statement:` field changed on
   2026-10-07 and takes a tier only from a fresh blind review, and this
   review refuted it. The integrator sets status and tier to what the
   record warrants, discloses the verdict and its witness in Standing,
   and reconciles Roadmap.
2. The refuted sentences (the corollary's "ZERO depth budget: no
   residue-class family realizes ..." and the fence's "OPEN ... open both
   ways") also stand verbatim in the 2026-07-27 reviewed copy
   `evidence/assets/frozen_subject/_index.md.txt`. Under
   `docs/verification.md` "Grading and claim standing" the integrator
   inspects that acceptance against the same witness and reassesses
   consumers by what they read, in particular any door-2 verdict that
   consumes "class-unrealizable at c = 1".
3. The record folder gets an `_index.md` stating the verbatim filing
   route, both exposures and this grade's immateriality ruling; the
   card's Standing states the exposures and the ruling.
4. A repaired statement is a new frozen subject and takes a tier only
   from its own blind review.
