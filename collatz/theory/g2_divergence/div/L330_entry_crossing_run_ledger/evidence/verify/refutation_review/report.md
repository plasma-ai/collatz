---
name: theory/g2_divergence/div/L330_entry_crossing_run_ledger/evidence/verify/refutation_review/report
title: Refutation-charge whole-claim review of L330 (frozen on 2026-09-18)
desc: |
  Refutation-charge whole-claim review of L330 as of 2026-09-18 by a
  fresh-context session (Claude Fable 5.1): twelve attacks with runnable
  exact-arithmetic checks (the bracket regrouped by block counts, the
  up-entry lemma by landing-set construction, the crossing calculus by run
  detection on every odd seed below 20000, the mod-3 congruence for all
  v <= 64, the (e) display range, seven planted controls); verdict
  refutation-failed, six findings, none a disproof.
tags: []
sources: []
created: 2026-09-18T13:45:00Z
updated: 2026-09-18T13:45:00Z
---

# Refutation-charge whole-claim review of L330 (frozen on 2026-09-18)

***

## Subject

- Reviewer: fresh-context session, Claude Fable 5.1.
- Charge: refutation of the whole statement field of L330 and its proof.
- Frozen subject: the paths named below as of 2026-09-18 (a read-only
  worktree of the repository as it stood on that date was checked out).
- Extraction folder: a frozen extraction folder in scratch, not filed.
- Repository-relative paths the extraction was taken from, as the files name
  them:
  - `collatz/theory/g2_divergence/div/L330_entry_crossing_run_ledger/_index.md`
    (statement field only, as `statement.md`; the card's standing, status,
    history and roadmap text was not supplied and not read)
  - `collatz/theory/g2_divergence/div/L330_entry_crossing_run_ledger/_proof.md`
    (as `_proof.md`; byte-identical to the file as it stood on 2026-09-18)
  - `collatz/theory/g2_divergence/div/L330_entry_crossing_run_ledger/evidence/_index.md`
    (as `evidence/_index.md`, with the `evidence/verify/` paragraph removed by
    the preparer)
  - `collatz/theory/g2_divergence/div/L330_entry_crossing_run_ledger/evidence/main.py`
    (as `evidence/main.py`; byte-identical to the frozen revision)
  - statement fields of L325, L329 (declared premises) and L327 (proof-cited,
    undeclared) as `premises/L325_statement.md`, `premises/L329_statement.md`,
    `premises/L327_statement.md`
  - `collatz/standing.md` rows for L325, L329, L330, L327 as
    `standing_rows.md`
- Exact claim scope and convention: the whole statement field, clauses (a)
  through (e), in L329's setting (T; odd points in Syracuse form with step
  x -> (3x+1)/2^v; B_j = [2^j, 2^{j+1}); j-runs, dwell, j(run)), with the
  bracketed map convention `[map: T; odd points in Syracuse form; runs, dwell,
  and hover runs per L329's setting]`.
- Read set: the extraction folder (every file listed above and
  `PREPARER_NOTE.md`); `wiki/verification.md` (whole page) and the `Tiers`
  section of `wiki/anatomy.md` in the worktree; in `tools/` the definitions the
  evidence imports: `tools/core/maps.py` (`syr_step`, `t_step`),
  `tools/core/harness.py` (`Checker`, `evidence_parser`),
  `tools/core/dyadic.py` (`v2`), and the export lines of `tools/__init__.py`.
- Not read: the L330 card body, any other card, any research page, any
  `evidence/verify/` folder, any review or grade, `collatz/lemmas.md`, and
  nothing else in the tree. No tree-wide search was run; the two `grep` calls
  were confined to `tools/`.
- Independent reasoning and code: this report, and `reviewer_checks.py` in
  this record folder (exact integer and Fraction arithmetic; run with
  `python3 reviewer_checks.py`, standard library only, exit 0 = all reviewer
  checks pass) plus seven planted-control mutations of the author's harness,
  filed under `planted/` beside it as unified diffs against the frozen
  `evidence/main.py` with their recorded outputs (each run with
  `PYTHONPATH=<worktree> python3 pN_*.py --quick`; each must exit 1).
- Author evidence rerun: from the extraction's `evidence/` folder,
  `PYTHONPATH=<the read-only worktree root> python3 main.py --quick` and the
  same without `--quick`. Both exit 0, `ALL CHECKS PASS (9 checks)`.
  Measured wall time 0.12 s in each mode (Python 3.13.12); the
  docstring's "~0.3 s (full)" is an over-estimate, harmless.

## Independence

- Fresh context: this session did not author, collaborate on, or previously
  build on L330 or its premises. It received only the commissioning assignment.
- Allowed material actually read is exactly the read set above. No messages
  were received during the review, and no work was delegated.
- The frozen subject stayed unchanged: the worktree held the repository
  as it stood on 2026-09-18, and `_proof.md` and `evidence/main.py` in
  the extraction are byte-identical to the files of that date.
- Exposure to disclose: after every attack in this report had been designed,
  coded and run, I compared the extraction's `evidence/_index.md` with the
  frozen file as it stood on 2026-09-18 by `diff` against the extraction copy.
  The diff printed the nine removed lines of the `verify/` paragraph. Their
  content, as received: a description of an earlier fresh-context round's
  second-route check (an orbit-level recount by run detection on 60 random seeds
  up to 2^44 covering bracket, crossing identity, excursion identity,
  never-skip, the U_j cap, up-entry v/band properties and drop parity, plus an
  exhaustive band-boundary probe to j <= 22) ending "Exit 0 = all attacks
  survived". No verdict, grade, finding or mathematical argument beyond that
  description was received. Nothing in this report derives from it: the reviewer
  checks (which include a run-detection route, thresholds to the orbit maximum
  on all odd seeds below 20000, and a band sweep to j = 22) were written and had
  passed before the diff was run, and no finding below was changed afterward.
  The grader rules on materiality; the content test I would apply is that no
  sentence in this report could only have come from that paragraph.

## (a) Restatement

Setting: T(x) = (3x+1)/2 for odd x and x/2 for even x on positive integers;
the odd points of a T-orbit are its successive odd values x_0, x_1, ..., with
x_{i+1} = (3x_i + 1)/2^{v_i}, v_i = v_2(3x_i + 1). B_j = [2^j, 2^{j+1}). A
j-run is a maximal set of consecutive odd points lying in B_j; its dwell is
the number of odd points in it; j(run) is its block index.

(a) For every positive T-orbit, without assuming distinct values or a value
floor: (1/2) sum over runs of dwell 2^{-j(run)} < sum over odd points of 1/x
<= sum over runs of dwell 2^{-j(run)}. Consequently sum 1/x over the orbit is
finite exactly when the run mass sum dwell 2^{-j(run)} is finite.

(b) If the first point x_1 of a j-run has a previous odd point x_0 < 2^j, then
v(x_0) = 1, (2^{j+1} - 1)/3 <= x_0 < 2^j, and 2^j <= x_1 < (3 2^j + 1)/2. A
step with v >= 2 from an odd x_0 < 2^j lands below 2^j because 3x_0 + 1 <
2^{j+2}. Corollary: on a positive orbit whose values are pairwise distinct,
the total number U_j of such entries-from-below into B_j satisfies U_j <=
2^{j-1}/3 + 4; this is about 1/6 (of 2^j) against a block capacity of about
1/3 (of 2^j), so up-entries fill at most about half a block.

(c) On a divergent orbit (pairwise distinct values, hence finitely many odd
points below any threshold), for each j the numbers of upward and downward
crossings of 2^j by consecutive odd points are finite; #upward = #downward + 1
if x_0 < 2^j and #upward = #downward otherwise. An upward crossing of 2^j from
odd x < 2^j lands in B_j (the next odd point is at most (3x+1)/2 < (3 2^j+1)/2
< 2^{j+1}), so every upward crossing is an entry-from-below and U_j equals the
number of upward crossings, which equals the number of maximal excursions of
the odd points below 2^j. Downward steps can skip blocks.

(d) If x_1 in B_j is the first point of a j-run whose previous odd point x_0
is above (drop v >= 2), then x_0 = (2^v x_1 - 1)/3 is an odd integer, which
forces (-1)^v x_1 == 1 (mod 3): x_1 == 1 (mod 3) only with even v, x_1 == 2
(mod 3) only with odd v, and x_1 == 0 (mod 3) never occurs as a landing; a
multiple of 3 appears at most once on an orbit, as its initial odd point
(L325(b)). Of the four (landing residue in {1,2}, drop parity) pairs, two are
impossible.

(e) Suppose a divergent orbit's hover runs (L329(e): j-runs with dwell >=
L*(j)) satisfy dwell <= 2^{beta j} in B_j for all j >= j_1, for some fixed
beta < 18/25. Then the total hover mass sum over hover runs of dwell 2^{-j}
is finite, bounded by sum_j 6 2^{(7/25)(j+1)} 2^{beta j} 2^{-j}; the exponent
7/25 + beta - 1 is negative; for beta = 7/10 it is -1/50 (7/25 + 7/10 =
49/50 < 1). No such cap is proved in L330; L329(f) shows it cannot come from
word combinatorics alone.

## Attacks run

1. **(a) termwise and prefix bracket, regrouping.** Re-derived 2^{-(j+1)} <
   1/x <= 2^{-j} for odd x in B_j (exact Fractions for all odd x < 2^16);
   checked on nine finite orbits that the run mass equals the block mass sum
   V_j 2^{-j} and that the strict-left bracket holds on every prefix of the
   odd-point sequence. Outcome: holds. Then attacked the strictness on
   orbits whose sums diverge. Outcome: Finding 1 (convention-level defect).
2. **(a) distinctness.** Checked whether the run decomposition or the bracket
   uses distinct values. Outcome: neither does; runs are sets of positions,
   dwell counts positions. Distinctness only guarantees that every run is
   finite; without it a run may be infinite (see Finding 1).
3. **(b) exact band algebra, j = 0..22, by landing-set construction.**
   Enumerated every odd x_0 < 2^j, applied the Syracuse step, and checked:
   crossing to >= 2^j forces v = 1, x_0 >= (2^{j+1}-1)/3, landing in
   [2^j, (3 2^j+1)/2) and in B_j; every v >= 2 step stays below 2^j. Checked
   j = 1 (source band [1, 2) = {1}, v(1) = 2, no entry: vacuous) and j = 2
   (source band {3}, landing {5}). Outcome: holds for all j = 0..22; the
   lemma's general proof (three one-line inequalities) re-derived by hand.
4. **(b) corollary integer bracketing.** Computed the bottom band's true
   integer count (2^{j-1} + 1 for j >= 1), the true odd-coprime-3 count
   (2^{j-2} - floor-or-ceil(2^{j-2}/3) for j >= 2, so at most 2^{j-1}/3 +
   2/3), and the exact landing set (odd x_1 == 2 mod 3 in the bottom band,
   about 2^j/12). Checked |landing set| + 1 and band-count + 1 against
   2^{j-1}/3 + 4 for j = 0..22 (worst slack 8/3 at j = 2) and the proof's
   intermediate (2^j+1)/6 + 2. Outcome: the claimed bound holds with room;
   Finding 2 (proof text misstates the band's integer count).
5. **(b) comparison sentence and L327(b).** Re-derived the block capacity
   independently: B_j has 2^{j-1} odd integers, every third is a multiple of
   3, so the coprime-3 odd count is within 2/3 of 2^j/3 (checked exactly for
   j = 1..25, and <= 2^j/3 + 2 as L327(b) states). Outcome: the capacity
   fact is elementary and confirmed; Findings 3 and 4.
6. **(c) crossing calculus from the run decomposition.** For every odd seed
   3..19999 and every threshold j from 0 to the orbit maximum's block plus
   one (165360 (orbit, j) pairs): counted entries-from-below by run detection
   (first point of a maximal B_j segment whose predecessor is < 2^j) and
   compared with the threshold-crossing count; checked never-skip; checked
   the finite-orbit alternation identity #up - #down = [start below] - [end
   below] and #up = #excursions - [end below]. Outcome: all hold. The
   divergent-orbit form (end below = 0) is the indicator-sum argument
   re-derived in (c) below. Checked "equal otherwise" with x_0 inside B_j
   (start indicator 1, end indicator 1). Outcome: correct. Finding 5 (a
   "<" that should be "<=" in the statement's chain).
7. **(d) congruence with exact v_2 bookkeeping.** Checked 3 | 2^v x_1 - 1 iff
   (-1)^v x_1 == 1 (mod 3) for v = 1..64 and all residues; on every step of
   every odd seed below 5000 checked 3x_0 + 1 = 2^v x_1 exactly, x_1 not
   divisible by 3, and the parity rule. Re-derived: x_0 = (2^v x_1 - 1)/3 is
   odd since 2^v x_1 - 1 is odd and dividing an odd integer by 3 keeps it odd;
   v_2(3x_0 + 1) = v_2(2^v x_1) = v since x_1 is odd. Outcome: holds.
8. **(e) exponent arithmetic in the claim's own units.** Exact Fractions:
   7/25 + 18/25 = 1 (boundary), 7/25 + 7/10 - 1 = -1/50, 2 79^50 > 80^50,
   (79/80)^50 > 1/2 (the ratio 2^{-1/50} <= 79/80 so 1 - ratio >= 1/80), and
   the planted control 2 78^50 > 80^50 is false, so the certificate is not
   vacuous. Checked the hypothesis is non-vacuous: L*(j) grows like 2j/3
   while 2^{beta j} is exponential, so the cap has room. Outcome: arithmetic
   holds. Then attacked the display's index range against the hypothesis's
   range. Outcome: Finding 6.
9. **(e) premise use.** Compared the proof's use of L329(e) (hover definition
   and H_j < 6 2^{(7/25)(j+1)}) and L325(b) (at most one odd point divisible
   by 3) with the premise statement fields. Outcome: the proof uses exactly
   what the statements state, not more. L329(f) is cited only in the fence
   sentence; the reading "no absolute dwell cap at word level" supports "it
   cannot come from word combinatorics alone".
10. **Consumption ledger.** Searched `_proof.md` and `statement.md` for
    L343. Outcome: L343 appears only in the consumption ledger's own sentence
    saying it is consumed nowhere; the statement does not mention it. The
    ledger's claim is correct.
11. **Evidence harness.** Read every leg of `main.py` against the docstring
    and the index page; reran both modes (exit 0, 9 checks; ranges in the
    docstring match the code: j = 2..8/2..12, 2..16, 2..8 with v = 2..10).
    Named a failing input for each leg and confirmed sensitivity by seven
    planted mutations, each of which fails exactly its leg and exits 1:
    source band floor +4; bottom band narrowed to 2y < 3 2^j - 3; supply
    constant 4 -> 1; never-skip tightened to a false bound 2^j + 2^{j-2};
    certificate 79 -> 78; parity rule residue 1 -> 2; right bracket 1 ->
    3/4. Outcome: no leg is decoration. Coverage note: leg 4 sweeps
    thresholds only up to the seed's block (`top = points[0].bit_length() +
    1`), not the orbit maximum's; my check covers the latter.
12. **Checklist sweep** against every canonical failure mode and named
    pattern; see (b) below.

## (b) Checklist verdicts

Canonical failure modes:

- "almost all" upgraded to "all": not present. Every clause is quantified
  exactly (every positive orbit; every j; every entry-from-below).
- Induction presupposing termination: not present; no induction is used.
- Probabilistic or averaging heuristics presented as proofs: not present.
  The words "density about 1/6" and "capacity about 1/3" in (b) describe
  exact counting bounds, not heuristics; see Finding 3 on their wording.
- Circular use of a statement equivalent to the claim: not present. (a)'s
  "iff" is a regrouping of a termwise bracket; the proof does not use
  L325(c)'s bracket, only its name for the floor.
- Exceptional sets dropped from density arguments: (b) keeps the single
  possible multiple of 3 as +1; (c) keeps the initial position; (e) keeps
  the j < j_1 blocks and the B_0, B_1 prefix in the proof. In the statement's
  display for (e) the j < j_1 blocks are not visibly kept: Finding 6.
- Finite verification cited as more than base-case coverage: not present.
  The evidence's finite sweeps are described as checks of the arithmetic on
  finite ranges; the proofs are general. The index page and docstring make no
  over-claim.
- Convergence of a relaxed or averaged system standing in for the actual
  objects: not present; all objects are the integer orbits.

Named patterns:

- Model-class transport instead of entailment: inapplicable (no axiom-system
  or certificate-class classification).
- Uniformity over an infinite family from finitely many instances: not
  present. Every constant is explicit and its dependence on j is shown (the
  +4 in (b) is uniform in j by the general count; the 6 and 7/25 in (e) come
  from L329(e)'s statement).
- Extremal claims in the claim's own units: (e)'s exponent gap was checked as
  exact rationals; the ratio 2^{-1/50} <= 79/80 was checked by the integer
  inequality and by exact (79/80)^50 > 1/2; the boundary beta = 18/25 gives
  exponent exactly 0. Pass.
- Consequence sentences are claim surfaces: each "hence"/"so" was attacked
  separately: (a)'s "iff" (holds regardless of Finding 1), (b)'s corollary
  and its comparison sentence (holds; Findings 3, 4 on wording and citation),
  (c)'s "U_j = #excursions" (holds exactly), (d)'s "half of all pairs"
  (holds for landing residues {1, 2}), (e)'s "< infinity" (holds; Finding 6
  on the intermediate display).
- Carry hypotheses actually used: (b)'s corollary and (c) state the
  distinct-values hypothesis; (e) states its dwell-cap hypothesis and its
  range j >= j_1 and the statement labels the clause CONDITIONAL and carries
  the fence sentence. Pass, with Finding 6 noting the display does not carry
  the j >= j_1 range.
- A composition inherits its unproved premises: (e) is explicitly
  conditional; the antecedent is not presented as proved ("No such cap is
  proved WITHIN THIS CLAIM"). Pass.
- Reproducibility notes are claims: rerun line from the index page run
  verbatim in both modes, exit 0, 9 checks; docstring ranges match the code;
  runtime "~0.1 s / ~0.3 s" measured 0.12 s / 0.12 s. Pass.
- Verifier quotations are claims: outside the reviewer's subject (the card's
  standing text was not supplied); the grader checks it.
- Verdict words spelled in full: this report writes refutation-failed and
  refuted-as-stated in full.
- Certified-bracket functions fail loudly: inapplicable (no iterative
  numeric enclosure; every check is exact integer/Fraction).
- A harness leg with no failing input is decoration: each of the nine legs
  was given a failing input by mutation (seven mutations covering all seven
  leg families), each fails and exits 1. Pass.
- A gate that reads caches instead of re-running: `main.py` recomputes
  everything on each run; nothing is read from disk. Pass.
- Collatz-specific: 2-adic conjugacy misuse: inapplicable; the congruences in
  (d) are exact integer statements about 3x_0 + 1 = 2^v x_1, not
  shift-space transport.

Neighboring disciplines: no statistical inference is made (correlated
samples inapplicable); each computational check's coverage is stated with its
range above.

## (c) Weakest steps, re-derived

1. **(b) corollary's count.** Entries-from-below into B_j are the first
   points of distinct j-runs; with pairwise distinct values they are distinct
   odd integers; each lies in the bottom band [2^j, 3 2^{j-1}] (its integers
   are 2^j, ..., 3 2^{j-1}: exactly 2^{j-1} + 1 of them for j >= 1). For j >=
   2 the band's odd integers are 2^j + 1, ..., 3 2^{j-1} - 1: exactly 2^{j-2}
   consecutive odds, of which floor or ceil of 2^{j-2}/3 are multiples of 3,
   so at most 2^{j-2} - (2^{j-2} - 2)/3 = 2^{j-1}/3 + 2/3 are coprime to 3.
   By L325(b) at most one odd point of the orbit is a multiple of 3. So U_j
   <= 2^{j-1}/3 + 2/3 + 1 < 2^{j-1}/3 + 4. (Sharper and not claimed: every
   entry-from-below has v = 1, hence x_1 == 2 (mod 3), so U_j is at most the
   number of odd x_1 == 2 (mod 3) in the band, about 2^j/12; and no landing
   is ever a multiple of 3, so the +1 is never needed for j >= 1.) The claim's
   bound stands with slack at least 7/3.
2. **(c) alternation and the excursion identity.** Let s_i = [x_i >= 2^j].
   An upward crossing is a step with s_i = 0, s_{i+1} = 1; downward the
   reverse. Since only finitely many odd points are below 2^j, s_i = 1 for
   all large i, so the telescoping sum of (s_{i+1} - s_i) equals 1 - s_0:
   #up - #down = [x_0 < 2^j]. A maximal segment of points with s = 0 is
   finite (finitely many such points) and is followed by a point with s = 1,
   so it ends in exactly one upward crossing, and every upward crossing ends
   exactly one such segment: #up = #excursions exactly, for either initial
   position. Never-skip: for odd x <= 2^j - 1 the next odd point is (3x+1)/2^v
   <= (3x+1)/2 <= (3 2^j - 2)/2 < 2^{j+1}, so an upward crossing lands in B_j,
   starts a j-run (its predecessor is not in B_j), and is an entry-from-below;
   conversely an entry-from-below is an upward crossing. So U_j = #up.
3. **(e) the geometric tail.** For j >= j_1, block j's hover mass is at most
   H_j 2^{beta j} 2^{-j} < 6 2^{7/25} 2^{(7/25 + beta - 1) j}; with beta <
   18/25 the exponent is negative and the tail sums to a finite number
   (for beta = 7/10 the ratio is 2^{-1/50} <= 79/80, so the tail is at most 80
   times its first term). Blocks j < j_1 are finitely many, each with finitely
   many odd points on a distinct-values orbit, so their hover mass is finite.
   Hence the total is finite. The finite prefix is bounded by nothing in the
   displayed terms; see Finding 6.

## (d) Strongest attack

The strongest attack was on (e)'s displayed inequality read literally as a
sum over all j: under the stated hypothesis the hover dwells in blocks j <
j_1 are not capped (L329(e) itself says an individual hover run's dwell is
not bounded there), so block j's hover mass for j < j_1 is bounded only by
its total odd-point mass, about 1/3 at most (block capacity), while the
displayed term 6 2^{(7/25)(j+1)} 2^{(beta - 1) j} decays in j and for beta =
7/10 falls below 1/3 near j = 194. So for j_1 above roughly 200 and a
hypothetical orbit with near-capacity hover mass in a block between 194 and
j_1, the all-j display would be violated while the hypothesis held. The
attack does not refute the statement: it needs a divergent orbit, none is
known, and the premises do not supply one; and the clause's conclusion
("< infinity") is correctly proved by the proof's own display, which sums
over j >= j_1 and adds the finite prefix. The attack does establish that the
statement's display, as written, is not what the proof proves; that is
Finding 6, a statement-precision defect in an intermediate display, not a
disproof and not a gap in the finiteness conclusion.

The second strongest attack was on (a)'s strict left inequality on orbits
whose reciprocal sum diverges (every orbit that reaches 1, whose odd points
are eventually the constant 1). Both sides are +infinity and "(1/2) inf <
inf" is false in the extended reals. The attack fails to touch the clause's
content: the termwise inequality is strict, the prefix bracket is strict,
the strictness holds whenever the sums are finite, and the "iff" is
unaffected. It survives only as Finding 1, a convention-level statement
defect.

## Findings

1. **(a) strict left inequality when the sums diverge.** Severity: low
   (statement convention). Load-bearing: no. The statement asserts the
   two-sided bracket with a strict left inequality "universal on positive
   orbits". On any positive orbit with sum 1/x = +infinity (every orbit
   reaching 1, whose odd points are eventually 1, 1, 1, ...; and any
   divergent orbit violating the floor) the run mass is also +infinity and the
   strict inequality reads "inf < inf", which is false as an extended-real
   statement. The proof's justification ("strict because x < 2^{j+1}
   strictly") is termwise and transfers to the totals only when they are
   finite. The correct reading: the bracket holds for every partial sum, hence
   for the totals with the left inequality strict when they are finite; the
   "iff" holds in every case. Also noted: the run decomposition is well
   defined on all positive orbits (runs are sets of positions), but on an
   eventually periodic orbit a run may be infinite, outside L329's
   distinct-values setting where runs are defined; the extension is harmless.
   Suggested fix: say "for every partial sum" or "with the left inequality
   strict when the sums are finite".
2. **(b) proof text misstates the bottom band's integer count.** Severity:
   low (proof text). Load-bearing: no. Line 60 says the bottom band is "an
   interval of (2^j + 1)/2 integers"; that is not an integer. The integers of
   [2^j, (3 2^j + 1)/2) are 2^j, ..., 3 2^{j-1}, exactly 2^{j-1} + 1 of them
   (j >= 1). The intermediate bound "(2^j+1)/6 + 2" on the band's odd
   coprime-3 members is nevertheless true (the exact count is at most
   2^{j-1}/3 + 2/3 for j >= 2; checked exactly for j = 0..22), and the
   claimed U_j <= 2^{j-1}/3 + 4 holds with slack at least 7/3. The evidence
   checks the final bound, not the misstated intermediate.
3. **(b) comparison sentence's units.** Severity: low (wording).
   Load-bearing: no. "density about 1/6 of block odds against block capacity
   about 1/3": 2^{j-1}/3 is 1/6 of the block's 2^j integers but 1/3 of its
   2^{j-1} odd integers; the capacity 2^j/3 is 1/3 of the block's integers
   and 2/3 of its odds. Both fractions are relative to 2^j, so "of block
   odds" is loose; the ratio 1/2 and the conclusion "at most half of a full
   block" are correct in either normalization (and the true share is about a
   quarter, since every entry-from-below is == 2 mod 3).
4. **L327(b) cited at tier 0 and not declared in depends_on.** Severity: low
   as mathematics, disclosed as an assignment defect. Load-bearing: for the
   comparison sentence's "block capacity about 1/3" only, not for the bound
   U_j <= 2^{j-1}/3 + 4, which the proof derives without L327. Classification:
   the citation (line 69, "see L327(b)") is the proof's only support for the
   capacity figure that the statement's comparison sentence uses, so as
   written it is load-bearing for that gloss; the fact itself is an elementary
   count (2^{j-1} odd integers in B_j, every third a multiple of 3, so the
   coprime-3 odd count is within 2/3 of 2^j/3; verified exactly for j =
   1..25). The reviewer's own derivation discharges the mathematical content
   of the comparison sentence. What remains is a declaration defect
   (depends_on omits a proof-cited row) that the grader resolves; the cleanest
   repair is to derive the count inline in the proof rather than declare a
   tier-0 dependency.
5. **(c) statement chain uses "<" where "<=" holds.** Severity: low
   (statement typo). Load-bearing: no. "from odd x < 2^j the next odd point is
   < (3x+1)/2 < ..." is false when v(x) = 1, where the next odd point equals
   (3x+1)/2 (x = 3, j = 2: next odd point 5 = (9+1)/2). The proof (line 84)
   writes "<=". The chain's conclusion, next odd point < 2^{j+1}, is
   unaffected because (3x+1)/2 <= (3 2^j - 2)/2 < (3 2^j + 1)/2 strictly.
6. **(e) statement display sums over all j while the cap holds only for j >=
   j_1.** Severity: medium (statement precision). Load-bearing: no for the
   clause's conclusion "< infinity", which the proof establishes; yes for the
   displayed intermediate inequality read literally. The statement writes
   "sum_{hover runs} dwell 2^{-j} <= sum_j 6 2^{(7/25)(j+1)} 2^{beta j}
   2^{-j} < infinity" with an unrestricted sum_j, while the hypothesis caps
   dwell only for j >= j_1. The proof's display (line 118) correctly sums over
   j >= j_1 and says the blocks j < j_1 and the B_0, B_1 prefix "contribute
   finitely", but nothing bounds that finite contribution by the displayed
   terms, and L329(e) states that an individual hover run's dwell is not
   bounded. So the statement's displayed inequality is not established by
   the proof for a general (beta, j_1); see (d) for the size of the gap. No
   counterexample can be exhibited (the clause concerns divergent orbits).
   Suggested fix: write the display as sum_{j >= j_1} plus a finite prefix
   term, matching the proof.

No finding is a counterexample or disproof of any clause, and no finding
removes support from a clause's conclusion. Findings 1, 5 and 6 are defects
in the statement field's wording that an in-place correction (changing no
mathematics) would remove; Finding 6 is the one most worth correcting before
the statement is reused as an exact display.

## (e) Dependencies

Standing read from `standing_rows.md` as of 2026-09-18 (the frozen ledger;
the live ledger was outside the read set, so the grader confirms these at
filing):

- L325, proved, tier 1, Lean `Collatz.L325.claim`. Used: clause (b) (the
  mod-3 lemma: at most one odd point of any positive orbit is divisible by 3)
  as a load-bearing premise in (b)'s corollary (+1 term) and in (d)'s
  at-most-once sentence; the proof uses exactly the statement's sentence.
  Clause (c)/(e) only as the name and definition of the reciprocal-sum floor
  behind "DIV-CLOSE" in (a): definitional; the proof re-derives the bracket
  itself. L325(a) (divergent implies pairwise distinct) is used implicitly in
  (c)'s parenthetical; it is also elementary. Tier 1: passes (e).
- L329, proved, tier 1. Used: the block, run, dwell, hover-run and L*(j)
  definitions as setting (definitional, well defined without any unproved
  assertion); clause (e)'s hover count cap H_j < 6 2^{(7/25)(j+1)} as a
  load-bearing premise in (e); the proof uses the cap exactly as stated,
  for j >= j_1 >= 2 within L329's j >= 2 setting. Clause (f) is cited only in
  the fence sentence, informationally. Tier 1: passes (e).
- L327, proved, tier 0, not declared in depends_on; cited at `_proof.md` line
  69 for the block's coprime-3 odd capacity behind the comparison sentence in
  (b). Classification in Finding 4: load-bearing for that comparison gloss
  only; the reviewer's independent derivation confirms the count, so the
  sentence's mathematics does not rest on L327's unverified standing. A
  tier-0 load-bearing citation fails (e) by the letter of the contract; here
  the grader must decide whether the elementary, reviewer-verified nature of
  the count and the gloss-only role of the citation make the defect one of
  declaration rather than of proof. My reading: declaration defect; the
  proof should carry the one-line count itself.
- L343: named in the consumption ledger as consumed nowhere. Verified: it is
  not mentioned in the statement and appears in the proof only in that
  ledger sentence. Not a dependency.

No cited premise carries a `standing: stale` mark in the supplied rows.

## Verdict

**refutation-failed.** No counterexample, disproof, unproved load-bearing
step or checklist failure survives against any clause's conclusion. The six
findings are wording and precision defects in the statement (1, 3, 5, 6),
the proof text (2), and the dependency declaration (4); Finding 6 is the one
literal display in the statement that the proof does not establish as
written, and it should be corrected in place to the proof's j >= j_1 form.
The grader resolves the L327 declaration defect (Finding 4) and the
disclosed exposure (Independence section).

## Limitations

- The live `collatz/lemmas.md` and `collatz/standing.md` were outside the
  read set; dependency standing was read from the frozen `standing_rows.md`
  as of 2026-09-18 only. The grader confirms L325 and L329 still stand at
  tier 1 without a stale mark at filing.
- The claim card's own Standing, Status, History and Roadmap text, and the
  L327 card, were not supplied; whether the card presents (e) as conditional
  in its standing prose, and whether L327's proof is sound, are outside this
  review. The comparison sentence's capacity figure was verified by the
  reviewer's own count, not by trusting L327.
- Clauses (c) and (e) concern divergent orbits; no divergent orbit is known,
  so their quantified statements cannot be tested on an instance. They were
  verified by re-derivation; finite-orbit computations test only the
  arithmetic and identities in their two-sided finite forms.
- The evidence's `--quick` and full modes differ only in the up-entry sweep
  range (j <= 8 vs j <= 12); the index page's sentence that both modes cover
  every check is accurate. The evidence's leg 4 sweeps thresholds only to the
  seed's block; this review's checks cover thresholds to the orbit maximum.
- The isolation exposure disclosed under Independence awaits the grader's
  materiality ruling.

## Independence facts

- Fresh context: no authorship, collaboration, or prior building on L330, its
  premises, or their reviews.
- Read only the extraction folder, the two law pages (`wiki/verification.md`
  whole; `wiki/anatomy.md` Tiers section), and the `tools/` definitions the
  evidence imports; no card, research page, `evidence/verify/` folder, review
  or grade was opened; no tree-wide search was run.
- No messages were received; nothing was delegated.
- One exposure, disclosed above with its exact content and timing (after all
  attacks had run): the removed `verify/` paragraph of `evidence/_index.md`
  printed by a byte-comparison diff against the frozen revision.
- Frozen subject unchanged: the worktree held the repository as it
  stood on 2026-09-18; `_proof.md` and `evidence/main.py` in the
  extraction are byte-identical to the files of that date.
- Reviewer: fresh-context session, Claude Fable 5.1.
