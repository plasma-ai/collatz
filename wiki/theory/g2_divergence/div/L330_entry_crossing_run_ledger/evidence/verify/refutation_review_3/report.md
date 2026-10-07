---
name: theory/g2_divergence/div/L330_entry_crossing_run_ledger/evidence/verify/refutation_review_3/report
title: L330 third refutation review
desc: |
  On 2026-10-07 an independent fresh-context reviewer (Claude Opus 5.5) ran a
  tier-1 refutation-charge whole-claim review of L330. It re-derived (a)-(e)
  and attacked the run convention, the supply-cap constant and its "half"
  gloss, the crossing alternation, the mod-3 table and the hover series, with
  standalone exact checks over 30000 orbits. Verdict: refutation-failed, with
  five non-demoting precision findings.
tags: []
sources: []
created: 2026-10-07T21:26:59Z
updated: 2026-10-07T21:26:59Z
---

# L330 third refutation review

***

## Subject

- **Reviewer.** Independent reviewer, Claude Opus 5.5, in a fresh context
  with no prior exposure to L330. The reviewer is not its author and did not
  help construct it. The assignment was a tier-1 refutation-charge
  whole-claim review under `docs/verification.md`, the third cycle, blind,
  on a repaired statement. No earlier cycle's attacks were supplied.
- **Frozen subject, frozen 2026-10-07.** The `statement:` field of
  `wiki/theory/g2_divergence/div/L330_entry_crossing_run_ledger/_index.md`
  (the card has no Conventions or Scope paragraphs). The proof
  `wiki/theory/g2_divergence/div/L330_entry_crossing_run_ledger/_proof.md`.
  The evidence program
  `wiki/theory/g2_divergence/div/L330_entry_crossing_run_ledger/evidence/main.py`.
  The statement fields and standing rows of L325 and L329. There are no
  library sources. All of this was read through the commissioner's frozen
  extraction, plus the evidence program and the proof file at their paths
  on 2026-10-07.
- **Claim scope and convention.** T(x) = (3x+1)/2 for odd x and x/2 for
  even x, on positive integers. Odd points are in Syracuse form,
  x -> (3x+1)/2^v with v = v_2(3x+1). B_j = [2^j, 2^{j+1}). A j-run is a
  maximal block of consecutive odd points in B_j, its dwell is its length,
  and hover runs follow L329(e). Clause (a) is stated for every positive
  orbit. Clause (b)'s corollary is for orbits with pairwise distinct
  values. Clauses (c) and (e) are for divergent orbits, and (e) is
  conditional on a dwell cap.
- **Independent reasoning and code.** Sections (a)-(d) below re-derive
  every clause by hand. Standalone exact checks are in
  `wiki/theory/g2_divergence/div/L330_entry_crossing_run_ledger/evidence/verify/refutation_review_3/checks.py`.
  They use plain Python 3 with no repository imports, and integer or
  Fraction arithmetic in every verdict path. Their output, as run on
  2026-10-07, is `checks.out` beside the script. Rerun them from the
  repository root with
  `uv run --no-sync python wiki/theory/g2_divergence/div/L330_entry_crossing_run_ledger/evidence/verify/refutation_review_3/checks.py`
  (about 5 s; exit 0 iff every verdict leg passes).

## Independence

The reviewer read `docs/verification.md` whole and `docs/anatomy.md`
section "Tiers". It read the frozen extraction
`tmp/review_L330/subject.md`, the evidence program `evidence/main.py`, and
the L325 and L329 rows of `wiki/standing.md` and `wiki/lemmas.md`, reading
the lemmas rows only by an exact-row `grep`. It did not read the card
`_index.md`, `evidence/_index.md`, or any earlier record under
`evidence/verify/` other than this folder. The reviewer saw only the
folder names `refutation_review` and `refutation_review_2` and their file
names, from a directory listing of `evidence/`, and opened none of them.
The live `_proof.md` was compared with the extraction's proof section and
matched it byte for byte, apart from trailing blank lines, so the frozen
subject stayed unchanged. The review ran no broad filesystem search and
used no git, network, gate or Lean. It received no excluded communication.
The only exposure is the folder and file names in that listing, which
carry no mathematical content.

## (a) Restatement

Take any positive T-orbit, and split its odd points into maximal runs that
stay in one dyadic block B_j.

- **(a) Run-mass bracket.** Let M be the sum over runs of
  dwell * 2^{-j}, and let S be the sum of 1/x over the odd points. Then
  M/2 <= S <= M, with M/2 < S when M is finite. So S < infinity (the
  reciprocal-sum floor) if and only if M < infinity, orbit by orbit.
- **(b) Up-entry lemma.** Suppose the odd point x_1 begins a j-run and its
  predecessor x_0 is below 2^j. Then v(x_0) = 1, x_0 lies in
  [(2^{j+1}-1)/3, 2^j), and x_1 lies in [2^j, (3*2^j+1)/2). If the values
  are pairwise distinct, the number U_j of such entries over the whole
  orbit is at most 2^{j-1}/3 + 4. Read as densities, this is about 1/6 of
  the block's integers, against about 1/3 for the block's odd integers
  coprime to 3.
- **(c) Crossing calculus.** Fix a divergent orbit, which has pairwise
  distinct values and finitely many odd points below each threshold, and
  fix any j.
  - The counts of upward and downward crossings of 2^j between
    consecutive odd points are finite.
  - The upward count equals the downward count plus 1 if the first odd
    point is below 2^j, and equals it otherwise.
  - An odd step from below 2^j lands below 2^{j+1}. So every upward
    crossing lands in B_j, and the upward crossings are exactly the
    entries from below.
  - U_j equals the number of maximal below-2^j segments, counting the
    initial segment.
  - Descending steps can jump over blocks.
- **(d) Landing parity.** Suppose x_1 in B_j is entered from above with
  drop v >= 2. Its predecessor (2^v x_1 - 1)/3 must be an integer, which
  forces (-1)^v x_1 == 1 (mod 3). So x_1 == 1 (mod 3) needs v even and
  x_1 == 2 (mod 3) needs v odd. A multiple of 3 is never a landing; it
  can only be the initial odd point, and at most once (L325(b)).
- **(e) Conditional hover kill.** Take a divergent orbit whose L329 hover
  runs in B_j satisfy dwell <= 2^{beta j} for all j >= j_1, with fixed
  beta < 18/25. Then the hover mass over j >= j_1 is at most
  sum 6 * 2^{(7/25)(j+1)} * 2^{(beta-1)j}, which is finite. The blocks
  below j_1 contribute finitely, so the total hover mass is finite. The
  cap itself is not proved, and L329(f) shows that word combinatorics
  cannot supply it.

## (b) Checklist verdicts

- **"Almost all" upgraded to "all."** Not applicable: no clause makes a
  density or almost-all statement about orbits. The "density about 1/6"
  in (b) is a gloss on an exact count bound (see F2).
- **Induction presupposing termination.** Not applicable: there is no
  induction. Clause (c) takes divergence as a hypothesis and uses it only
  through distinct values, which give finitely many points below a
  threshold. It assumes no termination.
- **Probabilistic or averaging heuristics as proofs.** None. Every
  inequality is deterministic.
- **Circular use of an equivalent statement.** None. The bracket in (a)
  is proved directly from 2^{-(j+1)} < 1/x <= 2^{-j}. It does not borrow
  L325(c)'s identical V_j bracket. The mod-3 fact in (d) is re-derived
  in place.
- **Exceptional sets dropped.** Pass, with a precision finding:
  - The multiple-of-3 exceptional point in (b) is carried, with +1 of
    slack. It is in fact never an entry from below, because entries from
    below are == 2 (mod 3).
  - The low blocks j < j_1 in (e) are carried.
  - The B_0, B_1 prefix in (a) depends on the run convention (F1).
- **Finite verification beyond base-case coverage.** Pass. Every clause
  has an analytic proof, and the evidence is corroboration only. One
  coverage sentence in the evidence docstring overstates what was run
  (F5). No verdict rests on it.
- **Relaxed or averaged system standing in for the objects.** Not
  applicable. Clause (e) is about the actual orbit's hover runs, under an
  explicit antecedent.
- **2-adic conjugacy misuse (Collatz-specific).** Not applicable in
  L330's own proof, which argues only on integers. The Terras bijection
  enters only inside the premise L329(c)-(e), which is consumed at its
  stated tier.
- **Model-class transport instead of entailment.** Not applicable: no
  axiom systems or certificate classes are involved.
- **Uniformity from finitely many instances.** Pass. The constants +4
  in (b), and 6 and 7/25 in (e), are uniform in j, and they are proved
  analytically. The evidence's j <= 16 supply sweep is presented only as
  a check. Legs C1-C3 confirm the constants for j = 0..200 in closed
  form.
- **Extremal claims in the claim's own units.** Pass. The proof says the
  series ratio 2^{7/25+beta-1} is < 1 "exactly when beta < 18/25". That
  is a statement about the bounding series, in exponent units (leg G2:
  7/25 + 18/25 = 1). The statement asserts only sufficiency, "any fixed
  beta < 18/25", and claims nothing about beta >= 18/25.
- **Consequence sentences as claim surfaces.** Each was attacked
  separately:
  - (a)'s "hence ... iff" follows from the bracket, as a convergence
    comparison of nonnegative series.
  - (b)'s "at most half of a full block" holds as the stated density
    comparison, and literally by a sharper fact the proof does not use
    (F2).
  - (c)'s "U_j = #excursions" is re-derived in (c) below.
  - (c)'s "descents CAN skip blocks" has the witness (4^k-1)/3 -> 1
    (leg F). I read it as an arithmetic possibility, not an existence
    claim on divergent orbits.
  - (d)'s "half of all pairs" is exact over the landing residues {1, 2},
    and 4 of 6 if residue 0 is included (F3).
  - (e)'s "L329(f) shows it cannot come from word combinatorics alone" is
    supported by L329(f), which gives unbounded dwell at word level for
    every j.
- **Carry hypotheses used by a quantified argument.** Pass:
  - Distinct values are carried in (b)'s corollary and in (c).
  - Divergence is carried in (c) and (e).
  - The cap is an explicit antecedent in (e), with a loud fence saying
    it is unproved.
  - (e) uses finiteness of the low blocks through distinct values. The
    proof leaves this implicit, but it is immediate: a block holds at
    most 2^j integers.
- **A composition inherits its unproved premises.** Pass. The consumed
  premise clauses are all asserted in their statements, and both premises
  stand at tier 1:
  - L325(b), the mod-3 lemma.
  - L325(a), divergent implies distinct values. (c) uses it implicitly,
    and it is elementary in any case.
  - L329's setting, L329(e)'s H_j < 6 * 2^{(7/25)(j+1)}, and L329(f).
- **Reproducibility notes are claims.** The reviewer reran `evidence/main.py`
  verbatim on 2026-10-07 and got "ALL CHECKS PASS (9 checks)", exit 0,
  matching its docstring. The docstring's item 4 says "every threshold j",
  but the code visits only j = 2..bit_length(seed) (F5, leg H).
- **Verifier quotations are claims.** Not applicable to the reviewer: the
  card's standing text is outside the subject. This check belongs to the
  grader or integrator.
- **Verdict words spelled in full.** Complied with: refutation-failed.
- **Certified-bracket functions fail loudly.** Not applicable: there is
  no iterative numeric routine, and all arithmetic is exact integer or
  Fraction.
- **A harness leg with no failing input is decoration.** Pass. Each
  author leg has a failing input:
  - The bracket leg fails on a dropped or double-counted point.
  - The up-entry leg fails on any v >= 2 crossing, or on a landing
    outside the band.
  - The supply leg fails if the additive constant 4 were lowered to 1:
    at j = 2 the count plus one is 2, which exceeds 2/3 + 1.
  - The crossing leg fails on a skip or a miscount.
  - The parity legs fail on a swapped parity.
  - The exponent legs fail on a mistyped constant.
  The reviewer's own legs name their failing inputs in the code.
  Leg G5 is a failing control for the certificate form 2 n^50 > (n+1)^50.
- **A gate that reads caches instead of re-running.** Pass: `main.py`
  regenerates every quantity, and no cached output is read.

## (c) Weakest steps, re-derived

1. **Supply-cap constant in (b).** The landing band [2^j, (3*2^j+1)/2)
   holds the N = 2^{j-1} + 1 integers 2^j..3*2^{j-1}, for j >= 1. Write
   N = 6q + r. The integers == 1 or 5 (mod 6) among them number at most
   2q + min(r, 2), which is at most N/3 + 4/3, that is
   2^{j-1}/3 + 5/3. That is below the proof's intermediate
   (2^j+1)/6 + 2 = 2^{j-1}/3 + 13/6. Adding 1 for a possible multiple of
   3 gives at most 2^{j-1}/3 + 8/3, which is at most 2^{j-1}/3 + 4.
   Distinct values make distinct entries distinct integers, so U_j obeys
   the cap. The step is sharper than needed:
   - An entry from below is x_1 = (3x_0+1)/2 with x_0 == 3 (mod 4), so
     x_1 == 5 (mod 6).
   - Conversely, every n == 5 (mod 6) in the band has its predecessor
     (2n-1)/3 in the source band. So the possible landings are exactly
     the n == 5 (mod 6) in the band.
   Leg B confirms this by backward enumeration of every predecessor, for
   j <= 18. Legs C1 and C2 confirm the constants for j = 0..200.
2. **Crossing alternation and excursions in (c).** A divergent orbit has
   pairwise distinct values: a repeated value makes the orbit periodic
   from there on, hence bounded. So only finitely many odd points lie
   below 2^j, and the below/above state is eventually "above". The states
   alternate between upward and downward crossings, so
   up - down = [start below] - [end below] = [start below]. Each maximal
   below-segment is finite and is followed by exactly one upward crossing.
   The segments are the initial one (if the orbit starts below) and one
   after each downward crossing, so #segments = down + [start below] = up.
   Never-skip holds because x < 2^j gives
   (3x+1)/2 <= (3*2^j - 2)/2 < 2^{j+1}. Then the landing's predecessor is
   below 2^j, which is outside B_j, so the landing is a run entry from
   below. Conversely, an entry from below is an upward crossing. Leg D
   checks all five identities, including U_j against the run
   decomposition and U_j <= 2^{j-1}/3 + 4, at every threshold
   j = 0..maxbits+1 for every seed up to 30000 (484399 orbit-thresholds).
   It uses the two-sided form for these finite orbits.
3. **Series and low blocks in (e).** The orbit is divergent, so every run
   is finite. In block j >= j_1, the hover runs number
   H_j < 6 * 2^{(7/25)(j+1)} by L329(e), and each has dwell <= 2^{beta j}
   by the antecedent. So the block's hover mass is below
   6 * 2^{7/25} * 2^{(7/25+beta-1)j}. That is a geometric series with
   ratio below 1 when beta < 18/25. For beta = 7/10 the ratio is
   2^{-1/50}, and 2^{-1/50} < 79/80 is equivalent to 2 * 79^50 > 80^50
   (leg G3; leg G5 shows the test can fail, at 71/72). Each block j < j_1
   holds at most 2^j distinct values, so the low blocks add a finite
   amount.

## (d) Strongest attack

The strongest attack was on the scope and convention of (a), which is
the only clause stated universally "on positive orbits".

The statement imports "j-runs, dwell, and j(run) per L329's setting". In
L329, B_j is defined only for j >= 2, with B_0 and B_1 "carried as an
explicit exceptional prefix", and runs are defined only on orbits with
distinct values. Read literally with runs only for j >= 2, the right
inequality S <= M fails on every orbit that visits 1 or 3. The exact
witness is the orbit 5 -> 1, where S = 6/5 and M = 1/4 (leg A2). Under
L325's convention that the odd points of an orbit reaching 1 continue
1, 1, 1, ..., the failure is even sharper: S is infinite while the
restricted M is finite, for the orbit of 27 and every other orbit that
reaches 1.

The attack fails against the frozen statement as written, for three
reasons:

- L330 restates the blocks itself as B_j = [2^j, 2^{j+1}) with no lower
  limit on j.
- Its proof states that "every odd point lies in exactly one run". That
  fixes the convention that runs cover every block, B_0 and B_1
  included.
- On non-distinct orbits, the maximal-run definition extends verbatim. A
  run may then have infinite dwell, as with 1, 1, 1, ... in B_0, and the
  bracket holds in the extended reals. The strict form is claimed only
  when M is finite.

With runs over every j >= 0, leg A1 confirms the bracket exactly for
every seed up to 30000 under the stop-at-1 convention. The argument is
pointwise, so it holds for every positive orbit under either convention.
The residual wording risk is filed as F1.

A second serious attack targeted (b)'s consequence "up-entries carry at
most half of a full block". The supplied bound 2^{j-1}/3 + 4 exceeds half
of the block's coprime-3 odd capacity at every j checked (j = 0..200, leg
C), so the bound does not give "at most half" at any fixed j. The sentence
survives on two counts:

- As written, it is a density comparison ("density about 1/6 ... against
  block capacity about 1/3").
- Read literally, it is true. The landings from below are exactly the
  n == 5 (mod 6) in the band, at most half of the capacity for every j in
  leg C4. Their ratio tends to 1/4.

The point is filed as F2.

Other attacks that failed:

- **Non-integer band endpoints in (b).** These are real intervals, and
  the integer counts were checked.
- **The case j = 0, 1.** It is vacuous, since no odd x_0 below 2 enters
  B_1.
- **An entry from above with v = 1.** This is impossible, since v = 1
  increases x.
- **The (d) predicate for large v.** Leg E1 shows it depends only on
  (x_1 mod 3, v mod 2), so the 3 x 2 table in leg E2 is a complete proof.
- **Divergent descents in (c).** I tried reading "descents CAN skip
  blocks" as a claim that divergent orbits skip. Under that reading it
  would be an unprovable existence claim, but the clause and its proof
  speak of a single odd step, and leg F witnesses that.
- **A hidden boundedness hypothesis in (e).** None is needed: the series
  bound is uniform and the low blocks are finite.

## (e) Dependencies

The consumed premise list, derived again from the frozen statement and
proof, is L325 and L329. It matches the commissioner's list, and no
consumed row is omitted.

- **L325**, used for:
  - (b) the mod-3 lemma, in (b)'s "+1" and (d)'s at-most-once clause.
  - (a) divergent implies distinct values, implicit in (c) and (e) and
    also elementary.
  - The term "reciprocal-sum floor (DIV-CLOSE)" in (a).
- **L329**, used for:
  - the block, run and dwell setting;
  - (e) the hover definition and H_j < 6 * 2^{(7/25)(j+1)};
  - (f) the word-level fence cited in (e).

Other names in the subject are not consumed:

- L343 is named in the proof's consumption ledger as not consumed. The
  proof uses nothing from it.
- L320 appears only inside L329's statement guard.

The standing was read from `wiki/standing.md` at filing, on 2026-10-07:

| id | claim | area | status | tier | lean |
| --- | --- | --- | --- | --- | --- |
| L325 | divclose equivalence package | g2_divergence | proved | 1 | `Collatz.L325.claim` |
| L329 | inblock dwell rigidity | g2_divergence | proved | 1 | |

Both premises stand at tier 1 with status proved. Neither row in
`wiki/standing.md` or `wiki/lemmas.md` carries a stale mark. No
dependency's grade is pending, so (e) is satisfied under the current
reading.

## Findings

None of the five findings demotes the claim. Each is a precision or
coverage point, filed so the integrator can correct it.

- **F1 (run convention in (a)).** The statement imports runs "per L329's
  setting", where B_j is defined for j >= 2 and only on distinct-value
  orbits. With that import, the right side of (a)'s bracket fails on
  orbits that visit 1 or 3. The witness is 5 -> 1, with S = 6/5 and
  M = 1/4. L330's own B_j definition and its proof's "every odd point
  lies in exactly one run" fix the governing convention, runs over every
  j >= 0, under which (a) holds.
  - Suggested repair: state "j >= 0 (B_0, B_1 included)" and "runs
    defined on every positive orbit, dwell possibly infinite" in the
    setting line.
- **F2 ("at most half" in (b)).** The supplied bound 2^{j-1}/3 + 4 never
  gives at most half of the block's coprime-3 odd capacity at a fixed j.
  It exceeds half for every j in 0..200. The sentence holds as the
  asymptotic density comparison it is phrased as. It is also true
  literally, by the unstated sharper fact that landings from below are
  exactly the n == 5 (mod 6) in the band, with ratio tending to 1/4.
  - Suggested repair: say "asymptotically at most half". Or state the
    5 (mod 6) refinement, which gives about a quarter of the block's
    capacity.
- **F3 ("half of all pairs" in (d)).** Of the six (residue mod 3, drop
  parity) pairs, four are impossible. Of the four pairs with a nonzero
  landing residue, two are impossible. "Half" is exact only over the
  landing residues {1, 2}, which the clause's own parenthetical singles
  out.
  - Suggested repair: say "half of the pairs with a nonzero landing
    residue".
- **F4 (the name DIV-CLOSE in (a)).** L325(e) uses "DIV-CLOSE" for a
  global implication about all divergent orbits. L330(a) applies the
  label to the per-orbit floor sum 1/x < infinity. The equivalence (a)
  asserts is correct for the floor, which the clause names explicitly as
  "the reciprocal-sum floor". Only the label differs.
- **F5 (evidence docstring coverage).** `evidence/main.py` docstring item
  4 says the crossing calculus is checked at "every threshold j". The
  code visits only j = 2..bit_length(seed), so it misses every threshold
  above the seed's block that the orbit crosses upward. The missed ranges
  are j = 6..11 for 27, j = 16..25 for 26623, j = 18..27 for 82411, and
  j = 21..31 for 2^20 - 1 (leg H). The proof of (c) is analytic and does
  not rest on this leg. The reviewer's leg D covers every threshold.
  - Suggested repair: extend the range to max(points).bit_length() + 1,
    or correct the sentence.

## Verdict

**refutation-failed.**

Every clause of L330's frozen statement, (a) through (e), survived the
attacks under the governing convention that runs cover every block
j >= 0. The attacks covered the scope and convention, the counting
constants, the alternation identities, the mod-3 table, and the
conditional series. Every load-bearing step was re-derived independently
and checked by the standalone exact legs in this folder. Clause (e)
remains a conditional: its dwell-cap antecedent is assumed, not certified.
The statement exposes this with an explicit fence. Both consumed premises,
L325 and L329, stand at tier 1 with no stale mark at filing. The five
findings are non-demoting precision and coverage points.
