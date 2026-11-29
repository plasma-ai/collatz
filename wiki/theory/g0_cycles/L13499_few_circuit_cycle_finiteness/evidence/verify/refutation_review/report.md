---
name: theory/g0_cycles/L13499_few_circuit_cycle_finiteness/evidence/verify/refutation_review/report
title: "Refutation review of L13499, few-circuit cycle finiteness (first cycle)"
desc: |
  Refutation-charge whole-claim review of L13499 (finiteness of cycles
  with few circuits), examined 2026-11-29 by a fresh-context reviewer
  (Claude Opus 5.5), not the author. Attacks: the application of
  Evertse's Theorem 2 clause by clause against the library's page, the
  use of L328 against its statement field, the proof's bookkeeping on
  blocks built from prescribed parity words, a scan of claim (i) at two
  runs that is complete over first depth up to 26, and models in which
  the conclusion fails, with the failing step named in each. Findings are
  in sentences about the proof and about outside sources, none in claims
  (i) and (ii). Verdict: refutation-failed.
tags: []
sources: []
created: 2026-11-29T12:39:37Z
updated: 2026-11-29T12:39:37Z
---

# Refutation review of L13499, few-circuit cycle finiteness (first cycle)

***

## Subject

- **Reviewer's role.** A fresh-context reviewer, not the author, given only this assignment. Model: Claude Opus 5.5. The reviewer had no part in building the claim, its proof or its evidence.
- **Frozen subject.** Frozen on 2026-11-29 at 11:40:30Z. Repository-relative paths:
  - `wiki/theory/g0_cycles/L13499_few_circuit_cycle_finiteness/_index.md`: its `statement:` field and its Statement section only;
  - `wiki/theory/g0_cycles/L13499_few_circuit_cycle_finiteness/_proof.md`;
  - `wiki/theory/g0_cycles/L13499_few_circuit_cycle_finiteness/evidence/_index.md`;
  - `wiki/theory/g0_cycles/L13499_few_circuit_cycle_finiteness/evidence/main.py`.

  Premises supplied with the subject:

  - `library/evertse_1984_sums_of_s_units/theorem_2.md`, whole;
  - the `statement:` field of `wiki/theory/g1_tower/L328_rhin87_effective_measure/_index.md`;
  - L328's row of `wiki/standing.md`.
- **Claim scope and convention.** `[map: T]`: `T(x) = x/2` for even x and `(3x+1)/2` for odd x, on the positive integers. `log2` is base 2 and `ln` is natural. The review covers:
  - claims (i) and (ii) of the `statement:` field;
  - the equivalent form of (ii);
  - the field's sentence on effectivity;
  - the Statement section's conventions, its "Ineffective" paragraph and its "Reading" paragraph.

  The claim is a theorem conditional on Evertse (1984), Theorem 2, as published. It also consumes L328.

- **Independent reasoning.** Every step of the proof was re-derived by hand (parts (c) to (e)). The computation consists of four programs written by the reviewer. They use only the Python standard library and are given in full under "Programs", each with its command and output. They were run with the frozen checkout's interpreter from the reviewer's scratch folder. They are to be filed beside this report under `wiki/theory/g0_cycles/L13499_few_circuit_cycle_finiteness/evidence/verify/refutation_review/`.

## Independence

- **Separation from authorship.** The reviewer started in a fresh context with no prior contact with this claim, its card, its proof or its evidence.
- **Material allowed and read.** All eight files of the assignment folder, read in full:
  - `assignment.md`, `contract.md`;
  - `subject/statement.md`, `subject/_proof.md`;
  - `subject/evidence/_index.md`, `subject/evidence/main.py`;
  - `subject/premises/evertse_theorem_2.md`, `subject/premises/L328.md`.

  No other file on the machine was opened. No file of the frozen checkout was opened. There was no web search, no network access and no git command.

- **What was run.**
  - The frozen evidence, in the frozen checkout, with the authorized command, both with and without `--quick`.
  - The reviewer's four programs, from the reviewer's scratch folder.

  Every run was at `nice -n 19` and one at a time. Nothing was written outside the reviewer's scratch folder.

- **Frozen subject unchanged.** What was read is the extraction built as the frozen text of the four paths above. Since the checkout's files were not opened, the reviewer did not compare bytes. However, the rerun printed check lines whose text matches, word for word, the strings in the extracted `main.py`. Its counts match the extracted `evidence/_index.md` (73,532 blocks). Both facts are consistent with the extraction being the frozen text.
- **Exposure to material outside the allowed set.**
  - The handover message gave the run rules and named the frozen checkout. Workspace-wide working instructions (command use, writing style) were present at the start. Neither contains anything about this claim.
  - Running the frozen evidence executed the repository's helper module `tools` (imported by `main.py`). It was not read.
  - General background knowledge of the literature was not used as evidence for any step that carries the verdict.
  - Where the subject asserts facts about sources outside the material (Simons and de Weger's ceiling; L13501; whether Evertse's own proof computes its constant), this report says they were not verified.

Notation: the reviewer's findings are numbered **F1, F2, …**. The proof's five elementary facts are cited as **fact (F1)** to **fact (F5)**.

## (a) Restatement

Work with the shortcut map T on the positive integers. For an odd z, the orbit z, T(z), T²(z), … splits its odd terms into maximal blocks of consecutive odd terms, the maximal odd runs; the first run starts at z. `D_r(z)` is the total number of odd terms in the first r runs. The bit height is `h(z) = log2(z+1)`.

**(i)** For every integer r ≥ 1 and every real λ > 1, there is a real number C(r, λ) ≥ 0 that depends only on r and λ, not on z, such that `D_r(z) ≤ λ h(z) + C(r, λ)` for every odd positive integer z.

**(ii)** Take a cycle of T in the positive integers and count over one least period:

- K is the number of odd elements;
- m is the number of odd elements whose predecessor in the cycle is even.

m equals the number of maximal odd runs of the cycle. It also equals the number of circuits, where a circuit is a maximal odd run together with the even elements after it.

For every real c > 0, only finitely many positive T-cycles satisfy `m < c ln K`. Equivalently, `ln K / m → 0` along every infinite sequence of pairwise distinct positive T-cycles. This is vacuous if there are only finitely many cycles.

**Effectivity sentence (part of the field).** The proof uses Evertse's Theorem 2, whose constant it does not compute. The proof gives no value of C(r, λ). For each c it gives no bound on K or m for the finitely many cycles with `m < c ln K`.

**Field against Statement section.** They agree on everything mathematical:

- the map;
- the run, h and `D_r` definitions;
- the quantifiers of (i), with C depending on r and λ only;
- the definitions of K and m, where "circuits" and "odd elements with even predecessor" count the same thing;
- both forms of (ii).

They differ only in the effectivity text, as follows.

- The field says that *the proof* does not compute Evertse's constant.
- The section says that `C(r, lam)` *is* Evertse's constant, and that *Evertse's own proof* does not compute it.
- The section adds "no way to list them" and the "Reading" paragraph.

See F2 and F3.

## (b) Checklist verdicts

**Canonical failure modes**

| Item | Verdict | Basis |
| --- | --- | --- |
| "almost all" quietly upgraded to "all" | not applicable; pass | No density or "almost all" statement appears. (i) is proved for every odd z. The finitely many exceptions in (ii) stay finitely many. |
| Induction that presupposes termination | pass | Every induction runs over a bounded range: s ≤ d in fact (F1), G in fact (F4), i ≤ r−1 in (P), t ≤ B−1 in Section 5. Nothing assumes that an orbit reaches 1. The presupposition that an orbit has r runs is unstated but true without any termination assumption (F4). |
| Probabilistic or averaging heuristics presented as proofs | not applicable | None appear. |
| Circular use of a statement equivalent to the claim | pass | (ii) uses (i), which is proved first and independently. Neither premise is equivalent to the claim. The two forms of (ii) are shown equivalent directly. |
| Exceptional sets dropped from density arguments | not applicable | There is no density argument. |
| Finite verification cited as more than base-case coverage | pass | The evidence index says "The finite checks accompany the proof and do not replace it". Proof Section 9 says the evidence "does not rerun Evertse's theorem or L328". The finitely supported "for every k" control sentence is a remark with a two-line proof (F5). |
| Convergence of a relaxed or averaged system standing in for the actual objects | not applicable | The rational cycles and the mod-30 map are labelled controls and never enter the proof. |
| 2-adic conjugacy misuse (repository addition) | pass | 2-adic absolute values are taken only of the integers `Z_k` and their integer sum. The steps that need integers are exactly the steps that fail for rational (2-adic) cycles (F10): fact (F3), the integrality hypothesis of (14), and fact (F5). Nothing true only for the shift is carried over to the integers. |

**Named patterns**

| Pattern | Verdict | Basis |
| --- | --- | --- |
| Model-class transport instead of entailment | not applicable | No axiom-system or certificate-class extension is involved. |
| Uniformity over an infinite family from finitely many instances | pass | C(r, λ) is stated and proved to depend on r and λ. Evertse's constant depends on n = r−1, and r is fixed at each use (one r per c in (ii)). No uniformity in r is claimed. The family over q in F10 shows the constants must depend on the map, and the claim is about T only. |
| Extremal claims audited in the claim's own units | pass | Both sharpness remarks of Section 8 were audited in the unit `D_r − λh`: an exact integer certificate for the family's inequality, an exact elementary ceiling (F8), and a scan for r = 2 that is complete over first depth (F9). |
| Consequence sentences are claim surfaces | findings F2, F3, F5 | Several consequence sentences are inexact or rest on outside material. None carries weight for (i) or (ii). |
| Carry hypotheses actually used | pass | The hypotheses used (positive integers, the map T) are in the statement. Each hypothesis of (14) is checked at the proof's parameters in (c), W1. |
| A composition inherits its unproved premises | pass, with F1 | L328 is used exactly as its field states. (14) is used as the page states, plus the positivity of C, the one clause the page does not print (F1). |
| Reproducibility notes are claims | pass, with F6 | The run line was rerun. The counts (73,532 and 4,892), the exit status 0 and the runtime (about 0.6 s) match. Some descriptions are slightly inexact (F6). |
| Verifier quotations are claims | not applicable to this reviewer | The subject contains no verifier quotation. Card standing text is outside the subject and is the grader's check. |
| Verdict words spelled in full | complied | |
| Certified-bracket functions fail loudly | pass, with F6(d) | The evidence's arb comparisons count an uncertain comparison as a failure. Step caps skip silently (F6(d)); no skip happened in the full run. The reviewer's floats are disclosed in legs 2 and 3. |
| A harness leg with no failing input is decoration | pass, with F6(c) | Each evidence leg has a failing input (for example the toll `2^G` in place of `2^G − 1`, demonstrated in leg 1). The exception is the bound sub-leg of check 3, which cannot fail on its inputs (F6(c)). |
| A gate that reads caches instead of re-running | pass | `main.py` reads no file and recomputes every check. It was rerun. |

**The two disciplines.**

- Correlated samples before statistical inference: not applicable, since no statistical inference is made.
- Coverage of checks: matched. The evidence covers the elementary steps. The two premises that carry weight are not checked computationally, and both the evidence index and proof Section 9 say so.

## (c) Weakest steps, re-derived

**W1. From Evertse's display (14) to (E).**

Over Q, every `[K_v : Q_p]` equals 1. So `‖·‖_∞ = |·|` and `‖·‖_p = |·|_p`, with `|p|_p = 1/p` forced by the product formula (1). For a nonzero integer t, `∏_{v∈S} ‖t‖_v = |t| · 2^{-v2(t)} · 3^{-v3(t)} = t'`, the part of |t| prime to 6.

Take `x = Z`, `S = {∞, 2, 3}`, `T = {2}`, `n = r−1`.

- **Left side.** It is `(∏_k Z_k') · |ΣZ|_2`. By (P), `ΣZ = 2^N a_{r−1}` with `a_{r−1}` odd, so `|ΣZ|_2 = 2^{−N}`.
- **Right side.** It is `C · max_k |Z_k|_2 · (max_k Z_k)^{−ε}`. Since `Z_0 = 3^{e_0} a_0` is odd, the maximum 2-adic absolute value is 1.
- **Prime-to-6 parts.** `Z_0' ≤ a_0`, and `Z_{i+1}' = (2^{S_i} 3^{e_{i+1}} B_i)' ≤ B_i`.

Hence `a_0 ∏B_i 2^{−N} ≥ C (max Z)^{−ε}`. With `C > 0`, taking logarithms gives (E), with `c_0 = max(0, log2(1/C))`.

The page's clauses at these parameters:

| Clause of the page | Requirement | At the proof's parameters | Verdict |
| --- | --- | --- | --- |
| Field | number field K | Q, degree 1 | met |
| Places | S finite and containing S_∞ | {∞, 2, 3} | met |
| Normalization | `‖α‖_v = |α|_p^{[K_v:Q_p]}` and product formula (1) | exponent 1; `|p|_p = 1/p` is the page's derived consequence of (1) | met |
| T | any nonempty subset of S | {2} | met |
| n | n ≥ 0; the norm of display (2) is introduced for n ≥ 1 | n = r−1 ≥ 1 | met |
| Coordinates | x in `O_K^{n+1}` (integers, not S-integers) | `a_0` and the `B_i` are integers, so `Z ∈ Z^r` | met |
| Nondegeneracy (13) | every nonempty subsum nonzero, singletons and the full sum included | every `Z_k > 0` | met |
| Norm ‖x‖ | maximum over embeddings and coordinates | `max_k Z_k` | met |
| Constant | exists, depends only on ε, S, K, n; quantified before T | C(ε, r) | met; positivity used but not printed (F1) |
| Direction | left side ≥ C × right side | as evaluated above | met |

**W2. From (E) to claim (i).**

Three exact facts hold:

- `log2 a_0 = h(z) − d_0`;
- `log2 B_i < G_i`;
- `N = Σ(G_i + d_{i+1}) = ΣG + D − d_0`.

Substituting into (E):
`ΣG + D − d_0 < h − d_0 + ΣG + ε log2 max Z + c_0`.
The gap lengths cancel, leaving `D < h + ε log2 max Z + c_0`.

The bound (M) comes in three steps.

- Every `Z_k ≤ ΣZ = 2^N a_{r−1}`.
- Fact (F5) applies along the walk from z to the last exit, which is even and at least 2. It gives `ΣG ≤ D + log2 z − 1`, hence `N < 2D + h`.
- Fact (F2) gives `log2 a_{r−1} ≤ h(z_{r−1}) ≤ h + bD`.

So `log2 max Z < 2h + (2+b)D` and `(1 − (2+b)ε) D < (1+2ε) h + c_0`.

With `ε = (λ−1)/(2+(2+b)λ)`:

- `1 − (2+b)ε = (4+b)/(2+(2+b)λ) > 0`;
- `1 + 2ε = λ(1 − (2+b)ε)`.

These are checked as exact polynomial identities in leg 4. So `D_r(z) < λh + c_0(2+(2+b)λ)/(4+b)`. Every coefficient has the right sign, and `C(r, λ) ≥ 0`. For r = 1, fact (F3) gives `D_1 = d_0 ≤ h ≤ λh`.

**W3. Claim (ii).**

*The least element.* `x_min` is odd (otherwise `x_min/2` is smaller). Its predecessor is even (an odd predecessor y would give `x_min = (3y+1)/2 > y`). So `x_min` starts a circuit.

*The cycle identity.* The product of `T(x)/x` around the cycle is 1, so `2^n = 3^K ∏(1 + 1/(3x))`. Hence `0 < n − K log2 3 ≤ K/(3 x_min ln 2)`.

*L328.* With p = n and q = K ≥ 1, and the sign known from the cycle identity, L328 gives `n/K − log2 3 > 1/(360 K^{143/10})`. Multiplying by K and comparing gives `x_min < (120/ln 2) K^{143/10}`, which is (L).

*The constants.* For K ≥ 2:

- `120/ln 2 + 1 < 175` (leg 4: `120 < 174 ln 2`);
- `log2 175 < 77/10 ≤ (77/10) log2 K` (exactly: `175^{10} < 2^{77}`);
- `143/10 + 77/10 = 22`, so `h_0 < 22 log2 K`;
- `ln(22/ln 2) < 7/2` (leg 4: `22 < ln 2 · e^{7/2}`).

*The chaining.* Apply (i) with λ = 2 at every circuit start `z_i`; its first r runs are circuits i, …, i+r−1, read modulo m. Fact (F2) then gives `h_{i+j} ≤ Q h_i + b C_r` for j ≤ r, with `Q = 1 + 2b`. With `w = C_r/2` this becomes `H_{t+1} + w ≤ Q(H_t + w)`, where `H_t = h_{tr}`; all the indices used are below m. Every i in [0, m−1] equals tr + j with t ≤ B−1 and j < r. This includes the last short block, and the case r > m, where B = 1. So `h_max ≤ Q^B (1+w) h_0`, using `h_0 ≥ 1`.

*The inequality (R).* Since `K ≤ m h_max` and `ln ln K ≤ (ln K)/2`, (R) follows.

*The finiteness.* With `r ≥ 4c ln Q`, the condition `m < c ln K` forces `m < 4c ln m + 4c g_r`. That set of m is finite, possibly empty. Then K is bounded, then `x_min` is bounded by (L), and finitely many least elements give finitely many cycles.

*Edge cases.*

- If K = 1, the cycle identity `2^n = 3 + 1/x` forces x = 1, n = 2: the trivial cycle. It has m = 1 and never satisfies `m < c·0`.
- The hypothesis `m < c ln K` itself forces K ≥ 2.
- The equivalence of the two forms is correct. Failing to tend to 0 gives some δ > 0 with infinitely many terms `> δ`, and the existential δ in the proof covers that.

**Edge cases of the five facts, all checked by hand.**

- Depth 1: `z+1 = 2a`, and the exit `3a − 1` is even.
- z = 1: runs of depth 1 at 1 repeat forever. `D_r(1) = r`, consistent with any `C ≥ r − λ`.
- An orbit entering {1, 2} has infinitely many runs.
- In (ii), r larger than m makes runs wrap around and repeat. This leaves every step intact.

## (d) Strongest attack

**D1. Clause-by-clause audit of the application of (14).** See (c), W1. Every hypothesis is met at the proof's parameters, and the inequality is used in its printed direction. The only gap is that the page's statement does not say the constant is positive (F1). Without positivity, the page's theorem would be trivially true with C = 0, because both sides are positive. So positivity is the only reading in which the cited statement has content. The attack exposes a defect in the record, not in the logic.

**D2. Claim (i) at r = 2 with λ near 1, complete over first depth (leg 2; F8, F9).**

For r = 2:

- `D_2 − h = d_1 − log2 a_0`;
- a bank `a_0` has gap exactly G and second depth at least M − G if and only if `a_0 ≡ α (mod 2^M)`, where `α = (1 − 2^G)·3^{−d_0}` in `Z_2` (with an extra factor q for the map 3x+q).

So the supremum of `D_2 − λh` over all z with given (d_0, G) is read off the ends of the runs of zero bits of α. Two elementary facts bound the search:

- the ceiling `D_2 − h < log2(3^{d_0}/2^G + q)` bounds G;
- `(λ−1)h > log2(3^{d_0}/2 + q)` bounds the size of z.

This makes the scan complete for every odd z with first depth at most A, of any size, with any gap and any second depth. The result:

- **T (q = 1), all z with `v2(z+1) ≤ 26`.** `sup(D_2 − λh)` is
  - 4.80 at λ = 1.1, attained at z = 4095 (D_2 = 18, h = 12);
  - 9.97 at λ = 1.01;
  - 12.39 at λ = 1.001.

  For λ = 1.01 and 1.001 the maximum is at `z = 2^{12} a − 1`, where a is the least positive residue of `−3^{−12} mod 2^{271}`. There h ≈ 269.34, d_1 = 270, and D_2 − h ≈ 12.662. Its first and second depths were confirmed by stepping T. The suprema are the same for A = 14, 18, 22 and 26. For λ = 1.001, the per-depth suprema for d_0 = 12, …, 26 stay between 6.00 and 12.39, with no upward trend.

- **Section 8's family at λ near 1.** On the family, `D_2 − λh ≈ d_0 log2 3 − 1 − (λ−1)·2·3^{d_0−1}`. At λ = 1.001 its maximum is ≈ 8.64 at d_0 = 7, and it decreases without bound after that.
- **Maps x ↦ (3x+5)/2 and (3x+7)/2.** In the coordinate `log2(z+q)`, all z with first depth at most 18 give suprema of 7.90 and 6.09 at λ = 1.1, and 8.89 and 7.63 at λ = 1.01. Both are stable from A = 14 on.

**Why the attack fails.** At r = 2, a sequence with `D_2 − λh → ∞` would contradict (14) itself at n = 1, which is outside the subject. The computation finds no trace of growth, and the excess grows like `d_0 log2 3` only along z whose h grows like `3^{d_0}`. For the maps 3x+q with fixed q, no step of the proof fails. The toll becomes `q(2^G − 1)`, which adds `(r−1) log2 q` after cancellation. Fact (F5) becomes `(3x+q)/2 ≤ ((3+q)/2) x`. Both only change constants by amounts depending on q.

**D3. Models where the conclusion does fail, and the step that fails there (F10).**

- **Rational cycles of `1^k 0 1 0^{n−k−2}`.** Integrality is dropped. The first depth is k, 2-adically, while `z+1 < 4`. So (i) fails at r = 2.
  - Failing steps: fact (F3), because `2^d ≤ z+1` needs z+1 to be an integer multiple of `2^d`; and the integrality hypothesis `x ∈ O_K^{n+1}` of (14), because the banks are not integers.
  - Leg 1 confirms this for k = 3..40.
- **The mod-30 map.** Fact (F1) fails: there is no odd-run identity.
- **Maps with q = 2^n − 3^K (n the bit length of 3^K).** The point `z = 3^K − 2^K` lies on a one-circuit cycle with K odd elements (leg 3, K = 1..60).
  - Here `D_2(z) = 2K` and `h_q(z) = log2(2^n − 2^K) < n ≤ K log2 3 + 1`. So `D_2 − λh_q > (2 − λ log2 3)K − λ`, which is unbounded in K for λ < 2/log2 3 ≈ 1.26. Also m = 1 < c ln K once K is large.
  - Both conclusions fail across this family. The step that loses uniformity is the gap cancellation. It needs `log2 B_i < G_i`, true for the toll `2^G − 1` of T, but the toll `q(2^G − 1)` leaves `log2 q` per gap. (L) also acquires a factor q.
  - For each fixed map, the proof goes through with constants depending on q.

**D4. Attacks on the consequence sentences.** F2, F3 and F5 record what survives. Nothing there touches (i) or (ii).

## (e) Dependencies

**Reading used:** the standing row supplied in the assignment, which reads `L328 | rhin87 effective measure | g1_tower | proved | 1 | Collatz.L328.claim`. This is tier 1, with no stale mark in the supplied row. The live ledger was outside the read set. The grader must confirm that the live standing is unchanged at filing.

- **L328.** It is used with p = n and q = K ≥ 1, as an instance of its field, which reads "for ALL integers p and ALL integers q ≥ 1, `|log2(3) − p/q| > 1/(360 q^(143/10))`". Only one side of the two-sided strict inequality is used, and the sign comes from the cycle identity. The real power `K^{143/10}` matches the field's exactness convention. **Used exactly as stated.**
- **Evertse (1984), Theorem 2.** This is a published theorem, not a ledger claim. The library holds it at read status "claims checked; proof not verified". It is used as the page states it, with the positivity of C as the one unprinted clause (F1). The claim is conditional on this theorem as published. The `statement:` field names the theorem and says that the proof uses it. It does not say in words that the claim is conditional on a theorem whose proof the library has not checked. Whether the card's standing text exposes this is outside the subject, and the grader should check it.
- **Nothing else is consumed.** Simons–de Weger and L13501 appear only in the Statement section's "Reading" paragraph, as context. The proof never cites either. Standard facts are used: `log2(1+u) ≤ u/ln 2`; `ln u ≤ u/2` (proved inline); `(ln m)/m → 0`; Euler's theorem, used only in a remark of Section 8. None is a ledger premise.
- **No pending dependency.** The assignment has no defect on this point.

## Findings

**F1. The page does not print that Evertse's constant is positive (a record matter; does not change the verdict).**

- Section 3 of the proof writes "there is C > 0", and (E) needs `log2(1/C)`.
- The page's statement reads "for every ε > 0 a constant C exists, depending only on ε, S, K, n such that …", with no sign. Section 7's hypothesis audit has no positivity item.
- Under the page's text, C = 0 satisfies (14) trivially, since the left side is positive and the right side would be 0. So positivity is the only reading in which the cited theorem has content, and the page itself calls (14) "a lower bound".
- **Recommendation.** The library page should record positivity, either as printed or as implicit in the print.

**F2. The effectivity sentences are inexact (in the statement field and the Statement section; wording only).**

- **(a) The r = 1 case.** The field says the proof "gives no value of C(r, lam)". Section 4 gives `C(1, λ) = 0`. Read for every r, the sentence is false at r = 1. It is true for every r ≥ 2, the only r at which Evertse's theorem is used.
- **(b) Statement versus proof.** "The statement is ineffective" describes the proof, not the statement. The card's own "Reading" cites L13501 for `ln K < 1070 m / ln(2+m)`. If that bound holds, it yields an effective form of (ii): from `m < c ln K`, one gets `ln(2+m) < 1070c`.
- **(c) What C(r, λ) is.** The section's "The constant C(r, lam) is the constant of Evertse's Theorem 2" is inexact. In fact `C(r, λ) = c_0(r, ε)(2+(2+b)λ)/(4+b)`, with `c_0 = max(0, log2(1/C(ε, r)))` and `ε = (λ−1)/(2+(2+b)λ)`. At r = 1, C(1, λ) = 0, independent of Evertse.
- **(d) Evertse's own proof.** "Which its proof does not compute", said of Evertse's proof, goes beyond the supplied page. The page says only that the print gives neither a value nor an effectivity remark, and that the proof was not checked. The field's version ("whose constant it does not compute", where "it" is this proof) is true.
- **Suggested repair.** "The proof is ineffective: for r ≥ 2 it gives no value of C(r, lam) …". The section would then say C(r, λ) is computed from Evertse's constant at ε(λ) and n = r−1.
- **Effect on the verdict.** These sentences assert properties of the proof text, not of T, and neither (i) nor (ii) depends on them. They are not counted as a disproof. Because (a) and (b) sit inside the `statement:` field, whether repairing them makes a new frozen subject is the grader's decision under the contract.

**F3. The "Reading" paragraph, sentence by sentence.**

- **R1.** "The published ceiling of Simons and de Weger has the form K < k m (log2 3)^m". This is outside the material and was not verified or taken on trust. The symbol k is not defined in the section.
- **R2.** "for every δ > 0, all but finitely many positive cycles have K < e^(δ m)". This is correct. Apply (ii) with c = 2/δ: all but finitely many cycles have `ln K ≤ δm/2 < δm`.
- **R3.** "It gives no explicit bound". This is true of (ii) and of its proof.
- **R4.** The L13501 sentence is outside the material and was not verified. It is not a premise, since the proof never cites it. It is in tension with "The statement is ineffective" (F2(b)).

**F4. An unstated step: every orbit has at least r maximal odd runs.** `D_r(z)` and Section 2 assume this without proof. It holds:

- a run from an odd x has `v2(x+1)` terms (fact (F1));
- even terms strictly decrease, so every even stretch ends.

This is a one-line fill, not a defect of substance.

**F5. Section 9's consequence sentences.**

- **"Integrality and positivity enter in three places".** The list is incomplete.
  - Integrality is also the hypothesis `x ∈ O_K^{n+1}` of (14). The rational control fails that hypothesis as well as fact (F3).
  - Positivity also enters fact (F5) and the nondegeneracy condition through `a_0 > 0`.
- **The mod-30 control "has a cycle with one circuit and k + 1 odd elements for every k".** Only k = 1..29 is checked. The statement is true for every k ≥ 1 by the explicit orbit `3^k → 5·3^{k−1} → … → 5^k → 2·5^k → 2·3·5^{k−1} → … → 2·3^k → 3^k`.
- **"At fixed m = 2 their K is unbounded".** This is true for every k, since each such word has a rational cycle with odd denominator.

None of these sentences carries weight.

**F6. Evidence notes (none affects the verdict).**

- **(a) z = 1 is not checked.** The index says "from every odd start below 2^15", but the code is `range(3, 1 << bits, 2)`, which omits z = 1. The printed count confirms this: `73,532 = 4 × (16,383 + 2,000)`.
- **(b) Not every cycle is checked.** The index says "on every cycle of the maps". The code skips cycles whose elements are divisible by q. This is stated in the printed line but not in the index.
- **(c) The bound sub-leg of check 3 cannot fail on its inputs.**
  - For K = 1 the least element is `q/(2^n − 3) ≤ q`, while the ceiling is `173q`.
  - For K ≥ 2 the ceiling exceeds `3.5·10^6 q`.
  - On all 169 cycles met by leg 3 (q < 100, starts below 2000), the least element is at least a factor `2^{7.44}` below its ceiling.

  The sub-leg is harmless only because (L) is derived, not tested.

- **(d) Silent skips at step caps.** A start whose block exceeds `MAX_STEPS`, or whose cycle does not close within `CYCLE_STEPS`, is skipped silently. In the full run the printed count equals the full count, so no block was skipped. Starts dropped in check 3 are not reported.
- **(e) Text outside the subject.** "The value 1/ln(log2 3) that [the claim] prints" refers to card text outside the subject.

**F7. Overloaded notation (no error found).** K, D, T, S, B, Q, C and n each name two objects: one in the Evertse setting and one in the orbit and cycle setting. Examples are the field K = Q of degree D = 1 against the odd count K and the depth sum D, and the place set T against the map T. The reviewer checked each use and found no slip caused by the clash.

**F8. Sharpness of Section 8, checked exactly.** For every odd z, a_1 ≥ 1 in the hop identity gives `D_2(z) − h(z) < log2(3^{d_0}/2 + 1)`. The Section 8 family satisfies `D_2 − h > d_0 log2 3 − 1`, verified exactly as `2^{d_1+1} > 3^{d_0} a_0` and `2^{d_1+1} < (3^{d_0}+2) a_0` for d_0 = 2..9. So for each first depth, the family is within `log2(1 + 2·3^{−d_0})` of the largest possible `D_2 − h`. Both remarks of Section 8 are correct:

- remark 1: `z = 2^a − 1` has a first run of exactly a = h(z) odd terms;
- remark 2: the family's derivation of `D_2 − h` is correct.

**F9. The complete r = 2 attack (leg 2).** Results as stated in D2. No witness of growth was found, and the suprema are stable in the depth limit A.

**F10. The models that break the conclusion, and the failing step in each.** As stated in D3: rational cycles break fact (F3) and the integrality of (14); the mod-30 map breaks fact (F1); the family q = 2^n − 3^K breaks uniformity in q through the toll q(2^G − 1) and the factor q in (L). For T itself, no step fails.

## The frozen evidence, rerun

Command, in the frozen checkout:
`nice -n 19 uv run --no-sync --directory <the frozen checkout> python wiki/theory/g0_cycles/L13499_few_circuit_cycle_finiteness/evidence/main.py`

Full run: exit status 0, about 0.6 s. Output:

```
  [ok] 73532 blocks of 2, 3, 4, 6 consecutive runs: pure-gap tolls, hop identity, partial sums, size bounds, product
  [ok] family d_0 = 2..6: runs d_0 and 2 * 3^(d_0 - 1) - 1 after one even letter, D - h > d_0 log2 3 - 1; and 2^a - 1 has a first run of a
  [ok] 18 cycles of 3x + q, q in (1, 5, 7, 11, 13), elements prime to q: 2^n = prod(3 + q/x), least element a circuit start, below q (120 / ln 2) K^(143/10)
  [ok] 120/ln 2 + 1 < 175
  [ok] log2 175 < 7.7, that is 175^10 < 2^77
  [ok] ln(22 / ln 2) < 7/2
  [ok] ln u - u/2 < 0 at its maximum u = 2
  [ok] 1 / ln(log2 3) lies in (2.17, 2.18)
  [ok] control: 40 rational cycles with two circuits, first depth k up to 80 and bit height below 2
  [ok] control: the map without the odd-run identity has cycles with one circuit and k + 1 odd elements, k = 1..29
ALL CHECKS PASS (10 checks)
```

With `--quick`: the same lines except the first, which reads `[ok] 4892 blocks …` (4,892 = 4 × (1,023 + 200)). Exit status 0.

## Programs

All four programs use only the Python standard library and were run one at a time under `nice -n 19`.

- **As run.** `PYTHONDONTWRITEBYTECODE=1 nice -n 19 uv run --no-sync --directory <the frozen checkout> python <the reviewer's scratch folder>/<file>`
- **Once filed, from the repository root.** `PYTHONDONTWRITEBYTECODE=1 nice -n 19 uv run --no-sync python wiki/theory/g0_cycles/L13499_few_circuit_cycle_finiteness/evidence/verify/refutation_review/<file>`

**Routes against the author's.**

- **Leg 1 inverts the author's direction.** The author follows an orbit forward and parses its runs. Leg 1 prescribes the depths and gaps, builds the parity word, inverts it 2-adically to a residue class, and then confirms by stepping T forward that the word is realized.
  - A run-boundary parsing bug (an off-by-one at an exit, or a zero-length gap) would leave the author's checks self-consistent. In leg 1 the same bug would fail with "word not realized".
  - Small and random starts almost never produce long gaps or long runs. Leg 1 prescribes gaps up to 80 and depths up to 60, which tests "the gaps cost nothing" directly.
- **Leg 2 uses a different primitive.** It reads zero runs of a 2-adic expansion and covers an infinite set of z.
- **Leg 3 widens the cycle checks.** It takes q < 100 and checks the chaining, which the author does not check.
- **Leg 4 uses rational brackets** where the author uses ball arithmetic.

`review_blocks.py` (runtime about 0.1 s):

```python
#!/usr/bin/env python3
"""Reviewer leg 1: the bookkeeping of Sections 2 and 4, built from the word side.

Route. The author follows an orbit forward and reads its runs off. This leg
goes the other way: it prescribes the run depths d_0..d_(r-1) and the gaps
G_0..G_(r-2), writes the parity word 1^d_0 0^G_0 1^d_1 ... 0^G_(r-2) 1^d_(r-1) 0,
and inverts it 2-adically: the starts whose first L = len(word) parities are
the word form one residue class modulo 2^L, found bit by bit. Several members
of the class are then followed forward by T, and the runs and gaps read off
must equal the prescription. Only then are the identities and bounds checked,
in exact integer arithmetic, from the prescribed data.

Checked per block: (H); the partial sums (P) and the total 2^N a_(r-1);
N = sum G + D - d_0; the size bounds sum G <= D + log2 z - 1 (exit >= 2),
N < 2D + h, log2 a_(r-1) <= h + bD, (M); the product of the parts of Z prime
to 6 is at most a_0 prod B_i; Z_0 odd and the total has 2-adic order N; and
the strict cancellation of Section 4, D - h < N - log2(a_0 prod B_i), as
2^D a_0 prod B_i < 2^N (z + 1).

It also checks the rational control: the cycle of the word 1^k 0 1 0^(n-k-2)
has first depth k (2-adically) but z + 1 < 4, so (F3) fails there.
"""

import itertools
import sys
from fractions import Fraction
from math import prod


def step(x: int) -> int:
    """Return T(x)."""
    return (3 * x + 1) // 2 if x & 1 else x // 2


def v2(n: int) -> int:
    """Return the 2-adic order of the nonzero integer n."""
    return (n & -n).bit_length() - 1


def word_of(depths: list[int], gaps: list[int]) -> list[int]:
    """Return the parity word of r runs with these depths and gaps, closed by one 0."""
    word: list[int] = []
    for i, d in enumerate(depths):
        word += [1] * d
        word += [0] * (gaps[i] if i < len(gaps) else 1)
    return word


def class_of(word: list[int]) -> tuple[int, int]:
    """Return (c, L): the starts with these first L parities are c mod 2^L.

    Invariant: x = T^j(c) for the current c. Adding 2^j to c keeps the first
    j parities and adds 3^(ones so far) to T^j(c), which flips its parity.
    """
    c = x = ones = 0
    for j, bit in enumerate(word):
        if (x & 1) != bit:
            c += 1 << j
            x += 3**ones
        x = step(x)
        ones += bit
    return c, len(word)


def read_runs(z: int, r: int) -> tuple[list[int], list[int], list[int]]:
    """Follow T from z; return the starts, depths and gaps of its first r runs."""
    starts, depths, gaps = [], [], []
    x = z
    while True:
        starts.append(x)
        d = 0
        while x & 1:
            x = step(x)
            d += 1
        depths.append(d)
        if len(depths) == r:
            return starts, depths, gaps
        g = 0
        while not x & 1:
            x = step(x)
            g += 1
        gaps.append(g)


def part_prime_to_6(n: int) -> int:
    """Return the part of n > 0 prime to 6."""
    n >>= v2(n)
    while n % 3 == 0:
        n //= 3
    return n


def check_block(z: int, depths: list[int], gaps: list[int]) -> list[str]:
    """Return the list of failed checks for the block of r runs from z."""
    fails = []
    r = len(depths)
    starts, got_d, got_g = read_runs(z, r)
    if got_d != depths or got_g != gaps:
        return ["word not realized"]
    a = [(s + 1) >> d for s, d in zip(starts, depths)]
    if any(((s + 1) & ((1 << d) - 1)) or not t & 1 for s, d, t in zip(starts, depths, a)):
        fails.append("bank")
    B = [(1 << g) - 1 for g in gaps]
    for i in range(r - 1):
        if (1 << (gaps[i] + depths[i + 1])) * a[i + 1] != 3 ** depths[i] * a[i] + B[i]:
            fails.append("H")
    L = [gaps[i] + depths[i + 1] for i in range(r - 1)]
    S = [sum(L[:i]) for i in range(r)]
    e = [sum(depths[i : r - 1]) for i in range(r)]
    Z = [3 ** e[0] * a[0]] + [(1 << S[i]) * 3 ** e[i + 1] * B[i] for i in range(r - 1)]
    run = 0
    for i in range(r):
        run += Z[i]
        if run != (1 << S[i]) * 3 ** e[i] * a[i]:
            fails.append("P")
    N, D = S[r - 1], sum(depths)
    total = sum(Z)
    if total != (1 << N) * a[r - 1] or v2(total) != N:
        fails.append("total")
    if N != sum(gaps) + D - depths[0]:
        fails.append("N")
    if not Z[0] & 1:
        fails.append("Z0 odd")
    # sum G <= D + log2 z - 1, since the walk ends at an exit >= 2
    if (1 << (sum(gaps) + 1)) > (1 << D) * z:
        fails.append("F5 gaps")
    # N < 2D + h
    if not (1 << N) < (1 << (2 * D)) * (z + 1):
        fails.append("N size")
    # log2 a_(r-1) <= h + b D, b = log2(3/2)
    if (1 << D) * a[r - 1] > 3**D * (z + 1):
        fails.append("a_last size")
    # (M): log2 max Z < 2h + (2 + b) D, and 2^((2+b)D) = 2^D 3^D
    if not max(Z) < (z + 1) ** 2 * (1 << D) * 3**D:
        fails.append("M")
    if prod(part_prime_to_6(t) for t in Z) > a[0] * prod(B):
        fails.append("prime-to-6 product")
    # Section 4: D - h < N - log2(a_0 prod B_i)
    if not (1 << D) * a[0] * prod(B) < (1 << N) * (z + 1):
        fails.append("cancellation")
    return fails


def patterns():
    """Yield (depths, gaps) of the prescribed blocks."""
    for r, top in ((2, 6), (3, 4), (4, 3), (6, 2)):
        for dg in itertools.product(range(1, top + 1), repeat=2 * r - 1):
            yield list(dg[:r]), list(dg[r:])
    for r in (2, 3):
        for d in (1, 30, 60):
            for g in (20, 40, 80):
                yield [d] * r, [g] * (r - 1)
    yield [60, 1, 1, 60], [80, 1, 80]


def rational_control() -> tuple[int, int]:
    """Return (hits, bad) for the rational cycles of 1^k 0 1 0^(n-k-2)."""
    hits = bad = 0
    for k in range(3, 41):
        K = k + 1
        n = (3**K).bit_length() + 1
        word = [1] * k + [0, 1] + [0] * (n - k - 2)
        # fixed point of the affine map T^n restricted to this word
        A, c = Fraction(1), Fraction(0)
        for bit in word:
            A, c = (3 * A / 2, (3 * c + 1) / 2) if bit else (A / 2, c / 2)
        z = c / (1 - A)
        x = z
        for bit in word:
            bad += not (x.denominator & 1 and (x.numerator & 1) == bit and x > 0)
            x = (3 * x + 1) / 2 if bit else x / 2
        bad += x != z
        depth = v2((z + 1).numerator)
        hits += 1
        # (F3) would need 2^depth <= z + 1; here depth = k while z + 1 < 4
        bad += not (depth == k and z + 1 < 4 and 2**depth > z + 1)
    return hits, bad


def wrong_toll_holds(z: int, depths: list[int], gaps: list[int]) -> bool:
    """Return whether (H) holds with the wrong toll 2^G: the leg's failing input."""
    starts, _, _ = read_runs(z, len(depths))
    a = [(s + 1) >> d for s, d in zip(starts, depths)]
    return all((1 << (gaps[i] + depths[i + 1])) * a[i + 1] == 3 ** depths[i] * a[i] + (1 << gaps[i])
               for i in range(len(gaps)))


def main() -> int:
    blocks = failed = wrong = 0
    for depths, gaps in patterns():
        c, L = class_of(word_of(depths, gaps))
        for t in range(3):
            z = c + t * (1 << L)
            blocks += 1
            fails = check_block(z, depths, gaps)
            if fails:
                failed += 1
                print("FAIL", depths, gaps, z, fails)
            wrong += wrong_toll_holds(z, depths, gaps)
    print(f"blocks built from prescribed words and checked: {blocks}, failed: {failed}")
    print(f"negative control: blocks on which (H) holds with toll 2^G instead: {wrong}")
    hits, bad = rational_control()
    print(f"rational control: {hits} cycles with first depth k and z + 1 < 4, bad: {bad}")
    return 0 if failed == 0 and bad == 0 and wrong == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
```

Output (exit status 0):

```
blocks built from prescribed words and checked: 16482, failed: 0
negative control: blocks on which (H) holds with toll 2^G instead: 0
rational control: 38 cycles with first depth k and z + 1 < 4, bad: 0
```

`review_r2_sup.py` (runtime about 3.4 s; floats are used for one `log2` per candidate, and the family checks are exact integers):

```python
#!/usr/bin/env python3
"""Reviewer leg 2: an attack on claim (i) at r = 2 with lam near 1.

Model: x -> (3x + q)/2 for odd x, x/2 for even x, q odd and prime to 3
(q = 1 is T). In the coordinate y = x + q an odd z has depth d_0 = v2(z + q),
bank a_0 = (z + q)/2^d_0, exit 3^d_0 a_0 - q, gap G = v2(3^d_0 a_0 - q), and
2^(G + d_1) a_1 = 3^d_0 a_0 + q (2^G - 1). With h_q(z) = log2(z + q),

    E(z) = D_2(z) - h_q(z) = d_1 - log2 a_0.

Exact reduction used here. For fixed d_0 and G, and M >= G + 1, a bank a_0
has gap exactly G and second depth >= M - G if and only if
a_0 = alpha (mod 2^M), alpha = q (1 - 2^G) 3^(-d_0) in Z_2. Both E and
E - (lam - 1) h_q decrease in a_0, so over all z with this (d_0, G) the
supremum of D_2 - lam h_q is the supremum over M of the value at the least
member a = alpha mod 2^M, attained where a run of zero bits of alpha ends.
A least member that gives z <= 0 is skipped: every z of that class then has
a_0 >= 2^M, so E(z) <= -G < 0, below the positive supremum found.

Elementary ceiling: a_1 >= 1 gives E < log2(3^d_0 / 2^G + q), so every G with
2^(G-1) > 3^d_0 has E < log2(q + 1/2), and any z with
(lam - 1) h_q(z) > log2(3^d_0/2 + q) has D_2 - lam h_q < 0. The scan below
therefore covers, for each lam, every odd z with first depth d_0 <= A
(all gaps, all second depths, all sizes), and returns the supremum over them
up to the rounding of one float log2 per candidate.
"""

import math
import sys


def step_q(x: int, q: int) -> int:
    """Return the image of x under x -> (3x + q)/2 or x/2."""
    return (3 * x + q) // 2 if x & 1 else x // 2


def two_runs(z: int, q: int) -> tuple[int, int, int]:
    """Follow the map from odd z; return (d_0, G, d_1) by stepping."""
    x, d0 = z, 0
    while x & 1:
        x, d0 = step_q(x, q), d0 + 1
    g = 0
    while not x & 1:
        x, g = step_q(x, q), g + 1
    d1 = 0
    while x & 1:
        x, d1 = step_q(x, q), d1 + 1
    return d0, g, d1


def log2_prefix(bits_msb: str, top: int, hb: int) -> float:
    """Return log2 of X mod 2^(hb+1), X given MSB first with `top` bits."""
    i = top - 1 - hb
    if hb < 60:
        return math.log2(int(bits_msb[i:], 2))
    return hb - 59 + math.log2(int(bits_msb[i : i + 60], 2))


def scan(q: int, d0_max: int, lams: tuple[float, ...]):
    """Return best[d0][lam] = (value, witness) over all z with first depth d0."""
    lam_min = min(lams)
    best = {}
    for d0 in range(1, d0_max + 1):
        best[d0] = {lam: (-math.inf, None) for lam in lams}
        p3 = 3**d0
        ceiling = math.log2(p3 / 2 + q)
        g_top = 1
        while (1 << (g_top - 1)) <= p3:
            g_top += 1
        span = int(ceiling / (lam_min - 1)) + 2 * g_top + int(ceiling) + 256
        mod = 1 << span
        inv = pow(p3, -1, mod)
        for g in range(1, g_top):
            X = (q * (1 - (1 << g)) * inv) % mod
            bits = format(X, "b").zfill(span)
            ones = [k for k, ch in enumerate(reversed(bits)) if ch == "1"]
            pruned = False
            for hb, p in zip(ones, ones[1:]):
                if p < g + 1:
                    continue
                la = log2_prefix(bits, span, hb)
                if hb < 8 and (int(bits[span - 1 - hb :], 2) << d0) - q < 1:
                    continue
                e_val = p - g - la
                h_val = d0 + la
                if (lam_min - 1) * h_val > ceiling:
                    pruned = True
                    break
                for lam in lams:
                    val = e_val - (lam - 1) * h_val
                    if val > best[d0][lam][0]:
                        best[d0][lam] = (val, (d0, g, p, e_val, h_val))
            if not pruned:
                raise RuntimeError(f"scan window too short at q={q}, d0={d0}, G={g}")
    return best


def witness(q: int, d0: int, g: int, p: int) -> tuple[int, int, int, int]:
    """Return z and its stepped (d_0, G, d_1) for the least bank alpha mod 2^p."""
    mod = 1 << p
    a = (q * (1 - (1 << g)) * pow(3**d0, -1, mod)) % mod
    z = (a << d0) - q
    return (z, *two_runs(z, q))


def main() -> int:
    ok = True
    plan = ((1, 26, (14, 18, 22, 26), (1.1, 1.01, 1.001)),
            (5, 18, (10, 14, 18), (1.1, 1.01)),
            (7, 18, (10, 14, 18), (1.1, 1.01)))
    for q, d0_max, cuts, lams in plan:
        best = scan(q, d0_max, lams)
        for lam in lams:
            for cut in cuts:
                val, (d0, g, p, e_val, h_val) = max((best[d][lam] for d in range(1, cut + 1)),
                                                    key=lambda t: t[0])
                z, sd0, sg, sd1 = witness(q, d0, g, p)
                stepped = sd0 + sd1 - math.log2(z + q)
                good = val > 0 and (sd0, sg) == (d0, g) and sd1 >= p - g and stepped >= e_val - 1e-9
                ok &= good
                print(f"q={q} lam={lam} d_0<={cut:2d}: sup(D_2 - lam h) = {val:8.4f}"
                      f" at d_0={d0}, G={g}, M={p}, h={h_val:9.3f}, D_2-h={e_val:7.4f};"
                      f" stepped d_1={sd1}, D_2-h={stepped:7.4f} {'ok' if good else 'MISMATCH'}")
        print(f"q={q} per-d_0 sup of D_2 - lam h, lam={lams[-1]}: "
              + " ".join(f"{best[d][lams[-1]][0]:.2f}" for d in range(1, d0_max + 1)))
    # the elementary ceiling against the family of Section 8, q = 1, in integers:
    # D_2 - h = d_1 - log2 a_0, so
    #   D_2 - h > d_0 log2 3 - 1        <=>  2^(d_1 + 1) > 3^d_0 a_0
    #   D_2 - h < log2(3^d_0 / 2 + 1)   <=>  2^(d_1 + 1) < (3^d_0 + 2) a_0
    for d0 in range(2, 10):
        d1 = 2 * 3 ** (d0 - 1) - 1
        a0, rest = divmod((1 << (d1 + 1)) - 1, 3**d0)
        z = (a0 << d0) - 1
        sd0, sg, sd1 = two_runs(z, 1)
        good = (rest == 0 and (sd0, sg, sd1) == (d0, 1, d1)
                and (1 << (d1 + 1)) > 3**d0 * a0 and (1 << (d1 + 1)) < (3**d0 + 2) * a0)
        ok &= good
        print(f"family d_0={d0}: h = {math.log2(z + 1):9.3f}, D_2 - h = {d1 - math.log2(a0):.6f};"
              f" exactly d_0 log2 3 - 1 < D_2 - h < log2(3^d_0/2 + 1): {'ok' if good else 'FAIL'}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
```

Output (exit status 0):

```
q=1 lam=1.1 d_0<=14: sup(D_2 - lam h) =   4.8000 at d_0=12, G=4, M=10, h=   12.000, D_2-h= 6.0000; stepped d_1=6, D_2-h= 6.0000 ok
q=1 lam=1.1 d_0<=18: sup(D_2 - lam h) =   4.8000 at d_0=12, G=4, M=10, h=   12.000, D_2-h= 6.0000; stepped d_1=6, D_2-h= 6.0000 ok
q=1 lam=1.1 d_0<=22: sup(D_2 - lam h) =   4.8000 at d_0=12, G=4, M=10, h=   12.000, D_2-h= 6.0000; stepped d_1=6, D_2-h= 6.0000 ok
q=1 lam=1.1 d_0<=26: sup(D_2 - lam h) =   4.8000 at d_0=12, G=4, M=10, h=   12.000, D_2-h= 6.0000; stepped d_1=6, D_2-h= 6.0000 ok
q=1 lam=1.01 d_0<=14: sup(D_2 - lam h) =   9.9686 at d_0=12, G=1, M=271, h=  269.338, D_2-h=12.6620; stepped d_1=270, D_2-h=12.6620 ok
q=1 lam=1.01 d_0<=18: sup(D_2 - lam h) =   9.9686 at d_0=12, G=1, M=271, h=  269.338, D_2-h=12.6620; stepped d_1=270, D_2-h=12.6620 ok
q=1 lam=1.01 d_0<=22: sup(D_2 - lam h) =   9.9686 at d_0=12, G=1, M=271, h=  269.338, D_2-h=12.6620; stepped d_1=270, D_2-h=12.6620 ok
q=1 lam=1.01 d_0<=26: sup(D_2 - lam h) =   9.9686 at d_0=12, G=1, M=271, h=  269.338, D_2-h=12.6620; stepped d_1=270, D_2-h=12.6620 ok
q=1 lam=1.001 d_0<=14: sup(D_2 - lam h) =  12.3927 at d_0=12, G=1, M=271, h=  269.338, D_2-h=12.6620; stepped d_1=270, D_2-h=12.6620 ok
q=1 lam=1.001 d_0<=18: sup(D_2 - lam h) =  12.3927 at d_0=12, G=1, M=271, h=  269.338, D_2-h=12.6620; stepped d_1=270, D_2-h=12.6620 ok
q=1 lam=1.001 d_0<=22: sup(D_2 - lam h) =  12.3927 at d_0=12, G=1, M=271, h=  269.338, D_2-h=12.6620; stepped d_1=270, D_2-h=12.6620 ok
q=1 lam=1.001 d_0<=26: sup(D_2 - lam h) =  12.3927 at d_0=12, G=1, M=271, h=  269.338, D_2-h=12.6620; stepped d_1=270, D_2-h=12.6620 ok
q=1 per-d_0 sup of D_2 - lam h, lam=1.001: 1.00 2.19 3.74 5.29 6.77 8.03 8.64 7.83 9.42 9.22 10.81 12.39 11.39 10.80 10.36 9.36 10.70 9.70 6.87 6.00 6.40 7.85 9.44 9.87 11.45 7.76
q=5 lam=1.1 d_0<=10: sup(D_2 - lam h) =   6.5608 at d_0=6, G=1, M=23, h=   19.490, D_2-h= 8.5098; stepped d_1=22, D_2-h= 8.5098 ok
q=5 lam=1.1 d_0<=14: sup(D_2 - lam h) =   7.9000 at d_0=11, G=1, M=10, h=   11.000, D_2-h= 9.0000; stepped d_1=9, D_2-h= 9.0000 ok
q=5 lam=1.1 d_0<=18: sup(D_2 - lam h) =   7.9000 at d_0=11, G=1, M=10, h=   11.000, D_2-h= 9.0000; stepped d_1=9, D_2-h= 9.0000 ok
q=5 lam=1.01 d_0<=10: sup(D_2 - lam h) =   8.3149 at d_0=6, G=1, M=23, h=   19.490, D_2-h= 8.5098; stepped d_1=22, D_2-h= 8.5098 ok
q=5 lam=1.01 d_0<=14: sup(D_2 - lam h) =   8.8900 at d_0=11, G=1, M=10, h=   11.000, D_2-h= 9.0000; stepped d_1=9, D_2-h= 9.0000 ok
q=5 lam=1.01 d_0<=18: sup(D_2 - lam h) =   8.8900 at d_0=11, G=1, M=10, h=   11.000, D_2-h= 9.0000; stepped d_1=9, D_2-h= 9.0000 ok
q=5 per-d_0 sup of D_2 - lam h, lam=1.01: 0.79 2.38 3.97 5.13 6.72 8.31 7.30 5.70 6.66 7.30 8.89 7.88 6.61 4.58 5.76 6.09 6.57 8.16
q=7 lam=1.1 d_0<=10: sup(D_2 - lam h) =   6.0858 at d_0=9, G=3, M=19, h=   17.195, D_2-h= 7.8052; stepped d_1=16, D_2-h= 7.8052 ok
q=7 lam=1.1 d_0<=14: sup(D_2 - lam h) =   6.0858 at d_0=9, G=3, M=19, h=   17.195, D_2-h= 7.8052; stepped d_1=16, D_2-h= 7.8052 ok
q=7 lam=1.1 d_0<=18: sup(D_2 - lam h) =   6.0858 at d_0=9, G=3, M=19, h=   17.195, D_2-h= 7.8052; stepped d_1=16, D_2-h= 7.8052 ok
q=7 lam=1.01 d_0<=10: sup(D_2 - lam h) =   7.6333 at d_0=9, G=3, M=19, h=   17.195, D_2-h= 7.8052; stepped d_1=16, D_2-h= 7.8052 ok
q=7 lam=1.01 d_0<=14: sup(D_2 - lam h) =   7.6333 at d_0=9, G=3, M=19, h=   17.195, D_2-h= 7.8052; stepped d_1=16, D_2-h= 7.8052 ok
q=7 lam=1.01 d_0<=18: sup(D_2 - lam h) =   7.6333 at d_0=9, G=3, M=19, h=   17.195, D_2-h= 7.8052; stepped d_1=16, D_2-h= 7.8052 ok
q=7 per-d_0 sup of D_2 - lam h, lam=1.01: 0.70 2.09 3.61 5.20 6.25 5.24 6.20 6.04 7.63 4.41 5.54 7.13 6.12 7.02 6.01 4.61 6.20 6.03
family d_0=2: h =     4.807, D_2 - h = 2.192645; exactly d_0 log2 3 - 1 < D_2 - h < log2(3^d_0/2 + 1): ok
family d_0=3: h =    16.245, D_2 - h = 3.754893; exactly d_0 log2 3 - 1 < D_2 - h < log2(3^d_0/2 + 1): ok
family d_0=4: h =    51.660, D_2 - h = 5.339850; exactly d_0 log2 3 - 1 < D_2 - h < log2(3^d_0/2 + 1): ok
family d_0=5: h =   159.075, D_2 - h = 6.924813; exactly d_0 log2 3 - 1 < D_2 - h < log2(3^d_0/2 + 1): ok
family d_0=6: h =   482.490, D_2 - h = 8.509775; exactly d_0 log2 3 - 1 < D_2 - h < log2(3^d_0/2 + 1): ok
family d_0=7: h =  1453.905, D_2 - h = 10.094738; exactly d_0 log2 3 - 1 < D_2 - h < log2(3^d_0/2 + 1): ok
family d_0=8: h =  4369.320, D_2 - h = 11.679700; exactly d_0 log2 3 - 1 < D_2 - h < log2(3^d_0/2 + 1): ok
family d_0=9: h = 13116.735, D_2 - h = 13.264663; exactly d_0 log2 3 - 1 < D_2 - h < log2(3^d_0/2 + 1): ok
```

`review_cycles.py` (runtime about 0.3 s; c1 to c5 are exact, and c6 uses floats as marked):

```python
#!/usr/bin/env python3
"""Reviewer leg 3: the cycle side of claim (ii) on the maps x -> (3x + q)/2, x/2.

For q odd and prime to 3 (q = 1 is T), every cycle met from a start below
START_LIMIT is checked, in exact integers unless marked:

  c1  the least element is odd and its predecessor in the cycle is even;
  c2  K equals the sum of the depths v2(z_i + q) over the circuit starts;
  c3  the cycle identity 2^n prod(odd x) = prod(odd x)(3x + q);
  c4  2^n > 3^K and 2^n x_min^K <= (3 x_min + q)^K, the two exact steps of
      0 < n - K log2 3 <= K log2(1 + q/(3 x_min));
  c5  the height step (F2) in the coordinate x + q, for every circuit i and
      every j <= r around the cycle: (z_(i+j) + q) 2^s <= 3^s (z_i + q), with
      s the odd steps in between;
  c6  (floats, tolerance 1e-9) the block chaining of Section 5 with the
      cycle's own constant C = max(0, max_i (D_r(z_i) - 2 h_i)), w = C/2,
      Q = 1 + 2b: h_i + w <= Q^(floor(i/r) + 1) (h_0 + w) for every i, with
      r = 2, 3, 5, so that r > m occurs.

It also prints how far the least elements stay below the bound (L) in the form
q (120/ln 2) K^(143/10), and builds the family q = 2^n - 3^K, z = 3^K - 2^K:
a one-circuit cycle with K odd elements on the map with that q, for every K.
"""

import math
import sys

START_LIMIT = 2000
STEP_LIMIT = 20000
B = math.log2(1.5)
QQ = 1 + 2 * B


def step_q(x: int, q: int) -> int:
    """Return the image of x under x -> (3x + q)/2 or x/2."""
    return (3 * x + q) // 2 if x & 1 else x // 2


def v2(n: int) -> int:
    """Return the 2-adic order of the nonzero integer n."""
    return (n & -n).bit_length() - 1


def cycles(q: int) -> tuple[list[list[int]], int]:
    """Return the cycles met from starts below START_LIMIT, and the starts cut off."""
    found: dict[int, list[int]] = {}
    cut = 0
    for start in range(1, START_LIMIT):
        seen = set()
        x = start
        for _ in range(STEP_LIMIT):
            if x in seen:
                cyc = [x]
                y = step_q(x, q)
                while y != x:
                    cyc.append(y)
                    y = step_q(y, q)
                low = min(cyc)
                i = cyc.index(low)
                found.setdefault(low, cyc[i:] + cyc[:i])
                break
            seen.add(x)
            x = step_q(x, q)
        else:
            cut += 1
    return [found[k] for k in sorted(found)], cut


def check_cycle(cyc: list[int], q: int) -> list[str]:
    """Return the failed checks for one cycle listed from its least element."""
    fails = []
    n = len(cyc)
    odd = [x for x in cyc if x & 1]
    K = len(odd)
    x_min = cyc[0]
    if not (x_min & 1 and not cyc[-1] & 1):
        fails.append("c1")
    idx = [i for i in range(n) if cyc[i] & 1 and not cyc[i - 1] & 1]
    zs = [cyc[i] for i in idx]
    m = len(zs)
    depths = [v2(z + q) for z in zs]
    if sum(depths) != K:
        fails.append("c2")
    if (1 << n) * math.prod(odd) != math.prod(3 * x + q for x in odd):
        fails.append("c3")
    if not ((1 << n) > 3**K and (1 << n) * x_min**K <= (3 * x_min + q) ** K):
        fails.append("c4")
    h = [math.log2(z + q) for z in zs]
    for r in (2, 3, 5):
        for i in range(m):
            s = 0
            for j in range(1, r + 1):
                s += depths[(i + j - 1) % m]
                if (zs[(i + j) % m] + q) << s > 3**s * (zs[i] + q):
                    fails.append(f"c5 r={r}")
        D = [sum(depths[(i + j) % m] for j in range(r)) for i in range(m)]
        C = max(0.0, max(D[i] - 2 * h[i] for i in range(m)))
        w = C / 2
        for i in range(m):
            t = i // r
            if h[i] + w > QQ ** (t + 1) * (h[0] + w) * (1 + 1e-9):
                fails.append(f"c6 r={r}")
        nb = -(-m // r)
        if max(h) > QQ**nb * (1 + w) * h[0] * (1 + 1e-9):
            fails.append(f"c6 hmax r={r}")
    return fails


def main() -> int:
    bad = total = cut_total = 0
    worst = -math.inf
    seen_m = set()
    for q in range(1, 100, 2):
        if q % 3 == 0:
            continue
        found, cut = cycles(q)
        cut_total += cut
        for cyc in found:
            total += 1
            fails = check_cycle(cyc, q)
            if fails:
                bad += 1
                print("FAIL", q, cyc[:5], fails)
            K = sum(x & 1 for x in cyc)
            m = sum(1 for i in range(len(cyc)) if cyc[i] & 1 and not cyc[i - 1] & 1)
            seen_m.add(m)
            ratio = math.log2(cyc[0]) - math.log2(q * 120 / math.log(2)) - 14.3 * math.log2(K)
            worst = max(worst, ratio)
    print(f"cycles of 3x + q, q odd < 100 and prime to 3, from starts < {START_LIMIT}:"
          f" {total} checked, {bad} failed; starts cut off by the step limit: {cut_total}")
    print(f"circuit counts m met: {sorted(seen_m)}")
    print(f"largest log2(x_min / (q (120/ln 2) K^14.3)) over them: {worst:.2f}")
    fam_bad = 0
    for K in range(1, 61):
        n = (3**K).bit_length()
        q = (1 << n) - 3**K
        z = 3**K - 2**K
        cyc = [z]
        y = step_q(z, q)
        while y != z and len(cyc) <= n:
            cyc.append(y)
            y = step_q(y, q)
        odd = sum(x & 1 for x in cyc)
        m = sum(1 for i in range(len(cyc)) if cyc[i] & 1 and not cyc[i - 1] & 1)
        fam_bad += not (y == z and len(cyc) == n and odd == K and m == 1 and min(cyc) == z)
    print(f"family q = 2^n - 3^K, z = 3^K - 2^K, K = 1..60: one-circuit cycles with K odd"
          f" elements, failures: {fam_bad}")
    return 0 if bad == 0 and fam_bad == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
```

Output (exit status 0):

```
cycles of 3x + q, q odd < 100 and prime to 3, from starts < 2000: 169 checked, 0 failed; starts cut off by the step limit: 0
circuit counts m met: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 15, 17, 19, 25]
largest log2(x_min / (q (120/ln 2) K^14.3)) over them: -7.44
family q = 2^n - 3^K, z = 3^K - 2^K, K = 1..60: one-circuit cycles with K odd elements, failures: 0
```

`review_constants.py` (runtime well under 1 s; rational arithmetic only):

```python
#!/usr/bin/env python3
"""Reviewer leg 4: the constants and the algebra of Sections 4 and 5, in rationals.

Certified rational brackets, no floats:
  ln 2 in [S_N, S_N + 1/((N + 1) 2^N)], S_N = sum_{k<=N} 1/(k 2^k);
  e^(7/2) >= the Taylor partial sum to degree 40 (all terms positive).
Then every numeric step the proof prints is checked as an exact inequality.
"""

import sys
from fractions import Fraction as F
from math import factorial


def ln2_bracket(n: int = 60) -> tuple[F, F]:
    """Return rationals lo <= ln 2 <= hi."""
    s = sum(F(1, k * 2**k) for k in range(1, n + 1))
    return s, s + F(1, (n + 1) * 2**n)


def exp_lower(x: F, n: int = 40) -> F:
    """Return a rational lower bound for e^x, x > 0."""
    return sum(x**k / factorial(k) for k in range(n + 1))


def main() -> int:
    checks = []
    lo2, hi2 = ln2_bracket()
    checks.append(("ln 2 bracket width < 1e-18", hi2 - lo2 < F(1, 10**18)))
    # b = log2 3 - 1 < 3/5 from 3^5 < 2^8
    checks.append(("3^5 < 2^8, so log2 3 < 8/5 and b < 3/5", 3**5 < 2**8))
    # (L): multiplying n/K - log2 3 > 1/(360 K^(143/10)) by K, then dividing by
    # K / (3 x_min ln 2), uses these two exact rational facts
    checks.append(("143/10 - 1 = 133/10", F(143, 10) - 1 == F(133, 10)))
    checks.append(("360 / 3 = 120", F(360, 3) == 120))
    # 120/ln 2 + 1 < 175  <=  120 < 174 ln 2
    checks.append(("120/ln 2 + 1 < 175", 120 < 174 * lo2))
    checks.append(("log2 175 < 77/10: 175^10 < 2^77", 175**10 < 2**77))
    checks.append(("143/10 + 77/10 = 22", F(143, 10) + F(77, 10) == 22))
    # ln(22/ln 2) < 7/2  <=  22 < ln 2 * e^(7/2)
    checks.append(("ln(22/ln 2) < 7/2", 22 < lo2 * exp_lower(F(7, 2))))
    checks.append(("ln 2 - 1 < 0 (max of ln u - u/2 is at u = 2)", hi2 < 1))
    # eps algebra of Section 4, as polynomial identities checked on a 3 x 3 grid
    # (after clearing the denominator 2 + (2+b) lam both sides have degree <= 2
    # in each of b and lam, so agreement on the grid is agreement everywhere)
    ok = True
    for b in (F(0), F(1, 3), F(3, 5)):
        for lam in (F(1), F(2), F(7, 3)):
            den = 2 + (2 + b) * lam
            eps = (lam - 1) / den
            ok &= (1 - (2 + b) * eps) * den == 4 + b
            ok &= (1 + 2 * eps) * den == lam * (1 - (2 + b) * eps) * den
    checks.append(("eps = (lam-1)/(2+(2+b)lam): 1-(2+b)eps = (4+b)/den, 1+2eps = lam(1-(2+b)eps)", ok))
    bad = 0
    for name, good in checks:
        bad += not good
        print(f"  [{'ok' if good else 'FAIL'}] {name}")
    print(f"ln 2 in [{float(lo2):.18f}, {float(hi2):.18f}],"
          f" 120/ln 2 + 1 <= {float(120 / lo2 + 1):.4f},"
          f" 22/ln 2 <= {float(22 / lo2):.4f} < e^3.5 >= {float(exp_lower(F(7, 2))):.4f}")
    return 0 if bad == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
```

Output (exit status 0):

```
  [ok] ln 2 bracket width < 1e-18
  [ok] 3^5 < 2^8, so log2 3 < 8/5 and b < 3/5
  [ok] 143/10 - 1 = 133/10
  [ok] 360 / 3 = 120
  [ok] 120/ln 2 + 1 < 175
  [ok] log2 175 < 77/10: 175^10 < 2^77
  [ok] 143/10 + 77/10 = 22
  [ok] ln(22/ln 2) < 7/2
  [ok] ln 2 - 1 < 0 (max of ln u - u/2 is at u = 2)
  [ok] eps = (lam-1)/(2+(2+b)lam): 1-(2+b)eps = (4+b)/den, 1+2eps = lam(1-(2+b)eps)
ln 2 in [0.693147180559945286, 0.693147180559945286], 120/ln 2 + 1 <= 174.1234, 22/ln 2 <= 31.7393 < e^3.5 >= 33.1155
```

## Verdict

**refutation-failed**

Claims (i) and (ii), and the equivalence of the two forms of (ii), survived every commissioned attack. The proof is correct step by step, conditional on Evertse (1984), Theorem 2, as published, and on L328:

- L328 is used exactly as its statement field gives it.
- Display (14) is applied hypothesis by hypothesis as the library page states it. The only addition is the positivity of the constant, which the page does not print but which is the only reading in which the page's theorem has content (F1).

No counterexample exists in the computable models tried:

- the scan for r = 2, complete over all odd z with first depth up to 26, at λ = 1.1, 1.01 and 1.001;
- the maps x ↦ (3x+q)/2 for q = 5 and 7;
- the family of Section 8.

The models where the conclusion fails each break a named step that does not hold for T: fact (F3) and integrality for rational cycles, fact (F1) for the mod-30 map, and uniformity in q for the family q = 2^n − 3^K.

The integrator should correct the following; none of them carries weight for (i) or (ii):

- **F2:** the effectivity sentence in the `statement:` field is inexact at r = 1, and it describes the proof rather than the statement; the Statement section misidentifies C(r, λ) and makes an unsupported claim about Evertse's proof. Whether repairing the field makes a new frozen subject is the grader's decision under the contract.
- **F3:** the "Reading" paragraph rests on two outside sources that this review did not verify (R1 and R4), and R1 has an undefined symbol k.
- **F5:** Section 9's "three places" list is incomplete.
- **F6:** the evidence index describes its coverage slightly inexactly, and the bound sub-leg of check 3 cannot fail on its inputs.
- **F1:** the library page should record the positivity of C.
