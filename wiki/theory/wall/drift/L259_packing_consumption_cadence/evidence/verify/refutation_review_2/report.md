---
name: theory/wall/drift/L259_packing_consumption_cadence/evidence/verify/refutation_review_2/report
title: L259 second refutation-charge review
desc: |
  2026-10-07. Independent fresh-context tier-1 refutation-charge
  whole-claim review of L259 by a reviewer (Claude Opus 5.5, model
  claude-opus-5-5). Attacks: the L63 transfer, the exact kill depths
  p* in their own units, the A = 9/10 cover sentence, the two-ahead
  not-fired sweep at M = 60 and for every M, the cadence brackets and
  the division-of-labor legs, by an independent interval-arithmetic
  route. Verdict: refutation-failed, with six non-refuting findings.
tags: []
sources: []
created: 2026-10-07T21:06:30Z
updated: 2026-10-07T21:12:43Z
---

# L259 second refutation-charge review

***

## Subject

- **Reviewer.** An independent reviewer in a fresh context (model
  Claude Opus 5.5, `claude-opus-5-5`). The reviewer is not the author
  of L259, did not help construct it, and had no prior context on it.
  No grader is named here; the grade is a separate assignment.
- **Frozen subject, as of 2026-10-07.** The `statement:` field of
  `wiki/theory/wall/drift/L259_packing_consumption_cadence/_index.md`
  with its in-statement convention; the proof
  `wiki/theory/wall/drift/L259_packing_consumption_cadence/_proof.md`;
  the evidence program
  `wiki/theory/wall/drift/L259_packing_consumption_cadence/evidence/main.py`
  (the evidence `_index.md` and `evidence/verify/` excluded); the
  statement field and standing row of the premise L63; library
  sources: none. The reviewer read the commissioner's extraction of
  this cut, `tmp/review_L259/subject.md`, a scratch file outside the
  durable record.
- **Claim scope and convention.** Map: Syracuse, the odd part of
  3x + 1 on odd positive x (`tools/core/maps.py`, `syracuse`). For an
  odd positive orbit (x_j) with halving totals S_j (S_0 = 0),
  R_j = 3^j/2^{S_j}, y_j = x_j/R_j, P_p = y_p/x_0. The schedule uses
  c = 4947/1000, base depth 30, q_0 = 78007953752, marks
  q_m = q_0 6^m and depths u_m sized one mark ahead. Every leg is an
  exclusion about divergent positive orbits, or a test reported as
  not fired; no realizability is claimed.
- **Independent code.** `independent_legs.py` in this folder, with one
  run's printed output in `output.txt`. Rerun from the repository
  root with
  `uv run --no-sync python wiki/theory/wall/drift/L259_packing_consumption_cadence/evidence/verify/refutation_review_2/independent_legs.py`;
  it exits 0 iff every check passes, in about five seconds. It
  shares no code with the author's program; its routes are described
  in its docstring and under (b) below.

## Independence

- **Separation from authorship.** The review ran as an isolated
  assignment in a fresh context. The reviewer received only the
  assignment, which named the subject, the contract and the record
  folder, and supplied no attacks, verdicts or advocacy.
- **Material read.** `tmp/review_L259/subject.md` in full; the
  evidence program `evidence/main.py` in full; the body of
  `_proof.md`, compared with the extraction and found to match it
  (the file adds only its frontmatter); `docs/verification.md` in
  full; `docs/anatomy.md` section "Tiers"; the rows of L63, L29, L31
  and L92 in `wiki/standing.md`, read by an exact row lookup; the
  `syracuse` definition lines in `tools/core/maps.py`; the
  dependency line for `mpmath` in `pyproject.toml`. The reviewer did
  not read the card `_index.md`, the evidence `_index.md`, or any
  file under `evidence/verify/` other than this folder.
- **Exposure.** A directory listing of `evidence/verify/` showed the
  names `_index.md` and `refutation_review` (an earlier record
  folder); no content of either was read. The assignment states
  that this is a fresh blind cycle on a repaired statement, and the
  proof itself mentions a superseded draft (a spacing threshold near
  6^{6/5}); neither supplies an attack, a verdict or the earlier
  cycle's findings. No message reached the reviewer after the
  assignment. No broad filesystem search was run.
- **Subject unchanged.** The modification times of the extraction,
  `_proof.md` and `evidence/main.py` were the same at the start and
  at the end of the review. The text assessed is the frozen text of
  the named paths on 2026-10-07.

## (a) Restatement

Let x_0 be odd and positive and let (x_j) be its Syracuse orbit, with
S_j the total number of halvings in the first j blocks,
R_j = 3^j/2^{S_j} and y_j = x_j/R_j (exact rationals). Then
P_p := y_p/x_0 equals the product over j < p of (1 + 1/(3 x_j)), which
is L63's packing product at the C-cut just after the p-th odd step.
If the orbit is divergent, its values are pairwise distinct, so by
L63(ii) P_p <= e^{1/2} p^{1/6} for every p >= 1.

The schedule is a fixed integer sequence, not an orbit: c = 4947/1000,
q_0 = max{q : (2^30 c)^6 >= (6q)^5} = 78007953752, q_m = q_0 6^m, and
u_m = min{u >= 30 : (2^u c)^6 >= q_{m+1}^5}.

For every divergent positive orbit and every p >= 1:

- (i) y_{j+1} = y_j + 1/(3 R_j) exactly; hence
  sum_{j<p} 1/R_j = 3 x_0 (P_p - 1) <= 3 x_0 (e^{1/2} p^{1/6} - 1),
  and for each V the number of j < p with R_j <= 6^V is at most
  3 x_0 6^V (e^{1/2} p^{1/6} - 1).
- (ii) For each rational A < 2000/1649 and each j_0 >= 1 there is an
  explicit p* such that no divergent orbit has
  R_j <= (A/x_0) j^{5/6} for all j in [j_0, p*). The identity
  2000 * 4947 = 6 * 1000 * 1649 makes 2000/1649 six times 1/c. The
  instances: A = 1/c is contradicted at p* = 2 (j_0 = 1) and
  p* = 225 (j_0 = 100); A = 9/10, which exceeds 6^{5/6}/c (integer
  certificate given), is contradicted at p* = 73 (j_0 = 1) and
  p* = 84372 (j_0 = 100).
- (iii) The reading "R_j <= 2^{u_m}/x_0 on each stretch
  (q_m, q_{m+1}]" is contradicted already through mark M = 2, and the
  contradiction inequality holds at every M in [2, 60], by exact
  stretch sums. With the band raised to 2^{u_{m+1}} (two marks ahead)
  the same test does not fire at any M <= 60, and asymptotically it
  never fires because 6^{5/6} > 4.45 > 3.26 > g(6).
- (iv) With g(lambda) = sum_{i=0..5} lambda^{-i/6}, a dwell at Lambda
  times the stretch-start demand, with mark spacing lambda,
  over-consumes by lambda^{5/6} g(lambda)/Lambda (leading order). The
  one-ahead schedule has Lambda = r lambda^{5/6} with r in [1, 2), so
  its band fires at spacing 6 and at spacing 10 (the decade staircase
  fires at K* = 2). The certified brackets give g(6) > 3 > g(10).
- (v) Counting distinct odd values excludes the value-band reading at
  every mark m <= 60 (10 q_m > 2^{u_m} + 1). The odd harmonic sum
  sum_{i<p} 1/(2i + 1) is below 3 (e^{1/2} p^{1/6} - 1) at
  p in {10, 100, 10^4, 10^6}. Counting is silent on R-bands (the 703
  orbit has a 12-step R <= 1 set with distinct values spanning a
  factor > 100), while (i) bounds them.

Every leg excludes a reading or reports a test as not fired; a
not-fired test asserts nothing.

## (b) Checklist verdicts

Canonical failure modes:

- **"Almost all" upgraded to "all": pass.** No density or
  almost-all statement occurs. Every quantifier is over all divergent
  orbits, or over an explicit finite range of marks.
- **Induction presupposing termination: pass.** The only recursion is
  the telescoping of y_j over a finite prefix j < p, which needs no
  termination.
- **Heuristics presented as proofs: pass, with finding F5.** The
  "over-consumes by lambda^{5/6} g(lambda)/Lambda" factor in (iv) is a
  leading-order limit, not an exact value. No conclusion rests on it:
  each "fires" and "does not fire" verdict is backed by exact sums,
  and the all-M two-ahead verdict by the analytic bound in (c).
- **Circular use of an equivalent statement: pass.** The proof uses
  L63(ii) and elementary arithmetic; nothing equivalent to L259 is
  assumed.
- **Exceptional sets dropped from density arguments: inapplicable.**
  There is no density argument.
- **Finite verification cited as more than base-case coverage: pass.**
  The finite ranges ([2, 60], m <= 60, the four tested p) are stated
  as finite. The two infinite assertions are proved analytically:
  "every A < 2000/1649" by integral comparison, and "two-ahead never
  fires" by the bound in (c).
- **Relaxed or averaged system standing in for the actual objects:
  pass.** The objects are the integer orbits and the exact rationals
  R_j and y_j. The schedule is a fixed integer sequence that the
  statement says is not an orbit.
- **2-adic conjugacy misuse: inapplicable.** No 2-adic object or
  shift transport is used.

Named patterns:

- **Model-class transport instead of entailment: inapplicable.** No
  axiom systems or certificate classes are classified.
- **Uniformity from finitely many instances: pass.** In (ii), p* depends
  on A and j_0 and does not depend on x_0 (x_0 cancels from both
  sides). The statement claims no uniform p*. The (iii) and (v)
  ranges are explicit and finite.
- **Extremal claims audited in the claim's own units: pass, with
  finding F1.** M* = 2 and K* = 2 were recomputed as consumption over
  budget with the true e^{1/2}. At M = 1 the ratio is 0.8393
  (certified not fired) and at M = 2 it is 1.0876 (fired); for the
  decade staircase k = 1 is not fired and k = 2 fires. The p* values
  are not presented as minimal in the statement, but they are the
  first firings of the author's lossy test only (F1).
- **Consequence sentences are claim surfaces: pass, with finding F2.**
  The following were attacked separately: "realizations of the
  schedule must overshoot its standing peaks" (exactly the negation
  of the excluded reading, so it holds); "not a horizon artifact"
  (proved for every M); "dies at BOTH cadences" (certified sums);
  "packing binds strictly tighter at the factor-6 cadence, in the
  overshoot norm" (g(6) > g(10), and g is strictly decreasing); and
  "a certified cover of the one-mark-ahead dwell level" (true only for
  the unrounded level, F2).
- **Carry hypotheses actually used: pass.** Divergence, which gives
  distinct values, is carried on every leg. Realizability of the
  schedule is disclaimed, and no leg uses it.
- **A composition inherits its unproved premises: pass.** The only
  consumed clause is L63(ii): distinct odd-step values among the
  first p steps give P <= C(k) and E <= 1/2 + (1/6) log k for k >= 1.
  L259 consumes it at k = p with distinctness from divergence, which
  is exactly the clause's hypothesis. L63 stands at tier 1. The L92
  and L29 "terrain" mentions are re-derived inline (see (e)).
- **Reproducibility notes are claims: pass, with findings F3 and F6.**
  The author's program was rerun on 2026-10-07 from the frozen bytes.
  It printed "ALL CHECKS PASS (25 checks)" in full mode and "(20
  checks)" with `--quick`, in about 0.4 s and 0.12 s of wall time,
  consistent with the docstring's approximate runtimes. Its
  two-ahead check is labeled "at any M <= 60" but loops only over
  M = 1..59 (F3). The docstring's "2^181-scale anchor 2^180 * 5 - 1"
  has bit length 183 (F6).
- **Verifier quotations are claims: inapplicable to the reviewer.**
  The card's standing text is outside the subject; this check is the
  grader's.
- **Verdict words spelled in full: pass.** This report uses
  refutation-failed in full.
- **Certified-bracket functions fail loudly: pass.** The author's
  `pathcap_pstar` raises `RuntimeError` at its fence. The schedule
  searches have no cap. One instance was derived by hand and agreed
  with the code: A = 1/c, j_0 = 1 gives consumption
  >= 4.947 x_0 > 2.552 x_0 >= the budget at p = 2.
- **A harness leg with no failing input is decoration: pass, with a
  note in F5.** Each numeric leg has a failing input, such as a wrong
  q_0, a wrong p*, a bracket numerator moved by 1, or a different
  dwell count. The geometric-identity leg checks a polynomial identity
  at four points and cannot fail. It is decoration, but no statement
  sentence rests on it.
- **A gate that reads caches: pass.** Both programs recompute
  everything from the frozen bytes; neither reads a stored summary.

The two neighbouring disciplines: no statistical inference occurs, so
the correlated-samples discipline is inapplicable. Each computational
check was matched to its coverage under the evidence contract; the
one coverage mismatch is F3.

### Independent routes used

- Schedule: integer-only searches, seeded by a float estimate and
  corrected by exact integer comparisons, recover q_0 = 78007953752,
  u_0 = 30 and r_m in [1.000000, 1.994794] for every m <= 60.
- Ledger (i): the packing product is computed from L63's own
  definition, as the product over the C-orbit's odd steps, rather than
  as x_p/R_p. The checks run over all 1500 odd starts below 3000 plus
  the seeds 2^89 - 1 and 3^60 + 2, at every prefix before the value 1.
  The identity holds exactly. The cap P_p < e^{1/2} p^{1/6} and the
  V = 0, 1, 2 dwell ledgers are certified by interval arithmetic.
- Path cap (ii): certified interval sums of the true summands
  j^{-5/6}, against the true e^{1/2} and also against 1649/1000.
- Bands (iii)/(iv): exact Fraction stretch sums against an interval
  budget with the true e^{1/2}. The fire direction uses the
  consumption with the endpoint term dropped. The not-fired direction
  uses the full consumption.

## (c) Weakest steps, re-derived

1. **Transfer of L63(ii) to the Syracuse frame.** One block gives
   x_{j+1} 2^{S_{j+1}} = (3 x_j + 1) 2^{S_j}. Dividing by 3^{j+1}:
   y_{j+1} = y_j + 2^{S_j}/3^{j+1} = y_j + 1/(3 R_j). Since
   R_j y_j = x_j, y_{j+1}/y_j = 1 + 1/(3 x_j), so
   P_p = prod_{j<p} (1 + 1/(3 x_j)). On the C-orbit, the odd steps
   before the C-cut just after the p-th odd step are at the values
   x_0, ..., x_{p-1}, so k = p and L63's product is the same P_p. A
   repeated value makes the orbit eventually periodic, hence bounded,
   so a divergent orbit has distinct values. L63(ii) then gives
   P_p <= C(p) <= exp(1/2 + (1/6) log p) = e^{1/2} p^{1/6}.
   Telescoping gives (i). Each j with R_j <= 6^V contributes at least
   6^{-V}, which gives the dwell count. The independent leg confirms
   on data that the C-orbit product equals 1 + (1/(3 x_0)) times the
   reciprocal-R sum at every prefix.
2. **(ii) for every rational A < 2000/1649 and every j_0 >= 1.** The
   summand j^{-5/6} decreases, so
   sum_{j_0 <= j < p} j^{-5/6} >= integral from j_0 to p of
   x^{-5/6} dx = 6 (p^{1/6} - j_0^{1/6}). Dropping the j < j_0 terms,
   a cap rider has
   sum_{j<p} 1/R_j >= (6 x_0/A)(p^{1/6} - j_0^{1/6}). The budget is
   below 3 x_0 (1.649 p^{1/6} - 1) = x_0 (4.947 p^{1/6} - 3). For
   0 < A < 2000/1649, 6/A > 4.947, so the contradiction holds once
   p^{1/6} > (6 j_0^{1/6}/A - 3)/(6/A - 4.947). That is an explicit
   p*, and x_0 cancels. For A <= 0 the cap is impossible at once. The
   identity 2000 * 4947 = 9894000 = 6 * 1000 * 1649 holds, with
   4947 = 3 * 1649. The stated instances are certified kills (leg 3).
3. **(iii) two-ahead never fires, at any M.** The minimality of
   u_{m+1} gives 2^{u_{m+1}} >= q_{m+2}^{5/6}/c = 6^{10/6} q_m^{5/6}/c.
   So the full consumption through M (endpoint included) is at most
   sum_{m<M} 5 c q_m^{1/6} 6^{-10/6}. Since
   5/(6^{1/6} - 1) = 6^{5/6} g(6) and q_0^{1/6} 6^{M/6} = q_M^{1/6},
   this sum is below c g(6) 6^{-5/6} q_M^{1/6}. The budget is
   3 e^{1/2} q_M^{1/6} - 3. The certified coefficient
   3 e^{1/2} - c g(6) 6^{-5/6} is at least 1.3585, and
   q_M^{1/6} >= q_1^{1/6} > 88 for M >= 1, so the margin exceeds
   119 > 3. The test never fires, at M = 60 or beyond. The argument
   uses only r >= 1. The author's sketch (6^{5/6} > g(6)) omits the
   factor c/(3 e^{1/2}) = 1.00017, which this margin absorbs.

## (d) Strongest attack

The strongest attack targeted the claim's finite-horizon and extremal
surfaces, where a refutation was most likely.

1. The author's not-fired sweep for two-ahead stops at M = 59, its
   loop bound being `len(depths) - ahead`. It also uses the upper
   enclosure 1649/1000 and the endpoint-dropped consumption, which is
   the non-certifying direction for a "does not fire" verdict. So the
   statement's "does NOT fire at any M <= 60" was not machine-certified
   at M = 60, and "not fired" was not certified at any M. The attack
   looked for an M <= 60 (or any M) where the two-ahead test fires.
   **Failed:** with the full consumption and the true e^{1/2}, leg 4
   certifies not fired at every M in [1, 60]. The largest
   consumption-to-budget ratio is 0.5767, and at M = 60 it is 0.5027.
   The bound in (c)3 covers every M.
2. The attack also took p* as the first contradiction depth, in the
   claim's own units. **Partly succeeded, without refuting:** the
   true first certified kills are p = 2, 224, 33 and 82464 (82705
   against the 1649/1000 budget), against the stated 2, 225, 73 and
   84372. The stated values come from the ceiling sixth roots
   m_j = ceil(j^{5/6}), whose relative loss is largest at small j.
   The statement only says each A "dies at p*". A kill at an earlier
   p implies the kill at every later p, and each stated p* is itself a
   certified kill. So every sentence holds as written, and the
   minimality reading is not asserted (F1).
3. The attack tried to chain (ii) into (iii): if A = 9/10 really
   covered the one-ahead standing peaks, (ii) would subsume (iii).
   **Showed only a wording gap:** the rounded peak 2^{u_m} reaches
   1.7948 q_m^{5/6} at a stretch start, which exceeds 2000/1649. It is
   covered by (9/10)(q_m + 1)^{5/6} at only 1 of the 61 marks m <= 60.
   The statement's certificate covers only the unrounded coefficient
   6^{5/6}/c = 0.899741 (F2). (iii) does not rely on (ii), so no
   conclusion falls.

Other attacks that failed: q_0, u_m and r_m recomputed by integer
search; the 6^{-i/6} and 10^{-i/6} brackets checked at 60 digits and
as integer sixth-power comparisons (g(6) = 3.2279, g(10) = 2.8239,
6^{5/6} = 4.451018); the 703 exhibit (62 blocks; R <= 1 at
j = 0 and 51..61; values 703, 157, 59, 89, 67, 101, 19, 29, 11, 17,
13, 5; max/min = 140.6); the odd harmonic sum against the shadow by
the digamma closed form (for example 7.8895 < 46.4616 at p = 10^6;
the shadow is valid because prod (1 + a_j) >= 1 + sum a_j); and
10 q_m > 2^{u_m} + 1 for m <= 60.

## (e) Dependencies

Consumed premises, derived again from the frozen bytes: **L63** only,
clause (ii), in (i) and through it in every budget of (ii)-(v). The
commissioner's list (L63) is complete; there is no assignment defect.

The other mentions are not (e) citations:

- **L92** ("L92 terrain, re-derived") is re-derived in full in one
  line of the proof and checked in (c)1.
- **L29** ("L29 terrain") stands for the remark that a repeated value
  closes a cycle, which the proof states and which is immediate.
- **L31** appears only inside L63's statement.

Standing read at verdict filing (2026-10-07, `wiki/standing.md`):

- L63: `| L63 | quantified drift floor | wall | proved | 1 |  |`, so
  tier 1 with no stale mark. This matches the frozen row.
- For disclosure: L92 is at tier 0 (`proved | 0`), L29 at tier 1 and
  L31 at tier 1. Since L92 is not consumed, its tier does not affect
  (e).

(e) passes.

## Findings

None of the findings refutes the statement or breaks the proof.

- **F1 (precision, statement (ii)).** The kill depths p* = 225, 73 and
  84372 are the first firings of the author's lossy machine test,
  which uses ceiling sixth roots and the 1649/1000 enclosure. They are
  not the first contradiction depths: those are 224, 33 and 82464 with
  the true e^{1/2} (2 agrees). Each stated p* is a valid certified
  kill, and the statement claims no minimality. Suggested wording:
  "is contradicted by p* = ...", or name the test that fixes p*.
- **F2 (precision, statement (ii)).** "A = 9/10, a certified cover of
  the one-mark-ahead dwell level" holds for the unrounded coefficient
  6^{5/6}/c that its certificate names. It does not hold for the
  schedule's bit-rounded peaks 2^{u_m}, which (iii) and (iv) call the
  one-ahead level (Lambda = r lambda^{5/6}, r up to 1.9948). Those
  peaks reach a coefficient of 1.7948 at stretch start, above the
  floor 2000/1649. Suggested wording: "the unrounded one-mark-ahead
  level".
- **F3 (evidence coverage).** In `evidence/main.py`, the check "(iii)
  two-marks-ahead does NOT fire at any M <= 60" evaluates only
  M = 1..59. The statement is still true: leg 4 certifies M = 60, and
  (c)3 covers every M. Suggested fix: extend the loop by one mark, or
  label the check M <= 59.
- **F4 (evidence direction).** The author's not-fired checks (two-ahead
  for both staircases) compare the endpoint-dropped consumption
  against the 1649/1000 upper budget, which does not certify "does
  not fire". With large margins, the reviewer's legs certify the same
  verdicts with the full consumption and the true e^{1/2}.
- **F5 (exposition and decoration).** In (iv), "over-consumes by
  lambda^{5/6} g(lambda)/Lambda" is the leading-order limit, which
  omits c/(3 e^{1/2}) = 1.00017 and the finite-M tail. No verdict uses
  it as an exact value. The evidence's geometric-identity leg cannot
  fail.
- **F6 (docstring).** The `main.py` docstring calls 2^180 * 5 - 1 a
  "2^181-scale anchor"; its bit length is 183.

## Verdict

**refutation-failed.** Every sentence of the frozen statement of L259
survived the attacks above. The one consumed premise, L63, stands at
tier 1 with no stale mark at filing. The six findings are
non-refuting. F1 and F2 are wording precision in the statement
field, and correcting them would be a statement change under the
grading rules. F3 to F6 concern the evidence program and its
exposition.
