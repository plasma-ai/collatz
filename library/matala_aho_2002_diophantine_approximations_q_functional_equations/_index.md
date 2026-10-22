---
name: matala_aho_2002_diophantine_approximations_q_functional_equations
title: "Matala-aho (2002): On Diophantine approximations of the solutions of q-functional equations"
desc: |
  Matala-aho (2002), Proc. Roy. Soc. Edinburgh A 132: dimension bounds
  at any place from linear forms with q-power growth (Theorem 3.1; Theorem
  3.3 adds a measure) and for values of solutions of q-functional equations
  (Theorem 4.1, with a measure only when d = 2). Debt D3 of the L527 and
  L601 q-difference leads: place-general, but Theorem 4.1 gives no window
  for the Tschakaloff series; its 2-adic windows at log₂3 (Corollary 4.5,
  Example 4.6) are for another class. PDF read; claims checked.
tags: []
sources: []
license: reserved
created: 2026-10-19T00:02:07Z
updated: 2026-10-19T07:38:05Z
---

# Matala-aho (2002): On Diophantine approximations of the solutions of q-functional equations

[[_index|..]]

***

## Source and access

Tapani Matala-aho, *On Diophantine approximations of the solutions of
q-functional equations*, Proceedings of the Royal Society of Edinburgh
Section A: Mathematics **132** (2002), no. 3, 639–659. DOI
[10.1017/S0308210500001827](https://doi.org/10.1017/S0308210500001827). The
publisher's record on Cambridge Core
(`https://www.cambridge.org/core/journals/proceedings-of-the-royal-society-of-edinburgh-section-a-mathematics/article/on-diophantine-approximations-of-the-solutions-of-qfunctional-equations/3FC675A0C4109585644020B313981B72`,
read 2026-10-19) gives that volume, issue, page range and DOI, the issue date
June 2002, online publication on 12 July 2007, and the line "Copyright ©
Royal Society of Edinburgh 2002"; it names no license and offers the article
only for purchase.

The file read is the PDF at `http://cc.oulu.fi/~tma/TAPANI16.pdf`; the
author's publication list (`https://math.aalto.fi/~matalat2/JULKAISUJA.html`,
read 2026-10-19) links a file of the same name from its entry [16] for this
paper and states no terms. It is the publisher's typeset PDF of the print,
not a preprint: 21 pages carrying the printed pages 639–659, whose document
properties give a 2007 creation date, the year of the publisher's online
release. Its first page prints the running head "Proceedings of the Royal
Society of Edinburgh, 132A, 639–659, 2002", the title, the author's name and
Oulu affiliation, "(MS received 25 April 2000; accepted 6 August 2001)", the
abstract, the page number 639 and
at its foot "© 2002 The Royal Society of Edinburgh"; the last page ends
"(Issued 21 June 2002)". Title, author, affiliation, volume and page range
agree with the Cambridge Core record. The pages carry no download stamp. The
text layer garbles some symbols (Φ comes out as ©), so displays were read on
the page images. The term is read from the printed notice, "© 2002 The Royal
Society of Edinburgh", and the publisher's record above, which names no
license.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Digest and reading status

The 21 pages carry printed pages 639–659 in order, so printed page N is file
page N − 638; every page number below is a printed page. All 21 pages were
read on the page images.

**Conventions (page 641).** 𝕂 is a number field of degree κ. At a finite
place v over p, |p|_v = p^{−1}; at an infinite place |·|_v is the ordinary
absolute value; ‖α‖_v = |α|_v^{κ_v/κ} with κ_v = [𝕂_v : ℚ_v], so that the
product formula (2.1) holds. The height is H(α) = ∏_v max{1, ‖α‖_v}, extended
to vectors by the maximum over coordinates. For β = (β_1, …, β_d) ∈ 𝕂^d,
K_v(β) = ∏_{w≠v} max_{i=1,…,d} ‖β_i‖_w and
L_v(β) = min_{i=1,…,d} max_{j≠i} ‖β_j‖_v K_v(β), the second largest ‖β_j‖_v
times K_v(β). For q ∈ 𝕂* with ‖q‖_v ≠ 1,

    λ = λ_q = log H(q) / log ‖q‖_v,

with λ_{1/q} = −λ_q and |λ_q| ≥ 1; λ_q ≤ −1 whenever |q|_v < 1, with equality
when moreover |q|_w ≥ 1 at every other place w.

**The measure engine (Section 3, pages 642–648).** The data are linear forms
R_n = P_{n,1}α_1 + ⋯ + P_{n,m}α_m (3.1) in numbers α_i ∈ 𝕂_v, "complex or
p-adic", with coefficients in 𝕂 bounded at every place w by P_w(n) (3.2), the
form bounded at v by R_v(n) (3.3), and the m × m determinant of m consecutive
coefficient vectors nonzero for n ≥ n_0 (3.4). Theorem 3.1 (page 642): fix a
place v and q ∈ 𝕂* with ‖q‖_v < 1; if (3.2)–(3.4) hold with
P_w(n) = c_w^{a(n)} max{1, ‖q‖_w}^{p(n)}, c_w ≥ 1, ∏_w c_w < ∞, and
R_v(n) = c_1^{a(n)} ‖q‖_v^{r(n)}, where r(n) → ∞, r(n)/a(n) → ∞ and
r(n)/p(n) → l > 1, and some α_i is nonzero, then the dimension d of the
𝕂-span of α_1, …, α_m satisfies d ≥ l/(−λ_q) (3.5). Theorem 3.2 recalls
Nesterenko's real-place estimate for comparison. Theorem 3.3 (page 643): with
(3.8) a(n) = an, p(n) = An², r(n) = Bn² and

    B + (d − 1)λA > 0   (3.9),

there are constants C, D, L_0 > 0 with
|β_1α_1 + ⋯ + β_dα_d|_v > C / ((K L^ω)^{κ/κ_v} L^{D(log L)^{−1/2}}) (3.10)
for every nonzero β ∈ 𝕂^d, where {α_1, …, α_d} is a basis of the span,
L = max{L_v(β), L_0}, K = K_v(β), μ = B/(B + (d − 1)λA) and ω = μ − 1.
Corollaries 3.4–3.7 (page 644) specialize it: 3.4 to 𝕂 = ℚ and coprime
integer coefficients; 3.5 to α_1 = 1; 3.6 to m = 2, α_1 = 1, α_2 = α, giving
|α − β|_v > C/((K L^ω)^{κ/κ_v} L^{D(log L)^{−1/2}}) with μ = B/(B + λA) under
B + λA > 0; 3.7 to rational approximation over ℚ; (3.15) gives the
height form. The proof (pages 645–648) applies the product formula to a
nonzero determinant; the "Diophantine seesaw" (3.22) and the estimates
through (3.28) on page 647 close the proof of (3.10).

**q-functional equations (Section 4, pages 648–652).** The equation is

    t^s M F(q^m t) = P_{0,1}F(q^{m−1}t) + ⋯ + P_{0,m}F(t)   (4.1),

of lowest order m ≥ 2, with s ≥ 1, M and P_{0,i} polynomials in q and t over
𝕂, r = deg_t M and r_i = deg_t P_{0,i}. The print sets

    A = max_{j=2,…,m} {r_1, ((j − 1)(s + r) + r_j)/(2j)},   B = s/2,

and supposes B > A (4.2). Theorem 4.1 (page 648): let v be a place of 𝕂 and
q, t ∈ 𝕂* with B + λA > 0, |q|_v < 1, and M(q, q^k t) ≠ 0 and
P_{0,m}(q, q^k t) ≠ 0 for every k ∈ ℕ; if F solves (4.1) with
|F(q^n t)|_v < c_11^n for all n (4.3) and F(t), F(qt), …, F(q^{m−1}t) (4.4)
are not all zero, then their 𝕂-span has dimension d ≥ 2, and if d = 2 any two
of them that are linearly independent over 𝕂 have measure ω = μ − 1 with
μ = B/(B + λA). The proof (pages 655–657) builds the approximation forms from
the recurrences of Section 5 (Theorems 5.1–5.2, pages 652–655) and feeds them
to Theorems 3.1 and 3.3. Example 4.3 (page 649): the equation
t²F(q³t) = −F(q²t) + tF(qt) + F(t) under −4/3 < λ ≤ −1, with
μ = 4/(4 + 3λ), and over ℚ with q = 1/d or q = p^l, λ = −1 and ω = 3 "for the
real or p-adic numbers". Corollary 4.5 (page 650): for the equation
tF(q^m t) = PF(q^{m−1}t) + ⋯ + SF(t) (4.9) with constants P, …, S ∈ 𝕂 and
S ≠ 0, the conclusion of Theorem 4.1 holds under −1 − 1/(m − 1) < λ ≤ −1,
with μ = m/(m + (m − 1)λ); when the polynomial T(x) = Px^{m−1} + ⋯ + S has
T(1) = 0, (4.9) has the entire solution
F(t) = Σ_n q^{m n(n−1)/2} t^n / ∏_{i=1}^n T(q^i) (4.11). Example 4.6
(page 650) rewrites this with q = 1/s and Q(x) = x^k T(1/x): for
F(z) = Σ_n z^n / (s^{(m−k)n(n−1)/2} ∏_{i=1}^n Q(s^i)) (4.12), |s|_v > 1,
k ≤ m − 1 and 1 ≤ λ_s < 1 + 1/(m − 1), the same dimension bound holds, with
μ = m/(m − (m − 1)λ_s). Its statement prints no condition on Q(1); the
derivation it comes from has T(1) = 0, hence Q(1) = 0, and this card reads it
so. Example 4.7 (pages 651–652) compares Corollary 4.5 at the archimedean
place with Amou–Katsurada–Väänänen and Stihl.

**The window at the Collatz parameters, this card's arithmetic.** For 𝕂 = ℚ,
v = 2 and q = 2/3, or any power (2/3)^a, the page-641 definitions give
‖q‖_2 = 2^{−a} and H(q) = 3^a, so λ = −log₂3 ≈ −1.58496, and the window
B + λA > 0 of Theorem 4.1 reads B/A > log₂3. Three consequences follow from
the printed A and B:

- *Order three and up.* The j = m term gives A ≥ (m − 1)s/(2m), so
  B/A ≤ m/(m − 1) ≤ 3/2 < log₂3 when m ≥ 3: no equation of order at least
  three reaches λ = −log₂3.
- *Order two.* B/A > log₂3 holds exactly when r_1 < s/(2 log₂3) ≈ 0.3155 s
  and r + r_2 < (2/log₂3 − 1)s ≈ 0.2619 s. Corollary 4.5 at m = 2 (r = r_1 =
  r_2 = 0) has window −2 < λ ≤ −1, which contains −log₂3, with
  μ = 2/(2 − log₂3) ≈ 4.819. Its entire solution with T(1) = 0 is
  F(t) = Σ_n q^{n(n−1)} t^n / (P^n ∏_{i=1}^n (q^i − 1)), and Example 4.6 at
  m = 2 is the same series in s = 1/q (k = 1, Q(x) = P(1 − x)), whose window
  1 ≤ λ_s < 2 contains λ_s = log₂3 for s = 3/2: q-exponential-type series,
  with the q-factorial in the denominator.
- *The Tschakaloff series.* φ(t) = Σ_n q^{n(n+1)/2} t^n with |q|_v < 1, the
  series the L527 leads and the Amou–Matala-aho–Väänänen card study, satisfies
  φ(t) = 1 + qtφ(qt) and so the second-order equation
  q²tφ(q²t) = (1 + qt)φ(qt) − φ(t); it satisfies no homogeneous equation of
  first order, since it is entire and not a polynomial, hence not rational.
  Here s = 1, r = 0, r_1 = 1 and r_2 = 0, so A = 1 > B = 1/2: (4.2) fails
  and B + λA < 0 for every λ ≤ −1. Multiplying the equation by a polynomial
  keeps r_1 ≥ s. Theorem 4.1 therefore gives no statement about the
  Tschakaloff series at any place. Example 4.6 read with a constant Q = c
  (k = 0) would produce such a series, Σ_n (z/c)^n (s²)^{−n(n−1)/2} at
  m = 2, but that series solves an inhomogeneous equation of first order, not
  (4.9), and the page-650 derivation excludes it.

These are re-evaluations of the printed definitions, not statements of the
print, which says nothing about the pair (3, 2). What the paper offers a
Tschakaloff consumer is Theorem 3.3 with Corollary 3.6: a measure at any place
from approximation forms that meet (3.2)–(3.4) with (3.8) and B + λA > 0. At
q = 2/3 and v = 2 it asks for forms with B/A > log₂3; the paper constructs
none for the Tschakaloff series.

**Prospective consumers.** No theory page consumes the paper; the research
pages below name it as debt D3 or as context, and this reading changes none
of them.
[[../wiki/research/g1_tower/tape_infinitude_form_l601/leads/qdiff_tschakaloff_transposition/_index|L601's
qdiff_tschakaloff_transposition lead]] lists it as item T6, debt D3, unread
there, and takes from this card that the place-generality holds at the
statement level, since Theorems 3.1, 3.3 and 4.1 are stated at an arbitrary
place v of the number field and Example 4.3 names the real and p-adic cases,
and that Theorem 4.1 gives no window for the Tschakaloff series.
[[../wiki/research/spine_potential/g1_tower_kill_l527/leads/qdifference_window_correction/_index|L527's
qdifference_window_correction lead]] cites this card for D3: the displays
(3.22)–(3.28) that Amou–Matala-aho–Väänänen cite as the engine are the closing
step of the proof of Theorem 3.3 on page 647, transcribed above, and for the
Tschakaloff series Theorem 4.1 gives no window at all. Read literally, the
lead's reopening event R1
("D2/D3 contain a p-adic window covering ω_2 = log₂3") is met by
Corollary 4.5 and Example 4.6 at m = 2, for the q-exponential-type class
rather than for values on the theta ladder; which reading R1 intends is the
lead's to say.
[[../wiki/research/spine_potential/g1_tower_kill_l527/leads/tschakaloff_ramp_seed_irrationality/_index|The
tschakaloff_ramp_seed_irrationality lead]] records the same answer in its
shelf entry: carded, with no window for the Tschakaloff series.
[[../wiki/research/spine_potential/g1_tower_kill_l527/routes/countable_family_exclusion_map/_index|The
countable_family_exclusion_map route]] names the paper as companion to the
Amou–Matala-aho–Väänänen retrieval for 2-adic linear independence of same-q
Tschakaloff values in distinct cosets: the paper has no multi-point statement;
Theorem 4.1 concerns the values of one solution along one q-orbit, F(t), …,
F(q^{m−1}t), and concludes only d ≥ 2, with the measure ω = μ − 1 when
d = 2.
[[../wiki/research/spine_potential/g1_tower_kill_l527/routes/qlane_fold_program/_index|The
qlane_fold_program route]] calls it "the place-general measure framework",
which is Theorem 3.3; the printed ceilings the same sentence lists ("at
integer q, at the archimedean place") describe the Mahler-method prints named
before it, not this paper, whose q is any element of the number field with
|q|_v < 1 at any place. Only its Section 4 equations have fixed polynomial
coefficients, so coefficient streams lie outside Theorem 4.1; Theorem 3.3
takes any approximation forms that meet (3.2)–(3.4) with (3.8), and the paper
constructs none for coefficient streams. The
[[amou_matala_aho_vaananen_2007_siegel_shidlovskii_qdifference/_index|Amou–Matala-aho–Väänänen
(2007)]] card records the citation of [Mat, (3.22)–(3.28)] on that paper's
page 323.

**Read status: claims checked** for the conventions of page 641 (absolute
values, ‖·‖_v, product formula, heights, K_v, L_v, λ_q and its properties),
Theorem 3.1 with (3.1)–(3.5) (page 642), Theorem 3.3 with (3.8)–(3.10) and
Corollaries 3.4–3.7 with (3.15) (pages 643–644), the location and role of
(3.22)–(3.28) (page 647), Theorem 4.1 with (4.1)–(4.4) (page 648), Example 4.3
(page 649), and Corollary 4.5 with (4.9)–(4.11) and Example 4.6 with (4.12) and
(4.13) (page 650), all read clause by clause on the page images and compared
with the consumers' records above. Read as exposition, not verified: the
proofs of Section 3 (pages 645–648), Section 5 (pages 652–655) and Section 6
(pages 655–658), Questions 4.2, Example 4.4 and Example 4.7. No proof is
verified and no result page is extracted.
