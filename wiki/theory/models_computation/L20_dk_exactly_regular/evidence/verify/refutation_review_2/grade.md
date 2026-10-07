---
name: theory/models_computation/L20_dk_exactly_regular/evidence/verify/refutation_review_2/grade
title: Grade of the second L20 refutation review
desc: |
  Grade of the second L20 refutation-charge review by a separately spawned
  fresh-context grader (Opus 5.5): assignment, contract, independence and
  verbatim-filing checks, hand re-derivations, reruns of the author evidence
  and the reviewer's leg, and an own check computing the nine minimal counts
  by trie hash-consing; grade PASS, tier 1 for L20 as frozen on 2026-10-07.
tags: []
sources: []
created: 2026-10-07T21:44:27Z
updated: 2026-10-07T21:44:27Z
---

# Grade of the second L20 refutation review

***

Grader: separately spawned fresh-context session, Opus 5.5, distinct from the
author of L20 and from the reviewer, given only this grading assignment.

- **Report graded.** `report.md` in this folder
  (`wiki/theory/models_computation/L20_dk_exactly_regular/evidence/verify/refutation_review_2/report.md`;
  reviewer: fresh-context session, Opus 5.5; verdict **refutation-failed**),
  with the reviewer's leg `review_leg.py` and its filed output
  `review_leg_output.txt` beside it.
- **Filing facts.** The reviewer's harness did not let it write report files,
  so it returned the report's full text, and the commissioner filed that text
  verbatim as `report.md` on 2026-10-07 at 21:38 UTC, before this grade. I
  compared the filed file with the reviewer's returned text kept by the
  commissioner outside the repository: the two are byte-identical. The leg and
  its output were written into this folder during the blind cycle, before the
  report's own timestamp (2026-10-07T21:28:30Z).
- **Subject.** L20 (D_k exactly regular), as frozen on 2026-10-07: the
  `statement:` field with its Conventions and Scope paragraphs of
  `wiki/theory/models_computation/L20_dk_exactly_regular/_index.md`;
  `wiki/theory/models_computation/L20_dk_exactly_regular/_proof.md`; the
  evidence program
  `wiki/theory/models_computation/L20_dk_exactly_regular/evidence/main.py` and
  `wiki/theory/models_computation/L20_dk_exactly_regular/evidence/util/dk_dfa.py`
  (with the shared `tools/` helpers they import as required input); no
  premises and no library sources. The commissioner's extraction of this cut
  was `tmp/review_L20/subject.md`, ignored scratch that a clone does not hold.
  I checked the tree against it on 2026-10-07: the card's `statement:` field
  and its Conventions and Scope paragraphs equal the extraction's text up to
  line wrapping, and `_proof.md` below its front matter equals the
  extraction's proof section byte for byte. The proof and the two evidence
  files were last modified before the extraction was built, and the card last
  changed at 2026-10-07T21:08:39Z, also before it.
- **Review kind.** Tier-1 refutation-charge whole-claim review, a fresh blind
  cycle on the statement repaired on 2026-10-07. There is no Lean declaration
  for L20, so this is not a fidelity audit and no tier 2 is in question.

## Grade: PASS

**Tier asserted: 1**, for the statement of L20 as frozen on 2026-10-07.
Under `docs/verification.md` "Independence and the assignment" and "Grading
and claim standing", a PASS grade on a refutation-charge whole-claim review
whose verdict is refutation-failed is the tier-1 acceptance. The card records
tier 1 citing this grade and asserts no tier of its own. The acceptance has no
premise condition: the frozen statement and proof consume no claim.

## (1) Assignment against the exclusions

Checked against `docs/verification.md` "Independence and the assignment",
items 1 to 7 and "Exclusions":

1. **Refutation charge.** Present.
2. **Claim, convention and premises.** The whole `statement:` field with its
   Conventions and Scope paragraphs travels in the extraction. The
   commissioner derived the premise list as none. I re-derived it from the
   frozen bytes: L21, L22 and L69 are named in the Conventions paragraph as
   pages sharing the encoding convention; L129 and the `cousin_rig_extension`
   door are named in the Scope paragraph as places this claim does not
   cover; L22 appears in the proof's Verification section in a remark on
   observed data. The statement's pointers to `_proof.md` Steps 1 and 3 point
   into the claim's own proof. No consequence or schedule sentence consumes
   another claim. The list "none" is complete; no consumed row is omitted.
3. **Exact subject.** Paths, the freeze date and the extraction path are
   named. The extraction carries the statement field, the Conventions and
   Scope paragraphs, the proof and the evidence program's paths, and nothing
   from the card's Standing, Status, History or Roadmap, its tier, the
   evidence index or any earlier review. Its heading calls the cycle a
   "re-verification", and assignment item 7 says the statement was repaired;
   neither carries mathematical content or a verdict. The proof's own
   sentence that "two independent implementations" of the comparator agree is
   frozen proof text, which travels by rule; the reviewer treated it as an
   unsupported claim (finding F2), not as evidence.
4. **Contract and checklist.** `docs/verification.md` whole and
   `docs/anatomy.md` "Tiers" were assigned, with no shortened substitute.
5. **Durable home.** `evidence/verify/refutation_review_2/` was named.
6. **Dependency standing.** Assigned; vacuous here.
7. **Cycle kind.** A single claim, so no batch reproduction leg is owed. This
   is a fresh blind review of a repaired statement, which "Grading and claim
   standing" requires after any change to the `statement:` field. It is not a
   second cycle offered for a reliability argument, so no prior-cycle attacks
   were owed or supplied, and no disjointness from the 2026-09-18 cycle is
   required.

The assignment meets the exclusions.

## (2) Report against the contract

Checked against "Report contract — void if any part is missing":

- **Subject block.** Reviewer role, model and independence facts; the frozen
  subject by repository-relative paths and the date 2026-10-07; the claim
  scope and convention; the code location and a rerun line. Present.
- **Independence section.** Separation from authorship; the material allowed
  and actually read; what was not read; the subject unchanged; the exposure.
  Present, as facts with their basis rather than a transcript.
- **(a) Restatement.** In the reviewer's own words, keeping the map, the
  stopping time with sigma(1) undefined, "for every k >= 1", exactness, the
  per-class collapse with dip levels, N_c and M_c, the M_c census restricted
  to classes with a dip level and to even k <= 18, the nine counts with the
  dead state, the LSB-first canonical convention and the scope limits.
  Faithful to the frozen statement.
- **(b) Checklist verdicts.** I counted 20 items: the seven canonical
  failure modes, the twelve named patterns and the Collatz-specific 2-adic
  conjugacy mode. Each has an explicit verdict, inapplicable ones marked as
  such. The two neighbouring disciplines (correlated samples, coverage
  matching) are not counted items; the coverage of each computational check
  is matched under the finite-verification and reproducibility items.
- **(c) Weakest steps.** Three re-derived in the reviewer's own words: the
  threshold form, the per-class collapse with the M_c formula, and the
  construction with the minimal sizes, including a hand Myhill-Nerode count
  at k = 2.
- **(d) Strongest attack.** The minimal-size table together with the
  threshold exactness, by a different rho source, an unshared DFA with the
  clamped update, Hopcroft minimisation and an automaton-free lower bound,
  with falsifiability controls showing the attack could have caught a slip.
  It explains why the attack failed. A second attack on comparator sharing is
  also given.
- **(e) Dependencies.** Derived from the frozen bytes, agreeing with the
  commissioner's "none", with the dependency reading stated (vacuous on
  2026-10-07).
- **Verdict words.** refutation-failed, written in full.
- **Retained code.** `review_leg.py`, self-contained, with a rerun line, and
  its output.

Every contract part is present.

## (3) Independence record and rulings

- **Reviewer.** A fresh-context session (Opus 5.5) given only the
  assignment, with no contact with the author or with earlier reviews. I am a
  separate fresh-context session, distinct from both.
- **Material read beyond the extraction.** The reviewer read the
  `tools/core` helpers that the evidence imports, to check what the evidence
  runs. This is required input to the frozen evidence program, not excluded
  material. The standing repository instructions were in context; they say
  nothing about L20.
- **Exposure: directory listing.** The reviewer disclosed that a listing of
  `evidence/` and `evidence/verify/` showed file and folder names there,
  including an earlier `refutation_review` folder, with no contents read.
  **Ruling: immaterial**, by the content test. Nothing in the report could
  only have come from those names: they carry no statement, attack, finding
  or verdict. The direction of the attacks does not follow them either. The
  minimisation and lower-bound routes the reviewer chose (Hopcroft against
  the subject's Moore refinement; a Myhill-Nerode count, which the frozen
  Conventions paragraph itself names as the convention's pin) are the
  standard alternatives suggested by the subject. The strength of the
  refutation charge is shown by the planted-slip controls in leg E. No
  broad search and no excluded communication occurred.
- **Report written during the blind cycle and filed verbatim by the
  commissioner. Ruling: meets the contract.** The contract binds the report's
  content and its independence, not who places the file. The text is the
  reviewer's own: the filed `report.md` is byte-identical to the returned
  text. The filing happened after the verdict, so nothing reached the blind
  review before it, and filing adds no mathematical content. The
  commissioner's role was clerical. The independent code and output are in
  the durable home. The filing fact must be stated on this folder's index
  page (filing conditions below).
- **Subject unchanged.** Confirmed as stated under "Subject" above.

## (4) Reruns

All runs on 2026-10-07 from the repository root, with bytecode writing
disabled so that no subject folder gained a cache:

- `uv run --no-sync python wiki/theory/models_computation/L20_dk_exactly_regular/evidence/main.py`:
  44 checks pass, exit 0, 6.9 s.
- The same with `--quick`: 22 checks pass, exit 0.
- `uv run --no-sync python wiki/theory/models_computation/L20_dk_exactly_regular/evidence/verify/refutation_review_2/review_leg.py`:
  92 checks pass, exit 0, 10.2 s. Its output is identical, line for line, to
  the filed `review_leg_output.txt`, which confirms the report's "92 checks
  with none failing".
- The author's builder reproduces the proof's "constructed" column (14, 26,
  74, 266, 1034, 4106, 16394, 65546, 262154) and gives the M_c = 1 classes as
  exactly c = 0 and c = 1 at every even k <= 18, as the report says.
- My own check, `grader_check.py` in this folder, output
  `grader_check_output.txt`: 40 checks pass, exit 0, about 3 s. Rerun with
  `uv run --no-sync python wiki/theory/models_computation/L20_dk_exactly_regular/evidence/verify/refutation_review_2/grader_check.py`.
  It imports nothing from the repository, the author evidence or the
  reviewer's leg.

## (5) Re-derivations

**Affine identity and Terras step (Step 0).** For a length-j prefix with a
odd steps, 2^j T^j(n) = 3^a n + rho, where an even letter leaves rho
unchanged and an odd letter at position i sends rho to 3 rho + 2^i. So
rho >= 0. Moving n by 2^j inside the class moves T^j(n) by 3^a, which is
odd, so the next parity splits each class mod 2^j into its two lifts. Hence
the length-j prefix of n depends only on n mod 2^j, and every n = c (mod
2^k) shares c's prefixes up to length k.

**Threshold form (Step 1).** T^j(n) < n iff n (2^j - 3^a) > rho, after
multiplying by 2^j > 0. d = 2^j - 3^a is never 0 for j >= 1. If d < 0 the
left side is negative and rho >= 0, so no n >= 1 descends at step j; this is
exactly where b = +1 is used, and the Scope paragraph restricts to (3, +1).
If d > 0, n > rho/d iff n >= floor(rho/d) + 1 for integers n. Each step is
an equivalence, so the union of Step 2 is D_k exactly, and every N_p >= 1.

**Collapse and M_c (Step 3).** Within a class mod 2^k, membership is the
disjunction of n >= N_p over the class's dip levels, which is n >= N_c;
with no dip level it is empty. With n = c + m 2^k and 0 <= c < 2^k, the
condition is m >= ceil((N_c - c)/2^k), clamped at 0. For c = 0 the member
m = 0 is n = 0, outside the domain; N_0 >= 1 gives M_0 >= 1, so it is
excluded anyway. My leg G1 checks the collapse on integers rather than on
class representatives: for every k = 1..18, the orbit oracle agrees with
"dip level and n >= N_c" on every n <= 2^15 and on 3000 fixed pseudo-random
n below 2^256. A non-strict threshold floor(rho/d) is caught by the same
comparison.

**Construction.** The first k letters are the low k bits, so the trie
identifies c. A word shorter than k is accepted iff its top bit is 1 and its
value lies in D_k. Past the trie, LSB-first comparison of the high part m
with M_c is right because each new letter is more significant than all
earlier ones: b > mu forces "greater", b < mu forces "less", b = mu keeps
the relation. The clamped form follows from v = b + 2v': v >= t iff
v' >= ceil((t - b)/2). Sharing a comparator across classes with equal M_c is
sound because the residual after the trie depends only on M_c and the last
letter.

**k = 2 by hand.** Even n descend at step 1. For n = 4q + 1, T(n) = 6q + 2
and T^2(n) = 3q + 1 < n iff q >= 1. For n = 4q + 3, T(n) = 6q + 5 is odd and
larger, so no descent by step 2. So D_2 = evens together with
{n = 1 mod 4, n >= 5}, whose language is 0(0|1)*1 union 10(0|1)*1 (G3 checks
this against the oracle on every word of length <= 12). Its residuals are
the language itself (empty word), (0|1)*1 (after "0"), (0|1)*1 plus the
empty word (after "01"), 0(0|1)*1 (after "1") and the empty set (after
"11"). They are pairwise distinct: "101" separates the first from
0(0|1)*1; "1" lies only in the two (0|1)*1 forms; the empty word lies only
in the third. Every other prefix reduces to one of them. So 5, matching the
table and pinning the dead-state-included convention.

**Minimal sizes by a third primitive (G2).** The author uses Moore
refinement and the reviewer Hopcroft splitting. I minimised the tail of
residual-threshold states (t, last) by pairwise table filling, registered
each tail class by its signature (accepting, class of 0-successor, class of
1-successor), and then hash-consed the trie bottom up from depth k - 1, so
that a trie node equivalent to a tail state reuses that class. With
successor classes exact, equal signatures mean equal residuals and distinct
classes have distinct signatures. The classes reachable from the start
number 5, 7, 10, 25, 38, 75, 118, 352 and 645 at k = 2..18 even, as
asserted. The count can fail: dropping canonicity on the tail changes the
k = 4 count to 10, and raising M_c from 0 to 1 at class 128 changes the
k = 8 count to 32.

**M_c census.** At every even k <= 18 the distinct values of M_c over
classes with a dip level are exactly {0, 1} (G1); odd k is reported only, as
the statement asserts nothing there.

**The reviewer's findings.** F1 is correct: for p = "010" (j = 3) the class
is n = 2 (mod 8), with a = 1, d = 5, rho = 2 and N_p = 1. The member 2 has
the two-letter word "01", which "fix the low j bits" does not produce. The
conclusion stands, since a class's encoding set differs from the described
one by at most the word of s_p, and the construction handles short words in
the trie. F2 is correct: the frozen evidence holds only the relation-state
comparator, so the proof's "two independent implementations of it agree" has
no support inside the subject; the equivalence itself is the one-line
identity above. Neither touches the `statement:` field, and neither is a
checklist failure.

**Verifier quotations.** The frozen subject quotes no verifier ruling. The
card's current Standing paragraph describes the 2026-09-18 record, not this
one, so the check against this report applies when the card is updated
(filing conditions below).

## (6) Grade

**PASS.** The assignment meets the exclusions, every report contract part is
present, the independence record is complete, the disclosed exposure is
immaterial, and the verbatim filing meets the contract. The verdict
**refutation-failed** is borne out: the regularity proof is complete and
exact, the collapse and M_c formula re-derive, and the M_c census and all
nine minimal counts reproduce by three distinct minimisation primitives.
Dependency standing at filing, 2026-10-07: vacuous, no premise consumed.

**Tier asserted: 1** for L20's statement as frozen on 2026-10-07.

## Filing conditions

1. This folder gains an index page that names the report, this grade, the
   leg and the grader's check with their rerun lines; states that the report
   was returned as text and filed verbatim by the commissioner on 2026-10-07
   at 21:38 UTC, before the grade; states the reviewer's directory-listing
   exposure and this grade's ruling that it is immaterial; and states that
   the extraction `tmp/review_L20/subject.md` was ignored scratch, with the
   subject being the named paths as they stood on 2026-10-07.
2. The card's Standing paragraph cites this grade and `report.md` as the
   tier-1 acceptance of the statement as frozen on 2026-10-07; names the
   reviewer and grader by role and model (fresh-context sessions, Opus 5.5);
   carries the verdict as refutation-failed in full; states the exposure and
   its ruling; and states that the 2026-09-18 record covers the statement
   before its 2026-10-07 repair and warrants no tier for the current
   statement. Its sentences characterising this review must match the report
   and this grade.
3. Recommended, not required for the acceptance: the two proof wording
   repairs below. Made exactly as written and disclosed on the card, each
   leaves this acceptance in force under "Grading and claim standing".
   - F1, `_proof.md` Step 2: replace "(fix the low j bits, accept any
     canonical continuation)" with "(the canonical words of length >= j whose
     first j letters are the low j bits of s_p, together with the word of
     s_p when it is shorter than j letters)".
   - F2, `_proof.md` Construction: delete "because two independent
     implementations of it agree" from "worth recording because two
     independent implementations of it agree:", so that it reads "worth
     recording:".
