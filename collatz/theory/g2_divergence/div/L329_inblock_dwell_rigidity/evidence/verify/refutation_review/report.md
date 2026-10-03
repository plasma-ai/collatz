---
name: theory/g2_divergence/div/L329_inblock_dwell_rigidity/evidence/verify/refutation_review/report
title: Refutation-charge whole-claim review of L329 (in-block dwell rigidity)
desc: |
  Refutation-charge whole-claim review of L329 as of 2026-09-18 by a
  fresh-context session (Claude Fable 5.1): twelve attacks with runnable
  exact-arithmetic legs (block-exhaustive pinning, Lemma T by inverse
  construction, the constants to j = 3000, the orbit-level law on every odd
  seed below 2^13, the (f) real-interval induction, six planted controls);
  verdict refutation-failed, six findings, one a defect in the written (f)
  proof with its corrected argument, none a disproof.
tags: []
sources: []
created: 2026-09-18T11:30:00Z
updated: 2026-09-18T11:30:00Z
---

# Refutation-charge whole-claim review of L329 (in-block dwell rigidity)

***

## Subject

- Reviewer: fresh-context session, Claude Fable 5.1. Independence facts: fresh
  context; not the author; no collaborator role; read only the frozen
  extraction, the shared package `tools/`, and the two law pages named in the
  assignment; received no messages; delegated nothing.
- Frozen subject: the paths named below as of 2026-09-18 (a read-only
  worktree of the repository as it stood on that date; its working tree was
  clean).
- Extraction folder read: a frozen extraction folder in scratch, not filed,
  containing `PREPARER_NOTE.md`, `statement.md`, `_proof.md`,
  `evidence/_index.md`, `evidence/main.py`, `premises/L325_statement.md`,
  `standing_rows.md`.
- Repository-relative paths the extraction names as its sources:
  - `theory/g2_divergence/div/L329_inblock_dwell_rigidity/_index.md`
    (statement field only, as `statement.md`; status proved, tier 0,
    depends_on `['L325']`; the preparer note says the card has no bold-label
    Conventions or Scope paragraph, so the statement field carries its own
    conventions);
  - `theory/g2_divergence/div/L329_inblock_dwell_rigidity/_proof.md`;
  - `theory/g2_divergence/div/L329_inblock_dwell_rigidity/evidence/_index.md`
    (with the `evidence/verify/` link paragraph omitted by the preparer);
  - `theory/g2_divergence/div/L329_inblock_dwell_rigidity/evidence/main.py`;
  - `theory/g2_divergence/div/L325_divclose_equivalence_package/_index.md`
    (statement field only, as `premises/L325_statement.md`);
  - `collatz/standing.md` rows for L325 and L329 (as `standing_rows.md`);
  - `tools/__init__.py`, `tools/core/harness.py` (`Checker`,
    `evidence_parser`), `tools/core/maps.py` (`syr_step`),
    `tools/core/dyadic.py` (`v2`), all as of 2026-09-18.
- Law pages read: `wiki/verification.md` (whole page) and the `## Tiers`
  section of `wiki/anatomy.md`, both as of 2026-09-18.
- Not read: the L329 card file itself, any other card, any research page
  (including the door page the proof links), any `evidence/verify/` folder,
  any review or grade, L320, and nothing was searched for in the tree beyond
  locating the three imported `tools` definitions by name.
- Exact claim scope and convention: the whole statement field of L329,
  clauses (a) to (f) and the GUARD sentence, under the convention stated in
  the field itself: T(x) = (3x+1)/2 for odd x and x/2 for even x; Syracuse
  step x -> (3x+1)/2^v with v = v_2(3x+1); B_j = [2^j, 2^{j+1}) for j >= 2;
  a j-run of an orbit with pairwise distinct values is a maximal set of
  consecutive odd points in B_j, its dwell L >= 1 is its number of odd points
  and its internal word is the v-sequence of its L-1 internal odd steps.
  "Sub-L3" and "width-L3" are strip-width labels, not claim ids; L320 is
  named only as not consumed.
- Reviewer code and rerun: `legs.py`, retained in this record folder
  (standard library only, exact integers and Fractions; `python3 legs.py`,
  about 2.6 s, exit 0 = all legs pass). Planted-control copies of the author's
  harness are `planted/p1.py` to `p6.py` beside it. Author evidence rerun line
  (executed as given):
  `cd <extraction>/evidence && PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=<the read-only worktree root> python3 main.py`
  (and with `--quick`).

## (a) Restatement

Setting as above. For odd x in B_j = [2^j, 2^{j+1}), j >= 2, with
b_j = floor((2^{j+2}-2)/3):

- (a) The T-image (3x+1)/2 lies in B_j iff x <= b_j, and lies in B_{j+1}
  otherwise; the value (3x+1)/4 lies in B_j iff x > b_j, and lies in B_{j-1}
  otherwise; every value (3x+1)/2^v with v >= 3 lies below 2^j. The two
  in-block conditions are complementary because "3x+1 >= 2^{j+2}" is
  "x >= b_j + 1" whether j is even or odd. Hence if a run continues from x,
  its internal letter is 1 when x <= b_j and 2 when x > b_j.
- (b) Internal words contain no factor 11 and no factor 222. With m = L-1
  letters, a ones and b twos: a <= ceil(m/2), b <= ceil(2m/3), and the v-sum
  E = m + b satisfies E_min(L) := m + floor(m/2) <= E <= m + ceil(2m/3); the
  run's internal T-length equals E.
- (c) Lemma T: for every N >= 1, x mod 2^N -> (parity of T^i(x))_{0<=i<N} is
  a bijection Z/2^N -> {0,1}^N. Hence entries of two same-block runs that
  share a length-m internal-word prefix are congruent mod 2^{E(prefix)}. With
  W(m) the number of {1,2}-words of length m with no 11 and no 222
  (W(0..7) = 1,2,3,4,5,7,9,12; W(m) = W(m-2)+W(m-3) for m >= 4;
  W(m) <= 2(4/3)^m), every orbit with pairwise distinct values satisfies, for
  every j >= 2 and L >= 2, R_j(L) := #{j-runs with dwell >= L}
  <= W(L-1) max(1, 2^{j+1-E_min(L)}).
- (d) When E_min(L) <= j+1: R_j(L) <= 2^{j+5/2} (sqrt2/3)^{L-1}, with
  q = (4/3) 2^{-3/2} = sqrt2/3 and q^2 = 2/9 < 1/4. With
  L*(j) := min{L : E_min(L) >= j+1}, for every L_0 the total dwell of j-runs
  with L_0 <= dwell < L*(j), divided by 2^j, is at most
  delta(L_0) := 2^{5/2} (L_0+1) (sqrt2/3)^{L_0-1}, a bound independent of j,
  with delta(10) < 8/100, delta(15) < 1/400, delta(20) < 1/10000. This is a
  per-block statement; summing over j proves nothing.
- (e) A hover run is a j-run with dwell >= L*(j). Its length-(L*(j)-1) prefix
  pins its entry mod 2^E with E >= j+1, so the entry is the only element of
  B_j in its class; hence H_j := #{hover runs in B_j}
  <= W(L*(j)-1) < 6 2^{(7/25)(j+1)}, certified by 2^79 < 3^50. The dwell of an
  individual hover run is not bounded.
- (f) For every j and every M there is a {1,2}-word of length >= M whose set
  of real x in the block, all of whose letter-driven affine iterates stay in
  the block, is nonempty (greedy region-forced induction; the letters code a
  rotation by log2(3) - 1 in log2 coordinates). So combinatorics of words
  alone gives no dwell cap; a cap must come from integer realizability, which
  (c) prices.
- GUARD: sub-L3 strip-language results for full T-orbits (the L320 lane) do
  not cap odd-point block dwells; the odd-only corridor is at the width-L3
  Sturmian boundary stratum where infinite words exist at every phase; the
  claim consumes nothing from L320.

## Attacks run

1. **Exact complement at both parities (a).** Re-derived by hand:
   3x+1 >= 2^{j+2} iff x >= ceil((2^{j+2}-1)/3); for even j this is
   (2^{j+2}-1)/3 = b_j + 1 with b_j = (2^{j+2}-4)/3; for odd j it is
   (2^{j+2}+1)/3 = b_j + 1 with b_j = (2^{j+2}-2)/3. Leg C1 checks the
   identity as exact integers for j = 0..3000; C1b checks b_j is even and in
   B_j. Also re-derived the four range statements of (a) (v=1 lower bound
   automatic, v=2 upper bound automatic, exits to B_{j+1} and B_{j-1},
   v >= 3 below 2^j). Outcome: holds.
2. **Fourth-point impossibility (b).** Compositions (9x+7)/16 and
   (27x+37)/64 re-derived; 27x+37 <= 54 2^j + 10 < 64 2^j iff 2^j > 1, so
   j >= 1 is exactly the right threshold; Leg C2/C2b confirm the inequality
   for j = 1..3000 and its failure at j = 0. No-11: (3 2^j+1)/2 > b_j by the
   cross-multiplication 9 2^j + 3 > 8 2^j - 4; re-derived. Counts:
   a <= ceil(m/2) (non-adjacent ones), b <= ceil(2m/3) (each window of three
   holds at most two twos; the extremal words 221 221 ... attain it), so the
   bracket is exact as a range of a priori bounds. Outcome: holds.
3. **W recurrence direction and initial values (c).** Independent DP keyed by
   the last two letters (not the author's three suffix states) agrees with
   brute enumeration for m <= 16 (Leg C3), gives W(0..7) = 1,2,3,4,5,7,9,12,
   satisfies W(m) = W(m-2)+W(m-3) for m = 4..3000 (C4) and fails it at m = 3
   (C4b), so the stated range m >= 4 is right, and 3^m W(m) <= 2 4^m for
   m <= 3000 (C5); the induction constant 7/3 < 64/27 checked as integers.
   Outcome: holds.
4. **Per-class count in its own units (c).** A residue class mod 2^E meets an
   interval of 2^j consecutive integers in exactly 2^{j-E} points when
   E <= j and in at most one when E > j; the claim's max(1, 2^{j+1-E}) is an
   upper bound with a factor-2 slack when E <= j and equals the sharp value 1
   when E >= j+1. Leg A verifies, for every odd x in B_j for j = 2..20 (all
   integers in the block, not only orbit runs), that all x sharing a length-m
   in-block prefix w are congruent mod 2^{E(w)}, that each class has at most
   2^{max(0, j-E(w))} members, that the number of distinct prefixes is at most
   W(m), that letters are forced by position relative to b_j, and that no 11
   or 222 occurs. Outcome: holds; the stated constant is safe.
5. **Lemma T by a structurally different route (c).** Leg B reconstructs
   x mod 2^N from every parity vector by the inverse recursion
   (x = 2y for parity 0, x = 3^{-1}(2y-1) mod 2^N for parity 1) and checks the
   forward map returns the vector and that the 2^N lifts are distinct, for
   N <= 14 (the author enumerates forward for N <= 11). Outcome: holds. See
   Finding 2 for a gap in the written injectivity argument.
6. **(d) constants and uniformity in j.** Re-derived the algebra
   2 (4/3)^m 2^{j+1-m-floor(m/2)} <= 2^{j+5/2} q^m with q = sqrt2/3 using
   floor(m/2) >= (m-1)/2; Leg C10 checks the resulting inequality
   W(L-1) 2^{j+1-E_min(L)} <= 2^{j+5/2} q^{L-1} in squared integer form for
   all 2 <= L < L*(j), j < 400. The Abel summation
   sum dwell = L_0 R'(L_0) + sum_{k>L_0} R'(k) re-derived; R'(k) = 0 for
   k >= L*(j); q/(1-q) < 1 iff q < 1/2 iff q^2 < 1/4. delta has no j in it.
   delta(10)^2, delta(15)^2, delta(20)^2 computed as exact Fractions and
   compared with (8/100)^2, (1/400)^2, (1/10000)^2 (Leg C7); the exact forms
   1408/3^9 and 86016/3^19 confirmed (C7b). The margins are real but thin:
   delta(15)^2 400^2 = 0.939. Leg D checks the (d) mass bound for every L_0 on
   every odd seed below 2^13 plus seven large seeds. Outcome: holds,
   uniformly in j.
7. **(e) entry uniqueness and the cap chain.** E >= E_min(L*(j)) >= j+1 gives
   2^E >= 2^{j+1} > 2^j = |B_j|, so at most one entry per word class;
   distinct runs have distinct entries under the pairwise-distinct hypothesis.
   L*(j)-1 <= (2/3)(j+1)+2 re-derived from E_min(L) >= (3m-1)/2; Leg C9
   checks minimality of L*(j), that bound, and
   W(L*(j)-1)^25 < 6^25 2^{7(j+1)} for j = 2..3000 (author: j <= 40);
   2^79 < 3^50 < 2^80 and 4^50 < 2^21 3^50 as integers (C8, C8b). Outcome:
   holds.
8. **Realizability induction in (f).** Attempted to break the greedy step by
   locating a real subinterval I' of the proof's high region (b_j, 2^{j+1})
   whose image under (3x+1)/4 leaves the block. Found: for every j the
   nondegenerate interval (b_j, c_j), c_j := (2^{j+2}-1)/3, maps to an
   interval ending at 2^j and lying entirely below 2^j (Leg E1). At j = 2
   the proof's low region (4, b_2] = (4, 4] is empty and I' = (4, 5) maps to
   (13/4, 4), disjoint from (4, 8). The literal induction, run with the
   low-side-preferred choice, breaks after 0, 26, 17, 98, 21, 210, 277
   letters for j = 2..8 (Leg E printout). This is a real defect in the
   written proof (Finding 1). The statement (f) nevertheless survives: with the
   real threshold c_j in place of b_j, f_1 maps [2^j, c_j) into
   [(3 2^j+1)/2, 2^{j+1}) and f_2 maps [c_j, 2^{j+1}) into
   [2^j, 3 2^{j-1} + 1/4), both inside the block (Leg E5 checks the endpoint
   algebra for j = 2..199); the greedy induction then runs to 300 letters for
   j = 2..12 (E3), a midpoint of the pulled-back start interval realizes each
   300-letter word exactly in Fractions, and the words avoid 11 and 222 (E4).
   Outcome: proof step false as written; statement true by the corrected
   argument.
9. **Orbit-level law on many orbits (c), (d), (e).** Leg D cuts runs by
   explicit T-step iteration (no `syr_step`) for every odd seed below 2^13
   and for 27, 26623, 82411, 2^20-1, 2^30+1, 3^25+2, 7^20, and checks
   R_j(L) <= W(L-1) max(1, 2^{j+1-E_min(L)}) for every realized (j, L), the
   (d) mass bound for every L_0, and H_j <= W(L*(j)-1). Outcome: holds; no
   hover run occurred in range.
10. **Author evidence rerun and planted controls.** `main.py --quick`: exit 0,
    21 checks pass; `main.py` (full): exit 0, 22 checks pass, 0.17 s, `tools`
    resolved from the frozen worktree (confirmed by printing
    `tools.__file__`). Six planted defects in copies under `planted/`
    each produced FAIL lines and exit 1: b_j shifted by +1 (checks 1 and 2
    fail); W DP seed corrupted (four W checks fail); certificate changed to
    2^80 < 3^50 (fails); E_min raised by one (E bracket, L* table and census
    fence fail, while the pin and R_j(L) legs of check 6 stay green); no-222
    bound tightened to 2^{j+5} (fails); delta(20) bound tightened to 1/20000
    (fails). Outcome: the harness legs can fail; one leg has a literal
    conjunct (Finding 5).
11. **Consumption of L325 and L320.** Read every use in the frozen proof:
    L325 appears once in the setup ("supplies the ambient setup") and once in
    the consumption ledger; L320 appears only in the guard as not consumed and
    in a link to a research door page. No inference in (a) to (f) invokes any
    L325 assertion. Outcome: L325 is definitional/ambient; see (e) below.
12. **Statement edge cases.** j = 2 and j = 3 have no internal letters at all
    (an in-block 1-letter would need odd x <= b_j with b_2 = 4 and b_3 = 10,
    and the only candidate x = 9 has v = 2; the 2-images are all exits),
    consistent with (a), (b). b_j is always even, so "x <= b_j" and
    "x <= b_j - 1" coincide on odd x. (d)'s regime includes L = 1, where (c)
    does not apply, but R_j(1) <= 2^{j-1} < 2^{j+5/2} trivially, and
    delta(1) > 1 makes (d) vacuous there. L_0 >= L*(j) makes the (d) sum
    empty. Hover count for j = 2: L*(2) = 3, W(2) = 3, cap 6 2^{0.84} = 10.7.
    Outcome: no defect.

## Findings

1. **Clause (f) proof: the real-interval induction uses the integer threshold
   b_j where the real threshold c_j = (2^{j+2}-1)/3 is required.** Severity:
   medium. Load-bearing for the written proof of (f); not a disproof of (f).
   The proof asserts that the high-region map y = (3x+1)/4 sends any
   nondegenerate I' in (b_j, 2^{j+1}) into (2^j, 2^{j+1}) "by the
   real-interval content of (a)". For real x, (3x+1)/4 >= 2^j iff x >= c_j,
   and c_j - b_j = 1 (even j) or 1/3 (odd j), so every I' inside (b_j, c_j)
   maps below 2^j. Witness: j = 2, b_2 = 4, low region (4, 4] empty,
   I' = (4, 5) maps to (13/4, 4). The inductive step as written is therefore
   false, and the proof gives no rule that keeps the interval away from
   (b_j, c_j). Repair: split at c_j; then f_1[2^j, c_j) and f_2[c_j, 2^{j+1})
   both land inside [2^j, 2^{j+1}) and the induction works from every
   nondegenerate interval, in fact from every real phase (Leg E3-E5). The
   integer clause (a) is unaffected: for integers x > b_j means x >= b_j + 1
   >= c_j. Recommended action: correct the two region descriptions in the (f)
   proof to (2^j, c_j) and (c_j, 2^{j+1}) with c_j = (2^{j+2}-1)/3, and note
   that c_j = b_j + 1 or b_j + 1/3.
2. **Lemma T injectivity argument covers only one of two cases.** Severity:
   low. Not load-bearing (the lemma is true and the missing case is one
   sentence). The written step treats two lifts x, x + 2^N of one class mod
   2^N. Two classes mod 2^{N+1} that already differ mod 2^N have different
   length-N parity vectors by the induction hypothesis, and the length-(N+1)
   vector extends the length-N one, so they differ too. Adding that sentence
   completes the proof. Leg B verifies the bijection by inverse construction
   for N <= 14.
3. **The parenthetical "the letter sequence is the width-1 log2-corridor
   coding of rotation by log2(3) - 1" in statement (f) is exact only
   asymptotically.** Severity: low. Not load-bearing: the fence is carried by
   the greedy induction, not by this description. In t = log2 x - j the two
   maps are t -> t + (log2 3 - 1) + log2(1 + 1/(3x)) (mod 1 at the block
   edge); the correction is positive and at most log2(1 + 2^{-j}/3). The proof
   says "o(1) corrections", so the sentence is a structural explanation. It
   should not be read as an exact conjugacy to a rotation.
4. **`depends_on` over-declares L325; the proof's "block capacity ~2^j/3"
   appears to allude to the mod-3 count the ledger says is not used.**
   Severity: informational. Not load-bearing. No step of (a) to (f) uses any
   L325 assertion (see (e) below). The "~2^j/3" heuristic in (e)'s proof
   affects no stated constant: the statement's rarity 2^{-(18/25) j} is an
   exponent only, and the H_j cap is proved against W(L*(j)-1) directly.
5. **Evidence legs.** Severity: informational. The leg "q/(1-q) < 1 via 8 < 9"
   is `8 < 9 and q_squared < 1/4`; its first conjunct is a literal that cannot
   fail (the second can). In check 6 the pin and R_j(L) legs stayed green under
   an E_min + 1 plant (other legs caught it); they are sanity checks on four
   orbits, not the warrant for (c), which is the algebraic proof. Runtime and
   "exit 0 iff all checks pass" statements are accurate.
6. **Wording.** Severity: cosmetic. "The finitely many odd points in B_0, B_1
   are carried as an explicit exceptional prefix": the odd point 3 can only be
   an orbit's first odd point (3 has no odd Syracuse predecessor), but the odd
   point 1 is a terminal point of convergent orbits, not a prefix. Immaterial
   to j >= 2.

## (b) Checklist verdicts

Canonical failure modes:

- "almost all" upgraded to "all": not present; inapplicable.
- induction that presupposes termination: no instance. The inductions (Lemma
  T on N; W(m) <= 2(4/3)^m on m; the (f) greedy step) do not presuppose
  termination; the (f) step is defective for another reason (Finding 1).
- probabilistic or averaging heuristics presented as proofs: none. The rarity
  exponent and the rotation description are labeled explanations; nothing is
  concluded from them.
- circular use of a statement equivalent to the claim: none.
- exceptional sets dropped from density arguments: none; (d) is a per-block
  count with an explicit fence against summation over blocks.
- finite verification cited as more than base-case coverage: none. The
  exhaustive sweeps and the census are base coverage or a labeled fence; every
  all-j statement has an algebraic proof checked here.
- convergence of a relaxed or averaged system standing in for the actual
  objects: none. The real-interval model in (f) is fenced off explicitly from
  integer conclusions.

Named patterns:

- Model-class transport instead of entailment: inapplicable.
- Uniformity over an infinite family from finitely many instances: passes.
  delta(L_0) contains no j; the (e) chain is algebraic with an integer
  certificate; independent legs extend to j = 3000.
- Extremal claims audited in the claim's own units: passes. The per-class
  count was computed in its own units (sharp 2^{j-E} against stated
  2^{j+1-E}, an upper bound with factor-2 slack, not a sharpness claim);
  delta values compared as exact squared rationals; W bounds as integers.
- Consequence sentences are claim surfaces: each "hence/so/consequently" in
  the statement was attacked separately (attacks 1-8); all hold. The "so NO
  absolute dwell cap holds at word level" sentence rests on (f), which holds
  by the corrected argument.
- Carry hypotheses actually used by a quantified argument: passes. The
  pairwise-distinct-values hypothesis is stated in the run definition and in
  (c) and is the only orbit hypothesis (c)-(e) use.
- A composition inherits its unproved premises: passes; no premise is
  consumed (see (e)).
- Reproducibility notes are claims: passes. Rerun lines executed verbatim;
  counts, runtime, L*(12..16) and the census values reproduced by a different
  route (Leg A prints max dwell 8, 8, 9, 10, 11 for j = 12..16).
- Verifier quotations are claims: outside the reviewer's subject (the
  grader's check).
- Verdict words spelled in full: this report writes refutation-failed in
  full.
- Certified-bracket functions fail loudly: inapplicable; every verdict path
  is exact integer or Fraction arithmetic with no caps.
- A harness leg with no failing input is decoration: passes with Finding 5;
  six planted defects each failed the harness.
- A gate that reads caches instead of re-running is defective: passes;
  `main.py` recomputes everything on each run and reads no cached summary.
- Collatz-specific 2-adic conjugacy misuse: passes. Lemma T is an exact
  statement about integer residues mod 2^N and the integer map T, used only to
  pin integers in B_j; no shift-space fact is transported to the integers.

Two neighboring disciplines: no statistical inference is made (correlated
samples inapplicable); the evidence's finite coverage matches its role as base
coverage and fence, with the all-j content carried by proof.

## (c) Weakest steps, re-derived

1. **The (f) greedy step.** For real x in the block, (3x+1)/2 < 2^{j+1} iff
   x < c_j and (3x+1)/4 >= 2^j iff x >= c_j, with c_j = (2^{j+2}-1)/3. So the
   correct real dichotomy is at c_j, not b_j. With that split, f_1 sends
   [2^j, c_j) onto [(3 2^j+1)/2, 2^{j+1}) and f_2 sends [c_j, 2^{j+1}) onto
   [2^j, 3 2^{j-1} + 1/4); both images lie in [2^j, 2^{j+1}). Given any
   nondegenerate open I in (2^j, 2^{j+1}), one of I ∩ (2^j, c_j),
   I ∩ (c_j, 2^{j+1}) is a nondegenerate open interval, and its image under the
   matching affine increasing map is a nondegenerate open interval in the
   block. Induction gives a word of every length with an open realizer set.
   The written proof's b_j version is false on (b_j, c_j) (Finding 1).
2. **Lemma T.** P_{N+1}(x) = (x mod 2, P_N(T(x))). Well defined: x ≡ x' mod
   2^{N+1} gives equal parity and T(x) - T(x') ∈ {3(x-x')/2, (x-x')/2}, a
   multiple of 2^N. Injective: if x ≢ x' mod 2^N the first N parities differ
   by induction; if x ≡ x' mod 2^N but x ≢ x' mod 2^{N+1}, they share parity
   and T(x) - T(x') is an odd multiple of 2^{N-1}, so T(x) ≢ T(x') mod 2^N and
   the tails differ. Bijective by counting. (Finding 2 is the omitted first
   case.)
3. **The run-count law.** A run with dwell >= L has at least L-1 internal
   letters; its length-(L-1) prefix w is one of W(L-1) words (a prefix of a
   no-11/no-222 word is one); w fixes the parities of the first E(w) = (L-1) +
   b(w) T-steps as 1 0^{v-1} blocks, and b(w) >= floor((L-1)/2) gives
   E(w) >= E_min(L); by Lemma T entries sharing w are congruent mod 2^{E(w)};
   a class mod 2^{E(w)} meets the 2^j integers of B_j in at most
   max(1, 2^{j-E(w)}) <= max(1, 2^{j+1-E_min(L)}) points; distinct runs have
   distinct entries. Summing over w gives (c).

## (d) Strongest attack

The strongest attack was on the (f) induction: search for a real subinterval
of the proof's high region whose forced image leaves the block. It succeeded
against the written proof (witness j = 2, I' = (4, 5) -> (13/4, 4); generally
(b_j, c_j) -> below 2^j for every j, with the literal induction breaking at
j = 2..8 under a natural choice rule). It did not refute the statement: the
same construction with the real threshold c_j proves (f), verified exactly to
300 letters for j = 2..12 and by endpoint algebra for j < 200. The second
strongest attack, on (c) and (e), enumerated every odd integer in B_j for
j <= 20 (not just orbit points) and tested the pinning congruence and class
counts for every prefix; it found no violation, and the counts matched the
sharp value 2^{j-E}, so the claim's max(1, 2^{j+1-E}) has a genuine factor-2
margin rather than a hidden deficit.

## (e) Dependencies

Cited premises and their standing as of 2026-09-18 from `standing_rows.md`:

- L325 (divclose equivalence package): status proved, tier 0, Lean
  declaration `Collatz.L325.claim` listed. Cited by the proof as "ambient
  distinct-values setup and divergence basics (its clause (a)); the mod-3
  lemma and the equivalence package are NOT used here."

Classification from the frozen bytes: L325 is not load-bearing for (a) to (f).
"Orbit with pairwise distinct values" is a hypothesis of the L329 statement
(in the definition of a j-run and again in (c): "every distinct-values orbit
satisfies"); (d) and (e) speak of runs of such orbits. The only property used
in the proof is that hypothesis itself ("all orbit values are pairwise
distinct"), in the run-count law and the hover cap. L325(a)'s assertion that
non-eventually-periodic orbits have pairwise distinct values only says which
orbits meet the hypothesis; the truth of L329 does not depend on it, and the
definitional material (positive T-orbit, Syracuse form, pairwise distinct
values) is well defined without any L325 assertion. L325(b) (mod 3) and (c),
(e) are not used; the "~2^j/3" heuristic in the (e) proof affects no stated
constant (Finding 4).

- Current ledger reading (L325 at tier 0): part (e) passes, because no
  load-bearing tier-0 citation exists; the `depends_on` entry is definitional
  and could be dropped or kept as ambient context without effect.
- Prospective reading (L325's pending grade accepted, L325 at tier 1): part
  (e) passes identically. Nothing in this report changes between the two
  readings.

L320 is named only as not consumed; no other claim is cited. Lemma T is proved
on the page and consumes nothing external.

## Verdict

**refutation-failed.** No clause of the frozen statement field was refuted:
(a) to (e) and their constants and certificates were re-derived and verified
by structurally independent exact computation, and (f) is true. One real
defect survives in the written proof: the (f) inductive step uses the integer
threshold b_j where the real threshold c_j = (2^{j+2}-1)/3 is required, and
the step is false on (b_j, c_j) (Finding 1, with witness). This is a proof
defect, not a disproof; the corrected argument, which changes only the split
constant, is recorded above and checked exactly in `legs.py` (Legs
E1-E5). The grader should decide whether the (f) proof text must be repaired
before the tier is asserted; the mathematics of the statement stands.

## Limitations

- L320 and the strip-language lane are not in the extraction; the GUARD's
  characterization of that lane ("sub-L3 ... do NOT cap odd-point block
  dwells"; "width-L3 Sturmian boundary stratum") could not be checked. What
  was checked: the proof consumes nothing from L320 (true on the frozen
  bytes), and the internal fact behind the guard, that every real phase in
  the block has an infinite region-forced word, holds with the c_j split.
- The card's Standing, Status, History and Roadmap text and its front-matter
  tier were outside the subject and were not read; `evidence/_index.md` was
  read with its `evidence/verify/` paragraph removed by the preparer.
- Finite legs: block-exhaustive pinning to j = 20, orbit checks on all odd
  seeds below 2^13 plus seven large seeds, Lemma T to N = 14, constants to
  j = 3000 and m = 3000. These are base coverage; the all-j content rests on
  the re-derived proofs.
- The interpreter used was the system `python3` (3.13.12) with `typer`
  available; `plasma_wiki` was not importable under that name but
  `import tools` succeeded from the worktree path, and `tools.__file__` was
  printed to confirm the frozen source was used. The repository `.venv` was
  not used.
- The rotation-coding parenthetical (Finding 3) was assessed as a structural
  description; no attempt was made to formalize a precise coding statement,
  since the statement's fence does not rest on it.

## Independence

- Fresh-context session; not the author of L329 or L325; no collaborator
  role in constructing the subject; no prior review context on it.
- Read only: the extraction folder listed above, `tools/__init__.py`,
  `tools/core/harness.py`, `tools/core/maps.py`, `tools/core/dyadic.py`,
  `wiki/verification.md`, and the `## Tiers` section of `wiki/anatomy.md`,
  all in the read-only worktree of the repository as it stood on 2026-09-18.
  No card, research page, `evidence/verify/` folder, review or grade was
  opened; the only tree search was `grep` for the three imported definition
  names inside `tools/`.
- The frozen subject stayed unchanged: the worktree held the repository as it
  stood on 2026-09-18 with a clean status, and the preparer note states the
  extraction bytes match the frozen paths of that date except for the one
  omitted `evidence/verify/` paragraph.
- No messages were received or sent; no delegation; no excluded
  communication or search exposure occurred.
- Nothing under the read-only worktree or the main checkout was edited,
  created or deleted; all reviewer files were written in the review's scratch
  folder (the legs and planted controls are retained in this record folder).
