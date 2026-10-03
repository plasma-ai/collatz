---
name: theory/g2_divergence/div/L330_entry_crossing_run_ledger/evidence/verify/refutation_review_2/report
title: Refutation-charge whole-claim review of L330 (entry/crossing ledger and the run reformulation)
desc: |
  Refutation-charge whole-claim review of L330 as of 2026-09-18T14:25:53Z
  (the statement as repaired) by a fresh-context session (Claude Fable 5.1):
  fourteen attacks with runnable exact-arithmetic legs (closed-form
  up-entry inequalities to j = 400, the band count against the exact
  maximum, the crossing calculus on synthetic divergent-shape sequences,
  the mod-3 residue table, the tail certificates, six planted controls and
  two probes); verdict refutation-failed, seven findings, none load-bearing.
tags: []
sources: []
created: 2026-09-18T21:00:00Z
updated: 2026-09-18T21:00:00Z
---

# Refutation-charge whole-claim review of L330 (entry/crossing ledger and the run reformulation)

***

## Subject

- **Reviewer:** fresh-context session, Claude Fable 5.1. Independence facts:
  fresh context; not the author; no prior contact with the claim; read only
  the frozen extraction, the shared package `tools/` (the three imported
  names and the `v2` helper they use) and the two law pages; no messages
  received or sent; no delegation. One exposure to excluded text is
  disclosed under Independence below.
- **Frozen subject:** the paths named below as of 2026-09-18T14:25:53Z
  (read in a read-only worktree of the repository as it stood on that
  date).
- **Extraction folder:** a frozen extraction folder in scratch, not filed
  (the subject is the named paths as they stood on 2026-09-18T14:25:53Z;
  no copy of that date is retained).
- **Repository-relative paths the extraction was taken from** (as the files
  name themselves; wiki names are relative to the `collatz/` root):
  - `statement.md` = the `statement:` field of
    `collatz/theory/g2_divergence/div/L330_entry_crossing_run_ledger/_index.md`
    (frozen on 2026-09-18T14:25:53Z; the card has no separate Conventions or
    Scope paragraph, the setting sentence and the trailing `[map: ...]` bracket
    carry the conventions);
  - `_proof.md` =
    `collatz/theory/g2_divergence/div/L330_entry_crossing_run_ledger/_proof.md`
    (byte-identical to the file as it stood on 2026-09-18T14:25:53Z);
  - `evidence/_index.md`, `evidence/main.py` =
    `collatz/theory/g2_divergence/div/L330_entry_crossing_run_ledger/evidence/{_index.md,main.py}`
    (`main.py` byte-identical to the committed file; `_index.md` in the
    extraction omits one paragraph of the committed file, see Independence);
  - `premises/L325_statement.md`, `premises/L329_statement.md` = statement
    fields of `collatz/theory/g2_divergence/div/L325_divclose_equivalence_package/_index.md`
    and `collatz/theory/g2_divergence/div/L329_inblock_dwell_rigidity/_index.md`;
  - `premises/L343_statement.md` = statement field of
    `collatz/theory/g2_divergence/div/L343_dwell_cap_theorem/_index.md`,
    supplied only to check non-consumption (undeclared proof-cited row);
  - `standing_rows.md` = rows of `collatz/standing.md` as of
    2026-09-18T14:25:53Z for L325 and L329.
- **Read set:** the eight extraction files above; `wiki/verification.md`
  (whole page) and `wiki/anatomy.md` section "Tiers" in the worktree;
  `tools/__init__.py`, `tools/core/__init__.py`, `tools/core/harness.py`
  (`Checker`, `evidence_parser`), `tools/core/maps.py` lines 1-40 and
  100-160 (`syr_step`, `t_step`), `tools/core/dyadic.py` lines 10-40
  (`v2`).
- **Not read:** the L330 card (`_index.md`), any other card, any research
  page, `evidence/verify/`, any review or grade, the live ledger
  `collatz/lemmas.md`, `collatz/standing.md` beyond the supplied rows. No
  tree search was run; the only repository commands were `git rev-parse`,
  `git cat-file -e` on the four subject paths, and `git show` of the three
  extraction files for byte comparison.
- **Exact claim scope and convention:** T(x) = (3x+1)/2 for odd x, x/2 for
  even; odd points in Syracuse form x -> (3x+1)/2^v, v = v_2(3x+1);
  B_j = [2^j, 2^{j+1}); j-runs, dwell, j(run) and hover runs per L329's
  setting. Clauses (a)-(e) as restated in part (a) below. Trailing bracket
  `[map: T; odd points in Syracuse form; runs, dwell, and hover runs per
  L329's setting]`.
- **Reviewer code and rerun:** independent legs and planted controls in
  this folder (`evidence/verify/refutation_review_2/`):
  `python3 legs.py` (18 legs, exact integer/Fraction arithmetic, no `tools`
  import, ~0.2 s, exit 0); `python3 planted.py` (writes `mutant_*.py`
  copies of the author harness with planted falsehoods and runs each with
  `PYTHONPATH` set to the repository root; at review time, the read-only
  worktree); `python3 probe_bracket.py` (bracket-leg discriminating power).
- **Author evidence rerun:**
  `cd <extraction>/evidence && PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=<repository root> python3 main.py --quick`
  -> exit 0, `ALL CHECKS PASS (9 checks)`, ~0.15 s; without `--quick` ->
  exit 0, 9 checks, up-entry sweep label `j = 2..12`, ~0.15 s (Python
  3.13.12, typer 0.27.0 present).

## Independence

- Fresh-context session; not the author or a collaborator; given only the
  assignment text, the extraction and the law pages.
- The frozen subject stayed unchanged: the commit resolves, the four subject
  paths exist at it, and `_proof.md` and `evidence/main.py` in the
  extraction are byte-identical to the committed files.
- **Exposure disclosure.** To confirm the extraction against the commit I
  compared the frozen `evidence/_index.md` as it stood on
  2026-09-18T14:25:53Z with the extraction's copy by `diff`.
  The diff printed the paragraph the extraction had cut: eight lines
  linking to `evidence/verify/` and recounting an earlier harness leg
  "kept without a report" and a graded refutation-charge review at an
  earlier subject revision (2026-09-18T12:20:51Z), with its verdict word,
  its grade word, a tier remark "conditional on the (e) display repair
  made at filing", and "the repaired statement stays author-recorded".
  This is excluded review-recounting text and it reached my context.
  Timing and content test: every attack, leg, planted control and the
  numbered findings below were fixed before that command ran (the legs
  and planted scripts were written and executed first; the diff was the
  last repository command). Nothing in this report derives from the
  exposed lines; no attack direction changed after them; I did not open
  `evidence/verify/` or any report. The grader rules on materiality.
- No other communication, search or delegation occurred.

## (a) Restatement (reviewer's words)

Setting: T is the shortcut map; the odd points of a positive T-orbit form
the Syracuse sequence x -> (3x+1)/2^v with v = v_2(3x+1). B_j is the dyadic
block [2^j, 2^{j+1}). A j-run is a maximal segment of consecutive odd
points lying in B_j; its dwell is its number of odd points; j(run) is its
block index. (L329 defines runs for orbits with pairwise distinct values
and j >= 2; L330 defines B_j for every j and applies (a) to every positive
orbit, so B_0, B_1 runs are included there.)

(a) For every positive T-orbit, with M = sum over runs of dwell x 2^{-j(run)}
and S = sum over odd points of 1/x: (1/2) M < S <= M; hence S converges iff
M converges (the "reciprocal-sum floor" DIV-CLOSE holds on the orbit iff its
run mass converges). No distinctness or value floor is assumed.

(b) Up-entry lemma: if a j-run's first point x_1 has predecessor x_0 < 2^j,
then v(x_0) = 1, (2^{j+1}-1)/3 <= x_0 < 2^j, and 2^j <= x_1 < (3 2^j+1)/2.
A v >= 2 step from below 2^j stays below 2^j. Corollary: on a positive
orbit with pairwise distinct values, the number U_j of entries-from-below
into B_j over the whole orbit is at most 2^{j-1}/3 + 4; gloss: about 1/6
"of block odds" against a coprime-to-3 capacity of about 1/3, "half of a
full block".

(c) On a divergent orbit (distinct values, so finitely many odd points below
each threshold), for every j the numbers of upward and downward crossings
of 2^j by consecutive odd points are finite; #up = #down + 1 if the initial
odd point is below 2^j, #up = #down otherwise. From odd x < 2^j the next odd
point is below 2^{j+1}, so every upward crossing lands in B_j and is an
entry-from-below; U_j = #upward crossings = #excursions below 2^j (with the
initial-position correction relative to #down). Descents can skip blocks.

(d) An entry-from-above x_1 in B_j (predecessor in a higher block, hence a
drop v >= 2) has predecessor x_0 = (2^v x_1 - 1)/3, so (-1)^v x_1 == 1
(mod 3): x_1 == 1 forces v even, x_1 == 2 forces v odd, x_1 == 0 (mod 3) is
never a landing (a multiple of 3 can only be the initial odd point, at most
once, by L325(b)). Two of the four (residue in {1,2}, parity) pairs are
impossible.

(e) Conditional: if on a divergent orbit every hover run (dwell >= L*(j),
L329(e)) in B_j has dwell <= 2^{beta j} for all j >= j_1, with fixed
beta < 18/25, then the hover mass over blocks j >= j_1 is at most
sum_{j >= j_1} 6 2^{(7/25)(j+1)} 2^{beta j} 2^{-j} < infinity (ratio
2^{7/25 + beta - 1} < 1; beta = 7/10 gives exponent 49/50), blocks j < j_1
contribute finitely, so the total hover mass sum_{hover runs} dwell 2^{-j}
is finite. The cap is not proved in L330; L329(f) says it cannot come from
word combinatorics alone.

## Attacks run (named, with outcome)

1. **(a) Rearrangement and bracket by an independent route.** Run mass
   recomputed as sum_j V_j 2^{-j} from a block histogram (no run
   segmentation) and compared with the run-by-run sum, plus the bracket,
   on 200 random odd seeds below 2^40 in exact Fractions. Outcome: equal
   in every case; bracket holds. Survives.
2. **(a) Infinite totals and the exceptional prefix.** Eventually periodic
   orbit of 1 (odd points 1, 1, 1, ...): partial sums S_n = M_n = n, both
   unbounded; in the extended reals the totals are both +infinity and the
   strict "(1/2) M < S" is false as written; the non-strict bracket and
   the "iff" hold. B_0 and B_1 points (x = 1, 3) satisfy the per-point
   bracket. Outcome: Finding 1 (display strictness), not load-bearing.
3. **(b) Closed-form up-entry inequalities for j = 2..400** (no per-x_0
   loop): (3(2^j-1)+1)/4 < 2^j; 3(2^j-1)+1 < 2^{j+2}; the maximal v = 1
   landing 3 2^{j-1} - 1 is below (3 2^j+1)/2; the source-band lower
   endpoint ceil((2^{j+1}-1)/3) is exactly where 3x_0+1 first reaches
   2^{j+1}. Outcome: all hold. Survives.
4. **(b) Random x_0 < 2^j with j up to 200** (20,000 draws, own Syracuse
   step): crossing implies v = 1, source band, bottom band, below
   2^{j+1}; v >= 2 stays below 2^j. Outcome: no counterexample.
5. **(b) Band count against the exact maximum.** The bottom band is the
   N = 2^{j-1} + 1 integers [2^j, 3 2^{j-1}]. Its odd coprime-to-3 members
   were counted by floor arithmetic (residues 1 and 5 mod 6) and compared
   with the exact maximum 2 ceil(N/6) for N consecutive integers and with
   the proof's (2^j+1)/6 + 2, then +1 against 2^{j-1}/3 + 4, for
   j = 2..200. Algebra: 2 ceil(N/6) <= N/3 + 5/3 = 2^{j-1}/3 + 2 <
   (2^j+1)/6 + 2, and (2^j+1)/6 + 3 = 2^{j-1}/3 + 19/6 <= 2^{j-1}/3 + 4.
   Outcome: chain holds. Survives. Side observation: an entry-from-below
   has a v = 1 predecessor, so by L325(b) it is == 2 (mod 3); the true
   supply is about 2^{j-1}/6 and the "+1 for a multiple of 3" is never
   needed (Finding 5, informational).
6. **(b) Gloss units.** 2^{j-1}/3 is 1/3 of the block's 2^{j-1} odd
   integers and 1/6 of its 2^j integers; the capacity 2^j/3 is 1/3 of the
   integers and 2/3 of the odds. Outcome: the statement's "1/6 of block
   odds" is a unit error; the "half" ratio is right in either unit.
   Finding 2, not load-bearing.
7. **(b) Empirical U_j on 67 finite orbits** (seven fixed seeds including
   the four reference seeds, 837799, 63728127, 2^30+1, and 60 random seeds
   below 2^36), every j up to the orbit's top block: U_j <= 2^{j-1}/3 + 4
   (worst ratio 0.321 of the bound), every landing in the bottom band and
   == 2 (mod 3). Outcome: no counterexample.
8. **(c) Pure combinatorics on synthetic sequences.** 2,000 random 0/1
   sequences with finitely many 0s (the divergent shape: eventually all
   above): #up = #down + [start below] and #up = #excursions. Outcome:
   identity holds; it is orbit-independent.
9. **(c) Real orbits cut after their last upward crossing** (five seeds,
   every threshold), so the prefix ends above the threshold as a divergent
   orbit eventually does: alternation identity; every upward crossing lands
   in B_j with predecessor outside B_j (a run entry) and has v = 1, so
   x_1 = (3x+1)/2 exactly. Outcome: identity holds; the statement's
   "next odd point is < (3x+1)/2" is an equality on every upward crossing.
   Finding 3, not load-bearing.
10. **(c) Never-skip strictness at x = 2^j - 1, j = 2..400:** v(2^j - 1)
    = 1 and landing 3 2^{j-1} - 1 < 2^{j+1}. Outcome: holds. Even
    iterates: crossings are counted between consecutive odd points (the
    only reading consistent with "the next odd point" and the map
    bracket); an even T-iterate above 2^j between two odd points below
    it is not a crossing under that reading. 2^j is even, so no odd point
    equals it; an even start has its initial odd point defined as the
    first odd value. Outcome: dichotomy well posed (Finding 4 on
    undefined "crossing", informational).
11. **(d) Residue table for v = 1..60 and residues 0, 1, 2:**
    3 | 2^v x - 1 iff (-1)^v x == 1 (mod 3); never for x == 0, including
    v = 1. On 500 random orbits every step satisfies
    x_{i+1} == (-1)^{v_i} (mod 3) for all v, and v = 1 ascends, v >= 2
    descends (so entry-from-above forces v >= 2). Exactly 2 of the 4
    (residue in {1,2}, parity) pairs are impossible. Outcome: survives;
    "half" counts residues {1,2} only.
12. **(e) Exponent and tail certificates:** 7/25 + 7/10 = 49/50 < 1;
    7/25 + 18/25 = 1; the exponent 7/25 + beta - 1 is negative iff
    beta < 18/25 on the 1/100 grid; (80/79)^50 < 2 by exact Fraction
    powering (a different primitive from the author's integer product
    2 79^50 > 80^50), equivalent to 2^{-1/50} < 79/80, giving the tail
    constant 80. Finite dwell on a divergent orbit: an infinite run would
    keep the orbit inside one block, contradicting unboundedness; the
    blocks j < j_1 hold finitely many odd points (distinct values), so
    their mass is finite; B_0, B_1 are empty on a divergent orbit (1 and 3
    both fall into the cycle). j_1 < 2 therefore adds empty terms.
    Outcome: survives.
13. **Premise fidelity.** L329(e) states H_j <= W(L*(j)-1) <
    6 2^{(7/25)(j+1)} for every distinct-values orbit (setting), used as a
    strict bound; L329(f) states that no absolute dwell cap holds at word
    level, as L330(e) attributes; L325(a) gives distinct values for
    non-eventually-periodic (hence divergent) orbits; L325(b) is used as
    stated; L325(c) is not consumed (the proof re-derives the bracket run
    by run; sum_runs dwell 2^{-j(run)} equals L325's sum_j V_j 2^{-j}, and
    L330(a) drops L325(c)'s distinctness hypothesis legitimately since the
    derivation never uses it). L343: no clause of L330 uses any dwell cap;
    non-consumption confirmed. Outcome: no over-use of premises.
14. **Evidence: what it checks and planted controls.** Six mutants with
    planted falsehoods (never-skip tightened to the bottom quarter; supply
    cap halved; "v >= 2 crosses"; parity rule swapped; geometric
    certificate reversed; alternation identity off by one) each exit 1
    with the expected leg failing. Two probes: the bracket leg accepts the
    false constant 3/4 on the four reference orbits (min S/M over odd seeds
    below 2^16 is 0.857 at seed 57, while a single top-of-block point has
    S/M -> 1/2), and removing the excursion-identity assertion changes
    nothing because excursions = start_below + downs makes it the
    alternation assertion restated. Outcome: Finding 6 (two decorative
    assertions), live legs otherwise; Finding 7 (reproducibility line and
    undeclared `typer` dependency).

## (b) Checklist verdicts

Canonical failure modes:

- "almost all" upgraded to "all": none present; every clause is exact.
- Induction presupposing termination: none.
- Probabilistic or averaging heuristics as proofs: none; (b)'s "density
  about 1/6" is a gloss after a counting bound, not a step.
- Circular use of an equivalent statement: none; (a) re-derives the
  bracket directly; the downstream L343 is not consumed.
- Exceptional sets dropped: none; B_0, B_1 are included in (a), empty on
  divergent orbits for (c)-(e); the possible initial multiple of 3 is
  counted (+1) in (b) and named in (d).
- Finite verification cited as more than base-case coverage: not in the
  statement or proof; the evidence's sweeps (j <= 12, v <= 10, four
  orbits) are base cases for algebraically proved lemmas.
- Convergence of a relaxed or averaged system: none.

Named patterns:

- Model-class transport: inapplicable.
- Uniformity over an infinite family from finitely many instances: the
  constants (+4 in (b); 6 2^{7/25} and the ratio in (e)) are derived
  symbolically and are j-independent; no instance-based uniformity.
- Extremal claims in the claim's own units: the (b) gloss "1/6 of block
  odds" is not in the bound's own units (Finding 2); the bound itself was
  audited against the exact band maximum 2 ceil(N/6).
- Consequence sentences as claim surfaces: "hence ... iff" in (a) holds in
  both directions from the non-strict bracket; "so every upward crossing
  lands in B_j and IS an entry-from-below" holds; "Half of all pairs" holds
  for residues {1,2}; "so the total hover mass is finite" holds under the
  stated cap.
- Carry hypotheses actually used: (b)'s corollary carries "pairwise
  distinct values"; (c) carries "divergent"; (e) carries its dwell cap as
  an explicit antecedent and the statement says no cap is proved within
  the claim.
- A composition inherits its unproved premises: L325 and L329 stand at
  tier 1 in the supplied rows; (e)'s antecedent is exposed as a hypothesis,
  not presented as unconditional.
- Reproducibility notes are claims: the stated rerun line succeeds with
  the repository package on the path (exit 0, 9 checks, both modes); the
  `evidence/_index.md` line "Run `python3 main.py --quick` (or full) from
  this folder" fails outside the repository environment (Finding 7).
- Verifier quotations: outside the reviewer's subject (the card's standing
  text was not read); for the grader.
- Verdict words in full: refutation-failed / refuted-as-stated used in
  full here.
- Certified-bracket functions fail loudly: inapplicable (no iterative
  numeric routine; exact arithmetic throughout).
- A harness leg with no failing input: the run-mass bracket leg and the
  excursion-identity assertion are decoration (Finding 6); the other six
  assertions fail on planted falsehoods.
- A gate that reads caches: none; `main.py` recomputes every check.
- Collatz-specific, 2-adic conjugacy misuse: inapplicable; all arguments
  are on integers, and the Terras bijection is used only inside L329.

Neighboring disciplines: no statistical inference is made; each
computational check's coverage is stated in the harness docstring and
matches what it runs.

## (c) Weakest steps, re-derived

1. **(b) Corollary count.** Entries-from-below are odd values in
   [2^j, 3 2^{j-1}], an interval of N = 2^{j-1} + 1 integers; distinct
   values make distinct entries distinct integers. Among N consecutive
   integers at most 2 ceil(N/6) are odd and coprime to 3, and
   2 ceil(N/6) <= N/3 + 5/3 = 2^{j-1}/3 + 2. At most one odd point of the
   orbit is a multiple of 3 (L325(b)). So U_j <= 2^{j-1}/3 + 3 <
   2^{j-1}/3 + 4. Holds (with room: entries-from-below are in fact == 2
   mod 3).
2. **(c) Finiteness and alternation.** Distinct positive integer values
   put finitely many odd points below 2^j; the below/above indicator is
   eventually constant 1, so sign changes are finite and #up - #down =
   [start below] - 0. From odd x < 2^j, the next odd point is <=
   (3x+1)/2 <= 3 2^{j-1} - 1 < 2^{j+1}; if it is >= 2^j it is in B_j with
   a predecessor outside B_j, so it opens a j-run with previous odd point
   below 2^j: an entry-from-below. Conversely an entry-from-below is an
   upward crossing. Each excursion (maximal segment below 2^j) is finite
   and ends in exactly one upward crossing. Holds.
3. **(e) Geometric tail.** mass_j <= H_j 2^{beta j} 2^{-j} <
   6 2^{(7/25)(j+1)} 2^{(beta - 1) j}; ratio 2^{7/25 + beta - 1} < 1 iff
   beta < 18/25; blocks j < j_1 contain finitely many odd points on a
   divergent orbit, so finite mass; every run is finite (an infinite run
   would bound the orbit). Holds as a conditional.

## (d) Strongest attack

The strongest attack was on (a)'s universality: the statement asserts the
strict bracket for whole-orbit totals "universal on positive orbits". On
every eventually periodic positive orbit (all computed orbits, which end in
1, 1, 1, ...) and on any divergent orbit with infinite run mass, both
totals are +infinity and the strict left inequality "(1/2) M < S" fails in
the extended reals. The attack does not refute the mathematics: the
per-point bracket 2^{-(j+1)} < 1/x <= 2^{-j} is exact, so (1/2) M_n < S_n
<= M_n for every finite initial segment, the totals satisfy (1/2) M <= S
<= M, strictness holds whenever M < infinity, and the "hence ... iff"
consequence, which is what any consumer needs, holds under every reading.
The defect is a display-precision one (Finding 1), repaired by "<=" for
the totals or by "for every finite initial segment". No attack on (b)-(e)
produced a counterexample or an unsupported step; the second-strongest
attack (the band count in (b)) confirmed the proof's bound against the
exact maximum and found it loose by a factor of about two.

## (e) Dependencies (standing read from `standing_rows.md` as of 2026-09-18T14:25:53Z)

- **L325** (divclose equivalence package): status proved, tier 1, Lean
  `Collatz.L325.claim`. Consumed: (a) distinct values on
  non-eventually-periodic orbits, behind "divergent orbit (distinct
  values ...)" in (b)-(c) and (e); (b) the mod-3 lemma in (b)'s +1 and in
  (d). Not consumed: (c) (the bracket is re-derived; only the name
  DIV-CLOSE and the notion "reciprocal-sum floor" are borrowed), (e).
  Definitional material (T, odd points, Syracuse form) is well defined
  without any unproved assertion.
- **L329** (inblock dwell rigidity): status proved, tier 1. Consumed:
  setting (B_j, j-run, dwell, L*(j), hover run) and (e) the strict hover
  count cap H_j < 6 2^{(7/25)(j+1)} for distinct-values orbits, used in
  L330(e); (f) cited descriptively in (e)'s fence sentence and found to
  say what is attributed. Not consumed: (a)-(d).
- **L343** (dwell cap theorem): tier 0, not in `depends_on`, named in the
  proof's Consumption ledger as not consumed. Verified: no clause of L330
  uses any dwell cap or any L343 content. Not an (e) citation.
- No `standing: stale` mark appears in the supplied rows. The live ledger
  at verdict filing is outside my read set; the grader applies the
  current reading. Both load-bearing premises stand at tier 1 in the
  frozen rows, so (e) is satisfied on that reading.

## Findings

1. **(a) strict bracket fails for infinite totals.** Severity: low
   (display precision). Load-bearing: no. Witness: any eventually periodic
   positive orbit (odd points eventually 1, 1, 1, ...; e.g. the orbit of
   27): M = S = +infinity, so "(1/2) M < S" is false as written; the same
   holds for a divergent orbit with infinite run mass. The non-strict
   bracket, its strict form for finite M, and the "iff" consequence all
   hold. Repair: "<=" on the totals, or state the bracket for every finite
   initial segment.
2. **(b) gloss unit error: "density about 1/6 of block odds".** Severity:
   low (fidelity of a descriptive gloss). Load-bearing: no. 2^{j-1}/3 is
   about 1/3 of the block's 2^{j-1} odd integers and 1/6 of its 2^j
   integers; the capacity 2^j/3 is 1/3 of the integers (2/3 of the odds).
   The proof states the fractions in integer units correctly; the
   statement's "of block odds" is the wrong unit. The "half" ratio is
   correct in either unit and the bound U_j <= 2^{j-1}/3 + 4 is correct.
3. **(c) "the next odd point is < (3x+1)/2" is an equality on every
   upward crossing.** Severity: low (a "<" that should be "<=").
   Load-bearing: no. Every upward crossing has v = 1 (by (b)), so the next
   odd point equals (3x+1)/2; the chain's conclusion x_1 < 2^{j+1}
   survives because the middle inequality (3x+1)/2 < (3 2^j+1)/2 is strict
   for x < 2^j. The proof writes "<=" correctly.
4. **(c) "crossing" undefined; "up to the initial position" misplaced.**
   Severity: low (wording). Load-bearing: no. The statement never defines
   a crossing; the only reading consistent with "the next odd point" and
   the map bracket is between consecutive odd points, under which all
   identities hold. U_j equals #excursions exactly; the initial-position
   correction relates #excursions (and U_j) to #downward crossings, not to
   #excursions.
5. **(b) the "+1 for a multiple of 3" is never needed.** Severity:
   informational. Load-bearing: no. An entry-from-below has a v = 1
   predecessor, so by L325(b) it is == 2 (mod 3); the supply is the odd
   residue-5-mod-6 members of the band, about 2^{j-1}/6, roughly half the
   proof's count. The stated bound remains a valid upper bound.
6. **Evidence: two assertions cannot fail.** Severity: low. Load-bearing:
   no. The run-mass bracket leg on four finite orbits accepts the false
   general constant 3/4 (min S/M over odd seeds below 2^16 is 0.857,
   though S/M -> 1/2 for top-of-block points), and the excursion-identity
   assertion is algebraically the alternation assertion (excursions =
   start_below + downs). The remaining six assertions are live: six
   planted falsehoods each exit 1 with the expected leg failing. The
   evidence's role is base-case coverage and arithmetic certificates; the
   universal content rests on the proof, which I re-derived.
7. **Reproducibility: the index's rerun line and an undeclared
   dependency.** Severity: low. Load-bearing: no. `evidence/_index.md`
   says "Run `python3 main.py --quick` (or full) from this folder"; run
   verbatim outside the repository environment it fails with
   `ModuleNotFoundError: No module named 'tools'`. With the repository on
   `PYTHONPATH` both modes exit 0 with 9 checks. `import tools` also loads
   `tools.cli`, which imports the third-party `typer` (and `shellingham`);
   with `typer` absent the import fails (verified by blocking the module).
   The harness docstring names only the standard library and `tools`.

No finding is load-bearing. No counterexample to any clause was found and
no proof step was found unsupported.

## Verdict

**refutation-failed.** The frozen statement's mathematical content in
(a)-(e) survives every attack above; the supplied proof is complete on
its declared premises L325(a),(b) and L329 (setting, (e), and the
descriptive citation of (f)), both at tier 1 in the frozen rows; (e) is
correctly exposed as conditional. Findings 1-4 are display and wording
defects that a grader may wish to have repaired in place (Finding 1 is
the one that, read literally in the extended reals, makes a displayed
strict inequality false on infinite-mass orbits); they do not affect any
consequence sentence or any consumer's use.

## Limitations

- `standing_rows.md` holds only the L325 and L329 rows; L330's own row
  was not supplied and the card's own tier is outside my subject.
- The live ledger at verdict filing is outside my read set; dependency
  standing is reported from the frozen rows as of
  2026-09-18T14:25:53Z.
- `statement.md` was taken as supplied; I did not open the card to compare
  the statement field's bytes (by instruction). `_proof.md` and
  `evidence/main.py` were confirmed byte-identical to the commit.
- No divergent orbit exists to test (c) or (e) on data; those clauses were
  verified by re-derivation and by orbit-independent combinatorics
  (synthetic sequences, truncated real orbits).
- `tools/` was read only for `Checker`, `evidence_parser`, `syr_step`
  (and `v2`, `t_step` alongside); the rest of the package was not audited.
- Disclosed exposure (Independence section): eight lines of the committed
  `evidence/_index.md` recounting an earlier review reached my context via
  a byte-comparison diff after all attacks and findings were complete.
