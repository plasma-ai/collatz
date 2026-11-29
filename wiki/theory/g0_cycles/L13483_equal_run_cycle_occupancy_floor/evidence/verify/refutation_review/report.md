---
name: theory/g0_cycles/L13483_equal_run_cycle_occupancy_floor/evidence/verify/refutation_review/report
title: "Refutation review of claim L13483: equal-run cycle occupancy floor"
desc: |
  Refutation-charge whole-claim review of L13483 (equal-run cycle occupancy
  floor), examined 2026-11-29 by a fresh-context reviewer (Claude Opus 5.5),
  not the author. Attacks: the cap on the forward walk, the boundary cases,
  transport to the maps 3x+q, and two independent searches. Six findings,
  all on the evidence's account of its coverage and on wording, none in the
  statement field or the proof's steps. Verdict: refutation-failed.
tags: []
sources: []
created: 2026-11-29T08:20:00Z
updated: 2026-11-29T08:20:00Z
---

# Refutation review of claim L13483: equal-run cycle occupancy floor

***

## Subject

- **Reviewer role.** A fresh-context reviewer, not the author, given only this assignment. Model: Claude Opus 5.5. I had no part in writing the claim, its proof or its evidence.
- **Claim reviewed.** L13483, the equal-run cycle occupancy floor: the `statement:` field and the card's Statement section.
- **Frozen subject.** Frozen 2026-11-29 at 07:20:36Z. Repository-relative paths:
  - `wiki/theory/g0_cycles/L13483_equal_run_cycle_occupancy_floor/_index.md`: its `statement:` field and Statement section only.
  - `wiki/theory/g0_cycles/L13483_equal_run_cycle_occupancy_floor/_proof.md`
  - `wiki/theory/g0_cycles/L13483_equal_run_cycle_occupancy_floor/evidence/_index.md`
  - `wiki/theory/g0_cycles/L13483_equal_run_cycle_occupancy_floor/evidence/main.py`
- **Convention.** `[map: T]`: `T(x) = x/2` for even x and `T(x) = (3x+1)/2` for odd x, on the positive integers. `log2` is the logarithm to base 2.
- **Independent reasoning.**
  - A line-by-line re-derivation of every step of the proof (parts (c) and (d)).
  - Three programs, filed beside this report under `wiki/theory/g0_cycles/L13483_equal_run_cycle_occupancy_floor/evidence/verify/refutation_review/`: `indep_census.py`, `map_search.py` and `aux_checks.py`. The last two import `indep_census.py`, so the three must stay in one folder.
  - Rerun from the repository root with `nice -n 19 uv run --no-sync python <that folder>/<file>`. Each needs python-flint and exits 0 when every check passes. Runtimes here: about 4 s, 3 s and 23 s.

## Independence

- **Separation from authorship.** My whole context was the assignment, `contract.md` and the frozen extraction in `subject/`. I had no communication with the author or with any other reviewer. I used no subagents.
- **Material read.** Exactly six files: `assignment.md`, `contract.md`, `subject/statement.md`, `subject/_proof.md`, `subject/evidence/_index.md` and `subject/evidence/main.py`. I opened nothing else on the machine.
- **Material run.**
  - The frozen evidence, from the checkout named in the commissioning message (said to stand at the frozen revision), with and without `--quick`, using the exact commands given. I did not open the checkout's files. That run imports the repository's `tools` module (`Checker`, `evidence_parser`), which I did not read.
  - My own three programs, written in and run from my scratch folder, one at a time, at `nice -n 19`, with the checkout's interpreter.
- **Did the frozen subject stay unchanged?** What I read is the extraction built for me. I could not compare it byte for byte with the checkout, because opening checkout files was not permitted. The checkout's run printed what the extracted `main.py` would print: the same check labels, 9 checks, 71293 and 3619 words, and a control count of 16640 and 2043. My independent route reproduces 71293 and 16640.
- **Excluded exposure.** No web access and no search. I read no other claim. The harness automatically showed an org-wide agent-instruction file containing workflow and writing-style guidance. It says nothing about this claim, and I used nothing in it for the mathematics.

---

## (a) Restatement

Fix an integer k ≥ 2. Put lam = ⌊k log2 3⌋, l = lam − k and eps = k log2 3 − lam. Then 0 < eps < 1, l ≥ 1 and 3^k = 2^(lam+eps).

**Hypothesis.** A cycle of T lies in the positive integers. Over one least period, read from a suitable starting element, its parity sequence is a concatenation of m blocks. Each block is k odd steps followed by either l or l+1 even steps. The order of the two block types is arbitrary, and m ≥ 1 is unrestricted.

**Notation.** Let x_0, …, x_(m−1) be the first elements of the blocks (the circuit starts). Each has the form x_i = 2^k a_i − 1 with a_i odd. Put a_min = min a_i. The least element of the cycle is x_min = 2^k a_min − 1.

**Conclusion.** For every integer j with 1 ≤ j ≤ k and 2^j < m:

- (I) log2(a_min + 1) > j·lam − eps(1 − eps)(2^j + 1);
- (II) log2(x_min + 1) > k − 1 + j·lam − (2^j + 1)/4.

**Card consequence (Statement section).** If m > 8·lam and k ≥ 6, the j with 4·lam ≤ 2^j < 8·lam is admissible. It gives log2(x_min + 1) > lam(log2 lam + 1) + k − 5/4, "about 1.585 k (log2 k + 1.7) bits".

**Scope.** The claim is conditional. It asserts nothing about whether such a cycle exists, and none is known.

## (b) Checklist verdicts

### Canonical failure modes

| Item | Verdict |
|---|---|
| "almost all" quietly upgraded to "all" | **Inapplicable.** No density or almost-all statement appears. |
| Induction that presupposes termination | **Pass.** The inductions run over j (Lemma 1) and t (Lemma 3) and are finite. The cycle is a hypothesis; no orbit is assumed to terminate. |
| Probabilistic or averaging heuristics presented as proofs | **Pass.** The heuristic phrasing in §5 ("about s/(eps(1−eps)) of them") is a gloss. No step of §§1–4 relies on it. |
| Circular use of a statement equivalent to the claim | **Pass.** |
| Exceptional sets dropped from density arguments | **Inapplicable.** |
| Finite verification cited as more than base-case coverage | **Pass for the statement and the proof.** The proof cites no computation, and the evidence page says it does not prove the claim. The evidence page does overstate what its own legs exercise; that is recorded under the decoration pattern (F1–F3). |
| Convergence of a relaxed or averaged system standing in for the actual objects | **Pass.** The 3x+q maps serve only as test material for the steps, and are labelled as such. The proof is about integer T-cycles directly. |
| Repository addition: 2-adic conjugacy misuse | **Pass.** Lemma 1's 2-adic congruence is applied only to actual integers a_i in [0, 2^(j·lam)), where congruence forces equality. Nothing is transferred from the shift to the integers. |

### Named patterns

| Pattern | Verdict |
|---|---|
| Model-class transport | **Inapplicable.** No axiom systems or certificate classes are involved. |
| Uniformity from finitely many instances | **Pass.** Every constant is explicit in k and j. Uniformity in m and in the gap order is proved, not sampled. |
| Extremal claims in the claim's own units | **Pass for the claim; F3 for the evidence.** The claim makes no sharpness assertion. The Size-of-bound step uses min over u in [4, 8] of (log2 u − u/4) = 1. I audited it exactly: D(k) ≥ 0 for k = 5..3000 with certified arithmetic, and equality is attained at k = 41, 81 and 162, where lam is a power of 2, so the proof's "≥" is right. Inequality (I) was evaluated in its own units on every census instance. The evidence's control sentence is a sharpness statement about Lemma 1's exponent, and it fails as a general statement (F3). |
| Consequence sentences are claim surfaces | **Statement field: all pass.** **Statement section: pass, except** the "about" sentence is imprecise (F6). **Proof §5:** one sentence holds only vacuously (F1). **Evidence page:** two loose sentences (F4, F5). Each sentence is listed in the audit after this table. |
| Carry hypotheses actually used | **Pass.** Every hypothesis used is in the statement: positivity (a_i ≥ 1), one least period (distinct a_i), k ≥ 2 (so l ≥ 1, used in the backward walk), j ≤ k (cap step) and 2^j < m (window step). |
| A composition inherits its unproved premises | **Inapplicable.** No component claim is consumed. The elementary facts used are proved inline: k log2 3 is irrational, 3 is a unit modulo 2^M, a concavity, and 3^5 < 2^8. |
| Reproducibility notes are claims | **Numbers: pass. Coverage statements: F1–F3.** Full run: 9 checks pass, 71293 words, control 16640, q = 1 count 0, exit 0, 5.45 s (stated "about 10 s"). Quick run: 3619 words, 0.29 s (stated "under a second"). My route reproduces 71293 and 16640. Not stated on the evidence page: the census levels are capped at j ≤ min(m, 6), and the 71293 words are 6031 distinct cycles, each counted once per rotation. |
| Verifier quotations are claims | **Inapplicable.** The subject quotes no verifier, and card standing is excluded. |
| Verdict words spelled in full | **Complied.** |
| Certified-bracket functions fail loudly | **Inapplicable to the author's code**, which uses exact integers only. My code raises `Undecided` when the precision cap runs out, and resolves the exact-zero cases by exact rational arithmetic. I hand-derived one instance (below) and it agrees with the code. |
| A harness leg with no failing input is decoration | **FAIL for two evidence legs, the count and Lemma 2 (F1, F2).** Inputs that would make each leg fail: the recurrence-against-T leg fails if lam, l or C were off by one; the recurrence-with-q leg fails on a misaligned rotation; the distinctness leg fails on a non-primitive word; the address leg fails with a wrong exponent (it already fails at M+2 for k = 2, 3); the walk leg fails with 2^(−eps) in place of 2^(1−eps). The count and Lemma 2 legs have no failing input anywhere in the census. The control would fail on a census of k ≥ 4 only (F3). |
| A gate that reads caches instead of re-running | **Pass.** `main.py` regenerates everything it checks, and its runtime is consistent with that. I did not open `tools`. |

**Hand-derived instance.** Take k = 2 and gap word 001, so q = 59.

- The orbit is 217 → 355 → 562 → 281 → 451 → 706 → 353 → 559 → 868 → 434 → 217, with parity 11 0 11 0 11 00.
- The circuit starts give a = (69, 85, 103), all odd.
- The recurrence (R) with q holds at each circuit: 8·85 = 9·69 + 59; 8·103 = 9·85 + 59; 16·69 = 9·103 + 177.
- delta = 2^10 − 3^6 = 295 = 5·59.
- At j = 1, 2^(j·lam) = 8, far below a_min = 69. This instance already shows why the count is never exercised (F1).

**Two neighbouring disciplines.** Correlated samples: no statistical inference is drawn, so it is inapplicable; per-word totals are m-fold copies of per-cycle totals. Coverage under the evidence contract: F1–F3.

### Audit of each consequence sentence

- **"so that 0 < eps < 1 and l ≥ 1"; "3^k = 2^(lam+eps)".** True. 3^k ≠ 2^n, so k log2 3 is not an integer. l = ⌊k(log2 3 − 1)⌋ ≥ ⌊1.17⌋ = 1 for k ≥ 2.
- **"Its circuit starts are x_i = 2^k a_i − 1 with a_i odd".** True. The odd run starting at x has length exactly v2(x + 1).
- **"so that the least element … is x_min = 2^k a_min − 1".** True. The least element is odd, since an even least element would have x/2 < x. Its predecessor y is even, since y odd gives (3y+1)/2 > y. So it is a circuit start, and x_i increases with a_i.
- **"and consequently" (II).** True, because eps(1−eps) ≤ 1/4 and a_min ≥ (a_min + 1)/2.
- **"order arbitrary, m unbounded".** True. The proof never uses the order or a bound on m.
- **"two gap lengths nearest the critical value k(log2 3 − 1)".** True, because k(log2 3 − 1) = l + eps lies strictly between l and l + 1.
- **Size of the bound (§4).** True for k ≥ 6, and in fact already for k ≥ 5. The derivation checks: 2^j < 8·lam < 12.8k < 2^k for k ≥ 7, and j = 6 for k = 6. The phrase "about 1.585 k (log2 k + 1.7)" is imprecise (F6).
- **§5, "consecutive circuit starts differ by less than one bit".** Backward this always holds. Forward it needs 2^eps + 2^(−k) ≤ 2, which holds for every k ≤ 3000 (aux_checks). The sentence is a gloss the proof does not use.
- **§5, "Positivity is used only through a_i ≥ 1 and the walk lemma".** Acceptable. The least-element step also uses positivity, but every cycle element is positive exactly when every a_i ≥ 1.
- **§5, the q-map transfer.** Correct as written, including the min-form count. The evidence page's paraphrase of it overstates (F5).
- **§5, "The evidence checks this form".** True only vacuously (F1).

## (c) Weakest steps, re-derived

**W1. From address to occupancy (Lemmas 1 and 2).**

1. Apply (R), 2^(lam+ζ_i) a_(i+1) = 3^k a_i + 2^(l+ζ_i) − 1, j times. This gives 2^M a_(i+j) = 3^(kj) a_i + C, where M = j·lam + Σζ and C depends only on k and the j letters.
2. Since 3 is a unit modulo 2^M, a_i ≡ −C·3^(−kj) (mod 2^M), and M ≥ j·lam.
3. Suppose two indices have the same next j letters and both a-values lie in [1, 2^(j·lam)). Then the two values are congruent modulo 2^(j·lam) and both lie in one interval of that length, so they are equal.
4. One least period visits each cycle element once, so equal values mean equal indices.
5. So the map from index to its next j letters is injective on {i : a_i < 2^(j·lam)}. That set therefore has at most min(m, 2^j) elements.

I find this valid. While checking it I derived something stronger. (R) at index i+j gives 3^k a_(i+j) ≡ 1 (mod 2^l), so the next j letters fix a_i modulo 2^(M+l), not just modulo 2^(M+1). The proof's Remark is therefore correct but not sharp. This matters only for F3. Strengthening the claim by l bits along these lines would be a new claim, and I have not reviewed it.

**W2. The window, the wrap-around and the cap (§3).** This is the only place where q = 1 and j ≤ k are used.

1. s > 0 holds exactly when a_min + 1 < 2^(j·lam).
2. Backward walk. Each step of (R) gives a_(i−1) < 2^(1−eps) a_i, using that 2^(l+ζ) − 1 > 0. So for t ≤ s/(1−eps), a_(i₀−t) < 2^((1−eps)t)(a_min + 1) ≤ 2^(j·lam).
3. Forward walk. a_(i+1) = 2^(eps−ζ_i) a_i + (2^(l+ζ_i) − 1)/2^(lam+ζ_i) < 2^eps a_i + 2^(−k). By induction a_(i₀+t) < 2^(eps·t)(a_min + t·2^(−k)). This is at most 2^(eps·t)(a_min + 1) when t ≤ 2^k, and below 2^(j·lam) when also t ≤ s/eps.
4. So N = B + 1 + F cyclically consecutive indices all carry a < 2^(j·lam).
5. If N ≥ m, they cover every index, and W1 gives m ≤ 2^j, against 2^j < m. So N < m, the N indices are distinct, and W1 gives N ≤ 2^j.
6. If the cap bound, so that F = 2^k, then N ≥ 2^k + 1 > 2^j because j ≤ k. That contradicts N ≤ 2^j, so F = ⌊s/eps⌋.

Valid. For x ↦ (3x+q)/2 the cap becomes ⌊2^k/q⌋. It can be smaller than 2^j, and then step 6 fails. That is why §5 stops at the min-form count.

**W3. From the floor inequality to (I) and (II).**

1. From W2, ⌊s/(1−eps)⌋ + ⌊s/eps⌋ + 1 ≤ 2^j.
2. ⌊u⌋ > u − 1 holds strictly, including when u is an integer. That case can occur for u = s/(1−eps), namely when a_min + 1 = 3^(kt)·2^(j·lam − (lam+1)t). It cannot occur for s/eps.
3. So s/(1−eps) + s/eps − 1 < 2^j, that is s/(eps(1−eps)) < 2^j + 1. This is (I), strictly.
4. (II) follows from x_min + 1 = 2^k a_min, a_min ≥ (a_min + 1)/2 and eps(1−eps) ≤ 1/4.

Valid.

## (d) Strongest attack, and why it failed

**The target.** The forward walk picks up an additive term 2^(−k) at every step. It is absorbed by the "+1" in a_min + 1 only while t ≤ 2^k. So the weak point is the claim that the cap never binds, which rests on j ≤ k and q = 1.

**The attacks.**

1. **Boundary cases.** I tried j = k with m = 2^k + 1, and s ≤ 0 versus s > 0 at the boundary a_min + 1 = 2^(j·lam). I also tried the exact-integer case for s/(1−eps), and a wrap-around window with N ≥ m. Each is handled, as derived in W2 and W3.
2. **Transport to 3x+q maps.** For these maps the cap really can bind once q > 2^(k−j). Any proxy cycle violating (I) with the cap not binding would expose a flaw in the q = 1 logic. I searched two populations:
   - every reduced cycle from primitive gap words, built step by step: k = 2..9 with m = 3..13, k = 10..16 with m = 3..12, and k = 4..8 with m = 14..17, about 46,000 cycles in all;
   - a search starting from the map side: q odd ≤ 511, k = 2..10, a odd < min(2^(2·lam), 2^13), 5,549,920 starting points tried.

**Why it failed.** No instance has s > 0 at any admissible level. The map-side search finds no reduced cycle of the shape with m ≥ 3 at all; it finds 6 cycles, all with m ≤ 2. So the transport attack cannot produce a witness. For q = 1 itself, the cap argument is a two-line contradiction (W2, step 6).

**The attack that did succeed** was on the evidence, not on the proof. It shows that this same emptiness means the evidence never exercises the count or Lemma 2 (F1, F2), and that its control works only through k = 2 and 3 (F3).

## (e) Dependencies

- The frozen proof states that it uses no other claim and no published result. I confirm this from the text.
- Its only external ingredients are elementary facts proved or checkable inline: k log2 3 is irrational, 3 is invertible modulo 2^M, log2 u − u/4 is concave, and 3^5 < 2^8 (so log2 3 < 8/5).
- The evidence's `tools` import is test-harness infrastructure, not a premise.
- **Dependency reading used:** none consumed. No ledger standing was needed, so the frozen and live readings coincide trivially.
- I found no defect in the assignment's dependency list.

---

## Findings

None of these findings concerns the `statement:` field or a step of the proof. F1–F3 concern what the evidence says it checks. F4–F6 are wording.

**F1. The evidence's count leg is decoration on its census.** Pattern: a harness leg with no failing input. Coverage statement refuted.

- `count_holds` returns True immediately whenever a_min + 1 > 2^(j·lam).
- In the author's census this is the case at every level the leg checks (2^j < m, j ≤ min(m, 6)). Of 211,808 word-level evaluations, **0** have a_min + 1 ≤ 2^(j·lam).
- So no position is ever named, and the leg would stay green with any bound in place of 2^j.
- Same result in my extended census (0 of 87,662 and 0 of 2,134,335) and in the map-side search, which found no cycle with m ≥ 3.
- The following sentences are therefore true only vacuously:
  - evidence page: "The count is checked directly: the positions it names all lie below 2^(j lam), and there are at most 2^j of them whenever 2^j < m";
  - proof §5: "The evidence checks this form on integer cycles of those maps".
- Witness line in `indep_census.py` output: `count pairs (2^j < m) 211808, with a_min + 1 <= 2^(j lam) 0`.
- **Repair:** state that every census instance falls in the s ≤ 0 branch, so the count is not exercised. Alternatively, add instances that do exercise it.

**F2. The evidence's Lemma 2 (occupancy) leg is decoration on its census.**

- The check `below <= len(groups)` can fail only if two indices below 2^(j·lam) share their next j letters.
- In the author's range, 372 word-level pairs have two or more a_i below 2^(j·lam). In every one of them, all m length-j factors are distinct (**0** with a repeated factor).
- The 340 cases where the bound is "attained" are the trivial below = m = number of factors.
- So the leg passes for any m distinct values, whether or not Lemma 1 holds. The substantive check is the address leg (Lemma 1), and Lemma 2 follows from it in two lines.
- Witness line: `with two or more 372, of these with a repeated factor 0`.

**F3. The evidence's control sentence is false as a general statement.** Evidence page, item 3: "two bits beyond the exponent of Lemma 1 are not fixed by the next j letters".

- (R) at index i+j gives 3^k a_(i+j) ≡ 1 (mod 2^l). With 2^M a_(i+j) = 3^(kj) a_i + C, this fixes a_i modulo 2^(M+l).
- For every k ≥ 4, l ≥ 2, so the two bits beyond M **are** fixed.
- The control passes only because the census includes k = 2 and k = 3, where l = 1. The 16,640 separating words split as k = 2: 16,004 and k = 3: 636.
- None separate for k = 4..9, k = 10..16, or k = 4..8 with m = 14..17. The wider address modulo 2^(M+l) holds with 0 failing groups.
- Consequences:
  - The control's conclusion, "so the address check is not vacuous", is supported only for k = 2, 3.
  - For k ≥ 4 the check modulo 2^(M+1) is weaker than what is true.
  - The proof's Remark and Lemma 1 are unaffected: both are correct, just not sharp.

**F4. Minor wording.** "Each primitive gap word whose cycle is positive has exactly one such cycle, for one q" appears on the evidence page and in the `main.py` docstring.

- Literally false: scaling by an odd c gives a cycle of 3x + cq with the same parity word.
- Witness: k = 2, gap word 001. The reduced cycle has q = 59 and x_min = 217, and the same word is a cycle of x ↦ (3x + 177)/2 through x_min = 651.
- True for reduced cycles (gcd 1), which is what the code builds.

**F5. Minor wording.** The evidence page says "Every step of the proof holds, with q in the places its last section names, for the maps 3x+q".

- The step "the cap 2^k is not active" and the final inequality have no q-analogue when q > 2^(k−j).
- §5 itself correctly stops at the min-form count.
- I have no instance where (I) fails for a q-cycle, because every census cycle has s ≤ 0.

**F6. Minor imprecision in a consequence sentence.** "about 1.585 k (log2 k + 1.7) bits".

- The proved bound lam(log2 lam + 1) + k − 5/4 equals 1.585k(log2 k + c(k)), with c(k) ≥ 1.861 for 6 ≤ k ≤ 3000 (least at k = 6) and c(k) tending to about 2.295.
- The 1.7 matches lam(log2 lam + 1) alone and drops the "+ k" term.
- It errs on the safe side, understating a lower bound, and "about" makes it informal.
- Also, k ≥ 6 could be k ≥ 5. That is not a defect.

## Verdict

**refutation-failed.**

- The statement and its proof survived every attack. I found no counterexample, no invalid inference, no unstated hypothesis and no consumed premise.
- Findings F1–F3 are defects in the evidence's description of its own coverage, and F4–F6 are wording issues. None touches the `statement:` field or a step the proof relies on.
- I recommend that acceptance be conditioned on correcting, outside the `statement:` field:
  - the evidence page's item 2 count and Lemma 2 sentences, and item 3's control sentence (F1–F3);
  - the last sentence of the proof's §5 (F1).

---

## Programs, commands and outputs relied on

### Frozen evidence rerun

Commands (from the assignment message):

```
nice -n 19 uv run --no-sync --directory <the frozen checkout> python wiki/theory/g0_cycles/L13483_equal_run_cycle_occupancy_floor/evidence/main.py
nice -n 19 uv run --no-sync --directory <the frozen checkout> python wiki/theory/g0_cycles/L13483_equal_run_cycle_occupancy_floor/evidence/main.py --quick
```

Full run output (exit 0, 5.45 s):

```
  [ok] recurrence follows T on 4000 random windows
  [ok] census is not empty (71293 words, k = 2..9, m = 3..13)
  [ok] circuit recurrence with q, on all 71293 words
  [ok] circuit starts are distinct, on all 71293 words
  [ok] Lemma 1: next j letters fix a_i modulo 2^(M + 1), on all 71293 words
  [ok] Lemma 2: occupancy below 2^(j lam), on all 71293 words
  [ok] Lemma 3: backward and forward walk, on all 71293 words
  [ok] the count: named positions lie below 2^(j lam), at most 2^j, on all 71293 words
  [ok] control: modulo 2^(M + 2) the address fails (16640 words separate)
  words whose cycle is a cycle of T itself (q = 1): 0
ALL CHECKS PASS (9 checks)
```

`--quick` output (exit 0, 0.29 s): the same nine `[ok]` lines with 3619 words (k = 2..5, m = 3..10) and control 2043, then `q = 1: 0` and `ALL CHECKS PASS (9 checks)`.

### Independent routes, and why the suspected bug classes cannot affect both the same way

- **Author's route.** Enumerates every bitmask word and filters by rotation. Computes a_i in closed form per rotation from the circuit-level recurrence (beta/delta with a gcd). Decides floors by integer power comparisons.
- **Reviewer route A (`indep_census.py`).**
  - Enumerates Lyndon words with Duval's algorithm, one per necklace.
  - Composes the step-level affine map of T over the rationals and takes its fixed point; q is the reduced denominator.
  - Generates the integer orbit by iterating the 3x+q map step by step, and reads the circuit starts off the orbit. The circuit recurrence is never used.
  - Decides logs and floors with certified arb balls that raise on cap exhaustion.
  - An error in the closed form, the rotation alignment, the gcd reduction or the primitivity filter could not reproduce 71293 and 16640 by this route.
- **Reviewer route B (`map_search.py`).** Searches from the map side: it iterates the integer map from candidate least elements, so it samples a different population from the word-generated census. It self-tests against route A on 91 cycles.
- **Shared limit.** Both reviewer routes, like the author's, find no instance with s > 0. That shared limit is the content of F1.

### indep_census.py

Command used (scratch copy):

```
nice -n 19 uv run --no-sync --directory <the frozen checkout> python <the reviewer's scratch folder>/indep_census.py
```

Command once filed, from the repository root:

```
nice -n 19 uv run --no-sync python wiki/theory/g0_cycles/L13483_equal_run_cycle_occupancy_floor/evidence/verify/refutation_review/indep_census.py
```

```python
#!/usr/bin/env python3
"""Independent census for L13483 (reviewer's leg, not the author's route).

Route. Gap words are generated as Lyndon words (Duval's algorithm), one per
primitive necklace. For each run length k and each Lyndon gap word, the full
step-level parity word 1^k 0^(l + zeta_i) ... is composed as an affine map of
the shortcut map T over the rationals, x -> (A x + B) / D, and its fixed point
x0 = B / (D - A) is reduced in lowest terms. With q = denominator(x0), the
integer q * x0 lies on an integer cycle of x -> (3x + q)/2 (x odd), x/2
(x even); the cycle is then generated by iterating that integer map step by
step, its parities are compared with the word, and closure is checked. The
circuit starts are read off the integer orbit (odd elements with an even
predecessor), not from a formula: a_i = (x_i + q) / 2^k, with v2(x_i + q) = k.

The author's route computes a_i in closed form per rotation from the circuit
recurrence and a gcd; the two share no code and no formula.

Checks, in the claim's own units, with certified real arithmetic (arb balls,
precision raised until decided, raising if undecided at the cap):
  * the least element of the orbit is 2^k a_min - q;
  * for every j with 1 <= j <= k and 2^j < m, with s = j lam - log2(a_min + 1):
      - the q-form count of the proof's last section,
        floor(s/(1-eps)) + 1 + min(floor(s/eps), floor(2^k/q)) <= 2^j,
        and that all those named positions carry a < 2^(j lam);
      - the actual maximal run of consecutive a < 2^(j lam) through i_0 has
        length <= 2^j;
      - when the forward cap does not bind (floor(s/eps) <= floor(2^k/q)),
        the claim's two inequalities with q in place of 1:
          log2(a_min + 1) > j lam - eps (1 - eps) (2^j + 1),
          log2(x_min + q) > k - 1 + j lam - (2^j + 1)/4;
        and the largest ratio s / (eps (1 - eps) (2^j + 1)) is reported;
      - when the cap binds, whether the claim's first inequality fails
        (a witness that the q = 1 hypothesis is load-bearing).
  * at levels 1 <= j <= min(m, 6): circuit starts followed by the same j
    letters agree modulo 2^(M + 1), M = j lam + (sum of the letters), and
    the number of words, by k, in which some group differs modulo 2^(M + 2);
    and the wider address the reviewer derives (agreement modulo 2^(M + l),
    because (R) forces 3^k a_(i+j) = 1 modulo 2^l).
Also reproduces the author's census size (k = 2..9, m = 3..13) by counting
rotations of Lyndon words, the author's control count, the number of cycles
with q = 1, and how often the author's occupancy and count legs meet an
instance in which they could fail.

Run from the repository root (python-flint required; exit status 0 = pass):
    nice -n 19 uv run --no-sync python wiki/theory/g0_cycles/\
L13483_equal_run_cycle_occupancy_floor/evidence/verify/refutation_review/\
indep_census.py
"""

import sys
from fractions import Fraction

from flint import arb, ctx

PRECS = (128, 256, 512, 1024, 4096)


class Undecided(Exception):
    """Raised when a certified comparison is not decided at the top precision."""


def certified(fn):
    """Evaluate fn() at rising precision until it returns a non-None value."""
    for prec in PRECS:
        ctx.prec = prec
        out = fn()
        if out is not None:
            return out
    raise Undecided(fn)


def less(x, y):
    """Return True if x < y, False if x > y, None if the balls overlap."""
    if x < y:
        return True
    if x > y:
        return False
    return None


def arb_floor(x):
    """Return floor(x) as an int, or None if the ball straddles an integer."""
    value = x.floor().unique_fmpz()
    return None if value is None else int(value)


def lyndon_by_length(max_len):
    """Return {n: [Lyndon words of length n over {0, 1}]} for n <= max_len."""
    out = {n: [] for n in range(1, max_len + 1)}
    w = [-1]
    while w:
        w[-1] += 1
        out[len(w)].append(tuple(w))
        n = len(w)
        while len(w) < max_len:
            w.append(w[-n])
        while w and w[-1] == 1:
            w.pop()
    return out


def lam_of(k):
    """Return floor(k log2 3) from exact integers."""
    lam = 0
    while (1 << (lam + 1)) <= 3**k:
        lam += 1
    return lam


def rational_cycle(parity):
    """Return the rational fixed point of T composed along the parity word."""
    a_coef, b_coef, d_coef = 1, 0, 1
    for bit in parity:
        if bit:
            a_coef, b_coef, d_coef = 3 * a_coef, 3 * b_coef + d_coef, 2 * d_coef
        else:
            d_coef = 2 * d_coef
    return Fraction(b_coef, d_coef - a_coef)


def v2(n):
    """Return the 2-adic valuation of a positive integer."""
    return (n & -n).bit_length() - 1


def new_stats():
    """Return an empty statistics record."""
    return {
        "cycles": 0, "words": 0, "q_is_1": 0, "pairs": 0,
        "s_nonpositive": 0, "noncap": 0, "cap_binds": 0,
        "claim_fails_capped": 0, "witness": None,
        "max_named": (0.0, 0, 0), "max_run": (0.0, 0, 0),
        "max_ratio": (float("-inf"),),
        "fail_run": [], "fail_named": [], "fail_count": [],
        "fail_claim_noncap": [],
        "occ_pairs": 0, "occ_below1": 0, "occ_below2": 0, "occ_tight": 0,
        "occ_informative": 0, "cnt_pairs": 0, "cnt_entered": 0,
        "fail_address": 0, "sharp_words": 0, "sharp_by_k": {},
        "fail_wide_address": 0,
    }


def check_cycle(orbit, q, stats):
    """Run every check on one integer cycle of x -> (3x+q)/2, x/2.

    Returns False, without checking, when the cycle does not have the
    claim's shape: every odd run of one length k >= 2, every even run of
    length l or l + 1, l = floor(k log2 3) - k.
    """
    period = len(orbit)
    starts = [i for i in range(period)
              if orbit[i] % 2 == 1 and orbit[i - 1] % 2 == 0]
    m = len(starts)
    if m == 0:
        return False
    k = v2(orbit[starts[0]] + q)
    if k < 2 or any(v2(orbit[i] + q) != k for i in starts):
        return False
    lam = lam_of(k)
    ell = lam - k
    gaps = [(starts[(n + 1) % m] - starts[n]) % period - k for n in range(m)]
    if m == 1:
        gaps = [period - k]
    if not all(g in (ell, ell + 1) for g in gaps):
        return False
    a = [(orbit[i] + q) >> k for i in starts]
    assert all(value % 2 == 1 for value in a)
    assert len(set(a)) == m
    stats["cycles"] += 1
    stats["words"] += m
    stats["q_is_1"] += q == 1
    i0 = min(range(m), key=lambda n: a[n])
    a_min = a[i0]
    x_min = min(orbit)
    assert x_min == (a_min << k) - q, "least element is not 2^k a_min - q"
    # coverage of the author's legs: levels 1 <= j <= min(m, 6), any k
    letters = [g - ell for g in gaps]
    separated = False
    for j in range(1, min(m, 6) + 1):
        top = 1 << (j * lam)
        below = sum(1 for value in a if value < top)
        groups = {}
        for n in range(m):
            factor = tuple(letters[(n + t) % m] for t in range(j))
            groups.setdefault(factor, []).append(a[n])
        factors = set(groups)
        # Lemma 1 with the remark's extra bit, and its two-bit control
        for factor, members in groups.items():
            exponent = j * lam + sum(factor)
            if len({v % (1 << (exponent + 1)) for v in members}) != 1:
                stats["fail_address"] += 1
            separated |= len({v % (1 << (exponent + 2)) for v in members}) > 1
        stats["occ_pairs"] += m
        stats["occ_below1"] += m * (below >= 1)
        stats["occ_below2"] += m * (below >= 2)
        stats["occ_tight"] += m * (below >= 1 and below == len(factors))
        # Lemma 2 can be violated only if two a_i below 2^(j lam) share a factor
        stats["occ_informative"] += m * (below >= 2 and len(factors) < m)
        if (1 << j) < m:
            stats["cnt_pairs"] += m
            stats["cnt_entered"] += m * (a_min + 1 <= top)
    stats["sharp_words"] += m * separated
    if separated:
        stats["sharp_by_k"][k] = stats["sharp_by_k"].get(k, 0) + m
    # the next j letters fix a_i modulo 2^(M + l), since a_(i+j) = 3^(-k)
    # modulo 2^l; check that wider address at every level j <= min(m, 6)
    for j in range(1, min(m, 6) + 1):
        groups = {}
        for n in range(m):
            factor = tuple(letters[(n + t) % m] for t in range(j))
            groups.setdefault(factor, []).append(a[n])
        for factor, members in groups.items():
            exponent = j * lam + sum(factor) + ell
            if len({v % (1 << exponent) for v in members}) != 1:
                stats["fail_wide_address"] += 1
    for j in range(1, k + 1):
        if (1 << j) >= m:
            break
        check_level(k, lam, j, q, a, i0, x_min, stats)
    return True


def word_cycle(k, gap_word):
    """Return (orbit, q) of the integer cycle of the gap word, or None."""
    lam = lam_of(k)
    ell = lam - k
    m = len(gap_word)
    parity = []
    for zeta in gap_word:
        parity += [1] * k + [0] * (ell + zeta)
    if (1 << len(parity)) <= 3 ** (k * m):
        return None
    x0 = rational_cycle(parity)
    q = x0.denominator
    assert x0 > 0 and q % 2 == 1
    # iterate the integer map x -> (3x + q)/2, x/2 along the word
    orbit = [x0.numerator]
    x = orbit[0]
    for bit in parity:
        assert x % 2 == bit, "parity mismatch"
        x = (3 * x + q) // 2 if bit else x // 2
        orbit.append(x)
    assert orbit[-1] == orbit[0], "orbit does not close"
    orbit.pop()
    assert len(set(orbit)) == len(orbit), "orbit repeats inside the period"
    return orbit, q


def check_level(k, lam, j, q, a, i0, x_min, stats):
    """Run the level-j checks on one cycle."""
    m = len(a)
    top = 1 << (j * lam)
    a_min = a[i0]
    stats["pairs"] += 1

    def eps():
        return k * arb(3).log() / arb(2).log() - lam

    def s_val():
        return j * lam - (arb(a_min + 1).log() / arb(2).log())

    def claim_first():
        e = eps()
        return less(j * lam - e * (1 - e) * ((1 << j) + 1),
                    arb(a_min + 1).log() / arb(2).log())

    def claim_second():
        return less(k - 1 + j * lam - arb((1 << j) + 1) / 4,
                    arb(x_min + q).log() / arb(2).log())

    # actual maximal run of a < 2^(j lam) through i0
    run = 0
    if a_min < top:
        back = 0
        while back + 1 < m and a[(i0 - back - 1) % m] < top:
            back += 1
        fwd = 0
        while back + fwd + 1 < m and a[(i0 + fwd + 1) % m] < top:
            fwd += 1
        run = back + 1 + fwd
    if run > (1 << j):
        stats["fail_run"].append((k, j, q, a))
    # s > 0 exactly when a_min + 1 < 2^(j lam), an integer comparison
    if a_min + 1 >= top:
        stats["s_nonpositive"] += 1
        if not certified(claim_first):
            stats["fail_claim_noncap"].append((k, j, q, a_min))
        return
    big_b = certified(lambda: arb_floor(s_val() / (1 - eps())))
    f_s = certified(lambda: arb_floor(s_val() / eps()))
    cap = (1 << k) // q
    f_c = min(f_s, cap)
    named = range(-big_b, f_c + 1)
    if not all(a[(i0 + t) % m] < top for t in named):
        stats["fail_named"].append((k, j, q, a_min))
    if len(named) > (1 << j):
        stats["fail_count"].append((k, j, q, a_min))
    stats["max_named"] = max(stats["max_named"], (len(named) / (1 << j), k, j))
    stats["max_run"] = max(stats["max_run"], (run / (1 << j), k, j))
    if f_s <= cap:
        stats["noncap"] += 1
        ok1 = certified(claim_first)
        ok2 = certified(claim_second)
        if not (ok1 and ok2):
            stats["fail_claim_noncap"].append((k, j, q, a_min))

        def ratio():
            e = eps()
            r = s_val() / (e * (1 - e) * ((1 << j) + 1))
            return r if r.rad() < 1e-30 else None

        r = certified(ratio)
        if float(r.mid()) > stats["max_ratio"][0]:
            stats["max_ratio"] = (float(r.mid()), k, j, q, a_min, len(a))
    else:
        stats["cap_binds"] += 1
        if not certified(claim_first):
            stats["claim_fails_capped"] += 1
            if stats["witness"] is None:
                stats["witness"] = (k, j, q, a_min, len(a))


def report(stats, label):
    """Print one census's statistics and return whether it passed."""
    print(f"[{label}]")
    print(f"  cycles (necklaces) {stats['cycles']}, words (rotations) "
          f"{stats['words']}, cycles with q = 1: {stats['q_is_1']}")
    print(f"  level pairs (cycle, j) with 1 <= j <= k, 2^j < m: {stats['pairs']}")
    print(f"    s <= 0: {stats['s_nonpositive']}; s > 0 with cap not binding: "
          f"{stats['noncap']}; s > 0 with cap binding: {stats['cap_binds']}")
    print(f"  failures: run > 2^j {len(stats['fail_run'])}, named position "
          f">= 2^(j lam) {len(stats['fail_named'])}, q-form count "
          f"{len(stats['fail_count'])}, claim inequalities where the proof "
          f"applies {len(stats['fail_claim_noncap'])}")
    print(f"  largest (named positions)/2^j, k, j: {stats['max_named']}")
    print(f"  largest (actual run)/2^j, k, j: {stats['max_run']}")
    print(f"  largest s/(eps(1-eps)(2^j+1)) where the cap does not bind "
          f"(ratio, k, j, q, a_min, m): {stats['max_ratio']}")
    print(f"  cap binds and the claim's first inequality fails: "
          f"{stats['claim_fails_capped']}; first witness (k, j, q, a_min, m): "
          f"{stats['witness']}")
    print(f"  coverage of the author's legs at levels j <= min(m, 6), counted "
          f"per word: occupancy pairs {stats['occ_pairs']}, with some "
          f"a_i < 2^(j lam) {stats['occ_below1']}, with two or more "
          f"{stats['occ_below2']}, of these with a repeated factor "
          f"{stats['occ_informative']}, with the bound attained "
          f"{stats['occ_tight']}; count pairs (2^j < m) {stats['cnt_pairs']},"
          f" with a_min + 1 <= 2^(j lam) {stats['cnt_entered']}")
    print(f"  Lemma 1 modulo 2^(M + 1) at j <= min(m, 6): failing groups "
          f"{stats['fail_address']}; words where modulo 2^(M + 2) some "
          f"group separates: {stats['sharp_words']}, by k: "
          f"{stats['sharp_by_k']}")
    print(f"  wider address, next j letters fix a_i modulo 2^(M + l): "
          f"failing groups {stats['fail_wide_address']}")
    bad = (stats["fail_run"] or stats["fail_named"] or stats["fail_count"]
           or stats["fail_claim_noncap"] or stats["fail_address"]
           or stats["fail_wide_address"])
    return not bad


def run_census(ks, ms, label, lyndon):
    """Run the word-side census over run lengths ks and word lengths ms."""
    stats = new_stats()
    for k in ks:
        for m in ms:
            for word in lyndon[m]:
                built = word_cycle(k, word)
                if built is not None:
                    assert check_cycle(*built, stats)
    label = f"{label}: k = {ks[0]}..{ks[-1]}, m = {ms[0]}..{ms[-1]}"
    return stats, report(stats, label)


def main():
    """Run the census legs and return the exit status."""
    lyndon = lyndon_by_length(17)
    # sanity of the Lyndon generator: necklace counts by length
    expected = {3: 2, 4: 3, 5: 6, 6: 9, 7: 18, 8: 30, 9: 56, 10: 99,
                11: 186, 12: 335, 13: 630, 14: 1161, 15: 2182, 16: 4080,
                17: 7710}
    assert all(len(lyndon[n]) == c for n, c in expected.items())
    ok = True
    stats, good = run_census(range(2, 10), range(3, 14), "author's range",
                             lyndon)
    ok &= good
    print(f"  author's census size reproduced (71293): {stats['words'] == 71293}")
    print(f"  author's control count reproduced (16640): "
          f"{stats['sharp_words'] == 16640}")
    ok &= stats["words"] == 71293 and stats["sharp_words"] == 16640
    _, good = run_census(range(10, 17), range(3, 13), "longer runs", lyndon)
    ok &= good
    _, good = run_census(range(4, 9), range(14, 18), "longer words", lyndon)
    ok &= good
    print("ALL PASS" if ok else "FAILURES")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
```

Output relied on (exit 0):

```
[author's range: k = 2..9, m = 3..13]
  cycles (necklaces) 6031, words (rotations) 71293, cycles with q = 1: 0
  level pairs (cycle, j) with 1 <= j <= k, 2^j < m: 16493
    s <= 0: 16493; s > 0 with cap not binding: 0; s > 0 with cap binding: 0
  failures: run > 2^j 0, named position >= 2^(j lam) 0, q-form count 0, claim inequalities where the proof applies 0
  largest (named positions)/2^j, k, j: (0.0, 0, 0)
  largest (actual run)/2^j, k, j: (0.0, 0, 0)
  largest s/(eps(1-eps)(2^j+1)) where the cap does not bind (ratio, k, j, q, a_min, m): (-inf,)
  cap binds and the claim's first inequality fails: 0; first witness (k, j, q, a_min, m): None
  coverage of the author's legs at levels j <= min(m, 6), counted per word: occupancy pairs 427455, with some a_i < 2^(j lam) 380, with two or more 372, of these with a repeated factor 0, with the bound attained 340; count pairs (2^j < m) 211808, with a_min + 1 <= 2^(j lam) 0
  Lemma 1 modulo 2^(M + 1) at j <= min(m, 6): failing groups 0; words where modulo 2^(M + 2) some group separates: 16640, by k: {2: 16004, 3: 636}
  wider address, next j letters fix a_i modulo 2^(M + l): failing groups 0
  author's census size reproduced (71293): True
  author's control count reproduced (16640): True
[longer runs: k = 10..16, m = 3..12]
  cycles (necklaces) 2768, words (rotations) 29828, cycles with q = 1: 0
  level pairs (cycle, j) with 1 <= j <= k, 2^j < m: 8032
    s <= 0: 8032; s > 0 with cap not binding: 0; s > 0 with cap binding: 0
  failures: run > 2^j 0, named position >= 2^(j lam) 0, q-form count 0, claim inequalities where the proof applies 0
  largest (named positions)/2^j, k, j: (0.0, 0, 0)
  largest (actual run)/2^j, k, j: (0.0, 0, 0)
  largest s/(eps(1-eps)(2^j+1)) where the cap does not bind (ratio, k, j, q, a_min, m): (-inf,)
  cap binds and the claim's first inequality fails: 0; first witness (k, j, q, a_min, m): None
  coverage of the author's legs at levels j <= min(m, 6), counted per word: occupancy pairs 178707, with some a_i < 2^(j lam) 468, with two or more 468, of these with a repeated factor 0, with the bound attained 468; count pairs (2^j < m) 87662, with a_min + 1 <= 2^(j lam) 0
  Lemma 1 modulo 2^(M + 1) at j <= min(m, 6): failing groups 0; words where modulo 2^(M + 2) some group separates: 0, by k: {}
  wider address, next j letters fix a_i modulo 2^(M + l): failing groups 0
[longer words: k = 4..8, m = 14..17]
  cycles (necklaces) 37110, words (rotations) 602220, cycles with q = 1: 0
  level pairs (cycle, j) with 1 <= j <= k, 2^j < m: 130605
    s <= 0: 130605; s > 0 with cap not binding: 0; s > 0 with cap binding: 0
  failures: run > 2^j 0, named position >= 2^(j lam) 0, q-form count 0, claim inequalities where the proof applies 0
  largest (named positions)/2^j, k, j: (0.0, 0, 0)
  largest (actual run)/2^j, k, j: (0.0, 0, 0)
  largest s/(eps(1-eps)(2^j+1)) where the cap does not bind (ratio, k, j, q, a_min, m): (-inf,)
  cap binds and the claim's first inequality fails: 0; first witness (k, j, q, a_min, m): None
  coverage of the author's legs at levels j <= min(m, 6), counted per word: occupancy pairs 3613320, with some a_i < 2^(j lam) 0, with two or more 0, of these with a repeated factor 0, with the bound attained 0; count pairs (2^j < m) 2134335, with a_min + 1 <= 2^(j lam) 0
  Lemma 1 modulo 2^(M + 1) at j <= min(m, 6): failing groups 0; words where modulo 2^(M + 2) some group separates: 0, by k: {}
  wider address, next j letters fix a_i modulo 2^(M + l): failing groups 0
ALL PASS
```

### map_search.py

Command used:

```
nice -n 19 uv run --no-sync --directory <the frozen checkout> python <the reviewer's scratch folder>/map_search.py
```

Command once filed, from the repository root:

```
nice -n 19 uv run --no-sync python wiki/theory/g0_cycles/L13483_equal_run_cycle_occupancy_floor/evidence/verify/refutation_review/map_search.py
```

```python
#!/usr/bin/env python3
"""Map-side search for small cycles of x -> (3x+q)/2, x/2 with the claim's shape.

Second reviewer route for L13483. The author's census and the reviewer's
word-side census both start from a gap word; their reduced cycles have
a_min + 1 > 2^(j lam) at every level j the count concerns, so the count's
nontrivial branch (s > 0) is never reached there. This search starts from the
map instead: for each odd q <= Q_MAX, each run length k and each odd a up to
a bound, it iterates the integer map step by step from x = 2^k a - q and keeps
x when the orbit returns to x through circuits of exactly k odd steps and l or
l + 1 even steps, never passing a circuit start below x (so x is the least
element of the cycle). Only reduced cycles, gcd(x, q) = 1, are kept. Every
cycle found goes through the same checks as the word-side census (module
indep_census, beside this file), which read the circuit starts off the orbit.

Small a is what the count needs: s > 0 means a_min + 1 < 2^(j lam).

Run from the repository root, with indep_census.py beside this file:
    nice -n 19 uv run --no-sync python wiki/theory/g0_cycles/\
L13483_equal_run_cycle_occupancy_floor/evidence/verify/refutation_review/\
map_search.py
"""

import sys
from math import gcd

from indep_census import (check_cycle, lam_of, lyndon_by_length, new_stats,
                          report, word_cycle)

Q_MAX = 511
K_RANGE = range(2, 11)
A_CAP = 1 << 13
CIRCUIT_CAP = 400


def follow(x, q, k, ell):
    """Return the orbit if x is the least element of a cycle of the shape."""
    orbit = []
    y = x
    for _ in range(CIRCUIT_CAP):
        for _step in range(k):
            if y % 2 == 0:
                return None
            orbit.append(y)
            y = (3 * y + q) // 2
        g = 0
        while y % 2 == 0:
            orbit.append(y)
            y //= 2
            g += 1
            if g > ell + 1:
                return None
        if g < ell or y < x:
            return None
        if y == x:
            return orbit
    return None


def self_test():
    """Check that follow() recovers word-side cycles from their least element."""
    lyndon = lyndon_by_length(7)
    found = 0
    for k in range(2, 7):
        ell = lam_of(k) - k
        for m in range(1, 8):
            for word in lyndon[m]:
                built = word_cycle(k, word)
                if built is None:
                    continue
                orbit, q = built
                x_min = min(orbit)
                again = follow(x_min, q, k, ell)
                assert again is not None and sorted(again) == sorted(orbit)
                found += 1
    print(f"self-test: follow() recovers all {found} word-side cycles "
          f"(k = 2..6, m = 1..7) from their least elements")


def main():
    """Search, check every cycle found, and return the exit status."""
    self_test()
    stats = new_stats()
    by_shape = {}
    tried = 0
    for k in K_RANGE:
        lam = lam_of(k)
        ell = lam - k
        a_max = min(1 << (2 * lam), A_CAP)
        for q in range(1, Q_MAX + 1, 2):
            for a in range(1, a_max, 2):
                x = (a << k) - q
                if x <= 0 or gcd(x, q) != 1:
                    continue
                tried += 1
                orbit = follow(x, q, k, ell)
                if orbit is None:
                    continue
                if check_cycle(orbit, q, stats):
                    m = sum(1 for i in range(len(orbit))
                            if orbit[i] % 2 == 1 and orbit[i - 1] % 2 == 0)
                    by_shape.setdefault((k, m), []).append((q, x))
    label = (f"map-side search: q odd <= {Q_MAX}, k = {K_RANGE[0]}.."
             f"{K_RANGE[-1]}, a odd < min(2^(2 lam), {A_CAP})")
    ok = report(stats, label)
    print(f"  starting points tried: {tried}")
    print(f"  cycles found, by (k, m): (q, x_min) "
          f"{ {key: val[:6] for key, val in sorted(by_shape.items())} }")
    print("ALL PASS" if ok else "FAILURES")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
```

Output relied on (exit 0):

```
self-test: follow() recovers all 91 word-side cycles (k = 2..6, m = 1..7) from their least elements
[map-side search: q odd <= 511, k = 2..10, a odd < min(2^(2 lam), 8192)]
  cycles (necklaces) 6, words (rotations) 7, cycles with q = 1: 0
  level pairs (cycle, j) with 1 <= j <= k, 2^j < m: 0
    s <= 0: 0; s > 0 with cap not binding: 0; s > 0 with cap binding: 0
  failures: run > 2^j 0, named position >= 2^(j lam) 0, q-form count 0, claim inequalities where the proof applies 0
  largest (named positions)/2^j, k, j: (0.0, 0, 0)
  largest (actual run)/2^j, k, j: (0.0, 0, 0)
  largest s/(eps(1-eps)(2^j+1)) where the cap does not bind (ratio, k, j, q, a_min, m): (-inf,)
  cap binds and the claim's first inequality fails: 0; first witness (k, j, q, a_min, m): None
  coverage of the author's legs at levels j <= min(m, 6), counted per word: occupancy pairs 9, with some a_i < 2^(j lam) 7, with two or more 2, of these with a repeated factor 0, with the bound attained 7; count pairs (2^j < m) 0, with a_min + 1 <= 2^(j lam) 0
  Lemma 1 modulo 2^(M + 1) at j <= min(m, 6): failing groups 0; words where modulo 2^(M + 2) some group separates: 0, by k: {}
  wider address, next j letters fix a_i modulo 2^(M + l): failing groups 0
  starting points tried: 5549920
  cycles found, by (k, m): (q, x_min) {(2, 1): [(7, 5)], (2, 2): [(47, 85)], (3, 1): [(5, 19)], (4, 1): [(47, 65)], (5, 1): [(13, 211)], (6, 1): [(59, 133)]}
ALL PASS
```

### aux_checks.py

Command used:

```
nice -n 19 uv run --no-sync --directory <the frozen checkout> python <the reviewer's scratch folder>/aux_checks.py
```

Command once filed, from the repository root:

```
nice -n 19 uv run --no-sync python wiki/theory/g0_cycles/L13483_equal_run_cycle_occupancy_floor/evidence/verify/refutation_review/aux_checks.py
```

```python
#!/usr/bin/env python3
"""Auxiliary checks for L13483: the 'Size of the bound' sentences, and a
witness for the evidence page's uniqueness sentence.

Part 1 (claim's own units, certified arb arithmetic, raising if undecided).
For each k in 2..K_MAX: lam = floor(k log2 3) from integers; the unique j with
4 lam <= 2^j < 8 lam; whether j <= k; and, when it is,
    D(k) = [k - 1 + j lam - (2^j + 1)/4] - [lam (log2 lam + 1) + k - 5/4] >= 0,
which is the step from the claim's second inequality to the Statement's
'Size of the bound' line. It also reports c(k) defined by
    lam (log2 lam + 1) + k - 5/4 = 1.585 k (log2 k + c(k)),
to compare with the card's 'about 1.585 k (log2 k + 1.7) bits', and checks
the proof's section-5 gloss that consecutive circuit starts differ by less
than one bit: 2^eps + 2^(-k) <= 2, so a_(i+1) < 2 a_i for every a_i >= 1.

Part 2. The evidence page says each primitive gap word with a positive cycle
'has exactly one such cycle, for one q'. Scaling a cycle of x -> (3x+q)/2 by
an odd c gives a cycle of x -> (3x+cq)/2 with the same parity word; the run
exhibits one census word with cycles for q and 3q.

Run from the repository root, with indep_census.py beside this file:
    nice -n 19 uv run --no-sync python wiki/theory/g0_cycles/\
L13483_equal_run_cycle_occupancy_floor/evidence/verify/refutation_review/\
aux_checks.py
"""

import sys
from fractions import Fraction

from flint import arb, ctx

from indep_census import Undecided, lam_of, word_cycle

K_MAX = 3000
PRECS = (128, 512, 2048)


def decide_nonneg(fn):
    """Return True if fn() >= 0 is certain, False if < 0 is certain."""
    for prec in PRECS:
        ctx.prec = prec
        value = fn()
        if value >= 0:
            return True
        if value < 0:
            return False
    raise Undecided(fn)


def part_one():
    """Check the 'Size of the bound' derivation for k = 2..K_MAX."""
    bad_j = []
    bad_d = []
    exact_zero = []
    c_values = {}
    c_min = [float("inf"), 0]
    one_bit_bad = []
    for k in range(2, K_MAX + 1):
        lam = lam_of(k)

        def slack():
            # 2 - 2^eps - 2^(-k) >= 0 makes a_(i+1) < 2 a_i for every a_i >= 1
            eps = k * arb(3).log() / arb(2).log() - lam
            return 2 - arb(2) ** eps - arb(2) ** (-k)

        if not decide_nonneg(slack):
            one_bit_bad.append(k)
    for k in range(2, K_MAX + 1):
        lam = lam_of(k)
        j = (4 * lam - 1).bit_length()
        assert 4 * lam <= (1 << j) < 8 * lam
        if j > k:
            bad_j.append(k)
            continue

        def gap():
            log2 = arb(2).log()
            lhs = k - 1 + j * lam - arb((1 << j) + 1) / 4
            rhs = lam * (arb(lam).log() / log2 + 1) + k - arb(5) / 4
            return lhs - rhs

        if lam & (lam - 1) == 0:
            # lam = 2^r: D(k) is rational, decide it exactly
            r = lam.bit_length() - 1
            exact = Fraction(4 * j * lam - (1 << j) - 4 * lam * (r + 1), 4)
            exact_zero.append((k, lam, j, exact))
            if exact < 0:
                bad_d.append(k)
        elif not decide_nonneg(gap):
            bad_d.append(k)
        ctx.prec = 128
        log2 = arb(2).log()
        bound = lam * (arb(lam).log() / log2 + 1) + k - arb(5) / 4
        c_k = float((bound / (arb(1585) / 1000 * k)
                     - arb(k).log() / log2).mid())
        if k >= 6 and c_k < c_min[0]:
            c_min[:] = [c_k, k]
        if k in (5, 6, 7, 10, 20, 50, 100, 1000, K_MAX):
            c_values[k] = c_k
    print(f"part 1: k = 2..{K_MAX}")
    print(f"  k with no j <= k in [4 lam, 8 lam): {bad_j}")
    print(f"  k where D(k) < 0: {bad_d}")
    print(f"  k with lam a power of 2, D(k) exact (k, lam, j, D): {exact_zero}")
    print("  c(k) with bound = 1.585 k (log2 k + c(k)): "
          + ", ".join(f"k={k}: {c:.4f}" for k, c in c_values.items()))
    print(f"  least c(k) over k = 6..{K_MAX} (value, k): {c_min}")
    print(f"  k where 2^eps + 2^(-k) > 2 (the 'less than one bit' "
          f"sentence fails for a_i = 1): {one_bit_bad}")
    return bad_d == [] and one_bit_bad == [] and all(k <= 4 for k in bad_j)


def part_two():
    """Exhibit a census word with integer cycles for q and for 3q."""
    k, word = 2, (0, 0, 1)
    orbit, q = word_cycle(k, word)
    scaled = [3 * x for x in orbit]
    y = scaled[0]
    for x in scaled[1:] + scaled[:1]:
        y = (3 * y + 3 * q) // 2 if y % 2 else y // 2
        assert y == x
    same_word = all((x % 2) == (z % 2) for x, z in zip(orbit, scaled))
    print(f"part 2: k = {k}, gap word {word}: reduced cycle q = {q}, "
          f"x_min = {min(orbit)}; the same parity word is a cycle of "
          f"x -> (3x + {3 * q})/2 through x_min = {min(scaled)}: {same_word}")
    return same_word


def main():
    """Run both parts and return the exit status."""
    ok = part_one()
    ok &= part_two()
    print("ALL PASS" if ok else "FAILURES")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
```

Output relied on (exit 0):

```
part 1: k = 2..3000
  k with no j <= k in [4 lam, 8 lam): [2, 3, 4]
  k where D(k) < 0: []
  k with lam a power of 2, D(k) exact (k, lam, j, D): [(41, 64, 8, Fraction(0, 1)), (81, 128, 9, Fraction(0, 1)), (162, 256, 10, Fraction(0, 1))]
  c(k) with bound = 1.585 k (log2 k + c(k)): k=5: 1.5142, k=6: 1.8608, k=7: 2.1321, k=10: 1.8739, k=20: 2.0923, k=50: 2.2520, k=100: 2.2568, k=1000: 2.2864, k=3000: 2.2921
  least c(k) over k = 6..3000 (value, k): [1.8608130001180458, 6]
  k where 2^eps + 2^(-k) > 2 (the 'less than one bit' sentence fails for a_i = 1): []
part 2: k = 2, gap word (0, 0, 1): reduced cycle q = 59, x_min = 217; the same parity word is a cycle of x -> (3x + 177)/2 through x_min = 651: True
ALL PASS
```
