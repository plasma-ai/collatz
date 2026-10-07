---
name: rochev_2011_finite_place_measures
title: "Rochev (2011, arXiv:1102.2014): measures for generalized q-series"
desc: |
  Rochev (2011, arXiv:1102.2014v1): for q in a number field K with
  |q|_w > 1 at one place w and |q|_v <= 1 at every other place, Theorem 1
  makes 1 and the derivatives f^{(sigma)}(alpha_j q^k) of the
  x-dependent generalized q-hypergeometric series linearly independent
  over K with the measure |A|_w exp(-C_0 m^{2/3} (log H)^{4/3}); a third
  Rochev paper, distinct from the Izvestiya paper and the 2010 note.
tags: []
sources: []
license: reserved
created: 2026-09-09T18:09:37Z
updated: 2026-10-07T19:40:41Z
---

# Rochev (2011, arXiv:1102.2014): measures for generalized q-series

[[_index|..]]

[[rochev_2011_finite_place_measures/rochev_2011_finite_place_measures.pdf|rochev_2011_finite_place_measures.pdf]]: ...

[[rochev_2011_finite_place_measures/theorem_1|theorem_1]]: Theorem 1 (pages 2-3): for q in K with |q|_w > 1 and |q|_v <= 1 at
every other place, P(x, y) and Q(x) under (a) or (b), and points
alpha_j with (i)-(iii), the numbers 1 and f^{(sigma)}(alpha_j q^k) are
linearly independent over K, with |A_0 + sum A f^{(sigma)}(alpha_j q^k)|_w
>= |A|_w exp(-C_0 m^{2/3} (log H)^{4/3}) for H = max{H(A), H_0}; the
proof's product-formula display carries (H_w(L) H(A))^{-1}.

***

## Source and access

I. Rochev, *Linear independence measures for values of certain q-series*,
[arXiv:1102.2014v1](https://arxiv.org/abs/1102.2014) [math.NT], submitted 10
February 2011, 11 pages, the only version; the footnote on page 1 records
support by RFBR grant 09-01-00371a. Inspected copy: the arXiv PDF
(`https://arxiv.org/pdf/1102.2014v1`, stamp "arXiv:1102.2014v1 [math.NT]
10 Feb 2011"); page numbers below refer to it. Held as
[rochev_2011_finite_place_measures.pdf](rochev_2011_finite_place_measures.pdf):
154,040 bytes. The arXiv record names arXiv's non-exclusive distribution
license (arXiv:1102.2014), every other right reserved. The copy carries no
printed usage notice.

**A third Rochev paper.** The arXiv record's DOI field carries
10.1070/IM2011v075n01ABEH002531, the DOI of the English translation of
I. P. Rochev, *On linear independence of values of certain q-series*,
Izv. Math. 75 (2011) 177–221, carded at
[[rochev_2011_q_series_linear_independence/_index|rochev_2011_q_series_linear_independence]].
The note is not that paper: it has 11 pages against 45; its reference
[2] cites the Izvestiya paper (Russian original, Izv. RAN Ser. Mat. 75:1
(2011) 181–224) as a separate work; its abstract says its results
"refine our recent estimates"; and page 4 says "Theorem 1 is a simple
consequence of results of [2]". Its reference [3] is the 2010 note
arXiv:1006.5413v1, carded at
[[rochev_2010_q_hypergeometric_measures/_index|rochev_2010_q_hypergeometric_measures]],
whose case the note excludes from its proof (page 4: "Since the case
deg_x P(x, y) = deg Q(x) = 0 was considered in [3], in what follows we
assume that deg_x P(x, y) + deg Q(x) > 0"). Three papers, three cards:
the Izvestiya paper (its
[[rochev_2011_q_series_linear_independence/theorem_1_1|Theorem 1.1]]
for x-independent P at one place with the (log H)^{3/2} measure, and,
per page 3 of this note, "a weak version of Theorem 1" with the estimate
exp(−C_0 m (log H)²)); the 2010 note (Archimedean, K = Q, x-independent
P, the polynomial measure of its
[[rochev_2010_q_hypergeometric_measures/theorem_1|Theorem 1]]);
and this note (any place w, general K, x-dependent P and Q, the measure
exp(−C_0 m^{2/3}(log H)^{4/3})).

## Digest and reading status

Setting (pages 1–2). K is a number field of degree κ = [K : Q], M_K its
set of places, with |p|_v = p^{−1} for finite v | p and |x|_v = |x| for
x ∈ Q, v | ∞; the product formula Π_v |α|_v^{κ_v} = 1 holds with the
local degrees κ_v = [K_v : Q_v]; the projective absolute height of a
vector is H(α⃗) = Π_v |α⃗|_v^{κ_v/κ} with |α⃗|_v = max_i |α_i|_v, and
H(α) = H((1, α)); the fundamental inequality reads
|log |α|_v| ≤ (κ/κ_v) log H(α). The hypothesis on q: q ∈ K and w ∈ M_K
with |q|_w > 1 and |q|_v ≤ 1 for all v ∈ M_K \ {w} — the case λ = 1 in
the Izvestiya paper's notation. Polynomials P(x, y) ∈ K[x, y] and
Q(x) ∈ K[x] with d := deg_y P ≥ 1 and P(n, q^n) Q(n) ≠ 0 for n ∈ Z_{>0}
define Π_n(z) = Π_{k=1}^{n} P(k, z^k)/Q(k) (1.1) and the entire
function f(z) = Σ_{n≥0} z^n/Π_n(q) on C_w, the completion of the
algebraic closure of K_w; P(x, y) = Σ_{ν=0}^{d} p_ν(x) y^ν.

[[rochev_2011_finite_place_measures/theorem_1|Theorem 1]]
(pages 2–3): if (a) p_d(x) does not depend on x, or (b) p_0(x) and Q(x)
do not depend on x; m ∈ Z_{>0}, d_0 ∈ Z_{≥d}; α_j ∈ K* and
s_{j,k} ∈ Z_{>0} (1 ≤ j ≤ m, 0 ≤ k < d_0) with (i) α_i α_j^{−1} ∉ q^Z
for i ≠ j, (ii) s_{j,k} ≤ deg p_d(x) for 1 ≤ j ≤ m and d ≤ k < d_0, and
(iii) if deg p_0(x) = deg Q(x) then α_j ∉ (a/b) q^{Z_{>0}} for all j, a
and b the leading coefficients of p_0 and Q — then 1 and the
f^{(σ)}(α_j q^k) (1 ≤ j ≤ m, 0 ≤ k < d_0, 0 ≤ σ < s_{j,k}) are linearly
independent over K, and with effective C_0 = C_0(P, Q, q) and
H_0 = H_0(P, Q, q, m, d_0, α_j, s_{j,k}), every
A⃗ = (A_0, A_{j,k,σ}) ∈ K^{1+Σ s_{j,k}} \ {0} satisfies
|A_0 + Σ A_{j,k,σ} f^{(σ)}(α_j q^k)|_w ≥ |A⃗|_w exp(−C_0 m^{2/3}(log H)^{4/3})
with H = max{H(A⃗), H_0}. Page 3 places the result: Bézivin essentially
proved the qualitative part for K = Q, the Archimedean place and
Q(x) = 1; the Izvestiya paper [2] proved a weak version with the
estimate exp(−C_0 m (log H)²); the 2010 note [3] gives a polynomial
measure under weaker conditions on q when P and Q do not depend on x;
and the functional equation (1.2) turns Theorem 1 into a description of
all K-linear dependences among values of f and its derivatives at points
of K. § 2 (pages 4–7) summarizes the tools quoted from [2] — the
polynomials u_n, v_n, the difference operators A_{k,j} = I − α_j q^k B,
the iterates v_{l,n}, Lemma 1 (size at annihilating vectors, "See [2,
Lemma 3.2]"), Lemma 2 (order estimate, "See [2, Lemma 3.3]") and
Lemma 3 (non-vanishing of the Hankel determinant V_n = det(v_{i+j}) for
some n in n_0 ≤ n ≤ c_1 n_0 + c_0, "See [2, Lemma 4.3]"); the note is
not self-contained. § 3 (pages 7–10) defines, for a polynomial A, |A|_v
as the coefficient sum for v | ∞ and the coefficient maximum for finite
v, H(A) = Π_v |A|_v^{κ_v/κ} and H_w(A) = Π_{v≠w} |A|_v^{κ_v/κ}, and
proves Proposition 1: for a constant g_0 = g_0(P, Q) ∈ Z_{>0} and all
positive l, n with n ≥ m g_0 l² + Sl (S = Σ_j max_k s_{j,k}, page 4),
linear forms L_{l,n} with (1) smallness
|L_{l,n}(ω⃗)|_w ≤ |ω⃗_1|_w |q|_w^{−ln + m g_0 l³/2 + O(n)} at every
annihilating vector, (2) H(L_{l,n}) ≤ H(q)^{dn²/2 + O(n^{3/2})} and
H_w(L_{l,n}) ≤ H(q)^{O(n log n)}, and (3) non-vanishing at every nonzero
ω⃗: given n_0 ≥ m g_0 l_0² + S l_0, L_{l_0,n}(ω⃗) ≠ 0 for some n in
n_0 ≤ n ≤ g_0 n_0 + O(1). § 4 (pages 10–11) proves Theorem 1: the
product formula gives
|L_{l,n}(A⃗)|_w^{κ_w/κ} = Π_{v≠w} |L_{l,n}(A⃗)|_v^{−κ_v/κ}
≥ Π_{v≠w} (|L_{l,n}|_v |A⃗|_v)^{−κ_v/κ}
= |A⃗|_w^{κ_w/κ} (H_w(L_{l,n}) H(A⃗))^{−1}, hence
|L_{l,n}(A⃗)|_w ≥ |A⃗|_w (H_w(L_{l,n}) H)^{−κ/κ_w}
≥ |A⃗|_w H^{−κ/κ_w} |q|_w^{O(l² log l)}; with
l = ⌊(3 log H/(m g_0 log H(q)))^{1/3}⌋ the value at the annihilating
vector ω⃗ is at most half of this, and
|L_{l,n}(A⃗) − L_{l,n}(ω⃗)|_w ≤ |L_{l,n}|_w |A_0 − ω_0|_w yields the
theorem.

The corpus consumes the note twice, on research pages, at tier 0.
[[../wiki/research/spine_potential/g1_tower_kill_l527/routes/vw_measure_dividend/_index|vw_measure_dividend]]
cites the proof of Theorem 1 as "Rochev's own printed finite-place
endgame", carrying "the (H_w(L)·H(A))^{−1} factor verbatim", as ground
(b) of its derivation-audit verdict that a finite-place measure exponent
carries the unit surcharge δ(p) = 1; the factor is printed as the route
says (page 10, first display of § 4), and the inference is the route's:
the display is the same for every w, Archimedean included, and the
note's own measure exp(−C_0 m^{2/3}(log H)^{4/3}) is not polynomial in H
and prints no exponent to compare.
[[../wiki/research/spine_potential/g1_tower_kill_l527/leads/tschakaloff_ramp_seed_irrationality/_index|tschakaloff_ramp_seed_irrationality]]
lists the note among the instruments whose hypothesis on q forces
|q|_∞ ≤ 1 and calls it the companion burn-guard that "fires verbatim at
w = 2 on h/c > log₂3 − 1 words": at K = Q, w = 2 and q = 3^c/2^{c+h}
the printed hypothesis |q|_v ≤ 1 for all v ≠ w is 3^c < 2^{c+h}, as the
lead says, and the lead records that such words fail its DIV*
condition on
[[../wiki/theory/g1_tower/L601_tape_infinitude_form/_index|L601]], so the
application is vacuous for its kill. No claim consumes the note; the
Izvestiya and 2010 cards name it as the Rochev paper they are not.

**Read status: claims checked.** Theorem 1 with its setting and the
placing remarks (pages 1–3), the definitions of H(A) and H_w(A) with
Proposition 1 (pages 7–8) and the product-formula display of § 4
(page 10) were read clause by clause on the page images of those pages;
pages 4–6, 9 and 11 were read on the page images for structure.
No proof is verified: Lemmas 1–3 are quoted from the Izvestiya paper
without proof, and Proposition 1's two cases were not checked. The two
consumers' readings of the hypothesis on q and of the product-formula
factor agree with the print.

## Extracted result

- [[rochev_2011_finite_place_measures/theorem_1|Theorem 1: the one-big-place linear independence measure]].
