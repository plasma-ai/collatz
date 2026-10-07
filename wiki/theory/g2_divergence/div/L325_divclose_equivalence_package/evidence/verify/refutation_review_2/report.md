---
name: theory/g2_divergence/div/L325_divclose_equivalence_package/evidence/verify/refutation_review_2/report
title: L325 second refutation-charge review
desc: |
  On 2026-10-07 a fresh-context reviewer (Opus 5.5), not the author,
  attacked the repaired whole statement of L325 under a refutation charge:
  readings of (a), the mod-3 lemma's edge cases, every bracket and constant
  of the five-way equivalence, and the quantifiers, strict bound and
  contrapositive of (e), with independent T-clock code. No counterexample
  or unproved load-bearing step was found; four wording findings are
  filed. Verdict: refutation-failed.
tags: []
sources: []
created: 2026-10-07T21:27:04Z
updated: 2026-10-07T21:27:04Z
---

# L325 second refutation-charge review

***

## Subject

- **Reviewer.** A fresh-context reviewer session (model Opus 5.5) commissioned
  for a tier-1 refutation-charge whole-claim review. The reviewer is not the
  author, did not help construct the subject, and had no prior context on L325
  or its family. The session was given only its assignment.
- **Frozen subject, as of 2026-10-07.** The `statement:` field of
  `wiki/theory/g2_divergence/div/L325_divclose_equivalence_package/_index.md`
  with its Conventions and Scope paragraphs, and
  `wiki/theory/g2_divergence/div/L325_divclose_equivalence_package/_proof.md`,
  both read from the commissioner's frozen extraction
  `tmp/review_L325/subject.md` (an ignored scratch path); the evidence program
  `wiki/theory/g2_divergence/div/L325_divclose_equivalence_package/evidence/main.py`;
  premises consumed: none; library sources: none.
- **Claim scope and convention.** Clauses (a), (b), (c) and (e) of the statement
  field (there is no clause (d)), for the map T(x) = (3x+1)/2 on odd x and x/2
  on even x over the positive integers, with odd points in Syracuse form
  x_{j+1} = (3x_j + 1)/2^{v_j}, and in (e) the T-clock (one T-step per time
  unit). Clause (e) is a conditional statement: its floor hypothesis is assumed,
  not certified.
- **Independent code.** `review_checks.py` in this folder, with the output of
  its full run in `review_checks_output.txt`. Rerun from the repository root:

  ```sh
  uv run --no-sync python wiki/theory/g2_divergence/div/L325_divclose_equivalence_package/evidence/verify/refutation_review_2/review_checks.py
  ```

  Add `--quick` for reduced ranges. The full run takes about 9 s and exits 0 iff
  all 17 checks pass. It needs `sympy` from the repository environment and
  nothing from `tools/`.

## Independence

- **Separation from authorship.** The reviewer did not write or edit any part of
  the subject and received no author plans, notes or explanations.
- **Material read.** The frozen extraction `tmp/review_L325/subject.md` in full;
  `docs/verification.md` in full; `docs/anatomy.md` section "Tiers"; the
  evidence program `evidence/main.py`, and the two shared helpers it imports
  (`syr_step` in `tools/core/maps.py`, `Checker` and `evidence_parser` in
  `tools/core/harness.py`); the header of `wiki/standing.md` and its rows for
  L92, L63, L326 and L683, the claims the subject mentions without consuming.
  The reviewer did not read the card file `_index.md`, the evidence index
  `evidence/_index.md`, or any file under `evidence/verify/` other than this
  folder, and did not read the L325 row of `wiki/standing.md`.
- **Subject unchanged.** What was read is the frozen text of the named paths as
  extracted on 2026-10-07; the reviewer edited no subject file.
- **Exposure.** Three items, all disclosed for the grader's materiality ruling.
  (1) The frozen proof itself carries a "Gloss at filing" paragraph naming
  Finding 1 of the earlier refutation-charge review under
  `evidence/verify/refutation_review/` (the strict left inequality of the dyadic
  bracket fails for divergent full series) and saying its grader confirmed it
  and the statement was corrected on 2026-10-07. This is one prior-cycle attack,
  received inside the commissioned subject. (2) The Scope paragraph in the
  extraction carries a sentence on the tier history of L325(e) ("tier 1 on the
  record below; it read tier 0 as of 2026-09-18T09:03:29Z"). (3) A directory
  listing made to locate the evidence program showed the names (only) of the
  files under `evidence/verify/`: `_index.md`, `kernel_correspondence.md`,
  `main.py` and the folder `refutation_review/`. None of these files was opened.
  No message beyond the assignment reached the reviewer. The attack plan below
  was chosen from the statement; the bracket in item (1) was re-derived in both
  the finite and the infinite case, as any review of that display would.

## (a) Restatement

Fix the map T on the positive integers. For a positive T-orbit, let x_0, x_1,
... be its odd values in order (the odd points), v_j = v_2(3x_j + 1),
e_p = v_0 + ... + v_{p-1}, R_p = 3^p/2^{e_p},
P_p = prod_{j<p} (1 + 1/(3x_j)), y_p = x_p/R_p, and V_j the number of indices p
with 2^j <= x_p < 2^{j+1}.

- **(a)** A positive orbit is unbounded exactly when x_k tends to infinity; and
  an orbit that is not eventually periodic never repeats a value.
- **(b)** For every j >= 1, x_j is congruent to (-1)^{v_{j-1}} modulo 3. So in
  any positive orbit only x_0 can be divisible by 3, and a forward window that
  avoids x_0 holds no odd point divisible by 3.
- **(c)** For every positive orbit whose odd points are pairwise distinct (this
  includes every divergent orbit), the five quantities sum 1/x_j, P_inf, y_inf,
  sum 1/R_j and sum V_j/2^j are all finite or all infinite. The explicit links
  are: 3 ln P_p <= sum_{j<p} 1/x_j <= (18/5) ln P_p for every p;
  y_p = x_0 P_p; sum_{j<p} 1/R_j = 3(y_p - x_0); and
  sum_j V_j 2^{-(j+1)} <= sum_j 1/x_j <= sum_j V_j 2^{-j}, with the left
  inequality strict when sum_j 1/x_j is finite.
- **(e)** On the T-clock, fix a base time s_0. For k > s_0 let N = k - s_0 and
  O_k the number of odd steps at times s_0, ..., k-1; call k W-tame when
  3^{O_k} <= 2^{N+W}. Hypothesis: sum_j 1/x_j is finite on every divergent
  orbit. Conclusion: on every divergent orbit, for every fixed W (and the fixed
  s_0), only finitely many times k are W-tame, since the values at tame times
  are distinct positive integers bounded by x_{s_0} 2^W P_inf. Per orbit,
  contrapositively: a divergent orbit with infinitely many W-tame times has
  sum_j 1/x_j infinite and sum_j V_j/2^j infinite.

Nothing in (a)-(e) asserts that a divergent orbit exists; (c) and (e) are about
any orbit with the stated property, and (e) is conditional on the floor.

## (b) Checklist verdicts

- **"Almost all" upgraded to "all".** Not present. No density or
  almost-all statement occurs; every clause is exact for each orbit.
- **Induction that presupposes termination.** Not present. (I1) is a finite
  telescoping product; (I2) a finite telescoping sum; the ledger of (e) a finite
  product over a window. No argument assumes an orbit reaches 1.
- **Probabilistic or averaging heuristics as proofs.** Not present. All steps
  are deterministic inequalities and identities.
- **Circular use of an equivalent statement.** Not present. (c) proves each
  equivalence directly from (I1), (I2), the logarithm bracket and the block
  bracket; (e) uses only (1) => (2) of (c) and distinctness from (a), neither of
  which presupposes (e).
- **Exceptional sets dropped from density arguments.** Inapplicable: no density
  argument.
- **Finite verification cited as more than base-case coverage.** Not present.
  The evidence program checks finitely many orbits as illustration; the
  statement and proof rely on it for nothing. The reviewer's code likewise
  only corroborates.
- **Relaxed or averaged system standing in for the actual objects.**
  Not present. Every object is the integer orbit itself.
- **2-adic conjugacy misuse (Collatz-specific).** Inapplicable: no 2-adic
  argument; the mod-3 lemma is a congruence on integers.
- **Model-class transport instead of entailment.** Inapplicable: no axiom
  system or certificate class.
- **Uniformity from finitely many instances.** Passes. The constants 3 and 18/5
  are derived for all t in (0, 1/3] analytically, not from instances. The bound
  in (e) depends on the orbit, s_0 and W, and the statement shows that
  dependence (x_{s_0} 2^W P_inf). Finding 1 concerns the implicit quantifier
  on s_0.
- **Extremal claims in the claim's own units.** Checked. The statement calls the
  constants "exact two-sided constants". Computed in the claim's own ratio
  (sum 1/x_j)/(ln P_p), a weighted mean of the per-term ratios
  (1/x)/ln(1 + 1/(3x)) = 3t/ln(1+t) at t = 1/(3x). Since ln(1+t)/t decreases
  in t, each per-term ratio lies in (3, 1/ln(4/3)], the maximum at x = 1, and
  1/ln(4/3) is certified in [3.476, 3.477] (leg C). So the stated
  inequalities hold; 3 is approached (ratio tends to 3 as x grows) but never
  attained, and 18/5 = 3.6 is never approached. The constant 5/6 in the
  intermediate bracket t - t^2/2 >= (5/6) t is attained at t = 1/3. If "exact"
  were read as "sharp", the upper constant would fail; read as "explicit", which
  the following sentence supports, it holds. Finding 2.
- **Consequence sentences are claim surfaces.** Each attacked separately:
  (b) "hence at most one odd point, necessarily the first, is divisible by 3":
  holds, including when x_0 recurs in a periodic orbit (a recurrence at index
  j >= 1 would be divisible by 3, contradicting the congruence). (b) "any
  forward window not containing the first odd point has none": holds for odd
  points; even T-values after x_0 are also never divisible by 3, since they are
  (3x+1)/2^i. (c) "in particular any divergent orbit": holds by (a). (e) "tame
  values are distinct positive integers below x_{s_0} 2^W P_inf": holds,
  strictly (Finding 3). (e) per-orbit contrapositive: this is stronger than
  the formal contrapositive of the universally quantified implication, and the
  proof supports the per-orbit form because it uses only the fixed orbit's own
  reciprocal sum. The dyadic consequence follows by (c).
- **Carry hypotheses actually used.** Passes. (c) carries pairwise distinct odd
  points, which is what makes each V_j finite; (e) carries the floor hypothesis
  explicitly, and the statement presents its conclusion only as conditional
  ("If ... then ..."). Distinctness of T-values at tame times is supplied by
  (a) for divergent orbits.
- **A composition inherits its unproved premises.** Passes for the claim: the
  frozen statement and proof consume no ledger row. The Scope paragraph sentence
  "L683 supplies its floor hypothesis, so the forward composition gives the
  tame-face exclusion" is a composition outside the statement field resting on
  L683, which `wiki/standing.md` lists at tier 0; this review warrants nothing
  about that composition, and the paragraph names L683's tier 0 itself.
- **Reproducibility notes are claims.** Rerun verbatim. `evidence/main.py`
  printed "ALL CHECKS PASS (8 checks)" and exited 0 in both the full run
  (0.77 s) and `--quick` (0.15 s), matching its docstring's runtimes
  (~1 s, ~0.3 s) and its eight listed checks.
- **Verifier quotations are claims.** The frozen proof's gloss characterizes the
  earlier review's Finding 1 and its grader's confirmation. Checking it would
  need the earlier review, which is outside this reviewer's read set; the
  grader or integrator checks it. The gloss's mathematical content (strictness
  survives for finite prefixes and convergent series, fails for divergent full
  series) was re-derived here and is correct.
- **Verdict words spelled in full.** The subject carries no verdict word; this
  report writes refutation-failed in full.
- **Certified-bracket functions fail loudly.** Inapplicable to the author's
  program, which uses only exact integers and Fractions. The reviewer's
  logarithm brackets are alternating partial sums with a fixed term count and an
  assertion lo <= hi; t <= 1/3 makes the 41-term remainder below 10^-20, far
  inside every margin used.
- **A harness leg with no failing input is decoration.** Author's legs: (1) and
  (2) fail on a wrong congruence sign; (3) fails on a wrong product or
  normalization; (5) fails on an off-by-one block index (the reviewer's leg D
  control shows this); (6) fails if the ledger misses the (1 + 1/(3x)) factor.
  Leg (4) is near-tautological: on its grid t <= 1/3, t(1 - 3t) >= 0 cannot
  fail, and the identity check is a polynomial identity. It is harmless, since
  the inequality is proved in the text, but it carries no evidential weight.
  The reviewer's leg F is an illustration of a reading, labelled as such.
- **A gate that reads caches.** Inapplicable: both programs recompute
  everything on each run and read no stored output.

## (c) Weakest steps re-derived

**1. The dyadic bracket in the infinite case.** Each odd point x lies in exactly
one block [2^j, 2^{j+1}), where 2^{-(j+1)} < 1/x <= 2^{-j}. Distinct odd points
give each V_j finite. All terms are nonnegative, so regrouping
sum_p 1/x_p by blocks is valid in [0, inf], and summing the termwise bounds
gives sum_j V_j 2^{-(j+1)} <= sum_p 1/x_p <= sum_j V_j 2^{-j}. If
sum_p 1/x_p is finite, the difference sum_p (1/x_p - 2^{-(j_p+1)}) is a
convergent series of positive terms with at least one term, so the left
inequality is strict. If sum_p 1/x_p is infinite, the right side is infinite,
the left side is half the right side, so both are infinite and only <= holds.
The statement asserts exactly this. Finiteness transfers both ways because the
two outer sums differ by the factor 2.

**2. The bound in (e) and its finiteness.** On the T-clock an even step gives
2 x_{t+1} = x_t, and an odd step gives 2 x_{t+1} = 3x_t(1 + 1/(3x_t)).
Multiplying over t = s_0, ..., k-1 gives
2^N x_k = x_{s_0} 3^{O_k} P_win, with P_win the product of (1 + 1/(3x_t)) over
the odd times in the window. Each odd T-value is an odd point x_j, at its own
index, so P_win is a product over a finite set of indices of factors greater
than 1, all of which appear in P_inf; hence P_win <= P_inf, and in fact
P_win < P_inf, since the orbit has infinitely many odd points outside the
window and each contributes a factor above 1. The floor on this orbit gives
P_inf <= exp((1/3) sum 1/x_j) < inf. At a W-tame k,
x_k = x_{s_0} 3^{O_k} P_win 2^{-N} <= x_{s_0} 2^W P_win < x_{s_0} 2^W P_inf.
A divergent orbit is unbounded, so not eventually periodic, so its T-values
are pairwise distinct; distinct tame times give distinct positive integers
below a fixed bound, and there are finitely many. W may be any real number.

**3. The logarithm constants.** Let f(t) = ln(1+t) - t + t^2/2. Then f(0) = 0
and f'(t) = t^2/(1+t) >= 0, so ln(1+t) >= t - t^2/2 for t >= 0; and
ln(1+t) <= t by concavity. Also t - t^2/2 - (5/6)t = t(1 - 3t)/6 >= 0 for
0 <= t <= 1/3. With t_j = 1/(3x_j) <= 1/3, (5/6)t_j <= ln(1+t_j) <= t_j.
Summing over j < p: (5/18) sum 1/x_j <= ln P_p <= (1/3) sum 1/x_j, which
rearranges to 3 ln P_p <= sum 1/x_j <= (18/5) ln P_p. Both sides increase with
p, so the limits are finite together. Then y_p = x_0 P_p from (I1), and
y_{p+1} - y_p = y_p/(3x_p) = 1/(3R_p), which sums to
sum_{j<p} 1/R_j = 3(y_p - x_0); check at p = 1: 1/R_0 = 1 and
3(y_1 - x_0) = 3 x_0/(3x_0) = 1.

## (d) Strongest attack

The strongest attack targeted the quantifiers of (e). The definition fixes a
base time s_0 only implicitly ("for s_0 < k, N = k - s_0, O_k = ..."), and the
conclusion quantifies only W ("for every fixed W, only finitely many W-tame
times k"). If s_0 were free, so that k is tame when some s_0 < k makes
3^{O_k} <= 2^{N+W}, then taking s_0 = k - 1 at an even step gives
3^0 <= 2^{1+W} for every W >= -1. Every positive orbit has infinitely many even
steps: if all steps from some time t on were odd, then
x_{t+n} + 1 = (3/2)^n (x_t + 1) for all n, so 2^n would divide x_t + 1 for
every n, which is impossible. So under the free reading every orbit has
infinitely many 0-tame times, and (e) would assert that the floor rules out
divergent orbits altogether, which the proof does not show. Leg F of the
reviewer's code illustrates the free reading: over 400 steps of four random
orbits, the free-reading 0-tame count equals the even-step count.

The attack fails against the claim as written. The definitions index N and O_k
by k alone, the conclusion counts "times k", and the bound x_{s_0} 2^W P_inf
names a single s_0, so the only coherent reading fixes s_0 first; under it the
argument of section (c), step 2, is complete for each s_0 and each real W. The
attack leaves a wording defect, filed as Finding 1.

Other attacks that failed:

- **Reading of x_k in (a).** In (a) x_k could mean odd points or all T-values.
  Both readings are true: between odd points the T-values are at most
  (3x+1)/2 of the preceding odd point, so an unbounded orbit has unbounded odd
  points; it is not eventually periodic, so its odd points are distinct and
  tend to infinity. Finding 4 records the notation overload.
- **Edge cases of (b).** The orbit of 1 (odd points 1, 1, ...); orbits starting
  at an even multiple of 3 (6 -> 3: x_0 = 3); x_0 = 3 (x_1 = 5, v_0 = 1,
  5 = -1 mod 3). All agree with the congruence. Leg A checked every start up to
  30,000, even starts included, over 400 T-steps, reading v from the T-clock.
- **Hypothesis mismatch in (e).** The floor is a sum over odd points, the ledger
  is a product over odd T-steps. These index the same values, one factor per
  odd point, so P_win is a sub-product of P_inf. If the floor were read as a
  sum over all T-values, it would be a stronger hypothesis, and the conclusion
  follows a fortiori; the contrapositive's sum then diverges a fortiori too.
- **Window before the first odd point.** If s_0 precedes x_0's time, the window
  holds even values first; the ledger and the sub-product argument are
  unchanged.
- **Exact identities on large orbits.** Legs B, D and E checked (I1), (I2), the
  dyadic bracket on every prefix, and the ledger and tame bound on all pairs
  s_0 < k (236,361 tame pairs at W in {-2, 0, 1, 3}) on random 256-bit starts
  and on 27, 97 and 871, in exact arithmetic. No mismatch.

## (e) Dependencies

Derived again from the frozen bytes: the statement and proof consume no ledger
row, matching the commissioner's list (none). The subject mentions four claims
without consuming them; their rows in `wiki/standing.md`, read at filing on
2026-10-07:

- L92 (renormalized value identity), proved, tier 0. Named in Conventions and
  the proof as the general identity of which (I1)/(I2) are an instance; the
  proof re-derives (I1)/(I2) in full and uses nothing from L92.
- L63 (quantified drift floor), proved, tier 1. Named in Conventions as context
  for the omitted old clause (d); no clause uses it.
- L326 (mod3 sieved packing cap), proved, tier 0. Named in Conventions and in
  the proof's Remarks about the unclaimed converse; no clause uses it.
- L683 (garcia tal floor), proved, tier 0. Named in the Scope paragraph as the
  source of the floor hypothesis for a composition outside the statement; (e)
  assumes the floor as an explicit hypothesis and does not consume L683.

No consumed premise exists, so (e) is satisfied vacuously. No stale mark
appears on any row read.

## Findings

None of these findings refutes a clause or breaks the proof; each is a wording
repair for the author.

1. **Implicit base time in (e).** The statement fixes s_0 only through "for
   s_0 < k" and quantifies "for every fixed W" without "for every fixed s_0".
   With s_0 free, every orbit has infinitely many 0-tame times (section (d)),
   and the conclusion would become a statement the proof does not establish.
   The proof fixes s_0 ("Fix T-clock times s_0 < k"). Suggested wording: "fix
   a base time s_0; then for every fixed W only finitely many times k > s_0
   are W-tame".
2. **"Exact" constants.** The constants 3 and 18/5 are valid, explicit and
   uniform, but not sharp: the per-term ratio lies in (3, 1/ln(4/3)] with
   1/ln(4/3) in [3.476, 3.477], so 18/5 is never approached and 3 is
   approached but never attained. "Explicit" would avoid the sharpness
   reading.
3. **"Below" in (e).** The proof derives x_k <= x_{s_0} 2^W P_win and
   P_win <= P_inf, then says "below the fixed bound". The strict form is true
   (P_win < P_inf, section (c) step 2) but the proof does not say why. The
   finiteness conclusion needs only <=.
4. **Notation overload of x.** In (a)-(c), x_j and x_k index odd points; in (e)
   x_k and x_{s_0} index T-clock values, while the floor's sum_j 1/x_j and the
   occupancy V_j still index odd points. Every reading checked is true (section
   (d)), but the switch is unannounced except by "on the T-clock write".

Observation, not a new finding: the proof's display for (1) <=> (5) still
reads "sum_j V_j 2^{-(j+1)} < sum_p 1/x_p" with "strict once the orbit is
nonempty", which is false for a divergent full series. The statement field
already carries the corrected form, and the frozen proof's own gloss says so;
aligning the display with the statement would remove the inconsistency.

## Verdict

**refutation-failed.** Clauses (a), (b), (c) and (e) of the statement field
survive the attacks above as stated, read with the base time s_0 fixed in (e).
The proof is complete for each clause, consumes no ledger row, and presents
(e) only as conditional on its floor hypothesis. The four findings are wording
repairs that do not touch the mathematics.
