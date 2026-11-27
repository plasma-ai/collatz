---
name: theory/g2_divergence/div/L329_inblock_dwell_rigidity/evidence/verify/refutation_review_2/report
title: Refutation review of L329 (in-block dwell rigidity)
desc: |
  Refutation-charge whole-claim review of L329 as frozen at
  2026-11-11T00:27:37Z, by a fresh-context session (Claude Opus 5.5):
  restatement, checklist verdicts, three re-derived weakest steps, exact
  global dwell counts by a backward 3-adic word route to j = 80 (and 200),
  and seven runnable exact-arithmetic legs; verdict refutation-failed;
  nine findings, none breaking a statement clause or a proof step.
tags: []
sources: []
created: 2026-11-11T02:55:00Z
updated: 2026-11-11T02:55:00Z
---

# Refutation review of L329 (in-block dwell rigidity)

## Subject

**Reviewer.** The reviewer: a fresh-context reviewer under a refutation charge (model: Claude Opus 5.5), with no part in writing the claim, its proof, its evidence or its extraction, and no sight of any earlier review, report, grade or verification leg for this claim.

**Frozen subject.** The following repository-relative paths, as they stood at the freeze on 2026-11-11 at 00:27:37Z (UTC):

- `wiki/theory/g2_divergence/div/L329_inblock_dwell_rigidity/_index.md` (the `statement:` field and the scope paragraph "What this claim does NOT assert."; the other card fields and sections were cut);
- `wiki/theory/g2_divergence/div/L329_inblock_dwell_rigidity/_proof.md`;
- `wiki/theory/g2_divergence/div/L329_inblock_dwell_rigidity/evidence/_index.md` (without its one line about `evidence/verify/`);
- `wiki/theory/g2_divergence/div/L329_inblock_dwell_rigidity/evidence/main.py`;
- the code inputs `tools/core/harness.py`, `tools/core/maps.py` and `tools/core/dyadic.py`;
- the cited rows: the `statement:` fields of `wiki/theory/g2_divergence/div/L325_divclose_equivalence_package/_index.md` and `wiki/theory/wall/strips/L320_pinch_width_classification/_index.md`, and their two rows of `wiki/standing.md`.

**Date of examination.** 2026-11-11 (UTC), after the freeze time above. The live ledger rows in part (e) were read at 01:32:39Z.

**Scope and convention.** The whole claim: every clause (a) to (f) of the statement with its consequence sentences, the GUARD, the scope paragraph, the proof, and the evidence's statements about what it checks and how to rerun it. The convention is the statement's own `Setting:` sentences and closing bracket: T(x) = (3x+1)/2 for odd x and x/2 for even x; odd points in Syracuse form x -> (3x+1)/2^v with v = v_2(3x+1); blocks B_j = [2^j, 2^{j+1}) for j >= 2; runs, dwell and internal words as defined there.

**Independent reasoning and code.** The reasoning is in parts (a) to (e) below. Seven runnable legs and one data asset sit in this folder; `_index.md` lists each with its rerun line. Every leg uses only the Python standard library, exact integers or `Fraction`s on every verdict path, exits nonzero on failure, and imports nothing from the subject. Rerun any leg with `python3 <leg>.py` from this folder; leg 5 takes the path of the author's `main.py` as an argument.

## Independence

- **Separation from authorship.** Fresh context. The reviewer had no contact with the author, the preparer, the grader or any other reviewer, and received no mathematical guidance beyond the assignment.
- **Material allowed and read.** The assignment file; every file under the extraction (the ten files listed in its manifest, and the manifest); and the preparer's import shim `runner/tools/__init__.py`, read before use (it only appends the extracted `tools/` folder to the package path and re-exports `Checker`, `evidence_parser` and `syr_step`). Nothing else.
- **Repository access.** Only the two commands of the assignment's section 6, run once to read the live rows of L320 and L325. The commissioning message also allowed `git show` reads of the pinned revision; the reviewer did not use them and followed the assignment's narrower rule.
- **The subject stayed frozen.** The reviewer recomputed the git blob id of each of the five verbatim files; all five match the manifest. The five excerpts have exactly their listed sizes. The reviewer did not modify the extraction or the shim.
- **Exposure.** No web access and no searches. No other review folder and no `prep/` folder was opened. The session's standing environment instructions were in context: organization-wide coding and writing conventions and tool notes, with no mathematical content and nothing about this claim. Nothing else outside the read set reached the reviewer.
- **Evidence rerun.** The evidence index's verbatim rerun line (`uv run --no-sync python ... --quick` from the repository root) was not run, because it needs a repository checkout, which is outside the read set. The reviewer ran `main.py` unmodified through the shim instead, and leg 5 does so from a path argument so that the grader can run it from the repository root.

## (a) Restatement

Setting. T is the shortcut Collatz map on the positive integers. The odd values of a positive T-orbit form its Syracuse sequence, with step x -> (3x+1)/2^v and v = v_2(3x+1). For j >= 2, B_j is the dyadic block [2^j, 2^{j+1}). The odd values in B_0 and B_1 (only 1 and 3 exist) are set aside. Take an orbit whose values are pairwise distinct; per the proof, this covers divergent orbits and pre-1 segments of convergent ones. A j-run is a maximal stretch of consecutive odd points all lying in B_j. Its dwell L >= 1 is how many odd points it has. Its internal word lists the L - 1 valuations v of the steps between them.

(a) Let b_j = floor((2^{j+2} - 2)/3) and let x be odd in B_j. Then (3x+1)/2 lies in B_j if x <= b_j, and in B_{j+1} otherwise. (3x+1)/4 lies in B_j if x > b_j, and in B_{j-1} otherwise. For every v >= 3, (3x+1)/2^v is below 2^j. The two in-block conditions are exact complements for both parities of j. So an in-block step has letter 1 when x <= b_j and letter 2 when x > b_j.

(b) No internal word contains 11 or 222. With m = L - 1 letters, the number of 1s is at most ceil(m/2) and the number of 2s, b, is at most ceil(2m/3). The v-sum E = m + b satisfies E_min(L) := m + floor(m/2) <= E <= m + ceil(2m/3). The run's internal T-length is exactly E.

(c) Lemma T: for every N >= 1, sending x mod 2^N to its first N T-parities is a bijection from Z/2^N onto {0,1}^N. Hence two run entries in the same B_j whose internal words share a prefix of length m agree mod 2^{E(prefix)}. Let W(m) be the number of words of length m over {1,2} with no 11 and no 222. Then W(0..7) = 1, 2, 3, 4, 5, 7, 9, 12, W(m) = W(m-2) + W(m-3) for m >= 4, and W(m) <= 2 (4/3)^m. Every distinct-values orbit satisfies, for every j >= 2 and every L >= 2, R_j(L) := #{j-runs with dwell >= L} <= W(L-1) max(1, 2^{j+1-E_min(L)}).

(d) Whenever E_min(L) <= j + 1, R_j(L) <= 2^{j+5/2} q^{L-1} with q = (4/3) 2^{-3/2} = sqrt2/3, certified by q^2 = 2/9 < 1/4. Let L*(j) = min{L : E_min(L) >= j+1}. For every j, with the same constant for all j, 2^{-j} times the total dwell of the j-runs with L_0 <= dwell < L*(j) is at most delta(L_0) := 2^{5/2} (L_0+1) q^{L_0-1}. Here L_0 is a dwell threshold; the statement does not give its range (finding F5). Instances: delta(10) < 8/100, delta(15) < 1/400 and delta(20) < 1/10000. The bound is per block; summing it over blocks bounds nothing.

(e) A hover run is a j-run with dwell >= L*(j). Its word's pin exceeds the block width, so its entry is the only integer in B_j in that word's residue class. Per orbit, the number H_j of hover runs in B_j is at most W(L*(j) - 1), which is below 6 2^{(7/25)(j+1)} (certificate 2^79 < 3^50). Against the block's capacity this is a fraction of order 2^{-(18/25) j}. The dwell of a single hover run is not bounded.

(f) For every j, there are arbitrarily long in-block letter words whose set of real starting points is a nonempty interval. The letter sequence is the corridor coding of the circle map t -> t + (log2 3 - 1) + log2(1 + 2^{-(j+t)}/3) mod 1, where t = log2 x - j. That map is the rotation by log2 3 - 1 plus a positive per-step correction of at most log2(1 + 2^{-j}/3), so the coding is not an exact rotation coding. So no absolute dwell cap holds at the level of words. A bounded-dwell result must come from integer realizability, which is what (c) counts.

GUARD. Strip-language results for full T-orbits with strip width below log2 3 (the L320 lane) do not cap odd-point block dwells. The odd-only corridor sits at width exactly log2 3, the boundary stratum, where infinite words exist at every phase. Nothing in L329 consumes L320.

Scope paragraph. L329 gives no summable bound, no cap on a single dwell, and no statement about which words integers realize. The exhaustive census (maximum dwell 8, 8, 9, 10, 11 at j = 12..16, against L*(j) = 10, 11, 11, 12, 13, never reaching L*(j) in range) is a fence datum, not evidence of a cap.

## (b) Checklist verdicts

Canonical failure modes:

- **"Almost all" upgraded to "all".** Not committed. No statement in the claim is an almost-all statement. Clauses (c) to (e) are bounds proved for every distinct-values orbit and every j.
- **Induction that presupposes termination.** Not committed. The three inductions run on natural-number parameters with base cases: Lemma T on N, the W bound on m, and the greedy fence on M. Runs are finite because B_j is finite and the values are distinct; nothing assumes it.
- **Probabilistic or averaging heuristics as proofs.** Not committed. The "rarity" phrase of (e) and the irrationality remark in the proof of (f) are labeled as description; no step uses them.
- **Circular use of an equivalent statement.** Not committed. Lemma T is proved inline; nothing equivalent to L329 is used.
- **Exceptional sets dropped from density arguments.** Not committed. The mass bound of (d) excludes hover runs on purpose. Clause (e) handles them by count alone, and the claim says their dwell is unbounded. The B_0 and B_1 points (1 and 3) are excluded explicitly and never enter a run. The unstated range of L_0 is a separate hygiene matter (F5).
- **Finite verification cited as more than base-case coverage.** Not committed in the mathematics. Every general statement is proved for all j, m and N, and the census is labeled a fence datum. Two pointers from the proof to evidence checks are wrong (F1). That is a reproducibility defect, not overreach.
- **A relaxed or averaged system standing in for the actual objects.** Not committed. Clause (f) works with real starting points and draws only a word-level conclusion; it explicitly hands integer questions to (c).
- **2-adic conjugacy misuse.** Not committed. Lemma T is used only at the finite level Z/2^N, where it is a true statement about integers. No 2-adic dynamical property is transferred to the integers.

Named patterns:

- **Model-class transport instead of entailment.** Not applicable. No axiom system or certificate class is extended or classified.
- **Uniformity from finitely many instances.** Not committed. delta(L_0) is free of j by algebra valid for every j. The hover cap of (e) is proved for every j through L*(j) - 1 <= (2/3)(j+1) + 2 and 2^79 < 3^50. The evidence's finite ranges (j <= 40) are not cited as proof. Leg 7 also checks the chains up to j = 400 and j = 3000.
- **Extremal claims in the claim's own units.** Checked, no failure. E_min(L) and m + ceil(2m/3) are the exact minimum and maximum of E over admissible words for m <= 20, and ceil(m/2) and ceil(2m/3) are the exact maxima of the letter counts (leg 1). L*(j) is exact. Each delta instance was checked through exact squares, with ratios delta/bound of 0.894, 0.969 and 0.740 (leg 7). q^2 = 2/9 exactly.
- **Consequence sentences are claim surfaces.** Each was attacked on its own: "the continuing letter is forced by position"; "hence a <= ..., b <= ... and the E bracket"; "Consequently ... agree mod 2^{E(prefix)}"; "the two factors give R_j(L) <= ..."; "summed over blocks it bounds nothing"; "so its entry is the unique representative"; "an exponent-gap rarity"; "so not an exact rotation coding"; "so NO absolute dwell cap holds at word level"; "bounded-dwell results must come from integer realizability"; and the GUARD's "do NOT cap" and "nothing in this claim consumes L320". All hold under their natural readings. Findings F6 and F7 record two stronger readings that are false and should be worded out.
- **Carry hypotheses actually used.** The distinct-values hypothesis is carried. The proof of (d) uses L_0 >= 2, to cite (c), but the statement never states L_0's range (F5). The bound holds for every L_0 >= 1, and fails literally at L_0 = -1.
- **A composition inherits its unproved premises.** Not committed. No external clause is consumed (part (e)).
- **Reproducibility notes are claims.** Checked; one sub-item fails. Through the shim, `main.py` exits 0 with 21 checks in `--quick` mode and 22 in full mode. Both runs finish well inside the stated ~0.1 s and ~0.2 s. The full mode reproduces the j = 12..16 census exactly, as the evidence index says. The verbatim `uv run` line could not be run (see Independence). **Failed:** two harness-coverage pointers in `_proof.md` name the wrong evidence checks (F1).
- **Verifier quotations are claims.** Not applicable to this review: the card's standing text is outside the reviewer's subject. The grader makes this check.
- **Verdict words spelled in full.** Complied with.
- **Certified-bracket functions fail loudly.** Not applicable. The evidence has no bracket routine and no capped iteration that could return a cap artifact. Its loops are exact and terminate. Leg 3 raises an error if its word tree goes deeper than 10j + 50.
- **A harness leg with no failing input is decoration.** **Found.** The check "reference orbits: same-word entries pinned mod 2^E_min" has no failing input on its four orbits (F2). The check "q/(1-q) < 1 via 8 < 9" is a constant expression joined to a repeat of the check before it (F3). Every other check fails under a planted mutation (leg 5). The reference-orbit law check is weak but not empty: its worst ratio of count to cap is 1/40, so a cap up to 40 times smaller would also pass.
- **A gate that reads caches instead of rerunning.** Not committed. `main.py` recomputes every quantity and reads nothing from disk.

The two neighboring disciplines:

- **Correlated samples.** The four reference orbits are not independent samples. 26623 joins the orbit of 27 at 182 (61 shared T-values), 82411 and 26623 meet at 638, and all four reach 20. The claim draws no statistical inference from them, so there is nothing to correct; the effective sample is smaller than four orbits.
- **Evidence matched to its coverage.** The checks of `main.py` test what their names say, with the exceptions F1 to F4. The census is exhaustive for j <= 16 and labeled a fence datum. The general clauses rest on the proof, not on the evidence. The reviewer verified the proof directly and covered every clause with independent legs (part (d)).

## (c) Weakest steps, re-derived

**1. The run-count law of (c).** Let w = v_1 ... v_m be a word over {1,2}. An odd x whose first m Syracuse steps have valuations v_1, ..., v_m has T-parities 1 0^{v_1-1} 1 0^{v_2-1} ... 1 0^{v_m-1}, followed by a 1 for the odd point reached. That is a parity string of length E(w) + 1. By Lemma T, all such x lie in one residue class mod 2^{E(w)+1}, which is one bit sharper than the claim needs. The reviewer checked Lemma T's induction: lifts x and x + 2^N have T-images differing by 3 2^{N-1} or 2^{N-1}, hence distinct mod 2^N, hence different tails. Leg 2 confirms it independently for N <= 16 by constructing the inverse x_p = -B A^{-1} mod 2^N. A class mod 2^E meets the 2^j integers of B_j in at most max(1, 2^{j-E}) points, which is at most max(1, 2^{j+1-E}). In a distinct-values orbit, different runs have different entries. Each run with dwell >= L has a length-(L-1) prefix among W(L-1) words, each with E >= E_min(L). Summing gives the law. The argument never uses the orbit except through distinct entries, so it also bounds the global count N_j(L) of all odd x in B_j whose forward dwell is >= L. That count bounds R_j(L) for every orbit at once, and it is what leg 3 tests exactly.

**2. The Abel summation of (d), with the range of L_0.** For L_0 <= k < L*(j), E_min(k) <= j, so the sub-modulus form applies. Write R'(k) for the number of runs with k <= dwell < L*(j). The total dwell is L_0 R'(L_0) + sum_{k > L_0} R'(k). This is at most 2^{j+5/2} q^{L_0-1} (L_0 + q + q^2 + ...), which is at most 2^{j+5/2} q^{L_0-1} (L_0 + 1), because q/(1-q) < 1 exactly when q < 1/2, that is, q^2 = 2/9 < 1/4. The step applies (c) at L = L_0, so it needs L_0 >= 2. At L_0 = 1, R'(1) <= 2^{j-1} < 2^{j+5/2}, and the bound still holds; the proof does not say so. For L_0 <= 0 the condition "L_0 <= dwell" is vacuous, and delta(0) = 12 still holds. delta(-1) = 0, however, so the literal inequality fails at L_0 = -1 for any block with a non-hover run. Leg 7 gives the witness: block 2 of the orbit of 27. The natural domain of a dwell threshold is L_0 >= 1, where the bound holds (F5).

**3. "So not an exact rotation coding" in (f).** In t-coordinates, each odd step adds beta = log2 3 - 1 plus c(x) = log2(1 + 1/(3x)) and subtracts 1 on a wrap (letter 2). Since x < 2^{j+1}, every correction is at least eps_j = log2(1 + 2^{-j-1}/3) > 0. Take n consecutive real in-block steps, with b wraps. Then t_n - t_0 = n beta + C_n - b, where C_n >= n eps_j and |t_n - t_0| < 1. So b > n beta + n eps_j - 1. Coding the exact rotation by beta, with arcs of lengths 1 - beta and beta, gives at most n beta + 1 wraps in n steps. Once n > 2/eps_j the counts differ. So no real letter sequence equals a coding of the rotation by log2 3 - 1, for any j, and the natural reading holds. The proof of (f) establishes the perturbed form of the map, but leaves this last inference implicit; the argument above supplies it. The stronger reading, "not the coding of any rotation", is false. At j = 2 the real map has the exact periodic orbit 23/5 -> 37/5 -> 29/5 -> 23/5 with word 1 2 2. That is the coding of the rotation by 2/3, and leg 4 checks this and four more periodic orbits (j = 3..6) exactly (F6).

## (d) Strongest attack

**The attack.** The attack tried to break the run-count law of (c), the mass bound of (d) and the hover cap of (e) on every odd start, not on sample orbits, by a route structurally different from the author's. Leg 3 never iterates integers forward. It walks the tree of in-block words with letters 1 to 8 allowed, so it does not assume (a). Each node holds the possible m-th odd points as an exact real interval intersected with one residue class mod 2 3^m, a 3-adic parametrization obtained by solving 2^v y' = 3c + 1 (mod 2 3^{m+1}) at each letter. Summing node counts gives N_j(L) exactly. For j <= 18 these counts were cross-checked against a forward brute-force count, for every L.

**Why it failed.** For every j = 2..80 (and j up to 200 in an exploratory run):

- every realized word uses only the letters 1 and 2, with no 11 and no 222;
- N_j(L) <= W(L-1) max(1, 2^{j+1-E_min(L)}) for every L >= 2; the largest ratio is 0.0833, about 1/12;
- the global block mass satisfies 2^{-j} M_j(L_0) <= delta(L_0) for every L_0 = 1..40; the largest ratio is 0.0663;
- no odd start in any block j <= 200 has dwell >= L*(j), so there is no hover point at all;
- the census 8, 8, 9, 10, 11 at j = 12..16 is reproduced exactly.

The proof's chain is valid, and the bounds have slack, which explains the margins. W(m) counts every admissible word, but only about m + 2 words have a nonempty real cylinder in a block. Realized long words have E close to m log2 3, not E_min, which is about 1.5m. In line with this, the maximum dwell grows like j/log2 3 (126 at j = 200), while L*(j) grows like 2j/3 (135 at j = 200). The table is kept in `assets/dwell_census.tsv`.

**Other attacks, and how they ended.**

- *Letter dichotomy and exclusions.* Checked by exact boundary-point algebra for j = 2..400 and by a full sweep for j = 2..14 (leg 1). They hold. At j = 2 the low odd region is empty (b_2 = 4), so letter 1 never occurs in B_2; (a) holds there vacuously on that side. A negative control shows the pattern 22 is realized (j = 8: 481 -> 361 -> 271), so 222 is the first exclusion that bites.
- *W and its recurrence.* Counted by bitmask and by a pair-state transfer count, both different from the author's suffix-state dynamic program (leg 1). The table holds; the recurrence holds for m = 4..300 and fails at m = 3, so the scope "m >= 4" is needed and correct. The bound 3^m W(m) <= 2 4^m holds for m <= 1000.
- *Prefix pinning on integers.* Tested at the sharper modulus 2^{E+1} on 165 prefix classes with two or more entries, j <= 16 (leg 2). It holds, and agreement mod 2^{E+2} fails, so 2^{E+1} is the natural pin.
- *The (d) and (e) algebra in the claim's own units.* Leg 7 checks the geometric form for every sub-modulus (j, L) with j <= 400, the Abel tail exactly, the delta closed forms and instances, the linear bound on L*(j) to j = 20000, and the hover cap to j = 3000. All hold.
- *The range of L_0.* Succeeded only against a literal reading outside the natural domain (F5); not a refutation.
- *Strong readings of (f).* "Not the coding of any rotation" is false (F6). The natural reading is true (part (c), step 3).
- *The GUARD in L320's own coordinates.* An in-block real orbit's T-parity density is below 1/log2 3 (at j = 2 it is 3/5). Its L320 coordinate delta_k = O_k log2 3 - k therefore drifts to minus infinity, and its words are not words of any fixed L320 strip, the width-log2 3 stratum included. The GUARD's conclusion is unaffected: an integer run's delta path spans a width of at least log2 3 minus its small correction drift, never a fixed sub-log2 3 width, so sub-L3 results cannot cap it. Its reason clause is exact only in value coordinates (F7). Leg 4 confirms the value corridor: every T-value of every run lies in [2^j, 3 2^j), and the extremes approach both ends.
- *Evidence surfaces.* These attacks succeeded as documentation and coverage defects (F1 to F4); none touches a mathematical step.

## (e) Dependencies

**Frozen rows** (the extraction's `wiki/standing.md` at the freeze):

```
| L320 | [pinch width classification](theory/wall/strips/L320_pinch_width_classification/_index.md) | wall | proved | 0 |  |
| L325 | [divclose equivalence package](theory/g2_divergence/div/L325_divclose_equivalence_package/_index.md) | g2_divergence | proved | 0 | `Collatz.L325.claim` |
```

**Live rows**, read on the default branch on 2026-11-11 at 01:32:39Z (UTC), exactly as printed:

```
| L320 | [pinch width classification](theory/wall/strips/L320_pinch_width_classification/_index.md) | wall | proved | 0 |  |
| L325 | [divclose equivalence package](theory/g2_divergence/div/L325_divclose_equivalence_package/_index.md) | g2_divergence | proved | 1 | `Collatz.L325.claim` |
```

L320 is unchanged. L325 rose from tier 0 to tier 1. Neither row is marked stale.

**L325: not load-bearing.** Every clause of L329 carries "pairwise distinct values" as an explicit hypothesis. L325 is cited only to say which orbits meet that hypothesis, which matters for applying L329, not for proving it. That fact is elementary anyway: a repeated value makes an orbit eventually periodic, hence bounded. The proof of (e) mentions a block capacity of about 2^j/3, which echoes L325's mod-3 lemma. It is descriptive, and the rarity statement holds equally against the 2^{j-1} odd points of B_j. No step uses the mod-3 lemma or the equivalence package.

**L320: not load-bearing.** It appears only in the GUARD and in the proof's closing remark, as the subject of a negative statement and as terminology ("sub-L3", "width-L3", "phase"). These terms are defined by L320's map convention without relying on its theorems. The GUARD's operative conclusion, that sub-L3 results give no dwell cap, follows from the corridor's width, which this review established independently (leg 4 and the delta-path argument in part (d)). It does not follow from L320's assertions. The descriptive clause "where infinite words exist at every phase" restates L320(c). No step uses it, and at window length exactly 1 it also follows from a one-line argument: every point has a representative in a closed window of length 1, reachable with a nonnegative even-run length.

**Lemma T** is proved inline. The reviewer checked the proof and confirmed it by a different route (leg 2).

**Both readings.** Under the frozen rows and under the live rows, no ledger row is consumed as a premise. Part (e) is satisfied under both, and the rise of L325 to tier 1 changes no step. No consumed row outside the assignment's list was found.

## Findings to file

None of these breaks a mathematical step. Each is a defect in a claim surface that the integrator should correct.

- **F1. Wrong evidence pointers in the proof (reproducibility note refuted).** `_proof.md` line 174 says "Exact rational instances (evidence check 6)", and line 197 says "the integer certificate 2^79 < 3^50 (evidence check 7)". In `evidence/main.py`'s own numbering (docstring items and section comments, the same numbering the scope paragraph's "evidence check 10" uses correctly), check 6 is the run-count law on reference orbits, check 7 holds the delta certificates, and check 8 holds 2^79 < 3^50. Both pointers are off by one; they should read 7 and 8. The certificates themselves are complete inline (1408 100 < 8 3^9, 2048^2 32 400^2 < 3^28, 86016 10^4 < 3^19, 2^79 < 3^50) and pass in leg 7.
- **F2. A decoration leg in the evidence.** The `main.py` check "reference orbits: same-word entries pinned mod 2^E_min" has no failing input on its four orbits. Every same-block, same-word class with two or more entries has dwell 1 or 2, where the modulus 2^{E_min} is 1 or 2, so any odd entries pass. Witnesses: leg 6 finds 37 such classes, none with modulus >= 4. In leg 5, multiplying the modulus by 2^30 on every word of length >= 2 still passes. The property itself is proved by Lemma T and tested at scale by leg 2. A sampled replacement should test prefix classes over whole blocks.
- **F3. A constant check.** "q/(1-q) < 1 via 8 < 9" evaluates `8 < 9 and q_squared < Fraction(1, 4)`. It never computes q/(1-q), and it passes or fails exactly with the q^2 check before it. The fact it names is true (leg 7).
- **F4. Evidence text.** The `main.py` docstring item 7 reads "140800 < 8 3^9 100 /100 form", which is garbled; the code correctly tests 140800 < 8 3^9. The `values` set built for the reference orbits (`main.py` lines 216 and 225) is never tested; the orbits are in fact distinct-valued (leg 6).
- **F5. Unstated range of L_0 in (d).** delta(-1) = 0. In the orbit of 27, block 2 holds the dwell-1 run {5}, with L*(2) = 3, so the block mass is 1/4 > delta(-1). The literal inequality fails at L_0 = -1. It holds for every L_0 >= 1 (leg 3 tests L_0 = 1..40). Suggested repair: "for every integer L_0 >= 1". The proof should note the trivial case L_0 = 1, since (c) is stated for L >= 2.
- **F6. A false strong reading of (f).** The phrase "so not an exact rotation coding" is true when it means the rotation by log2 3 - 1 (part (c), step 3). It is false when read as "not the coding of any rotation": at j = 2 the periodic orbit 23/5 -> 37/5 -> 29/5 codes the rotation by 2/3. Suggested wording: "not the coding of the rotation by log2 3 - 1: the wrap frequency exceeds log2 3 - 1 by at least log2(1 + 2^{-j-1}/3)". The proof should add that one-line wrap-count argument.
- **F7. The GUARD's reason clause is exact only in value coordinates.** The T-values of a run fill [2^j, 3 2^j), so the corridor has width exactly log2 3 and window length exactly 1. In L320's own coordinate (delta_k without the +1 corrections), however, in-block words drift downward and are not words of the width-log2 3 stratum. Example: the j = 2 periodic orbit has T-parity density 3/5 < 1/log2 3. The conclusion stands; the wording should say "width exactly log2 3 in value coordinates". Also, the proof's remark writes "log2-width-B strips ... window B - (log2 3 - 1)", using B for the full width, while L320's statement uses B for the half-width (width = 2B).
- **F8. "Exceptional prefix" (cosmetic).** The wording is right for divergent orbits, which never visit 1 or 3, and for pre-1 segments that stop before 1, where 3 can only be the first odd point. A segment that includes its final 1 has that 1 as an exceptional suffix instead.
- **F9. The fence datum outside its range (informational).** "Tracks L*(j) from just below" holds for j = 12..16, as stated. Beyond that range the gap grows: at j = 200 the maximum dwell is 126 against L*(j) = 135. The scope paragraph qualifies the datum with "in range", so nothing is refuted.

## Verdict

**refutation-failed**

Every clause of the frozen statement, its consequence sentences under their natural readings, and its GUARD survived the attacks above. The proof's mathematics is sound. Its only gaps are trivially filled: the case L_0 = 1, and the wrap-count step behind "not an exact rotation coding". Findings F1 to F4 are defects in the evidence and the proof's pointers to it, which the integrator should correct. Findings F5 to F7 ask for wording that rules out readings the claim does not intend.
