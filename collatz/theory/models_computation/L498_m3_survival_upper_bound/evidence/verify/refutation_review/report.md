---
name: theory/models_computation/L498_m3_survival_upper_bound/evidence/verify/refutation_review/report
title: L498 refutation-charge whole-claim review
desc: |
  Refutation-charge whole-claim review of L498 as of 2026-09-18 by a
  fresh-context session (Claude Fable 5.1): the five-step proof re-derived from
  the statement text, twelve attacks with a structurally different survivor
  count to k = 600, the author evidence rerun and six planted controls; six
  findings, none touching a statement clause or a proof step; verdict
  refutation-failed, part (e) reported under the current and the prospective
  standing of L47.
tags: []
sources: []
created: 2026-09-18T07:05:00Z
updated: 2026-09-18T07:05:00Z
---

# L498 refutation-charge whole-claim review

***

## Subject

- **Reviewer:** fresh-context session, Claude Fable 5.1. Not the author, not a
  collaborator on the subject, no prior context on L498.
- **Frozen subject:** the paths named below as of 2026-09-18 (read in a
  read-only worktree of the repository as it stood on that date, with a
  clean status).
- **Extraction folder:** a frozen extraction of the subject as of
  2026-09-18, in scratch outside the repository at review time; its files
  and their sources are listed next.
- **Repository-relative paths the extraction was taken from** (as the files
  name themselves):
  - `collatz/theory/models_computation/L498_m3_survival_upper_bound/_index.md`
    -- statement field (lines 16-40 as of 2026-09-18), Conventions and Scope
    paragraphs (lines 82-104), plus the Area frame, How to verify, Standing,
    Roadmap and Research paragraphs that `statement.md` carried
    (`statement.md`).
  - `collatz/theory/models_computation/L498_m3_survival_upper_bound/_proof.md`
    (95 lines; `_proof.md`).
  - `collatz/theory/models_computation/L498_m3_survival_upper_bound/evidence/_index.md`
    (`evidence/_index.md`).
  - `collatz/theory/models_computation/L498_m3_survival_upper_bound/evidence/main.py`
    (153 lines; `evidence/main.py`).
  - `collatz/theory/models_computation/L47_survival_sturmian_cocycle/_index.md`
    statement field (`premises/L47_statement.md`).
  - `collatz/theory/models_computation/L48_b_blindness_theorem/_index.md`
    statement field (`premises/L48_statement.md`).
  - `collatz/standing.md` rows for L47, L48, L498 (`standing_rows.md`).
- **Claim scope and convention:** T-form shortcut map T_{3,+1} (n/2 for even n,
  (3n+1)/2 for odd n), with the "(equivalently (3, -1))" b-blindness remark;
  survival = coefficient domination 3^{a_i} > 2^i for all i <= k; N3(k) =
  number of length-k survivor words, identified with the number of
  never-dipped residue classes mod 2^k via L47(iii); nu3(k) = least a >= 0
  with 3^a > 2^k; R = 65^65/(24^24 41^41); decimal displays are displays
  only; every asserted comparison is exact.
- **Law pages read:** `wiki/verification.md` (whole page) and
  `wiki/anatomy.md` section "Tiers" (lines 280-323; headings of the page
  listed to locate it).
- **Shared package read:** `tools/__init__.py`, `tools/core/__init__.py`,
  `tools/core/harness.py` (`Checker`, `evidence_parser`, the only names the
  evidence imports), and directory listings of `tools/`, `tools/core/`,
  `tools/cli/`.
- **Not read:** the L498 card file itself beyond what the extraction carried,
  any other card, any research page, any `evidence/verify/` folder, any review
  or grade. No tree search was run outside `tools/` and the two law pages.
- **Independent code and rerun:**
  `collatz/theory/models_computation/L498_m3_survival_upper_bound/evidence/verify/refutation_review/independent.py`
  (run `python3 independent.py`; about 70 s; exit 0; transcript in
  `independent_run.txt` beside it) and six planted-defect copies of the
  author's program, one-line edits of the frozen `evidence/main.py` recorded
  as diffs in `mutants_run.txt` beside it, which is also their transcript
  (the copies themselves are not filed). The author evidence was rerun
  verbatim with `PYTHONPATH=<worktree> python3 main.py` from the
  extraction's `evidence/` folder, in `--quick` and full modes.

## Independence

Fresh context: this session received only the assignment text, the extraction
folder, the two law pages and `tools/`. No message from any other agent or
person was received or sent during the review; nothing was delegated. The
frozen subject stayed unchanged: the worktree held the repository as it
stood on 2026-09-18 with a clean status, and the paths above are what was
read. No excluded material (card body beyond the extraction, sibling reviews,
research pages, verify folders, grades) was opened. The extraction's
`statement.md` carried the card's Standing paragraph, which describes an
earlier unretained review in general terms; it names no attacks or findings I
could have adopted, and I built my attack list from the statement and proof
before reading that paragraph closely. I record it here as the one place where
the extraction went beyond the statement and conventions fields.

## (a) Restatement

Work with parity words v_1 ... v_k in {0,1}^k and partial ones-counts
a_i = v_1 + ... + v_i. A word survives through level k when 3^{a_i} > 2^i for
every i in 1..k. N3(k) is the number of surviving words of length k; by the
Terras bijection between residue classes mod 2^k and length-k parity words
(L47 (iii)), it equals the number of residue classes mod 2^k whose word never
dips, for the (3, +1) rig and, by b-blindness, equally for (3, -1). Let nu3(k)
be the least a >= 0 with 3^a > 2^k, and R = 65^65/(24^24 41^41), a positive
rational. The claim asserts, for every integer k >= 1:

- (a) N3(k) <= sum_{a = nu3(k)}^{k} C(k, a).
- (b) N3(k)^65 <= R^k.
- (c) R < 2^65, equivalently 65^65 < 2^65 24^24 41^41 (this clause has no k).

With r3 the unique positive real 65th root of R (nothing claimed about the
minimal polynomial of r3): N3(k) <= r3^k for all k >= 1, and
19319/10000 < r3 < 1932/1000, both endpoints certified by cross-multiplied
65th powers. Consequence: N3(k)/2^k <= (r3/2)^k < (966/1000)^k for every
k >= 1. The claim is an upper bound only: no lower bound on N3(k) and no
existence of lim N3(k)^{1/k} is asserted.

## Attacks run

1. **Author evidence rerun verbatim.** `main.py --quick` and `main.py` (full)
   with the worktree's `tools/` on the path: 13/13 checks green in both modes,
   exit 0, wall time 0.18 s and 0.14 s (user time 0.08 s / 0.07 s, matching the
   docstring's "~0.07 s / ~0.08 s"). Legs A-F check exactly what the card's
   "How to verify" and the docstring say they check. Outcome: reproducibility
   notes hold.

2. **Step 1 (endpoint relaxation) as an over-count for every k.** A survivor
   word has 3^{a_k} > 2^k at i = k, so a_k >= nu3(k) by minimality of nu3(k)
   and monotonicity of a -> 3^a. Survivor words form a subset of
   {v : a_k >= nu3(k)}, whose size is the binomial tail. Set inclusion gives
   (a) for every k with no case analysis. nu3(k) <= k for all k >= 1 (the
   all-ones word survives), so the tail is never empty. Computationally,
   (a) holds exactly for k <= 600 by my state DP, with equality only at
   k = 1, 2. Outcome: attack fails.

3. **Step 2 (tilt) direction.** For t >= 1 and integer A >= 0,
   (1+t)^k = sum_a C(k,a) t^a >= sum_{a >= A} C(k,a) t^a >= t^A sum_{a >= A}
   C(k,a), using t^a >= t^A for a >= A, which needs t >= 1. t = 41/24 > 1.
   Direction correct. I also checked the argument's key inequality
   (1+t)^k >= t^{nu3(k)} tail(k) exactly for k <= 600. For t < 1 the step
   reverses; the resulting numeric bound is not thereby false (f(t) =
   (1+t) t^{-41/65} decreases on (0, 41/24), so f(t) > f(1) = 2 and the bound
   is weaker than 2^k), only unproved by this argument -- so the proof's
   "only t >= 1 is needed for validity" is accurate. Outcome: attack fails.

4. **The "exact minimizer" aside.** d/dt [(1+t) t^{-theta}] =
   t^{-theta-1}((1-theta) t - theta), zero at t = theta/(1-theta) = 41/24 for
   theta = 41/65, negative below and positive above. Confirmed exactly as a
   Fraction identity and by sampling at +-1%. The aside is correct and the
   proof marks it as not needed. Outcome: attack fails.

5. **Step 3 (Beatty floor) "+1" and the strictness of I1.** nu3(k) is an
   integer with 3^{nu3(k)} > 2^k, so nu3(k) > k log_3 2 strictly (no
   irrationality needed for this direction). I1: 3^41 < 2^65 gives
   41/65 < log_3 2 strictly, so 65 nu3(k) > 65 k log_3 2 > 41 k, and two
   integers in strict order differ by at least 1. Valid for every k >= 1. I1
   confirmed by fresh big-integer comparison and by 120-digit decimal logs
   (65 ln 2 - 41 ln 3 = 0.01146... > 0). Sweep to k = 100000 with nu3 computed
   by float log plus exact correction: minimum of 65 nu3(k) - 41 k is exactly
   1, attained at k = 19 (nu3 = 12) and k = 84 (nu3 = 53) -- the "+1" is
   sharp, as it must be since 65/41 and 19/12 are consecutive convergents of
   log_2 3. Mutation control: 42 in place of 41 fails first at k = 11; "+2"
   in place of "+1" fails at k = 19. Outcome: attack fails; the floor is
   exactly as tight as stated.

6. **Step 4 strict "<" and the exact simplification.** Since t = 41/24 > 1 and
   65 nu3(k) >= 41 k + 1, t^{65 nu3(k)} >= t^{41 k + 1}, so
   tail^65 <= (65/24)^{65k} / (41/24)^{41k+1} = R^k / (41/24) < R^k. At
   k = 19 and k = 84 the floor is an equality, so the strict "<" there rides
   entirely on the spare factor 24/41 -- which is present. The base
   simplification (65/24)^65 / (41/24)^41 = 65^65 24^41 / (24^65 41^41) =
   65^65 / (24^24 41^41) = R is an exact rational identity, confirmed as a
   Fraction. tail(k)^65 < R^k confirmed exactly for k <= 600. Outcome: attack
   fails.

7. **Step 5 integer inequalities and the isolating interval.** I2 and both
   endpoints confirmed by two primitives: fresh native big-integer comparison
   (19319^65 24^24 41^41 < 65^65 10000^65 and 65^65 1000^65 < 1932^65 24^24
   41^41) and 120-digit decimal logarithms with an explicit 10^-100 margin
   (log margins: I2 2.249, lower endpoint 2.67e-3, upper endpoint 6.97e-4).
   r3 = 1.93197928472013... lies in (1.9319, 1.9320); both endpoints are sharp
   at four decimals ((1.9320)^65 > R and (1.9319)^65 < R, so neither can move
   by 10^-4). Outcome: attack fails.

8. **Consequence sentence.** N3(k)/2^k <= (r3/2)^k needs only N3(k) <= r3^k;
   (r3/2)^k < (966/1000)^k for every k >= 1 needs r3/2 < 966/1000, i.e.
   r3 < 1932/1000, exactly the upper endpoint (966/1000 = 1932/2000 with no
   rounding; margin 966/1000 - r3/2 = 1.04e-5). Checked exactly as
   N3(k) 1000^k < 1932^k for k <= 600. Outcome: attack fails.

9. **Statement edge cases and wording.** k = 1: N3(1) = 1 = tail(1), (a) holds
   with equality; (b) 1 <= R. "For every k >= 1" attached to (c) is vacuous
   but harmless. "Unique positive real 65th root": R > 0 rational, so the
   positive real root exists and is unique. "No minimality claim" and "upper
   bound only" are disclaimers that narrow, not widen, the claim. The
   class-count sentence uses exactly L47(iii)'s bijection-plus-count
   statement and nothing more. The "(equivalently (3, -1))" remark: every
   object in the statement (survival test, word count, nu3, R) is defined
   without reference to b, and L47(iii) already says the class count is the
   same for every odd b. Outcome: no defect.

10. **Structurally different reproduction of N3(k).** State DP over
    (level, ones-count a) applying 3^a > 2^i directly per state (no excess
    coordinate, no nu3 bookkeeping, no L47(ii) matrices, no hard-coded
    anchor), cross-checked against raw enumeration of all 2^k words for
    k <= 20. Reproduces the author's prefix (1, 1, 2, 3, 4, 8, 13, 19, 38, 64,
    128, 226, 367, 734) and runs to k = 600. Against it: (a), (b) (strictly),
    N3(k) <= r3^k and the density consequence all hold exactly for k <= 600.
    N3(k)^{1/k} climbs slowly (1.659 at k = 19, 1.909 at k = 600) toward but
    well below tail(k)^{1/k} (1.923 at k = 600) and r3 (1.93198). Outcome:
    agreement; no counterexample.

11. **Planted-defect controls on the author's program** (one-line edits
    of the frozen program, recorded as diffs in `mutants_run.txt`): I1 with
    42 (caught, leg A), R with 24^23 (caught, legs C and D), upper endpoint
    1931 (caught, leg D), floor "+2" (caught, leg B), lower endpoint 19320
    (caught, leg D). Sixth mutant: survivor DP returning doubled counts for
    k >= 15 -- passes all 13 checks. See Finding 3.

12. **Probe of the proof-page commentary "any strict improvement of the rate
    bound must re-consume prefix structure".** The next convergent of
    log_3 2 from below is 306/485. 3^306 < 2^485 holds, 485 nu3(k) >= 306 k
    + 1 follows by the identical Step 3 argument (swept to 10^5, minimum
    slack 1), and the identical Steps 2-4 with t' = 306/179 give
    N3(k)^485 <= R'^k for every k >= 1 with R' = 485^485/(179^179 306^306)
    and r' = R'^{1/485} = 1.9318150937... < r3 = 1.9319792847... So the
    same mechanism strictly improves the rate bound without any prefix
    structure. See Finding 1.

## (b) Checklist verdicts

Canonical failure modes:

- "almost all" quietly upgraded to "all": **not present.** The bound is
  derived for each k by set inclusion and exact inequalities; no density or
  almost-all step exists.
- induction that presupposes termination: **not applicable.** No induction and
  nothing about orbits.
- probabilistic or averaging heuristics presented as proofs: **not present.**
  The tilt is the binomial theorem plus term positivity, not a probabilistic
  estimate.
- circular use of a statement equivalent to the claim: **not present.** Inputs
  are two integer inequalities and the binomial theorem.
- exceptional sets dropped from density arguments: **not present.** The
  density corollary is an exact rewrite of N3(k) <= r3^k.
- finite verification cited as more than base-case coverage: **not present.**
  The card and docstring say the k <= 48 chain and the k <= 3000 sweep are
  consistency data; the all-k quantifier is carried by Steps 1-3, which I
  re-derived (attacks 2, 3, 5).
- convergence of a relaxed or averaged system standing in for the actual
  objects: **not present.** The relaxation gives an upper bound on the actual
  count by inclusion; nothing about the relaxed system is transferred as an
  equality.

Named patterns:

- Model-class transport instead of entailment: **not applicable** (no
  axiom-system or certificate-class classification).
- Uniformity over an infinite family from finitely many instances: **not
  present.** The constants 41, 65, 24 are fixed and the bound is proved for
  every k analytically; the sweep is not the warrant.
- Extremal claims audited in the claim's own units: **checked.** The isolating
  interval is an extremal statement about r3; I verified both endpoints as
  exact 65th-power comparisons in the claim's own coordinates (attack 7), by
  two primitives. The Beatty floor's "+1" is audited in its own integer units
  and is attained (attack 5).
- Consequence sentences are claim surfaces: **checked.** The density corollary
  (attack 8) and the r3^k form both attacked separately and survive. The
  proof-page commentary sentence in "Where the slack lives" was also attacked
  separately and does not survive as literally written (Finding 1); it is not
  in the statement field.
- Carry hypotheses actually used: **not present.** No boundedness or
  realizability hypothesis is used or needed.
- A composition inherits its unproved premises: **checked; see (e).** The proof
  of (a)-(c) consumes no clause of L47 or L48. The statement's class-count
  identification consumes L47(iii) as stated, no more.
- Reproducibility notes are claims: **checked; hold.** 13/13 green in both
  modes; timings match; each leg does what the "How to verify" paragraph says.
- Verifier quotations are claims: **see Finding 4.** The Standing paragraph
  characterizes an earlier review whose record is, by its own statement, not
  retained; it cannot be checked against a frozen report and claims no tier.
- Verdict words spelled in full: **complied with** in this report.
- Certified-bracket functions fail loudly: **not applicable.** No iterative
  bracketing routine; all comparisons are exact.
- A harness leg with no failing input is decoration: **one instance; see
  Finding 2** (the "density ratio" check and the F3 duplicate). The remaining
  legs each have a named failing input, exhibited by the mutants.
- A gate that reads caches instead of re-running: **not present.** `main.py`
  recomputes everything on each run; nothing is read from disk.

Collatz-specific:

- 2-adic conjugacy misuse: **not applicable.** The claim is about parity words
  and residue classes at the coefficient layer; nothing is transported from
  the shift to integer orbits, and the Scope paragraph says so.

The two neighboring disciplines: no statistical inference occurs; the proof
and each computational leg are matched to their coverage (the all-k quantifier
by proof, the finite legs as consistency data).

## (c) Weakest steps, re-derived

1. **Step 3, the floor 65 nu3(k) >= 41 k + 1.** nu3(k) is defined so that
   3^{nu3(k)} > 2^k; taking log base 3, nu3(k) > k log_3 2. I1 (3^41 < 2^65)
   gives log_3 2 > 41/65. Multiply: 65 nu3(k) > 65 k log_3 2 > 41 k. The
   left and right are integers in strict order, hence 65 nu3(k) >= 41 k + 1.
   This is the tightest step: equality at k = 19 and k = 84 (65 x 12 - 41 x
   19 = 1, 65 x 53 - 41 x 84 = 1), and the constant 42 already fails at
   k = 11. The step is correct for every k >= 1.

2. **Step 4, the strict inequality.** From Step 2 with t = 41/24 and
   A = nu3(k): tail(k) <= (65/24)^k / (41/24)^{nu3(k)}. Raise to the 65th
   power: tail(k)^65 <= (65/24)^{65k} / (41/24)^{65 nu3(k)}. Because 41/24 > 1
   and 65 nu3(k) >= 41 k + 1, the denominator is at least (41/24)^{41k+1}, so
   tail(k)^65 <= (65/24)^{65k} (24/41)^{41k} (24/41) = R^k (24/41) < R^k.
   The spare factor 24/41 supplies the strictness even at the two k where the
   floor is an equality.

3. **Step 5, the upper endpoint R < (1932/1000)^65 (which carries the density
   corollary).** Equivalent by clearing denominators to 65^65 1000^65 <
   1932^65 24^24 41^41. Confirmed by direct big-integer comparison and,
   independently, by 120-digit decimal logs with margin 6.97e-4 in log units,
   far above any rounding error at that precision. Since 966/1000 = 1932/2000
   exactly, r3/2 < 966/1000 follows with no further rounding.

## (d) Strongest attack

The strongest attack was a search for a k at which the chain
N3(k) <= tail(k) <= (65/24)^k/(41/24)^{nu3(k)} < R^{k/65} loses strictness or
fails, using the sharpness of the Beatty floor as the lever: at k = 19 and
k = 84, 65 nu3(k) = 41 k + 1 exactly, so Step 4's inequality
tail^65 <= R^k (24/41) is at its tightest and the strict "<" against R^k has
only the factor 24/41 in hand. I re-derived the chain at those k exactly
(attack 6) and swept every k <= 600 with a structurally different survivor
count and every k <= 100000 for the floor. The attack fails because the factor
24/41 is genuinely present for every k (t > 1 is used, not t >= 1 alone), and
the floor never drops below 41 k + 1 -- which is not luck but the convergent
identity for 65/41 and 19/12. The attack would have succeeded had the proof
written 65 nu3(k) >= 41 k + 2, or had the constant been 42, and both mutants
fail on the author's own program at k = 19 and k = 11 respectively.

A second attack targeted the density corollary's strictness, since
966/1000 = 1932/2000 exactly leaves no rounding room: the corollary is true
if and only if r3 < 1932/1000, whose margin is only 2.07e-5 in r3. Both
primitives confirm the upper endpoint; the interval is sharp to four decimals
on both sides.

## (e) Dependencies

Standing rows read from `standing_rows.md` as of 2026-09-18:

| Claim | Status | Tier | Standing mark |
|---|---|---|---|
| L47 (survival sturmian cocycle) | proved | 0 | none |
| L48 (b blindness theorem) | proved | 0 | none |
| L498 (m3 survival upper bound) | proved | 0 | none |

**What the proof consumes.** The five steps of `_proof.md` consume no clause
of L47 or L48. Their inputs are: the word-level definition of survival, N3(k)
as the number of surviving words, nu3(k) as an exact integer threshold, the
binomial theorem, positivity, and the integer inequalities I1 and I2. All of
these are well-defined and provable without any assertion of L47 or L48; I
confirmed the definitions are self-contained (attack 9).

**What the statement consumes.**

- **L47 (iii).** The statement identifies N3(k) with "the number of
  never-dipped residue classes mod 2^k" by the Terras bijection, citing
  L47 (iii). L47's statement field asserts exactly this: class -> word is a
  bijection and the never-dipped classes number N_m(k), the same for every
  odd b. L498 uses no more than that clause states. This identification is
  a sentence in the statement field, so under the checklist it is a claim
  surface. Reading under the **current** standing (L47 at tier 0): the
  class-count identification rests on a tier-0 load-bearing citation and
  fails (e) for that sentence; the word-level clauses (a), (b), (c), the
  r3^k form and the density consequence stated for N3(k) as a word count do
  not depend on it. Reading under the **prospective** standing (L47 at tier 1
  once its acceptance is filed): (e) is satisfied. The grader applies the
  reading warranted at integration; the assignment says to file after L47's
  acceptance.
- **L48.** Cited only in the statement's parenthetical "(equivalently (3, -1):
  every object below is b-blind, L48)" and in the Conventions paragraph; never
  in the proof. Every object in the statement is defined without reference to
  b, and the b-independence of the class count is already part of L47 (iii)
  ("the same count for every odd b"). I classify the L48 citation as a scope
  remark and terminology, not a load-bearing premise: removing it would leave
  every asserted inequality and the class-count identification intact. Under
  the current standing (tier 0) it is a tier-0 citation that a grader may
  waive as non-load-bearing; under the prospective standing (tier 1, if the
  parallel L48 review is accepted) it passes in any case. If the grader rules
  it load-bearing, (e) for the parenthetical waits on L48's row.

No standing mark of stale appears on any of the three rows.

## Findings

1. **Minor; not load-bearing.** The proof page's commentary paragraph "Where
   the slack lives" says "Step 2's tilt is exact for the tail it bounds (the
   minimizing t is used), and Step 3 costs at most the integrality rounding.
   So any strict improvement of the rate bound must re-consume prefix
   structure." As literally written this is false: the identical five-step
   mechanism with the finer convergent 306/485 of log_3 2 (3^306 < 2^485;
   floor 485 nu3(k) >= 306 k + 1 by the same integer argument; t' = 306/179)
   certifies N3(k)^485 <= R'^k for every k >= 1 with R' = 485^485/(179^179
   306^306) and R'^{1/485} = 1.93181509... < r3 = 1.93197928..., a strict
   improvement using no prefix structure. The slack between r3 and the
   endpoint mechanism's limit 2^{H(log_3 2)} = 1.93181310... comes from the
   rational approximation 41/65 < log_3 2 (the fixed t = 41/24 minimizes the
   rate for exponent 41/65, not for nu3(k)/k), which the paragraph does not
   name. The Roadmap's statement that the mechanism "saturates at the entropy
   floor 2^{H(log_3 2)}" is the correct version. The statement field makes no
   such assertion, and (a), (b), (c), the interval and the consequence are
   unaffected. Witness: `independent.py` Route 6.

2. **Minor; not load-bearing.** Two evidence legs have no failing input. The
   check labelled "D: density ratio r3/2 < 966/1000 (via upper endpoint)"
   evaluates `Fraction(1932, 1000) / 2 <= Fraction(966, 1000)`, i.e.
   966/1000 <= 966/1000, an exact identity independent of R; the mathematical
   content of the density ratio is carried entirely by the preceding
   upper-endpoint check. The check "F3: interval cannot shift down" evaluates
   `not (R <= (19319/10000)^65)`, which is literally the same predicate as
   "D: lower endpoint (19319/10000)^65 < R". Under the checklist item "a
   harness leg with no failing input is decoration", these two of the 13
   checks are decoration; the remaining 11 each fail on a named mutation
   (attack 11). The card's "13 checks" reproducibility note is still accurate
   as a count.

3. **Minor; not load-bearing.** Leg E's "independently recomputed survivor
   count" is anchored only by the 14-term hard-coded prefix. A planted
   factor-2 miscount for k >= 15 (`m2_dp_doubled_past_prefix.py`, its diff
   in `mutants_run.txt`) passes all 13 checks, because at k in 15..48 the
   slack tail(k)/N3(k) is 3.8 to 8.4 and r3^k/N3(k) is 15 to 54. So leg E
   confirms (a) and (b) at the prefix-anchored counts and is consistent
   beyond k = 14, but cannot detect a wrong DP past the prefix. The docstring
   and card already call the chain consistency data, so this is an accuracy
   note on what leg E can and cannot police, not a mismatch with a stated
   claim. My state DP (no excess coordinate) agrees with the author's counts
   to k = 48 and continues to k = 600 with the chain intact.

4. **Procedural; not load-bearing.** The Standing paragraph carried in the
   extraction describes an earlier fresh-context review ("re-derived the whole
   chain ... checked ... through k = 600 ... nothing refuted") and states that
   no report, grade or record of it is retained, so it warrants no tier.
   Under "Verifier quotations are claims", a sentence characterizing a
   verifier's ruling must be checkable against a frozen report; none exists
   for this one. The paragraph is self-disclosing and asserts no tier, so it
   is not a false standing claim, but it cannot be verified and should be
   reconciled at filing (the assignment already says so). This report, if
   filed under `evidence/verify/`, supplies the retained record the paragraph
   says is missing.

5. **Observation; no defect.** The Beatty floor's "+1" is attained with
   equality at k = 19 and k = 84 (65 x 12 - 41 x 19 = 1 and 65 x 53 - 41 x
   84 = 1), so the proof's strict "<" in Step 4 at those k rests entirely on
   the spare factor 24/41 from t > 1. The proof states this correctly
   ("together with t > 1").

6. **Observation; no defect.** "For every k >= 1" governs clause (c), which
   has no k. Vacuous, harmless.

No finding touches the truth of (a), (b), (c), the isolating interval, the
r3^k form or the density consequence, and none touches a proof step.

## Verdict

**refutation-failed.** Every load-bearing step of the five-step proof was
re-derived independently and survives; all three big-integer certificates and
the exact tilt identity were confirmed by two structurally different
primitives; the all-k quantifier is carried analytically by Steps 1-3 and is
not finite verification in disguise; a structurally different survivor count
agrees with the author's and satisfies the chain exactly to k = 600; the
sharpest points of the argument (the floor equality at k = 19 and k = 84, the
2e-5 margin in the upper endpoint) hold exactly. The findings are commentary
imprecision on the proof page, two decorative evidence checks, a scope note on
leg E, and a Standing paragraph that must be reconciled at filing. Under (e),
the acceptance of the class-count identification waits on L47's row reaching
tier 1; L48 is a scope citation the grader may waive.

## Limitations

- L47 (iii) and L48 were read at their frozen statement fields and standing
  rows only. I did not verify them; the (e) reading depends on their rows at
  filing, as reported above under both readings.
- The card body beyond the extraction, the research collection, the doors and
  the `evidence/verify/` folder were not opened, per the read set. If a
  verification record for the "earlier review" the Standing paragraph
  describes exists somewhere outside the card's own `evidence/verify/`, I
  could not see it; the paragraph itself says none is retained.
- The `_index.md` line numbers named in the assignment (16-40, 82-104) were
  not checked against the card file, which I did not open; I relied on the
  extraction's labelling.
- My reproduction leg is scratch code under the review work folder; it becomes
  durable evidence only if the grader files it under `evidence/verify/` with
  this report.
- Timings were measured on one machine (Python 3.13.12) and agree with the
  docstring in user time; wall time was about 2x the quoted figures, which is
  within ordinary process-startup variance and not a defect.
- No gmpy2 or mpmath was available; the second primitive for the integer
  inequalities is Python's `decimal` at 120 digits with an explicit 10^-100
  margin rather than interval arithmetic in a dedicated library. The margins
  observed (>= 6.97e-4 in log units) are 96 orders of magnitude above the
  margin bound.

## Independence facts

Fresh context; read only the extraction folder, `tools/` (the harness the
evidence imports, plus package listings), and the two law pages
`wiki/verification.md` and `wiki/anatomy.md` (Tiers); no messages received or
sent; no delegation; the subject stayed at its state of 2026-09-18
throughout; nothing under the worktree or the repository was edited, created
or deleted; all reviewer output lives under
`collatz/theory/models_computation/L498_m3_survival_upper_bound/evidence/verify/refutation_review/`.
Reviewer: fresh-context session, Claude Fable 5.1.
