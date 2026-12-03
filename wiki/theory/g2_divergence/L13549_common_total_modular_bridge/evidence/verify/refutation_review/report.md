---
name: theory/g2_divergence/L13549_common_total_modular_bridge/evidence/verify/refutation_review/report
title: "Refutation review of claim L13549: the common-total modular bridge"
desc: |
  Refutation-charge whole-claim review of L13549 (the common-total
  modular bridge), examined 2026-12-03 by a fresh-context reviewer
  (Claude Opus 5.5), not the author. Attacks: the Fourier cancellation,
  the use of the imported bound hypothesis by hypothesis against the
  library's page, the conductor certificate recomputed in interval
  arithmetic with the true coefficients, the passage from a congruence to
  a legal integer path, and the construction run end to end at small
  parameters by two routes. Findings: an unstated condition b >= 1 that
  the stated parameters meet, a theorem worded without its condition on
  the proof page, a reading of "reaches", and overstated evidence notes.
  Verdict: refutation-failed.
tags: []
sources: []
created: 2026-12-03T03:33:14Z
updated: 2026-12-03T03:33:14Z
---

# Refutation review of claim L13549: the common-total modular bridge

***

## Subject

- **Claim.** L13549, "common total modular bridge". Convention `[map: C and Syracuse S]`.
- **Reviewer.** A fresh-context reviewer, not the author, given only this assignment. Model: Claude Opus 5.5. I had no part in building the claim, its proof or its evidence.
- **Frozen subject.** Frozen on 2026-12-03 at 02:44:42Z. Repository-relative paths:
  - `wiki/theory/g2_divergence/L13549_common_total_modular_bridge/_index.md`: its `statement:` field and its Statement section only.
  - `wiki/research/g2_divergence/positive_density_constant/entropy_route/s09_common_total_routing.md`: the proof.
  - `wiki/research/g2_divergence/positive_density_constant/entropy_route/_index.md`: Section 1 up to the comparison with other constants, "How the argument runs", and "Where each numbered item lives".
  - `wiki/research/g2_divergence/positive_density_constant/entropy_route/evidence/`, whole.
  - `library/vandehey_2016_differencing_methods_korobov_type_exponential_sums/theorem_5_1.md`.
- **Scope.** The claim is conditional on one published result: Theorem 5.1 of J. Vandehey (arXiv:1606.07911v1), together with the constant of its Lemma 4.2 and the quantity of its display (3). It is used for base 2 and moduli that are powers of 3. I take the theorem as the premise page states it. Its proof is outside the subject.
- **Independent reasoning.** Parts (c) and (d), the commissioned attacks, and findings F1 to F6.
- **Computation.** Three programs of my own, given in full under "Computations" with their commands and outputs. They are to be filed beside this report. I also reran the frozen evidence with and without `--quick`.

## Independence

- **Separation from authorship.** I worked only from the assignment folder. The hand-off message named the checkout and the rules of this machine. It said nothing about the mathematics of the claim. I did not open `handoff_reviewer.md.txt`.
- **What I read, in full:**
  - `assignment.md` and `contract.md`;
  - `subject/statement.md`, `subject/s09_common_total_routing.md` and `subject/route_index_extract.md`;
  - `subject/premises/vandehey_theorem_5_1.md`;
  - `subject/evidence/_index.md` and `subject/evidence/main.py`;
  - `subject/evidence/util/certify_korobov_routing.py`, `subject/evidence/util/certify_korobov_bridge_audit.py` and `subject/evidence/util/require.py`.

  I listed the folder's file names. I did not open the other `util/` modules, the C++ kernels or `assets/`, which belong to other clauses.

- **What I ran:**
  - The command line of `subject/evidence/_index.md`, with and without `--quick`, in the checkout named by the hand-off, without opening its files.
  - My three programs, with that checkout's interpreter (Python 3.14.6, mpmath 1.3.0, numpy 2.5.3).
  - A short probe that printed the interpreter's package versions. It is not relied on and not retained.
- **Frozen subject unchanged.** I edited nothing in the subject folder or in the checkout. By design, `main.py` compiles its two kernels and writes their fresh output into the evidence folder's `output/` directory, so running it wrote files there. I did not open them. I could not compare the extraction byte for byte with the checkout, because opening the checkout was not allowed. The rerun printed the same figures as the extracted proof page and evidence notes: coverage through 4055466, margin 2212347/20, and the thirteen interval endpoints. My own program checks those endpoints independently.
- **Excluded exposure.** None. I did no web search. I opened no other file on the machine. I started no other agent and had no contact with the author.

## (a) Restatement

**Fixed numbers.**

- b = 327500, N = 240000.
- L = 2·3^327501 and A = L + 1.
- d = 2N = 480000 and K = NA = 240000·(2·3^327501 + 1).

**Convention.**

- C(n) = n/2 for even n and 3n + 1 for odd n.
- On odd n, S(n) = (3n+1)/2^{v₂(3n+1)}.
- For an integer e ≥ 1, the inverse step is I_e(x) = (2^e x − 1)/3.

**Block map.** For a label a in {1, …, L}, F_a(z) = (9z + 2^a + 3)/2^A. As a rational affine map, F_a is the inverse of x ↦ I_a(I_{A−a}(x)) = (2^A x − 2^a − 3)/9. That block applies I_{A−a} first and I_a second. Modulo any power of 3, where 2 is invertible, F_a sends units to units.

**Hypothesis.** Vandehey's Theorem 5.1, exactly as the premise page states it, for base 2 and m a power of 3.

**Conclusion.** For every integer q with 1 ≤ q ≤ 3570000, put H = q + 480000. Then:

- **(a)** For every unit z mod 3^H and every unit r mod 3^H, consider the L^N words (a₁, …, a_N) in {1..L}^N. Strictly more than L^N·3^{−H} of them satisfy F_{a_N}(…F_{a₁}(z)…) ≡ r (mod 3^H), with F_{a₁} applied first.
- **(b)** Take any positive integer x with 3 ∤ x (odd or even) and any unit y mod 3^q. Then there are e₁, …, e_d with:
  - each e_i in [1, L], and e₁ + … + e_d = K exactly;
  - x₀ = x and x_i = I_{e_i}(x_{i−1}) integers for all i;
  - x₁, …, x_d positive, odd and prime to 3;
  - x_d ≡ y (mod 3^q).

  The stated consequences are C^{K+d}(x_d) = x and S^d(x_d) = x/2^{v₂(x)}, the odd part of x. I read "reaches x in exactly K+d steps" as "the (K+d)-th iterate equals x"; see F3.

- **(c)** K < 3^327513.

## (b) Checklist verdicts

| Item | Verdict | Basis |
|---|---|---|
| "almost all" quietly upgraded to "all" | Not present | (a) and (b) say "every". They follow from a Fourier bound that holds at every character, inverted at every single residue r. No average or density statement is upgraded. |
| Induction that presupposes termination | Not present | There are two inductions. One is the finite legality chain over d inverse steps. The other is Lemma 9.3 over k, with explicit bases at k = 1 and k = 2. The forward orbit of length K + d is built explicitly. |
| Probabilistic or averaging heuristics presented as proofs | Not present | The "law" μ is the exact counting measure on L^N words. The estimate is a deterministic Fourier inversion. |
| Circular use of a statement equivalent to the claim | Not present | No Collatz convergence or reachability statement is used. The only input is an exponential-sum bound. |
| Exceptional sets dropped from density arguments | Inapplicable, and nothing dropped | There is no density argument. Every character is treated: conductor 0, conductor 1, conductors 2 to 2N+b, and conductors above 2N+b. |
| Finite verification cited as more than base-case coverage | Not present | The certificates check finitely many scalar facts, and that is all the claim needs: q is bounded, so the conductors used lie in [327503, 4050000]. Lemma 9.3 is proved for every k by induction. The verified range of starts (about 2^71) is not used. |
| Convergence of a relaxed or averaged system standing in for the actual objects | Not present | Modular hits correspond exactly to legal integer inverse words. Both routes of my small-parameter check confirm this word for word. |
| 2-adic conjugacy misuse (this repository) | Not present | No shift or 2-adic conjugacy is used. Residues pass to integers through exact rational affine maps, and integrality is proved from the congruence modulo 3^{q+d}. |
| Model-class transport instead of entailment | Inapplicable | No axiom systems or certificate classes are involved. |
| Uniformity over an infinite family asserted from finitely many instances | Not present | All constants are fixed numbers and do not depend on x or y. The argument for (b) is uniform in x. Lemma 9.3 holds for all k ≥ 1 by induction and is used only for k ≤ 12. |
| Extremal claims audited in the claim's own units | Inapplicable | The claim makes no sharpness, infimum or supremum statement. For information: 327513 is the least exponent e with K < 3^e, and the coverage end 4055466 was recomputed exactly. |
| Consequence sentences are claim surfaces | Pass; attacked separately | Sentences attacked one by one: "So … reaches x in exactly K+d steps" (F3); "S … in exactly d steps"; "it sends units to units"; "Hence 3^H e^{−19N} < e^{−1} < 1/2"; "Every character with 2 ≤ h ≤ 2N+b therefore has a zero factor" (true here, needs b ≥ 1, F1); "At conductor one the full transform is −1/2". All hold. |
| Carry hypotheses actually used | Pass | The imported bound's own hypotheses are all met (m = 3^c, the frequency prime to m, k ≥ 0, T = L ≥ 1). The proof also needs b ≥ 1, which b = 327500 meets but the page never states (F1). The conditions 3 ∤ x and y a unit are stated. |
| A composition inherits its unproved premises | Pass | The one unproved premise, Vandehey's Theorem 5.1, is an explicit hypothesis in both the `statement:` field and the Statement section. The proof page's own Theorem 9.1 sentence omits it (F2). |
| Reproducibility notes are claims | Pass, with minor overstatements (F4) | I reran the stated line verbatim, with and without `--quick`. Both print `ALL CHECKS PASS`, with 15 and 14 checks. The figures 4055466 and 2212347/20 reproduce. "Two computations that share no code" and "checks every scalar inequality" are overstated. |
| Verifier quotations are claims | Inapplicable for this reviewer | The subject excludes the card's standing text and quotes no verifier. The grader makes this check. |
| Verdict words spelled in full | Pass | This report writes them in full. |
| Certified-bracket functions fail loudly | Pass | Both log-bracket routines use a fixed number of series terms plus a rational tail bound. Their callers `require` the bracket to sit strictly inside the stated rationals, and `require` raises even under `python -O`. No iteration cap returns a value. The imported bound has no period restriction, so no window issue arises; T = L is in any case at most a third of a period at every conductor used. |
| A harness leg with no failing input is decoration | Pass | Each (f) leg has a failing input. The coverage leg fails for q_max ≥ 3575467 (then H > 4055466). The margin leg fails at N = 230000 (19N − (3570000 + 2N)·u₃ < 0). The pinned figures fail on any change. My own legs also have failing inputs: the b = 0 control fails as predicted, the "(a) holds" column is False when q > b, and the reversed-order control detects a wrong composition order. |
| A gate that reads caches instead of re-running is defective | Pass for clause (f) | Both routing modules recompute at import in a fresh process. `--quick` reads a retained kernel record, but only for clauses (a) and (c), which this claim does not use. |
| Correlated samples before statistical inference | Inapplicable | No statistics are used. |
| Each check matched to its actual coverage | Done | See "What the computations cover" under Computations. |

## (c) Weakest steps, re-derived

**C1. The Fourier cancellation (Section 9.1 and the start of 9.4).**

Work modulo 3^H and put λ = 9·2^{−A}. Starting from z, after N blocks the value is

Z_N = λ^N z + Σ_j λ^{N−j}·2^{−A}·(2^{a_j} + 3).

For a frequency u of conductor h, the labels are independent, so

μ̂(u) = e(uλ^N z/3^H) · ∏_{j=1}^{N} E_a[ e(v_j (2^a + 3)/3^H) ], with v_j = uλ^{N−j}2^{−A}.

λ is 9 times a unit, so v_j has conductor max(h − 2(N−j), 0). The conductors met are therefore h, h−2, …, h−2(N−1), and a factor of conductor ≤ 0 equals 1.

Now take one factor of conductor c ≥ 1, and let v′ be the unit part of its frequency. The factor equals e(3v′/3^c) · L^{−1} Σ_{a=1}^{L} e(v′ 2^a/3^c). The added 3 contributes only the unimodular phase e(3v′/3^c), which equals 1 when c = 1.

- **c = 1.** Modulo 3, 2^a alternates 2, 1, …, and L is even. The factor is −1/2.
- **2 ≤ c ≤ b+2.** The order of 2 modulo 3^c is 2·3^{c−1}, which divides L. So the sum runs L/(2·3^{c−1}) times over every unit, and the Ramanujan sum c_{3^c}(v′) is 0 for c ≥ 2. The factor is 0.
- **c = b+3.** Uniformity fails there. My program confirms this for b ≤ 3, so the range 2 to b+2 is exact.

Every conductor h in [2, 2N+b] meets a zero factor:

- If h ≤ b+2, the last factor (conductor h) is zero.
- Otherwise, let i be the least index with h − 2i ≤ b+2. Then h − 2i is b+1 or b+2. Both lie in [2, b+2] exactly when b ≥ 1. Also i ≤ ⌈(h−b−2)/2⌉ ≤ N−1, so this factor is one of the N.
- This covers both parities. With b = 0, odd conductors would have no zero factor (F1).

At conductor 1 the leading phase is 1, because v₃(uλ^N) ≥ H − 1 + 2N ≥ H. So μ̂(u) = −1/2. The uniform law on units has transform c_{3^h}(u′)/φ(3^h): −1/2 at h = 1, and 0 at h ≥ 2. The two transforms therefore agree at every conductor ≤ 2N+b.

**C2. The imported bound and the conductor certificate (Sections 9.2 and 9.3, displays (42) to (44)).**

If h > 2N+b, all N factor conductors lie in [h − 2N + 2, h] ⊆ [b+3, H]. Apply (42) with m = 3^c, T = L and multiplier v′. Divided by L, the factor is at most

(A_k·3^{α_k c}·L^{γ_k−1} + B_k·3^{−α_k c}·L^{ν_k−1}) · (1 + c·log 3)^{2^{−k}}.

Upper interval end. The first term needs log A_k + α_k c·log 3 + (γ_k − 1)·log L ≤ −t_k.

- γ_k < 1 for k = 0..12 (checked exactly), so (γ_k − 1)·log L ≤ (γ_k − 1)·ℓ, since ℓ ≤ log L. Using ℓ is the right rounding.
- α_k c·log 3 ≤ α_k c·u₃.
- log A_k ≤ (k+5)·u₂, by Lemma 9.3.
- Solving for c gives the floor formula of (43).

Lower interval end. The second term needs log B_k − α_k c·log 3 + (ν_k − 1)·log L ≤ −t_k.

- ν_k ≥ 1 for k = 0..12 (checked exactly), so (ν_k − 1)·log L ≤ (ν_k − 1)·u. Using u is the right rounding.
- −α_k c·log 3 ≤ −α_k c·ℓ₃.
- log B_k ≤ 4u₂ for k ≥ 1, and log B₀ = log 3 ≤ u₃.
- Solving for c gives the ceiling formula of (43).

The log factor. Since e^16 > (8/3)^16 > 1 + H_*·u₃, the factor is below e^{16·2^{−k}}. Each term is then at most e^{−20}, and 2e^{−20} < e^{−19}.

Lemma 9.3, re-derived:

- C(t) = 1 + 1/(3^t − 1) < 1 + 1/t, because 3^t − 1 > t·log 3 > t.
- A₁² < 24·4·3 + 6 + 18 = 312 < 64².
- B₁² = 6^{3/2}·C(1/2)·B₀ < 44.1·B₀ < 54·B₀ = 162 < 16².
- A₂² < 24·80·7 + 6 + 18·64 = 14598 < 128².
- For k ≥ 2 the B-step uses α ≤ 1/6, and B_k² < (945/64)·B_{k−1} < 256.
- For k ≥ 3, A_k² < 24·(2^{k+4} + 16)·2^{k+1} + 6 + 18·2^{k+4}. Divided by 2^{2k+10} this equals 3/4 + 3/2^{k+2} + 6/2^{2k+10} + 9/2^{k+5}, which decreases in k and is 57606/65536 at k = 3.
- My interval computation of the true coefficients gives B_k ≤ 11.74 and A_k ≤ 0.69·2^{k+5} for k = 1..12.

The union of the J_k is [68, 4055466]. Consecutive intervals overlap, so the union covers [327503, 4050000]. Hence every factor is below e^{−19}, and |μ̂(u)| ≤ e^{−19N}.

**C3. From a congruence to an integer path (end of Section 9.4).**

Fix a unit lift ỹ of y modulo 3^H. Clause (a) at r = x mod 3^H gives a word w with F_w(ỹ) ≡ x. This r is a unit because 3 ∤ x, and the parity of x plays no role.

Over Q, F_w(Y) = (9^N·Y + c_w)/2^K. So 2^K x − c_w = 9^N·ỹ + 3^H·t for some integer t. Hence G_w(x) := F_w^{−1}(x) = ỹ + 3^q·t is an integer congruent to y modulo 3^q.

Step by step, G_w applies I_{A−a_N}, then I_{a_N}, then I_{A−a_{N−1}}, and so on. So e = (A − a_N, a_N, …, A − a₁, a₁). Each entry lies in [1, L], and they sum to NA = K.

Integrality of the end point forces integrality of every step. Write

3^d·x_d = 2^K x − Σ_i 3^{i−1}·2^{e_{i+1} + … + e_d}.

Reducing modulo 3 gives 2^{e₁}x ≡ 1, so x₁ is an integer. Now repeat from x₁ with d − 1 steps.

Then:

- If x > 0 is an integer and (2^e x − 1)/3 is an integer with e ≥ 1, that value is at least 1/3, so it is positive. It is odd because its numerator is odd.
- Each x_i with i < d is prime to 3, because the next step is integral.
- x_d is prime to 3 because it is congruent to the unit y.

Forward: 3x_i + 1 = 2^{e_i}·x_{i−1}. So one 3n+1 step followed by e_i halvings returns x_{i−1}; every intermediate 2^j·x_{i−1} with j ≥ 1 is even. In total that is d + K steps of C. For S: v₂(3x_i + 1) = e_i when i ≥ 2, and e₁ + v₂(x) when i = 1. So S^d(x_d) is the odd part of x.

## (d) Strongest attack

The strongest attack I tried was to find a character whose transform is neither forced to zero nor bounded by e^{−19N}. Such a character would break the inversion behind (45). There are two possible holes.

1. **A character of conductor h ≤ 2N+b with no factor conductor in [2, b+2].** The conductors met step down by 2, so they keep the parity of h. The hole exists exactly when [2, b+2] contains no number of that parity, which happens only for b = 0 and odd h.
   - Witness at b = 0: at (b, N, q) = (0, 2, 2), my program finds 18 characters of conductor 3 with no zero factor and a nonzero transform. At (0, 2, 1), the law is uniform only modulo 3^2, although 2N + b = 4.
   - At b = 327500 the hole is empty, since [2, 327502] contains both parities.
   - With b ≥ 1, the program confirms exact uniformity through conductor min(H, 2N+b) in every case tested, at both parities (for example (1, 3, 1), with conductors 4 to 7).
2. **A gap in the J_k, or an endpoint rounded the wrong way.** I recomputed the certificate by a structurally different route: interval arithmetic for log 2 and log 3, the true coefficients A_k and B_k, the true log factor, and integer bisection on the inequality itself.
   - Every interval of the author lies inside mine.
   - On each of the author's intervals, the factor is below 2.58·10^{−9}, which is less than e^{−19} ≈ 5.60·10^{−9}.
   - Both unions cover [327503, 4050000].

Both holes are closed, so the attack fails. I found no step that fails. The only link not checked here is the imported bound (42), which the claim carries as an explicit hypothesis.

## (e) Dependencies

- **Claims consumed: none.** The proof page names no claim of the corpus. Its only links go to the route index and to the library page of the imported theorem. There is no ledger standing to check. The assignment's derived list, "none", holds under any reading of the ledger. I had no access to the live ledger, and with no consumed claim it cannot change (e).
- **Published result consumed: Vandehey, Theorem 5.1** (with the Lemma 4.2 constant and the display (3) quantity). Its library read status is "claims checked", and its proof is not verified. It is an explicit hypothesis of the claim, so it is assumed, not certified. The `statement:` field ("Conditional on one statement whose proof is not verified in the corpus") and the Statement section ("Assume the bound …") both show the condition. No conditional conclusion appears there as unconditional. The proof page's Theorem 9.1 omits it (F2).
- **Used as the premise page states it.** Checked hypothesis by hypothesis:

| Premise page | Use in the proof | Match |
|---|---|---|
| base b ≥ 2, an integer | 2 | yes |
| P, a finite set of primes prime to b | {3} | yes |
| Q = ∏p, s = \|P\| | Q = 3, s = 1 | yes |
| M = ∏ p^β exactly dividing b^{2·ord(b,Q)} − 1 | ord(2 mod 3) = 2; 2^4 − 1 = 15; 3 ∥ 15; M = 3 | yes |
| C_{P,α} = ∏ p^α/(p^α − 1) | C(t) = (1 − 3^{−t})^{−1}, the same quantity | yes |
| m with all prime factors in P | 3^c for c in [b+3, H] | yes |
| gcd(a, m) = 1 | the unit part of each factor's frequency | yes |
| integer k ≥ 0 | 0 to 12 | yes |
| integer N ≥ 1; sum over 1 ≤ n ≤ N | T = L; sum over a = 1..L | yes |
| no restriction of N to one period | not needed; L ≤ period/3 at every c ≥ b+3 in any case | yes |
| α_k = 1/(2^{k+2} − 2); γ₀ = 0; ν₀ = 1; A₀ = 1; B₀ = M | the same, with B₀ = 3 | yes |
| γ_k and ν_k recursions | identical | yes |
| A_k² = 2^{s+2}·Q·(A+B)·C(α) + 2Q + 2AM·C(1+α) | 24(A+B)·C(α) + 6 + 6A·C(1+α) | yes |
| B_k² = 2^{1+α}·B·M·Q^α·C(1−α) | 2^{1+α}·B·3^{1+α}·C(1−α) | yes |
| factor (1 + log m)^{2^{−k}} | the same; the page does not name the log base (F5) | yes |

- **Other things the proof rests on.** These are textbook facts, proved inline or re-derived here, not corpus claims:
  - 2 is a primitive root modulo every 3^h (lifting the exponent: v₃(4^n − 1) = 1 + v₃(n));
  - Ramanujan sums modulo 3^h vanish for h ≥ 2;
  - Fourier inversion on Z/3^H;
  - e > 8/3;
  - the series brackets for log 2 and log 3.

  I found no other premise, so I report no defect in the assignment.

## Commissioned attacks

Each attack below failed to break the claim, and the reason is given.

1. **Clause (a) against (45).** (45) gives μ(r) > 3^{−H} for the law of the N-block composite.
   - **Count of words.** μ is the uniform measure on the L^N words, so the count is L^N·μ(r) > L^N·3^{−H}.
   - **Order of composition.** Reversing a word is a bijection that preserves the uniform law, so the count does not depend on the order. The bridge uses the same order as (a). Routes A and B of my program agree word for word, and a reversed-order control is detected, so that comparison really tests the order.
   - **Arbitrary start z.** z enters the transform only through the unimodular phase e(uλ^N z/3^H), so every unit z is covered.
2. **Does (b) follow from (a)?** Yes. Take z to be a unit lift of y and r = x mod 3^H, then argue as in C3.
3. **Statement field, Statement section, Theorem 9.1 and Corollary 9.2, quantifier by quantifier.**
   - q: every integer 1 ≤ q ≤ 3570000 in all four texts.
   - x: every positive x prime to 3 in the field and the section. Theorem 9.1 says odd x, and Corollary 9.2 extends it to even x.
   - y: every unit modulo 3^q in all four.
   - Odd steps: exactly d.
   - Total valuation: exactly K.
   - Each valuation in [1, L].
   - Odd and prime to 3: x₁, …, x_d, which Theorem 9.1 calls the intermediate states and Corollary 9.2 the newly constructed states. x₀ is correctly not claimed odd.
   - Forward counts: K + d for C, and d for S. Corollary 9.2 adds the total valuation K + v₂(x), which is true.
   - Clause (a) is not a numbered theorem. It is display (45), whose start "any fixed unit lift of y" ranges over all units.
   - K < 3^327513 appears in all four. Theorem 9.1 adds the tower bound (317/200)·327513 + 4 < 2^19, which is true and is not part of the claim.
   - The only difference is that Theorem 9.1 does not carry the condition on Vandehey's theorem (F2).
4. **Block map and its inverse.** Checked symbolically over Q for b = 0..2 and all labels, and confirmed by Route A = Route B.
5. **The transform is a phase times N factors, and the list of conductors.** Derived in C1. Checked numerically at every character of three small cases (to within 10^{−9}).
6. **Factor values at conductor 1 and at conductors 2 to b+2, and the added 3.** Derived in C1. Checked exactly by residue counts for b ≤ 3. The added 3 changes only a unimodular phase.
7. **A zero factor at every conductor from 2 to 2N+b, at both parities.** True for b ≥ 1 (F1).
8. **Equality with the uniform law at conductor 1.** Both transforms are −1/2.
9. **The published bound, hypothesis by hypothesis.** All met; see the table in (e).
10. **Lemma 9.3 at k = 1, k = 2 and in the induction.** Re-derived in C2. The true coefficients sit well inside the stated bounds.
11. **The brackets for log 2 and log 3.** Confirmed by interval arithmetic.
12. **The two inequalities behind (43).** Every rounding goes the safe way, and the signs of γ_k − 1 and ν_k − 1 are as needed for k = 0..12 (C2).
13. **Overlap and coverage at the largest q.** Consecutive intervals overlap. The union reaches 4055466 ≥ H_* = 4050000.
14. **(44) and the constant e^{−19}.** Holds, with room to spare under the true constants.
15. **The inversion and the count of characters.** Fewer than 3^H characters have conductor above 2N+b. Each contributes at most 3^{−H}·e^{−19N}, so |μ(r) − u_H(r)| < e^{−19N}.
16. **(45).** The uniform law gives each unit 3/(2·3^H), and e^{−19N} < 3^{−H}/e. So μ(r) > 1.13·3^{−H} > 3^{−H}.
17. **From a congruence modulo 3^{q+d} to an integer end point in the class of y.** C3.
18. **Integer, positive, odd and prime to 3, for odd and even x.** C3. Checked at small parameters on 20 starting values x, including 1, 2, 4, 8, 16, 32, 64, 128 and 1000.
19. **Forward step counts K + d and d.** C3. Simulated at small parameters.
20. **K < 3^327513.** Checked by exact integer comparison. Also K > 3^327512, so the exponent is the least that works.
21. **Base of the logarithm in (42).** The page does not name it (F5).
22. **The transcription of (42) at small moduli.** For 3^2 ≤ m ≤ 3^10 and k = 0, 1, 2, no sum exceeds the stated bound. The smallest ratio of bound to sum is 8.5. This probe can only falsify the transcription, never confirm it.

## Findings

**F1. A hypothesis the page leaves unstated (no defect at the stated parameters).** "Every character with 2 ≤ h ≤ 2N+b therefore has a zero factor" needs b ≥ 1. The reason is that [2, b+2] must contain an odd number for odd conductors. The page does not say this. b = 327500 meets it.

- Witness that the condition matters: at (b, N, q) = (0, 2, 2), there are 18 characters of conductor 3 with no zero factor and a nonzero transform. At (0, 2, 1), the law projected modulo 3^c is uniform only for c ≤ 2, although 2N + b = 4.
- Suggested repair: add "(b ≥ 1, so that [2, b+2] meets both parities)".

**F2. Presentation: Theorem 9.1 does not state its condition.** The sentence of Theorem 9.1 on the proof page states no condition. The section's "Input" paragraph and §9.2 name the import ("claims checked; proof not verified"). The claim itself (the `statement:` field and the Statement section) carries the condition. Suggested repair: open Theorem 9.1 with "Assume Vandehey's Theorem 5.1 for base 2 and moduli 3^h." This does not affect the claim's statement.

**F3. A reading of "reaches x in exactly K + d steps" (no defect under the literal reading).** What is proved is C^{K+d}(x_d) = x and S^d(x_d) = the odd part of x. Under a first-arrival reading:

- First arrival also follows when x lies on no cycle. If C^s(x_d) = x for some s < K + d, then C^{K+d−s}(x) = x, so x would lie on a cycle.
- For x in {1, 2, 4} it also holds, at the stated parameters:
  - x = 1: x₁ = 1 needs e₁ = 2, so a_N = L − 1. Then I_{L−1}(1) is not an integer.
  - x = 2: an early arrival needs x₁ = 1, so e₁ = 1 and a_N = L. Then x₂ = (2^L − 1)/3 has v₃ = b + 1 ≥ 1, so x₃ is not an integer.
  - x = 4: x₁ = 1 is impossible.
  - The small-parameter run found no early arrival.
- For x on a hypothetical nontrivial cycle, first arrival is not proved.

The route's Section 1 convention ("a point reaches itself in zero steps") supports the literal reading. Suggested wording: "C^{K+d}(x_d) = x".

**F4. Evidence notes overstate slightly (minor; no effect on the verdict).**

- `_index.md` and the `main.py` docstring say the two clause (f) computations "share no code". Both import `util.require`. Both also run the same closed-form ceiling/floor formulas with the same six-digit brackets and the same Lemma 9.3 envelopes. They are two implementations of one route, not two independent routes. My interval-arithmetic program supplies a different route.
- The proof page says the certificate "checks every scalar inequality using rational arithmetic". Several elementary facts are not coded: C(t) < 1 + 1/t, C(1/2) < 3, C(1+α) < 3, 6^{3/2}·C(1/2) < 54, e > 8/3 (a comment only), and e > 5/2 (the code checks only 5/2 > 2). The page asserts "B₁² < 54·B₀" without its one-line reason. All of these are true, and my program checks the true coefficients directly.
- `main.py` reports results through `tools.Checker`, which is outside the subject and which I did not read. My verdict does not rely on that harness.

**F5. Log base unspecified on the premise page (no defect).** The page writes "log m" without a base. The proof uses the natural log. (44) only needs log(1 + log_β m) < 16, and this holds for every base β ≥ 2. The worst common case is base 2: ln(1 + 4055466·log₂3) ≈ 15.68 < 16. Bases e and 10 give smaller values.

**F6. What the small-parameter check shows (scope note, not a defect).** It confirms the parts of the argument that do not depend on the parameters:

- the block formula and its inverse;
- the list of conductors and the factorization of the transform;
- exact vanishing at conductors 2 to b+2, and the b ≥ 1 requirement;
- uniformity through conductor 2N+b;
- the word-for-word match between modular hits and legal integer inverse words, which fixes the composition order;
- every legality condition, and the forward counts for C and S.

When q ≤ b, clause (a) holds outright at small parameters, with every pair (x, y) reachable. When q > b, it fails at small parameters. For example, at (1, 2, 2) the least count is 0 against L^N·3^{−H} = 0.444. So the decay at conductors ≥ b+3 is exactly what the imported bound supplies. The small check says nothing about that decay at the stated parameters. That part rests on (42), which is assumed, and on the conductor coverage, which my interval program checks given (42).

## Verdict

**refutation-failed.**

The proof survives every commissioned attack, given the imported bound (42), which the claim states as its explicit hypothesis. This review supports the implication only. Whether Vandehey's Theorem 5.1 holds as the premise page states it remains unresolved here. F1 to F5 are presentation or reading notes. None of them affects the truth of the frozen statement or the validity of its proof.

## Computations

### Frozen evidence rerun

Command, from the checkout root:

```
nice -n 19 uv run --no-sync python wiki/research/g2_divergence/positive_density_constant/entropy_route/evidence/main.py
```

Output of the default run:

```
Kernels
  [ok] (a) the level-17 information kernel reproduces its record
  [ok] (a) the depth-22 joint mass kernel reproduces its record
Entropy tail
  [ok] (b) Section 4: J_h <= 6 2^128 h^-7 on every checked interval
  [ok] (b) 1760 comparisons, largest ratio below 0.856833 at (100, 7)
  [ok] (c) Section 5: J_h <= 6 2^97 h^-7 from the kernel, the profile and the induction
  [ok] (c) 1683 bins, 179748 rows, largest ratio below 0.810529 in [16930649, 17099956)
  [ok] (d) Section 6: J_h <= 6 2^96 h^-7 from the continuous-reference profile
  [ok] (d) 1729349 rows, largest ratio below 0.677
Positive cylinder
  [ok] (e) Section 8: root floor above 31/1000 on every lift of a cylinder of depth 3561250
  [ok] (e) least packing margin 3233.25 and propagation sum below 13/10
  mixing 1.263877624803113, rejection 0.035401088729647, late tail 2.328e-09, total 1.299278715861067, initial mass 1.7799961853
Routing
  [ok] (f) Section 9: conductor intervals and Fourier margin of Theorem 9.1
  [ok] (f) intervals reach 4055466, margin 2212347/20
  k =  0: conductors 68 to 654937
  k =  1: conductors 169 to 982328
  k =  2: conductors 164093 to 1309637
  k =  3: conductors 398358 to 1625058
  k =  4: conductors 672331 to 1938518
  k =  5: conductors 969869 to 2253588
  k =  6: conductors 1282114 to 2570114
  k =  7: conductors 1604779 to 2885830
  k =  8: conductors 1937210 to 3196363
  k =  9: conductors 2282784 to 3493658
  k = 10: conductors 2651003 to 3762108
  k = 11: conductors 3062462 to 3970484
  k = 12: conductors 3559259 to 4055466
  [ok] (f) Section 9: the same intervals by a second computation
  [ok] (f) second computation reaches 4055466 with margin 2212347/20
Terminal crossing, census, clocks and the two constants
  [ok] (g) Sections 10 to 14: terminal, census, clock, seed and tower gates
ALL CHECKS PASS (15 checks)
```

The `--quick` run printed the same lines with two differences. The first kernel line is replaced by `--quick: the level-17 kernel is not rebuilt; its retained record is read`, and the run ends with `ALL CHECKS PASS (14 checks)`. I did not time either run.

### Rerun instructions for my programs

The three programs below are filed beside this report. Each uses only the standard library plus mpmath (the first) or numpy (the third), both present in the checkout's environment.

- As run: `nice -n 19 <checkout>/.venv/bin/python -I <program>`.
- From the repository root after filing: `nice -n 19 uv run --no-sync python -I wiki/theory/g2_divergence/L13549_common_total_modular_bridge/evidence/verify/refutation_review/<program>`.

### Independent routes

- **The conductor certificate.**
  - The author's route uses closed-form ceiling/floor endpoints, fixed six-digit rational brackets for log 2 and log 3, the coarse envelopes of Lemma 9.3, and the cap e^{16·2^{−k}} on the log factor. It is implemented twice with the same formula.
  - My route (`conductor_cover_interval.py`) uses interval arithmetic with outward rounding at 256 bits. It uses the true A_k and B_k from the recursion, the true log factor, and integer bisection on the inequality itself.
  - A wrong rounding direction, a sign error in γ_k − 1 or ν_k − 1, a ceiling/floor off by one, or a wrong envelope would make an author interval stick out of mine or fail the direct endpoint test. My route uses none of the author's brackets, envelopes or closed forms, so it cannot repeat such an error.
  - Shared ground: the exponent and coefficient recursions. These are the premise's definitions, which I transcribed from the premise page myself and compared term by term.
- **The construction** (`small_parameter_bridge.py`).
  - Route A pushes all words forward modulo 3^H.
  - Route B searches backwards from the integer x with exact inverse steps, keeping only integral values.
  - A wrong composition order or a wrong block formula would make the two word sets differ. The negative control shows the comparison is sensitive to order.

### What the computations cover

- `conductor_cover_interval.py` covers, given (42):
  - the brackets for log 2 and log 3;
  - γ_k < 1 and ν_k ≥ 1 for k ≤ 12;
  - Lemma 9.3's inequalities for k = 1..12, at the true values;
  - each J_k validated with the true constants;
  - coverage of [327503, 4050000];
  - the Fourier margin;
  - the K and tower inequalities.

  It does not cover Lemma 9.3 beyond k = 12 (proved by hand in C2, and not needed), and it does not check (42) itself.

- `small_parameter_bridge.py` covers the parameter-independent algebra and logic listed in F6, at small parameters only. It shows nothing about the decay at the stated parameters.
- `premise_probe_small_moduli.py` could only falsify the transcription of (42) at small moduli. It found nothing. At these moduli the bound is trivially true for k ≥ 1.

File `conductor_cover_interval.py`

```python
"""Independent check of the conductor certificate of claim L13549 (Section 9).

Route: rigorous interval arithmetic (mpmath.iv, outward rounding, 256 bits)
for log 2, log 3, the true coefficients A_k, B_k of the imported recursion,
and the true logarithmic factor; endpoints found by integer bisection on the
inequality itself. The author's route uses six-digit rational brackets,
the envelopes of Lemma 9.3, the cap e^(16 2^-k) on the log factor, and
closed-form ceil/floor. Every decision below is a certain interval
comparison or exact integer/Fraction arithmetic.
"""
from fractions import Fraction as Fr

from mpmath import iv

iv.prec = 256

B_PAR, N_BLOCKS, Q_MAX = 327500, 240000, 3570000
L_LABELS = 2 * 3 ** (B_PAR + 1)
A_TOTAL = L_LABELS + 1
D_ODD = 2 * N_BLOCKS
K_TOTAL = N_BLOCKS * A_TOTAL
H_STAR = Q_MAX + D_ODD
# The author's printed intervals J_k (main.py output), checked here, not trusted.
AUTHOR = [(68, 654937), (169, 982328), (164093, 1309637), (398358, 1625058),
          (672331, 1938518), (969869, 2253588), (1282114, 2570114),
          (1604779, 2885830), (1937210, 3196363), (2282784, 3493658),
          (2651003, 3762108), (3062462, 3970484), (3559259, 4055466)]


def ivq(x):
    """Interval enclosing the rational x."""
    x = Fr(x)
    return iv.mpf(x.numerator) / iv.mpf(x.denominator)


def less(x, y):
    """True only when every point of x is below every point of y."""
    return x.b < y.a


def check(condition, label):
    if not condition:
        raise SystemExit(f'FAIL: {label}')
    print(f'ok  {label}')


LN2, LN3 = iv.log(2), iv.log(3)
LN_L = LN2 + (B_PAR + 1) * LN3

# Author's brackets for log 2 and log 3, against independent enclosures.
for name, lo, hi, true in [('log 2', Fr(693147, 10**6), Fr(693148, 10**6), LN2),
                           ('log 3', Fr(1098612, 10**6), Fr(1098613, 10**6), LN3)]:
    check(less(ivq(lo), true) and less(true, ivq(hi)), f'{lo} < {name} < {hi}')

# Exponents of the imported theorem, exactly.
alphas, gammas, nus = [], [], []
alpha, gamma, nu = Fr(1, 2), Fr(0), Fr(1)
for k in range(13):
    alphas.append(alpha); gammas.append(gamma); nus.append(nu)
    gamma, nu = ((1 + gamma + alpha * nu) / (2 * (1 + alpha)),
                 (1 + nu) / 2 + (1 + gamma - nu) * alpha / (2 * (1 + alpha)))
    alpha = Fr(1, 2 ** (k + 3) - 2)
for k in range(13):
    check(alphas[k] == Fr(1, 2 ** (k + 2) - 2) and gammas[k] <= 1 and nus[k] >= 1 and gammas[k] < 1,
          f'k={k}: alpha=1/{1/alphas[k]}, gamma={gammas[k]} < 1, nu={nus[k]} >= 1')


def big_c(t):
    """C(t) = 1/(1 - 3^-t) as an interval, t an interval."""
    return 1 / (1 - iv.exp(-t * LN3))


# True coefficients by the recursion with Q = 3, M = 3, s = 1.
A_co, B_co = [iv.mpf(1)], [iv.mpf(3)]
for k in range(1, 13):
    a = ivq(alphas[k - 1])
    a_sq = 24 * (A_co[-1] + B_co[-1]) * big_c(a) + 6 + 6 * A_co[-1] * big_c(1 + a)
    b_sq = iv.exp((1 + a) * LN2) * B_co[-1] * iv.exp((1 + a) * LN3) * big_c(1 - a)
    A_co.append(iv.sqrt(a_sq)); B_co.append(iv.sqrt(b_sq))
for k in range(1, 13):
    check(less(A_co[k], iv.mpf(2 ** (k + 5))) and less(B_co[k], iv.mpf(16)),
          f'Lemma 9.3 at k={k}: A_k in [{float(A_co[k].a):.4f}, {float(A_co[k].b):.4f}] < {2**(k+5)}, '
          f'B_k <= {float(B_co[k].b):.4f} < 16')

# The decreasing term carries the log factor at the largest printed endpoint,
# so every statement below holds for all h <= H_CAP, which exceeds H_*.
H_CAP = 4055466
LOG_FACTOR_TOP = iv.log(1 + H_CAP * LN3)
CEIL = -19 - LN2  # each term at most e^-19 / 2


def term_up(k, h):
    """log of the increasing term with the true log factor at h."""
    return (iv.log(A_co[k]) + ivq(alphas[k]) * h * LN3 + ivq(gammas[k] - 1) * LN_L
            + ivq(Fr(1, 2 ** k)) * iv.log(1 + h * LN3))


def term_down(k, h):
    """log of the decreasing term with the log factor capped at H_CAP."""
    return (iv.log(B_co[k]) - ivq(alphas[k]) * h * LN3 + ivq(nus[k] - 1) * LN_L
            + ivq(Fr(1, 2 ** k)) * LOG_FACTOR_TOP)


def largest_true(predicate, lo, hi):
    """Largest h in [lo, hi] with predicate(h), predicate(lo) true, predicate(hi + 1) false."""
    if not (predicate(lo) and not predicate(hi + 1)):
        raise SystemExit('FAIL: bisection bracket')
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if predicate(mid):
            lo = mid
        else:
            hi = mid - 1
    return lo


mine = []
for k in range(13):
    hi = largest_true(lambda h: less(term_up(k, h), CEIL), 1, 10 ** 8)
    lo = 1 + largest_true(lambda h: not less(term_down(k, h), CEIL), 0, 10 ** 8)
    check(less(term_down(k, lo), CEIL) and less(term_up(k, hi), CEIL), f'k={k}: own interval [{lo}, {hi}]')
    mine.append((lo, hi))
    a_lo, a_hi = AUTHOR[k]
    check(lo <= a_lo and a_hi <= hi, f'k={k}: author interval [{a_lo}, {a_hi}] inside own [{lo}, {hi}]')
    # Direct validation of the author's interval with the true bound.
    total = iv.exp(term_up(k, a_hi)) + iv.exp(term_down(k, a_lo))
    check(less(total, iv.exp(iv.mpf(-19))),
          f'k={k}: on [{a_lo}, {a_hi}] the factor is below {float(total.b):.3e} < e^-19 = {float(iv.exp(iv.mpf(-19)).a):.3e}')


def covered(intervals, start):
    """Largest c such that [start, c] lies in the union; sweep in order of left end."""
    reach = start - 1
    for lo, hi in sorted(intervals):
        if lo <= reach + 1:
            reach = max(reach, hi)
    return reach


check(covered(AUTHOR, B_PAR + 3) == 4055466, f'author intervals cover [{B_PAR + 3}, 4055466] exactly to that end')
check(covered(AUTHOR, B_PAR + 3) >= H_STAR, f'author intervals cover every conductor {B_PAR + 3}..{H_STAR}')
check(covered(mine, B_PAR + 3) >= H_STAR, f'own intervals cover every conductor {B_PAR + 3}..{H_STAR}')
# The log factor cap the page uses: log(1 + h log 3) < 16 for h <= H_*.
check(less(LOG_FACTOR_TOP, iv.mpf(16)), f'log(1 + {H_CAP} log 3) <= {float(LOG_FACTOR_TOP.b):.4f} < 16')
check(H_CAP >= H_STAR == 4050000, 'H_* = 3570000 + 480000 = 4050000 <= H_CAP')

# Fourier margin: 3^H e^(-19N) < 1/2 at H = H_*, and the atom bound (45).
excess = H_STAR * LN3 - 19 * N_BLOCKS
check(less(excess, -LN2), f'H_* log 3 - 19N <= {float(excess.b):.4f} < -log 2')
check(less(excess, iv.mpf(-1)), 'H_* log 3 - 19N < -1, i.e. 3^H e^(-19N) < e^(-1)')

# K and the comparison K < 3^327513, by exact integers.
check(K_TOTAL == 1440000 * 3 ** 327500 + 240000, 'K = 1440000 3^327500 + 240000')
check(K_TOTAL < 3 ** 327513, 'K < 3^327513 (exact integers)')
check(K_TOTAL > 3 ** 327512, 'K > 3^327512 (the exponent 327513 is the least that works)')
check(3 ** 200 < 2 ** 317, 'log_2 3 < 317/200 (3^200 < 2^317)')
check(Fr(317, 200) * 327513 + 4 < 2 ** 19, '(317/200) 327513 + 4 < 2^19')
check(19 * N_BLOCKS - H_STAR * Fr(1098613, 10**6) == Fr(2212347, 20), 'page margin 19N - H_* u_3 = 2212347/20')
print('ALL OWN CHECKS PASS')
```

Command: `nice -n 19 <checkout>/.venv/bin/python -I conductor_cover_interval.py`

Output relied on:

```
ok  693147/1000000 < log 2 < 173287/250000
ok  274653/250000 < log 3 < 1098613/1000000
ok  k=0: alpha=1/2, gamma=0 < 1, nu=1 >= 1
ok  k=1: alpha=1/6, gamma=1/2 < 1, nu=1 >= 1
ok  k=2: alpha=1/14, gamma=5/7 < 1, nu=29/28 >= 1
ok  k=3: alpha=1/30, gamma=701/840 < 1, nu=437/420 >= 1
ok  k=4: alpha=1/62, gamma=2944/3255 < 1, nu=53801/52080 >= 1
ok  k=5: alpha=1/126, gamma=6203209/6562080 < 1, nu=3357943/3281040 >= 1
ok  k=6: alpha=1/254, gamma=80757115/83338416 < 1, nu=338470217/333353664 >= 1
ok  k=7: alpha=1/510, gamma=167059529713/170010368640 < 1, nu=85816500781/85005184320 >= 1
ok  k=8: alpha=1/1022, gamma=21509660145199/21718824593760 < 1, nu=174745199070013/173750596750080 >= 1
ok  k=9: alpha=1/2046, gamma=353610836424798797/355493720950663680 < 1, nu=178341140901398399/177746860475331840 >= 1
ok  k=10: alpha=1/4094, gamma=72559230333599951237/72769564678600855296 < 1, nu=291635339982381252829/291078258714403421184 >= 1
ok  k=11: alpha=1/8190, gamma=2380195982459782789037237/2383930938870964019496960 < 1, nu=1193250933251699831028269/1191965469435482009748480 >= 1
ok  k=12: alpha=1/16382, gamma=2438786624222832485097320623/2440847290036508285462449920 < 1, nu=39076992733876240262751179777/39053556640584132567399198720 >= 1
ok  Lemma 9.3 at k=1: A_k in [15.5103, 15.5103] < 64, B_k <= 10.2137 < 16
ok  Lemma 9.3 at k=2: A_k in [61.8440, 61.8440] < 128, B_k <= 11.7368 < 16
ok  Lemma 9.3 at k=3: A_k in [154.7283, 154.7283] < 256, B_k <= 11.1876 < 16
ok  Lemma 9.3 at k=4: A_k in [334.8340, 334.8340] < 512, B_k <= 10.4363 < 16
ok  Lemma 9.3 at k=5: A_k in [689.0539, 689.0539] < 1024, B_k <= 9.8769 < 16
ok  Lemma 9.3 at k=6: A_k in [1392.2756, 1392.2756] < 2048, B_k <= 9.5164 < 16
ok  Lemma 9.3 at k=7: A_k in [2794.2140, 2794.2140] < 4096, B_k <= 9.2974 < 16
ok  Lemma 9.3 at k=8: A_k in [5594.0702, 5594.0702] < 8192, B_k <= 9.1685 < 16
ok  Lemma 9.3 at k=9: A_k in [11190.0595, 11190.0595] < 16384, B_k <= 9.0943 < 16
ok  Lemma 9.3 at k=10: A_k in [22378.4898, 22378.4898] < 32768, B_k <= 9.0522 < 16
ok  Lemma 9.3 at k=11: A_k in [44751.9013, 44751.9013] < 65536, B_k <= 9.0286 < 16
ok  Lemma 9.3 at k=12: A_k in [89495.3311, 89495.3311] < 131072, B_k <= 9.0156 < 16
ok  k=0: own interval [66, 654942]
ok  k=0: author interval [68, 654937] inside own [66, 654942]
ok  k=0: on [68, 654937] the factor is below 9.136e-10 < e^-19 = 5.603e-09
ok  k=1: own interval [163, 982344]
ok  k=1: author interval [169, 982328] inside own [163, 982344]
ok  k=1: on [169, 982328] the factor is below 9.229e-10 < e^-19 = 5.603e-09
ok  k=2: own interval [164082, 1309657]
ok  k=2: author interval [164093, 1309637] inside own [164082, 1309657]
ok  k=2: on [164093, 1309637] the factor is below 1.721e-09 < e^-19 = 5.603e-09
ok  k=3: own interval [398337, 1625087]
ok  k=3: author interval [398358, 1625058] inside own [398337, 1625087]
ok  k=3: on [398358, 1625058] the factor is below 2.241e-09 < e^-19 = 5.603e-09
ok  k=4: own interval [672287, 1938566]
ok  k=4: author interval [672331, 1938518] inside own [672287, 1938566]
ok  k=4: on [672331, 1938518] the factor is below 2.454e-09 < e^-19 = 5.603e-09
ok  k=5: own interval [969775, 2253675]
ok  k=5: author interval [969869, 2253588] inside own [969775, 2253675]
ok  k=5: on [969869, 2253588] the factor is below 2.539e-09 < e^-19 = 5.603e-09
ok  k=6: own interval [1281920, 2570281]
ok  k=6: author interval [1282114, 2570114] inside own [1281920, 2570281]
ok  k=6: on [1282114, 2570114] the factor is below 2.563e-09 < e^-19 = 5.603e-09
ok  k=7: own interval [1604381, 2886156]
ok  k=7: author interval [1604779, 2885830] inside own [1604381, 2886156]
ok  k=7: on [1604779, 2885830] the factor is below 2.572e-09 < e^-19 = 5.603e-09
ok  k=8: own interval [1936402, 3197010]
ok  k=8: author interval [1937210, 3196363] inside own [1936402, 3197010]
ok  k=8: on [1937210, 3196363] the factor is below 2.571e-09 < e^-19 = 5.603e-09
ok  k=9: own interval [2281156, 3494946]
ok  k=9: author interval [2282784, 3493658] inside own [2281156, 3494946]
ok  k=9: on [2282784, 3493658] the factor is below 2.571e-09 < e^-19 = 5.603e-09
ok  k=10: own interval [2647732, 3764679]
ok  k=10: author interval [2651003, 3762108] inside own [2647732, 3764679]
ok  k=10: on [2651003, 3762108] the factor is below 2.569e-09 < e^-19 = 5.603e-09
ok  k=11: own interval [3055904, 3975622]
ok  k=11: author interval [3062462, 3970484] inside own [3055904, 3975622]
ok  k=11: on [3062462, 3970484] the factor is below 2.568e-09 < e^-19 = 5.603e-09
ok  k=12: own interval [3546124, 4065738]
ok  k=12: author interval [3559259, 4055466] inside own [3546124, 4065738]
ok  k=12: on [3559259, 4055466] the factor is below 2.568e-09 < e^-19 = 5.603e-09
ok  author intervals cover [327503, 4055466] exactly to that end
ok  author intervals cover every conductor 327503..4050000
ok  own intervals cover every conductor 327503..4050000
ok  log(1 + 4055466 log 3) <= 15.3096 < 16
ok  H_* = 3570000 + 480000 = 4050000 <= H_CAP
ok  H_* log 3 - 19N <= -110620.2309 < -log 2
ok  H_* log 3 - 19N < -1, i.e. 3^H e^(-19N) < e^(-1)
ok  K = 1440000 3^327500 + 240000
ok  K < 3^327513 (exact integers)
ok  K > 3^327512 (the exponent 327513 is the least that works)
ok  log_2 3 < 317/200 (3^200 < 2^317)
ok  (317/200) 327513 + 4 < 2^19
ok  page margin 19N - H_* u_3 = 2212347/20
ALL OWN CHECKS PASS
```

File `small_parameter_bridge.py`

```python
"""End-to-end check of the construction of claim L13549 at small (b, N, q).

The stated parameters are replaced by small ones: L = 2*3^(b+1), A = L + 1,
d = 2N, K = N*A, H = q + d. Two routes are compared.

Route A (forward, modular): every word (a_1..a_N) is pushed through
F_(a_N) o ... o F_(a_1) modulo 3^H from a unit lift of y.
Route B (inverse, integer): from the integer x, inverse steps I_e are applied
one at a time in exact integer arithmetic, keeping only integral values.
The routes share no arithmetic beyond the definitions of the claim.

Exact integer arithmetic throughout, except two floating-point checks that
compare complex sums to 1e-9: the factor values of part 3, whose exact
counterpart is the uniformity count beside them, and the factorization of
part 4.
"""
import cmath
import random
from fractions import Fraction as Fr

random.seed(13549)


def check(condition, label):
    if not condition:
        raise SystemExit(f'FAIL: {label}')


def unit_list(h):
    return [r for r in range(3 ** h) if r % 3]


def inverse_step(x, e):
    """I_e(x) = (2^e x - 1)/3 if it is an integer, else None."""
    numerator = (x << e) - 1
    return numerator // 3 if numerator % 3 == 0 else None


def v2(n):
    return (n & -n).bit_length() - 1


def conductor(u, big_h):
    """Conductor of the character r -> e(u r / 3^H), 0 for u = 0."""
    u %= 3 ** big_h
    if u == 0:
        return 0
    s = 0
    while u % 3 == 0:
        u //= 3
        s += 1
    return big_h - s


# 1. 2 generates the units modulo 3^h, with order 2*3^(h-1).
for h in range(1, 13):
    m, order = 3 ** h, 2 * 3 ** (h - 1)
    check(pow(2, order, m) == 1 and pow(2, order // 2, m) != 1 and (h == 1 or pow(2, order // 3, m) != 1),
          f'order of 2 mod 3^{h}')
print('ok  ord(2 mod 3^h) = 2*3^(h-1) for h = 1..12')

# 2. Block algebra over the rationals, labels in [1, L], small L.
for b in range(0, 3):
    L = 2 * 3 ** (b + 1)
    A = L + 1
    for a in range(1, L + 1):
        for _ in range(3):
            x = Fr(random.randint(-10 ** 6, 10 ** 6), random.choice([1, 3, 7, 2 ** 5]))
            first = (2 ** (A - a) * x - 1) / 3
            second = (2 ** a * first - 1) / 3
            check(second == (2 ** A * x - 2 ** a - 3) / 9, 'block formula')
            check((9 * second + 2 ** a + 3) / 2 ** A == x, 'F_a inverts the block')
        check(1 <= A - a <= L, 'both valuations in [1, L]')
print('ok  I_a(I_(A-a)(x)) = (2^A x - 2^a - 3)/9 and F_a inverts it, b = 0..2')

# 3. Factor values: the labels' powers of 2 are uniform on units mod 3^h exactly for 2 <= h <= b+2.
for b in range(0, 4):
    L = 2 * 3 ** (b + 1)
    for h in range(1, b + 5):
        m = 3 ** h
        counts = {}
        for a in range(1, L + 1):
            counts[pow(2, a, m)] = counts.get(pow(2, a, m), 0) + 1
        uniform = set(counts) == set(unit_list(h)) and len(set(counts.values())) == 1
        if h == 1:
            check(counts == {1: L // 2, 2: L // 2}, 'phi_1 = -1/2')
        else:
            check(uniform == (h <= b + 2), f'uniformity at b={b}, h={h}')
        # The factor including the added 3, numerically, at the first 60 units u.
        if h <= b + 2:
            worst = max(abs(sum(cmath.exp(2j * cmath.pi * u * (pow(2, a, m) + 3) / m) for a in range(1, L + 1)) / L
                            - (-0.5 if h == 1 else 0.0)) for u in unit_list(h)[:60])
            check(worst < 1e-9, f'factor value at b={b}, h={h}')
print('ok  phi_1(u) = -1/2 and phi_h(u) = 0 for 2 <= h <= b+2, not uniform at h = b+3; b = 0..3')


def forward_table(b, n_blocks, big_h, start):
    """Route A: map residue mod 3^H -> list of words (a_1..a_N) with F_w(start) = residue."""
    L = 2 * 3 ** (b + 1)
    A = L + 1
    m = 3 ** big_h
    inv = pow(2 ** A, -1, m)
    layer = {(): start % m}
    for _ in range(n_blocks):
        layer = {w + (a,): inv * (9 * z + pow(2, a, m) + 3) % m for w, z in layer.items() for a in range(1, L + 1)}
    table = {}
    for w, z in layer.items():
        table.setdefault(z, []).append(w)
    return table


def inverse_words(b, n_blocks, x):
    """Route B: all words legal from x, as (a_1..a_N) -> list of states x_0..x_d."""
    L = 2 * 3 ** (b + 1)
    A = L + 1
    found = {}

    def walk(state_path, labels):
        if len(labels) == n_blocks:
            found[tuple(reversed(labels))] = state_path
            return
        here = state_path[-1]
        for a in range(1, L + 1):
            middle = inverse_step(here, A - a)
            if middle is None:
                continue
            after = inverse_step(middle, a)
            if after is None:
                continue
            walk(state_path + [middle, after], labels + [a])

    walk([x], [])
    return found


def collatz(n):
    return n // 2 if n % 2 == 0 else 3 * n + 1


def syracuse(n):
    n = 3 * n + 1
    return n >> v2(n)


def audit_word(b, n_blocks, q, x, y, word, states):
    """Check every assertion of clause (b) on one word and its states."""
    L = 2 * 3 ** (b + 1)
    A = L + 1
    d, K = 2 * n_blocks, n_blocks * A
    valuations = []
    for a in reversed(word):
        valuations += [A - a, a]
    check(len(valuations) == d and sum(valuations) == K and all(1 <= e <= L for e in valuations), 'valuations')
    check(states[0] == x and len(states) == d + 1, 'path length')
    for i in range(1, d + 1):
        check(3 * states[i] + 1 == (states[i - 1] << valuations[i - 1]), 'x_i = I_(e_i)(x_(i-1))')
        check(states[i] > 0 and states[i] % 2 == 1 and states[i] % 3 != 0, 'positive odd unit')
    check(states[d] % 3 ** q == y, 'x_d = y mod 3^q')
    n, first = states[d], None
    for t in range(1, K + d + 1):
        n = collatz(n)
        if n == x and first is None:
            first = t
    check(n == x, 'C^(K+d)(x_d) = x')
    s, total = states[d], 0
    for _ in range(d):
        t3 = 3 * s + 1
        total += v2(t3)
        s = syracuse(s)
    check(s == x >> v2(x) and total == K + v2(x), 'S^d(x_d) = odd part of x, total valuation K + v_2(x)')
    return first


CASES = [(0, 1, 1), (0, 2, 1), (1, 1, 1), (1, 2, 1), (1, 2, 2), (1, 3, 1), (1, 3, 2), (2, 2, 1), (2, 2, 2), (2, 3, 1)]
ROOTS = [1, 2, 4, 5, 7, 8, 10, 11, 13, 16, 20, 25, 32, 64, 97, 128, 1000, 27 * 37 + 1, 2 ** 20 + 1, 3 ** 15 + 1]
ROOTS = [x for x in ROOTS if x % 3]

print(f'{"b":>2} {"N":>2} {"q":>2} {"H":>2} {"2N+b":>4} {"words":>7} {"min count":>9} {"L^N/3^H":>9} '
      f'{"(a) holds":>9} {"unif. to":>8} {"pairs":>6} {"pairs w/o word":>14} {"early hits":>10}')
for b, n_blocks, q in CASES:
    L = 2 * 3 ** (b + 1)
    A = L + 1
    d, big_h = 2 * n_blocks, q + 2 * n_blocks
    m = 3 ** big_h
    # Route A from several unit starts z, including lifts of every unit y mod 3^q.
    starts = unit_list(big_h) if big_h <= 4 else sorted(set([1, m - 1] + random.sample(unit_list(big_h), 6)))
    least = None
    uniform_to = None
    for z in starts:
        table = forward_table(b, n_blocks, big_h, z)
        least_here = min(len(table.get(r, [])) for r in unit_list(big_h))
        least = least_here if least is None else min(least, least_here)
        # Largest c such that the law projected mod 3^c is uniform on units.
        reach = 0
        for c in range(1, big_h + 1):
            projected = {}
            for r, words in table.items():
                projected[r % 3 ** c] = projected.get(r % 3 ** c, 0) + len(words)
            if set(projected) == set(unit_list(c)) and len(set(projected.values())) == 1:
                reach = c
            else:
                break
        uniform_to = reach if uniform_to is None else min(uniform_to, reach)
    if b >= 1:
        check(uniform_to >= min(big_h, 2 * n_blocks + b), f'Fourier equality through conductor 2N+b at {(b, n_blocks, q)}')
    else:
        # b = 0: odd conductors meet no factor in [2, b+2] = {2}, so equality must stop below 3.
        check(uniform_to < 3 or min(big_h, 2 * n_blocks + b) < 3, f'b = 0 control at {(b, n_blocks, q)}')
    holds = least * 3 ** big_h > L ** n_blocks
    if q <= b:
        check(holds, f'(a) must hold when H <= 2N + b, case {(b, n_blocks, q)}')
    # Route B against Route A, word sets, for every root and every unit y mod 3^q, two lifts each.
    pairs = missing = early = order_sensitive = 0
    lifts = {y: [y, y + 3 ** q * random.randrange(3 ** (big_h - q))] for y in unit_list(q)}
    tables = {z: forward_table(b, n_blocks, big_h, z) for zs in lifts.values() for z in zs}
    for x in ROOTS:
        legal = inverse_words(b, n_blocks, x)
        for y in unit_list(q):
            by_b = {w for w, states in legal.items() if states[-1] % 3 ** q == y}
            for z in lifts[y]:
                by_a = set(tables[z].get(x % m, []))
                check(by_a == by_b, f'route A = route B at {(b, n_blocks, q)}, x={x}, y={y}, z={z}')
                # Negative control: the opposite composition order gives another word set.
                order_sensitive += {tuple(reversed(w)) for w in by_a} != by_b
            pairs += 1
            if not by_b:
                missing += 1
                continue
            for w in sorted(by_b)[:3]:
                first = audit_word(b, n_blocks, q, x, y, w, legal[w])
                if first != n_blocks * A + d:
                    early += 1
    print(f'{b:>2} {n_blocks:>2} {q:>2} {big_h:>2} {2 * n_blocks + b:>4} {L ** n_blocks:>7} {least:>9} '
          f'{L ** n_blocks / 3 ** big_h:>9.3f} {str(holds):>9} {uniform_to:>8} {pairs:>6} {missing:>14} {early:>10}')
    if q <= b:
        check(missing == 0, 'every (x, y) has a word when H <= 2N + b')
    if n_blocks >= 2:
        check(order_sensitive > 0, 'the route comparison detects a reversed composition order')

# 4. The Fourier transform of the N-block law is a phase times N factors with conductors h, h-2, ...
for b, n_blocks, q in [(0, 2, 2), (1, 2, 2), (1, 3, 1)]:
    L = 2 * 3 ** (b + 1)
    A = L + 1
    big_h = q + 2 * n_blocks
    m = 3 ** big_h
    z = 1 + 3 * random.randrange(3 ** (big_h - 1))
    table = forward_table(b, n_blocks, big_h, z)
    inv = pow(2 ** A, -1, m)
    lam = 9 * inv % m

    def factor(v):
        return sum(cmath.exp(2j * cmath.pi * v * (pow(2, a, m) + 3) / m) for a in range(1, L + 1)) / L

    unprotected = 0
    for u in range(m):
        direct = sum(len(ws) * cmath.exp(2j * cmath.pi * u * r / m) for r, ws in table.items()) / L ** n_blocks
        phase = cmath.exp(2j * cmath.pi * u * pow(lam, n_blocks, m) * z / m)
        product = phase
        h = conductor(u, big_h)
        zero_factor = False
        for j in range(1, n_blocks + 1):
            v = u * pow(lam, n_blocks - j, m) * inv % m
            hj = conductor(v, big_h)
            check(hj == max(h - 2 * (n_blocks - j), 0), 'conductor list')
            f = factor(v)
            if hj <= 0:
                check(abs(f - 1) < 1e-9, 'factor 1 at conductor <= 0')
            elif hj == 1:
                check(abs(f + 0.5) < 1e-9, 'factor -1/2 at conductor 1')
            elif hj <= b + 2:
                check(abs(f) < 1e-9, 'factor 0 at conductors 2..b+2')
                zero_factor = True
            product *= f
        check(abs(direct - product) < 1e-9, f'factorization at u={u}')
        if 2 <= h <= 2 * n_blocks + b:
            if b >= 1:
                check(zero_factor and abs(direct) < 1e-9, 'every conductor 2..2N+b meets a zero factor')
            elif not zero_factor and abs(direct) > 1e-9:
                unprotected += 1
        if h == 1:
            check(abs(direct + 0.5) < 1e-9, 'transform -1/2 at conductor 1')
    print(f'ok  (b, N, q) = {(b, n_blocks, q)}: transform = phase x N factors; '
          f'characters of conductor 2..2N+b with no zero factor and nonzero transform: {unprotected}')
print('ok  conductors h, h-2, ...; zero on 2..2N+b when b >= 1; -1/2 at conductor 1')
print('ALL OWN CHECKS PASS')
```

Command: `nice -n 19 <checkout>/.venv/bin/python -I small_parameter_bridge.py`

Output relied on:

```
ok  ord(2 mod 3^h) = 2*3^(h-1) for h = 1..12
ok  I_a(I_(A-a)(x)) = (2^A x - 2^a - 3)/9 and F_a inverts it, b = 0..2
ok  phi_1(u) = -1/2 and phi_h(u) = 0 for 2 <= h <= b+2, not uniform at h = b+3; b = 0..3
 b  N  q  H 2N+b   words min count   L^N/3^H (a) holds unif. to  pairs pairs w/o word early hits
 0  1  1  3    2       6         0     0.222     False        2     40             27          0
 0  2  1  5    4      36         0     0.148     False        2     40             31          0
 1  1  1  3    3      18         1     0.667      True        3     40              0          0
 1  2  1  5    5     324         2     1.333      True        5     40              0          0
 1  2  2  6    5     324         0     0.444     False        5    120             50          0
 1  3  1  7    7    5832         4     2.667      True        7     40              0          0
 1  3  2  8    7    5832         0     0.889     False        7    120             19          0
 2  2  1  5    6    2916        18    12.000      True        5     40              0          0
 2  2  2  6    6    2916         6     4.000      True        6    120              0          0
 2  3  1  7    8  157464       108    72.000      True        7     40              0          0
ok  (b, N, q) = (0, 2, 2): transform = phase x N factors; characters of conductor 2..2N+b with no zero factor and nonzero transform: 18
ok  (b, N, q) = (1, 2, 2): transform = phase x N factors; characters of conductor 2..2N+b with no zero factor and nonzero transform: 0
ok  (b, N, q) = (1, 3, 1): transform = phase x N factors; characters of conductor 2..2N+b with no zero factor and nonzero transform: 0
ok  conductors h, h-2, ...; zero on 2..2N+b when b >= 1; -1/2 at conductor 1
ALL OWN CHECKS PASS
```

File `premise_probe_small_moduli.py`

```python
"""Falsification probe of the imported bound (42), as the premise page states it, at small moduli.

For m = 3^h, every unit a is 2^j mod m, so every sum of e(a 2^n / m) over
1 <= n <= T is a window of length T of the periodic sequence e(2^n / m).
A full period sums to zero (h >= 2), so T <= period covers every T. The
probe computes the largest window sum for each T in floating point and
compares it with the right side of (42) for k = 0, 1, 2 with the true
coefficients of the recursion. It cannot certify the bound; a violation
would show the transcription false.
"""
import math

import numpy as np


def coefficients(kmax):
    c = lambda t: 1 / (1 - 3 ** (-t))
    alpha, gamma, nu, a_co, b_co = 0.5, 0.0, 1.0, 1.0, 3.0
    rows = []
    for k in range(kmax + 1):
        rows.append((alpha, gamma, nu, a_co, b_co))
        a_co, b_co = (math.sqrt(24 * (a_co + b_co) * c(alpha) + 6 + 6 * a_co * c(1 + alpha)),
                      math.sqrt(2 ** (1 + alpha) * b_co * 3 ** (1 + alpha) * c(1 - alpha)))
        gamma, nu = ((1 + gamma + alpha * nu) / (2 * (1 + alpha)),
                     (1 + nu) / 2 + (1 + gamma - nu) * alpha / (2 * (1 + alpha)))
        alpha = 1 / (2 ** (k + 3) - 2)
    return rows


ROWS = coefficients(2)
print(f'{"h":>3} {"period":>7} {"max window":>11} {"at T":>7} ' + ' '.join(f'{"min bound/max, k=" + str(k):>22}' for k in range(3)))
for h in range(2, 11):
    m = 3 ** h
    period = 2 * 3 ** (h - 1)
    powers = np.array([pow(2, n, m) for n in range(1, 2 * period + 1)], dtype=np.float64)
    terms = np.exp(2j * np.pi * powers / m)
    prefix = np.concatenate([[0], np.cumsum(terms)])
    best_ratio = [math.inf] * 3
    top, top_t = 0.0, 0
    for t in range(1, period + 1):
        window = np.abs(prefix[t:t + period] - prefix[:period]).max()
        if window > top:
            top, top_t = window, t
        for k, (alpha, gamma, nu, a_co, b_co) in enumerate(ROWS):
            bound = (a_co * m ** alpha * t ** gamma + b_co * m ** (-alpha) * t ** nu) * (1 + math.log(m)) ** (2 ** -k)
            best_ratio[k] = min(best_ratio[k], bound / max(window, 1e-12))
    print(f'{h:>3} {period:>7} {top:>11.3f} {top_t:>7} ' + ' '.join(f'{r:>22.3f}' for r in best_ratio))
    if min(best_ratio) <= 1:
        raise SystemExit(f'violation at h = {h}')
print('no violation found')
```

Command: `nice -n 19 <checkout>/.venv/bin/python -I premise_probe_small_moduli.py`

Output:

```
  h  period  max window    at T     min bound/max, k=0     min bound/max, k=1     min bound/max, k=2
  2       6       1.970       3                  8.506                 43.574                 99.095
  3      18       4.418       9                  9.861                 46.299                100.386
  4      54       7.217      24                 12.540                 49.164                102.752
  5     162      14.069      81                 13.075                 52.755                105.132
  6     486      24.395     182                 14.220                 58.270                109.130
  7    1458      40.812     729                 17.684                 64.973                113.739
  8    4374      74.708    1962                 18.487                 73.698                119.508
  9   13122     139.680    4381                 18.238                 84.735                125.616
 10   39366     234.872   15607                 21.069                 97.913                133.108
no violation found
```
