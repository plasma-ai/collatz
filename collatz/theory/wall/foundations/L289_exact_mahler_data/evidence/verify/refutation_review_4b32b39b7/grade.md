---
name: theory/wall/foundations/L289_exact_mahler_data/evidence/verify/refutation_review_4b32b39b7/grade
title: 'Grade of the L289 (exact Mahler data) refutation-charge review'
desc: |
  Grade of the L289 refutation-charge whole-claim review at subject
  revision 4b32b39b7 by a separately spawned fresh-context session:
  contract and independence checks with the content test, the grader's own
  re-derivation of the cylinder generating function, the recurrence and
  the level-m valuation-bound induction, a third-route recomputation,
  reruns of the author evidence, the reviewer's leg and the eleven planted
  controls, and rulings on the two consequence-sentence findings.
tags: []
sources: []
created: 2026-09-18T20:23:25Z
updated: 2026-09-18T21:07:25Z
---

# Grade of the L289 (exact Mahler data) refutation-charge review

***

Grader: separately spawned fresh-context session, Claude Fable 5.1. Role:
grader under the Collatz corpus verification contract, distinct from the author
and from the reviewer; spawned separately with only this assignment.

- **Report graded:** `report.md` in this folder (read at grading time from
  the reviewer's scratch folder, its programs under `work/` beside it; filed
  flat here) (the reviewer's report; reviewer: fresh-context session, Claude
  Fable 5.1; verdict **refutation-failed**). At filing the report and this
  grade sit together under the claim's `evidence/verify/`.
- **Subject:** L289 (exact Mahler data) frozen at revision `4b32b39b7`
  (`4b32b39b725ee42af9a3d2dfdacdfcc00bab1495`), read from the read-only
  review worktree (HEAD resolves to that commit; clean status).
  Repository-relative paths:
  `collatz/theory/wall/foundations/L289_exact_mahler_data/_index.md` (the
  `statement:` field with its Conventions and Scope paragraphs),
  `collatz/theory/wall/foundations/L289_exact_mahler_data/_proof.md`,
  `collatz/theory/wall/foundations/L289_exact_mahler_data/evidence/_index.md`,
  `collatz/theory/wall/foundations/L289_exact_mahler_data/evidence/main.py`;
  premise `collatz/theory/wall/foundations/L30_golden_mean_conjugacy/_index.md`
  (statement field) and the L30 row of `collatz/standing.md`. No
  `evidence/verify/` folder exists under L289 at `4b32b39b7`.
- **Review kind:** refutation-charge whole-claim review of the statement,
  proof and evidence. L289 has no `lean` field and names no Lean declaration;
  this is not a fidelity audit and tier 2 is not in question.
- **Law read by the grader:** `wiki/verification.md` (Independence and the
  assignment; Report contract; Grading and claim standing; Audit checklist;
  Collatz-specific) and `wiki/anatomy.md` 'Tiers', both at `4b32b39b7`.

## Grade

**PASS.**

## Tier asserted

**Tier 1.** The review is a refutation-charge whole-claim review under the full
contract, its verdict is refutation-failed, and this grade is PASS; under
`wiki/verification.md` (Independence and the assignment; Grading and claim
standing) this PASS is the tier-1 acceptance of L289 at `4b32b39b7`. The card
records tier 1 citing this grade and asserts none of its own.

**Tier 2 is not applicable.** L289 has no Lean declaration; no kernel proof
exists to pair with a fidelity audit.

## (1) Contract check

Every required part is present and identifiable:

- **Subject block:** reviewer role and model; frozen revision (short and full
  hash, worktree location, clean status); the extraction folder and its six
  files with the repository-relative paths each was taken from; exact claim
  scope and convention (map bracket, `tools` fixing the map on Z+, 2-adic
  extension per L30); reviewer code location with rerun instructions and
  timings; author evidence rerun lines with their outputs.
- **Independence section and Independence facts:** both present; see (2).
- **(a) Restatement:** present, in the reviewer's words, clause by clause
  (setting, (1), (2), (3) with gloss and parenthetical, (4) with (4a)-(4d)),
  preserving every quantifier ("for every m >= 1 and every 0 <= r < 2^m",
  "for every k with c_k(f) != 0", "for each fixed m") and the convention and
  Scope.
- **Attacks:** A1-A11, each named with an outcome.
- **(b) Checklist verdicts:** all seven canonical failure modes receive an
  explicit verdict; of the named patterns, Model-class transport, Uniformity,
  Extremal claims, Consequence sentences and Carry hypotheses receive explicit
  verdicts, and the Collatz-specific 2-adic conjugacy item is answered under
  the label "shift/integer wall" ("the statement makes no claim across the
  wall and I found none implied"). Seven named patterns have no line of their
  own in (b); see the blemish recorded under (4) and the grader's verdicts
  supplied there.
- **(c) Weakest steps:** three, re-derived (the (3) induction's second case,
  the (2) series regrouping, the (4) exchange of sums).
- **(d) Strongest attack:** counterexample search against the (3) valuation
  bound by a structurally different route, with why it failed (the induction
  closes for every m, r, k).
- **Numbered findings:** F1-F6, each with severity and load-bearing status.
- **(e) Dependencies and dependency standing:** L30 identified as the only
  consumed premise, its consumed clause named, its frozen standing row read
  (proved, tier 1, no stale mark), the live reading deferred to the grader.
- **Verdict:** refutation-failed, spelled in full everywhere it appears.
- **Limitations:** present, seven items.

## (2) Independence check

- The report discloses its allowed material (the extraction folder,
  `wiki/verification.md`, `wiki/anatomy.md` 'Tiers', `tools/` in the frozen
  worktree) and its actually-read material (the six extraction files, the two
  law pages, and `tools/__init__.py`, `tools/core/harness.py`,
  `tools/core/dyadic.py`, `tools/core/maps.py`). No tree search was run.
  Reading the shared package the evidence imports is necessary to run the
  evidence and exposes no author narrative about L289.
- No delegation, no subagents, no messages sent or received, nothing edited in
  either tree.
- **Disclosed exposure and ruling.** The report discloses that the assignment
  text carried the preparer's clause-by-clause scope summary and a list of
  suggested attack surfaces. A refutation charge naming attack surfaces is
  part of what the assignment must contain, not an exclusion; a scope summary
  is admissible alongside the frozen statement, which the reviewer restated
  from the frozen bytes. Content test: nothing in the report could only have
  come from that text; both findings (F1, F2) arise from attacks the report
  says the list did not name (the prefix witness; the K = 0 window), and
  every mapped clause traces to the frozen statement. Ruling: immaterial.
- Content test against excluded material: nothing in the report could only
  have come from the card's Significance, Standing or Roadmap text, from L290's
  pages, from research pages, or from any review or grade. L290 is named in
  the report only as "the consumer named in the Scope paragraph", which is
  where the frozen Scope names it. The L30 clause numbering (i)-(v) comes from
  the supplied L30 statement field.
- Frozen subject unchanged and extraction faithful (grader's non-blind check):
  the worktree HEAD is `4b32b39b725ee42af9a3d2dfdacdfcc00bab1495` with a
  clean status; the extraction's `_proof.md`, `evidence/_index.md` and
  `evidence/main.py` are byte-identical to the subject files (`cmp`); the
  extraction's statement text is identical to the card's `statement:` field,
  its Conventions and Scope paragraphs are identical to the card's, and it
  carries no Standing, Roadmap, Significance or tier text; the premise file
  holds L30's statement field verbatim with its standing (proved, tier 1) and
  no other card text; the `standing_rows.md` row matches `collatz/standing.md`
  at `4b32b39b7`. The `depends_on: [L30]` list is the frozen card's; I find no
  other ledger row cited in the statement or proof.

Independence is established on the report's disclosures.

## (3) Mathematical check by the grader

I did not take the verdict on trust. I re-derived the two most load-bearing
steps from the frozen proof, recomputed by a third route, reran the author's
evidence, and reran the reviewer's code and planted controls.

**Step 1 (the cylinder generating function and the recurrence (*)),
re-derived.** With c_k(f) = sum_{j<=k} (-1)^(k-j) binom(k,j) f(j), summing
against T^k and exchanging the two finite-per-coefficient sums gives
sum_k c_k T^k = sum_j f(j) T^j (1+T)^(-(j+1)), using
sum_{i>=0} binom(i+j, j) (-T)^i = (1+T)^(-(j+1)). For f = 1_{j == r mod M},
M = 2^m, put z = T/(1+T): the sum is (1+T)^(-1) z^r / (1 - z^M) =
T^r (1+T)^(M-r-1) / ((1+T)^M - T^M), and M - r - 1 >= 0 because r <= M - 1.
The denominator D(T) = (1+T)^M - T^M = sum_{i=0}^{M-1} binom(M, i) T^i has
degree M - 1 and D(0) = 1; the numerator has degree r + (M - r - 1) = M - 1.
Hence [T^k](c(T) D(T)) = 0 for k >= M, which is the integer recurrence
c_k = - sum_{i=1}^{M-1} binom(M, i) c_{k-i}. Sound; agrees with the proof and
with the reviewer's A3.

**Step 2 (the level-m valuation lower bound), re-derived.** Let s = 1/2^(m-1)
and phi(k) = ceil((k - M + 1) s). Base: for k <= M - 1, phi(k) <= 0 and c_k is
an integer, so v_2(c_k) >= 0 >= phi(k) whenever c_k != 0. Step, k >= M: by
(*) and Kummer, v_2(c_k) >= min over i in [1, M-1] with c_{k-i} != 0 of
(m - v_2(i)) + v_2(c_{k-i}) >= min_i (m - v_2(i)) + phi(k - i) (strong
induction; terms with c_{k-i} = 0 only raise the minimum). It suffices that
phi(k) - phi(k - i) <= m - v_2(i). Ceiling subadditivity gives
phi(k) - phi(k - i) <= ceil(i s), which is 1 for 1 <= i <= 2^(m-1) and 2 for
2^(m-1) < i < 2^m (since 0 < i s < 2). Case i <= 2^(m-1): v_2(i) <= m - 1, so
m - v_2(i) >= 1. Case 2^(m-1) < i < 2^m: i is not a power of two, so
i = 2^a u with u >= 3 odd and 2^a <= i/3 < 2^m/3 < 2^(m-1), giving
a <= m - 2 and m - v_2(i) >= 2. The induction closes for every m >= 1, every
r and every k; the argument never uses r. Sound; agrees with the proof and
with the reviewer's A4 and (c)1. The m = 1 case reads c_k = -2 c_{k-1},
phi(k) = k - 1, consistent with (1).

**Spot checks of the other displays.** (2): the pointwise identity holds on
both classes (x/2 on evens; x/2 + 5x/2 + 1 = 3x + 1 on odds); by hand from
C(0..3) = 0, 4, 1, 10, c_2 = 1 - 8 + 0 = -7 = -(2^(-1))(14) and
c_3 = 10 - 3 + 12 = 19 = 2^0 (19), matching the closed form. (4): for a
nonnegative integer j, C(j) is a nonnegative integer, binom(C(j), m) = 0 for
m > C(j), so the inner Mahler series is finite and the exchange is trivial;
C(j) <= 3j + 1 <= 3k + 1 for j <= k gives the band. (4c): x -> binom(C(x), m)
is continuous Z_2 -> Z_2, so its Mahler coefficients, the column entries,
tend to 0. (1): with u = -1, |u - 1|_2 = 1/2 and |binom(x, k)|_2 <= 1 on Z_2,
so the series converges uniformly, agrees with (-1)^x on Z_{>=0}, and
uniqueness of the Mahler expansion gives c_k(pi_1) = -(-2)^k/2.

**Grader's third-route recomputation** (`grader_checks.py`, exact integers and
Fractions, standard library only, exit 0, 3.3 s): the cylinder coefficients
generated by the recurrence (*) seeded with the M directly computed values
c_0..c_{M-1} reproduce the direct finite differences for every r, m <= 5,
k <= 300 (a route distinct from both the author's series division and the
reviewer's polynomial powering mod x^M - 1); the valuation bound holds at
every nonzero coefficient in that range; series times denominator equals the
displayed numerator at m = 3, r = 5; the induction-step inequality
m - v_2(i) >= ceil(i/2^(m-1)) holds for all 0 < i < 2^m, m <= 16; Kummer to
m = 12; the C-step closed form and odd-k valuation to k = 80; the parity
closed form to k = 80; the band to k <= 40 over thirty extra columns; both
(4d) transforms as polynomial identities at 33 rational points including
negative and non-integer y, m <= 15; the attainment counts 199, 148, 145, 140
under the evidence's index convention; and the F1 and F2 witnesses (below).

**Author evidence rerun.** From the frozen worktree with its `tools/` on
`PYTHONPATH`: `main.py --quick` exits 0 with "ALL CHECKS PASS (18 checks)";
`main.py` exits 0 with "ALL CHECKS PASS (24 checks)". Every check listed in
`evidence/_index.md` appears in the program in the stated order; the program
computes every check live from finite differences and exact series
arithmetic, with no cached summary read. The worktree status stayed clean.

**Reviewer code rerun.** `work/independent_checks.py`: exit 0, "ALL REVIEWER
CHECKS PASS", 4.6 s. I read the code: Mahler coefficients by a forward
difference table, cylinder coefficients by (x - 1)^k reduced mod x^M - 1,
generating functions verified by multiplication, transforms at rational
points; structurally different from the author's alternating binomial sums
and series division, as the report says. `work/planted_controls.py`, run from
a grader scratch copy so nothing under the reviewer's folder or either tree
was touched: all eleven controls behaved as the report states (M01-M10 exit
1 in both modes with the named check failing; M11, the loosened bound, exits
0 as a lower-bound check must). I read each mutation string against the
frozen `main.py`; each is the single edit the report describes.

**Finding F1 ((3) consequence sentence) ruled on.** The reviewer is right on
the mathematics. Literally, "no finite set of Mahler coefficients constrains
[the level]" is false: the prefix (c_0, c_1, c_2) = (0, 1, -1) is realized by
the level-2 function with values 0, 1, 1, 0 on 0..3 and by no level-1
function, since every a + b pi_1 has c_2 = -2 c_1 (verified by hand and in
`grader_checks.py`); the section's own m = 1 bound is that constraint in
contrapositive. Under the natural reading -- no finite set of coefficients
determines the level or bounds it above -- the sentence is true by the
reviewer's construction (f + 1_{(2^L - 1) + 2^L Z_2} shares c_0..c_K with f
and has level L for any L with 2^L - 1 > K, L > level(f)), and the first
half ("an invariant of the TAIL") is true because two locally constant
functions with equal tails differ by a locally constant polynomial, hence a
constant. I rule the natural reading operative: the sentence follows "the
tail decays 2-adically at slope at least 1/2^(m-1)" and the card's
Significance paragraph glosses it as "any functional of finitely many
coefficients is blind to it", i.e. finitely many coefficients do not pin the
level down. The displayed lower bound and generating function are untouched.
The finding is a wording matter in a non-load-bearing gloss, not a defect in
the frozen statement's mathematical content; it does not make the verdict
unwarranted.

**Finding F2 ((4b) gloss "no finite window is U-stable") ruled on.** The
reviewer's witness is exact: U_{0,m} = binom(C(0), m) = binom(0, m) = [m = 0],
so c_0(f o C) = f(0) = c_0(f) and the window {c_0} is U-stable; every
composition operator fixes constants. For K >= 1 the gloss is true by
U_{k,3k+1} = 1 at odd k (verified to K = 40 in `grader_checks.py`). I rule
the gloss operative for windows K >= 1, the constants being the trivial
invariant window of any composition operator, and I record that the frozen
words, read as a strict universal over K >= 0, have the counterexample K = 0.
The displayed formula g^n(K) = 3^n K + (3^n - 1)/2 and the band are exact and
untouched. This is a wording matter in a non-load-bearing gloss; the correct
disposition is the qualifier "K >= 1", not a change to any displayed result,
and it does not make the verdict unwarranted.

**Findings F3-F6.** F3 ((2) valuation law scoped to k >= 2, inherited from
its antecedent; at k = 1 the law would read -2 while v_2(4) = 2): correct and
cosmetic. F4 (f o h is defined on 2Z_2, where the identity uses it): correct
and cosmetic. F5 (attainment counted over 2^m <= k <= 200; ">= 140" holds
under both index conventions -- my counts agree): correct; nothing false is
asserted. F6 ("level" undefined; the standard least m is the only sensible
reading): correct and cosmetic.

**Dependencies.** The proof consumes from L30 only "C is continuous on Z_2"
(L30's setting sentence and (i)), which L30's statement asserts, and
re-derives it inline. At `4b32b39b7`, `collatz/standing.md` reads L30 as
proved, tier 1, no stale mark; the L30 card's front matter agrees. The
requirement of (e) is satisfied on the frozen reading. Mahler's and Kummer's
theorems are classical citations, not ledger rows. No other ledger row is
cited in the statement or the proof.

**Verifier quotations (grader's non-blind check).** The card's Standing at
`4b32b39b7` says "Recorded at tier 0 by its author"; no verifier ruling is
quoted and no `evidence/verify/` folder exists. `evidence/_index.md` recounts
no review. Consistent.

**Consumer spot check (grader's non-blind, informational).** The Scope says
L290 uses only the lower bound. L290's `_proof.md` at `4b32b39b7` does not
cite L289 at all; L290's card lists L289 in `depends_on` and its Significance
prose paraphrases the (3) gloss ("residue level is a TAIL invariant, so
finite windows never see it"). That sentence is true under the F1 reading
recorded above and is L290's surface to audit when L290 is reviewed; it does
not bear on this grade.

## (4) Why PASS

The report meets the contract in every part, its independence facts qualify
it, and its verdict is warranted by what I checked: the generating function,
the recurrence and the valuation-bound induction re-derive cleanly; a third
exact route reproduces every displayed coefficient and count; the author
evidence, the reviewer's leg and all eleven planted controls behave exactly
as the report states; the only consumed premise stands at tier 1 and is used
within its statement. The two surviving findings are wording defects in
informal consequence glosses that the frozen Scope and proof both mark as
load-bearing nowhere; each is true under its natural reading with a one-line
argument the reviewer supplies and I verified. No defect in a displayed
formula, bound, band, transform or closed form, and no gap in the review's
coverage, was found.

**Contract blemish, recorded.** Part (b) gives no line of its own to seven
named patterns: A composition inherits its unproved premises; Reproducibility
notes are claims; Verifier quotations are claims; Verdict words spelled in
full; Certified-bracket functions fail loudly; A harness leg with no failing
input is decoration; A gate that reads caches instead of re-running is
defective. The law says silence in (b) is not a verdict. I do not void the
report on it, because the report is not silent on the substance of six of
them and the seventh is inapplicable on inspection of the frozen evidence; so
that the filed record is complete, the grader's verdicts are: composition
inherits unproved premises -- checked, absent (A10 and (e): the one consumed
clause is asserted by L30's statement and re-derived inline); reproducibility
notes -- checked, all match (both rerun lines reproduce "ALL CHECKS PASS" with
18 and 24 checks; the evidence index's check list matches the program);
verifier quotations -- grader's item by law, consistent (above); verdict
words -- complied with; certified-bracket functions -- inapplicable (exact
integer arithmetic throughout, no bracketing routine, no step cap); harness
leg with no failing input -- checked, absent (A11: ten single mutations each
fail a named check, and the one-sided lower-bound leg is shown to fail under
tightening); gate reading caches -- checked, absent (`main.py` recomputes
every check). Nothing mathematical turns on the omission. If the owner reads
"silence is not a verdict" as voiding regardless, the remedy is a (b)
supplement by a fresh-context reviewer over the same extraction; no attack
or finding would change.

## Conditions

1. **Retention at filing.** The filed record under
   `collatz/theory/wall/foundations/L289_exact_mahler_data/evidence/verify/`
   retains the report, this grade, the reviewer's `independent_checks.py` and
   `planted_controls.py` (its `SRC` and `TOOLS` constants and the report's
   rerun lines currently point at scratch folders and a worktree; rewrite them
   to repository-relative paths so the legs run from an ordinary clone), and
   the captured outputs of the author evidence in both modes, the reviewer's
   leg and the planted controls. A scratch-only copy does not satisfy the
   recomputation requirement. Records identify the subject by revision
   `4b32b39b7` and paths, with no names of people, seats, sessions or
   harnesses. The grader's `grader_checks.py` (in the grader's scratch) may be
   filed beside them as a third route; it is not required.
2. **Card reconciliation.** The card records tier 1 citing this grade, names
   reviewer and grader by role and model (fresh-context reviewer, Claude Fable
   5.1; separately spawned fresh-context grader, Claude Fable 5.1), asserts no
   tier of its own, and reconciles its Standing prose and Roadmap in the same
   change. The Standing paragraph discloses findings F1 and F2 with their
   witnesses (the prefix (0, 1, -1); the window K = 0) and the operative
   readings recorded in condition 3, and lists F3-F6 as cosmetic. The Roadmap
   item "Independent adversarial verification of the pair (this page together
   with its consumer L290)" is discharged for L289 alone by this record; L290
   remains its own subject.
3. **Readings recorded.** The acceptance covers the frozen statement under
   these readings: in (3), "no finite set of Mahler coefficients constrains
   it" means no finite set determines the level or bounds it above (a finite
   prefix can bound it below, as the section's own bound does); in (4b), "no
   finite window is U-stable" is asserted for windows K >= 1, the constants'
   window being fixed by every composition operator; in (2), the valuation
   law and the odd-k sentence hold for k >= 2 as their antecedent states; in
   (4d), f o h is read on 2Z_2. The wording repairs the reviewer proposes
   (K >= 1; "determines" for "constrains"; explicit k >= 2 and odd k >= 3;
   "with f o h read on 2Z_2"; a definition of "level") are recommended as a
   separate statement edit and recorded as a Roadmap item; they are not a
   condition of this grade, and any edit to the statement field is a new
   subject handled under the corpus's rules for changing a statement after
   acceptance, keeping this record's subject revision.
4. **Dependency at filing.** L30 read as proved, tier 1, not stale at
   `4b32b39b7`. The integrator confirms L30's live row at filing and records
   it on the filing page. Because the proof re-derives the one consumed clause
   inline, a later fall of L30 to tier 0 for want of a retained record leaves
   this acceptance in force with the premise's live standing disclosed, per
   the grading law.
5. **Informational.** The (b) blemish above is disclosed on the filing page in
   one sentence, with a pointer to the grader's supplied verdicts. L290's card
   prose paraphrasing the (3) gloss is flagged for L290's own review.
