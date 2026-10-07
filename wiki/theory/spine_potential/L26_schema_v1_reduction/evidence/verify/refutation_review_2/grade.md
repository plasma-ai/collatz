---
name: theory/spine_potential/L26_schema_v1_reduction/evidence/verify/refutation_review_2/grade
title: Grade of the second L26 refutation-charge review
desc: |
  Grade of the second L26 refutation-charge review, of the statement
  repaired on 2026-10-07, by a separately spawned fresh-context grader
  (Claude Opus 5.5): assignment, contract, independence and verbatim-filing
  checks, a materiality ruling, hand re-derivations, reruns of the author
  evidence and the reviewer's legs, and the grader's own exact checks;
  grade PASS; tier 1 asserted as of 2026-10-07, in force only while L24
  and L25 stand at tier at least 1 with no stale mark.
tags: []
sources: []
created: 2026-10-07T21:44:03Z
updated: 2026-10-07T21:44:03Z
---

# Grade of the second L26 refutation-charge review

***

- **Grader:** separately spawned fresh-context session, Claude Opus 5.5.
  Distinct from the author and from the reviewer; given only this grading
  assignment.
- **Report graded:** `report.md` beside this grade (reviewer: fresh-context
  session, Claude Opus 5.5; verdict **refutation-failed**), with its legs
  `legs.py` and their quoted output `legs_output.txt`. Filing facts: the
  reviewer returned the report's full text as its assignment asked, because
  the session's tool harness did not let it write report files, and the
  commissioner filed that text verbatim as `report.md` on
  2026-10-07T21:38Z, before this grade. The reviewer wrote `legs.py` and
  `legs_output.txt` into this folder itself.
- **Subject:** L26 (schema v1 reduction) as frozen on 2026-10-07, after the
  repair of that day that defines rho_c inline in the statement's (C4): the
  `statement:` field of
  `wiki/theory/spine_potential/L26_schema_v1_reduction/_index.md` (the card
  has no Conventions or Scope paragraphs),
  `wiki/theory/spine_potential/L26_schema_v1_reduction/_proof.md`, the
  evidence program
  `wiki/theory/spine_potential/L26_schema_v1_reduction/evidence/main.py`
  (the evidence `_index.md` and `evidence/verify/` excluded), the statement
  fields of `wiki/theory/spine_potential/L24_windowed_descent_schema/_index.md`
  and `wiki/theory/spine_potential/L25_reaching_one_equivalence/_index.md`
  and their standing rows, and no library sources. The commissioner's
  extraction was `tmp/review_L26/subject.md`, an ignored working file that
  does not survive in a clone.
- **Law read:** `docs/verification.md` whole and `docs/anatomy.md`
  "Tiers", as they stood on 2026-10-07.
- **Grader code:** `grader_checks.py` beside this grade. Rerun from the
  repository root with
  `python3 wiki/theory/spine_potential/L26_schema_v1_reduction/evidence/verify/refutation_review_2/grader_checks.py`;
  it prints `grader checks: PASS` and exits 0 in about 5 s. Standard
  library, exact integers and Fractions, deterministic.

## Grade

**PASS.**

## Tier

**Tier 1 asserted** for the whole statement field of L26 as frozen on
2026-10-07, with `_proof.md` and `evidence/main.py` as they stood that
day. This is a refutation-charge whole-claim review with verdict
refutation-failed and grade PASS, so under `docs/verification.md`
"Independence and the assignment" this PASS is the tier-1 acceptance: the
card records tier 1 citing this grade and the report, and asserts no tier
of its own. The assertion is in force only while L24 and L25 stand at tier
at least 1 with no stale mark in the live ledger (Condition 1).

This is a fresh blind review of a repaired statement. Under
`docs/verification.md` "Grading and claim standing", the change to the
`statement:` field on 2026-10-07 made the repaired statement a new frozen
subject, so the earlier record `evidence/verify/refutation_review/`
warrants no tier for it. This record is the one that does.

**Tier 2 not asserted.** The review read no Lean file and is not a
fidelity audit of `Collatz.L26.claim`.

## 1. Assignment check

I checked the assignment as quoted to me against the seven required items
and the exclusions.

1. **Refutation charge:** present.
2. **Statement, convention and consumed rows:** the whole statement field
   with its in-statement convention, carried in the extraction; premises
   L24 and L25. I derived the consumed rows from the frozen bytes myself.
   The statement names no claim. The proof consumes L25's definitions of
   Syr, v and blocks and its certificate-transfer corollary, and L24's
   schema. L27 appears only in Remarks 2 and 4, as the emptiness result
   and as a consumer. No proof step rests on it, and the emptiness it is
   cited for holds by (C1) and (C2) alone (section 4, G1). The list L24,
   L25 is complete.
3. **Exact subject:** repository-relative paths, the freeze date
   2026-10-07 and the extraction path. The extraction follows the cut: it
   carries the statement field, notes the absence of Conventions and Scope
   paragraphs, carries the proof and the premise statement fields and
   rows, and names the evidence program. It omits the card's Standing,
   Status, History and Roadmap, its tier, and every earlier review. It
   also omits the whole evidence `_index.md`, not just its sentences
   recounting the earlier review. Besides those sentences, that page holds
   only a generated link row and the run line "Run `python3 main.py` (or
   `--quick`); exit 0 = green". Dropping it narrows the subject and does
   not touch the statement or proof. The run line is therefore outside
   this acceptance, though the reviewer's and my reruns agree with it.
4. **Law:** `docs/verification.md` whole and `docs/anatomy.md` "Tiers".
   Present, without a shortened substitute.
5. **Durable home:** `evidence/verify/refutation_review_2/`. Present.
6. **Dependency standing at verdict filing:** present.
7. **Cycle type:** a single claim, a fresh blind cycle on a repaired
   statement. No batch reproduction leg is owed. No prior-cycle attacks
   were supplied, which is correct: this is a fresh review of a new frozen
   subject, not a second cycle on the same subject, so the second-cycle
   disjointness rule does not bind.

**Exclusions.** The assignment supplies no plans, motivating narrative,
sibling verdicts or earlier reports. It mentions that the statement was
repaired, which carries no mathematical content and is needed to fix the
subject. The assignment meets the exclusions.

**Extraction fidelity.** I compared the extraction with the tree on
2026-10-07 at about 21:44Z. Its statement section equals the card's
`statement:` field exactly. Its proof section equals the body of
`_proof.md` exactly (7,118 characters after stripping). The L24 and L25
statement sections equal those cards' `statement:` fields. The L24 and L25
rows equal lines 39 and 40 of `wiki/standing.md`. The card was last
changed at 21:09:10Z and `_proof.md` and `main.py` at 21:03Z, all before
the extraction was written, so the frozen text is the current text.

## 2. Contract check

Every part of the report contract is present and identifiable.

- **Subject block:** reviewer role, fresh context and model; the frozen
  subject by paths and date; the claim scope as a conditional with the map
  tag `[map: Syr -> C]`; the code location and rerun lines for both
  programs. Present.
- **Independence section:** separation from authorship, material read and
  not read, an unchanged-subject statement, and the exposure disclosure.
  Present; ruled on in section 3.
- **(a) Restatement:** in the reviewer's words. It keeps every datum, each
  of (C1) to (C5) including the newly inline rho_c with s_0 = 0, the
  quantifier "for every integer n >= 1", and the conditional shape. I
  checked it against the statement field. Present and faithful.
- **(b) Checklist verdicts:** all seven canonical failure modes, all twelve
  shared named patterns and the Collatz-specific 2-adic conjugacy item
  carry explicit verdicts. Inapplicable items are marked inapplicable.
  "Verifier quotations" is correctly left to the grader, and the two
  neighbouring disciplines are addressed. Present and complete.
- **(c) Weakest steps:** three, re-derived in the reviewer's words:
  semantic (C2) against iterated (B1); gauge legibility with the two-way
  (C4) equivalence; the discretized potential with its stall guard and the
  fit to L24 and L25. Present.
- **(d) Strongest attack:** the search for a member above N** where the
  integer descent fails while the rational obligations hold, by stalling,
  a wrong gauge read or a ceiling slip, run through leg B, with five
  further attacks. It failed, and the report says why. Present and
  serious.
- **(e) Dependencies:** L24 and L25 load-bearing, both `proved`, tier 1,
  no stale mark, read from the live `wiki/standing.md` at filing and
  matched to the extraction. L27 is correctly classed as not an (e)
  citation. Present.
- **Verdict:** **refutation-failed**, spelled in full throughout. Present.
- **Findings:** F1 and F2, each located, with witness, severity and a
  suggested repair. Both are confirmed in section 4.

**Verbatim filing.** I compared `report.md` byte for byte with the
reviewer's returned text kept by the commissioner outside the repository:
identical (21,008 bytes). It is also identical to the reviewer's own draft
in the ignored working folder `tmp/review_L26/`, written at
2026-10-07T21:28Z, ten minutes before filing. The commissioner added,
removed and changed nothing. **Ruling:** a report written by the reviewer
during the blind cycle and filed verbatim by the commissioner meets the
contract. The contract governs who writes the report and what it
contains, not who places the bytes in the tree. Placing an unaltered text
is a mechanical act that adds no reasoning, and the reviewer's code, the
other part of the durable record, the reviewer filed itself. The report's
own statement that its only writes were the record folder and the
scratch folder agrees with the file times. The record's index page must
state these filing facts (Condition 2).

## 3. Independence check

The reviewer is a fresh-context session, not the author, given only its
assignment. It read the extraction, the two law pages, `main.py`,
`_proof.md` (inside the subject, to confirm the extraction), and the L24
and L25 rows of `wiki/standing.md` and `wiki/lemmas.md`, which item 6
authorizes. It did not open the L26 card file. Nothing reconciling or
encouraging reached it before its verdict.

**Disclosed exposure.** The report discloses three things outside the
strict read set. A directory listing showed the names
`evidence/_index.md`, `evidence/verify/_index.md` and
`evidence/verify/refutation_review/`, with no contents read. Reading
`wiki/standing.md` showed its first rows (L1 to L14), and a search for the
stale mark showed the rows of L302, L303 and L585. The reviewer judged
these immaterial and left the ruling to the grader.

**Materiality ruling: immaterial.** By the content test, nothing in the
report could only have come from this material. The folder names show
only that an earlier review exists, which the assignment's home
`refutation_review_2/` and the phrase "fresh blind cycle on a repaired
statement" already tell the reviewer. The rows of L1 to L14, L302, L303 and
L585 concern unrelated claims and carry no mathematics of L26. Neither the
direction of any attack nor the strength of the refutation charge
followed from them. Every attack in the report comes from the statement,
the proof, `main.py` and the law pages. F1 overlaps a finding of the
earlier cycle that the reviewer could not have read, and the report
derives it afresh by leg A from Remark 4's own text. Independence is met.
The record's index page and the card's Standing paragraph must state the
exposure and this ruling (Condition 2 and Condition 3).

## 4. Mathematical check

### Hand re-derivations

**Semantic (C2) equals iterated (B1).** Take the class r mod 2^d. Its
members are n = r + 2^d s for integer s, and 3n + 1 = (3r + 1) + 3 2^d s.
If v2(3r + 1) < d, every member has valuation v2(3r + 1), which is (B1).
If v2(3r + 1) >= d, write 3r + 1 = 2^d u; then 3n + 1 = 2^d (u + 3s) and
u + 3s takes both parities as s runs over 0 and 1, so the first valuation
is not constant. After j determined blocks the members map onto an affine
image r_j + 3^j 2^{d - s_j} s with odd coefficient, and the same argument
repeats. Hence "class-determined" in the statement is iterated (B1) in the
proof, and each step has v_i < d - s_{i-1}, so s_c <= d_c - 1 is implied.
The argument holds for negative members as well, so reading "the odd
integers" over all of Z changes nothing.

**Gauge legibility and the (C4) equivalence.** With d_c >= tau, every
member has n = r_c mod 2^tau. Iterated (B1) puts Syr^{L_c}(n) in a class
mod 2^{d_c - s_c}, and d_c - s_c >= tau fixes its residue mod 2^tau. So
Phi(n) = n g_start and Phi(n') = n' g_end for n' = Syr^{L_c}(n). By (B2)
with the class's valuations, n' = (3^{L_c} n + rho_c)/2^{s_c}, and the
statement's inline rho_c is exactly (B2)'s rho with s_0 = 0. Multiplying
n' g_end <= q n g_start by 2^{s_c} > 0 gives the equivalent
rho_c g_end <= n K_c. With K_c > 0 this is n >= rho_c g_end / K_c. For an
integer n this holds exactly when n >= ceil(rho_c g_end / K_c), and the
outer max(1, .) only raises the threshold for a positive start. So the
obligation holds at every member n >= N_c and fails at every member below
the exact bound.

**Discretization, descent and the guard.** Psi(n) is the least t >= 0
with Phi(n) <= gmax q^{-t}. It exists because q^{-t} grows without bound
for 0 < q < 1, and it is a natural number. If Phi(n') <= q Phi(n) and
Psi(n) = t >= 1, then Phi(n') <= q gmax q^{-t} = gmax q^{-(t-1)}, so
Psi(n') <= t - 1. If n >= N** then n > gmax/gmin, because
floor(x) + 1 > x, so Phi(n) >= n gmin > gmax and Psi(n) >= 1.

**Fit to L24 and L25.** Take S the odd positive integers, F = Syr, t = 1,
W = N, and the potential Psi on S \ {1}. For odd 3 <= n < N**, (C5) gives
k(n) >= 1 with Syr^{k(n)}(n) = 1, which is case (a). For n >= N**, take
m(n) = L_c for the unique class of n. If 1 occurs in the window, case (a)
holds, and since Syr(1) = 1 the window then ends at 1. Otherwise
n' = Syr^{L_c}(n) is odd, not 1, hence at least 3, and Psi(n') < Psi(n),
which is case (b). L24's hypothesis holds for (odd Z_{>=1}, Syr, 1), so
L25's certificate-transfer corollary gives every C-orbit on Z_{>=1}
reaching 1. The proof is complete and uses only L24, L25 and the stated
hypotheses.

**The antecedent is unsatisfiable (observation, not a defect).** Let D be
the largest class depth and x = -1/3 mod 2^D, an odd residue. By (C1) x
lies in exactly one class (r_c, d_c), and d_c <= D gives
3 r_c + 1 = 0 mod 2^{d_c}. By the first re-derivation that class has no
class-determined first block, against (C2) with L_c >= 1. So no
schema-v1 certificate exists, for any gauge or margin, and the
implication holds vacuously as well as by its proof. The report does not
note this. That is not a defect of the review: it cannot refute the
statement, and it makes Remark 2's emptiness sentence true more strongly
than Remark 2 says. A refutation charge requires a search for errors, and
this fact is not an error.

### Reruns

- `python3 wiki/theory/spine_potential/L26_schema_v1_reduction/evidence/main.py`:
  `L26 evidence: PASS`, exit 0, 0.05 s user time. With `--quick`: PASS,
  exit 0. This matches the report.
- `python3 wiki/theory/spine_potential/L26_schema_v1_reduction/evidence/verify/refutation_review_2/legs.py`:
  `legs: PASS`, exit 0, about 9 s. Its output equals `legs_output.txt`
  line for line: leg A max excess 0, room 0 to 8; leg B 1,865 passing
  combinations, 22,308 strict Psi drops, 92 sub-bound members; leg C
  accepted=True, threshold=2.

I read `legs.py` in full. Leg A reads the shared prefix from actual
orbits of 64 members per class and compares it with the (B1) window. It
fails if they differ. Leg B computes windows, rho, K and N_c from the
statement's formulas and Psi from its definition, with a cap that raises.
It fails on a positivity, descent, legibility or exactness miss. Leg C
loads the author's checker only to exhibit F2's witness. Each leg has an
input that would make it fail.

### Grader's own checks (`grader_checks.py`)

These take routes different from both programs. rho is built by the (B2)
induction step rho <- 3 rho + 2^{s_{i-1}} and compared with the
statement's closed sum, and gauges are tuned so that thresholds are large.

- **G1, emptiness.** For 3n+1, 3n-1 and 5n+1 and every D = 1..16, the
  class of -b/a mod 2^d has members with different first valuations at
  every depth d <= D. This confirms the observation above for all three
  maps.
- **G2, exactness at large thresholds.** For 3n+1, tau = 1..4, every class
  with tau <= d <= 9, and every determined window length passing (C3), the
  gauge is set so that K_c = q 2^{s_c} / 1000. There are 5,270 such
  combinations, with bounds up to 7,437. At 139,682 class members around
  each bound, the obligation evaluated on actual orbits held exactly at
  n >= N_c and failed below. The closed sum always equalled the recursion,
  and the end residue mod 2^tau was constant. Above N**, Psi was at least 1
  and dropped strictly in all 42,160 windows not reaching 1. This covers
  the reviewer's thin sub-threshold coverage (92 members) at thresholds two
  orders larger.
- **G3, F1's figures.** Over the three maps and d = 1..10, the room
  (d - 1) - s of nonempty windows has minimum 0 and maximum 8, and
  s - (d - 1) never exceeds 0. This matches leg A.

### Findings confirmed

- **F1** is correct. `main.py` ships no probe of Remark 4's "exhaustive
  probe of all classes with d_c <= 10", and "max slack 0" is true only as
  the maximum excess s_c - (d_c - 1) = 0. The remark's mathematics is
  right. Not load-bearing.
- **F2** is correct. `check_class` slices `vs[:L]` without checking
  L >= 1, and `check_class({"r": 1, "d": 5, "L": -1}, 0, {}, Fraction(9, 10))`
  returns `(True, "ok", 2)`. An accepted negative L always stands for a
  genuine window of positive length, because an empty window gives
  K = (q - 1) g < 0, so the checker is not unsound. Remark 1's "exactly"
  overstates its input validation. Not load-bearing.

Neither finding touches the statement field or a load-bearing step.

### Dependency reading at grading

Read on 2026-10-07 at about 21:44Z. In `wiki/standing.md`, L24 and L25
read `proved`, tier 1, with no `(stale)` mark. Their cards carry
`tier: 1` and `status: proved`, and their `statement:` fields equal the
extraction. L25's own acceptance is conditioned on L24, which stands. No
dependency grade is pending. The report's reading at filing agrees.
Dependency check: satisfied.

### Verifier quotations

The L26 card's Standing paragraph does not yet mention this review. It
still describes the 2026-09-18 record as the warrant and its subject as
"the current text", while also disclosing the 2026-10-07 repair of the
statement field. Under the law, that repair ended the old record's
warrant for the statement. Condition 3 reconciles this.

## Conditions

1. **Premise standing.** This acceptance is in force only while L24 and
   L25 stand at tier at least 1 with no stale mark in the live ledger.
   Both do on 2026-10-07. If either later reads tier 0 or carries a stale
   mark, this condition takes the acceptance out of force and the card
   says so. If either is refuted or returns to open, L26 becomes stale
   under the standing rules.
2. **Record filing.** The record's index page names the subject by the
   paths above and the date 2026-10-07. It names the reviewer and the
   grader by role and model only. It states the filing facts: the
   reviewer returned the report's text, the commissioner filed it verbatim
   on 2026-10-07T21:38Z, and the grader confirmed byte identity. It states
   that the extraction `tmp/review_L26/subject.md` was an ignored working
   file that does not survive in a clone, and that the grader confirmed on
   2026-10-07 that its statement, proof and premise sections equal the
   tree. It states the disclosed exposure and the grader's immateriality
   ruling. It retains `legs.py`, `legs_output.txt` and `grader_checks.py`
   beside the report and this grade.
3. **Card reconciliation.** In the same change, the Standing paragraph
   cites this grade and `report.md`, records tier 1 citing this grade
   without asserting a tier of its own, and quotes the verdict as
   **refutation-failed** in full. It states that the earlier record
   `evidence/verify/refutation_review/` reviewed the statement as it stood
   on 2026-09-18 and warrants no tier for the repaired statement. It states
   the exposure and the ruling, and Condition 1. It may add the
   observation that (C1) and (C2) alone make the antecedent unsatisfiable;
   the card already records it from the earlier cycle. Reconcile the
   Roadmap's tier-1 item to cite this record. Tier 2 stays open.
4. **Reviewed bytes.** The acceptance applies to the statement field,
   `_proof.md` and `evidence/main.py` as they stood on 2026-10-07, not to
   the evidence `_index.md`. Repairs of F1 and F2 are confined to bytes
   outside the `statement:` field and leave the acceptance in force when
   made as specified here and disclosed on the card as the place where the
   current text differs from the reviewed text. For F2: `check_class`
   rejects any L that is not an integer at least 1. For F1: ship the probe
   of Remark 4 in `evidence/main.py` and replace "max slack 0" with
   "attained (minimum room 0)". Any change to the `statement:` field needs
   a fresh blind review.
5. **Tier 2.** Not asserted. It needs an independent whole-statement
   fidelity audit of `Collatz.L26.claim`, its own grade, and the
   non-author clean-checkout Lean gate at promotion.
