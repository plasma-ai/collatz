---
name: library/tschakaloff_1919_arithmetic_properties_theta_series
title: "Tschakaloff (1919): arithmetic properties of the series Σ x^ν a^{−ν(ν−1)/2}"
desc: |
  Tschakaloff (1919), Math. Ann. 80, 62–74: irrationality of
  Φ(x, a) = Σ x^ν a^{−ν(ν−1)/2}, the corpus's T_q(z) with q = a, z = x,
  at nonzero rational x for rational a = s/r with |s| > |r|^{(3+√5)/2}
  (Satz I, page 63), by a Hermite-type method whose optimized window
  (13)–(14), page 71, is the golden window γ < (3−√5)/2 the L601 and
  L527 q-difference leads cite via Zudilin (2005). Göttingen scan held
  (page images); claims checked for Satz I, Satz II and the window;
  proof read, not verified.
tags: []
sources: []
license: reserved
created: 2026-09-22T06:37:38Z
updated: 2026-09-22T06:39:09Z
---

# Tschakaloff (1919): arithmetic properties of the series Σ x^ν a^{−ν(ν−1)/2}

[[library/_index|..]]

[[library/tschakaloff_1919_arithmetic_properties_theta_series/tschakaloff_1919_arithmetic_properties_theta_series.pdf|tschakaloff_1919_arithmetic_properties_theta_series.pdf]]: ...

***

## Source and access

Ljubomir Tschakaloff, *Arithmetische Eigenschaften der unendlichen Reihe
Σ_{ν=0}^{∞} x^ν a^{−ν(ν−1)/2}*, Mathematische Annalen **80** (1919),
62–74. DOI [10.1007/BF01463235](https://doi.org/10.1007/BF01463235). The
title page (62) names the author "in Sofia" and page 74 is dated "Sofia,
den 2. Mai 1918". The held file is the Göttingen digitization centre's
scan of the volume,
`https://gdz.sub.uni-goettingen.de/download/pdf/PPN235181684_0080/LOG_0014.pdf`,
fetched 2026-09-22: 14 PDF pages, of which page 1 is the centre's cover
sheet (the work's record, Mathematische Annalen, Leipzig 1919, PPN
235181684_0080, LOG_0014, and its terms of use: access for noncommercial
educational, research and private purposes, publication and reproduction
reserved to the library's written permission) and pages 2–14 carry the
printed pages 62–74, one per PDF page, as page images with no text layer;
only the cover sheet has text. Held as
[tschakaloff_1919_arithmetic_properties_theta_series.pdf](tschakaloff_1919_arithmetic_properties_theta_series.pdf):
1,005,998 bytes, SHA-256
`64d3166b6755c4ac74af34523f8a00c76f85c224caa14c67fe3e51eeffa66290`.

## Digest and reading status

The article occupies printed pages 62–74, PDF pages 2–14 (printed page =
PDF page + 60); all thirteen pages were read on the page images for this
digest, the scan having no text layer. Page 62 states the task, to prove
arithmetic properties of the title's theta series, formulated precisely
in Satz I, and recalls the two Mathematische Annalen 76 (1915) papers on
Σ q^{ν²} x^ν: Bernstein–Szász (pages 295–300), who proved through a
generalization of Stern's theorem on the irrationality of continued
fractions that the series is irrational for nonzero rational x and
rational q = r/s with r ≠ 0, |s| ≥ 2 and |s| ≥ |r|³, and Szász (pages
485–489), who proved the same under the same hypotheses without the
continued-fraction expansion and extended it to complex rational q and x
(pages 62–63). The footnote on page 62 records the substitution
a = 1/q², x = qy carrying the title series to Σ_{ν≥0} q^{ν²} y^ν, the
right half of the ordinary theta series. Page 63 announces a method
owing nothing to the continued-fraction expansion, likened to the
classical proof of the transcendence of e and said to give better
results than the earlier methods.

**Satz I (page 63).** Let a = s/r be a rational number whose numerator
and denominator satisfy r ≠ 0 and |s| > |r|^{(3+√5)/2}. Then the entire
transcendental function (2) Φ(x, a) = Σ_{ν≥0} x^ν a^{−ν(ν−1)/2} takes an
irrational value at every nonzero rational x. The statement carries no
coprimality clause; page 69 takes r and s coprime, which loses nothing,
since dividing s and r by a common factor g ≥ 1 preserves the hypothesis
(g^{(3+√5)/2} ≥ g). The hypothesis forces |s| ≥ 2 and |a| > 1, the
standing assumption under which §1 opens on page 64 with u_ν = a^{ν−1}
and Φ(x, a) = 1 + Σ_{ν≥1} x^ν/(u_1 ⋯ u_ν), convergent for every x.
Φ(x, a) is the corpus's Tschakaloff series T_q(z) with q = a and z = x,
term for term: the index starts at ν = 0, the exponent is ν(ν−1)/2, the
first two terms are 1 and x.

**Satz II (page 63).** Let q = r'/s' be a rational number with r' ≠ 0
and |s'| > |r'|^{(3+√5)/2}. Then (1') Σ_{ν≥0} q^{ν²} y^ν is irrational at
every nonzero rational y. Pages 63–64 derive it from Satz I by the
substitution a = 1/q², x = qy, under which rational q and y give
rational a and x and a q meeting the hypothesis of Satz II gives an a
meeting the hypothesis of Satz I, and note that Satz II contains the
Bernstein–Szász result because (3+√5)/2 < 3.

**The window (pages 70–71).** The proof's size estimate (11) bounds the
small side of the key identity (10) by
R = M |B| |r|^ν |ρ|^λ |a|^{−μ(λ−1)} 2^μ |α|^{λ+μ} |a|^{μ(μ−1)/2}, with
M = Φ(|α|, |a|) and ν = n(n−1)/2 − μ(λ−1), and takes λ = [βμ] for a
fixed β > 1. For |r| = 1, that is for an integer a, R → 0 for every
β > 1 because |s| > 1. For |r| > 1, with τ = log|s|/log|r|, the
limit of (1/μ²) log R is negative exactly when (12)
τ > (β² + 2β)/(2β − 1); the best β is (1+√5)/2, at which (12) becomes
(13) τ > (3+√5)/2 = 2.6180… and equivalently (14) |s| > |r|^{(3+√5)/2},
the hypothesis of Satz I; conversely, under (14) and λ = [((1+√5)/2) μ],
R → 0 as μ → ∞ in both cases. In the parameters of the consumers and of
[[library/zudilin_2005_tschakaloff_irrationality/_index|Zudilin (2005)]],
a = q = q_1/q_2 with q_1 = s and q_2 = r, so τ = 1/γ for
γ = log|q_2|/log|q_1|, and (13) reads γ < (3−√5)/2 = γ_0, that is
ω = 1/(1−γ) < φ: the golden window the consumers cite. The letter β
names a different ratio in each text: in the print it is λ/μ, the order
of the zero of the auxiliary polynomial at 0 against the number μ of its
geometric zeros, restricted to β > 1 and optimized at (1+√5)/2, and the
right side of (12) tends to 3, the Bernstein–Szász exponent, as β → 1;
in Zudilin's note it is the shift ratio m/n, optimized at (√5−1)/2, with
β = 0 the Szász slice. The two constructions were not compared here
beyond this.

**The construction (pages 64–73), read but not verified.** §1 (pages
64–65): multiplying (2) by u_1 ⋯ u_k = a^{k(k−1)/2} splits Φ(x, a) into
a polynomial of degree k in x and a tail x^k θ_k Φ(|x|, |a|) with
|θ_k| < 1, display (4); a combination with constants c_0, …, c_n gives
the basic identity (5), written (5') as
P Φ(x, a) = F(x) + (c_0 θ_n x^n + ⋯ + c_n θ_0) Φ(|x|, |a|) with
F = f + f_1 + ⋯ + f_n, where f(x) = c_0 x^n + ⋯ + c_n is free and (6)
gives f_k(x) = a^{k(k−1)/2} {c_0 (a^k x)^{n−k} + ⋯ + c_{n−k}}. §2 (pages
65–66) assumes α = σ/ρ nonzero rational with Φ(α, a) rational, so that
A + B Φ(α, a) = 0 for integers A and B ≠ 0 (7), applies (5') at x = 0
and x = α to reach (9)
0 = A F(0) + B F(α) + B (c_0 θ_n α^n + ⋯ + c_n θ_0) Φ(|α|, |a|), and
fixes f(x) = x^λ Π_{k=1}^{μ} (x − a^{k−1} α) with λ + μ = n and
λ − 1 > μ > 1. §3 (pages 66–69) is exponent bookkeeping ending in the
italic conclusion on page 69: A F(0) + B F(α) is a polynomial in a and
α with integer coefficients, of degree n(n−1)/2 in a and λ in α, every
exponent of a in it at least e_μ = μ(λ−1). §4 (pages 69–73) divides (9)
by a^{μ(λ−1)} and clears by r^ν ρ^λ, so that the left side of (10) is an
integer; part 1 (pages 70–71) is the size estimate above; part 2 (pages
71–73) shows that integer nonzero for large μ by a valuation argument at
a prime p dividing s: with t, u, v, w the exponents of p in s, σ, ρ and
B (page 72), the first term of the sum (16) carries p to the exponent
μ(λ−1) t + λ u + w exactly and every other term to a higher one, so the
sum is nonzero, (10) is impossible and Satz I follows (page 73). The
nonvanishing thus rests on ultrametric domination at a prime of s, not
on an Archimedean lower bound.

**Page 74.** A closing remark states that all results and the proof
remain valid, mutatis mutandis, over an imaginary quadratic field in
which factorization into primes is unique, "integer" and "rational" then
meaning the field's integers and elements and "irrational" a number
outside the field; the field must be imaginary because the impossibility
of (10) needs every nonzero integer of the field to have absolute value
at least 1. Complex rational numbers and the field of the third roots of
unity are the named examples. The paper is dated Sofia, 2 May 1918. No
linear-independence statement appears anywhere in the article: (7) is
the two-term relation A Φ(0, a) + B Φ(α, a) = 0, that is irrationality,
and the article has no Satz beyond I and II.

**Hooks.**
[[research/g1_tower/tape_infinitude_form_l601/leads/qdiff_tschakaloff_transposition/_index|L601's qdiff_tschakaloff_transposition lead]]
lists the paper as its item T2, carried through Zudilin's attribution
and recorded there as claims checked here and not consumed by the lead,
which uses Zudilin's re-proof (its T1); its bibliographic line, Math. Ann. 80 (1919) 62–74, matches
the print (volume LXXX in the page-65 footer, pages 62–74 in the running
heads, the year on the scan's record sheet), and its debt D1 names
Bundschuh 1974 alone. Its sentence that Zudilin's approximants are
Tschakaloff's own is Zudilin's attribution; the print's linear form is
the one described above, and whether it coincides with Zudilin's
displays (3)–(10) under a change of parameters was not checked here.
[[research/spine_potential/g1_tower_kill_l527/leads/qdifference_window_correction/_index|L527's qdifference_window_correction lead]]
transcribes Zudilin's theorem, the window γ < γ_0 with a measure, and
records the construction as credited by Zudilin to Tschakaloff 1919 and
Bundschuh 1974 (Satz 2); the print agrees on the window, (13)–(14), and
on the Archimedean setting with nonzero rational x, and carries no
measure: Satz I is a bare irrationality statement, and the quantitative
form is Bundschuh's.
[[research/spine_potential/g1_tower_kill_l527/leads/cut_criterion_wall/_index|The cut_criterion_wall lead]]
names the pair as the source of the golden window ω < φ to which its
two-form fence is corrected; the print's window is (14), which is
ω < φ in the window-correction lead's dictionary. The
[[library/zudilin_2005_tschakaloff_irrationality/_index|Zudilin (2005) card]]
records, from the note's introduction, that Tschakaloff proved the
irrationality and linear independence of the values; the note's
reference [10], its only Tschakaloff item, is this article, and the
article proves irrationality only (Satz I, Satz II and the page-74
extension). The linear-independence results the corpus knows from
[[library/vaananen_2009_arithmetic_properties_qseries/_index|Väänänen (2009)]]
are attributed there to Tschakaloff's 1921 sequel, which is not held.
This difference between the note's introduction and the print is
recorded here; the Zudilin card now records that credit as the
introduction's (page 1), the held print proving irrationality alone
(Satz I and Satz II, page 63), and links this card. Bundschuh's 1974
sharpening (Portugal. Math. 33) is not held. The series f of
[[library/vaananen_wallisser_1989_tschakaloff_independence/_index|Väänänen–Wallisser (1989)]]
is the same family, T_q(z) = f(qz) as that card records. No claim
consumes this paper.

**Read status: claims checked.** Satz I and Satz II with the definition
(2) (page 63), the substitution footnote (page 62), the window displays
(11)–(14) with the definitions of R, τ and λ = [βμ] (pages 70–71) and
the page-74 field remark were read clause by clause on the page images
(PDF pages 2–14, printed 62–74). The proof (pages 64–73) was read
through for the shape of the construction recorded above and is not
verified; no result page is extracted; the journal's printed volume was
not inspected beyond the scan; Bundschuh 1974, Tschakaloff 1921 and the
two 1915 papers are not held.
