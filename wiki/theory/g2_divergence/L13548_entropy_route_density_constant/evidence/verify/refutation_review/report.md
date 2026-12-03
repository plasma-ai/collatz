---
name: theory/g2_divergence/L13548_entropy_route_density_constant/evidence/verify/refutation_review/report
title: "Refutation review of claim L13548: an explicit lower density for the Collatz basin of 1 (entropy route)"
desc: |
  Refutation-charge whole-claim review of L13548 (the explicit lower
  density of the entropy route), examined 2026-12-03 by a fresh-context
  reviewer (Claude Opus 5.5), not the author. Attacks: the floor 1/30 on
  every lift of one cylinder, by analysis and by computation; the joint
  mixing and the telescoping floor of Section 14; the routing count, the
  first hit, the local limit and the order of limits; the use of L13549;
  and every constant of the statement in exact arithmetic. The kernels,
  the profile and the start-up sum are recomputed by routes of the
  reviewer's own. Findings: nine, none a defect of the proof; among them
  thin margins of the finite inputs, two appeals to a section outside the
  subject that are not needed, and an overstated check label. Verdict:
  refutation-failed, on the reading that L13549 holds as stated.
tags: []
sources: []
created: 2026-12-03T04:20:49Z
updated: 2026-12-03T04:20:49Z
---

# Refutation review of claim L13548: an explicit lower density for the Collatz basin of 1 (entropy route)

***

## Subject

**Reviewer.** A fresh-context reviewer, not the author, given only this assignment; model Claude Opus 5.5. I had no part in building the claim, its proof or its evidence.

**Frozen subject.** Frozen on 2026-12-03 at 02:44:42Z. A subject is named by its repository-relative paths, with `R` = `wiki/research/g2_divergence/positive_density_constant/entropy_route`:

- `wiki/theory/g2_divergence/L13548_entropy_route_density_constant/_index.md`: the `statement:` field and the Statement section;
- `R/s02_offset_law_information.md`, `R/s03_real_distribution_bound.md`, `R/s04_adaptive_entropy_tail.md`, `R/s05_harmonic_recurrence.md`, `R/s06_continuous_reference.md`, `R/s07_inverse_words_transport.md`, `R/s08_fixed_length_prefixes.md`, `R/s14_joint_information_density.md`;
- `R/_index.md`: Section 1 up to the comparison with other constants, "How the argument runs", and the list of where each numbered item lives;
- `R/evidence/`, whole;
- `wiki/theory/g2_divergence/L13549_common_total_modular_bridge/_index.md`: the `statement:` field and the Statement section, which is the one consumed ledger row.

I read these through the extraction in the assignment's `subject/` folder.

**Claim scope and convention.**

- The claim is the `statement:` field, which is the same as Theorem 1.2 of the index. The pages prove it as Theorem 14.1 and Corollary 14.2.
- Corollary 14.3 and Section 14.8 are not part of the claim.
- Convention `[map: C and Syracuse S]`. Logarithms are natural. The lower density of a set A is liminf over X → ∞ of #{n < X : n ∈ A}/X.
- The claim is conditional on Theorem 5.1 of Vandehey (arXiv:1606.07911v1). That theorem enters only through L13549.

**Independent reasoning.**

- I re-derived every step on which the constant and the limit rest:
  - the information rules;
  - the entropy budget and the harmonic recurrence;
  - the transport, packing and cylinder floor;
  - the joint mixing, the telescoping, the routing count, the first-hit count, the local-limit count and all limit orders;
  - the dyadic step and the deadlines.
- I tested the identities in exact small models.
- I recomputed every load-bearing finite input by a route that differs from the author's.

**Code and rerun.**

- Six programs of my own are given below, each under its file name. They are filed unchanged beside this report.
- Each takes at most about 1.5 minutes.
- I ran each as `nice -n 19 <checkout>/.venv/bin/python -I <file> [argument]`. Here `<checkout>` is the frozen checkout named in the hand-off message. Its environment is Python 3.14.6, numpy 2.5.3, sympy 1.14.0 and gmpy2 2.3.1.
- From the repository root, the same environment should run them as `nice -n 19 uv run --no-sync python -I wiki/theory/g2_divergence/L13548_entropy_route_density_constant/evidence/verify/refutation_review/<file> [argument]`. I could not write there, so I did not run this form.

## Independence

- **Separation from authorship.** My context began with the hand-off message and this assignment. I did not author or watch the authoring of the claim. I had no contact with its author and started no other agent.
- **Material allowed and read.** I read all of `assignment.md`, `contract.md` and `subject/`:
  - `statement.md` and `route_index_extract.md`;
  - the eight section pages;
  - `premises/L13549_statement.md`;
  - `evidence/_index.md` and `evidence/main.py`;
  - all twelve files in `evidence/util/`;
  - both records in `evidence/assets/`.

  I did not open `handoff_reviewer.md.txt`; its content reached me as the hand-off message.

- **What I ran.**
  - I ran the frozen entry point in the named checkout, with and without `--quick`, without opening the checkout's files.
  - I ran my own programs from a private scratch folder with the checkout's interpreter.
  - My programs read no files. Where they need the kernel's printed bounds, the fractions are copied into the code from `subject/evidence/assets/`.
- **The frozen subject stayed unchanged.**
  - I changed nothing outside my scratch folder.
  - What I read is the extraction.
  - The checkout's default run reproduced both kernel records in `subject/evidence/assets/` line for line. The depth-22 kernel also asserts the hard-coded total that appears in the extracted code.
  - Every figure printed by the run equals the figure quoted in the extracted pages.
  - I made no other byte comparison.
- **Exposure.**
  - No web search. No other file on the machine was opened. No other claim, review or ledger row reached me.
  - The harness supplied generic org-wide coding instructions, with no content about this claim.
  - One piece of code I did not read was executed: `main.py` imports a `tools` package from outside the supplied evidence folder (F3).

## (a) Restatement

**Conventions.**

- C(n) = n/2 for even n, and C(n) = 3n+1 for odd n.
- For odd n, S(n) = (3n+1)/2^{v₂(3n+1)}.
- log is the natural logarithm.
- For A ⊆ ℕ_{>0}, d̲(A) = liminf_{X→∞} X⁻¹ #{n ∈ A : n < X}.

**Constants.** q = 3561250, N = 240000, Λ = 2·3^327501, K = N(Λ+1), L = log(4/3), and

  Δ = Λ^N · 3^{−q} · 2^{−K} / (450 L).

**Hypothesis.** Theorem 5.1 of Vandehey (arXiv:1606.07911v1), for base 2 and moduli 3^h, which enters only through L13549.

**Conclusions.**

1. Δ > 2^{−3^327513} > 2^{−2^{2^19}}.
2. Let 𝓑 be the set of positive integers n with C^j(n) = 1 for some j ≥ 0. Then d̲(𝓑) ≥ Δ.
3. For every fixed real c > 3/L: d̲{n ≥ 1 : C^j(n) = 1 for some j ≤ c log n} ≥ Δ. For c = 3/L the bound is Δ/2.
4. For every fixed c_S > 1/L: the set of odd n with S^k(n) = 1 for some 0 ≤ k ≤ c_S log n has lower density, counted among all positive integers, at least Δ/2. For c_S = 1/L the bound is Δ/4.

No X from which any bound holds is asserted; only liminf statements are made. Simultaneity of the two deadlines is proved on the pages but is not part of the claim.

**Statement equivalence.** I compared the four texts:

- the `statement:` field;
- the Statement section;
- Theorem 1.2 of the index;
- Theorem 14.1 with Corollary 14.2, using the constants of (70).

They agree:

- **Constants.** q, N (written N_* in Section 14), Λ, K, L and Δ are identical.
- **The factor 450.** It equals 900/2, where 1/900 = (1/30)² is the cylinder floor and the 2 comes from the dyadic dilations.
- **Deadlines and factors.**
  - c > 3/L gives Δ; c = 3/L gives Δ/2.
  - c_S > 1/L gives Δ/2; c_S = 1/L gives Δ/4.
  - Theorem 14.1's deadlines 10.46 log n and 3.4881 log n are instances of Corollary 14.2, since 3/L < 10.46 and 1/L < 3.4881 (checked exactly).
- **Lower density.** The notion (liminf, strict n < X, all positive integers as denominator) is the same throughout. Section 14 counts "distinct odd sources below X", with every counted source strictly below X.

The constants of L13549 agree with these exactly (checked with big integers):

- L13549's L is 2·3^{b+1} = Λ;
- its A is Λ + 1;
- its d is 2N = 480000 = d_*;
- its K is ours;
- q ≤ 3570000.

## (b) Checklist verdicts

| Item | Verdict and basis |
|---|---|
| "almost all" quietly upgraded to "all" | **Not found.** (35) bounds the root increment at every root t, so (41) holds on every lift for every generation. (39) selects one residue from a mean, but Z₀ lives on G_q, so its value is the same on all lifts. (81)–(83) are sup-norm bounds. |
| Induction that presupposes termination | **Not found.** Every counted integer is built backwards from 1 by a legal inverse word, so it reaches 1 by construction. The inductions in the proof are over indices (h, j, m), not over orbits. |
| Probabilistic or averaging heuristics presented as proofs | **Not found.** The fair-word measure is a weighted count. (85) and (87) turn the densities into exact integer counts, and I tested this at small scale. The local limit and equidistribution steps are proved theorems. |
| Circular use of a statement equivalent to the claim | **Not found.** No statement about the density or the clocks of 𝓑 is used. The external input is the exponential-sum count of L13549(a). |
| Exceptional sets dropped from density arguments | **Not found.** Rejected words carry explicit ε terms. Discarded small sources are o(X) and are subtracted. Window truncations only lower a lower bound. |
| Finite verification cited as more than base-case coverage | **Not found.** Each finite range is a base case with a proved continuation: the profile below 2^30 continues by induction; j < 320 continues by the late envelope (36); the kernel levels h ≤ 17 are inputs to an inequality valid for all h. The verified range of starts (~2^71) is not used. |
| Convergence of a relaxed or averaged system standing in for the actual objects | **Not found.** ρ, R and Q are tied to integer sources by the exact identity (87). |
| 2-adic conjugacy misuse (repository addition) | **Not found.** 3-adic statements become integer statements only through Section 7's criterion: a word is legal at t exactly when t ≡ off(w) (mod 3^d). This is proved, and I tested it on 400 words × 1500 odd targets. |
| Model-class transport instead of entailment | **Inapplicable.** No axiom system or certificate class is involved. |
| Uniformity over an infinite family from finitely many instances | **Checked; not found.** (33) and (41) hold for all j by finite checks plus the proved envelope (36), which I re-derived. (21) holds for all h by the finite profile plus an induction that does not depend on the coefficient. (83) and (86) are uniform in the residue and the central total; their onsets depend only on κ, κ' and the window width, as stated. |
| Extremal claims audited in the claim's own units | **Applicable; passes.** The supremum over κ < 1/900 of 2α(κ)/L equals Δ exactly in the claim's coefficients (2/900 = 1/450), and similarly for Δ/2 and Δ/4. The supremum is not attained, and the claim uses only "≥ sup", which is valid. |
| Consequence sentences are claim surfaces | **Audited separately.** Two imprecise sentences (F6, F7) and one out-of-scope sentence (F8). None is false in a way the claim needs. |
| Carry hypotheses actually used | **Passes.** Vandehey's theorem is carried in the statement. The Statement section names L13549's clause (a). The hypothesis q ≤ 3570000 of clause (a) is checked. |
| A composition inherits its unproved premises | **Applicable.** The proof inherits L13549(a), which stands at tier 0; reported under (e). No other consumed clause is owed. The appeals to Section 9's "legality argument" are redundant (F1). |
| Reproducibility notes are claims | **Rerun verbatim.** The default run passes 15 of 15 checks; the `--quick` run passes 14 of 14. Every quoted figure matches the output. Subject-boundary and wording notes are F3 and F4. |
| Verifier quotations are claims | **Inapplicable** to this reviewer; the card's standing text is outside the subject. |
| Verdict words spelled in full | **Complied.** |
| Certified-bracket functions fail loudly | **Passes.** No routine returns a cap artifact. `exp_negative_upper` returns 2^−64 for x ≥ 64·(upper bound of log 2), which is a valid bound. The log bounds carry explicit remainders. The kernels assert against overflow and refuse to compile with `NDEBUG`. |
| A harness leg with no failing input is decoration | **Passes for every load-bearing leg.** Failing inputs: (a) any change in either kernel's output (hard-coded totals are asserted); the bootstrap check with p₁₇ = 101; (d) with coefficient 6·2^95 (largest ratio 0.676 becomes 1.35); (e) with 13/10 replaced by 1.299 (the sum is 1.29928), or with the h = 17 kernel value removed (the sum is 1.3648, my run); the seed check with 89/50 replaced by 1.7902. A few (g) lines restate arithmetic, such as 4/3 − 13/10 = 1/30. They are records, not tests, and none is load-bearing beyond arithmetic. |
| A gate that reads caches instead of re-running | **Passes.** `--quick` reads the retained level-17 record, as disclosed. The default run rebuilds and re-executes both kernels, compares their output with the records, and feeds the fresh output to the later stages. I ran the default mode. |

**The two neighbouring disciplines.**

- Correlated samples: inapplicable, since no statistical inference is made.
- Evidence coverage: each check is matched to what it covers in "Computations" below. The evidence index correctly says that the programs check only finite inequalities.

## (c) Weakest steps, re-derived

### W1. The floor √Z_j > 1/30 on every lift of one depth-q cylinder, for every generation j ((34)–(41))

**Packing bound (34).**

- Fix j and a residue t ∈ G_{S_j+Q_j}, where Q_j = δ_j + δ_{j+1}.
- Define the functional K_j f = Σ wt(w) · f((t − off(w))/wt(w) mod 3^{Q_j}), summed over the w ∈ Γ_j with t ≡ off(w) (mod 3^{S_j}).
- Fix a degree a. All words of Γ_j have the same length S_j, so wt(w) = 3^{S_j}·2^{−a} for all of them.
- The numerators B(w) = 2^a·off(w) are integers. B, the length and the degree determine the word (Section 4's decoding).
- By (31), each B(w) lies in (0, (3/4 + 2^−8)·2^a].
- The words whose source lands on a given x ∈ G_{Q_j} have B(w) in one residue class modulo 3^{S_j+Q_j}. So there are at most (3/4 + 2^−8)·2^a·3^{−S_j−Q_j} + 1 of them.
- Multiplying by wt·3^{Q_j} = 3^{S_j+Q_j}·2^{−a} bounds the weighted count by 3/4 + 2^−8 + 3^{Q_j}·wt.
- The gate (33) gives 3^{Q_j}·wt < 2^−8. Hence the bound is ≤ 97/128 per degree, and ≤ H_j = (97/128)(2V_j + 1) over all degrees.
- This argument works for every residue t, not only for integers.

**Hellinger bound.**

- A_j = Σ_v T_{v,Q_j} ρ_{δ_{j+1}}, summed over the regular blocks v of length δ_j, is the restriction of ρ_{Q_j} to accepted blocks. Its missing mass is ε(δ_j).
- Since 0 ≤ A_j ≤ ρ_{Q_j}, the Hellinger distance satisfies ‖√A_j − √ρ_{Q_j}‖² ≤ ⟨ρ_{Q_j} − A_j⟩ = ε(δ_j).
- By Corollary 5.2, ‖√ρ_{Q_j} − √B_j‖² ≤ KL ≤ Σ_{h=δ_j+1}^{Q_j} J_h ≤ E(δ_j), where B_j is the lift of ρ_{δ_j}.

**Root increment (35).**

- Cauchy–Schwarz for the positive functional K_j gives |√(K_j A_j) − √(K_j B_j)| ≤ √(H_j) · ‖√A_j − √B_j‖.
- By the composition rule (23), K_j A_j = Z_{j+1}(t) and K_j B_j = Z_j(t).
- So each root increment is bounded by √H_j · (√E(δ_j) + √ε(δ_j)), uniformly in t.

**Sum (37).** My independent computation gives 1.263877624803113 + 0.035401088729647 + (late tail ≤ 1.8·10^−10) = 1.2992787137 < 13/10.

**Start (39).**

- The mean of Z₀ over the lifts of r mod 3^22 equals 3^22·P{the first p letters form a word of Γ₀, Y₂₂ ≡ r (mod 3^22)}.
- This is at least η₂₂ − 2^−18.
- My independent value of η₂₂ is 1.790167580179134, so the mean exceeds 16/9.
- So some unit y mod 3^q has √Z₀(y) > 4/3. Since Z₀ lives on G_q, this holds on every lift of y.

Hence √Z_j(t) > 4/3 − 13/10 = 1/30 for every t ≡ y (mod 3^q) and every j.

**Where this step is weak.** The margins are thin: 7.2·10^−4 in (37), and 2.2·10^−3 in (39) as the page writes it (with 89/50). The step also depends on all fifteen kernel bounds (F2). All of these I reproduced independently.

### W2. Joint mixing and the telescoping floor ((72)–(83))

**Decay of F_h.**

- (72): prepending a letter is a Markov kernel on (total, offset) that commutes with the one-digit uniform lift. Data processing then gives J*_{h+1}(n+1) ≤ J*_h(n).
- (73): condition on both block totals. The digit-h law of the sum is then the convolution of independent digit laws, and on Z/3 one has χ²(p∗q) = ½ χ²(p) χ²(q). Joint convexity merges the pairs (u, v) with the same sum.
- The k̄_{r,h} in (73) is the same quantity that Section 4's budget controls. So F_{12m} ≤ F_m·(C(10m)/(a₀m) + e^{−5m/256}), the factor tends to 0, and F_h = O_A(h^{−A}) for every A.
- Adding independent noise to the total only shrinks χ². So J*_h(n) ≤ F_h.
- The chain rule, D ≤ χ² and Pinsker give O_{m,n}² ≤ 2 Σ_{h>m} F_h, uniformly in n.

**Telescoping.**

- G_i^{n,s} = 3^{S_i+δ_i} · P{the first S_i letters form a word of Γ_i, Y_n ≡ ·, L_n = s}.
- Let v_i = δ_i + δ_{i+1}. The increment G_{i+1} − Lift G_i equals Σ_w U_{w,v_i}[D_τ] with τ = s − deg w. Here D_τ is minus the rejected part plus the oscillation of R_{v_i}^{t_i,τ}.
- At each point, the fixed-degree packing at precision v_i bounds the increment by (97/128) · Σ_{τ∈W_i} [P(rej_i, L_{t_i} = τ) + Osc_{δ_i,v_i}].
- Let t_i = n − S_i be the number of letters left after the first i selected blocks.
- The rejection part is ≤ |W_i| · ε(δ_i) · sup π_{t_{i+1}}.
- By (75)–(76), the oscillation part is ≤ min(1, |W_i| · sup π_{t_{i+2}}) · O_{δ_i,v_i}.
- When i + 1 < j, both t_{i+1} and t_{i+2} are ≥ n/13. Dividing by π_n(s) ≥ c_C·n^{−1/2} leaves O_C(|W_i|(ε + O)).
- At the last increment, i = j − 1, the page uses the factor 1 and √n ≤ √(15δ_i).
- So η_i ≪_C (2V_i+1)·ε(δ_i) + (2V_i+1+√δ_i)·sup_v O_{δ_i,v}. This does not depend on n or s, and it is summable because V_i = O(√(δ_i log δ_i)), ε ≤ 4δ^{−19/10}, O = O(δ^{−A}) and δ_i grows geometrically.
- The final step at precision t_j < v_j is bounded the same way.
- (82) follows from (75) and (78) for a fixed N.

**Conclusion.**

- Choose N so that Σ_{i≥N} η_i is small. Then take n large, which makes both the (82) error and the final error small.
- This gives R_n^{n,s}(r) ≥ G_fin(r) > κ'·π_n(s), uniformly over the residue r on the cylinder and over |s − 2n| ≤ C√n.
- I found no constant that depends on n, s or r. The onset depends only on κ' and C.

### W3. Routing count, first hit, local limit and the order of limits ((84)–(91), Corollary 14.2)

**Routing count.**

- Take r₀ = 1. A block-label word (a₁, …, a_N) gives the gap word (A − a_N, a_N, …, A − a₁, a₁) from the target, where A = Λ + 1. This map is injective.
- F_u(y) ≡ 1 (mod 3^{q+d_*}) puts z_u = I_u(1) over y mod 3^q. So (85) is an exact disjoint decomposition.
- (83) at (n − d_*, s − K) with window width C + 1, together with (78), gives R(z_u) ≥ κ·π_n(s) for each u.
- With (84), M > Λ^N·3^{−q−d_*}. Hence Q_n^s(1) ≥ κ·Λ^N·3^{−q}·2^{−K}·π_n(s) = α(κ)·π_n(s).

**Legality and first hit.**

- A word with Y_k ≡ 1 (mod 3^k) is legal at 1 by Section 7.
- Its first pair has the odd total Λ + 1. So e₁ ≥ 4, and x₁ = (2^{e₁} − 1)/3 ≥ 5.
- Then S^{k−1}(x) = x₁ > 1 = S^k(x), so k is the first hitting time.
- The forward orbit determines the word. So all sources are distinct across every (k, s), and (87) counts them exactly.

**Count.**

- Use the window u − W < as − bk ≤ u, which forces x < X, and |k − u/L| ≤ M√u.
- On this window π_k(s) = u^{−1/2}(g(t_k) + o(1)).
- The phase sums tend to (1 − e^{−W})/a, uniformly in the starting phase, because log₂ 3 is irrational.
- ∫g = a/L.
- So the odd sources have lower density ≥ α(κ)(1 − e^{−W})/L · (L/a) ∫_{−M}^{M} g.
- Order of limits: fix κ, κ', M and W; let X → ∞; then let M → ∞ and W → ∞; then take the supremum over κ.

**Deadlines.**

- k + s = 3u/L + ((a+b)/a)·t_k·√u − θ_k − j, using L + a + b = 3a.
- Above the threshold, discard x < X^γ.
- At the endpoint, keep t_k ≤ −ε. The margin is then of order ε√u, which beats the u^{1/4} loss from discarding x < X·e^{−u^{1/4}}. Since g is even, half of ∫g remains.

**Dyadic dilations.** For the dilation 2^e x, the hitting time of C grows by e, and the deadline grows by c·e·log 2 ≥ e because c ≥ 3/L > 1/log 2. This doubles the coefficient, giving Δ and Δ/2 for all integers and Δ/2 and Δ/4 for odd n.

## (d) Strongest attack

**Target.**

- The attack went at the floor 1/30 of (41), on which the constant rests through κ < 1/900.
- This is the only place where finite computation enters the constant, and the margins there are the thinnest in the proof.

**Analytic attack.** I tried to break uniformity over lifts and generations:
1. at roots that are residues rather than integers;
2. at the initial block;
3. at generations j ≥ 320, where the certificate stops;
4. at the start, where (39) selects y from a mean.

Each failed:
1. The finite-group packing works for every residue, because the numerators B(w) of one degree are distinct integers (W1).
2. (31) holds by backward induction, and the initial block suppresses the regular suffix, since (83/200)p − w(p) − d − 1 > 8.
3. I re-derived (36) and its persistence: (j+1)/j < h, the gate at slope (83/200)·9.99 − 1/10 − (317/200)·2.1 > 0, and the late tail ratios 4/5 and 19/20.
4. Z₀ lives on G_q, so its value at y is its value on every lift.

**Computational attack.**

- I re-implemented the Section 5–6 profile and the sum (37) from the page text.
- Sensitivity runs show that every one of the fifteen kernel bounds J_h < 2/p_h (3 ≤ h ≤ 17) is load-bearing:
  - removing only the h = 17 value raises (37) to 1.3648 > 13/10;
  - using only Section 5's row raises it to 1.8023.
- So a fault in the level-17 kernel, the profile or η₂₂ would void the constant.
- I recomputed each of these by a structurally different route:
  - J₁ … J₇ exactly by a backward recursion that sums each gap residue class in closed form; this gives J₁ = 2/3 and J₂ = 2/7 exactly;
  - J₁ … J₁₇ by an IEEE backward gather with its own error model. All bounds J_h < 2/p_h hold, the least margin being 8.1·10^−5 at h = 15. Each kernel upper bound lies above my lower bracket.
  - η₂₂ by a breadth-first enumeration with a different residue test and exact summation: 1.790167580179134, bracket width 3·10^−33. It reproduces the kernel's counts exactly: 887246 terms, 31390892 nodes, and the raw mass.
  - (37) with independent rounding: 1.2992787137 < 13/10.

**Result.** The attack failed. Every finite input holds by an independent route, and the analytic reduction from them to (41) is correct.

**Other serious attacks, all of which failed:**

- the last telescoping increment, where (80) does not hold (W2);
- whether sources of different lengths are distinct (W3; the forward orbit fixes the first-hit word, tested to X = 400000);
- the use of more than clause (a) of L13549 (F1);
- the order of the limits in κ, M, W and X (W3);
- the factor 1/2 at the critical deadline (an even Gaussian, and the dyadic step preserves the critical clock because (3/L)·log 2 ≥ 1, checked exactly).

**If the claim were false.** Every supplied step survives. So a falsity would have to come from L13549's clause (a), used at (84). That clause rests on Vandehey's Theorem 5.1 and on Section 9's derivation, both outside this subject. Even a failure of (84) would only remove this proof of the constant; it would not establish the negation.

## (e) Dependencies

- **L13549 is consumed as a premise.** Only clause (a) is used, and only at (84) in Section 14.4. It is applied with:
  - H = q + d_* = 4041250, and q = 3561250 ≤ 3570000;
  - z any lift of the favorable cylinder y, which is a unit mod 3^q;
  - r = r₀ = 1.

  The use matches the clause exactly ("more than Λ^N·3^{−H} of the Λ^N words"). The following are not used:

  - clause (b);
  - the "Moreover K < 3^327513" sentence, which 14.6 proves directly and I checked with exact integers;
  - anything else on L13549's page or in Section 9 (F1).
- **Supplied standing of L13549:** proved, tier 0 (recorded by its author, not reviewed), conditional on Vandehey's Theorem 5.1.
- **Reading under the current standing.** Part (e) **fails**: a tier-0 premise on which the proof's validity rests fails the audit.
- **Reading under the pending standing.** If the separate review promotes L13549 to tier ≥ 1, with no `standing: stale` mark, part (e) is satisfied.
- **The verdict's reading.** As commissioned, the verdict below is given on the reading that L13549 holds as stated.
- **Vandehey's Theorem 5.1** is an explicit hypothesis of the statement. Both the `statement:` field and the Statement section expose it. It is assumed, not certified, and the claim is presented as conditional.
- **No other consumed premise.**
  - Named sources (El Jaouhari, Sections 3–4; "rStation paper 10, Section 4"; Leen's entropy envelope) are cited for framework or architecture. The pages give every argument used: the packing bound in 8.2, the transport and tail identity in 14.2–14.3, and inequality (2) in Section 2. I confirmed each is complete.
  - The `tools` module (F3) is not a premise of the proof.

## Findings

**F1 — Redundant references to unsupplied Section 9.**

- 14.4 says: "It is integral and positive at positive odd integer targets, including the target one, by the routing theorem's legality argument."
- 14.5 says: "All are genuine positive integer predecessor paths by the routing and inverse-word legality arguments."
- Section 9 is not supplied, and its legality argument is not part of clause (a).
- It is also not needed. A counted word has Y_k ≡ 1 (mod 3^k). By Section 7's criterion (legal at t ⟺ t ≡ off(w) mod 3^d, proved in Section 7 and tested in `transport_and_count.py`, Part A), its inverse path from 1 consists of positive odd integers.
- Effect: none. The proof consumes L13549 only through clause (a).

**F2 — Load-bearing finite inputs at thin margins (a disclosure, not a defect).**

- (37) is 1.2992787137 against 13/10, a margin of 7.2·10^−4.
- (39) as written, 89/50 − 2^−18 against 16/9, has a margin of 2.2·10^−3. With the exact η₂₂ the margin is 1.24·10^−2.
- J₁₅ ≤ 0.0252356129 against 2/79, a margin of 8.1·10^−5. J₁₇ ≤ 0.0198577831 against 1/50.
- The witness is `startup_profile.py bootstrap-16`: without the h = 17 kernel bound, the (37) sum is 1.364832559 > 13/10.
- With `old-row` (no Section 6 reference), the sum is 1.802345878.
- So all fifteen kernel enclosures and Section 6's refinement are load-bearing. Each input was reproduced independently (see "Computations").

**F3 — Subject-boundary defect in the evidence (disclosed as the assignment requires).**

- `main.py` imports `Checker` and `evidence_parser` from a `tools` package that is not in `R/evidence/`. So the frozen subject does not contain all the code its stated rerun executes, and I ran it unread.
- The load-bearing obligations are the `require` calls in `util/` and the asserts in the kernels, all of which I read. My independent legs reproduce every load-bearing figure.
- Only the summary line "ALL CHECKS PASS" depends on the unread code.

**F4 — A check label overstates its coverage.**

- `main.py` labels a stage "(e) Section 8: root floor above 31/1000 on every lift of a cylinder of depth 3561250".
- That stage checks only the scalar gates, the sums behind (37) and the seed mass. The floor on every lift is the analytic argument of 8.2–8.4.
- The evidence index's "Limits" paragraph states that the programs check only finite inequalities. So the folder as a whole does not overclaim; the label alone does.

**F5 — Diagnostic decimals; no mismatch.**

- Section 8.3 prints the rejection sum as 0.035401088729648; the program prints …647.
- My bracket shows the page's value is an upper bound, which is what the page says it is.
- The mixing value 1.263877624803113 is also an upper bound.

**F6 — An imprecise sentence in 14.3.**

- "Choose N so that the tail in (81) and the final error are together less than half of 1/900 − κ'": the final error is o(1) as j(n) → ∞, and N does not control it.
- The argument closes by choosing N for the tail of Σ η_i and then taking n large for both (82) and the final error.

**F7 — Minor imprecisions that do not bear on the claim.**

- 14.6 says "first hitting can only be earlier". By 14.5, the first hit of a counted source is exactly k.
- Section 4's sentence "all later scales follow because 12^7·F₀(100·12^7) < 1" strictly needs 12^7·(1 + 1/m)^7·F₀(m) < 1. The value is about 0.21, so the margin is large, and Section 4's 2^128 bound is not used by the claim.

**F8 — Sentences outside the scope.** The last sentence of Theorem 14.1 and the index's Theorem 1.1 paragraph assert an explicit all-scale statement proved in Sections 10–13. Those sections were not supplied. This is not part of the claim and was not reviewed.

**F9 — Onset (consistent with the statement).**

- (86) needs s − K ≥ n − d_* and |2d_* − K| ≤ √(n − d_*). So it applies only once n ≳ K², which is about 9^327513.
- The density bound can therefore bind only once X ≈ e^{LK}.
- This agrees with the statement's sentence "no X from which a bound holds is given". It bears on what finite data can show (below).

## Coverage of my reading

**Derived again in my own words:**

- Section 2: Lemma 2.1 (convexity, invariance under unit affine maps, the Z/3 convolution identity, monotonicity) and (3).
- Section 3: the maximum principle, (1) and (5).
- Section 4: the decoding, (8)–(10), the per-digit bound q_h·log 3 − e_h* ≥ a₀(k̄ − (1 − q_h)), and (6).
- Section 5: (12)–(15) and the induction beyond 2^30.
- Section 6: Lemma 6.1, Proposition 6.2 and (17)–(20).
- Section 7: (22)–(25), the legality criterion and Lemma 7.1.
- Section 8: (29)–(31), (33)–(36), (39) and (41).
- Section 14: all of 14.1–14.7 as used by the claim.
- All constants and the equivalence of the statement texts.

**Read and checked line by line,** against code or by exact or symbolic computation:

- Section 3's rational-function identities;
- the error rules (16) against `certify_small_digit_information.cpp`;
- the profile rule against `certify_bootstrap_harmonic_entropy.py` and `certify_continuous_reference_entropy.py`;
- 8.4 against `certify_joint_initial_mass_22.cpp`;
- `certify_fixed_length_startup_385000.py`, `startup_helpers.py`, `require.py` and `main.py`;
- the Section 14 lines of `certify_fixed_length_terminal_19.py`;
- the helpers in `certify_adaptive_entropy.py`.

**Only read:**

- Section 4's 1760-comparison schedule and (7), which the claim does not use;
- the remark at the end of Section 5 about the ratio 4.819;
- Section 2's attribution of (2) to Leen;
- `certify_korobov_routing.py` and `certify_korobov_bridge_audit.py`, which belong to L13549's proof and are outside this subject;
- the Section 10–13 gates of `certify_fixed_length_terminal_19.py`.

## Standard facts used without proof

| Fact | Judgment |
|---|---|
| Local CLT / Stirling for the negative binomial π_k(s) = C(s−1, k−1)·2^{−s}, uniform on \|s−2k\| = O(√k), with variance 2 per letter; and (77), (78) | Standard; correctly stated. |
| Chernoff (exponential Markov) bounds; ψ(t) = −t − log(2 − e^t) with ψ ≤ 3t² on \|t\| ≤ 1/4; the lower-tail rate I(a) = a·log(2(a−1)/a) − log(a−1) | Standard; correct. I checked symbolically that I(a) is the Legendre transform and that I'' = 1/(a(a−1)). |
| Pinsker: ‖P − Q‖₁² ≤ 2 KL | Standard; correct. |
| D(p‖U₃) ≤ χ²(p‖U₃); and H² ≤ KL for H² = ⟨(√f − √g)²⟩ (no factor ½) | Standard; correct with this normalization. |
| Joint convexity and data processing for χ²; Gibbs' inequality; chain rules for entropy and relative entropy | Standard; correct. |
| Gaussian maximum entropy; h(L + U) = H(L) for integer L and U uniform on [−½, ½] | Standard; correct. |
| On Z/3: χ²(p∗q) = ½·χ²(p)·χ²(q) | Correct; it is a three-point Fourier identity, and I tested it through (3) and (73). |
| Weyl equidistribution of an irrational rotation, uniform in the starting phase, for Riemann-integrable functions; log 3/log 2 is irrational | Standard; correct. |
| Cauchy–Schwarz / reverse triangle inequality for a positive functional | Standard; correct. |
| Elementary rational bounds (π < 22/7, √78 > 44/5, log 2 < 7/10, log₂ 3 < 317/200, atanh series with remainder, Taylor bounds) | Correct; all were checked exactly by the evidence or by me. |
| The sharp ternary inequality (2), "Leen's envelope" | Proved in-page. It is tight at (2/3, 1/6, 1/6). I checked the extremal derivative and its zeros symbolically. |

## References to unsupplied sections

- **Section 9** (Theorem 9.1 and Lemma 9.3) is the proof of L13549. This claim needs it only through clause (a). The legality references are redundant (F1).
- **Sections 10–13** (Theorem 1.1, the terminal crossing, the census, the clocks) are not needed. Section 14 works "without the terminal crossing of link 4". Theorem 14.1's last sentence and the last paragraph of Section 7 refer to them (F8).
- **Section 15** is not referred to by any supplied page in a way this claim needs.
- **Evidence clauses (f) and (g).** (f) checks L13549's proof, which is outside the subject. The Section 14 lines of (g) (Δ > 2^{−K−10}, K + 10 < 3^327513, 3^327513 < 2^{2^19}, and κ₀) I re-derived exactly.

## What a finite failure does and does not show

- The claim concerns a liminf. For any finite X, the ratio #{n < X : n ∈ 𝓑}/X could take any value without contradicting a liminf bound. No finite count can refute it, and none can confirm it.
- Here Δ < 2^{−K+N+…}, which is astronomically small, and the floor applies only once n ≳ K² (F9). So finite data say nothing.
- A finite failure of a certificate inequality (for example a sum ≥ 13/10, or a kernel enclosure above 2/p_h) would defeat the proof as written. The outcome would be "proof defective; statement unresolved", not a refutation.
- A refutation needs a disproof, for example an upper bound below Δ on the lower density of 𝓑. No finite data supply that.
- The verified range of starts is likewise irrelevant, and the proof does not use it.

## Computations

### Rerun of the frozen evidence

Commands, run in the frozen checkout without opening its files:

```
nice -n 19 uv run --no-sync --directory <checkout> python wiki/research/g2_divergence/positive_density_constant/entropy_route/evidence/main.py --quick
nice -n 19 uv run --no-sync --directory <checkout> python wiki/research/g2_divergence/positive_density_constant/entropy_route/evidence/main.py
```

`--quick` reported 14 checks, all [ok], ending `ALL CHECKS PASS (14 checks)`. The default run printed:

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

Every figure the pages quote matches this output. F5 covers the one diagnostic decimal that differs in its last digit.

### Independent legs and why their routes differ

| Input | Author's route | My route | Why a bug in one would not repeat in the other |
|---|---|---|---|
| η₂₂ (38) | Depth-first C++ recursion. Residue test by multiplying with a tabulated inverse of 2^a. Floor of each CDF term at 2^−48. | Breadth-first numpy levels. Residue test as the congruence B ≡ 2^A·r (mod 3^{q+1}). Linear branch summed exactly; rational branch bracketed at 2^−128 (`eta22_levels.py`). | A wrong residue test, pruning rule or rounding direction would change the term count (887246), the node count (31390892), the raw mass or the bracket. All four agree exactly, and the kernel value lies 4·10^−15 below my exact sum. |
| J_h < 2/p_h, 3 ≤ h ≤ 17 (the bootstrap) | Forward scatter in fixed point, gaps cut at 64, one scalar error recursion based on ‖ρ_n‖ ≤ 2^n. | (i) Exact rational backward recursion with each gap residue class summed in closed form, h ≤ 7 (`small_depth_model.py`). (ii) IEEE double backward gather through affine permutations of the index, gaps cut at 60, a relative-error model using the computed maxima, h ≤ 17 (`digit_information_float.py`). | A wrong branch map (scatter y = 2^{−g}(1+3x) against gather x = (2^c y − 1)/3) or a wrong error accounting would not agree across these three schemes. Exact agreement at h ≤ 7 and brackets consistent through h = 17. |
| The profile and (37) | The author's certificate code. | Written from the page's stated rule (necessarily the same rule): a Fraction floor for each row, tails rounded up at 2^−400, two-sided roots at 2^−100, my own late tail (`startup_profile.py`). | Indexing, prefix-sum, bootstrap-application or tail-sum bugs would show as a mismatch. Exact agreement: 1683 bins, 1729349 rows, ratio 0.676168772 in (13333993, 13467333), least gate 3233.25, both sums to 15 digits. The `old-row` variant reproduces Section 5's 179748 rows and ratio 0.8105287. Limitation: an error in the rule itself would affect both; I guarded against this by re-deriving (13)–(15) and (17)–(20) analytically. |

The supporting legs are:

- `check_constants.py`: exact constants and symbolic identities;
- `small_depth_model.py`: the information rules (3), (72) and (73), and (25);
- `transport_and_count.py`: Section 7 identities, the first-hit count and (87).

### Program 1: `check_constants.py`

```python
"""Exact checks of the constants, the closed forms and the scalar comparisons of claim L13548.

Reviewer's own program; it imports nothing from the frozen evidence.
Big integers and Fraction decide every inequality.  Sympy is used only for
symbolic identities (integrals and rational-function simplification); the
one floating-point grid search over the ternary simplex is labelled as a
diagnostic and decides nothing.
"""

from fractions import Fraction as F

import sympy as sp

FAILURES = []


def check(label, condition):
    print(('ok    ' if condition else 'FAIL  ') + label)
    if not condition:
        FAILURES.append(label)


def log_bracket(x, terms=60):
    """Rigorous bracket of log(x) for rational x > 0 by the atanh series of (x-1)/(x+1)."""
    z = (x - 1) / (x + 1)
    lower = 2 * sum((z**(2*j + 1) / (2*j + 1) for j in range(terms)), F(0))
    remainder = 2 * abs(z)**(2*terms + 1) / ((2*terms + 1) * (1 - z*z))
    if z >= 0:
        return lower, lower + remainder
    return lower - remainder, lower


# ---------------------------------------------------------------- constants
q = 3561250
N = 240000
Lam = 2 * 3**327501
K = N * (Lam + 1)
d_seed = 385000
p_seed = 33 * d_seed // 4
check('p = 33 d / 4 = 3176250 exactly and q = p + d', 4 * p_seed == 33 * d_seed and p_seed == 3176250 and q == p_seed + d_seed)

# The premise L13549 with b = 327500: its L is our Lambda, its A is Lambda + 1, its d is 2N, its K is ours.
b = 327500
check('L13549 constants: L = 2*3^(b+1) = Lambda, K = N(L+1), d = 2N = 480000, 1 <= q <= 3570000',
      2 * 3**(b + 1) == Lam and N * (2 * 3**(b + 1) + 1) == K and 2 * N == 480000 and 1 <= q <= 3570000)
check('K = 1440000 * 3^327500 + 240000', K == 1440000 * 3**327500 + 240000)
check('Lambda + 1 is odd (first routing pair has odd total)', (Lam + 1) % 2 == 1)

three_top = 3**327513
check('K + 10 < 3^327513 (exact big integers)', K + 10 < three_top)
check('3^327513 < 2^(2^19) (bit length of 3^327513 is at most 2^19)', three_top.bit_length() <= 2**19)
print('      bit length of 3^327513:', three_top.bit_length(), 'versus 2^19 =', 2**19)
check('(3^13 - 1440000) 3^6 > 240010', (3**13 - 1440000) * 3**6 > 240010)

# Delta = Lambda^N 3^-q 2^-K / (450 L).  Lambda^N 3^-q = 2^N 3^(327501 N - q).
exponent_three = 327501 * N - q
check('Lambda^N 3^-q / 3^480000 = 2^240000 3^78596198750', exponent_three - 480000 == 78596198750)

L_lo, L_hi = log_bracket(F(4, 3))
check('287682/10^6 < L = log(4/3) < 36/125', F(287682, 10**6) < L_lo and L_hi < F(36, 125))
# Delta 2^K = 2^N 3^(327501 N - q) / (450 L) > 1 > 2^-10, hence Delta > 2^(-K-10) > 2^(-3^327513).
check('450 L < 2^240000 3^(327501 N - q) (so Delta > 2^(-K) > 2^(-K-10))', 450 * L_hi < 2**10 and exponent_three > 0)
check('sup over kappa < 1/900 of 2 kappa / L equals 1/(450 L): 2/900 = 1/450', F(2, 900) == F(1, 450))
check('kappa_0 = 9/10000 < 1/900', F(9, 10000) < F(1, 900))
check('Delta > alpha(kappa_0)/(2L): 1/450 > 9/20000', F(1, 450) > F(9, 20000))
check('9/(20000 L) > 1/1024', F(9, 20000) / L_hi > F(1, 1024))

# Deadlines.
check('3/L < 10.46 and 1/L < 3.4881', 3 / L_lo < F(1046, 100) and 1 / L_lo < F(34881, 10000))
check('3.4881 (999/1000) L > 1 and 10.46 (999/1000) L > 3, from L > 287682/10^6',
      F(34881, 10000) * F(999, 1000) * F(287682, 10**6) > 1 and F(1046, 100) * F(999, 1000) * F(287682, 10**6) > 3)
log2_lo, log2_hi = log_bracket(F(2))
check('dyadic dilation at the critical clock: (3/L) log 2 >= 1', 3 * log2_lo / L_hi >= 1)
check('3^120 < 2^191 and 3^200 < 2^317', 3**120 < 2**191 and 3**200 < 2**317)
I_lo = F(191, 100) * log_bracket(F(182, 191))[0] - log_bracket(F(91, 100))[1]
check('lower-tail rate I(1.91) > 1/512', I_lo > F(1, 512))
print('      I(1.91) lower bound:', float(I_lo))

# ------------------------------------------------------------ closed forms
x, y, t, W, a_, Ls = sp.symbols('x y t W a L', positive=True)
G1 = sp.Rational(6, 25) * x
G2 = (150 * x - 36) / (150 * x + 325)
check('G is continuous with continuous derivative at 1',
      sp.simplify(G1.subs(x, 1) - G2.subs(x, 1)) == 0
      and sp.simplify(sp.diff(G1, x).subs(x, 1) - sp.diff(G2, x).subs(x, 1)) == 0)


# On 1/2 <= x <= 1: (2x-1)/3 in [0,1/3], 2x in [1,2].
RG_mid = sp.Rational(1, 2) * G1.subs(x, (2*x - 1) / 3) + sp.Rational(1, 2) * G2.subs(x, 2*x)
claimed_mid = -(2*x - 1) * (24*x - 31) / (25 * (12*x + 13))
check('(RG-G) on [1/2,1] equals the page formula', sp.simplify(RG_mid - G1 - claimed_mid) == 0)
# On 1 <= x <= 2: (2x-1)/3 in [1/3,1], 2x >= 2.
RG_low = sp.Rational(1, 2) * G1.subs(x, (2*x - 1) / 3) + sp.Rational(1, 2) * G2.subs(x, 2*x)
claimed_low = (144*x**3 - 504*x**2 + 428*x + 65) / (25 * (6*x + 13) * (12*x + 13))
check('(RG-G) on [1,2] equals the page formula', sp.simplify(RG_low - G2 - claimed_low) == 0)
cubic = 144*(1 + y)**3 - 504*(1 + y)**2 + 428*(1 + y) + 65
decomposed = 133*(1 - y)**3 + 251*y*(1 - y)**2 + 31*y**2*(1 - y) + 57*y**3
check('cubic numerator at x = 1 + y equals the page Bernstein form', sp.expand(cubic - decomposed) == 0)
# On x >= 2: (2x-1)/3 >= 1, 2x >= 4.
RG_high = sp.Rational(1, 2) * G2.subs(x, (2*x - 1) / 3) + sp.Rational(1, 2) * G2.subs(x, 2*x)
claimed_high = 361 * (8*x - 13) / (25 * (4*x + 11) * (6*x + 13) * (12*x + 13))
check('(RG-G) on [2,oo) equals the page formula', sp.simplify(RG_high - G2 - claimed_high) == 0)
check('RG - G = 0 on [0,1/2]', sp.simplify(sp.Rational(1, 2) * G1.subs(x, 2*x) - G1) == 0)
check('signs: 24x-31 <= -7 on [1/2,1] (increasing, value -7 at 1); 8x-13 >= 3 on [2,oo)',
      24 * 1 - 31 == -7 and 8 * 2 - 13 == 3)
check('on x >= 0 the rational branch is at most the linear one: 6x/25 - G2 = 36 (x-1)^2/(150x+325)',
      sp.simplify(G1 - G2 - 36 * (x - 1)**2 / (150 * x + 325)) == 0)
tail_integral = sp.integrate(361 / (150 * t**2 + 325), (t, 0, sp.oo))
check('integral of 361/(150 u^2 + 325) over u >= 0 equals 361 pi/(50 sqrt 78)',
      sp.simplify(tail_integral - 361 * sp.pi / (50 * sp.sqrt(78))) == 0)
check('361 (22/7) / (50 (44/5)) < 13/5 and (44/5)^2 < 78', 361 * F(22, 7) / (50 * F(44, 5)) < F(13, 5) and F(44, 5)**2 < 78)
moment = 1 / (2 * sp.sqrt(2) - 1 - sp.sqrt(3))
check('E sqrt(Y) series value 1/(2 sqrt2 - 1 - sqrt3) < 11 (sympy decides the sign)',
      sp.simplify(moment - 11) < 0 and sp.simplify(2 * sp.sqrt(2) - 1 - sp.sqrt(3)) > 0)

# Lemma 6.1: density g, its total mass, its entropy and Lipschitz constant.
g_low = sp.Rational(6, 25)
g_high = sp.Integer(54150) / (150 * y + 325)**2
check('g is a probability density', sp.simplify(g_low + sp.integrate(g_high, (y, 1, sp.oo)) - 1) == 0)
check('g is the derivative of G on both pieces', sp.simplify(sp.diff(G2, x).subs(x, y) - g_high) == 0)
entropy = g_low * sp.log(1 / g_low) + sp.integrate(-g_high * sp.log(g_high), (y, 1, sp.oo))
check('E[-log g(M)] = log(25/6) + 38/25', sp.simplify(sp.expand_log(entropy - sp.log(sp.Rational(25, 6)) - sp.Rational(38, 25), force=True)) == 0)
check('d/dy(-log g) = 300/(150y+325) <= 12/19 on y >= 1', sp.simplify(sp.diff(-sp.log(g_high), y) - 300 / (150*y + 325)) == 0
      and F(300, 475) == F(12, 19))
check('log 25 < 3219/1000 and 3219/1000 + 38/25 = 4739/1000',
      log_bracket(F(25))[1] < F(3219, 1000) and F(3219, 1000) + F(38, 25) == F(4739, 1000))

# Section 14: the renewal integrals.
a_val, b_val = sp.log(2), sp.log(3)
L_val = 2 * a_val - b_val
g_ren = sp.sqrt(L_val) / (2 * sp.sqrt(sp.pi)) * sp.exp(-L_val**3 * t**2 / (4 * a_val**2))
check('integral of g over R equals a/L', sp.simplify(sp.integrate(g_ren, (t, -sp.oo, sp.oo)) - a_val / L_val) == 0)
check('integral of g over (-oo,0] equals a/(2L)', sp.simplify(sp.integrate(g_ren, (t, -sp.oo, 0)) - a_val / (2 * L_val)) == 0)
check('phase mean: integral_0^{W/a} e^{-a t} dt = (1-e^{-W})/a',
      sp.simplify(sp.integrate(sp.exp(-a_ * t), (t, 0, W / a_)) - (1 - sp.exp(-W)) / a_) == 0)
check('L + a + b = 3a (ordinary clock 3u/L)', sp.simplify(L_val + a_val + b_val - 3 * a_val) == 0)
# The Gaussian approximation: (4 pi k)^(-1/2) at k = u/L and exponent (L t sqrt(u)/a)^2/(4u/L).
u_s = sp.symbols('u', positive=True)
check('local-limit exponent (s-2k)^2/(4k) -> L^3 t^2/(4 a^2)',
      sp.simplify(((Ls * t * sp.sqrt(u_s) / a_)**2 / (4 * u_s / Ls)) - Ls**3 * t**2 / (4 * a_**2)) == 0)

# Section 2, inequality (2): sharp ternary entropy envelope along its extremal curve.
c_const = sp.Rational(2, 3) * sp.log(2)
xs = sp.symbols('xs', positive=True)
phi = xs * sp.log(3 * xs) + (1 - xs) * sp.log(3 * (1 - xs) / 2) - c_const * (3 * (xs**2 + (1 - xs)**2 / 2) - 1)
dphi = sp.diff(phi, xs)
claimed = sp.log(2 * xs / (1 - xs)) - 6 * sp.log(2) * (xs - sp.Rational(1, 3))
check('derivative along (x,(1-x)/2,(1-x)/2) equals the page formula',
      sp.simplify(sp.expand_log(dphi - claimed, force=True)) == 0)
check('its zeros include 1/3, 1/2, 2/3', all(sp.simplify(claimed.subs(xs, v)) == 0 for v in (sp.Rational(1, 3), sp.Rational(1, 2), sp.Rational(2, 3))))
check('the extremal value at x = 2/3 is exactly zero (inequality (2) is tight there)', sp.simplify(phi.subs(xs, sp.Rational(2, 3))) == 0)
# Diagnostic only: grid over the simplex in floating point.
import math
worst = None
steps = 600
for i in range(steps + 1):
    for j in range(steps + 1 - i):
        p = (i / steps, j / steps, (steps - i - j) / steps)
        H = -sum(v * math.log(v) for v in p if v > 0)
        k = 0.5 * (3 * sum(v * v for v in p) - 1)
        slack = math.log(3) - (4 / 3) * math.log(2) * k - H
        if worst is None or slack < worst[0]:
            worst = (slack, p)
print('      diagnostic: least slack of (2) on a 600-grid of the simplex:', worst)

# Section 5: the rate function and its second derivative; Section 8: psi''.
aa = sp.symbols('aa', positive=True)
I_rate = aa * sp.log(2 * (aa - 1) / aa) - sp.log(aa - 1)
legendre = (aa - 1) * sp.log(2 * (aa - 1) / aa) + sp.log(2 / aa)
check('page rate I(a) equals the Legendre transform of log E e^{tg}', sp.simplify(sp.expand_log(I_rate - legendre, force=True)) == 0)
check("I''(a) = 1/(a(a-1)), I(2) = I'(2) = 0", sp.simplify(sp.diff(I_rate, aa, 2) - 1 / (aa * (aa - 1))) == 0
      and sp.simplify(I_rate.subs(aa, 2)) == 0 and sp.simplify(sp.diff(I_rate, aa).subs(aa, 2)) == 0)
tt = sp.symbols('tt', real=True)
psi = -tt - sp.log(2 - sp.exp(tt))
check("psi'' = 2e^t/(2-e^t)^2", sp.simplify(sp.diff(psi, tt, 2) - 2 * sp.exp(tt) / (2 - sp.exp(tt))**2) == 0)
# psi'' is increasing on |t| <= 1/4; bound its value at 1/4 using e^(1/4) < 1.2841.
e_quarter_hi = F(12841, 10000)
check('e^(1/4) < 1.2841 (Taylor with remainder) and 2 e^(1/4)/(2 - e^(1/4))^2 < 6',
      sum((F(1, 4)**k / math.factorial(k) for k in range(12)), F(0)) + F(1, 10**12) < e_quarter_hi
      and 2 * e_quarter_hi / (2 - e_quarter_hi)**2 < 6)

print()
print('FAILURES:', FAILURES if FAILURES else 'none')
raise SystemExit(1 if FAILURES else 0)
```

Command: `nice -n 19 <checkout>/.venv/bin/python -I check_constants.py`. Output (exit 0):

```
ok    p = 33 d / 4 = 3176250 exactly and q = p + d
ok    L13549 constants: L = 2*3^(b+1) = Lambda, K = N(L+1), d = 2N = 480000, 1 <= q <= 3570000
ok    K = 1440000 * 3^327500 + 240000
ok    Lambda + 1 is odd (first routing pair has odd total)
ok    K + 10 < 3^327513 (exact big integers)
ok    3^327513 < 2^(2^19) (bit length of 3^327513 is at most 2^19)
      bit length of 3^327513: 519096 versus 2^19 = 524288
ok    (3^13 - 1440000) 3^6 > 240010
ok    Lambda^N 3^-q / 3^480000 = 2^240000 3^78596198750
ok    287682/10^6 < L = log(4/3) < 36/125
ok    450 L < 2^240000 3^(327501 N - q) (so Delta > 2^(-K) > 2^(-K-10))
ok    sup over kappa < 1/900 of 2 kappa / L equals 1/(450 L): 2/900 = 1/450
ok    kappa_0 = 9/10000 < 1/900
ok    Delta > alpha(kappa_0)/(2L): 1/450 > 9/20000
ok    9/(20000 L) > 1/1024
ok    3/L < 10.46 and 1/L < 3.4881
ok    3.4881 (999/1000) L > 1 and 10.46 (999/1000) L > 3, from L > 287682/10^6
ok    dyadic dilation at the critical clock: (3/L) log 2 >= 1
ok    3^120 < 2^191 and 3^200 < 2^317
ok    lower-tail rate I(1.91) > 1/512
      I(1.91) lower bound: 0.0021212042188573895
ok    G is continuous with continuous derivative at 1
ok    (RG-G) on [1/2,1] equals the page formula
ok    (RG-G) on [1,2] equals the page formula
ok    cubic numerator at x = 1 + y equals the page Bernstein form
ok    (RG-G) on [2,oo) equals the page formula
ok    RG - G = 0 on [0,1/2]
ok    signs: 24x-31 <= -7 on [1/2,1] (increasing, value -7 at 1); 8x-13 >= 3 on [2,oo)
ok    on x >= 0 the rational branch is at most the linear one: 6x/25 - G2 = 36 (x-1)^2/(150x+325)
ok    integral of 361/(150 u^2 + 325) over u >= 0 equals 361 pi/(50 sqrt 78)
ok    361 (22/7) / (50 (44/5)) < 13/5 and (44/5)^2 < 78
ok    E sqrt(Y) series value 1/(2 sqrt2 - 1 - sqrt3) < 11 (sympy decides the sign)
ok    g is a probability density
ok    g is the derivative of G on both pieces
ok    E[-log g(M)] = log(25/6) + 38/25
ok    d/dy(-log g) = 300/(150y+325) <= 12/19 on y >= 1
ok    log 25 < 3219/1000 and 3219/1000 + 38/25 = 4739/1000
ok    integral of g over R equals a/L
ok    integral of g over (-oo,0] equals a/(2L)
ok    phase mean: integral_0^{W/a} e^{-a t} dt = (1-e^{-W})/a
ok    L + a + b = 3a (ordinary clock 3u/L)
ok    local-limit exponent (s-2k)^2/(4k) -> L^3 t^2/(4 a^2)
ok    derivative along (x,(1-x)/2,(1-x)/2) equals the page formula
ok    its zeros include 1/3, 1/2, 2/3
ok    the extremal value at x = 2/3 is exactly zero (inequality (2) is tight there)
      diagnostic: least slack of (2) on a 600-grid of the simplex: (2.220446049250313e-16, (0.16666666666666666, 0.16666666666666666, 0.6666666666666666))
ok    page rate I(a) equals the Legendre transform of log E e^{tg}
ok    I''(a) = 1/(a(a-1)), I(2) = I'(2) = 0
ok    psi'' = 2e^t/(2-e^t)^2
ok    e^(1/4) < 1.2841 (Taylor with remainder) and 2 e^(1/4)/(2 - e^(1/4))^2 < 6

FAILURES: none
```

### Program 2: `small_depth_model.py`

```python
"""Exact small-depth model of the offset law and of the joint (total, offset) information.

Reviewer's own program; it imports nothing from the frozen evidence.

Part A computes the stationary densities rho_n on G_n = Z/3^n exactly, for
n <= 7, by the backward Markov recursion with the gap summed in closed form
over each residue class modulo the period 2*3^(n-1) of 2 modulo 3^n:

    rho_n(y) = sum_c 3 * 2^(P-c)/(2^P - 1) * rho_(n-1)((2^c y - 1)/3),

over 1 <= c <= P with 2^c y = 1 mod 3.  It then brackets J_n with integer
floors and ceilings at scale 2^-200 and compares with the first lines of the
frozen kernel record (which uses a forward fixed-point recursion with a
truncated gap and explicit error units; the two routes share no step).

Part B computes, for words of n <= 6 fair letters and totals s <= 64, the
exact number of compositions of s with each offset residue modulo 3^6, and
from it J*_h(n) = sum_s P(L_n = s) J_h(Y_n | L_n = s) exactly up to the
explicit tail 2 P(L_n > 64).  Note k_bar_(r,h) = J*_h(r)/2.  It tests the
information rules (3), (72) and (73), and J*_h(n) <= F_h = J*_h(h).

Part C checks the transfer convention of Section 7, rho_Q = sum over all
words w of length d of T_(w,Q) rho_(Q-d), at Q = 4 and d = 1, 2, 3, with
the infinite word family grouped by gap residues and exact geometric weights.
"""

from fractions import Fraction as F
from math import comb

import numpy as np

FAILURES = []


def check(label, condition):
    print(('ok    ' if condition else 'FAIL  ') + label)
    if not condition:
        FAILURES.append(label)


# ---------------------------------------------------------------- Part A
LEVELS = 7
numerators = [[1]]   # numerators[n][y], common denominator denominators[n]
denominators = [1]
for n in range(1, LEVELS + 1):
    modulus = 3**n
    coarse = 3**(n - 1)
    period = 2 * 3**(n - 1)
    previous = numerators[-1]
    row = [0] * modulus
    for y in range(modulus):
        if y % 3 == 0:
            continue
        total = 0
        value = y
        for c in range(1, period + 1):
            value = value * 2 % modulus          # 2^c y mod 3^n
            if value % 3 != 1:
                continue
            x = (value - 1) // 3 % coarse
            total += (1 << (period - c)) * previous[x]
        row[y] = 3 * total
    numerators.append(row)
    denominators.append(denominators[-1] * ((1 << period) - 1))
    check(f'level {n}: densities average to one', sum(row) == denominators[-1] * modulus)

SCALE_BITS = 200
J_bracket = {}
for n in range(1, LEVELS + 1):
    coarse = 3**(n - 1)
    fine, fine_den = numerators[n], denominators[n]
    parent, parent_den = numerators[n - 1], denominators[n - 1]
    lower = upper = 0
    for p in range(coarse):
        if parent[p] == 0:
            continue
        children = sum(fine[p + k * coarse]**2 for k in range(3))
        num = children * parent_den << SCALE_BITS
        den = fine_den**2 * parent[p] * 3**n
        lower += num // den
        upper += -(-num // den)
    J_bracket[n] = (F(lower, 1 << SCALE_BITS) - 1, F(upper, 1 << SCALE_BITS) - 1)


def exact_J(n):
    coarse = 3**(n - 1)
    total = F(0)
    for p in range(coarse):
        if numerators[n - 1][p] == 0:
            continue
        rho_p = F(numerators[n - 1][p], denominators[n - 1])
        for k in range(3):
            rho_y = F(numerators[n][p + k * coarse], denominators[n])
            total += rho_y**2 / rho_p
    return total / 3**n - 1


check('J_1 = 2/3 exactly', exact_J(1) == F(2, 3))
check('J_2 = 2/7 exactly', exact_J(2) == F(2, 7))
print('      J_3 exact =', float(exact_J(3)))

KERNEL = {   # first lines of the frozen record small_digit_information_results_17.txt
    1: F(562949953421699, 844424930131968),
    2: F(723792797258115, 2533274790395904),
    3: F(1572495238309246, 7599824371187712),
    4: F(3550821385122489, 22799473113563136),
    5: F(8277615440901256, 68398419340689408),
    6: F(20036572325923895, 205195258022068224),
    7: F(49487298073040776, 615585774066204672),
}
P_TABLE = {3: 9, 4: 12, 5: 16, 6: 20, 7: 24}
for n in range(1, LEVELS + 1):
    lo, hi = J_bracket[n]
    print(f'      J_{n} in [{float(lo):.15f}, {float(hi):.15f}]  kernel upper {float(KERNEL[n]):.15f}'
          f'  kernel slack {float(KERNEL[n] - hi):.3e}')
    check(f'kernel enclosure is sound at level {n}: J_{n} <= kernel upper bound', hi <= KERNEL[n])
    if n in P_TABLE:
        check(f'J_{n} < 2/{P_TABLE[n]}', hi < F(2, P_TABLE[n]))
for n in range(1, LEVELS):
    check(f'monotonicity J_{n + 1} <= J_{n}', J_bracket[n + 1][1] <= J_bracket[n][0])

# ---------------------------------------------------------------- Part B
H = 6
S_MAX = 64
MODULUS = 3**H
inverse_two = (MODULUS + 1) // 2
inv2_power = [pow(inverse_two, s, MODULUS) for s in range(S_MAX + 1)]
counts = [np.zeros((S_MAX + 1, MODULUS), dtype=np.int64)]
counts[0][0, 0] = 1
for i in range(1, H + 1):
    old = counts[-1]
    cumulative = np.cumsum(old, axis=0)          # cumulative[T] = sum_{t <= T} old[t]
    new = np.zeros_like(old)
    for T in range(1, S_MAX + 1):
        shift = 3**(i - 1) * inv2_power[T] % MODULUS
        new[T] = np.roll(cumulative[T - 1], shift)
    counts.append(new)
for n in range(1, H + 1):
    check(f'composition counts for n = {n} letters', all(int(counts[n][s].sum()) == (comb(s - 1, n - 1) if s >= n else 0)
                                                        for s in range(S_MAX + 1)))


def tail_probability(n):
    return 1 - sum((F(comb(s - 1, n - 1), 1 << s) for s in range(n, S_MAX + 1)), F(0))


def J_star(h, n):
    """Bracket of J*_h(n), the chi-square information of digit h given (L_n, digits < h)."""
    total = F(0)
    for s in range(n, S_MAX + 1):
        fine = counts[n][s].reshape(-1, 3**h).sum(axis=0)
        coarse = fine.reshape(3, 3**(h - 1)).sum(axis=0)
        part = F(0)
        for p in range(3**(h - 1)):
            cp = int(coarse[p])
            if cp == 0:
                continue
            part += F(sum(int(fine[p + k * 3**(h - 1)])**2 for k in range(3)), cp)
        total += (3 * part - comb(s - 1, n - 1)) / F(1 << s)
    return total, total + 2 * tail_probability(n)


Jstar = {(h, n): J_star(h, n) for h in range(1, H + 1) for n in range(1, H + 1)}
for h in range(1, H + 1):
    print(f'      F_{h} = J*_{h}({h}) in [{float(Jstar[h, h][0]):.12f}, {float(Jstar[h, h][1]):.12f}]')
check('0 <= J*_h(n) <= 2 for all h, n <= 6', all(0 <= lo and hi <= 2 for lo, hi in Jstar.values()))


def compare(cases, label):
    """Each case is (key, left bracket, right bracket) for a claimed inequality left <= right.

    A case is certified when left_upper <= right_lower, refuted when
    left_lower > right_upper, and otherwise lies within the truncation tail.
    """
    certified = refuted = 0
    within = []
    for key, (left_lo, left_hi), (right_lo, right_hi) in cases:
        if left_hi <= right_lo:
            certified += 1
        elif left_lo > right_hi:
            refuted += 1
            print('      REFUTED', key, float(left_lo), float(right_hi))
        else:
            within.append((key, float(left_hi - right_lo)))
    print(f'      {label}: {certified} certified, {len(within)} within the truncation tail, {refuted} refuted')
    if within:
        print('      cases within the tail (key, width):', within[:6], '...' if len(within) > 6 else '')
    check(label + ': no case refuted, every undecided case within the 2 P(L > 64) tail',
          refuted == 0 and all(width < 1e-9 for _, width in within))


compare([((h, n), Jstar[h + 1, n + 1], Jstar[h, n]) for h in range(1, H) for n in range(1, H)],
        '(72) J*_(h+1)(n+1) <= J*_h(n), 1 <= h, n <= 5')
check('F_(h+1) <= F_h for h <= 5 (certified strictly)', all(Jstar[h + 1, h + 1][1] <= Jstar[h, h][0] for h in range(1, H)))
compare([((h, n), Jstar[h, n], Jstar[h, h]) for h in range(1, H + 1) for n in range(h, H + 1)],
        'J*_h(n) <= F_h for h <= n <= 6')
cases_73 = []
for h in range(2, H + 1):
    for r in range(1, h):
        for n in range(r + 1, H + 1):
            right_lo = Jstar[h, r][0] * Jstar[h - r, n - r][0] / 2
            right_hi = Jstar[h, r][1] * Jstar[h - r, n - r][1] / 2
            cases_73.append(((h, r, n), Jstar[h, n], (right_lo, right_hi)))
compare(cases_73, f'(73) J*_h(n) <= (J*_h(r)/2) J*_(h-r)(n-r), 1 <= r < h <= 6, r < n <= 6 ({len(cases_73)} cases)')
strict_73 = [(key, float(right[0] - left[1])) for key, left, right in cases_73 if key[2] == key[0]]
print('      (73) with n = h (the form used for F): least certified margin', min(m for _, m in strict_73))
stationary_cases = [(h, r) for h in range(2, H + 1) for r in range(1, h)]
check('(3) J_h(mu) <= k_bar_(r,h) J_(h-r)(mu) with k_bar = J*_h(r)/2, all 1 <= r < h <= 6',
      all(J_bracket[h][1] <= Jstar[h, r][0] / 2 * J_bracket[h - r][0] for h, r in stationary_cases))
check('k_bar_(1,h) = 1 (a one-letter offset is determined by its total)',
      all(abs(Jstar[h, 1][0] / 2 - 1) < F(1, 10**12) for h in range(1, H + 1)))

# ---------------------------------------------------------------- Part C
Q = 4
for d in (1, 2, 3):
    period = 2 * 3**(Q - 1)
    modulus = 3**Q
    small = 3**(Q - d)
    rho_small = [F(numerators[Q - d][z], denominators[Q - d]) for z in range(small)]
    target = [F(numerators[Q][yv], denominators[Q]) for yv in range(modulus)]
    built = [F(0)] * modulus
    geometric = F(1, (1 << period) - 1)        # sum_k 2^-(c + k P) = 2^(P-c)/(2^P - 1)

    def walk(depth, total_residue, offset, weight):
        if depth == d:
            # sigma_w(z) = 3^d 2^-deg z + off(w); the weight wt(w) = 3^d 2^-deg w is
            # already summed over the residue class inside `weight`.
            unit = pow(2, -total_residue, modulus)
            for z in range(small):
                built[(3**d * unit * z + offset) % modulus] += 3**d * weight * rho_small[z]
            return
        for c in range(1, period + 1):
            total = total_residue + c
            term = 3**depth * pow(2, -total, modulus)
            walk(depth + 1, total % period, (offset + term) % modulus, weight * (1 << (period - c)) * geometric)

    walk(0, 0, 0, F(1))
    check(f'(25) at Q = {Q}, d = {d}: sum over all length-{d} words of T_(w,Q) rho_(Q-d) equals rho_Q exactly',
          built == target)

print()
print('FAILURES:', FAILURES if FAILURES else 'none')
raise SystemExit(1 if FAILURES else 0)
```

Command: `nice -n 19 <checkout>/.venv/bin/python -I small_depth_model.py`. Output (exit 0):

```
ok    level 1: densities average to one
ok    level 2: densities average to one
ok    level 3: densities average to one
ok    level 4: densities average to one
ok    level 5: densities average to one
ok    level 6: densities average to one
ok    level 7: densities average to one
ok    J_1 = 2/3 exactly
ok    J_2 = 2/7 exactly
      J_3 exact = 0.20691204973829344
      J_1 in [0.666666666666667, 0.666666666666667]  kernel upper 0.666666666667125  kernel slack 4.583e-13
ok    kernel enclosure is sound at level 1: J_1 <= kernel upper bound
      J_2 in [0.285714285714286, 0.285714285714286]  kernel upper 0.285714285715131  kernel slack 8.457e-13
ok    kernel enclosure is sound at level 2: J_2 <= kernel upper bound
      J_3 in [0.206912049738293, 0.206912049738293]  kernel upper 0.206912049740367  kernel slack 2.074e-12
ok    kernel enclosure is sound at level 3: J_3 <= kernel upper bound
ok    J_3 < 2/9
      J_4 in [0.155741379080693, 0.155741379080693]  kernel upper 0.155741379085210  kernel slack 4.517e-12
ok    kernel enclosure is sound at level 4: J_4 <= kernel upper bound
ok    J_4 < 2/12
      J_5 in [0.121020566265224, 0.121020566265224]  kernel upper 0.121020566274651  kernel slack 9.426e-12
ok    kernel enclosure is sound at level 5: J_5 <= kernel upper bound
ok    J_5 < 2/16
      J_6 in [0.097646371144783, 0.097646371144783]  kernel upper 0.097646371164040  kernel slack 1.926e-11
ok    kernel enclosure is sound at level 6: J_6 <= kernel upper bound
ok    J_6 < 2/20
      J_7 in [0.080390581026887, 0.080390581026887]  kernel upper 0.080390581065830  kernel slack 3.894e-11
ok    kernel enclosure is sound at level 7: J_7 <= kernel upper bound
ok    J_7 < 2/24
ok    monotonicity J_2 <= J_1
ok    monotonicity J_3 <= J_2
ok    monotonicity J_4 <= J_3
ok    monotonicity J_5 <= J_4
ok    monotonicity J_6 <= J_5
ok    monotonicity J_7 <= J_6
ok    composition counts for n = 1 letters
ok    composition counts for n = 2 letters
ok    composition counts for n = 3 letters
ok    composition counts for n = 4 letters
ok    composition counts for n = 5 letters
ok    composition counts for n = 6 letters
      F_1 = J*_1(1) in [2.000000000000, 2.000000000000]
      F_2 = J*_2(2) in [1.270946790581, 1.270946790581]
      F_3 = J*_3(3) in [0.940654791255, 0.940654791255]
      F_4 = J*_4(4) in [0.732871420522, 0.732871420522]
      F_5 = J*_5(5) in [0.601737603041, 0.601737603041]
      F_6 = J*_6(6) in [0.512792569796, 0.512792569797]
ok    0 <= J*_h(n) <= 2 for all h, n <= 6
      (72) J*_(h+1)(n+1) <= J*_h(n), 1 <= h, n <= 5: 24 certified, 1 within the truncation tail, 0 refuted
      cases within the tail (key, width): [((5, 1), 1.0842021724855044e-19)]
ok    (72) J*_(h+1)(n+1) <= J*_h(n), 1 <= h, n <= 5: no case refuted, every undecided case within the 2 P(L > 64) tail
ok    F_(h+1) <= F_h for h <= 5 (certified strictly)
      J*_h(n) <= F_h for h <= n <= 6: 15 certified, 6 within the truncation tail, 0 refuted
      cases within the tail (key, width): [((1, 1), 1.0842021724855044e-19), ((2, 2), 7.047314121155779e-18), ((3, 3), 2.2562247209423347e-16), ((4, 4), 4.742842403537839e-15), ((5, 5), 7.363044635805283e-14), ((6, 6), 9.002816938122327e-13)]
ok    J*_h(n) <= F_h for h <= n <= 6: no case refuted, every undecided case within the 2 P(L > 64) tail
      (73) J*_h(n) <= (J*_h(r)/2) J*_(h-r)(n-r), 1 <= r < h <= 6, r < n <= 6 (55 cases): 54 certified, 1 within the truncation tail, 0 refuted
      cases within the tail (key, width): [((6, 1, 2), 2.168404344971009e-19)]
ok    (73) J*_h(n) <= (J*_h(r)/2) J*_(h-r)(n-r), 1 <= r < h <= 6, r < n <= 6 (55 cases): no case refuted, every undecided case within the 2 P(L > 64) tail
      (73) with n = h (the form used for F): least certified margin 0.08894503324325229
ok    (3) J_h(mu) <= k_bar_(r,h) J_(h-r)(mu) with k_bar = J*_h(r)/2, all 1 <= r < h <= 6
ok    k_bar_(1,h) = 1 (a one-letter offset is determined by its total)
ok    (25) at Q = 4, d = 1: sum over all length-1 words of T_(w,Q) rho_(Q-d) equals rho_Q exactly
ok    (25) at Q = 4, d = 2: sum over all length-2 words of T_(w,Q) rho_(Q-d) equals rho_Q exactly
ok    (25) at Q = 4, d = 3: sum over all length-3 words of T_(w,Q) rho_(Q-d) equals rho_Q exactly

FAILURES: none
```

The cases "within the tail" are equalities, not exceptions:

- J*_h(h) ≤ F_h is equality by definition.
- The other two cases are saturated at 2 because the digit is determined by the conditioning.

### Program 3: `transport_and_count.py`

```python
"""Small-scale checks of the inverse-word identities of Section 7 and of the first-hit count of Section 14.5.

Reviewer's own program; it imports nothing from the frozen evidence.

Part A: for random gap words and odd targets t < 3000, the identities (22) and
(23), and the validity criterion "the recursion x_i = (2^g_i x_(i-1) - 1)/3
gives positive odd integers iff t = off(w) mod 3^d", decided against the
direct recursion.

Part B: two independent routes to the first-hit words at the target 1.
Forward: iterate the Syracuse map from every odd x < X and record the first
hitting time k, the total valuation s and the gap word.  Inverse: depth-first
search of all legal inverse paths from 1 with total valuation at most S_MAX.
For every pair (k, s) with s <= S_MAX and 2^s <= X 3^k, every legal word of
that pair has its source below X, so the number of forward sources with first
hit (k, s) must equal the number of inverse words of that pair whose first
gap is at least 4.  Also checked: every source satisfies x 3^k < 2^s, every
first-hit word has first gap >= 4, distinct words have distinct sources, a
first pair of odd total forces a first gap >= 4, and the word count equals
2^s 3^-k R_k^(k,s)(1) as in (87).
"""

import random
from collections import Counter
from fractions import Fraction as F

FAILURES = []


def check(label, condition):
    print(('ok    ' if condition else 'FAIL  ') + label)
    if not condition:
        FAILURES.append(label)


def degree(w):
    return sum(w)


def weight(w):
    return F(3**len(w), 2**degree(w))


def offset(w):
    total, running = F(0), 0
    for i, g in enumerate(w):
        running += g
        total += F(3**i, 2**running)
    return total


def recursion(w, t):
    """Return the source if the inverse recursion from t stays in positive odd integers, else None."""
    x = t
    for g in w:
        value = 2**g * x - 1
        if value % 3:
            return None
        x = value // 3
        if x <= 0 or x % 2 == 0:
            return None
    return x


# ---------------------------------------------------------------- Part A
rng = random.Random(13548)
words = [tuple(rng.randint(1, 9) for _ in range(rng.randint(1, 6))) for _ in range(400)]
valid_pairs = mismatches = identity_failures = 0
for w in words:
    d, off, wt = len(w), offset(w), weight(w)
    B = off * 2**degree(w)
    assert B.denominator == 1
    for t in range(1, 3000, 2):
        congruent = (2**degree(w) * t - int(B)) % 3**d == 0
        source = recursion(w, t)
        if congruent != (source is not None):
            mismatches += 1
        if source is not None:
            valid_pairs += 1
            if t != wt * source + off:
                identity_failures += 1
check(f'validity <=> t = off(w) mod 3^d on {len(words)} words x 1500 odd targets ({valid_pairs} valid pairs)', mismatches == 0)
check('(22) t = wt(w) src(w,t) + off(w) at every valid pair', identity_failures == 0)
concatenation_failures = 0
for _ in range(2000):
    v, w = rng.choice(words), rng.choice(words)
    if offset(v + w) != offset(v) + weight(v) * offset(w) or weight(v + w) != weight(v) * weight(w):
        concatenation_failures += 1
check('(23) off(vw) = off(v) + wt(v) off(w) and wt(vw) = wt(v) wt(w) on 2000 random pairs', concatenation_failures == 0)

# ---------------------------------------------------------------- Part B
X = 400_000
S_MAX = 40
forward = {}          # source -> (k, s, word read from the target)
for x in range(3, X, 2):
    value, word = x, []
    while value != 1:
        n = 3 * value + 1
        g = (n & -n).bit_length() - 1
        word.append(g)
        value = n >> g
    word.reverse()     # the word read from the target 1 back to the source
    forward[x] = (len(word), sum(word), tuple(word))

check('every forward word has first gap >= 4 (first hit) and is valid at 1 with its own source',
      all(w[0] >= 4 and recursion(w, 1) == x for x, (_, _, w) in forward.items()))
check('every forward source satisfies x 3^k < 2^s (so x < e^(as - bk))',
      all(x * 3**k < 2**s for x, (k, s, _) in forward.items()))
check('distinct forward sources carry distinct words', len({w for _, _, w in forward.values()}) == len(forward))

inverse = Counter()
inverse_sources = {}
toy_pairs = toy_failures = 0
stack = [(1, 0, ())]
while stack:
    x, total, word = stack.pop()
    if word:
        k = len(word)
        if word[0] >= 4:
            inverse[(k, total)] += 1
            inverse_sources.setdefault((k, total), []).append(x)
        if k >= 2 and (word[0] + word[1]) % 2 == 1:
            toy_pairs += 1
            if word[0] < 4:
                toy_failures += 1
    if x % 3 == 0:
        continue
    for g in range(1, S_MAX - total + 1):
        value = 2**g * x - 1
        if value % 3 == 0:
            stack.append((value // 3, total + g, word + (g,)))
check(f'a first pair of odd total forces a first gap >= 4 ({toy_pairs} legal words with such a first pair)', toy_failures == 0)

forward_counts = Counter((k, s) for k, s, _ in forward.values())
compared = [(k, s) for (k, s) in set(inverse) | set(forward_counts) if s <= S_MAX and 2**s <= X * 3**k]
disagreements = [(key, inverse[key], forward_counts[key]) for key in compared if inverse[key] != forward_counts[key]]
words_compared = sum(inverse[key] for key in compared)
check(f'(k,s) counts agree on {len(compared)} pairs with s <= {S_MAX}, 2^s <= X 3^k ({words_compared} first-hit words)',
      not disagreements)
if disagreements:
    print('      disagreements:', disagreements[:10])
check('inverse first-hit words of one pair have distinct sources',
      all(len(set(v)) == len(v) for v in inverse_sources.values()))

# (87) at small scale: the number of words equals 2^s 3^-k R_k^(k,s)(1) restricted to first gap >= 4,
# with R computed as 3^k P(Y_k = 1 mod 3^k, L_k = s, g_1 >= 4) by a residue dynamic programme.
def selected_density(k, s):
    modulus = 3**k
    states = {(0, 0): F(1)}          # (total, offset numerator 2^total Y mod 3^k) -> probability
    for i in range(k):
        new = {}
        for (total, numerator), probability in states.items():
            for g in range(4 if i == 0 else 1, s - total - (k - i - 1) + 1):
                key = (total + g, (numerator * 2**g + 3**i) % modulus)
                new[key] = new.get(key, F(0)) + probability / 2**g
        states = new
    return 3**k * states.get((s, 2**s % modulus), F(0))


sample = sorted(key for key in compared if key[0] <= 7)[:25]
check(f'(87) words = 2^s 3^-k R_k^(k,s)(1) on {len(sample)} small pairs',
      all(inverse[(k, s)] == F(2**s, 3**k) * selected_density(k, s) for k, s in sample))

print(f'      odd sources 3 <= x < {X}: {len(forward)}; largest first-hit length {max(k for k, _, _ in forward.values())}')
print()
print('FAILURES:', FAILURES if FAILURES else 'none')
raise SystemExit(1 if FAILURES else 0)
```

Command: `nice -n 19 <checkout>/.venv/bin/python -I transport_and_count.py`. Output (exit 0):

```
ok    validity <=> t = off(w) mod 3^d on 400 words x 1500 odd targets (53592 valid pairs)
ok    (22) t = wt(w) src(w,t) + off(w) at every valid pair
ok    (23) off(vw) = off(v) + wt(v) off(w) and wt(vw) = wt(v) wt(w) on 2000 random pairs
ok    every forward word has first gap >= 4 (first hit) and is valid at 1 with its own source
ok    every forward source satisfies x 3^k < 2^s (so x < e^(as - bk))
ok    distinct forward sources carry distinct words
ok    a first pair of odd total forces a first gap >= 4 (53009 legal words with such a first pair)
ok    (k,s) counts agree on 221 pairs with s <= 40, 2^s <= X 3^k (13168 first-hit words)
ok    inverse first-hit words of one pair have distinct sources
ok    (87) words = 2^s 3^-k R_k^(k,s)(1) on 25 small pairs
      odd sources 3 <= x < 400000: 199999; largest first-hit length 164

FAILURES: none
```

### Program 4: `eta22_levels.py`

```python
"""Independent recomputation of the depth-22 joint mass eta_22 of Section 8.4, equation (38).

Reviewer's own program; it imports nothing from the frozen evidence.

Route.  The frozen kernel walks the word tree depth first, tests the ternary
residue by multiplying the numerator with a tabulated inverse of 2^a, and
rounds every CDF term down to 2^-48.  This program instead advances whole
levels at once with numpy arrays (breadth first), tests the residue as the
congruence B = 2^A r (mod 3^(q+1)) on the numerator B = 2^A Y_(q+1) against a
tabulated target, and sums the linear branch of G exactly and the rational
branch with floors and ceilings at 2^-128, so it brackets the exact sum

    3^22 sum_u 2^-A G((3/4 - beta_u)/omega_u),   omega_u = 3^22 2^-A,

over gap words u of length 22, total A <= 60, real offset beta_u < 3/4 and
ternary offset r mod 3^22.  It also recounts the kernel's tree statistics.
"""

from fractions import Fraction as F

import numpy as np

DEPTH, MAX_TOTAL = 22, 60
RESIDUE = 27758094806
THREE = [3**i for i in range(DEPTH + 1)]

totals = np.zeros(1, dtype=np.int64)
numerators = np.zeros(1, dtype=np.int64)
visited = 1                      # the kernel's root call
for q in range(DEPTH):
    modulus = THREE[q + 1]
    target = np.array([pow(2, a, modulus) * RESIDUE % modulus for a in range(MAX_TOTAL + 1)], dtype=np.int64)
    room = MAX_TOTAL - totals - (DEPTH - q - 1)      # letters e = 1..room keep room for the rest
    visited += int(np.clip(room, 0, None).sum())
    kept_totals, kept_numerators = [], []
    for e in range(1, MAX_TOTAL + 1):
        mask = room >= e
        if not mask.any():
            break
        new_totals = totals[mask] + e
        new_numerators = (numerators[mask] << e) + THREE[q]
        good = (new_numerators % modulus == target[new_totals]) & (4 * new_numerators < 3 * (np.int64(1) << new_totals))
        kept_totals.append(new_totals[good])
        kept_numerators.append(new_numerators[good])
    totals = np.concatenate(kept_totals)
    numerators = np.concatenate(kept_numerators)
    print(f'level {q + 1:2d}: {totals.size:8d} admissible prefixes')

scale = 128
denominator_x = 4 * THREE[DEPTH]
linear_numerator = 0             # exact: sum of 3 n 2^(60-A) over the linear branch, over 50 * 2^60
rational_lower = rational_upper = 0
raw = 0
for A, B in zip(totals.tolist(), numerators.tolist()):
    n = 3 * (1 << A) - 4 * B     # (3/4 - beta) omega^-1 = n / (4 3^22)
    raw += THREE[DEPTH] << (MAX_TOTAL - A)
    if n <= denominator_x:
        linear_numerator += 3 * n << (MAX_TOTAL - A)
    else:
        top = THREE[DEPTH] * (150 * n - 36 * denominator_x) << (scale - A)
        bottom = 150 * n + 325 * denominator_x
        rational_lower += top // bottom
        rational_upper += -(-top // bottom)
linear = F(linear_numerator, 50 << MAX_TOTAL)
lower = linear + F(rational_lower, 1 << scale)
upper = linear + F(rational_upper, 1 << scale)
kernel = F(580942593925936926324790140478170, 1 << 108)

print('positive terms', totals.size, ' kernel: 887246')
print('visited nodes ', visited, ' kernel: 31390892')
print('raw prefix mass numerator over 2^60', raw, ' kernel: 3073038432137824815')
print('eta_22 bracket', float(lower), float(upper))
print('upper - lower', float(upper - lower))
print('kernel lower bound minus this lower bound', float(kernel - lower))
checks = {
    'same number of positive terms as the kernel': totals.size == 887246,
    'same number of visited nodes as the kernel': visited == 31390892,
    'same raw prefix mass as the kernel': raw == 3073038432137824815,
    'the kernel value is a lower bound of the exact sum (within this bracket)': kernel <= upper,
    'kernel rounding loss is below 2^-46': upper - kernel < F(1, 1 << 46),
    'eta_22 lower bound > 89/50': lower > F(89, 50),
    'eta_22 - 2^-18 > (4/3)^2': lower - F(1, 1 << 18) > F(16, 9),
}
for label, condition in checks.items():
    print(('ok    ' if condition else 'FAIL  ') + label)
raise SystemExit(0 if all(checks.values()) else 1)
```

Command: `nice -n 19 <checkout>/.venv/bin/python -I eta22_levels.py`. Output (exit 0):

```
level  1:       20 admissible prefixes
level  2:      139 admissible prefixes
level  3:      657 admissible prefixes
level  4:     2369 admissible prefixes
level  5:     6966 admissible prefixes
level  6:    17423 admissible prefixes
level  7:    38108 admissible prefixes
level  8:    74271 admissible prefixes
level  9:   131061 admissible prefixes
level 10:   211799 admissible prefixes
level 11:   316849 admissible prefixes
level 12:   442623 admissible prefixes
level 13:   581679 admissible prefixes
level 14:   723093 admissible prefixes
level 15:   853944 admissible prefixes
level 16:   962566 admissible prefixes
level 17:  1039054 admissible prefixes
level 18:  1078044 admissible prefixes
level 19:  1077939 admissible prefixes
level 20:  1042039 admissible prefixes
level 21:   975979 admissible prefixes
level 22:   887246 admissible prefixes
positive terms 887246  kernel: 887246
visited nodes  31390892  kernel: 31390892
raw prefix mass numerator over 2^60 3073038432137824815  kernel: 3073038432137824815
eta_22 bracket 1.790167580179134 1.790167580179134
upper - lower 2.607375774502424e-33
kernel lower bound minus this lower bound -4.000364020813934e-15
ok    same number of positive terms as the kernel
ok    same number of visited nodes as the kernel
ok    same raw prefix mass as the kernel
ok    the kernel value is a lower bound of the exact sum (within this bracket)
ok    kernel rounding loss is below 2^-46
ok    eta_22 lower bound > 89/50
ok    eta_22 - 2^-18 > (4/3)^2
```

### Program 5: `digit_information_float.py`

```python
"""Second route to the bounds J_h < 2/p_h, 3 <= h <= 17, of Section 5 (the kernel bootstrap).

Reviewer's own program; it imports nothing from the frozen evidence.

The frozen kernel scatters fixed-point integers forward with floor rounding,
truncates the gap at 64 and carries one scalar error recursion based on the
crude bound ||rho_n|| <= 2^n.  This program instead gathers backward in IEEE
double precision: for y = 3k + y0 and a gap c of the parity fixed by y0,

    x_c(y) = (2^c y - 1)/3 = (2^c mod 3^(n-1)) k + (2^c y0 - 1)/3   (mod 3^(n-1)),

so each branch is an affine permutation of k.  Gaps are truncated at 60, and
the error bound uses the computed maxima:

    eps_n = 2 eps_(n-1) + 2^-59 (M_(n-1) + eps_(n-1)) + g/(1-g) M_n,  g = 31 u/(1 - 31 u), u = 2^-53,

where 2 bounds the one-parity operator, 2^-59 = 3 * sum_{c > 60, one parity} 2^-c,
and g covers one product and at most 30 additions per cell.  J_n is then
bracketed from (r_n +- eps_n)^2/(r_(n-1) -+ eps_(n-1)), with every
elementwise operation inflated by 2^-50 and every partial sum by 2^-40.
"""

import math

import numpy as np

LEVELS = 17
CUT = 60
U = 2.0**-53
GAMMA = 31 * U / (1 - 31 * U)
TABLE = {3: 9, 4: 12, 5: 16, 6: 20, 7: 24, 8: 29, 9: 34, 10: 40, 11: 46, 12: 53, 13: 61, 14: 69, 15: 79, 16: 89, 17: 100}
KERNEL = {3: (1572495238309246, 7599824371187712), 4: (3550821385122489, 22799473113563136),
          5: (8277615440901256, 68398419340689408), 6: (20036572325923895, 205195258022068224),
          7: (49487298073040776, 615585774066204672), 8: (124707082654938696, 1846757322198614016),
          9: (318036279911380156, 5540271966595842048), 10: (820111763609092131, 16620815899787526144),
          11: (2129014714554585924, 49862447699362578432), 12: (5561627158041583320, 149587343098087735296),
          13: (14598342848427841193, 448762029294263205888), 14: (38496256609490621131, 1346286087882789617664),
          15: (101923101138673044162, 4038858263648368852992), 16: (270804108711791536535, 12116574790945106558976),
          17: (721826295116164556505, 36349724372835319676928)}
CHUNK = 1 << 22
UP, DOWN = 1 + 2.0**-50, 1 - 2.0**-50

previous = np.ones(1)
eps_previous = 0.0
max_previous = 1.0
results = {}
failures = []
for n in range(1, LEVELS + 1):
    modulus = 3**n
    coarse = 3**(n - 1)
    current = np.zeros(modulus)
    for c in range(1, CUT + 1):
        y0 = 1 if c % 2 == 0 else 2
        A = pow(2, c, coarse) if coarse > 1 else 0
        B = ((pow(2, c, modulus) * y0 % modulus - 1) // 3) % coarse if coarse > 1 else 0
        weight = 3.0 * 2.0**-c
        view = current[y0::3]
        for start in range(0, coarse, CHUNK):
            k = np.arange(start, min(coarse, start + CHUNK), dtype=np.int64)
            view[start:start + k.size] += weight * previous[(A * k + B) % coarse]
    maximum = float(current.max())
    eps = 2 * eps_previous + 2.0**-59 * (max_previous + eps_previous) + GAMMA / (1 - GAMMA) * maximum
    eps *= UP
    upper_parts, lower_parts = [], []
    least_denominator = math.inf
    for start in range(0, modulus, CHUNK):
        y = np.arange(start, min(modulus, start + CHUNK), dtype=np.int64)
        if n >= 2:
            y = y[y % 3 != 0]          # nonunit parents carry exactly zero mass for n >= 2
        fine = current[y]
        parent = previous[y % coarse]
        denominator_low = (parent - eps_previous) * DOWN
        least_denominator = min(least_denominator, float(denominator_low.min()))
        upper_parts.append(float(np.sum(((fine + eps) * UP)**2 * UP / denominator_low * UP)) * (1 + 2.0**-40))
        fine_low = np.maximum(fine - eps, 0.0) * DOWN
        lower_parts.append(float(np.sum(fine_low**2 * DOWN / ((parent + eps_previous) * UP) * DOWN)) * (1 - 2.0**-40))
    if least_denominator <= 0:
        failures.append(f'level {n}: a parent density is not separated from zero')
    upper = math.fsum(upper_parts) * (1 + 2.0**-40) / modulus - 1
    lower = math.fsum(lower_parts) * (1 - 2.0**-40) / modulus - 1
    results[n] = (lower, upper)
    line = f'level {n:2d}: J in [{lower:.12f}, {upper:.12f}]  eps {eps:.2e}  max rho {maximum:.4f}'
    if n in TABLE:
        bound = 2 / TABLE[n]
        kernel = KERNEL[n][0] / KERNEL[n][1]
        line += f'  2/p = {bound:.6f}  kernel upper {kernel:.12f}'
        if not upper < bound:
            failures.append(f'level {n}: J upper bound {upper} is not below 2/{TABLE[n]}')
        if not kernel >= lower:
            failures.append(f'level {n}: kernel upper bound {kernel} is below this lower bound {lower}')
    print(line, flush=True)
    previous, eps_previous, max_previous = current, eps, maximum

print('ok    J_h < 2/p_h for 3 <= h <= 17, and every kernel upper bound is at least this lower bound'
      if not failures else 'FAIL  ' + '; '.join(failures))
raise SystemExit(1 if failures else 0)
```

Command: `nice -n 19 <checkout>/.venv/bin/python -I digit_information_float.py` (about 27 s). Output (exit 0):

```
level  1: J in [0.666666666664, 0.666666666670]  eps 6.89e-15  max rho 2.0000
level  2: J in [0.285714285712, 0.285714285717]  eps 2.46e-14  max rho 3.1429
level  3: J in [0.206912049736, 0.206912049741]  eps 6.57e-14  max rho 4.7966  2/p = 0.222222  kernel upper 0.206912049740
level  4: J in [0.155741379078, 0.155741379083]  eps 1.56e-13  max rho 7.2685  2/p = 0.166667  kernel upper 0.155741379085
level  5: J in [0.121020566263, 0.121020566268]  eps 3.51e-13  max rho 10.9778  2/p = 0.125000  kernel upper 0.121020566275
level  6: J in [0.097646371142, 0.097646371148]  eps 7.58e-13  max rho 16.5270  2/p = 0.100000  kernel upper 0.097646371164
level  7: J in [0.080390581022, 0.080390581032]  eps 1.60e-12  max rho 24.8486  2/p = 0.083333  kernel upper 0.080390581066
level  8: J in [0.067527596072, 0.067527596087]  eps 3.33e-12  max rho 37.3348  2/p = 0.068966  kernel upper 0.067527596158
level  9: J in [0.057404452504, 0.057404452531]  eps 6.86e-12  max rho 56.0761  2/p = 0.058824  kernel upper 0.057404452675
level 10: J in [0.049342448825, 0.049342448875]  eps 1.40e-11  max rho 84.1769  2/p = 0.050000  kernel upper 0.049342449165
level 11: J in [0.042697757108, 0.042697757207]  eps 2.84e-11  max rho 126.3394  2/p = 0.043478  kernel upper 0.042697757787
level 12: J in [0.037179796363, 0.037179796559]  eps 5.75e-11  max rho 189.5936  2/p = 0.037736  kernel upper 0.037179797721
level 13: J in [0.032530251394, 0.032530251785]  eps 1.16e-10  max rho 284.4640  2/p = 0.032787  kernel upper 0.032530254111
level 14: J in [0.028594404739, 0.028594405523]  eps 2.34e-10  max rho 426.7554  2/p = 0.028986  kernel upper 0.028594410175
level 15: J in [0.025235611296, 0.025235612867]  eps 4.69e-10  max rho 640.1920  2/p = 0.025316  kernel upper 0.025235622170
level 16: J in [0.022349867831, 0.022349870980]  eps 9.42e-10  max rho 960.3429  2/p = 0.022472  kernel upper 0.022349889584
level 17: J in [0.019857776804, 0.019857783114]  eps 1.89e-09  max rho 1440.5727  2/p = 0.020000  kernel upper 0.019857820316
ok    J_h < 2/p_h for 3 <= h <= 17, and every kernel upper bound is at least this lower bound
```

**How rigorous this is.**

- The brackets are rigorous under IEEE-754 round-to-nearest double arithmetic, with the error model stated in the docstring.
- The last comparisons with 2/p_h and with the kernel fractions use rounded double constants.
- The smallest margin is 8.1·10^−5 at h = 15, which is about 10^11 times larger than that rounding.

### Program 6: `startup_profile.py`

```python
"""Independent re-implementation, from the page text, of the information profile of Sections 5-6 and of (37).

Reviewer's own program; it imports nothing from the frozen evidence.

The profile follows the rule stated in Section 5 ("The finite harmonic
profile") with the rows (13)-(15) of Section 5 and (18)-(20) of Section 6.
The startup sum (37) follows Section 8.1-8.3.  Rounding differs from the
frozen certificate: information tails are rounded up at 2^-400, square roots
up (and, for the diagnostic bracket, down) at 2^-100.

Variants (first argument):
  spec          the page's rule: kernel bootstrap for 3 <= h <= 17, old row and shifts s = 0..8;
  no-bootstrap  the same without the kernel values for 3 <= h <= 17 (J_1, J_2 kept);
  bootstrap-K   the same with the kernel values only for 3 <= h <= K;
  old-row       Section 5's row only (no continuous reference).
"""

import sys
from bisect import bisect_right
from fractions import Fraction as F
from math import isqrt

VARIANT = sys.argv[1] if len(sys.argv) > 1 else 'spec'
assert VARIANT in ('spec', 'no-bootstrap', 'old-row') or VARIANT.startswith('bootstrap-')

HORIZON = 1 << 30
COEFFICIENT = 6 * (1 << 96)
KERNEL_RECORD = {   # the frozen kernel's printed upper bounds J_h <= num/den, levels 3..17
    3: (1572495238309246, 7599824371187712), 4: (3550821385122489, 22799473113563136),
    5: (8277615440901256, 68398419340689408), 6: (20036572325923895, 205195258022068224),
    7: (49487298073040776, 615585774066204672), 8: (124707082654938696, 1846757322198614016),
    9: (318036279911380156, 5540271966595842048), 10: (820111763609092131, 16620815899787526144),
    11: (2129014714554585924, 49862447699362578432), 12: (5561627158041583320, 149587343098087735296),
    13: (14598342848427841193, 448762029294263205888), 14: (38496256609490621131, 1346286087882789617664),
    15: (101923101138673044162, 4038858263648368852992), 16: (270804108711791536535, 12116574790945106558976),
    17: (721826295116164556505, 36349724372835319676928),
}
PAGE_TABLE = {3: 9, 4: 12, 5: 16, 6: 20, 7: 24, 8: 29, 9: 34, 10: 40, 11: 46, 12: 53, 13: 61, 14: 69, 15: 79,
              16: 89, 17: 100}
assert all(PAGE_TABLE[h] * num < 2 * den for h, (num, den) in KERNEL_RECORD.items()), 'page table vs kernel record'
if VARIANT == 'no-bootstrap':
    BOOTSTRAP = {}
elif VARIANT.startswith('bootstrap-'):
    BOOTSTRAP = {h: p for h, p in PAGE_TABLE.items() if h <= int(VARIANT.split('-')[1])}
else:
    BOOTSTRAP = PAGE_TABLE


def ceil_log2(h):
    return (h - 1).bit_length()


def row_value(r, m, S, numerator, denominator, z):
    """floor(S / B) for B = numerator/denominator + 2^-b min(m, 1 + 80000 r/(317 z))."""
    b = min(128, z * z // (112000 * r))
    tail = F(317 * z + 80000 * r, 317 * z)
    if tail > m:
        tail = F(m)
    B = F(numerator, denominator) + tail / (1 << b)
    return (S / B).__floor__()


# ------------------------------------------------------------- the profile
starts, values = [1, 2], [3, 7]          # J_1 <= 2/3, J_2 <= 2/7
before = [0, 3]                          # before[i] = sum of p(s) over s < starts[i]
rows = 0
largest = (F(0), None)
h = 3
while h < HORIZON:
    c = ceil_log2(h)
    best = max(values[-1], BOOTSTRAP.get(h, 0))
    for a in range(793, 901):
        r = a * h // 1000
        if r <= 0:
            continue
        assert 10 * r <= 9 * h
        m = h - r
        i = bisect_right(starts, m) - 1
        S = before[i] + (m - starts[i] + 1) * values[i]       # S = 2 sum_{s<=m} 1/U_s
        candidates = [(7 * c + 128, 18, 400 * r - 317 * h)]   # Section 5, (15)
        if VARIANT != 'old-row':
            for s in range(9):
                if (1 << r) >= 3**s:                          # hypothesis 2^r >= 3^s of Proposition 6.2
                    p3 = 3**s
                    candidates.append(((350 * c + 4739) * 19 * p3 + 12000, 900 * 19 * p3, 400 * r - 317 * (h + s)))
        for numerator, denominator, z in candidates:
            if z <= 0:
                continue
            rows += 1
            best = max(best, row_value(r, m, S, numerator, denominator, z))
    before.append(before[-1] + (h - starts[-1]) * values[-1])
    starts.append(h)
    values.append(best)
    following = min(HORIZON, -(-101 * h // 100))
    ratio = F(2 * following**7, best * COEFFICIENT)
    if ratio > largest[0]:
        largest = (ratio, (h, following))
    h = following
assert F(2, 3) * 2**7 < COEFFICIENT and F(2, 7) * 3**7 < COEFFICIENT

print(f'variant {VARIANT}: {len(starts) - 2} bins from h = 3, {rows} row computations,'
      f' largest ratio to 6*2^96 {float(largest[0]):.9f} in {largest[1]}')
# The induction beyond 2^30 is independent of the coefficient, so an envelope that fails at 6*2^96
# is replaced by the smallest integer multiple of 2^96 that it does satisfy.
multiple = 1 if largest[0] < 1 else (largest[0] * 6).__floor__() + 1
envelope_ok = largest[0] < 1
print(f'envelope J_h <= 6*2^96 h^-7 below 2^30: {envelope_ok}; tail coefficient used: {multiple}*2^96 m^-6'
      if not envelope_ok else 'envelope J_h <= 6*2^96 h^-7 below 2^30: True')

# ------------------------------------------------------------- the startup sum (37)
E_BITS = 400
tail_from_horizon = -(-(multiple << 96 << E_BITS) // (HORIZON - 1)**6)
suffix = [0] * (len(starts) + 1)          # suffix[i]: sum over bins i.. of their full length times 2/p, scaled
suffix[-1] = tail_from_horizon
for i in range(len(starts) - 1, -1, -1):
    end = starts[i + 1] if i + 1 < len(starts) else HORIZON
    suffix[i] = suffix[i + 1] + -(-(2 * (end - starts[i]) << E_BITS) // values[i])


def information_tail(m):
    """Upper bound on E(m) = sum_{s >= m+1} J_s, scaled by 2^E_BITS."""
    if m + 1 >= HORIZON:
        return -(-(multiple << 96 << E_BITS) // m**6)
    i = bisect_right(starts, m + 1) - 1
    end = starts[i + 1] if i + 1 < len(starts) else HORIZON
    return suffix[i + 1] + -(-(2 * (end - m - 1) << E_BITS) // values[i])


def width(z):
    n = 16 * z * ceil_log2(z)
    root = isqrt(n)
    return root + (root * root < n)


def rejection(z):
    return F(2, 1 << (40 * ceil_log2(z) // 21))


ROOT_BITS = 100


def sqrt_bracket(x):
    """Floor and ceiling of sqrt(x) at 2^-ROOT_BITS for a nonnegative Fraction x."""
    scaled = x * (1 << (2 * ROOT_BITS))
    low = isqrt(scaled.numerator // scaled.denominator)
    high_square = -(-scaled.numerator // scaled.denominator)
    high = isqrt(high_square)
    high += high * high < high_square
    return F(low, 1 << ROOT_BITS), F(high, 1 << ROOT_BITS)


D = 385000
P = 33 * D // 4
delta, S_j, V_j = D, P, width(P)
mixing = [F(0), F(0)]
reject = [F(0), F(0)]
least_gate = None
for j in range(320):
    following = delta + -(-delta // 10)
    gate = F(83, 200) * S_j - V_j - F(317, 200) * (delta + following)
    least_gate = gate if least_gate is None else min(least_gate, gate)
    H_j = F(97, 128) * (2 * V_j + 1)
    lo, hi = sqrt_bracket(H_j * F(information_tail(delta), 1 << E_BITS))
    mixing[0] += lo
    mixing[1] += hi
    lo, hi = sqrt_bracket(H_j * rejection(delta))
    reject[0] += lo
    reject[1] += hi
    S_j += delta
    V_j += width(delta)
    delta = following

# The late tail of Section 8.3 for j >= 320, recomputed: first terms 2 j^(1/4) h^(-11j/4) and
# 2^-8 j^(1/4) h^(-7j/10) at j = 320 with j^(1/4) < 43/10, geometric ratios 4/5 and 19/20.
growth = F(11, 10)
assert F(43, 10)**4 > 320
assert F(97, 128) * (2 * 34001 + 1) < 2**16
assert V_j**2 <= 34001**2 * 320 * growth**320 and S_j >= F(999, 100) * delta and 10 * V_j <= delta
assert F(321, 320) < F(4, 5)**4 * growth**11 and F(321, 320)**5 < F(19, 20)**20 * growth**14   # ratios, all j >= 320
assert D**6 > 2**110 and D**19 > 2**340
late = 5 * 2 * multiple * F(43, 10) * growth**-880 + 20 * F(1, 256) * F(43, 10) * growth**-224
total_upper = mixing[1] + reject[1] + late
print(f'least packing gate for j < 320: {least_gate} = {float(least_gate)}')
print(f'mixing sum in [{float(mixing[0]):.15f}, {float(mixing[1]):.15f}]')
print(f'rejection sum in [{float(reject[0]):.15f}, {float(reject[1]):.15f}]')
print(f'late tail (j >= 320) at most {float(late):.3e}')
print(f'(37) total at most {float(total_upper):.15f}; margin below 13/10: {float(F(13, 10) - total_upper):.6f}')
initial = F(580942593925936926324790140478170, 1 << 108) - F(1, 1 << 18)
print(f'root floor 4/3 - 13/10 = {float(F(4, 3) - F(13, 10)):.6f}; initial mean {float(initial):.10f} vs (4/3)^2 = {16 / 9:.10f}')
if VARIANT == 'spec':
    page_mix, page_rej = F('1.263877624803113'), F('0.035401088729648')
    print('page decimal for mixing is an upper bound of the bracket:', page_mix >= mixing[1],
          '| lies inside the bracket rounded to 15 places:', abs(float(page_mix - mixing[0])) < 1e-15)
    print('page decimal for rejection is an upper bound of the bracket:', page_rej >= reject[1])
verdict = total_upper < F(13, 10) and least_gate > 8 and (envelope_ok or VARIANT != 'spec')
print(('ok    ' if verdict else 'FAIL  ') + f'variant {VARIANT}: gate > 8 for j < 320 and (37) < 13/10'
      + ('' if envelope_ok else f' (with the weaker envelope {multiple}*2^96 m^-6 beyond 2^30)'))
raise SystemExit(0 if verdict else 1)
```

**Main run.** Command: `nice -n 19 <checkout>/.venv/bin/python -I startup_profile.py spec` (about 90 s). The verdict relies on this output (exit 0):

```
variant spec: 1683 bins from h = 3, 1729349 row computations, largest ratio to 6*2^96 0.676168772 in (13333993, 13467333)
envelope J_h <= 6*2^96 h^-7 below 2^30: True
least packing gate for j < 320: 12933/4 = 3233.25
mixing sum in [1.263877624803113, 1.263877624803113]
rejection sum in [0.035401088729647, 0.035401088729647]
late tail (j >= 320) at most 1.796e-10
(37) total at most 1.299278713712356; margin below 13/10: 0.000721
root floor 4/3 - 13/10 = 0.033333...; initial mean 1.7901637655 vs (4/3)^2 = 1.7777777778
page decimal for mixing is an upper bound of the bracket: True | lies inside the bracket rounded to 15 places: True
page decimal for rejection is an upper bound of the bracket: True
ok    variant spec: gate > 8 for j < 320 and (37) < 13/10
```

**Sensitivity runs.** These are the witnesses for F2, from the same program. Each is expected to fail.

`startup_profile.py bootstrap-16` (exit 1):

```
variant bootstrap-16: 1683 bins from h = 3, 1729349 row computations, largest ratio to 6*2^96 0.747728881 in (13333993, 13467333)
envelope J_h <= 6*2^96 h^-7 below 2^30: True
least packing gate for j < 320: 12933/4 = 3233.25
mixing sum in [1.329431470324349, 1.329431470324349]
rejection sum in [0.035401088729647, 0.035401088729647]
late tail (j >= 320) at most 1.796e-10
(37) total at most 1.364832559233593; margin below 13/10: -0.064833
root floor 4/3 - 13/10 = 0.033333...; initial mean 1.7901637655 vs (4/3)^2 = 1.7777777778
FAIL  variant bootstrap-16: gate > 8 for j < 320 and (37) < 13/10
```

`startup_profile.py old-row` (exit 1). It also reproduces Section 5's own figures: 179748 rows, and largest ratio 1.621057430/2 = 0.8105287 against 6·2^97 in [16930649, 17099956).

```
variant old-row: 1683 bins from h = 3, 179748 row computations, largest ratio to 6*2^96 1.621057430 in (16930649, 17099956)
envelope J_h <= 6*2^96 h^-7 below 2^30: False; tail coefficient used: 10*2^96 m^-6
least packing gate for j < 320: 12933/4 = 3233.25
mixing sum in [1.766944788768958, 1.766944788768958]
rejection sum in [0.035401088729647, 0.035401088729647]
late tail (j >= 320) at most 1.796e-10
(37) total at most 1.802345877678202; margin below 13/10: -0.502346
root floor 4/3 - 13/10 = 0.033333...; initial mean 1.7901637655 vs (4/3)^2 = 1.7777777778
FAIL  variant old-row: gate > 8 for j < 320 and (37) < 13/10 (with the weaker envelope 10*2^96 m^-6 beyond 2^30)
```

## Verdict

**refutation-failed.**

The claimed proof survives every attack commissioned here. This verdict holds on the reading that L13549 holds as stated; its clause (a) is the one consumed premise, used only at (84). The claim is conditional on Vandehey's Theorem 5.1, as the statement says.

Four points qualify it:

- **Part (e).** Under the standing supplied at filing, L13549 is tier 0, so part (e) fails. Under the pending reading, with L13549 at tier ≥ 1, part (e) is satisfied. The grader decides which reading applies.
- **No defect in the claim's proof.** None of the findings F1–F9 is one. F3 is a subject-boundary defect of the evidence folder, disclosed as the assignment requires.
- **Load-bearing finite inputs.** The cylinder floor, and with it the constant Δ, rests on finite inputs with thin margins:
  - all fifteen kernel bounds J_h < 2/p_h;
  - the Section 6 profile;
  - η₂₂;
  - the sum (37).

  Each was reproduced here by a structurally different route.

- **No finite computation can refute this statement.** It concerns a lower limit, and the floor applies only once n ≳ K².
