---
name: theory/g0_cycles/L13496_collective_cycle_margin/evidence/verify/refutation_review/report
title: "Refutation review of claim L13496 (collective cycle margin)"
desc: |
  Refutation-charge whole-claim review of L13496 (collective cycle
  margin), examined 2026-11-29 by a fresh-context reviewer (Claude Opus
  5.5), not the author. Attacks: the counting recursion, the certificate
  recomputed by another construction, every transcendental comparison in
  exact rational intervals, the lemmas tested against the map, and a
  counterexample search in the maps (3x+q)/2. Findings on wording and on
  the evidence's account of its coverage, none in the statement field or
  the proof's steps. Verdict: refutation-failed.
tags: []
sources: []
created: 2026-11-29T11:13:03Z
updated: 2026-11-29T11:13:03Z
---

# Refutation review of claim L13496 (collective cycle margin)

***

## Subject

- **Reviewer role.** I am a fresh-context reviewer, not the author, and I was given only this assignment. Model: Claude Opus 5.5. I had no part in writing the claim, its proof or its evidence.
- **Frozen subject.** Frozen 2026-11-29 at 10:23:34Z. The repository-relative paths are:
  - `wiki/theory/g0_cycles/L13496_collective_cycle_margin/_index.md`: its `statement:` field and Statement section only;
  - `wiki/theory/g0_cycles/L13496_collective_cycle_margin/_proof.md`;
  - `wiki/theory/g0_cycles/L13496_collective_cycle_margin/evidence/_index.md`;
  - `wiki/theory/g0_cycles/L13496_collective_cycle_margin/evidence/main.py`.

  I read these in the frozen extraction `subject/` beside the assignment.

- **Claim scope and convention.** Clauses (a), (b) and (c) of the `statement:` field, under `[map: T]`: `T(x) = x/2` for even x and `(3x+1)/2` for odd x, on the positive integers. `theta = log2 3`. (H68) is the explicit hypothesis of the two sentences that begin "Under (H68)".
- **Independent reasoning.**
  - I checked the proof line by line, sections 1 to 10.
  - I recomputed every load-bearing integer and transcendental comparison by routes that differ from the author's.
  - I tested the proof's lemmas directly against iterates of T.
  - I searched for counterexamples in the models `x -> (3x+q)/2` for odd q from 1 to 61.
- **Code location and rerun.** The four programs whose final code is given below are filed beside this report: `review_certificate.py`, `review_lemmas.py`, `review_transcendental.py` and `review_qmodel.py`. Each uses only the Python standard library. Rerun each with:

  `nice -n 19 uv run --no-sync --directory <checkout at the frozen text> python <absolute path of the program>`

  I ran them from `<the reviewer's scratch folder>/`, with the checkout at `<the frozen checkout>`.

## Independence

- **Separation from authorship.** I am a separate agent with a fresh context. The commissioning message held only rules for running commands, paths and the role. It held no mathematical content and no opinion about the claim.
- **What I read.** `assignment.md`, `contract.md`, `subject/statement.md`, `subject/_proof.md`, `subject/evidence/_index.md` and `subject/evidence/main.py`, in full.
- **What I did not open.** No file of the checkout, no other claim, no library page (Barina, Khinchin, the flat-cycle ruling, L13498), and not the `tools` module that `main.py` imports. I did no web search and used no network.
  - At session start I was shown the organisation's general agent instructions. They contain nothing about this claim or its mathematics; I followed them only for how to run commands.
- **What I ran.**
  - The frozen evidence in the checkout, with the prescribed command line, with and without `--quick`. I added only the shell's `time` keyword in front and `; echo "exit status: $?"` after it.
  - My own four programs, with the checkout's interpreter, one at a time, under `nice -n 19`.
  - One early version of `review_transcendental.py` would not finish: it tried to compute `2^p` for a convergent numerator p near `10^20`. I stopped it, fixed it, and reran it. The filed code is the final version.
- **Unchanged subject.** I could not compare the extraction byte for byte with the checkout, because opening the checkout was forbidden. However, the evidence run printed exactly the check labels and counts that the extracted `main.py` produces (54 checks in full mode, 47 with `--quick`). So the program that ran is consistent with the text I read.
- **Excluded exposure.** None occurred.

## (a) Restatement

Convention `[map: T]`, as above, on the positive integers.

- A **cycle** is the set of points of one periodic orbit, each point counted once. `{1, 2}` is the trivial cycle.
- P is the union of the points of all other cycles, and `F(V) = #(P ∩ [1, V])` for real V.
- For a nontrivial cycle C:
  - n = |C|, and K is the number of odd points of C;
  - `eta_C = n - K theta`, and `z_C = min C`;
  - m is the number of maximal runs of consecutive odd points in cyclic order;
  - R is the largest first point of such a run divided by the smallest one;
  - C is **flat** when R ≤ m.
- **(H68):** every positive integer below `2^68` has 1 in its T-orbit.

The claim makes these assertions:

- **(a)** For every real V ≥ 1, `F(V) ≤ 10 V^(19/20)`. Unconditional.
- **(b1)** For every real Z ≥ 1, the sum of `eta_C` over the nontrivial cycles with `z_C ≥ Z`, each cycle counted once, is at most `(50/ln 2) Z^(-1/20)`. Unconditional.
- **(b2)** If (H68) holds, the sum of `eta_C` over all nontrivial cycles is strictly below 1/4. Consequently every nontrivial cycle, whatever K is, has `n = ceil(K theta)` and `ceil(K theta) - K theta < 1/4`.
- **(c1)** Put `B(K) = (50 · 10^(1/19) / ln 2) · (2 log2(2K) / K)^(1/380)`. Every flat nontrivial cycle has `eta_C < B(K)`. Unconditional.
- **(c2)** B decreases for K ≥ 2 and tends to 0.
- **(c3)** The set of the K that occur as odd-step counts of flat nontrivial cycles has natural density 0. Unconditional.
- **(c4)** If (H68) holds, every flat nontrivial cycle has `ceil(K theta) - K theta < min(1/4, B(K))`.
- **Scope.** Only (b2) and (c4) use (H68). The Statement section adds that nothing here asserts that a nontrivial cycle exists.

The `statement:` field and the Statement section say the same thing mathematically (see F12).

## (b) Checklist verdicts

| Item | Verdict | Basis |
|---|---|---|
| "almost all" quietly upgraded to "all" | **Pass** | (c3) stays a density-zero statement. The "every cycle" of (b2) comes from a bound on a sum of positive terms, not from a density statement. |
| Induction that presupposes termination | **Pass** | The induction for (a) is on `floor(log_3 V)`, with base V < 3. The induction for `F_j ≤ b_j` is on j. Lemma 6.1 uses (H68) directly and assumes no orbit terminates. |
| Probabilistic or averaging heuristics presented as proofs | **Pass** | Lemma 3.1 is a deterministic inequality on a finite binomial sum (an exponential tilt). It is proved in exact integers. |
| Circular use of a statement equivalent to the claim | **Pass** | Section 7's tail uses (a), which is proved independently in section 3. Nothing cites the claim itself. |
| Exceptional sets dropped from density arguments | **Pass** | In Step 6 the K below `K_2` are counted as at most `K_2` elements and are not dropped. |
| Finite verification cited as more than base-case coverage | **Pass** | (H68) enters only as `F_j = 0` for j ≤ 66 (Lemma 6.1), which is base-case coverage. The section-7 sum is an exact evaluation of explicitly defined integers that are proved to bound `F_j`. It is not a sample of the claim. |
| Convergence of a relaxed or averaged system standing in for the actual objects | **Pass** | The `b_j` are proved upper bounds for `F_j`, the counts of the actual set P. No model system is substituted. |
| 2-adic conjugacy misuse (repository addition) | **Pass** | Lemma 2.1 is stated and proved for integers modulo `2^j` by integer arithmetic. No statement about the shift on Z_2 is transported. |
| Model-class transport instead of entailment | **Inapplicable** | No axiom system or certificate class is extended. |
| Uniformity over an infinite family from finitely many instances | **Pass** | The constants of Lemma 3.1 (all j), of (a) (all V) and of B(K) (all K) are proved analytically. The evidence's j ≤ 400 checks only accompany the proof (F1). |
| Extremal claims audited in the claim's own units | **Pass** | I checked the crossing `K_*` by comparing B(K) with 1/4 at bracketing K, in K's own units (F8). I checked the 1/4 bound through the exact mass bound and ln 2 (F3). |
| Consequence sentences are claim surfaces | **Pass** | I attacked each "hence/so" separately: (b2)'s hence (F5); (c4) (F6); and in section 9, "forces K > 2·10^950 log2(2K)", "a single crossing", "adds nothing to claim (b)", "does not exclude these K", "below 4 ln 2 gives n = ceil(K theta)", and "between 6 and 7" (F8). |
| Carry hypotheses actually used | **Pass** | (H68) is carried in both sentences that use it and appears nowhere else (F7). |
| A composition inherits its unproved premises | **Pass** | No other claim is consumed (part (e)). |
| Reproducibility notes are claims | **Pass, with minor notes** | I reran the evidence both ways; both exited 0 with every check passing. See F9 (coverage overstated for remark 2) and F11 (quick-mode timing). |
| Verifier quotations are claims | **Inapplicable** | The card's standing text is outside my subject, and the subject quotes no verifier ruling. |
| Verdict words spelled in full | **Pass** | They are written in full in this report. |
| Certified-bracket functions fail loudly | **Pass** | `o_star` raises when there is no threshold. `rational_points` raises when a word does not close. The floor table demands decided ball comparisons. In the flat bisection, every update follows a certified comparison and the final bracket is itself a certified comparison. `ball_truncated` returning `None` affects only printed labels. |
| A harness leg with no failing input is decoration | **Minor finding (F10)** | The pair-map control, the four fixtures and "induction closes" are fixed facts with no failing input. None is load-bearing. Every load-bearing leg has a failing input. |
| A gate that reads caches instead of re-running | **Pass** | `main.py` reads no files and recomputes everything each run, and I reran it. |
| Correlated samples before statistical inference | **Inapplicable** | No statistical inference is made. |
| Each check matched to its coverage (evidence contract) | **Pass, with minor note** | See F9. |

## (c) Weakest steps, re-derived

**W1. The counting recursion (Lemmas 3.1 and 3.2).**

Take real V ≥ 1 and `j = floor(log2 V)`, so `2^j ≤ V < 2^(j+1)`.

- T permutes each cycle, and distinct cycles are disjoint. So `T^j` is injective on P and maps P into P.
- The points x of P in `[1, V]` with `T^j(x) < V/3` therefore map injectively into `P ∩ [1, V/3]`. There are at most `F(V/3)` of them.
- For the other points, write o for the number of odd steps among the first j. Then `2^j T^j(x) = 3^o x + c`, where c is a sum of `3^(o-a) 2^(s_a)` over the odd positions `s_a`.
- Putting the odd steps last maximizes c, which gives `c ≤ 2^(j-o) (3^o - 2^o)`. I checked by enumeration that this cap is attained for every (j, o) with j ≤ 12.
- With `x < 2^(j+1)` this gives `T^j(x) < 3^(o+1)`. Since `T^j(x) ≥ V/3`, it follows that `3^(o+2) > V ≥ 2^j`.
- The parity word, and so o, depends only on x modulo `2^j`, and words and classes correspond one to one. A class meets `[1, V]` in at most two integers. So this part has at most `2 · sum(binom(j, o) : 3^(o+2) > 2^j)` points.
- Tilting with `s = 17/10` bounds that sum by `s^2 ((1+s) s^(-log_3 2))^j ≤ 2.89 · 2^(0.95 j)`.
  - This is the tightest constant in the proof. In log2 terms its margin per step is 3.924e-5 bits with the true `log_3 2`, and 1.646e-5 bits with the rational stand-in 6309/10000.
  - The proof certifies it by the exact comparison `27^10000 < 2^9500 · 17^6309 · 10^3691`, which I confirmed.
- So `F(V) ≤ F(V/3) + 5.78 V^0.95`. The induction closes because `10 · 3^(-19/20) ≤ 4` (from `3^19 · 2^20 ≥ 5^20`). The base case is `F = 0` on `[1, 3)`.

**W2. The section-7 certificate.**

Put `V_j = 3 · 2^j`.

- The integers of `[1, V_j]` in one class modulo `2^j` are r, `r + 2^j` and `r + 2^(j+1)`. These lie in three distinct residues modulo 3, so one of them is a multiple of 3. A multiple of 3 is never in P (section 1.5: `2^(h+1) x = 3u + 1`). So each class holds at most two points of P.
- For `x ≤ V_j`, the cap gives `T^j(x) < 3^o (3 + 2^(-o))`. So a point with `T^j(x) > V_(j-d)` has `o ≥ o_*(j, d)`. The points with `T^j(x) ≤ V_(j-d)` inject into `P ∩ [1, V_(j-d)]`.
- Hence `F_j ≤ F_(j-d) + 2 · tail(o_*(j, d))`, with `F_j = 0` for j ≤ 66 under (H68), because `V_66 < 2^68`.
- `sum over P of 1/x = integral of F(V) V^(-2) dV`. That integral is at most `sum over j ≥ 67 of F_j / V_j`, because `F ≤ F_j` on `[V_(j-1), V_j]` and the integral of `V^(-2)` over that interval is exactly `1/V_j`.
- The terms j ≥ 401 come from (a) and total less than `300/2^20`.
- Recomputed independently, the total is at most 0.683813. This is below 685/1000, which is below 56/81, which is below ln 2. The spare is 1.3466 % of ln 2.
- The step is tight in its hypothesis: with a floor of `2^67` the same bound is 0.695674 > ln 2 (F4).

**W3. The flat clause (section 8, Steps 1, 2, 3 and 6).**

- Flatness puts all m run starts in `[1, m z]`. So `m ≤ F(m z) ≤ 10 (m z)^(19/20)`, which gives `z ≥ 10^(-20/19) m^(1/19)`.
- If z ≤ K, every run start is at most `K^2`. A run of length k starting at y has `2^k ≤ y + 1`, so `k ≤ 2 log2(2K)` and `m ≥ K / (2 log2(2K))`.
- If z > K, the bound `z ≥ z_0(K)` is immediate.
- Section 5's bound with Z = z gives `eta_C < (50 / ln 2) z^(-1/20) ≤ B(K)`.
- Density: B tends to 0. So for large K, `ceil(K theta) - K theta = eta_C < epsilon`. Such K are spaced at least `g(epsilon)` apart, and `g(epsilon)` tends to infinity because theta is irrational.

## (d) Strongest attack

**Target.** The (b2) certificate. It is where the hypothesis, the counting and the computation meet, and its spare is only 1.35 % of ln 2.

**Attacks and why each failed:**

1. **Off-by-one in the threshold.** I tried strict against non-strict, `V_(j-d)` against `V_(j-d+1)`, and the extra `-1` dropped in (2b).
   - I derived the sharp admissibility condition separately from the exact cap: `3^(o+1) 2^o + 3^o - 2^o > V_(j-d) 2^o`.
   - It gives the same least o as the proof's predicate at all 1336 pairs (j, d) with 67 ≤ j ≤ 400 and 1 ≤ d ≤ 4. The two certificates are equal.
   - Exhaustively for j ≤ 16, all 455,116 triples (j, d, x) with `T^j(x) > V_(j-d)` satisfy `o_j(x) ≥ o_*`. Of these, 99,124 sit exactly at `o_*`, so the threshold could not be raised.
2. **The two-per-class step.** It holds for T by section 1.5. It is exactly where models with 3 | q differ: the cycle `{3, 6}` of `(3x+3)/2` contains 3.
3. **The hypothesis boundary.** `V_66 < 2^68 ≤ V_67` is used correctly. The interval `[V_66, 2^68)` is not exploited, which is conservative.
4. **A shared mistake in both of the author's constructions.** Both share the predicate, the factor 2, `V_j` and the recursion. My route differs in four ways:
   - a descending search with an explicit check that the predicate is monotone;
   - binomials by the multiplicative recurrence;
   - tails as complements of prefix sums;
   - one integer numerator over `3 · 2^400`.

   The mathematical inputs are tested against the map, as in attack 1. My result is 0.68352701449828674960…, which matches the author's 0.68352701449828… in every printed digit.
5. **Rounding directions.** I checked every one:
   - the tail bound, from `2^(1/20) > 31/30`;
   - `300/2^20 < 1/1000`;
   - `685/1000 < 56/81`;
   - 56/81 as a lower partial sum of ln 2 (I also bracketed ln 2 from both sides by exact rationals);
   - the final `mass/(4 ln 2) < 1/4`.
6. **Counterexample models for clause (a).** No counterexample exists in the models `(3x+q)/2`, q odd from 1 to 61 (F13). Moreover, no counterexample to (a) can exist at any V ≤ 10^20 in any model, because there F(V) ≤ V ≤ 10 V^(19/20).

No attack succeeded.

## (e) Dependencies

**No claim of the corpus is consumed as a premise.** I checked this against the frozen text. Every outside reference is classified below.

| Reference | Where | Classification |
|---|---|---|
| Flat-cycle ruling page ("these are the conventions of…") | Statement section | Terminology only. m, R and flatness are fully defined in the statement itself, without appeal to that page. Its gloss "flat-cycle exclusion at exponent one" asserts nothing used by the proof. |
| Barina 2020 report | Proof section 6 | The source named for (H68). (H68) is an explicit hypothesis of (b2) and (c4), not a premise; it is assumed, not certified. |
| Barina 2025 report (below `2^71`) | Proof section 6 | Explicitly not used. Only the floor-table row f = 71 mentions it, and that row is outside the proof. |
| Khinchin, Theorems 8 and 9 | Proof section 9, remark 2 | A remark the proof does not use. I checked the remark's numbers independently anyway (F8). The proof does not rest on them. |
| "rational cycles of the claim L13498 family" | Comment in `main.py` | Generates test fixtures for Lemma 4.1 in the evidence only. The code checks that each fixture closes and raises otherwise. Lemma 4.1 is proved in full in section 4. |
| `tools` (Checker, evidence_parser) | `main.py` import | Harness infrastructure, not a mathematical premise. |

**How (H68) is used.** It enters only through Lemma 6.1 (no point of P below `2^68`). That feeds the initial values `b_j = 0` for j ≤ 66 in section 7, and Step 7 of section 8.

- (a), section 5 (b1), Lemmas 7.1 and 7.2, the tail, and Steps 1–6 of section 8 do not use it.
- Step 6's "as at the end of section 7" reuses only the integer argument that a margin in (0, 1) forces `n = ceil(K theta)`, not the (H68) result.
- So (H68) enters only as the stated hypothesis of the two sentences that begin "Under (H68)", and only in the stated form: that the T-orbit of every positive integer below `2^68` contains 1.

**Dependency reading.** This is the frozen text. I did not consult the live ledger, because it was not supplied. Since nothing is consumed, no standing is needed.

## Findings

**F1. Clause (a) is correct, with exact constants.**

- `3^6309 < 2^10000` holds.
- `27^10000 < 2^9500 · 17^6309 · 10^3691` holds. Its margin is 1.646e-5 bits per unit of j; the unrounded constant has 3.924e-5 bits.
- `3^19 · 2^20 ≥ 5^20` holds.
- Lemma 3.1 holds exactly for every j ≤ 1200. The largest value of `(tail / (2.89 · 2^(0.95 j)))^20` for j < 900 is 4.84e-9, at j = 3; that is a ratio of about 0.385.
- I tested sections 1.6, 2.1 and 2.2 and (2a)/(2b) directly against T (`review_lemmas.py`):
  - section 1.6 for every odd x ≤ 2·10^5;
  - Lemma 2.1 with random representatives below `2^94`, j ≤ 14;
  - Lemma 2.2 on 3000 random x below `2^200` with j ≤ 120, plus the cap being attained for j ≤ 12;
  - (2a) and (2b) on 393,213 pairs (j, x).
- **Observation.** `V ≤ 10 V^(19/20)` exactly when `V ≤ 10^20 ≈ 2^66.4`. So below 10^20, (a) already follows from F(V) ≤ V. No finite computation below 10^20 can test (a); its content rests entirely on the proof. This is not a defect, and the subject does not claim otherwise.

**F2. Clause (b1) is correct.**

- `sum of 1/x over P ∩ [Z, ∞)` equals the integral over V ≥ Z of `#(P ∩ [Z, V]) V^(-2)`, by exchanging sum and integral for nonnegative terms.
- That is at most the integral of `10 V^(-21/20)`, which is `200 Z^(-1/20)`.
- Multiplying by `1/(4 ln 2)` gives `(50/ln 2) Z^(-1/20)`.
- "Each cycle once" is sound because distinct cycles are disjoint.
- **Cosmetic slip.** Section 5 says "every finite set of them has sum of eta_C < …". For the empty set, with `P ∩ [Z, ∞)` empty, this reads 0 < 0, which is false. It should say "every nonempty finite set", or use ≤. The conclusion "at most" is unaffected.

**F3. The certificate of (b2) is reproduced.**

- The sum over j = 67 … 400 of `b_j / V_j` is 0.68352701449828674960…, strictly between 683/1000 and 684/1000.
- `b_67 = 7349199705890754448`; `b_68 = 18700603884912861120`.
- The predicate is monotone in o at every (j, d).
- The sharp-cap thresholds equal the proof's thresholds everywhere (0 differing pairs).
- Only the drops d = 1 and d = 2 ever attain the minimum (211 and 124 times). Drops 3 and 4 are harmless but never used.
- The total, with the tail, is at most 0.683813 < 0.685 < 56/81 < ln 2. The spare fraction is 0.013466.

**F4. The hypothesis floor is tight, which is not a defect.** Floor `2^67` gives 0.695674 > ln 2; floor `2^68` gives 0.683813 < ln 2. So (b2) needs (H68) at full strength. The proof uses exactly that and claims nothing for weaker floors. All nine floor-table truncations pinned in `main.py` are reproduced, and each one is decided against ln 2 and against 4 ln 2.

**F5. The step from the total to every cycle is correct.**

- Each `eta_C > 0` (Lemma 4.1 (ii)) and the sum is below 1/4. So each `eta_C` lies in (0, 1/4).
- K ≥ 1, and `3^K` is never a power of 2, so K·theta is not an integer.
- The integer n lies in `(K theta, K theta + 1/4)`. So `n = ceil(K theta)` and `ceil(K theta) - K theta = eta_C < 1/4`.

**F6. Clause (c) is correct.**

- Steps 1–4 re-derived as in W3.
- Step 3's case z > K holds: `z_0(K) < (K/2)^(1/19) < K < z`.
- K = 1 lands in that case.
- `B(1) = B(2)`, because `2 log2(2K)/K = 2` at both K = 1 and K = 2. So "decreases for K ≥ 2" is the correct starting point. The derivative of `ln(2K)/K` is negative for `K > e/2`.
- B is strictly decreasing on the sample K = 2, 3, 4, 5, 10, 100, 10^6, 10^30 and 10^300, using certified enclosures.
- The density argument assumes only that theta is irrational and that B tends to 0. It counts the exceptional K.

**F7. (H68) is used only where stated (see part (e)).**

**F8. The section 9 remarks are each correct.**

- `50 · 10^(1/19) / ln 2` lies in (81.42, 81.43), so it exceeds 81.
- `324^2 > 10^5`, so `(1/324)^380 < 10^(-950)`.
- B(K) > 1/4 at K = 10^958, 4·10^958 and 4807·10^955. B(K) < 1/4 at 4808·10^955, 5·10^958 and 10^959. So `K_*` lies in `(4.807, 4.808) · 10^958`, inside the stated `(4, 5) · 10^958`. A single crossing follows from monotonicity and continuity.
- Remark 2:
  - the certified continued fraction of theta begins `[1; 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1, 1, 55, …]`;
  - q_3 = 5 and q_4 = 12;
  - odd convergents lie above theta (exactly, from `2^p` against `3^q`, for k ≤ 9; by the interval for k ≤ 38);
  - `0 < p_k - q_k theta < min(1/4, 1/q_(k+1))` for odd k = 3 … 37;
  - `B(K) ≥ 81 K^(-1/380) > 1/K` holds analytically.
- `(50/ln 2) · 2^(-68/20)` lies in (6.83, 6.84).
- "A bound below 4 ln 2 gives n = ceil(K theta)" is correct: the total margin is below 1 and each margin is positive.

**F9. The evidence coverage is overstated slightly (minor reproducibility-note defect).** Section 10 of the proof says the evidence checks "the table and the remarks of section 9". `main.py` has no continued-fraction code, and none of its 54 check labels concerns convergents. So remark 2 is unchecked by the evidence. The remark is not load-bearing. The fix is to add a check, or to write "remarks 1 and 3".

**F10. Some harness legs have no failing input (minor; none load-bearing).**

- The pair-map control passes on every run: `pair(pair(x)) = x` holds for every x by construction, and `2^70 > 10^20` is a constant.
- The four fixture legs and "induction closes: 10 (2/5) + 6 ≤ 10" are also fixed facts. These are demonstrations, not tests.
- The load-bearing legs can fail:
  - the lemma legs fail for the `(3x+q)/2` maps (F13 gives witnesses);
  - the bracket and the pinned digits fail on any change to `b_j`;
  - the two-construction agreement fails on any divergence between them;
  - the floor rows fail if a truncation or a decision changes;
  - the "d = 1 alone" and "three per class" controls would fail if those weaker inputs already gave a mass below ln 2.

**F11. Runtime note (immaterial).** The full run took 1.85 s of wall time, matching "about 2 s". The `--quick` run took 1.12 s, against the docstring's "under 1 s". Both figures include uv start-up and ran at nice 19, so they depend on the machine.

**F12. The `statement:` field and the Statement section agree.**

- The section adds: "cycles with the same n and K included", "nothing here asserts that a nontrivial cycle exists", a link for the conventions, and "Barina … supplies it; see Standing". None of these changes the mathematics.
- **Flag for the grader.** The field's relative clause "(H68), which the published verification below 2^68 supplies" is an attribution to an outside computation that the proof does not establish. Section 6 says plainly that it is not audited. The conclusions that depend on (H68) are correctly marked "Under (H68)", so no conditional conclusion is presented as unconditional. Per the assignment, the attribution itself is outside my subject.

**F13. The `(3x+q)/2` models give no counterexample.**

- For q odd from 1 to 61, I found every cycle that has a point ≤ 20000, counting all cycles, including `{q, 2q}`.
- The analog of (a) holds: the worst `F_q(V) / (10 V^(19/20))` is 0.1035, at q = 1, V = 2.
- The analog of (b1) holds over the cycles found: the worst ratio is 0.2456, at q = 55, Z = 1.
- The analog of (c1) holds: no flat cycle has `eta ≥ B(K)`.
- The q-form of the product identity in Lemma 4.1 (i) holds on every cycle found.
- **Proof steps that fail in these models, with the first witness found** (q, then the data):
  - Lemma 2.2's cap fails at q = 3, x = 3, j = 1: c = 3 > 1.
  - (2a) fails at q = 15, x = 3, j = 1: T(3) = 12 ≥ 9, and 3 lies in the cycle `{3, 12, 6}`.
  - Section 1.5 fails at q = 3: the cycle `{3, 6}`.
  - Lemma 4.1 (i) in its q = 1 form fails at q = 3 on `{3, 6}`.
  - Lemma 4.1 (iv) in its q = 1 form fails at q = 3 on `{3, 6}`: eta = 0.415, which exceeds `0.5 / (4 ln 2) = 0.180`.
- So the proof's q = 1 steps are exactly where these models differ, and clause (a) cannot fail in them at any V ≤ 10^20 (F1).

**F14. Independent routes.**

- **Author's routes.**
  - Linear ascending search for `o_*` with cumulative tails from `math.comb`.
  - Bisection for `o_*` with each tail summed directly from `math.comb`.
  - Transcendental comparisons in arb balls.
- **My routes.**
  - A descending search, with monotonicity of the predicate checked explicitly.
  - Binomials by the multiplicative recurrence, tails as complements of prefix sums, and one integer numerator.
  - A sharp-cap threshold derived separately from the exact cap.
  - An exhaustive test of the threshold against the map.
  - Logarithms bracketed by exact rationals: fixed-point artanh series with floor and ceiling rounding and an explicit remainder.
- **Bug classes covered.**
  - An off-by-one in `o_*`: the descending and ascending searches agree only if the predicate is monotone, which I checked; strict against non-strict is settled by the sharp cap.
  - A binomial-library fault: I used a different primitive.
  - A wrong tail range: complement against direct sum.
  - Fraction accumulation: a single integer numerator instead.
  - A fault in the ball library: exact rational series instead.
- **Shared by all routes.** The recursion of Lemma 7.2. I verified it mathematically and tested it against T for j ≤ 16.

## Evidence rerun (frozen program)

`nice -n 19 uv run --no-sync --directory <the frozen checkout> python wiki/theory/g0_cycles/L13496_collective_cycle_margin/evidence/main.py`

- **Full run.** `ALL CHECKS PASS (54 checks)`, exit status 0, 1.85 s wall. Printed values:
  - `sum_(j=67..400) b_j / V_j = 0.68352701449828...`
  - `certified mass bound 0.683813...`
  - `K_* lies in (4.807... * 10^958, 4.807... * 10^958)`
  - `(1+s) s^(-log_3 2) = 1.9318201..., 2^(19/20) = 1.9318726...`
  - `drops d = 1, 2 alone give the same sum: True`
- **With `--quick`.** `ALL CHECKS PASS (47 checks)`, exit status 0, 1.12 s wall.

## Programs

The final code of every program my verdict relies on follows, each with the command that reruns it and the output I rely on.

### review_certificate.py

Command:

`nice -n 19 uv run --no-sync --directory <the frozen checkout> python <the reviewer's scratch folder>/review_certificate.py`

```python
#!/usr/bin/env python3
"""Independent recomputation of the section-7 certificate of claim L13496.

Route (differs from both constructions of the frozen evidence):
- binomial rows by the multiplicative recurrence C(j, o+1) = C(j, o)(j-o)/(o+1),
  not math.comb;
- the threshold o_*(j, d) by a DESCENDING search from o = j + 1, together
  with an explicit check that the defining inequality is monotone in o
  (false below o_*, true from o_* on), so the least o is certified;
- each upper tail as the complement 2^j minus a prefix sum of the row;
- the total as one integer numerator over the common denominator 3 * 2^400,
  compared with the bracket by integer cross-multiplication.

Second threshold: from the exact cap of Lemma 2.2,
2^o T^j(x) <= 3^(o+1) 2^o + 3^o - 2^o for x <= V_j, a class with o_j = o
can only reach T^j(x) > V_(j-d) if 3^(o+1) 2^o + 3^o - 2^o > V_(j-d) 2^o.
The least such o is >= the proof's o_*, so its certificate must be <= the
proof's. Both are printed.

Also: every integer comparison of the proof (Lemma 3.1, the induction, the
tail, the total, remark 1), Lemma 3.1 for j <= 1200, the floor table and
the two controls, with ln 2 bracketed by exact partial sums of
2 artanh(1/3) (lower: partial sum; upper: partial sum + geometric remainder).
"""

import sys
from fractions import Fraction

LAST = 400
DROPS = (1, 2, 3, 4)
FAILURES = []


def check(label, ok):
    print(f"  [{'ok' if ok else 'FAIL'}] {label}")
    if not ok:
        FAILURES.append(label)


def binomial_row(j):
    row = [1]
    for o in range(j):
        row.append(row[-1] * (j - o) // (o + 1))
    return row


def proof_holds(j, d, o):
    # 3^o (3 * 2^o + 1) >= V_(j-d) 2^o with V_i = 3 * 2^i
    return 3**o * (3 * 2**o + 1) >= 3 * 2 ** (j - d) * 2**o


def sharp_holds(j, d, o):
    # 3^(o+1) 2^o + 3^o - 2^o > V_(j-d) 2^o  (strict: T^j(x) > V_(j-d) possible)
    return 3 ** (o + 1) * 2**o + 3**o - 2**o > 3 * 2 ** (j - d) * 2**o


def least_by_descent(holds, j, d):
    o = j + 1
    if not holds(j, d, o):
        raise ArithmeticError(f"no threshold at o = j + 1 for j = {j}, d = {d}")
    while o > 0 and holds(j, d, o - 1):
        o -= 1
    return o


def certificate(zero_through, holds, drops=DROPS, per_class=2, monotone_check=False):
    """Return (numerator over 3 * 2^LAST, bounds dict)."""
    bounds = {}
    monotone_bad = 0
    for j in range(zero_through + 1, LAST + 1):
        row = binomial_row(j)
        prefix = [0]
        for value in row:
            prefix.append(prefix[-1] + value)
        if prefix[j + 1] != 2**j:
            raise ArithmeticError(f"row {j} does not sum to 2^j")
        best = None
        for d in drops:
            o = least_by_descent(holds, j, d)
            if monotone_check:
                monotone_bad += sum(
                    holds(j, d, t) != (t >= o) for t in range(0, j + 2)
                )
            tail = 2**j - prefix[o]
            previous = bounds[j - d] if j - d > zero_through else 0
            value = previous + per_class * tail
            best = value if best is None else min(best, value)
        bounds[j] = best
    numerator = sum(b << (LAST - j) for j, b in bounds.items())
    return numerator, bounds, monotone_bad


def decimals(numerator, denominator, digits):
    scaled = numerator * 10**digits // denominator
    return f"{scaled // 10**digits}.{scaled % 10**digits:0{digits}d}"


def ln2_bracket(terms=60):
    # ln 2 = 2 artanh(1/3) = sum_{i>=0} 2 / ((2i+1) 3^(2i+1)), positive terms
    partial = sum(Fraction(2, (2 * i + 1) * 3 ** (2 * i + 1)) for i in range(terms))
    # remainder < first omitted term / (1 - 1/9)
    first = Fraction(2, (2 * terms + 1) * 3 ** (2 * terms + 1))
    return partial, partial + first * Fraction(9, 8)


def main():
    denominator = 3 << LAST
    ln2_lo, ln2_hi = ln2_bracket()
    print("Integer comparisons of the proof")
    check("3^6309 < 2^10000 (log_3 2 > 6309/10000)", 3**6309 < 2**10000)
    check(
        "27^10000 < 2^9500 * 17^6309 * 10^3691",
        27**10000 < 2**9500 * 17**6309 * 10**3691,
    )
    check("3^19 * 2^20 >= 5^20", 3**19 * 2**20 >= 5**20)
    check("10 * (2/5) + 6 <= 10", 10 * Fraction(2, 5) + 6 <= 10)
    check("2 * (17/10)^2 = 289/50 < 6", 2 * Fraction(17, 10) ** 2 < 6)
    check("31^20 < 2 * 30^20", 31**20 < 2 * 30**20)
    check("300000 < 2^20", 300000 < 2**20)
    check("685 * 81 = 55485 < 56000", 685 * 81 == 55485 < 56000)
    check("56/81 = 2/3 + 2/81", Fraction(2, 3) + Fraction(2, 81) == Fraction(56, 81))
    check("56/81 < ln 2 (exact lower partial sum of 2 artanh(1/3))", Fraction(56, 81) < ln2_lo)
    check("324^2 > 10^5", 324**2 > 10**5)
    check("V_66 = 3*2^66 < 2^68 <= 3*2^67 = V_67", 3 * 2**66 < 2**68 <= 3 * 2**67)
    check("(20/19)(1/20) = 1/19 and (1/19)(1/20) = 1/380",
          Fraction(20, 19) * Fraction(1, 20) == Fraction(1, 19)
          and Fraction(1, 19) * Fraction(1, 20) == Fraction(1, 380))

    print("Lemma 3.1 for j = 0..1200 (twentieth powers), tightest ratio")
    bad = 0
    worst = (0.0, None)
    for j in range(0, 1201):
        # least o with 3^(o+2) > 2^j by ascending integer search
        o0 = 0
        while 3 ** (o0 + 2) <= 2**j:
            o0 += 1
        row = binomial_row(j)
        tail = sum(row[o0:])
        if not ((100 * tail) ** 20 <= 289**20 * 2 ** (19 * j)):
            bad += 1
        ratio = (100 * tail) ** 20 / (289**20 * 2 ** (19 * j)) if j < 900 else None
        if ratio is not None and ratio > worst[0]:
            worst = (ratio, j)
    check("sum_{3^(o+2) > 2^j} C(j, o) <= (289/100) 2^(19j/20), j <= 1200", bad == 0)
    print(f"  largest (tail / (2.89 * 2^(0.95 j)))^20 for j < 900: {worst[0]:.3e} at j = {worst[1]}")

    print("Certificate, proof threshold, descending search, complement tails")
    numerator, bounds, monotone_bad = certificate(66, proof_holds, monotone_check=True)
    check("threshold inequality monotone in o for every (j, d), j = 67..400", monotone_bad == 0)
    check(
        "683/1000 < sum_{j=67}^{400} b_j / V_j < 684/1000",
        683 * denominator < 1000 * numerator < 684 * denominator,
    )
    print(f"  sum = {decimals(numerator, denominator, 20)}...")
    print(f"  b_67 = {bounds[67]}, b_68 = {bounds[68]}, b_100 = {bounds[100]}")
    print(f"  b_400 has {bounds[400].bit_length()} bits; sum of all b_j = {sum(bounds.values())}")
    check("b_j nondecreasing", all(bounds[j] <= bounds[j + 1] for j in range(67, 400)))
    tail = Fraction(300, 2**20)
    total = Fraction(numerator, denominator) + tail
    check("sum + 300/2^20 < 685/1000", total < Fraction(685, 1000))
    check("685/1000 < ln 2 (so the margin total is < 1/4)", Fraction(685, 1000) < ln2_lo)
    spare_lo = (ln2_lo - total) / ln2_hi
    spare_hi = (ln2_hi - total) / ln2_lo
    print(f"  spare fraction (ln 2 - bound)/ln 2 in [{float(spare_lo):.6f}, {float(spare_hi):.6f}]")

    print("Certificate with the sharp cap of Lemma 2.2 (must be no larger)")
    sharp_numerator, sharp_bounds, _ = certificate(66, sharp_holds)
    print(f"  sharp sum = {decimals(sharp_numerator, denominator, 20)}...")
    check("sharp certificate <= proof certificate", sharp_numerator <= numerator)
    check("sharp b_j <= proof b_j for every j",
          all(sharp_bounds[j] <= bounds[j] for j in bounds))
    differ = sum(
        least_by_descent(sharp_holds, j, d) != least_by_descent(proof_holds, j, d)
        for j in range(67, LAST + 1) for d in DROPS
    )
    print(f"  (j, d) pairs where the sharp threshold exceeds the proof threshold: {differ}")

    print("Drops: which d attain the minimum")
    used = {}
    for j in range(67, LAST + 1):
        row = binomial_row(j)
        prefix = [0]
        for value in row:
            prefix.append(prefix[-1] + value)
        for d in DROPS:
            o = least_by_descent(proof_holds, j, d)
            previous = bounds[j - d] if j - d > 66 else 0
            if previous + 2 * (2**j - prefix[o]) == bounds[j]:
                used[d] = used.get(d, 0) + 1
    print(f"  number of j at which drop d attains the minimum: {dict(sorted(used.items()))}")

    print("Floor table rows (b_j = 0 through j = f - 2) and controls")
    for f in (71, 68, 67, 66, 64, 60, 50, 40, 22):
        num, _, _ = certificate(f - 2, proof_holds)
        value = Fraction(num, denominator) + tail
        below_one = value < ln2_lo
        above_one = value > ln2_hi
        below_four = value < 4 * ln2_lo
        above_four = value > 4 * ln2_hi
        decided = (below_one or above_one) and (below_four or above_four)
        print(
            f"  floor 2^{f}: {decimals(value.numerator, value.denominator, 6)}..."
            f" below ln 2: {below_one}, below 4 ln 2: {below_four}, decided: {decided}"
        )
    single, _, _ = certificate(66, proof_holds, drops=(1,))
    three, _, _ = certificate(66, proof_holds, per_class=3)
    v1 = Fraction(single, denominator) + tail
    v3 = Fraction(three, denominator) + tail
    print(f"  control d = 1 only: {decimals(v1.numerator, v1.denominator, 6)}..., above ln 2: {v1 > ln2_hi}")
    print(f"  control 3 per class: {decimals(v3.numerator, v3.denominator, 6)}..., above ln 2: {v3 > ln2_hi}")
    pair, _, _ = certificate(66, proof_holds, drops=(1, 2))
    print(f"  drops (1, 2) alone give the same sum: {pair == numerator}")

    print(f"{'ALL PASS' if not FAILURES else 'FAILURES: ' + str(FAILURES)}")
    return 1 if FAILURES else 0


if __name__ == "__main__":
    sys.exit(main())
```

Output (exit status 0):

```
Integer comparisons of the proof
  [ok] 3^6309 < 2^10000 (log_3 2 > 6309/10000)
  [ok] 27^10000 < 2^9500 * 17^6309 * 10^3691
  [ok] 3^19 * 2^20 >= 5^20
  [ok] 10 * (2/5) + 6 <= 10
  [ok] 2 * (17/10)^2 = 289/50 < 6
  [ok] 31^20 < 2 * 30^20
  [ok] 300000 < 2^20
  [ok] 685 * 81 = 55485 < 56000
  [ok] 56/81 = 2/3 + 2/81
  [ok] 56/81 < ln 2 (exact lower partial sum of 2 artanh(1/3))
  [ok] 324^2 > 10^5
  [ok] V_66 = 3*2^66 < 2^68 <= 3*2^67 = V_67
  [ok] (20/19)(1/20) = 1/19 and (1/19)(1/20) = 1/380
Lemma 3.1 for j = 0..1200 (twentieth powers), tightest ratio
  [ok] sum_{3^(o+2) > 2^j} C(j, o) <= (289/100) 2^(19j/20), j <= 1200
  largest (tail / (2.89 * 2^(0.95 j)))^20 for j < 900: 4.843e-09 at j = 3
Certificate, proof threshold, descending search, complement tails
  [ok] threshold inequality monotone in o for every (j, d), j = 67..400
  [ok] 683/1000 < sum_{j=67}^{400} b_j / V_j < 684/1000
  sum = 0.68352701449828674960...
  b_67 = 7349199705890754448, b_68 = 18700603884912861120, b_100 = 29269564332015368644491292496
  b_400 has 379 bits; sum of all b_j = 1824128047675168633478370018098608687715101548883442067588945529907300751609798088895063646999153115456289199454012
  [ok] b_j nondecreasing
  [ok] sum + 300/2^20 < 685/1000
  [ok] 685/1000 < ln 2 (so the margin total is < 1/4)
  spare fraction (ln 2 - bound)/ln 2 in [0.013466, 0.013466]
Certificate with the sharp cap of Lemma 2.2 (must be no larger)
  sharp sum = 0.68352701449828674960...
  [ok] sharp certificate <= proof certificate
  [ok] sharp b_j <= proof b_j for every j
  (j, d) pairs where the sharp threshold exceeds the proof threshold: 0
Drops: which d attain the minimum
  number of j at which drop d attains the minimum: {1: 211, 2: 124}
Floor table rows (b_j = 0 through j = f - 2) and controls
  floor 2^71: 0.602266... below ln 2: True, below 4 ln 2: True, decided: True
  floor 2^68: 0.683813... below ln 2: True, below 4 ln 2: True, decided: True
  floor 2^67: 0.695674... below ln 2: False, below 4 ln 2: True, decided: True
  floor 2^66: 0.726576... below ln 2: False, below 4 ln 2: True, decided: True
  floor 2^64: 0.780855... below ln 2: False, below 4 ln 2: True, decided: True
  floor 2^60: 0.928500... below ln 2: False, below 4 ln 2: True, decided: True
  floor 2^50: 1.389700... below ln 2: False, below 4 ln 2: True, decided: True
  floor 2^40: 2.149989... below ln 2: False, below 4 ln 2: True, decided: True
  floor 2^22: 4.612820... below ln 2: False, below 4 ln 2: False, decided: True
  control d = 1 only: 0.804414..., above ln 2: True
  control 3 per class: 1.025576..., above ln 2: True
  drops (1, 2) alone give the same sum: True
ALL PASS
```

### review_lemmas.py

Command:

`nice -n 19 uv run --no-sync --directory <the frozen checkout> python <the reviewer's scratch folder>/review_lemmas.py`

```python
#!/usr/bin/env python3
"""Direct tests of the lemmas of L13496 against the map T itself.

T(x) = x/2 (x even), (3x+1)/2 (x odd). Each leg compares a proof step with
the actual iterates, and each leg reports a count that would be nonzero if
the step were false, plus a sharpness count showing it can fail.

1. Section 1.6: for every odd x <= 2*10^5 the run of odd iterates from x
   has length exactly v2(x+1), and 2^t <= x+1.
2. Lemma 2.1 with large random representatives: for j <= 14, the parity
   word of r + 2^j M (three random M < 2^80) is the same for each residue r,
   and the 2^j words are distinct.
3. Lemma 2.2: 0 <= c <= 2^(j-o)(3^o - 2^o) for 3000 random x < 2^200 and
   j <= 120; and sharpness: for j <= 12 the cap is attained by some class
   for every o.
4. (2a) and (2b) for every x < 2^(j+1), resp. x <= V_j, j <= 16.
5. Lemma 7.2: for j <= 16 and d = 1..min(4, j), every x <= V_j with
   T^j(x) > V_(j-d) has o_j(x) >= o_*(j, d), with o_* computed here from
   the (2b) form by Fractions (least o with 3^o (3 + 2^-o) >= V_(j-d));
   and the count of such x with o_j(x) = o_*(j, d) exactly (a positive
   count shows the threshold could not be raised by one).
"""

import random
import sys
from fractions import Fraction

FAILURES = []


def check(label, ok, detail=""):
    print(f"  [{'ok' if ok else 'FAIL'}] {label}{' -- ' + detail if detail else ''}")
    if not ok:
        FAILURES.append(label)


def T(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def iterate(x, j):
    odd = 0
    word = []
    for _ in range(j):
        bit = x % 2
        word.append(bit)
        odd += bit
        x = T(x)
    return x, odd, tuple(word)


def v2(n):
    t = 0
    while n % 2 == 0:
        n //= 2
        t += 1
    return t


def main():
    rng = random.Random(20261129)

    print("1. runs of odd points")
    bad = 0
    for x in range(1, 200001, 2):
        t = v2(x + 1)
        y, run = x, 0
        while y % 2 == 1:
            run += 1
            y = T(y)
        bad += not (run == t and 2**t <= x + 1)
    check("run length = v2(x+1) and 2^t <= x+1 for odd x <= 2*10^5", bad == 0, f"{bad} failures")

    print("2. Lemma 2.1 with random large representatives")
    bad = 0
    for j in range(0, 15):
        modulus = 2**j
        words = set()
        for r in range(modulus):
            reps = [r + modulus * rng.randrange(1, 2**80) for _ in range(3)]
            found = {iterate(x, j)[2] for x in reps}
            bad += len(found) != 1
            words |= found
        bad += len(words) != modulus
    check("parity word depends only on x mod 2^j and is injective, j <= 14", bad == 0, f"{bad} failures")

    print("3. Lemma 2.2 cap and its sharpness")
    bad = 0
    for _ in range(3000):
        x = rng.randrange(1, 2**200)
        j = rng.randrange(0, 121)
        y, o, _ = iterate(x, j)
        c = 2**j * y - 3**o * x
        bad += not (0 <= c <= 2 ** (j - o) * (3**o - 2**o))
    check("0 <= c <= 2^(j-o)(3^o - 2^o) on 3000 random (x, j)", bad == 0, f"{bad} failures")
    missing = 0
    for j in range(0, 13):
        best = {}
        for x in range(2**j, 2 ** (j + 1)):
            y, o, _ = iterate(x, j)
            c = 2**j * y - 3**o * x
            best[o] = max(best.get(o, -1), c)
        for o in range(j + 1):
            missing += best.get(o) != 2 ** (j - o) * (3**o - 2**o)
    check("the cap is attained for every (j, o), j <= 12", missing == 0, f"{missing} not attained")

    print("4. (2a) and (2b) on all starts")
    bad_a = bad_b = starts = 0
    for j in range(0, 17):
        for x in range(1, 3 * 2**j + 1):
            starts += 1
            y, o, _ = iterate(x, j)
            if x < 2 ** (j + 1):
                bad_a += not (y < 3 ** (o + 1))
            bad_b += not (2**o * y < 3**o * (3 * 2**o + 1))
    print(f"  (j, x) pairs examined: {starts}")
    check("(2a) T^j(x) < 3^(o+1) for x < 2^(j+1), j <= 16", bad_a == 0, f"{bad_a} failures")
    check("(2b) T^j(x) < 3^o (3 + 2^-o) for x <= V_j, j <= 16", bad_b == 0, f"{bad_b} failures")

    print("5. Lemma 7.2 threshold against the map")
    bad = tight = exceed = 0
    for j in range(1, 17):
        data = [iterate(x, j)[:2] for x in range(1, 3 * 2**j + 1)]
        for d in range(1, min(4, j) + 1):
            target = 3 * 2 ** (j - d)
            o_star = 0
            while Fraction(3**o_star) * (3 + Fraction(1, 2**o_star)) < target:
                o_star += 1
            for y, o in data:
                if y > target:
                    exceed += 1
                    bad += o < o_star
                    tight += o == o_star
    check("T^j(x) > V_(j-d) implies o_j(x) >= o_*(j, d), j <= 16, d <= 4", bad == 0, f"{bad} failures")
    print(f"  (j, d, x) with T^j(x) > V_(j-d): {exceed}; of these with o_j(x) = o_*(j, d) exactly: {tight}")
    check("the threshold is attained (it could not be raised by one)", tight > 0)

    print(f"{'ALL PASS' if not FAILURES else 'FAILURES: ' + str(FAILURES)}")
    return 1 if FAILURES else 0


if __name__ == "__main__":
    sys.exit(main())
```

Output (exit status 0):

```
1. runs of odd points
  [ok] run length = v2(x+1) and 2^t <= x+1 for odd x <= 2*10^5 -- 0 failures
2. Lemma 2.1 with random large representatives
  [ok] parity word depends only on x mod 2^j and is injective, j <= 14 -- 0 failures
3. Lemma 2.2 cap and its sharpness
  [ok] 0 <= c <= 2^(j-o)(3^o - 2^o) on 3000 random (x, j) -- 0 failures
  [ok] the cap is attained for every (j, o), j <= 12 -- 0 not attained
4. (2a) and (2b) on all starts
  (j, x) pairs examined: 393213
  [ok] (2a) T^j(x) < 3^(o+1) for x < 2^(j+1), j <= 16 -- 0 failures
  [ok] (2b) T^j(x) < 3^o (3 + 2^-o) for x <= V_j, j <= 16 -- 0 failures
5. Lemma 7.2 threshold against the map
  [ok] T^j(x) > V_(j-d) implies o_j(x) >= o_*(j, d), j <= 16, d <= 4 -- 0 failures
  (j, d, x) with T^j(x) > V_(j-d): 455116; of these with o_j(x) = o_*(j, d) exactly: 99124
  [ok] the threshold is attained (it could not be raised by one)
ALL PASS
```

### review_transcendental.py

Command:

`nice -n 19 uv run --no-sync --directory <the frozen checkout> python <the reviewer's scratch folder>/review_transcendental.py`

```python
#!/usr/bin/env python3
"""Transcendental comparisons of L13496 in exact rational interval arithmetic.

Route (differs from the evidence's arb balls): every logarithm is bracketed
by fixed-point partial sums of ln y = e ln 2 + 2 artanh((m-1)/(m+1)),
y = 2^e m with 1 <= m < 2, with floor rounding for the lower end, ceiling
rounding plus an explicit geometric remainder for the upper end. All other
operations are exact Fractions. A comparison is reported true only when the
whole interval lies on one side.

Checks: 56/81 < ln 2; 81 < 50 10^(1/19)/ln 2 < 82; 6 < (50/ln 2) 2^(-68/20)
< 7; B(K) against 1/4 at K = 10^958, 4*10^958, 4807*10^955, 4808*10^955,
5*10^958, 10^959; the real constant of Lemma 3.1, (27/10)(17/10)^(-log_3 2)
< 2^(19/20), and its margin; B(1) = B(2) and B decreasing on a sample;
the continued fraction of theta = log2 3 (certified prefix), the side of
each convergent (2^p against 3^q exactly while q < 20000, and by the theta
interval for all), q_3 = 5, q_4 = 12,
and 0 < p_k - q_k theta < 1/q_(k+1) for odd k >= 3 in the certified range.
"""

import sys
from fractions import Fraction

P = 640
ONE = 1 << P
TERMS = 320
FAILURES = []


def check(label, ok):
    print(f"  [{'ok' if ok else 'FAIL'}] {label}", flush=True)
    if not ok:
        FAILURES.append(label)


def ceil_shift(a):
    return -((-a) >> P)


def atanh_bounds(u):
    """Return (lo, hi) Fractions bracketing artanh(u) for 0 <= u <= 1/3."""
    if not (0 <= u <= Fraction(1, 3)):
        raise ValueError("u out of range")
    big_u = (u.numerator << P) // u.denominator
    square = (big_u * big_u) >> P
    power, lo, k = big_u, 0, 0
    while power > 0:
        lo += power // (2 * k + 1)
        power = (power * square) >> P
        k += 1
    big_u = -((-(u.numerator << P)) // u.denominator)
    square = ceil_shift(big_u * big_u)
    power, hi = big_u, 0
    for k in range(TERMS):
        hi += -(-power // (2 * k + 1))
        power = ceil_shift(power * square)
    # remainder <= u^(2N+1) / ((2N+1)(1 - u^2)) <= power * 9 / (8 (2N+1))
    hi += -(-(power * 9) // (8 * (2 * TERMS + 1))) + 1
    return Fraction(lo, ONE), Fraction(hi, ONE)


LN2 = tuple(2 * v for v in atanh_bounds(Fraction(1, 3)))


def ln(y):
    """Return (lo, hi) bracketing ln y for a positive Fraction or int y."""
    y = Fraction(y)
    if y <= 0:
        raise ValueError("ln of a nonpositive number")
    e = y.numerator.bit_length() - y.denominator.bit_length()
    m = y / Fraction(2) ** e
    while m >= 2:
        m /= 2
        e += 1
    while m < 1:
        m *= 2
        e -= 1
    a_lo, a_hi = atanh_bounds((m - 1) / (m + 1))
    if e >= 0:
        return e * LN2[0] + 2 * a_lo, e * LN2[1] + 2 * a_hi
    return e * LN2[1] + 2 * a_lo, e * LN2[0] + 2 * a_hi


def ln_interval(iv):
    return ln(iv[0])[0], ln(iv[1])[1]


def add(*ivs):
    return sum(iv[0] for iv in ivs), sum(iv[1] for iv in ivs)


def neg(iv):
    return -iv[1], -iv[0]


def scale(iv, c):
    c = Fraction(c)
    return (iv[0] * c, iv[1] * c) if c >= 0 else (iv[1] * c, iv[0] * c)


def less(a, b):
    """True when every point of interval a is below every point of b."""
    return a[1] < b[0]


def point(v):
    v = Fraction(v)
    return v, v


def ln_flat_bound(k):
    """Interval for ln B(K)."""
    ln_c = add(ln(50), scale(ln(10), Fraction(1, 19)), neg(ln_interval(LN2)))
    inner = add(LN2, ln_interval(ln(2 * k)), neg(ln_interval(LN2)), neg(ln(k)))
    return add(ln_c, scale(inner, Fraction(1, 380)))


def cf(x, n):
    out = []
    for _ in range(n):
        a = x.numerator // x.denominator
        out.append(a)
        x -= a
        if x == 0:
            break
        x = 1 / x
    return out


def main():
    print("ln 2 and the constants")
    print(f"  ln 2 in [{float(LN2[0])!r}, {float(LN2[1])!r}], width {float(LN2[1] - LN2[0]):.1e}")
    check("56/81 < ln 2", less(point(Fraction(56, 81)), LN2))
    ln_c = add(ln(50), scale(ln(10), Fraction(1, 19)), neg(ln_interval(LN2)))
    check("81 < 50 10^(1/19) / ln 2", less(ln(81), ln_c))
    check("50 10^(1/19) / ln 2 < 82", less(ln_c, ln(82)))
    check("50 10^(1/19) / ln 2 > 81.42", less(ln(Fraction(8142, 100)), ln_c))
    check("50 10^(1/19) / ln 2 < 81.43", less(ln_c, ln(Fraction(8143, 100))))
    first = add(ln(50), neg(ln_interval(LN2)), scale(LN2, Fraction(-68, 20)))
    check("6 < (50 / ln 2) 2^(-68/20)", less(ln(6), first))
    check("(50 / ln 2) 2^(-68/20) < 7", less(first, ln(7)))
    check("(50 / ln 2) 2^(-68/20) in (6.83, 6.84)",
          less(ln(Fraction(683, 100)), first) and less(first, ln(Fraction(684, 100))))

    print("B(K) against 1/4 (ln B against -2 ln 2)")
    quarter = scale(LN2, -2)
    for label, k, above in [
        ("10^958", 10**958, True),
        ("4 * 10^958", 4 * 10**958, True),
        ("4807 * 10^955", 4807 * 10**955, True),
        ("4808 * 10^955", 4808 * 10**955, False),
        ("5 * 10^958", 5 * 10**958, False),
        ("10^959", 10**959, False),
    ]:
        value = ln_flat_bound(k)
        if above:
            check(f"B({label}) > 1/4", less(quarter, value))
        else:
            check(f"B({label}) < 1/4", less(value, quarter))

    print("B(1) = B(2), and B decreasing on a sample")
    # B(1) and B(2): 2 log2(2K)/K equals 2 at K = 1 and at K = 2, so the
    # two enclosures of ln B must overlap
    b1, b2 = ln_flat_bound(1), ln_flat_bound(2)
    check("the enclosures of ln B(1) and ln B(2) overlap (B(1) = B(2))",
          not less(b1, b2) and not less(b2, b1))
    sample = [2, 3, 4, 5, 10, 100, 10**6, 10**30, 10**300]
    values = [ln_flat_bound(k) for k in sample]
    check("ln B strictly decreasing along K = 2, 3, 4, 5, 10, 100, 10^6, 10^30, 10^300",
          all(less(values[i + 1], values[i]) for i in range(len(values) - 1)))
    check("B(2) in (81, 82)", less(ln(81), b2) and less(b2, ln(82)))

    print("Lemma 3.1 real constant")
    ln3 = ln(3)
    alpha = (LN2[0] / ln3[1], LN2[1] / ln3[0])
    lhs = add(ln(Fraction(27, 10)), neg((alpha[0] * ln(Fraction(17, 10))[0],
                                         alpha[1] * ln(Fraction(17, 10))[1])))
    rhs = scale(LN2, Fraction(19, 20))
    check("(27/10)(17/10)^(-log_3 2) < 2^(19/20)", less(lhs, rhs))
    print(f"  log2 margin of the real constant: {float((rhs[0] - lhs[1]) / LN2[1]):.3e} bits")
    rational = add(ln(Fraction(27, 10)), scale(ln(Fraction(17, 10)), Fraction(-6309, 10000)))
    check("(27/10)(17/10)^(-6309/10000) < 2^(19/20)", less(rational, rhs))
    print(f"  log2 margin with 6309/10000: {float((rhs[0] - rational[1]) / LN2[1]):.3e} bits")
    check("log_3 2 > 6309/10000", less(point(Fraction(6309, 10000)), alpha))

    print("Continued fraction of theta = log2 3")
    theta = (ln3[0] / LN2[1], ln3[1] / LN2[0])
    a, b = cf(theta[0], 40), cf(theta[1], 40)
    prefix = []
    for x, y in zip(a, b):
        if x != y:
            break
        prefix.append(x)
    prefix = prefix[:-1]
    print(f"  certified partial quotients ({len(prefix)}): {prefix[:20]} ...")
    p, q = [prefix[0], prefix[0] * prefix[1] + 1], [1, prefix[1]]
    for i in range(2, len(prefix)):
        p.append(prefix[i] * p[-1] + p[-2])
        q.append(prefix[i] * q[-1] + q[-2])
    print(f"  q_0..q_8 = {q[:9]}, p_0..p_8 = {p[:9]}")
    check("q_3 = 5 and q_4 = 12", q[3] == 5 and q[4] == 12)
    small = [k for k in range(len(p)) if q[k] < 20000]
    check(f"odd convergents exceed theta, even ones are below, exactly (2^p against 3^q),"
          f" k = 0..{small[-1]}",
          all((2 ** p[k] > 3 ** q[k]) == (k % 2 == 1) for k in small))
    check(f"the same by the theta interval for every k = 0..{len(p) - 1}",
          all((Fraction(p[k], q[k]) > theta[1]) if k % 2 else (Fraction(p[k], q[k]) < theta[0])
              for k in range(len(p))))
    ok = True
    for k in range(3, len(p) - 1, 2):
        gap = (p[k] - q[k] * theta[1], p[k] - q[k] * theta[0])
        ok &= gap[0] > 0 and gap[1] < Fraction(1, q[k + 1]) and gap[1] < Fraction(1, 4)
    check(f"0 < p_k - q_k theta < min(1/4, 1/q_(k+1)) for odd k = 3..{len(p) - 2}", ok)

    print(f"{'ALL PASS' if not FAILURES else 'FAILURES: ' + str(FAILURES)}")
    return 1 if FAILURES else 0


if __name__ == "__main__":
    sys.exit(main())
```

Output (exit status 0):

```
ln 2 and the constants
  ln 2 in [0.6931471805599453, 0.6931471805599453], width 1.4e-190
  [ok] 56/81 < ln 2
  [ok] 81 < 50 10^(1/19) / ln 2
  [ok] 50 10^(1/19) / ln 2 < 82
  [ok] 50 10^(1/19) / ln 2 > 81.42
  [ok] 50 10^(1/19) / ln 2 < 81.43
  [ok] 6 < (50 / ln 2) 2^(-68/20)
  [ok] (50 / ln 2) 2^(-68/20) < 7
  [ok] (50 / ln 2) 2^(-68/20) in (6.83, 6.84)
B(K) against 1/4 (ln B against -2 ln 2)
  [ok] B(10^958) > 1/4
  [ok] B(4 * 10^958) > 1/4
  [ok] B(4807 * 10^955) > 1/4
  [ok] B(4808 * 10^955) < 1/4
  [ok] B(5 * 10^958) < 1/4
  [ok] B(10^959) < 1/4
B(1) = B(2), and B decreasing on a sample
  [ok] the enclosures of ln B(1) and ln B(2) overlap (B(1) = B(2))
  [ok] ln B strictly decreasing along K = 2, 3, 4, 5, 10, 100, 10^6, 10^30, 10^300
  [ok] B(2) in (81, 82)
Lemma 3.1 real constant
  [ok] (27/10)(17/10)^(-log_3 2) < 2^(19/20)
  log2 margin of the real constant: 3.924e-05 bits
  [ok] (27/10)(17/10)^(-6309/10000) < 2^(19/20)
  log2 margin with 6309/10000: 1.646e-05 bits
  [ok] log_3 2 > 6309/10000
Continued fraction of theta = log2 3
  certified partial quotients (39): [1, 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1, 1, 55, 1, 4, 3, 1, 1] ...
  q_0..q_8 = [1, 1, 2, 5, 12, 41, 53, 306, 665], p_0..p_8 = [1, 2, 3, 8, 19, 65, 84, 485, 1054]
  [ok] q_3 = 5 and q_4 = 12
  [ok] odd convergents exceed theta, even ones are below, exactly (2^p against 3^q), k = 0..9
  [ok] the same by the theta interval for every k = 0..38
  [ok] 0 < p_k - q_k theta < min(1/4, 1/q_(k+1)) for odd k = 3..37
ALL PASS
```

### review_qmodel.py

Command:

`nice -n 19 uv run --no-sync --directory <the frozen checkout> python <the reviewer's scratch folder>/review_qmodel.py`

```python
#!/usr/bin/env python3
"""Counterexample search for L13496 in the models T_q(x) = x/2 (x even),
(3x + q)/2 (x odd), q odd, 1 <= q <= 61, on the positive integers.

For each q, every cycle that has a point <= N = 20000 is found (each start
<= N is followed until it meets a value whose fate is known or repeats;
a path longer than 10^6 steps raises). P_q is the set of points of these
cycles, so F_q(V) = #(P_q in [1, V]) is exact for V <= N. All cycles are
counted, including {q, 2q} (the image of {1, 2}), which only makes the
counting test harder to pass.

Tests (exact integers and Fractions unless marked float):
- clause (a) analog: F_q(V)^20 <= 10^20 V^19 at every point V of P_q
  (exact), with the largest ratio F_q(V) / (10 V^(19/20)) (float);
- which proof steps fail in the model, with the first witness: Lemma 2.2's
  cap c <= 2^(j-o)(3^o - 2^o) and (2a) T^j(x) < 3^(o+1) on points of P_q;
  section 1.5 (no point divisible by 3); Lemma 7.1 (at most two points of
  P_q per class mod 2^j in [1, 3 * 2^j]); Lemma 4.1 (i) in its q = 1 form
  (product of 1 + 1/(3x) over odd points = 2^n / 3^K) and (iv) in its
  q = 1 form (eta < (sum of 1/x) / (4 ln 2), float);
- the q-form of Lemma 4.1 (i), product of 1 + q/(3x) = 2^n / 3^K (exact);
- clause (b) first-sentence analog over the cycles found, at Z = each
  cycle minimum: the largest ratio of the sum of eta_C over cycles with
  z_C >= Z to (50 / ln 2) Z^(-1/20) (float; a lower bound on the true sum,
  so a ratio above 1 would be a counterexample);
- clause (c) analog: for flat cycles, eta_C < B(K) (float).
"""

import math
import sys
from fractions import Fraction

N = 20000
LIMIT = 10**6
THETA = math.log2(3)


def step(x, q):
    return (3 * x + q) // 2 if x % 2 else x // 2


def cycles_of(q):
    done = set()
    cycles = []
    for start in range(1, N + 1):
        if start in done:
            continue
        path, index, x = [], {}, start
        while x not in done and x not in index:
            index[x] = len(path)
            path.append(x)
            x = step(x, q)
            if len(path) > LIMIT:
                raise ArithmeticError(f"q = {q}: start {start} exceeds {LIMIT} steps")
        if x in index:
            cycles.append(path[index[x]:])
        done.update(path)
    return cycles


def flat_bound(k):
    return 50 * 10 ** (1 / 19) / math.log(2) * (2 * math.log2(2 * k) / k) ** (1 / 380)


def main():
    witnesses = {}
    worst_a = (0.0, None)
    worst_b = (0.0, None)
    flat_bad = 0
    identity_q_bad = 0
    summary = []
    for q in range(1, 62, 2):
        cycles = cycles_of(q)
        points = sorted(x for c in cycles for x in c)
        if len(points) != len(set(points)):
            raise ArithmeticError("cycles overlap")
        # clause (a) analog, exact at every jump of F_q
        for count, v in enumerate(points, start=1):
            if not (count**20 <= 10**20 * v**19):
                witnesses.setdefault("clause (a) analog FAILS", (q, v, count))
            ratio = count / (10 * v ** 0.95)
            if ratio > worst_a[0]:
                worst_a = (ratio, (q, v, count))
        point_set = set(points)
        # section 1.5
        for x in points:
            if x % 3 == 0:
                witnesses.setdefault("1.5 (no multiple of 3) fails", (q, x))
                break
        # Lemma 7.1
        for j in range(1, 16):
            classes = {}
            for x in points:
                if x <= 3 * 2**j:
                    classes[x % 2**j] = classes.get(x % 2**j, 0) + 1
            hit = [r for r, c in classes.items() if c >= 3]
            if hit:
                witnesses.setdefault("7.1 (two points per class) fails", (q, j, hit[0]))
                break
        # Lemma 2.2 cap and (2a) on points of P_q
        for x in points[:200]:
            y, o = x, 0
            for j in range(1, 25):
                o += y % 2
                y = step(y, q)
                c = 2**j * y - 3**o * x
                if not (0 <= c <= 2 ** (j - o) * (3**o - 2**o)):
                    witnesses.setdefault("Lemma 2.2 cap fails", (q, x, j, o, c))
                if x < 2 ** (j + 1) and not (y < 3 ** (o + 1)):
                    witnesses.setdefault("(2a) fails", (q, x, j, o, y))
        # Lemma 4.1 and clause (c) per cycle
        etas = []
        for c in cycles:
            n, k = len(c), sum(x % 2 for x in c)
            odd = [x for x in c if x % 2]
            product_1 = Fraction(1)
            product_q = Fraction(1)
            for x in odd:
                product_1 *= 1 + Fraction(1, 3 * x)
                product_q *= 1 + Fraction(q, 3 * x)
            target = Fraction(2**n, 3**k)
            if product_1 != target:
                witnesses.setdefault("4.1 (i) q = 1 form fails", (q, min(c), n, k))
            identity_q_bad += product_q != target
            eta = n - k * THETA
            mass = sum(1 / x for x in c)
            if not (eta < mass / (4 * math.log(2))):
                witnesses.setdefault("4.1 (iv) q = 1 form fails (float)", (q, min(c), n, k, eta, mass))
            etas.append((min(c), eta))
            # flatness: runs of odd points in cyclic order
            starts = [c[i] for i in range(n) if c[i] % 2 and c[i - 1] % 2 == 0]
            m = len(starts)
            if m and max(starts) <= m * min(starts) and not (eta < flat_bound(k)):
                flat_bad += 1
        # clause (b) first sentence analog over found cycles
        etas.sort()
        suffix = 0.0
        for z, eta in reversed(etas):
            suffix += eta
            ratio = suffix / (50 / math.log(2) * z ** (-1 / 20))
            if ratio > worst_b[0]:
                worst_b = (ratio, (q, z, suffix))
        summary.append((q, len(cycles), len(points), min(points) if points else None))
    print("q, number of cycles with a point <= N, points, least point:")
    print("  " + "; ".join(f"q={q}: {nc} cycles, {np} points" for q, nc, np, _ in summary))
    print(f"clause (a) analog: largest F_q(V) / (10 V^(19/20)) = {worst_a[0]:.4f} at (q, V, F) = {worst_a[1]}")
    print(f"clause (b) first-sentence analog: largest ratio = {worst_b[0]:.4f} at (q, Z, sum) = {worst_b[1]}")
    print(f"clause (c) analog: flat cycles with eta >= B(K): {flat_bad}")
    print(f"q-form of Lemma 4.1 (i) failures: {identity_q_bad}")
    print("first witnesses of steps that fail in the models (key: q, ...):")
    for key in sorted(witnesses):
        print(f"  {key}: {witnesses[key]}")
    failed = "clause (a) analog FAILS" in witnesses or worst_b[0] > 1 or flat_bad or identity_q_bad
    print("COUNTEREXAMPLE FOUND" if failed else "no counterexample to the clause analogs in these models")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
```

Output (exit status 0):

```
q, number of cycles with a point <= N, points, least point:
  q=1: 1 cycles, 2 points; q=3: 1 cycles, 2 points; q=5: 6 cycles, 69 points; q=7: 2 cycles, 6 points; q=9: 1 cycles, 2 points; q=11: 3 cycles, 22 points; q=13: 10 cycles, 86 points; q=15: 6 cycles, 69 points; q=17: 3 cycles, 40 points; q=19: 2 cycles, 13 points; q=21: 2 cycles, 6 points; q=23: 4 cycles, 55 points; q=25: 8 cycles, 93 points; q=27: 1 cycles, 2 points; q=29: 5 cycles, 154 points; q=31: 2 cycles, 25 points; q=33: 3 cycles, 22 points; q=35: 9 cycles, 89 points; q=37: 4 cycles, 20 points; q=39: 10 cycles, 86 points; q=41: 2 cycles, 22 points; q=43: 2 cycles, 13 points; q=45: 6 cycles, 69 points; q=47: 8 cycles, 83 points; q=49: 3 cycles, 44 points; q=51: 3 cycles, 40 points; q=53: 2 cycles, 31 points; q=55: 11 cycles, 135 points; q=57: 2 cycles, 13 points; q=59: 8 cycles, 90 points; q=61: 3 cycles, 74 points
clause (a) analog: largest F_q(V) / (10 V^(19/20)) = 0.1035 at (q, V, F) = (1, 2, 2)
clause (b) first-sentence analog: largest ratio = 0.2456 at (q, Z, sum) = (55, 1, 17.712774946634454)
clause (c) analog: flat cycles with eta >= B(K): 0
q-form of Lemma 4.1 (i) failures: 0
first witnesses of steps that fail in the models (key: q, ...):
  (2a) fails: (15, 3, 1, 1, 12)
  1.5 (no multiple of 3) fails: (3, 3)
  4.1 (i) q = 1 form fails: (3, 3, 2, 1)
  4.1 (iv) q = 1 form fails (float): (3, 3, 2, 1, 0.4150374992788439, 0.5)
  Lemma 2.2 cap fails: (3, 3, 1, 1, 3)
no counterexample to the clause analogs in these models
```

(The float comparisons in `review_qmodel.py` concern only the models, not the claim. Their margins are wide: worst ratios 0.10 and 0.25 against 1.)

## Verdict

**refutation-failed**

Every sentence of clauses (a), (b) and (c) survived the commissioned attacks:

- the step-by-step re-derivation of the proof;
- an exact recomputation of the certificate by a different route, which matches to 20 decimals;
- an exact rational-interval recomputation of every transcendental comparison;
- direct tests of the lemmas against the map;
- the counterexample search in the `(3x+q)/2` models.

(H68) enters only as the stated hypothesis of the two sentences that begin "Under (H68)". No other claim of the corpus is consumed. The defects found are minor and none is load-bearing:

- the empty-set wording slip in section 5 (F2);
- section 10 overstating the evidence's coverage of remark 2 (F9);
- decoration-only control legs in the evidence (F10);
- the quick-mode runtime note (F11).
