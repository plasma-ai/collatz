---
name: theory/g2_divergence/div/L335_circle_pinning_run_count_law/evidence/verify/refutation_review_3/report
title: L335 refutation review 3
desc: |
  Tier-1 refutation-charge whole-claim review of L335, 2026-10-07, by a
  fresh-context independent reviewer (Claude Opus 5.5). Attacks: full
  re-derivation of (a)-(f), a forward cylinder recount of (b), exhaustive
  integer censuses to j = 24, exact arithmetic on wider grids, a planted-map
  test of the author's (b) leg, and a suffix attack on the fence sentences.
  Verdict: refutation-failed, six findings, F1 major.
tags: []
sources: []
created: 2026-10-07T21:34:23Z
updated: 2026-10-07T22:10:13Z
---

# L335 refutation review 3

***

## Subject

- **Reviewer.** An independent reviewer in a fresh context (model Claude
  Opus 5.5), commissioned for this one claim. The reviewer is not the author,
  did not help construct the subject, and had no earlier context on L335.
- **Frozen subject (frozen 2026-10-07).** The `statement:` field of
  `wiki/theory/g2_divergence/div/L335_circle_pinning_run_count_law/_index.md`
  (the card has no Conventions or Scope paragraphs);
  `wiki/theory/g2_divergence/div/L335_circle_pinning_run_count_law/_proof.md`;
  the evidence program
  `wiki/theory/g2_divergence/div/L335_circle_pinning_run_count_law/evidence/main.py`;
  the statement fields and standing rows of L325, L329 and L330; library
  sources: none. The text read was the commissioner's extraction
  `tmp/review_L335/subject.md` (a temporary, ignored file) and the evidence
  program in the tree on 2026-10-07.
- **Claim scope and convention.** All seven parts (a)-(g) of the statement,
  with its in-statement convention: T(x) = (3x+1)/2 for odd x and x/2 for even
  x; odd points in Syracuse form; B_j = [2^j, 2^{j+1}) for j >= 2; runs, dwell,
  internal words, E_min, W and L* as in L329; the new objects gamma_j and
  dwell_j as the statement defines them. Part (g) is labeled exploratory and
  "not theorem content"; it was audited as a claim surface but not as theorem
  content.
- **Independent code.** This folder holds four legs and their outputs. All
  legs use exact integers or Fractions in every verdict path. To rerun them
  from the repository root, let R be this folder:
  `R=wiki/theory/g2_divergence/div/L335_circle_pinning_run_count_law/evidence/verify/refutation_review_3`.
  - `uv run --no-sync python $R/leg_a_cylinders.py > $R/leg_a_cylinders.out`
    (under 1 s; standard library only)
  - `uv run --no-sync python $R/leg_b_integers.py > $R/leg_b_integers.out`
    (blocks j = 2..24 by default, about 20 s; an optional argument sets the
    top block; standard library only)
  - `uv run --no-sync python $R/leg_c_arith.py > $R/leg_c_arith.out`
    (about 5 s; standard library only)
  - `uv run --no-sync python $R/leg_d_decoration.py > $R/leg_d_decoration.out`
    (under 1 s; needs the repository environment for the author program's
    `tools` import)

  Each leg exits 0 if and only if all its checks pass. The author's program
  was rerun verbatim from the repository root:
  `uv run --no-sync python wiki/theory/g2_divergence/div/L335_circle_pinning_run_count_law/evidence/main.py`
  with and without `--quick`. Both runs reported 20/20 checks passing, at
  about 0.2 s and 0.3 s.

## Independence

- **Separation.** The reviewer received only the commissioning assignment. It
  received no author plans, explanations, sibling verdicts or earlier reports.
  It spawned no agents and sent no messages.
- **Material read.** The assignment; the extraction
  `tmp/review_L335/subject.md` in full; `docs/verification.md` in full;
  `docs/anatomy.md` section "Tiers"; the evidence program `evidence/main.py`;
  the signature and docstring of the shared helper `syr_step` in
  `tools/core/maps.py`, which the program imports; the header of
  `wiki/standing.md` and its rows for L320, L325, L327, L329 and L330. The
  card `_index.md` itself, `evidence/_index.md` and every earlier record
  under `evidence/verify/` were not opened.
- **Subject unchanged.** The reviewer made no edit to any subject path. It
  wrote only into this record folder. The extraction was read as supplied.
  The evidence program was read from the tree on the freeze date. The host
  rules forbid version-control commands, so its byte identity with the
  commissioner's freeze could not be compared directly. The plant site that
  leg D locates in it matched as expected.
- **Exposure, disclosed for a materiality ruling.**
  1. A directory listing of the claim folder showed the file names, but not
     the contents, of the earlier records under `evidence/verify/`. Those
     names include `refutation_review/` with `chain_death.py`,
     `independent.py`, `grader_checks.py`, `grade.md` and
     `plants/p1_law_minus1` through `p7_cert`, and `refutation_review_2/`
     with `leg_ab.py`, `leg_cdef.py`, `grade.md` and `planted/p1` through
     `p5` patches.
  2. A `grep` of `wiki/standing.md` intended for the premises also printed
     L335's own row (status proved, tier 1).

  Neither carries mathematical content. Neither set the direction of the
  attacks reported here:

  - The planted test in leg D mutates the forward map of the author's (b)
    leg, following the checklist item on decoration legs.
  - The j = 2 chain-death check follows the statement's own sentence.
  - The main attack (F1) uses no evidence material at all.

## (a) Restatement

Fix j >= 2. Let gamma = (2^{j+2} - 1)/3, the real point where 3x + 1 equals
2^{j+2}. For odd x in B_j, dwell_j(x) is the number of consecutive odd points
of the Syracuse sequence of x, starting with x, that lie in B_j before one
falls outside. It depends only on x, and it equals the dwell of any run that
enters B_j at x.

- **(a) Circle lemma.** The two-branch map f, (3x+1)/2 below gamma and
  (3x+1)/4 from gamma on, sends B_j into itself:
  - (i) Each branch is increasing, with the stated half-open images.
  - (ii) The images are separated by a gap of length exactly 1/4, so f is
    injective.
  - (iii) Glue 2^{j+1} to 2^j to form a circle. Then f is an injective,
    orientation-preserving circle map whose only discontinuity is a jump at
    the seam, and the seam's only preimage is gamma.
  - (iv) For odd integers x other than gamma, x <= b_j holds exactly when
    x < gamma. gamma is an integer exactly when j is even; it is then odd,
    its next odd point is 1, and its dwell is 1. While a run continues, each
    integer step is f and its valuation is the region letter.
- **(b) Complexity.** For every m >= 1 and every j >= 2, the number p_j(m) of
  length-m region itineraries realized by real points satisfies
  p_j(m) <= m + 1. The proof cuts the circle at the seam and at the backward
  orbit of gamma. As a measured datum only: equality holds at m = L*(j) - 1
  for j = 2..16 and at every (j, m) with 3 <= j <= 16 and m <= 20. Also
  p_2(m) = 3 for all m >= 2, and m + 1 < W(m) for m >= 5.
- **(c) Law.** For all j >= 2 and L >= 2, the number of odd x in B_j with
  dwell_j(x) >= L is at most 2^{j - E_min(L)} + L. The same bound holds for
  R_j(L) on every orbit with pairwise distinct values. Against L329(c)'s law
  W(L-1) max(1, 2^{j+1-E_min(L)}): the new law is strictly smaller for every
  L >= 6 at every j, and the old law is smaller at exactly seven points, all
  with L <= 5.
- **(d) Hover count.** H_j, the number of odd x in B_j with dwell at least
  L*(j), satisfies H_j <= L*(j) <= (2/3)(j+1) + 3.
- **(e) Suppression.** The tail sum of 2^{-E_min(L)} over L > L_0 has the
  stated closed forms. For every j and every 2 <= L_0 < L*(j), the block's
  normalized mass of dwells in [L_0, L*(j)) is at most
  delta'(L_0) + Q_j(L_0) 2^{-j}. Four exact display values are given.
- **(f) Criterion.** On a divergent orbit, hover-run dwells capped by D_j
  give a hover mass of at most sum_j L*(j) D_j 2^{-j} plus a finite prefix.
  Hence any cap sequence that makes this sum finite closes the hover channel.
  The displays: D_j = 2^j/(j+1)^3, with the sum at most 13/12, and any
  D_j = 2^{beta j} with beta < 1.
- **(g) Exploratory ledger, guard and fences.** As in the frozen text.

## (b) Checklist verdicts

- **"Almost all" upgraded to "all": pass.** Every count in (c)-(e) is over
  all odd integers of a block. No density or almost-all step occurs.
- **Induction that presupposes termination: pass.** No argument inducts on
  dwell. A hypothetical Syracuse cycle inside one block would make a dwell
  infinite, and (c) stays valid for such points, because its proof uses only
  the first L - 1 steps. Leg B (B2) finds no in-block cycle for j <= 24.
- **Probabilistic or averaging heuristics presented as proofs: pass.** Parts
  (a)-(f) are exact. The one heuristic sentence, in (g), is labeled
  exploratory (F6).
- **Circular use of an equivalent statement: pass.** (c) uses (a) and (b),
  proved here, and L329(a)-(c). Nothing presupposes the law.
- **Exceptional sets dropped from density arguments: pass.** The integer
  gamma_j (even j), the j = 2 chain death and the low blocks B_0 and B_1 (the
  finite prefix in (f)) are all handled explicitly.
- **Finite verification cited as more than base-case coverage: pass, with
  F4 and F5.** The sharpness range and the census fence are labeled data. The
  one universal sentence in the datum, p_2(m) = 3 for all m >= 2, is provable;
  the missing line is supplied in F5.
- **Relaxed system standing in for the actual objects: pass.** The real map f
  relaxes the integer dynamics. It is used only to bound integer realizers
  from above, and (a)(iv) proves that the integer step equals f while a run
  continues. Leg B (B1) checks this at every continuing step of every odd
  integer in blocks 2..24.
- **Model-class transport instead of entailment: not applicable.** No
  axiom-system or certificate-class extension is classified.
- **Uniformity over an infinite family from finitely many instances: pass.**
  The bounds in (b)-(e) are proved for all j and L with explicit constants.
  The seven-point set and the "L >= 6" comparison are proved for all j (the
  t >= 1/2 and t < 1/2 cases); the author's grid and leg C's grid
  (j, L <= 300) only confirm them. The 13/12 certificate rests on an exact
  prefix plus an analytic tail.
- **Extremal claims audited in the claim's own units: pass.**
  - The sharpness p_j(m) = m + 1 was recounted in itinerary counts, by
    cylinders (leg A), not through arc or cut sizes.
  - "Exactly seven points" was recomputed in the two laws' own values
    (leg C).
  - The display values of delta' were recomputed exactly.
- **Consequence sentences are claim surfaces: findings F1 and F6.** Every
  "hence/so" sentence was attacked. The theorem consequences hold. The fence
  and residual sentences understate what (d) yields (F1). The forcing
  sentence in (g) is undefined (F6).
- **Carry hypotheses actually used: pass.** The orbit form of (c) states
  pairwise distinct values, and (f) states a divergent orbit. Both are used,
  through L325(a).
- **A composition inherits its unproved premises: pass.** Each consumed
  clause appears in a premise statement: L329(a) (letter dichotomy, v >= 3
  exits), L329(b) (no 11), L329(c) (Lemma T, W values and recurrence, the
  multiplicative law), L325(a), and L330(e) for a comparison only. See (e)
  for L327.
- **Reproducibility notes are claims: finding F4.** The author's program
  reran verbatim with 20/20 passing, and its runtime notes hold. One check
  label claims a range that the program does not compute.
- **Verifier quotations are claims: not applicable to the reviewer.** The
  card's standing text is outside this subject, and this check belongs to the
  grader.
- **Verdict words spelled in full: complied.**
- **Certified-bracket functions fail loudly: not applicable.** The author's
  program has no capped bracket routine. Leg A's cylinder refinement raises
  an error when its cap is exhausted.
- **A harness leg with no failing input is decoration: finding F3.** The
  author's complexity check (b) cannot fail, as leg D shows. The constant
  check "18/25 < 9/10 < 1" cannot fail either. Each of this review's legs
  names its failing input.
- **A gate that reads caches instead of re-running: pass.** The author's
  program and all four legs recompute every quantity. Nothing reads a cached
  summary.
- **2-adic conjugacy misuse (Collatz-specific): pass.** Lemma T is applied to
  integers, residue classes modulo 2^{E_w}, and the residue classes are
  counted inside real intervals of integers. No property of the 2-adic shift
  is transferred to integers.
- **Disciplines.** No statistical inference is made. Each computational check
  above is matched to its stated coverage.

## (c) Weakest steps, re-derived

1. **The counting step of (c).**
   - Let x be odd in B_j with dwell_j(x) >= L. The points x, x_1, ...,
     x_{L-1} all lie in B_j, and none of x, ..., x_{L-2} is gamma, since gamma
     exits at once.
   - By L329(a) and (a)(iv), each step x_i -> x_{i+1} has valuation 1 if
     x_i < gamma and 2 otherwise, and equals f(x_i). So the real itinerary of
     x under f equals its valuation word w, of length L - 1.
   - The cut set S_{L-1} has at most L points, including the seam. It splits
     B_j into at most L half-open intervals, each carrying a single itinerary.
     A cut point carries its right neighbor's itinerary, by right-continuity.
   - w is a prefix of an internal word, so it has no 11, and its letter sum E
     satisfies E >= E_min(L).
   - By Lemma T, the first E parities of the T-orbit (1 followed by v - 1
     zeros for each letter v) determine x mod 2^E.
   - So within one interval of length l, the integers with dwell >= L form
     one residue class mod 2^E. There are at most l/2^E + 1 of them, which is
     at most l 2^{-E_min(L)} + 1.
   - Summing over at most L intervals of total length 2^j gives the law. The
     step holds.
2. **Constancy of itineraries on arcs in (b).**
   - On the circle, f is continuous at gamma: the left limit is 2^{j+1}, the
     right value is 2^j, and the two are identified. Its only discontinuity
     is at the seam.
   - So f^i is continuous off the points that reach the seam within fewer
     than i steps. Its letter changes only where f^i hits gamma or the seam.
   - Since f^{-1}(seam) = {gamma}, all such points lie in
     {seam} ∪ {f^{-k}(gamma) : k < m}.
   - On an open arc avoiding them, each f^i(arc), for i < m, is a connected
     set missing both letter boundaries, so the itinerary is constant there.
   - f maps right-neighborhoods to right-neighborhoods: at gamma onto those
     of 2^j, and at the seam onto those of (3 2^j + 1)/2. So cut points inherit
     the right arc's word.
   - Leg A confirms this with no sampling: every cylinder's left endpoint
     lies in S_m (A4), and the cylinders partition B_j (A1).
3. **The interface at gamma in (a)(iv).**
   - If j is odd, 2^{j+2} ≡ 2 (mod 3), so b_j = gamma - 1/3.
   - If j is even, 2^{j+2} ≡ 1 (mod 3), so b_j = gamma - 1.
   - In both cases, no integer lies strictly between b_j and gamma. So for
     integers x other than gamma, x <= b_j exactly when x < gamma.
   - For even j, 3 gamma + 1 = 2^{j+2}. So v = j + 2 >= 4, the next odd point
     is 1, and gamma always ends its run. A run whose step lands on gamma
     simply ends one step later, so no continuing step starts at gamma.
   - Leg A (A0) checks these identities for j <= 400, and leg B (B1)
     exhaustively for j <= 24.

The Abel layering in (e) was also re-derived:
sum_X dwell = L_0 |X| + sum over L_0 < L < L* of #{x in X : dwell >= L},
which is at most L_0 N(L_0) + sum N(L). Leg B (B5) checks the bound at every
admissible L_0 in every block 2..24.

## (d) Strongest attack

**Suffix counting against the dwell-cap fence.**

- **The idea.** dwell_j is a function of the point. So a run of dwell D
  entering at x contains its suffixes: for each i < D, the run's i-th point
  x_i satisfies dwell_j(x_i) = D - i. If D is finite, these points are
  distinct, because a repeat would put the orbit on a cycle inside B_j and
  make the dwell infinite.
- **The derivation.** Apply this at L = L*(j). The points x_0, ...,
  x_{D-L*} are D - L* + 1 distinct odd integers of B_j with dwell >= L*(j).
  So (d) forces D - L*(j) + 1 <= H_j <= L*(j), that is,

  dwell_j(x) <= 2 L*(j) - 1 <= (4/3)(j+1) + 3

  for every odd x in B_j with finite dwell.

- **The consequence for hover mass.** On a divergent orbit, distinct hover
  runs in B_j have disjoint suffix sets. Hence the sum over runs of
  (D_r - L* + 1) is at most H_j <= L*. The number of runs is also at most L*,
  so the block's hover dwell is at most L*(j)^2. The hover mass beyond a
  finite prefix is then at most
  sum_{j >= 2} L*(j)^2 2^{-j} <= sum_{j >= 0} (j+5)^2 2^{-j} = 76 (leg C, C9).
  The claim's own (d) therefore closes the hover channel unconditionally.
  This sharply contradicts the framing of the fence "no dwell cap of any
  shape is proved here", of the end of (f), "the hover residual gap is one
  factor of j^{2+eps} below capacity", and of (g)'s "leaving the hover
  residual one polylog below capacity".
- **Why it is not a refutation.** Each sentence has a reading that is
  literally true:
  - The card's text writes no cap.
  - The (f) clause compares the capacity-order cap with the cap that
    suffices.
  - (g) is declared not to be theorem content.

  The checklist itself requires a stronger corollary to become a new claim,
  not an in-place upgrade. So the attack yields a major understatement
  finding (F1), not a disproof. The census agrees with the cap and is far
  from it: the largest dwell in blocks 2..24 is below L*(j) in every block
  (leg B).

**Other serious attacks, all of which failed:**

- **Breaking the law (c) by exhaustive census.** Leg B checked every L at
  every odd integer of blocks 2..24. The worst count-to-bound ratio is
  0.444, at L = 3.
- **Breaking p_j(m) <= m + 1 by forward cylinder refinement.** Leg A covered
  j, m <= 40 with exact rationals and no sampling. It also recovered the full
  sharpness datum, with equality at every j = 3..40 and m <= 40.
- **Breaking the comparison claims beyond the author's grid.** Leg C used
  integer cross-multiplication on j, L <= 300, with W and E_min enumerated
  from words rather than taken from the recurrence.
- **Breaking the tails.** Leg C summed the even-m and odd-m geometric series
  separately, instead of using the author's pair recurrence.
- **Breaking the evidence.** Leg D planted a wrong map, which exposed F3.

## (e) Dependencies

**Consumed rows, derived from the frozen bytes:**

- **L329.** The setting, (a), (b) (no 11), and (c) (Lemma T, the values and
  recurrence of W, and the multiplicative law). These are load-bearing for
  (a)(iv), (b)'s comparison, (c) and (d). The (d) and (e) clauses enter only
  as comparison targets.
- **L325(a).** Divergence gives distinct values and finitely many odd points
  below any bound. This is load-bearing for the orbit form of (c) and the
  prefix in (f). L325(c)(5) supplies the occupancy currency named in (f).
- **L330(e).** Used only in the comparison sentences of (f) ("widening",
  "which remains true").

These match the commissioner's list (L325, L329, L330).

**Cited row the list omits: L327.** L327(c) is cited in the statement's
FENCES ("the L327(c) ceiling applies") and in the proof's closing remark. The
reviewer judges it **not consumed**. The fence sentence it annotates, that
(c) cannot by itself produce a summable-over-j bound, holds directly: (c)
places no constraint on dwell-1 points (L >= 2 only). So a configuration with
2^{j-2} dwell-1 runs in every block meets every bound of (c) and has block
mass 1/4 in every block, which is not summable. No theorem part rests on
L327. A grader who reads the parenthetical as an asserted premise would find
L327 below tier 1. This report gives both readings for that ruling.

**Standing read at filing, from `wiki/standing.md` on 2026-10-07:**

| Row  | Status | Tier | Stale mark | Requirement               |
| ---- | ------ | ---- | ---------- | ------------------------- |
| L325 | proved | 1    | none       | met                       |
| L329 | proved | 1    | none       | met                       |
| L330 | proved | 1    | none       | met                       |
| L327 | proved | 0    | none       | not consumed (see above)  |

The rows for L325, L329 and L330 match those in the frozen extraction. No
dependency grade was reported as pending.

## Findings

- **F1 (major; statement framing, not a disproof).** (d) implies the linear
  dwell cap dwell_j(x) <= 2 L*(j) - 1 for every odd x in B_j with finite
  dwell. With (f), it bounds every divergent orbit's hover mass by
  sum_j L*(j)^2 2^{-j} plus a finite prefix, so the hover channel is closed
  unconditionally (derivation in (d) above).
  - **Sentences affected.** The FENCES sentence "no dwell cap of any shape is
    proved here", the end of (f) ("the hover residual gap is one factor of
    j^{2+eps} below capacity") and (g)'s hover sentence. All three present
    the hover channel as open.
  - **Recommendation.** Correct those sentences. That is a change to the
    `statement:` field, so it makes a new frozen subject. Record the cap and
    the unconditional hover-mass bound as a new claim with its own
    verification. This review verifies only the two-line derivation, which
    consumes (d) and the definition of dwell_j.
- **F2 (minor; wording).** Read literally, the definition of dwell_j counts
  odd points "before the T-orbit first leaves B_j". That reading conflicts
  with the clause "equal to the dwell of any run entering at x".
  - **Witness: j = 4, x = 25.** T(25) = 38 lies outside B_4, but the next odd
    point 19 lies in B_4. The run is 25, 19, 29, so its dwell is 3, while the
    literal count is 1.
  - **Extent.** 2,796,191 odd x with dwell >= 2 in blocks 2..24 have their
    first T-step outside B_j (leg B).
  - **Resolution.** The odd-point reading is fixed by the "equal to" clause,
    by L329's run definition and by the proof. This review used that reading.
    Suggested wording: "before an odd point of its Syracuse sequence first
    falls outside B_j".
- **F3 (minor; evidence).** Check 2 of `evidence/main.py` ("p_j(m) <= m+1")
  cannot fail. Its arcs come from at most m + 1 cuts that it builds itself,
  and it reads one word per arc at a midpoint, which presupposes the
  constancy that (b) proves.
  - Leg D plants a doubling map, which has 444 or more itineraries at j = 3,
    m = 10. The author's check still reports ok.
  - The check "18/25 < 9/10 < 1" compares constants and also cannot fail.
  - The theorem stands on its proof and on leg A's independent recount.
- **F4 (minor; reproducibility).** The statement's sharpness range is j =
  2..16 at m = L*(j) - 1, and every (j, m) with 3 <= j <= 16 and m <= 20. The
  retained program does not recompute it: it scans j = 3..12, m <= 12, labels
  the rest "quoted as recorded", and calls it a datum "of the source estate",
  which the tree does not hold (conventions 4 and 8). Leg A now recomputes the
  full stated range by a different method and confirms it. The author's check
  label still overstates its own coverage.
- **F5 (minor; proof gap, filled).** The proof gets "p_2(m) = 3 for all
  m >= 2" from the death of the cut chain, which gives only p_2(m) <= 3. The
  lower bound needs two more facts:
  - The three arcs [4, 5), [5, 19/3) and [19/3, 8) carry the distinct
    length-2 words 12, 21 and 22.
  - p_j(m) does not decrease in m, since every length-m itinerary restricts
    to a length-2 one.

  The statement is true. Leg A (A3) confirms it for m <= 60.

- **F6 (minor; exploratory clause).** In (g), "mass mu_j forces non-hover
  dwells <= c log(1/mu_j)" uses mu_j without defining it, gives no base for
  the logarithm, and has no proof. Its literal forcing reading is not
  supplied by any part of the claim. It is outside theorem content by its own
  label. Suggested budget form: delta'(L_0) <= mu once
  L_0 >= (2/3)(1 + o(1)) log_2(1/mu), so the mid-dwell mass above such an L_0
  is at most mu + Q_j(L_0) 2^{-j}.

## Verdict

**refutation-failed.** Parts (a)-(f) of L335 survived every attack in this
review: re-derivation, exhaustive integer censuses, a forward cylinder
recount, exact arithmetic on wider grids, and planted-map testing of the
evidence. The consumed premises L325, L329 and L330 stand at tier 1 with no
stale mark.

The grader should rule on two points:

- F1, whose correction would change the `statement:` field.
- The L327 citation, judged not consumed in (e).

Findings F2-F6 are minor, and none changes the truth of the theorem content.
