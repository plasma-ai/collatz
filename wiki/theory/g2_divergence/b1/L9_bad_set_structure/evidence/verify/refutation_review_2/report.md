---
name: theory/g2_divergence/b1/L9_bad_set_structure/evidence/verify/refutation_review_2/report
title: "L9 refutation-charge review, second blind cycle (2026-10-07)"
desc: |
  2026-10-07 tier-1 refutation-charge whole-claim review of the repaired L9
  statement by a fresh-context reviewer (Opus 5.5). Attacks: the C/T/Syr
  bridge under both dip readings, the Barina 2020 floor chain (descent and
  join semantics, n = 1, endpoint), the S_V guard, the predecessor-tree
  converse, empty-set extrema, and the V-free skeleton on 3n-1 and 3n+5.
  Six editorial findings, none refuting. Verdict: refutation-failed.
tags: []
sources: []
created: 2026-10-07T19:57:53Z
updated: 2026-10-07T19:57:53Z
---

# L9 refutation-charge review, second blind cycle (2026-10-07)

***

## Subject

- **Reviewer.** A fresh-context reviewer session, model Opus 5.5, given only
  the commissioned assignment. It is not the author of L9, did not help
  construct it, and had no earlier context on it. No grader has seen this
  report; the grade is a separate assignment.
- **Frozen subject (2026-10-07).** The `statement:` field of
  `wiki/theory/g2_divergence/b1/L9_bad_set_structure/_index.md`, read only
  through the commissioner's extraction; the proof
  `wiki/theory/g2_divergence/b1/L9_bad_set_structure/_proof.md`; the evidence
  program `wiki/theory/g2_divergence/b1/L9_bad_set_structure/evidence/main.py`
  (the evidence index and `evidence/verify/` excluded); the premises' statement
  fields and standing rows (there are none); and the library source
  `library/barina_2020_convergence_verification/_index.md` with the PDF beside
  it, `library/barina_2020_convergence_verification/barina_2020_convergence_verification.pdf`.
- **Claim scope and convention.** The whole statement: parts (0), (a), (b),
  (c) and (d). The domain is the positive integers. C is the charter map (n/2
  for even n, 3n + 1 for odd n), T is the shortcut map (n/2 for even n,
  (3n + 1)/2 for odd n), and Syr is the odd-to-odd map. An orbit includes its
  start (index 0). sigma_M(n) is the least k >= 1 with M^k(n) < n, or infinity
  if there is none. The statement's own tag is
  `[map: C, with the T and Syr bridges of part (0) in-statement]`.
- **Independent code.**
  `wiki/theory/g2_divergence/b1/L9_bad_set_structure/evidence/verify/refutation_review_2/check.py`
  has five legs. It is self-contained and imports nothing from `tools` or from
  the author's program.
  `wiki/theory/g2_divergence/b1/L9_bad_set_structure/evidence/verify/refutation_review_2/mutants.py`
  runs each leg against one broken map, and each must be caught. Rerun both
  from the repository root:

  ```sh
  python3 wiki/theory/g2_divergence/b1/L9_bad_set_structure/evidence/verify/refutation_review_2/check.py
  python3 wiki/theory/g2_divergence/b1/L9_bad_set_structure/evidence/verify/refutation_review_2/mutants.py
  ```

  Both exit 0 and take about 2 s in total. `check.py --n N` changes the range
  (default 4000).

## Independence

- **Separation.** The reviewer worked from the assignment alone, in a fresh
  context, and spawned no helpers. It received no author plans, advocacy,
  sibling verdicts or earlier reviews.
- **Read.**
  - `tmp/review_L9/subject.md` (the extraction).
  - `docs/verification.md` in full, and `docs/anatomy.md` section "Tiers".
  - The evidence program `evidence/main.py`, and the map and orbit definitions
    in the two helper modules it imports, `tools/core/maps.py` and
    `tools/core/orbits.py`.
  - The library card `library/barina_2020_convergence_verification/_index.md`
    and the converted text
    `library/barina_2020_convergence_verification/barina_2020_convergence_verification.md`.
  - A text extraction of file pages 5 to 7 of the held PDF, to check the page
    citation and the sieve wording.

  The repository's standing instruction files were in context as session
  setup.

- **Not read.**
  - L9's card file `_index.md`.
  - The evidence index `evidence/_index.md`.
  - Anything under `evidence/verify/` other than this folder.
  - `wiki/standing.md` and `wiki/lemmas.md`. No premise rows exist, so no
    standing row was needed, and these files carry L9's own row.
  - The library card's `historical_verification_scope.md` and its
    `evidence/` folder.
- **Subject unchanged.** The proof text in the extraction matches the tree's
  `_proof.md` line for line, apart from blank lines. `evidence/main.py` was
  read and run from the tree on 2026-10-07.
- **Exposure.**
  - A directory listing showed the names, but not the contents, of
    `evidence/_index.md`, `evidence/verify/_index.md` and a folder
    `evidence/verify/refutation_review/`. This shows only that an earlier
    review folder exists, not its attacks or verdict.
  - The library card names L9 among the floor's consumers, and it discusses a
    2^71 floor that L9 does not use. That is allowed source text and carries
    no standing for L9.

  No other excluded material reached the reviewer.

## (a) Restatement

Work on the positive integers. B is the set of n whose C-orbit, index 0
included, never takes the value 1. V = 2^68. The statement takes as a labeled
literature input that every n <= V reaches 1 under C. It justifies this from
Barina's report for n < 2^68, plus 68 halvings for 2^68 itself. Then:

- **(0)** Take any n >= 1. Every T-orbit value is a C-orbit value. Every
  C-orbit value is a T-orbit value or equals 3m + 1, where m is the odd T-orbit
  value just before it. The C-orbit meets 1 exactly when the T-orbit does. For
  every x >= 1, some C-orbit value is <= x exactly when some T-orbit value is.
  Hence B is the same set whether built from C or from T, and on odd n it is
  also the same when built from Syr.
- **(a)** The orbit values of a B-element lie in B, and C maps B into B. For
  n > 1, n is in B exactly when C(n) is.
- **(b)** Every orbit value of every B-element exceeds V. So every element of
  B exceeds 2^68.
- **(c)** B splits into two disjoint parts. B_div holds the n whose orbit
  values are pairwise distinct, which is the same as unbounded. B_cyc holds the
  rest. A B_cyc orbit is eventually periodic, and its cycle avoids 1, lies
  above V and lies in B. A B_div orbit tends to infinity.
- **(d)** Each B-orbit has a least value m. That m is in B and exceeds V. No
  later C-value of m is smaller than m, and m has infinite C- and T-stopping
  time. Let S_V be the set of m > V with infinite T-stopping time. Then S_V is
  inside B, and B is nonempty exactly when S_V is. Also, B is the union, over m
  in S_V, of the sets of n whose C-orbit passes through m.

No part asserts that B is empty or that it is nonempty. Four things rest on the
literature floor: part (b), and through it the V-clauses of (c), the V-clauses
of (d), and the direction "B nonempty implies S_V nonempty". Parts (0) and (a),
and the rest of (c) and (d), are unconditional.

## (b) Checklist verdicts

- **"Almost all" quietly upgraded to "all": pass.** No density statement is
  used. Remark 1 of the proof mentions the Terras and Everett density-zero
  results as context only, and nothing in (0)-(d) consumes them.
- **Induction that presupposes termination: pass.** The only induction is the
  strong induction behind the floor. The source reports that each n in
  [2, 2^68) has a finite descent or join, and the induction assumes nothing
  beyond that report. Part (0)(i) inducts along one orbit's index, which needs
  no termination. Part (c) argues from determinism, not from termination.
- **Probabilistic or averaging heuristics presented as proofs: pass.** There
  are none.
- **Circular use of a statement equivalent to the claim: pass.** Nothing
  assumes the Collatz conjecture or any statement about whether B is empty.
- **Exceptional sets dropped from density arguments: not applicable.** There
  is no density argument.
- **Finite verification cited as more than base-case coverage: pass.** The
  Barina range enters only as the floor in (b), and through (b) in the
  V-clauses of (c) and (d). The evidence's own finite checks are labeled
  "small-scale consistency ... NOT a re-run".
- **Convergence of a relaxed or averaged system standing in for the actual
  objects: not applicable.**
- **Model-class transport instead of entailment: not applicable.** There are
  no axiom systems or certificate classes. The nearest analog is moving B
  between C, T and Syr, and part (0) proves that as an entailment rather than
  asserting it by analogy.
- **Uniformity over an infinite family from finitely many instances: pass.**
  No constant is claimed to be uniform. The 3n-1 cousin checks are
  illustrations and do not stand in for a proof. See finding F1 for an
  overstatement in Remark 3.
- **Extremal claims audited in the claim's own units: pass with finding F6.**
  "min B > V" is an extremum over a set that may be empty. It is true only
  when read as the consequence of the universal statement (every element of B
  exceeds V), or when the minimum of the empty set is taken as infinity. The
  orbit minimum in (d) exists by well-ordering. I checked sigma_C(m) and
  sigma_T(m) exactly, in the claim's coordinates (the whole forward orbit
  including the cycle), on two cousins.
- **Consequence sentences are claim surfaces: pass, with findings F1, F2 and
  F6.** I attacked each one separately:
  - "Consequently B is the same set ... and for odd n also by Syr-orbits"
    holds, because the Syr values are the odd T-values and 1 is odd.
  - "in particular min B > V": see F6.
  - "equivalently, unbounded" holds on every orbit, not only on B.
  - "B is nonempty iff S_V is nonempty" holds; one direction uses the floor.
  - "B is the union over S_V of PredTree" holds.
  - The proof's Remarks 2 and 3: see F1.
- **Carry hypotheses actually used: pass.** The floor is the only external
  hypothesis. The statement carries it in the definition of V, labeled as a
  literature input.
- **A composition inherits its unproved premises: pass.** No ledger premise is
  consumed. The one external input is Barina's report, and the statement
  exposes it. The report's computation is not re-run in the tree; the library
  card records no computation audit. So (b) and the V-clauses are only as
  strong as that report, and the statement makes this visible.
- **Reproducibility notes are claims: pass, with finding F5.** I ran
  `python3 .../evidence/main.py` with the repository `.venv`, in both the
  default and `--quick` modes. Both runs printed "ALL CHECKS PASS (10 checks)"
  and exited 0. The "2004" seed count and the "13498 bad elements" line agree
  with the code. The default run took about 1.3 s against the docstring's
  "~1.5 s".
- **Verifier quotations are claims: not applicable to this reviewer.** The
  subject excludes the card's standing text, and the grader checks this item.
- **Verdict words spelled in full: pass.** This report writes
  refutation-failed in full.
- **Certified-bracket functions fail loudly: pass.** There are no brackets. The
  orbit helper returns `None` at its step cap, and every caller treats `None`
  as a failure. The cousin resolution flags cap exhaustion as a failing check.
- **A harness leg with no failing input is decoration: pass, with finding
  F5.** Each of the author's legs has an input that would fail it:
  - Legs (0)(i)/(ii) and (0)(iii): a wrong interleaving.
  - The Syr leg: a wrong Syr step.
  - The trivial-cycle legs: a wrong map value at 1, 2 or 4.
  - The (b) consistency leg: an n <= N that does not reach 1 within the cap.
  - The cousin resolution leg: a cap exhaustion on the cousin.
  - The inhabited leg: 5 or 17 not bad.
  - The closure leg: a flag that changes along an orbit.
  - The structure leg: a cycle through 1, or a dip below the minimum.

  The minima conjunct inside the (0)(iii) leg cannot fail on its own (F5). Each
  of my own legs has a caught mutant in `mutants.py`.

- **A gate that reads caches instead of re-running is defective: pass.** Both
  programs recompute everything and read no cached output.
- **2-adic conjugacy misuse (Collatz-specific): not applicable.** No 2-adic or
  shift-space argument appears.
- **Neighboring disciplines.** No statistical inference is made, so correlated
  samples do not arise. For coverage matching under the evidence contract: the
  evidence checks only finite consequences and says so. The exception is
  Remark 3's "machine-checked" sentence (F1).

## (c) Weakest steps, re-derived

1. **The floor: every n <= 2^68 reaches 1 under C.**
   - Source. Barina, Section 5 (file pages 6-7), reports that the project
     verified the conjecture for all numbers below 2^68. It used Algorithm 1,
     which iterates T (through the T_1 trick) until a value drops below the
     start n_0.
   - Transcription. I transcribed Algorithm 1 and checked that every loop
     checkpoint equals T^s(n_0), where s is the running sum of alpha + beta. So
     a terminating run exhibits a genuine T-value below n_0. By (0)(i) that
     value is also a C-value.
   - Strong induction. n = 1 reaches 1 at index 0. For 2 <= n < 2^68, a
     descent to some n' < n gives reaching 1 from n' by the induction
     hypothesis.
   - Sieve. The Section 4 sieve also discards numbers that "join the path of a
     lower number in k steps" (p. 5), which is not a descent. But suppose
     T^k(n) = T^k(n') with n' < n. T^k(n') lies on the orbit of n', which
     reaches 1: either T^k(n') is on the cycle {1, 2}, or 1 occurs after it. So
     n reaches 1 too.
   - Base case. Algorithm 1 never terminates at n_0 = 1, because one pass
     returns 1. So 1 must be the separate base case, which it trivially is.
   - Endpoint. 2^68 halves to 1 in 68 steps.

   The chain closes. What remains is trust in the reported computation, which
   the statement labels.
2. **(d): the predecessor-tree converse.** Let m be in S_V and C^j(n) = m.
   - From index j on, the orbit of n is the orbit of m.
   - S_V lies in B. Here m > V >= 2. If m's C-orbit met 1, then by (0)(ii) its
     T-orbit would too, at some index k >= 1 since m != 1. That would give
     T^k(m) = 1 < m, so sigma_T(m) would be finite. So the tail from index j
     never meets 1.
   - Suppose C^i(n) = 1 for some i < j. Then m is on the orbit of 1, which is
     {1, 4, 2}, so m <= 4 < V, a contradiction. Hence n is in B.

   The guard m > V is necessary: sigma_T(1) = sigma_C(1) = infinity, and 1 is
   not in B. On two cousins I ran the same argument with the guard m >= 2:
   3n-1, whose trivial cycle is {1, 2}, and 3n+5, whose trivial cycle is
   {1, 8, 4, 2}. In both, the bad set agrees exactly with the union of
   predecessor trees for all n <= 3000 (`check.py` leg 4).
3. **(0)(iii): the dip bridge.** The statement does not define "dips".
   - Reading with index k >= 0. A C-value v <= x is either a T-value, or
     v = 3m + 1 with m the preceding odd T-value and m < v <= x.
   - Reading with index k >= 1. The proof's witness m may be n itself, at
     index 0. The T-successor (3m + 1)/2 then serves: it is less than v, so at
     most x, and its T-index is at least 1.

   So both readings hold, but the proof writes out only the first (F2).
   `check.py` leg 1 compares the minima of directly generated C- and T-prefixes
   under both readings. It runs for n <= 4000 and for 104 seeds of 68 to 200
   bits, on 3n+1 and on 3n-1.

## (d) Strongest attack

The strongest attack targeted part (b). It is the only input that is not
elementary, and it is where the library card itself flags gaps: the strict
range below 2^68, the descent semantics, and the inclusive endpoint. The
attack tried to break the chain from "Barina reports verification below 2^68"
to "every n <= 2^68 reaches 1 under C" at five points:

- **Semantics.** Descent (glide) is weaker than reaching 1 at a single start.
  Strong induction repairs this, provided every n in [2, 2^68) is covered.
- **Sieve.** The sieve certifies the numbers it removes by descent or by
  joining a smaller start's path, not by an observed descent. Joining still
  supports the induction (step 1 of section (c)).
- **Base case.** Algorithm 1 loops forever on n_0 = 1, so descent semantics
  cannot cover 1. The base case is trivial: C^0(1) = 1.
- **Map.** Barina computes T-iterates, but the floor is about C. Bridge (0)(i)
  makes every T-descent a C-descent, and (0)(ii) transfers reaching 1.
- **Endpoint.** 2^68 is outside the strict range, and it reaches 1 by halving.

Each point closes, so the attack fails. The only thing left is the reliability
of the external computation, which the statement exposes as a literature
input.

I also tried the following attacks. All of them failed:

- A counterexample to (0)(i)-(iii) on 3n+1 or on 3n-1. None was found
  (`check.py` leg 1, both dip readings). The seeds included 2^68 +/- 1,
  2^71 - 1 and random 200-bit values.
- Syr values against odd T-values. They are equal, in order (leg 2).
- sigma_T(1) = infinity as a counterexample to "S_V is inside B". The guard
  m > V excludes it.
- An n whose orbit meets 1 before it reaches a root of S_V. That forces the
  root into {1, 2, 4}.
- A B_div orbit with no minimum. The minimum exists by well-ordering of the
  positive integers.
- "Pairwise distinct iff unbounded". This holds on every orbit.
- A B_cyc cycle that leaves B. Its values are orbit values of a B-element, so
  they are in B by (a).
- The V-free skeleton of (a), (c) and (d) on the 3n-1 and 3n+5 cousins, whose
  bad sets are inhabited (2002 and 2565 bad starts below 3000). Forward
  closure, the cycle structure, the root properties and the predecessor-tree
  identity all hold exactly (leg 4).

## (e) Dependencies

I derived the consumed list again from the frozen bytes. The statement and the
proof cite no ledger row: no `L<id>` appears in either. The consumed inputs are
these:

- The Barina 2020 report. It is a library source, cited in the statement as a
  literature input, and it is not a ledger row.
- Terras 1976 and Everett 1977, in Remark 1 only. No part of (0)-(d) consumes
  them.

This agrees with the commissioner's list ("none"), and no consumed row is
omitted.

Standing read at filing (2026-10-07): there are no premise rows, so (e) is met
vacuously, and no row in `wiki/standing.md` was consulted. The literature floor
is an exposed, labeled input of the statement. Its computation is not
re-verified in the tree, so part (b) and the V-clauses of (c) and (d) hold
relative to it.

## Findings

None of these refutes the statement or breaks the proof. Each is an editorial
or harness defect. The integrator may fix them outside the `statement:` field.
F2, F3, F4 and F6 sit in the statement itself, so editing them would start a
new frozen subject.

- **F1 (proof Remarks 2 and 3, overstatement).**
  - Remark 3 says parts (a), (c) and (d) "hold verbatim for any Collatz-like
    map", and that "the full structure theory of those parts is inhabited and
    machine-checked in the evidence".
  - The V-clauses do not transfer. In (c) this is "entirely > V". In (d) it is
    "m > V", the set S_V, and the step "m <= 4 <= V". They rest on (b) and on
    the trivial cycle {1, 4, 2}. On 3n-1 no floor exists. Witness:
    5 -> 14 -> 7 -> 20 -> 10 -> 5 never meets 1.
  - "Machine-checked" overstates. The author's evidence checks no B_div
    element, no S_V set and no predecessor-tree identity, and it classifies
    only cycle members within range. The V-free skeleton does hold on the
    cousins (`check.py` leg 4).
  - Remark 2's "enters exactly once, in (b)" is true only of direct use,
    because (c) and (d) consume (b).
- **F2 (statement (0)(iii), undefined term).** "dips <= x" is not defined.
  Both readings, k >= 0 and k >= 1, are true, but the proof covers only the
  first. Suggested repair: define it as "some orbit value, index 0 included, is
  <= x", or add the successor step.
- **F3 (statement (c), wording).** "eventually periodic with least period a
  nontrivial C-cycle" uses "period" for a cycle, but a period is a number. The
  intended reading is "whose periodic part is a nontrivial C-cycle".
- **F4 (statement floor gloss, source fidelity).** The gloss "reports
  convergence ... under descent semantics, which gives reaching 1 ... by strong
  induction" leaves out two facts the induction needs:
  - the sieve's "join the path of a lower number" certificates (p. 5), which
    are not descents but still support the induction;
  - the base case n = 1, where Algorithm 1 cannot terminate.

  Both close (section (c), step 1). The page citation (pp. 6-7) is correct.

- **F5 (evidence harness).**
  - In `prefix_dip_bridge`, the conjunct `min(expected) == min(t_values)`
    follows from how `expected` is built, since each inserted 3m + 1 exceeds
    m. It cannot fail unless the interleaving conjunct also fails. So the real
    content of the "(0)(iii) ... non-vacuous dip bridge" leg is the
    interleaving equality, which does imply the dip bridge.
  - The 3n+1 half of the forward-closure leg is vacuous in range, because
    every flag is true there; its "sample" label concedes this. The cousin half
    carries the check.
- **F6 (statement (b), extremum over a possibly empty set).** "in particular
  min B > V = 2^68" makes sense only as "every element of B exceeds V", or with
  the minimum of the empty set read as infinity. Read literally, it would
  assert that B is nonempty, which nothing proves. The words "in particular"
  make the intended reading clear, so this is a wording problem, not an error.

## Verdict

**refutation-failed.** Every part of the frozen statement survived the attacks
above.

- Parts (0) and (a), and the V-free content of (c) and (d), are proved
  unconditionally by elementary arguments, which I re-derived.
- Part (b) and the V-clauses of (c) and (d) are proved relative to the labeled
  literature floor. Its derivation from Barina 2020 (pp. 5-7) closed at every
  link I attacked.
- No ledger premise is consumed.
- The six findings (F1-F6) are editorial or harness defects and do not affect
  the verdict.
