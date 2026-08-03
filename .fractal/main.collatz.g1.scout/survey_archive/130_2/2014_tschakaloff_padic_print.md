# Survey 20.14 / angle 1 — tschakaloff_padic_print: the Tschakaloff-series shelf in p-adic fields

Tier-0 lead language throughout. Retrieval only: primary-source FACTS (statements, hypotheses,
places, exponents, applicability), no verification, no proofs of record, no tier assertions.
Provenance is marked per print: **PRIMARY-READ** = I read the cited pages of the actual paper
(arXiv/Numdam/IMPAN/Wayback-archived publisher PDF) during this survey; **SECONDARY** = zbMATH
Open review, survey article, or another primary-read paper's characterization; **UNVERIFIED-IMPORT**
= citation I could not open; existence attested only by the named secondary carrier.

## 0. The exact target and the normalization dictionary

Corpus target (audited against verbatim): q = 2/3, z = 2·q^{d0} (d0 ≥ 1 integer), working place
p = 2, additive valuation v₂ with v₂(2) = 1, equivalently |2|₂ = 1/2. Series

  Θ_q(z) = Σ_{i≥0} q^{i(i−1)/2} z^i ,  |q|₂ = |2/3|₂ = 1/2 < 1 ⟹ 2-adic convergence for v₂(z) ≥ 0.

Term exponents: v₂(q^{i(i−1)/2} z^i) = i(i−1)/2·v₂(q) + i·v₂(z) = i(i−1)/2 + i(1+d0) for
z = 2q^{d0} (v₂(q)=1, v₂(z)=1+d0). Transparency flag: the tasking states the ladder as
D_i = i·d0 + i(i−1)/2; my transcription of the same object is D_i = i·(d0+1) + i(i−1)/2, i.e. the
two agree iff the tasking's d0 denotes v₂(z). Either way the ray is EXACTLY linear-plus-triangular
with integer slope ≥ 2 and no correction terms; every applicability audit below uses only this
exact-ladder fact and v₂(q) = 1, so the offset convention does not affect any verdict.

Exclusion target: ν = −(1 + Θ_q(2q^{d0}))/2 ∉ Z_{≥0}. Excluding nonnegative integers suffices;
irrationality of Θ_q(2q^{d0}) over Q inside Q₂ is stronger and also suffices (ν ∈ Z_{≥0} ⟺
Θ = −1−2ν ∈ Q).

Normalization dictionary (used constantly; the shelf uses three conventions):
- Corpus: Θ_q(z) = Σ q^{i(i−1)/2} z^i, |q|_v < 1. Functional equation Θ_q(z) = 1 + z·Θ_q(qz).
- Väänänen–Wallisser 1991: f(z) = Σ_{n≥0} q^{binom(n,2)} z^n with q = s/r ∈ Q, (s,r)=1, |q|_p < 1.
  IDENTICAL to Θ_q (binom(n,2) = n(n−1)/2). Target instance: s = 2, r = 3, p = 2 | s.
- "|q|>1 school" (Tschakaloff/Zudilin/Rochev/Leinonen/Väänänen–Zudilin): T_q(z) = Σ_{n≥0} z^n q^{−n(n+1)/2},
  |q| > 1 at the working place. Identity: Θ_{q}(z) = T_{1/q}(z/q), i.e. Θ_{2/3}(2q^{d0}) = T_{3/2}(2·(2/3)^{d0−1}).
  Target instance in this convention: q_lit = 3/2 with |3/2|₂ = 2 > 1.
- Height/size parameter (the decisive quantity at all modern prints): with H(2/3) = H(3/2) = 3,
    λ := log H(q) / log(1/|q|₂) = log 3 / log 2 = log₂3 = 1.5849625…,
    1/λ = log 2/log 3 = 0.6309298… = the naive-approximant boundary exponent of the tasking,
  and in the Väänänen–Wallisser γ-convention γ := 1 − 1/λ = 0.3690702… .
  Golden constants: φ = (1+√5)/2 = 1.6180340…, 1/φ = (√5−1)/2 = 0.6180340…, (3−√5)/2 = 0.3819660… .
  The window arithmetic that decides every audit below:
    λ(target) = 1.5849625 < φ = 1.6180340   (margin 0.0330715 in λ; 0.0128958 in γ).

Sign-site doctrine for the whole genre (answer to the standing objection, print-by-print below):
in every Padé/Siegel two-form print on this shelf the object controlled is a linear form
H₀·1 + Σ H_j·f(γ_j); the q-difference INHOMOGENEITY (the corpus telescope constant, the leading
"1 +" of 1 + Θ_q, equivalently the inhomogeneous term of Θ(z) = 1 + zΘ(qz), of Duverney's
qx f(x) = f(qx) − 1, of AMV's b̄(z), of Leinonen's Q(z)) is seen by the print's arithmetic in the
RATIONAL-INTEGER COORDINATE H₀ of the linear form — concretely, the i = 0 rung of the exact ladder
(the term q^0 z^0 = 1, the unique v₂ = 0 rung). Consuming the exclusion instantiates H₀ = 1 + 2ν,
H₁ = 1. The q-factorial carriers 3^i − 2^i (2-adic units, as the objection states) enter only inside
homogenized Gaussian binomials, which are integers (Stihl's Hilfssatz 4, used verbatim in
Väänänen–Wallisser: r^{ν(l−ν)}·[l ν]_q ∈ Z); they cancel out of the final integer forms and never
carry v₂. No print below needs a v₂(x+1) site; the v₂ mass rides the s-power ladder alone.

---

## 1. LOCATED PRINTS

### P1 (CONSUMABLE — the print of record for this angle).
**K. Väänänen, R. Wallisser, "A linear independence measure for certain p-adic numbers",
J. Number Theory 39 (1991), no. 2, 225–236.** DOI 10.1016/0022-314X(91)90045-D. Zbl 0747.11030
(review by P. Philippon). Communicated by W. Schmidt; dedicated to the memory of Theodor Schneider.
**PRIMARY-READ (all 12 pages, via the Internet-Archive-preserved Elsevier open-archive PDF).**

Valuation normalization (paper's own, §2): | | = usual archimedean absolute value; | |_p on Q_p
normalized by |p|_p = p^{−1}. Same as the corpus normalization.

TRANSCRIPTION (from pp. 226–227; notation as printed, binom(n,2) = n(n−1)/2):
Standing hypotheses: q = s/r ∈ Q, (s, r) = 1, r > 0, |s| > 1; p a prime factor of s; then
|q|_p < 1 and f(z) = Σ_{n=0}^∞ q^{binom(n,2)} z^n converges for all z ∈ Q_p.

> THEOREM 1. Let γ₁, …, γ_D denote non-zero rational numbers such that γ_i/γ_j ≠ q^n for all
> i ≠ j, n ∈ Z. Suppose that
>   γ = 1 + (log |s|_p)/log max{|s|, r} < Γ = Γ(D) = (2D + 1 − (1 + 4D²)^{1/2})/(2D).   (2)
> If ε > 0 is given, then there exists a positive constant C, depending on q, p, D, γ₁, …, γ_D
> and ε, such that for any rational integers H₀, H₁, …, H_D, not all zero, we have
>   | H₀ + Σ_{j=1}^D H_j f(γ_j) |_p > C·H^{−θ−ε},
> where H = max{|H₀|, |H₁|, …, |H_D|}, and
>   θ = θ(γ, D) = 1 + (2D − 1 + (1+4D²)^{1/2}) / (2 − γ(2D + 1 + (1+4D²)^{1/2})).

> COROLLARY (case q = p^m): for g(z) = Σ p^{an²+bn+c} z^n (a,b,c ∈ Z, a > 0), same conclusion
> with θ = (2D+1+(1+4D²)^{1/2})/2, under γ_i/γ_j ≠ p^{2an}.

> THEOREM 2. Let γ₁, …, γ_D be as in Theorem 1. Suppose that 1 − (log|s|)/log max{|s|, r} < Γ.
> If H₀, …, H_D are rational integers, not all zero, then H₀ + H₁ f_p(γ₁) + … + H_D f_p(γ_D) = 0
> cannot hold for ALL p | s. (f_p(γ_i) = the value in Q_p.)

Proof mechanics (read; load-bearing for the audit): Padé approximation polynomials of the second
kind taken from Th. Stihl [Math. Ann. 268 (1984), Satz 4, specialized there to P(x) = x, Q(x) ≡ 1];
own non-vanishing determinant Δ_{l,λ} (their Lemma 3, different from Stihl's choice); common
denominator Ω_{l,λ} = s^{e(l,λ)}·(b₁…b_D)^{(D+1)l+λ−1} where γ_i = a_i/b_i and
e(l,λ) = ⌊(l²(D²+D) + λ(2Dl+λ))/2⌋, making Ω A(1), Ω B(1) rational integers of controlled height
≤ c₁^{l+λ} h^{e(l,λ)}, h = h(q) = max{|s|, r} (Lemma 2; integrality via Stihl's Hilfssatz 4:
r^{ν(l−ν)}[l ν]_q ∈ Z — this is where the 3^i−2^i carriers cancel); p-adic smallness of the
remainders |Ω R(1)|_p ≤ c₆^{l+λ}|s|_p^{e(l,λ)+(l²+2lλ)/2} (Lemma 4, valid for p | s); then the
rational-integer pivot Y ≠ 0 and the product formula 1 ≤ |Y|·|Y|_p close the estimate; the golden
tuning λ = ⌊βl⌋ with β = (−1+(1+4D²)^{1/2})/2 (= 1/φ at D = 1) gives Γ(D).

APPLICABILITY AUDIT at the exact target (q = 2/3, z = 2q^{d0}, place 2):
- Standing hypotheses: q = s/r = 2/3, s = 2, r = 3, (2,3) = 1, r > 0, |s| = 2 > 1, p = 2 | s. ALL MET.
- Series: f = Θ_q verbatim (exponent n(n−1)/2, coefficients 1). Ladder-exactness fence term (a):
  MET EXACTLY — the print's object IS the exact linear-plus-triangular-ladder value at a fixed
  rational point; no truncation, no window, no correction terms; z enters only as "non-zero rational".
- D = 1 instance per d0: γ₁ = 2q^{d0} = 2^{d0+1}/3^{d0} ∈ Q^×. The non-resonance condition
  γ_i/γ_j ∉ q^Z is VACUOUS at D = 1. Note: the corpus ray points {2q^{d0}}_{d0≥1} all lie in ONE
  class of Q^×/q^Z, so D ≥ 2 simultaneous instances on the ray are excluded by hypothesis — and
  also by the threshold (Γ(2) = (5−√17)/4 = 0.2192 < γ). Single-value invocations per d0 are the
  correct consumption; that is all the exclusion needs.
- Condition (2): γ = 1 + log|2|₂/log max{2,3} = 1 − log2/log3 = 0.3690702 < Γ(1) = (3−√5)/2
  = 0.3819660. HOLDS, with margin Γ − γ = 0.0128958. Equivalently λ = log₂3 < φ. Note the condition
  depends on q ONLY — it is identical for every d0 ≥ 1: the exclusion is delivered for ALL depths,
  in particular along depths TENDING to infinity (do-not-weaken fence: no H2-overlap flag needed;
  the statement is ∀d0, not merely unbounded-∃).
- Conclusion at the target: for every d0 ≥ 1 and all (H₀,H₁) ∈ Z²\{0}:
    |H₀ + H₁·Θ_{2/3}(2q^{d0})|₂ > C(d0, ε)·max(|H₀|,|H₁|)^{−θ−ε},
  with θ = θ(γ,1) = 1 + (1+√5)/(2 − γ(3+√5)) = 1 + 0.6180340/0.0128958 ≈ 48.93 (my numerical
  evaluation of the printed formula at γ = 0.3690702). Hence Θ_{2/3}(2q^{d0}) ∉ Q, hence
  **ν = −(1+Θ)/2 ∉ Q ⊇ Z_{≥0}: the exclusion target is delivered outright**, and quantitatively
    |1 + 2ν + Θ|₂ > C·(1+2ν)^{−θ−ε}  for all ν ∈ Z_{≥0},
  i.e. v₂(1 + 2ν + Θ) ≤ (θ+ε)·log₂(1+2ν) + O_{d0,ε}(1) — a NON-POINTWISE clearance budget,
  uniform over the whole integer family ν (break_ledger_rate fence: this print injects arithmetic
  content — a global product-formula cofactor law 1 ≤ |Y|·|Y|₂ over all places — and outputs a
  clearance budget, not per-hop accounting; it is not pre-killed).
- Strength vs the bar: the print applies precisely because the naive boundary exponent
  1/λ = 0.6309298 exceeds 1/φ = 0.6180340; the golden-weighted Padé forms (β = 1/φ) beat the naive
  approximants exactly on this margin. The resulting measure exponent θ ≈ 48.93 is weak AS A
  MEASURE but the exclusion needs only irrationality; the measure is a bonus budget.
- Sign-site (fence term (b), the absent-+1 objection): answered concretely. The +1 of 1 + Θ_q is
  consumed as part of the integer coordinate H₀ (H₀ = 1 + 2ν, H₁ = 1); inside the print it is the
  n = 0 rung of the exact ladder — the unique v₂ = 0 term — which sits in the constant coefficient
  of the Padé linear form B_{l,λ,t}(1). The carriers 3^i − 2^i appear only inside q-binomials and
  are homogenized to integers by r-powers (Hilfssatz 4 route), contributing no v₂. The print's
  2-adic mass lives on s-powers exactly as the corpus ladder does. No v₂(x+1) site is needed
  anywhere.
- Quantifier shape: fixed q; fixed γ₁ (i.e. fixed d0); ∀(H₀,H₁). The constant C is per-d0
  (C depends on γ₁); the print asserts no uniformity in d0. For the bare exclusion ν(d0) ∉ Z_{≥0}
  none is needed.
- cut_criterion_wall: this is a two-form Padé/Siegel-type 2-adic construction — NOT walled; both
  qdifference_window_correction fence terms reported above (ladder-exactness: met exactly;
  +1 site: H₀-coordinate / i = 0 rung).

PRICED BRIDGE OBLIGATION (what must be proved corpus-side to consume P1):
1. The cylinder identity bridge (claim L601 shape): prove that on the stated stratum the
   realization equation is exactly 1 + 2M + Θ_{2/3}(2q^{d0}) = 0 with M ∈ Z_{≥0} (equivalently
   ν(w) = −S_∞ matching ν = −(1+Θ)/2). This is the entire mathematical price: P1 then kills the
   integer completion on the stratum verbatim. Price class: corpus-internal identity work already
   scoped by L527/doors/digit_forcing; no new analytic number theory needed.
2. Exactness of the ray: verify the door's ray really is z = 2q^{d0} with d0 ≥ 1 integer (any
   nonzero rational z works for P1, so drift in the linear offset is harmless as long as z stays
   a fixed rational per stratum).
3. If the door's bar needs d0-UNIFORM effectivity (a single constant across depths), that is NOT
   in the print: either re-run the print's proof tracking the γ₁-dependence of C (the proof is
   effective; C traces through c₁…c₁₈ and h(γ₁) = max(2^{d0+1}, 3^{d0}) enters polynomially in the
   Ω-denominator (b₁)^{(D+1)l+λ−1} = 3^{d0·((D+1)l+λ−1)} — a finite, bookkeepable re-derivation),
   or consume only the per-stratum qualitative exclusion. Price class: one technical lemma of
   re-derivation, no new ideas.
4. Corpus law: cite as external print; the consuming claim still needs its own evidence/main.py
   gate. No tier is asserted here.

Door-consumption verdict (L527/doors/digit_forcing, live shape (i) = 2-adic finiteness principle
on the explicit lacunary series; bar = force unbounded ν(w) digit support on a stated sub-critical
sub-class, slope 1/4 vs critical ≈ 0.585): P1 serves the bar as the arithmetic input on the
exactly-linear ray family: it excludes ν ∈ Z_{≥0} (indeed ν ∈ Q) per stratum d0, for every d0 —
realization dies on the stratum. P1 is slope-agnostic: whether the covered ray family sits inside
the stated sub-critical class (slope 1/4) is a corpus-side classification obligation, part of
bridge item 1. The automatic-slice fence is respected: P1 is a foreign-method beachhead (Padé/
Siegel 2-adic), consumed through the door, never the kill alone.

### P2 (the corpus "AMV" primary source, retrieved; window MISSES the target — documented).
**M. Amou, T. Matala-aho, K. Väänänen, "On Siegel–Shidlovskii's theory for q-difference
equations", Acta Arith. 127 (2007), no. 4, 309–335.** DOI 10.4064/aa127-4-2.
**PRIMARY-READ (pp. 309–314 and 318–323, IMPAN PDF).** This is the reference the 2009 Väänänen
RIMS survey cites as [AMV]; to the extent the corpus AMV primary-source debt D2/D3 names this
paper, the primary statement is now on file (this report); the debt-retirement call is the
captain's, not mine.

Content map: Part 1 (Sections 1–4): q-analogues of Shidlovskii's lemma (Theorem 2.1: for
J(ȳ) = 𝒫ȳ, J(a) := a(qz), 𝒫 ∈ GL(m, K(z)), iterated linear forms L_{i+1} = ⟨𝒜̄_{i+1}, ȳ⟩ with
𝒜̄_{i+1} = ᵗ𝒫J(𝒜̄_i): if the K(z)-span of the 𝒜̄_i has dimension r then ord L₁ ≤ rn + O(1)) and of
the Chudnovsky brothers' dual lemma (Theorem 2.2, inhomogeneous J(ȳ) = 𝒫ȳ + b̄, min_j ord L_{1,j}
≤ n + O(1)); Corollaries 2.1–2.2 = non-vanishing of det(A_{ij}). Remark 4.2: Theorem 2.2 holds
verbatim for Mahler functions (Ĵ(a) := a(z^h), h ≥ 2). [Perron-strata fence note: cited as a fact
of record only; the corpus's one-variable-Mahler orbit-series lane remains truncation-dead — this
remark does not reopen it.]

Part 2 (Sections 5–10) — the arithmetic application. TRANSCRIPTION (pp. 318–320):
places of K normalized |p|_v = p^{−1} (v|p), |x|_v = |x| (v|∞); ‖α‖_v = |α|_v^{κ_v/κ},
κ = [K:Q], κ_v = [K_v:Q_v]; H(α) = Π_v max{1, ‖α‖_v}; for q ∈ K^×, ‖q‖_v ≠ 1:
λ = l_q = log H(q)/log ‖q‖_v. Standing: v a place of K, q ∈ K^× with ‖q‖_v < 1 (so λ ≤ −1);
equation (5.1): z^s ȳ(qz) = a(z)𝒞ȳ(z) + b̄(z), s ∈ Z⁺, 𝒞 ∈ GL(m, K), a(z) ∈ K[z], a(0) ≠ 0,
t := deg a ≤ s, deg b̄ ≤ s; f̄(z) the analytic solution at 0, values in K_v. With 0 < δ < 1,
A(τ) = sτ²/2 + mτ + K̃, B(τ) = sτ²/2 + (m+1−δ)τ, K̃ = m²/2 + ((m+1−δ)³ − m³)/(6δ), and ρ₀ the
positive root of s(1−δ)ρ² + (s(1−δ)δm − 2sK̃)ρ − (sδm + 2(m+1−δ))K̃ = 0, and
μ = B(ρ₀)/(B(ρ₀) + λA(ρ₀)):

> THEOREM 5.1. Assume that the functions 1, f₁(z), …, f_m(z) are linearly independent over K(z),
> and let α ∈ K^× satisfy a(αq^k) ≠ 0, k = 0, 1, … . If
>   (5.4)  −B(ρ₀)/A(ρ₀) < λ ≤ −1,
> then the numbers 1, f₁(α), …, f_m(α) belonging to K_v are linearly independent over K. Further,
> there exist positive constants C, D, H₀ depending on (5.1), α and δ such that for all
> l̄ = ᵗ(l₀, …, l_m) ∈ K^{m+1} \ {0̄}:
>   (5.5)  |l₀ + l₁f₁(α) + … + l_m f_m(α)|_v > C / (H^{μκ/κ_v} H^{D(log H)^{−1/2}}),
> where H = max(H(l̄), H₀).

Corollaries 5.1–5.2 specialize to φ_{μν}(z) = Σ_{n≥0} q^{s·binom(n+1,2)} n^ν (q^μ z)^n / [a(q)]_n —
at s = 1, a ≡ 1, ν = 0 this is exactly the Tschakaloff value shelf (their listed λ = −1 model
cases: q = 1/r; q = p^l at v = p; q a negative power of a Pisot number). Printed remark (p. 320):
"Clearly the condition (5.4) restricts the choice of q"; survey Remark 3 (RIMS 1665, p. 52):
the condition "corresponds to the condition 'Q is nearly an integer' … an improvement removing
this would be important."

APPLICABILITY AUDIT at the exact target: K = Q, v = 2, q = 2/3: ‖q‖₂ = 1/2 < 1 ✓;
λ = log H(2/3)/log‖2/3‖₂ = log3/(−log2) = −log₂3 = −1.5849625. Tschakaloff instance m = 1, s = 1,
t = 0 (Θ: z·y(qz) = y(z) − 1, i.e. a ≡ 1, 𝒞 = (1), b̄ = −1 — the +1 site is literally the
inhomogeneous vector b̄ of (5.1); in the machinery it is carried by the augmented row of
𝒫̃ = (1 ᵗ0̄ / b 𝒫) in (2.4), i.e. again the coordinate multiplying 1). Condition (5.4) needs
Λ := B(ρ₀)/A(ρ₀) > 1.5849625. My numerical evaluation of the printed formulas at (m,s) = (1,1):
δ = 1/2 gives ρ₀ = 6.1394, Λ = 1.0677; sweeping δ ∈ {0.3, 0.4, 0.45, 0.5, 0.7} gives max Λ ≈ 1.072
(δ ≈ 0.4). **1.07 ≪ 1.585: hypothesis (5.4) FAILS at the target.** Exact gap: the AMV window is a
thin "nearly-integer" band −Λ < λ ≤ −1 with Λ(1,1) ≈ 1.07, while the target sits at λ = −1.585;
the specialized print P1 (golden window, Λ-equivalent φ = 1.618) covers what this general machine
does not. Sign-site: answered (b̄, the 1-coordinate). Ladder-exactness: met in form (the φ_{μν}
are exact-ladder series); the failure is purely the λ-window. Bridge price if one insisted on P2:
prove a widened window for the (m,s) = (1,1) instance — i.e. exactly reprove P1; price = the whole
distance, so consume P1 instead. Measure comparison for context (printed (5.6)): at λ = −1,
δ = 1/2: μ ≤ (8m/(8m−1))(8sm² + (s+4)m + s/3 + 2) = O(m²).

### P3 (genuine Q₂ print at the target q — but for the symmetric theta PAIR, not single values).
**Y. André, "Séries Gevrey de type arithmétique, II. Transcendance sans transcendance",
Ann. of Math. (2) 151 (2000), 741–756.** DOI 10.2307/121046; arXiv:math/0003239.
**PRIMARY-READ (pp. 741–744 and 753–756, arXiv PDF).**

TRANSCRIPTION (p. 753; θ(z,q) := Σ_{n∈Z} q^{n²} z^n, Jacobi theta):
> COROLLAIRE 4.4.4. Suppose q is the inverse of a natural number > 1 (resp. a positive rational
> number < 1 whose NUMERATOR is a power of a prime p). Let ξ₁, …, ξ_m, γ₁, …, γ_m be nonzero
> rational numbers. Suppose the ξ₁^{±1}, …, ξ_m^{±1} lie in pairwise distinct classes of Q^×/q^Z.
> Then the real (resp. p-adic) number γ₁θ(ξ₁, q) + … + γ_m θ(ξ_m, q) is irrational.
with the printed bridge identity (his T_a(x) = Σ x^ν a^{−ν(ν−1)/2}, so T_{q^{−1}} = Θ_q):
> γ₁θ(ξ₁,q) + … + γ_mθ(ξ_m,q) = Σ_{i=1}^m γ_i ( Θ_q(qξ_i) + Θ_q(q/ξ_i) − 1 ),
"et il n'y a qu'une place v à considérer" (only one place to consider — the theta case is
single-place, unlike his E_q case).

Also transcribed: THÉORÈME 4.5.1 (q-exponential E_q, K a number field, q on no archimedean unit
circle, α-classes distinct in K^×/q^Z): if the v-adic function β₀ + Σβ_j E_q(α_j z) vanishes at ξ
FOR EVERY place v of K with |q|_v > 1, then β₀ = β₁E_q(α₁ξ) = … = 0 — a joint-all-places
statement (Borel–Dwork/Pólya–Bertrandias rationality criterion; method of Bézivin–Robba,
Ann. of Math. 129 (1989)). COROLLAIRE 4.5.7: q positive rational < 1 with prime-power numerator ⟹
the p-adic E_q(ξ) is irrational or zero. REMARQUE 4.5.8: the notion of q-Gevrey series is not
stable under multiplication; transcendence of T_q/E_q values remains inaccessible; conjecturally
all values at nonzero algebraic points are transcendental for algebraic q. REMARQUE 4.4.5
(comparison): Tschakaloff [1921] and Bundschuh [Publ. Math. Paris 6, Problèmes Diophantiens
1983–84, 1–15, Jacobi theta] work at rational q under "the archimedean hypothesis that the
numerator of q is much larger than the denominator"; André's results cover theirs only for q ∈ Z.

APPLICABILITY AUDIT at the exact target: q = 2/3 is a positive rational < 1 whose numerator 2 is a
prime power — Cor. 4.4.4's p-adic branch APPLIES AT p = 2, m = 1, γ₁ = 1, any nonzero rational ξ
with ξ² ∉ q^Z: the 2-adic number Θ_{2/3}(qξ) + Θ_{2/3}(q/ξ) − 1 is irrational. The +1 site is
explicit in the printed identity (the "−1" — the n = 0 rung counted once when the two half-thetas
are glued). EXACT GAP to the exclusion target: the print controls only the SYMMETRIC PAIR-SUM
Θ_q(qξ) + Θ_q(q/ξ) − 1; the corpus needs a single value Θ_q(2q^{d0}). No rational choice of ξ
degenerates the pair to a single target value (Θ_q(z) has no rational-forcing argument except
z = 0). Bridge price: prove a corpus-side identity expressing the stratum constraint through the
symmetric combination — i.e. find on the realizer side a second, mirror stratum making the door's
series equal a pair-sum Θ_q(qξ) + Θ_q(q/ξ) − 1 with ξ rational (then P3 kills BOTH strata at once,
qualitatively, no measure). Absent such a mirror identity, P3 is a documented near-miss at the
exact q and the exact place. Fences: qualitative, per-place for theta (no H2-overlap issue);
the E_q Théorème 4.5.1 is joint-across-places — if ever consumed, carry the explicit weakening:
"no relation simultaneously at all v with |q|_v > 1 (= {3-adic} for E_{2/3}-side normalizations,
{2, ∞} for the M = {w : |q|_w < 1} convention of the Amou–Väänänen line)"; a Q₂-only relation is
NOT excluded by such statements.

### P4 (general-place quantitative machine; single-divergent-place hypothesis fails at target).
**I. Rochev, "Linear independence measures for values of certain q-series", arXiv:1102.2014
(2011); companion of: I. Rochev, "On linear independence of values of certain q-series" (Russian),
Izv. RAN Ser. Mat. 75:1 (2011), 181–224 = Izvestiya: Mathematics 75:1 (2011); mathnet id izv4062.**
**PRIMARY-READ (arXiv note, pp. 1–4 and 10–11).**

TRANSCRIPTION (Theorem 1 hypotheses, exact): K a number field, M_K its places, normalization
|p|_v = p^{−1}, |x|_v = |x| archimedean; heights via ‖·‖^{κ_v/κ}. "Suppose q ∈ K and w ∈ M_K
satisfy |q|_w > 1 and **|q|_v ≤ 1 for all v ∈ M_K \ {w}**." Π_n(z) = Π_{k=1}^n P(k, z^k)/Q(k)
(P ∈ K[x,y], Q ∈ K[x], d = deg_y P ≥ 1, P(n,q^n)Q(n) ≠ 0), f(z) = Σ z^n/Π_n(q) ∈ C_w.
Tschakaloff = case P(x,y) = y, Q = 1 (condition (a): p_d constant — met). Under (i) α_iα_j^{−1} ∉
q^Z, (ii) s_{j,k} ≤ deg p_d, (iii) leading-coefficient condition: the numbers 1, f^{(σ)}(α_j q^k)
are linearly independent over K with the measure
  |A₀ + Σ A_{j,k,σ} f^{(σ)}(α_j q^k)|_w ≥ |𝔄̄|_w exp(−C₀ m^{2/3}(log H)^{4/3}).

APPLICABILITY AUDIT: in the |q|_w > 1 convention the target is q = 3/2, w = 2-adic: |3/2|₂ = 2 > 1 ✓
but |3/2|_∞ = 1.5 > 1 — the single-divergent-place hypothesis **FAILS** (the target q is "big" at
two places: ∞ and 2 in the respective conventions; equivalently Θ_{2/3} converges both in R and
Q₂). Exact gap: |q|_v ≤ 1 off w. This is the cleanest modern statement of WHY the target parameter
is hard for the general machines: they spend the whole product formula at one place. Measure
exp(−C(log H)^{4/3}) is far stronger than P1's H^{−θ} — but unavailable here. Sign-site: the "1"
coordinate A₀ (and the q-difference telescope (1.2): P(zd/dz, D_q)(f) = P(0,1) + Q(zd/dz)(zf(z)) —
inhomogeneity = P(0,1)). No bridge worth pricing: the hypothesis failure is structural.

### P5 (archimedean strengthening of the same construction; wrong place, and γ fails).
**I. Rochev, "New linear independence measures for values of q-hypergeometric series",
arXiv:1006.5413v1 (2010), preprint.** **PRIMARY-READ (pp. 1–4).**
TRANSCRIPTION (Theorem 1): q = q₁/q₂ ∈ Q, gcd(q₁,q₂) = 1, |q₁| > |q₂| (archimedean),
γ = log|q₂|/log|q₁|; f(z) = Σ z^n/Π_{k≤n}P(q^k); with S = Σs_j and
M = dS + 1/2 + √(d²S² + 1/4) (case P = p_d z^d; else dS + 1 + √(dS(dS+1))): if γ < 1/M then
1, f^{(σ)}(α_j q^k) linearly independent over Q with |A₀ + Σ…| ≥ H^{−μ−C₀/√log H},
μ = (M−1)/(1−Mγ). Tschakaloff irrationality instance d = S = 1: M = (3+√5)/2, threshold
1/M = (3−√5)/2 — the golden window again, now at the ARCHIMEDEAN place. AUDIT: place wrong for the
corpus (values in C, not Q₂); and even archimedeanly q = 3/2 has γ = log2/log3 = 0.6309 > 0.382.
Documented calibration: the golden threshold is the same number at both places; what differs is
which side of it the target parameter falls — archimedean run FAILS (γ = 0.631 > 0.382), 2-adic
run PASSES (γ_VW = 0.369 < 0.382). This asymmetry (the 2-adic place is the favorable one for
q = 3/2) is the entire reason this angle's shelf has a consumable print at all.

### P6 (the archimedean classical theorem, elementary form; lineage + open-problem statement).
**W. Zudilin, "An elementary proof of the irrationality of Tschakaloff series", Fundam. Prikl.
Mat. 11:6 (2005), 59–64; English transl. J. Math. Sci. 146:2 (2007), 5669–5673;
arXiv:math/0506086.** **PRIMARY-READ (all 5 pages).**
TRANSCRIPTION (Theorem): q = q₁/q₂, z nonzero rationals, |q| > 1 (archimedean), q₁,q₂ ∈ Z;
γ = log|q₂|/log|q₁| < γ₀ = (3−√5)/2 ⟹ T_q(z) = Σ z^n q^{−n(n−1)/2} irrational and
|T_q(z) − a/b| > |b|^{−1−(√5−1)/(2(γ₀−γ))−ε}. Construction: R_n(T;q) = Π(1−q^kT),
C_k(q) = (−1)^k [n k]_q q^{k(k+1)/2}, m = ⌊βn⌋, β = (√5−1)/2 (golden tuning); attribution printed:
same approximations as Tschakaloff [Math. Ann. 80 (1919/1921)] and Bundschuh [Portugal. Math. 33
(1974), Satz 2]. Printed open problem (§3): "it is expected that this hypothesis can be dropped,
i.e., that T_q(z) is irrational for all z ∈ Q\{0} and q ∈ Q with |q| > 1. This remains an open
problem." Also printed: Θ-theta viewpoint (T = "half" of Σ_{n∈Z} z^{n−1/2}q^{−(n−1/2)²}),
Nesterenko's modular theorem ⟹ transcendence for z = q^k; Mahler's method inapplicable to
T_q(z) = 1 + zT_q(z/q) (his (5)-citation of Mahler 1969). AUDIT: archimedean place — not the
corpus completion; γ(3/2) = 0.631 > 0.382 fails anyway. Value to the angle: pins the classical
threshold, the golden tuning, the open problem, and the +1 site (his functional equation
T_q(z) = 1 + zT_q(z/q); the i = 0 term of the telescoped identity (8)).

### P7 (archimedean + p-adic Skolem-method sibling, with derivatives; window unquantified here).
**K. Väänänen, R. Wallisser, "Zu einem Satz von Skolem über die lineare Unabhängigkeit von Werten
gewisser Thetareihen", Manuscripta Math. 65 (1989), 199–212.** Zbl 0685.10025.
**SECONDARY (zbMATH review).** Review facts: series Σ_{n≥0} q^{−n(n+1)/2}x^n, q ∈ Q^×; linear
independence measures over Q for values AND derivatives f^{(k)}(α_j); non-resonance α_i/α_j ∉ q^Z;
"results apply to both archimedean (p = ∞) and p-adic valuations"; measure
|h₀ + ΣΣ h_{jk} f^{(k)}(α_j)|_p ≫ (max|h_{jk}|)^{−L−ε}; parameters "suitably bounded relative to q
and the chosen prime p" (window not transcribed in the review). P1's own introduction (primary-read)
situates it: "In [11] we showed that Skolem's method can be refined to obtain irrationality
measures … also in the p-adic case if q, 0 < |q|_p < 1, satisfies certain conditions. However, it
seems that, e.g., the case q = p cannot be handled by this method." AUDIT: potentially a second
p-adic print at rational q WITH DERIVATIVES; its window vs λ = log₂3 is UNVERIFIED (primary not
opened). Bridge price: open the primary and check its condition at (q,p) = (2/3, 2); if it passes,
it adds derivative values Θ', Θ'', … to the excluded span — not needed by the current door bar but
a widening reserve.

### P8 (general (K, v) Heine-class print covering the Tschakaloff shape; window shape known,
constant UNVERIFIED).
**O. Sankilampi, K. Väänänen, "On the values of Heine series at algebraic points", Results Math.
50 (2007), 141–153.** DOI 10.1007/s00025-006-0240-2. **SECONDARY (zbMATH review + RIMS survey +
citations in P2/P4).** Facts: f(z) = Σ_k (Π_{j<k}P(q^j)/Π_{j<k}Q(q^j)) z^k over a number field K,
results at ANY place v (archimedean and p-adic), Padé approximations of the second kind in the
Maier–Stihl–Katsurada line; review's condition shape: γ < M/(M−1) where γ is the normalized
log-height-to-log-|q|_v ratio (the review's rendering of the λ-dictionary); survey (primary-read)
places it: "the case of general K and v is studied in [SV]", for a(z) = (1−b₁z)…(1−b_tz), t < s —
which INCLUDES the Tschakaloff shape (t = 0 < s = 1) — with measures μ = O(M) better than P2's
O(M²). AUDIT: this is the strongest candidate for a SECOND consumable print (bonus: algebraic
points, general K); whether its window constant at the minimal instance exceeds λ = log₂3 is
UNVERIFIED-IMPORT (Springer paywall; review does not print M for (t,s,m) = (0,1,1)). Bridge price:
obtain the primary and evaluate its Theorem 1 constant at the target; if it matches P1's golden
window it subsumes P1 with a better exponent; if narrower, P1 stands alone.

### P9 (qualitative French line at integer q; archimedean; plus its quantitative successor).
**J.-P. Bézivin, "Fonction de Tschakaloff et fonction q-exponentielle", Acta Arith. 139 (2009),
no. 4, 377–393.** DOI 10.4064/aa139-4-5. **PRIMARY-READ (pp. 377–382, IMPAN PDF).**
TRANSCRIPTION: standing hypothesis line 1: "Soit q un élément de Z vérifiant |q| > 1" — q INTEGER,
archimedean throughout (entire functions of a complex variable). T_q(z) = Σ z^n/q^{n(n+1)/2},
functional equation T_q(z) = 1 + zT_q(z) [sic: T_q(z) = 1 + zT_q(z) as printed reads
T_q(z) = 1 + zT_q(z); the equation is T_q(z) = 1 + zT_q(z/q)-type in his normalization];
E_q(z) = Σ z^n/Π(q^k−1). THÉORÈME 1.2 (a_n = q^n − 1 case) and COROLLAIRE 1.5: for α ∈ Q^×,
α ≠ −q^l: {1, T_q(α), E_q(α)} is Q-linearly independent. THÉORÈME 1.6: F_α(z) mixed
product/series values irrational. Hypotheses ℋ on recurrence frequencies: algebraic INTEGERS
ω_j, |ω₁| > |ω₂| ≥ … — the integrality is what pins q ∈ Z.
**K. Väänänen, "On Tschakaloff, q-exponential and related functions", Ramanujan J. 30 (2013),
117–123.** DOI 10.1007/s11139-012-9375-9. **SECONDARY (Springer abstract + S2 metadata; full text
not opened):** new proof of Bézivin-2009's linear independence with quantitative measures, partly
generalizing. AUDIT: q ∈ Z and archimedean — both axes fail at the target; documented as the
qualitative frontier of the "different-functions-jointly" shelf.

### P10 (generalized-coefficient Tschakaloff line; q integer, real place; Mahler-variant method).
**M. Amou, M. Katsurada, "Irrationality results for values of generalized Tschakaloff series",
J. Number Theory 77 (1999), no. 1, 155–169.** DOI 10.1006/jnth.1999.2376. **SECONDARY (zbMATH +
Keio repository abstract).** f(x) = Σ (s_n u₀…u_n)/(t_n v₀…v_n) x^n q^{−n(n+1)/2}; q ∈ Z, |q| ≥ 2;
coefficient sequences bounded by exp(c n^δ), 0 < δ < 1/4; conclusion: f(α) irrational for nonzero
rational α, with measure |f(α) − M/N| > exp{−c₁(log N)^{8/5}}; method: a variant of Mahler's
transcendence method (Loxton–van der Poorten line) on the functional equation relating f(qx), f(x).
**M. Amou, M. Katsurada, "Irrationality results for values of generalized Tschakaloff series II",
J. Number Theory 104 (2004), no. 1, 132–155** (ScienceDirect PII S0022314X03001434). **SECONDARY
(zbMATH).** q ∈ Z, |q| ≥ 2; relaxed growth; linear independence for multiple α_j with
α_i/α_j ∉ q^Z-type conditions; Padé-type approximations of the second kind on Poincaré equations.
AUDIT: q integer and archimedean — fails both axes; the coefficient-perturbation tolerance
exp(cn^δ), δ < 1/4, is a fact of record for the generalized-ladder shelf (their δ concerns
coefficient growth of the series, not the door's slope-1/4 sub-critical class — unrelated
quantities; recorded to prevent a false echo).

### P11 (Poincaré-equation qualitative irrationality; q integer; the rationality-propagation lemma).
**D. Duverney, "Propriétés arithmétiques des solutions de certaines équations fonctionnelles de
Poincaré", J. Théor. Nombres Bordeaux 8 (1996), no. 2, 443–447.** Numdam JTNB_1996__8_2_443_0.
**PRIMARY-READ (pp. 443–444).** TRANSCRIPTION: q ∈ Z \ {−1,0,1}; f(x) = Σ a_n x^n, a_n ∈ Q,
satisfying x^d f(x) = P(x) f(qx) + Q(x), deg Q ≤ d, P(0) ≠ 0-type (α₀ ≠ 0). THÉORÈME 1: if f(r)
is rational for r ∈ Q^×, then f(rq^{−n}) is rational for all n and there is θ ∈ N with
θ^{n+1} f(rq^{−n}) ∈ Z for all n. THÉORÈME 2: if f satisfies (1) and is not a polynomial, then
f(r) ∉ Q for every r ∈ Q^× where f(r) exists. Tschakaloff printed as the simplest example, with
equation qx f(x) = f(qx) − 1 (the inhomogeneity −1 = the sign-site, printed explicitly).
COROLLAIRE 1: F(α; q; x) = Σ (1−α)(1−αq)…(1−αq^{n−1}) x^n / q^{n(n−1)/2} ∉ Q. AUDIT: q ∈ Z,
archimedean — fails both axes; Théorème 1's rationality-propagation along the q-orbit is the
qualitative ancestor of the telescope consumption pattern (a value rational at one point forces
denominator-bounded rationality along the whole ray) — a shape worth knowing corpus-side, priced
elsewhere. Also: **D. Duverney, "Sur les propriétés arithmétiques de la fonction de Tschakaloff",
Period. Math. Hungar. 35 (1997)** (Springer 10.1023/A:1004509314381) — UNVERIFIED-IMPORT (not
opened); same author/genre.

### P12 (Baker-type archimedean line: individual-coefficient measures; q integer or nearly integer).
**K. Väänänen, W. Zudilin, "Baker-type estimates for linear forms in the values of q-series",
Canad. Math. Bull. 48 (2005), no. 1, 147–160** — q ∈ Z_K (K = Q or imaginary quadratic),
first Baker-type measure for the generalized Heine values incl. T_q; **SECONDARY** (RIMS survey +
Leinonen, both primary-read). **K. Väänänen, W. Zudilin, Uspekhi Mat. Nauk 62:1 (2007), 197–198**
and **K. Väänänen, W. Zudilin, "Linear independence of values of Tschakaloff functions with
different parameters", J. Number Theory 128 (2008), no. 9, 2549–2558** (PII S0022314X08000814) —
Q ∈ Z\{0,±1}: 1, T_{q^{t₁}}(β₁), …, T_{q^{t_d}}(β_d) linearly independent over Q when √(t_i/t_j)
irrational (survey Theorem 1 [VZ3], primary-read in the survey's rendering), plus the theta
corollary (survey Theorem 2). **L. Leinonen, "Baker-type estimates for linear forms in the values
of q-series", arXiv:1312.3819 (2013/2018).** **PRIMARY-READ (pp. 1–5, 15–22).** TRANSCRIPTION:
K = Q or imaginary quadratic, q = a/b ∈ K, |q| > 1 ARCHIMEDEAN; generalized Heine
φ(z) = 1 + Σ q^{−sn(n−1)/2} z^n/(P(1)…P(q^{−(n−1)})); Tschakaloff = (s = 1, P ≡ q); Poincaré
equation αz^s f(z) = P(z)f(qz) + Q(z) (inhomogeneity Q(z) = the +1 site; iteration Lemma 1.1 with
X_k, Y_k printed); THEOREM 1: γ := log|b|/log|a| < Γ(m,s) (Γ(m,s) = root of the printed f(τ);
"When γ = 0 (or q ∈ Z_K), our result is exactly [VZ CMB 2005]"); Baker-type conclusion
|l₀ + Σ l_iφ(α_i)| > C H^{−μ−ε}, H = Π H_i. AUDIT: archimedean place; γ(3/2) = 0.631 far above
such Γ(m,s); fails. Value: the printed lineage map (Stihl [13] → generalized in [7] = Katsurada
Math. Ann. 284 and [10] = SV 2007; Bézivin [3] t = s non-quantitative; Väänänen Math. Ann. 325
(2003) [16] first measure for generalized Heine; AKV Acta Arith. 99 (2001) [1] introduced the
Poincaré-equation-to-φ connection) — all bibliographic anchors verified on her reference list
(primary-read).

### P13 (place-general framework for E_q — the q-EXPONENTIAL, not Θ; thresholds below target).
**P. Bundschuh, K. Väänänen, "Arithmetical investigations of a certain infinite product",
Compositio Math. 91 (1994), no. 2, 175–199.** Numdam CM_1994__91_2_175_0. **PRIMARY-READ
(pp. 175–178).** TRANSCRIPTION: K number field, any place v, |q|_v > 1, |q|_w ≠ 1 for all w|∞;
λ = d log h(q)/(d_v log|q|_v); E_q(z) = Π_{j≥1}(1 + zq^{−j}) (Taylor coefficients 1/Π(q^ν − 1));
THEOREM 1: dimension bound k(k−1)/(λ(k + 6π^{−2}(k−1))) for the span of E_q(α), …, E_q^{(k−1)}(α)
(nontrivial only for k ≥ 3); THEOREM 2: λ < 3/(2 + 3π^{−2}) = 1.302 ⟹ two-term measure
|a₀E_q(α) + a₁E_q'(α)|_v ≥ …; special case α = −1 allows λ < (1/2 + 1/π²)^{−1} = 1.508.
AUDIT: target λ = 1.585 exceeds both printed thresholds (1.302, 1.508), and the function is E_q,
whose Taylor coefficients carry the q-factorial denominators Π(q^ν−1) — the 2-adic-unit carriers —
rather than the pure theta ladder; not the target series. Documented as the framework paper whose
λ-language the whole Finnish school (and this report) uses.

### P14 (place-general dependence criterion à la Nesterenko; framework, not plug-in).
**T. Matala-aho, "On Diophantine approximations of the solutions of q-functional equations",
Proc. Roy. Soc. Edinburgh Sect. A 132 (2002), no. 3, 639–659.** DOI 10.1017/S0308210500001827.
**SECONDARY (zbMATH).** K-linear dependence criteria for F(t), F(qt), …, F(q^{m−1}t) at any place
v of a number field (non-archimedean allowed), for solutions of Σ P_i F(q^i t) = 0, under growth
and determinant hypotheses. AUDIT: a criterion template — consuming it requires constructing the
approximants (that construction is precisely P1/P8); no direct window to check. Bridge price:
equivalent to redoing P1; consume P1 instead.

### P15. Lineage shelf (facts of record, one line each; provenance as marked).
- **L. Tschakaloff, "Arithmetische Eigenschaften der unendlichen Reihe Σ x^ν a^{−ν(ν−1)/2}",
  I: Math. Ann. 80 (1921), 62–74; II: Math. Ann. 84 (1921), 100–114.** UNVERIFIED-IMPORT
  (originals not opened). Carried consistently by P1/P3/P6/Leinonen/survey (all primary-read):
  archimedean; rational a under a numerator≫denominator condition; per Zudilin (P6) the classical
  qualitative theorem + Bundschuh's Satz 2 quantitative form equal his γ < (3−√5)/2 statement;
  per survey: 1921 linear independence over imaginary quadratic I of 1, T_q(α_j) for Q ∈ O_I "or
  nearly an integer", condition (α): α_i/α_j ∉ q^Z.
- **O. Szász, Math. Ann. 76 (1915), 485–487** (condition γ < 1/3 per P6); **F. Bernstein, O. Szász,
  Math. Ann. 76 (1915), 295–300** (Eisenstein continued fraction for Θ). UNVERIFIED-IMPORT (carried by P6).
- **T. Skolem, Den 11te Skand. Mat. Kongr. Trondheim 1949 (1952), 77–98**: linear independence of
  1, T^{(i)}_q(α_j) over Q, q^{−1} ∈ Z. UNVERIFIED-IMPORT (carried by survey + P1 intro).
- **O. S. İçen, "Über die Funktionswerte der p-adischen Reihe Σ p^{a·binom(n,2)} z^n", J. Reine
  Angew. Math. 202 (1961), 100–106** [title as rendered in P1's reference list, primary-read
  there]: THE FIRST p-adic Tschakaloff print, q = p^m case; per P1's intro: "proved that this
  function cannot have algebraic values at too many algebraic points". Original UNVERIFIED-IMPORT.
- **P. Bundschuh, "Verschärfung eines arithmetischen Satzes von Tschakaloff", Portugal. Math. 33
  (1974), no. 1, 1–17** — quantitative archimedean (Satz 2). UNVERIFIED-IMPORT (carried by P6).
- **P. Bundschuh, I. Shiokawa, "A measure for the linear independence of certain numbers",
  Results Math. 7 (1984), 130–144** — archimedean quantitative for T-values; P1 is printed as its
  p-adic analogue ("we give a p-adic analogue of the main result of Bundschuh and Shiokawa [3] and
  of certain results of Stihl [8]" — P1 intro, primary-read). Original UNVERIFIED-IMPORT.
- **Th. Stihl, "Arithmetische Eigenschaften spezieller Heinescher Reihen", Math. Ann. 268 (1984),
  21–41** — archimedean K = Q or I; source of the Padé polynomials (Satz 4) and of the Γ(D)-shape
  window; used verbatim by P1 ("The considerations of Stihl can be applied also in the p-adic case
  if |q|_p < 1"). Original UNVERIFIED-IMPORT (role verified via P1 + survey + Leinonen, all
  primary-read).
- **Th. Stihl, R. Wallisser, J. Reine Angew. Math. 341 (1983), 98–110** (Poincaré functional
  equation, irrationality/linear independence). UNVERIFIED-IMPORT (P1 reference list).
- **W. Maier, "Potenzreihen irrationalen Grenzwertes", J. Reine Angew. Math. 156 (1927), 93–148** —
  the Padé-ancestor. UNVERIFIED-IMPORT (P1 reference list).
- **M. Katsurada, Results Math. 14 (1988), 318–329** (quantitative Skolem with derivatives) and
  **M. Katsurada, "Linear independence measures for values of Heine series", Math. Ann. 284
  (1989), 449–460** (archimedean, K = Q or I, with derivatives; generalizes Stihl). Both
  UNVERIFIED-IMPORT (carried by survey [Ka1]/[Ka2] and Leinonen [7], primary-read).
- **M. Amou, M. Katsurada, K. Väänänen, "Arithmetical properties of the values of functions
  satisfying certain functional equations of Poincaré", Acta Arith. 99 (2001), 389–407** [AKV1] —
  introduced the Poincaré-equation ↔ φ connection; plus AKV2 (Turku Proc., de Gruyter 2001, 5–17)
  and AKV3 (China–Japan Proc., Kluwer 2002, 17–25). UNVERIFIED-IMPORT (survey + Leinonen).
- **K. Väänänen, "On linear independence of the values of generalized Heine series", Math. Ann.
  325 (2003), 123–136** — Poincaré systems α_i z^s f_i(z) = p(z)f_i(qz) + q_i(z), bounds "in both
  archimedean and p-adic settings", μ = O(m³); P2 Theorem 5.1 printed as generalizing and improving
  its Theorem 1. SECONDARY (zbMATH + P2, primary-read). Window constant UNVERIFIED; since P2
  improves it and P2's window misses the target, no consumption route runs through it.
- **L. Koivula, O. Sankilampi, K. Väänänen, "A linear independence measure for the values of
  Tschakaloff function and an application", JP J. Algebra Number Theory Appl. 6 (2006), no. 1,
  85–101** [KSV] — Tschakaloff + derivatives measure, "more general K", q-zeta application.
  SECONDARY (survey reference list, primary-read; zbMATH abstract). Window UNVERIFIED-IMPORT.
- **M. Amou, K. Väänänen, Monatsh. Math. 144 (2005), 1–11** [AV4] — first approach to
  T_{q_i}(α) with DIFFERENT q_i; and **M. Amou, K. Väänänen, Ramanujan J. 9 (2005), 317–339**
  [AV3] — Bézivin's theorem for algebraic frequencies via Borel–Dwork; corollary: linear
  independence over K "with respect to M = {w : |q|_w < 1}" (JOINT-places sense; Pisot q ⟹ full
  linear independence). SECONDARY (survey, primary-read). The joint-places sense does NOT exclude
  a Q₂-only relation: for q = 2/3, M = {2, ∞}; a relation holding 2-adically but not in R is
  untouched. Carry this weakening explicitly wherever the Borel–Dwork line is cited.
- **Y. André's method source: J.-P. Bézivin, P. Robba, "A new p-adic method for proving
  irrationality and transcendence results", Ann. of Math. 129 (1989), 151–160.**
  UNVERIFIED-IMPORT (P3 bibliography, primary-read).
- **J.-P. Bézivin, "Indépendance linéaire des valeurs des solutions transcendantes de certaines
  équations fonctionnelles" I: Manuscripta Math. 61 (1988), 103–129; II: Acta Arith. 55 (1990),
  233–240** — qualitative; frequencies = algebraic integers (⟹ Tschakaloff consequence needs
  1/q ∈ Z); per P1's intro the 1988 paper contains the p-adic İçen-function (q = p^m) linear
  independence with derivatives as a special case. Originals UNVERIFIED-IMPORT (carried by P1
  intro + survey Theorem 5 + P4 references, all primary-read).
- **J.-P. Bézivin, Math. Nachr. 190 (1998), 31–42** [Béz2 of the survey]: for "nearly integer"
  Q ∈ Q^×, α ≠ 0: α and T_q(α) not both in a quadratic field (non-quadraticity). SECONDARY (survey).
- **P. Bundschuh, "Quelques résultats arithmétiques sur les fonctions thêta de Jacobi",
  Publ. Math. Univ. Paris VI (Problèmes Diophantiens 1983–84), fasc. 6, 1–15** — archimedean
  Jacobi-theta at rational q, numerator ≫ denominator. UNVERIFIED-IMPORT (P3 Remarque 4.4.5,
  primary-read).
- **Y. André's own comparison anchor and the Wallisser corollary: R. Wallisser, Arch. Math. 44
  (1985), 59–64** (rational approximation of E_q). UNVERIFIED-IMPORT (P3 bibliography).
- Surveys: **P. Bundschuh, Turku/Inkeri memorial volume (de Gruyter, 2001), 25–42**
  UNVERIFIED-IMPORT; **K. Väänänen, "On arithmetic properties of q-series", RIMS Kôkyûroku 1665
  (2009), 47–59** — PRIMARY-READ in full; the map used throughout this report.

---

## 2. Documented ABSENCES (the exact holes in the shelf)

A1. **Single-value Θ_q irrationality in Q₂ at rational q BEYOND the golden window.** The unique
single-value print covering (q, p) = (2/3, 2) is P1, and its window λ < φ contains the target with
margin only 0.033 (γ-margin 0.0129). No print widens the single-value window past φ at a finite
place. The nearest statements: P2 (general machine) has window ≈ 1.07; the survey (primary-read,
p. 49) states the community position: "in all these results Q is assumed to be nearly an integer,
but one naturally conjectures that this assumption should not be needed"; P6 prints the archimedean
analogue as an OPEN problem. Consequence for the corpus: any deformation of the target that moves
q off 2/3 (e.g. to q = 2/5: λ = log₂5 = 2.32 > φ) exits the covered region — the exclusion is
q-fragile, and this fragility is a fact of the shelf, not of the corpus.

A2. **D ≥ 2 simultaneous values at the target parameter.** Γ(2) = (5−√17)/4 = 0.2192 < γ = 0.3691:
no print delivers joint linear independence of 1, Θ(z₁), Θ(z₂) at q = 2/3 in Q₂ — and on the
corpus ray the points are q-power-resonant anyway (excluded by every print's non-resonance
hypothesis). Any door shape needing two-point joint exclusion has NO print; only per-stratum
single-value exclusion exists.

A3. **Integer-exclusion-only prints (conclusion weaker than irrationality, window wider than φ).**
None found. No print trades conclusion strength (ν ∉ Z_{≥0} only, rather than ν ∉ Q) for a wider
λ-window at a finite place. The Strassmann/Mahler finiteness genre (the door's own instrument)
operates on a different variable (a Z₂-analytic variable ranging over realizer space), not on the
height of the excluded rational — no published bridge between the two was found on this shelf.
This absence is the precise reason the door's live shape needs the corpus-side lacunary-series
finiteness argument rather than a citation, everywhere except on the exactly-linear ray where P1
fires.

A4. **p-adic transcendence / Nesterenko-analogue for theta values.** Archimedean: Nesterenko's
modular theorem gives transcendence of T_q(q^k) (P6, printed). p-adic: nothing on the shelf; P3's
Remarque 4.5.8 prints the conjecture (all T_q, E_q values at nonzero algebraic points
transcendental) as open; André's q-Gevrey instability remark explains the obstruction. The
p-adically-open status of anything beyond linear forms in {1, Θ} at the target is a documented
absence, not an oversight of this survey.

A5. **Uniform-in-d0 constants.** No print states effectivity uniform over the argument z on the
ray; P1's constant is per-γ₁. (Bridge item 3 of P1 prices the repair.)

A6. **Väänänen–Wallisser window at derivatives (P7) and the SV/KSV window constants (P8, KSV).**
Primary texts unopened; the windows are UNVERIFIED-IMPORT. These are the only unresolved
candidates that could strengthen or subsume P1; neither can weaken it.

---

## 3. Consumption path, fences, and the sign-site summary (door-facing recap)

Named consumer: **L527/doors/digit_forcing**, live shape (i) — a 2-adic finiteness principle
(Strassmann/Mahler) on the explicit lacunary series for ν(w*); bar: force unbounded ν(w) digit
support on a stated SUB-critical sub-class (slope 1/4; super-critical band banked upstream by
THEOREM R2). Print-by-print service verdicts:
- P1 serves the bar DIRECTLY on the exactly-linear ray strata: per-d0 exclusion ν ∉ Q ⊇ Z_{≥0},
  all d0 ≥ 1, plus a log-height clearance budget; bridge = L601-shape identity + (optional)
  d0-uniformity re-derivation; the sub-critical classification of the ray family is corpus-side.
- P3 serves a MIRROR-PAIR variant of the bar if a symmetric-stratum identity exists (bridge priced
  in P3); otherwise near-miss at the exact (q, p).
- P2, P4, P5, P6, P9–P14: do not serve at the target parameter (window/place/q-integrality gaps as
  audited); they price the boundary of the possible and calibrate the thresholds.
- P7, P8, KSV: unresolved windows; cheapest follow-up retrievals if the door wants derivative
  values or algebraic points.
Fences honored: two-form Padé/Siegel constructions reported against both qdifference_window
_correction terms in every audit (ladder-exactness: exact-ladder MET everywhere it arises; +1
site: identified in each print's inhomogeneity coordinate — H₀ / b̄ / Q(z) / "−1" / P(0,1));
type-(19) one-form cut criteria: none used (Hančl-type criteria deliberately excluded — walled);
break_ledger_rate: P1's product-formula cofactor law + clearance budget is the injected arithmetic
content; tracking_dictionary and Perron-strata fences untouched by every sentence above (the one
Mahler remark, P2 Remark 4.2, is cited as record only, orbit-series lane stays truncation-dead);
depths: P1's coverage is ∀d0 (no H2-overlap flag); multi-place Borel–Dwork weakenings carry their
explicit joint-places flags (P3 Théorème 4.5.1, AV3); znumber not touched; no tier asserted for
anything in this file.

Strongest single fact of the survey, restated once: at (q, p) = (2/3, 2) the Väänänen–Wallisser
inequality reads 1 − log2/log3 = 0.3690702 < (3−√5)/2 = 0.3819660 — the target parameter sits
INSIDE the only published single-value 2-adic window, by a margin of 0.0129, and the naive-
approximant boundary exponent 1/log₂3 = 0.6309298 of the tasking is exactly the quantity that
must (and does) exceed 1/φ = 0.6180340 for the print to fire.
