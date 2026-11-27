---
name: garaev_2018_steklov
title: "Garaev (2018): subgroup elements in arithmetic progressions mod p"
desc: |
  Garaev (2018), Trudy MIAN 303, 59-66 (Russian original, read; English
  translation Proc. Steklov Inst. Math. 303, 50-57, not held): Theorem 1,
  for a large prime p, a subgroup G of F_p^*, an interval I mod p with
  |I| < p and any x_0, |x_0 G ∩ I| = (1 + O(p^{-eps/2})) |G||I|/p + O(R)
  with R = (|I|^{1/2} + |G|^{1/2} + |I|^{1/2}|G|^{3/8} p^{-1/8}) p^eps;
  Theorem 2 bounds solutions of x^d = lambda mod p in short intervals by
  p^{1/3 - 1/390 + o(1)}. Statements checked; proofs not read.
tags: []
sources: []
license: reserved
created: 2026-09-09T20:44:20Z
updated: 2026-11-25T19:48:58Z
---

# Garaev (2018): subgroup elements in arithmetic progressions mod p

[[_index|..]]

[[garaev_2018_steklov/theorem_1|theorem_1]]: Theorem 1 (page 60 of the Russian original): for a large prime p, a
subgroup G of F_p^*, an interval I = {L + 1, ..., L + N} mod p with N < p,
any x_0 in F_p^* and any fixed eps > 0, |x_0 G ∩ I| =
(1 + O(p^{-eps/2})) |G||I|/p + O(R) with R = (|I|^{1/2} + |G|^{1/2} +
|I|^{1/2}|G|^{3/8} p^{-1/8}) p^eps; the abstract states the (1 + o(1)),
p^{o(1)} form the corpus transcribes.

***

## Source and access

M. Z. Garaev, *О распределении элементов подгрупп в арифметических
прогрессиях по простому модулю* (On distribution of elements of subgroups
in arithmetic progressions modulo a prime), Trudy Matematicheskogo
Instituta imeni V. A. Steklova **303** (2018), 59–66, in the volume
*Harmonic analysis, approximation theory, and number theory*, collected
papers dedicated to S. V. Konyagin's 60th birthday (Math-Net.Ru record);
UDC 511.34; received 26 December 2017; DOI
[10.1134/S0371968518040064](https://doi.org/10.1134/S0371968518040064),
printed on the first page. English translation: *On Distribution of
Elements of Subgroups in Arithmetic Progressions Modulo a Prime*,
Proceedings of the Steklov Institute of Mathematics **303** (2018), no. 1,
50–57, DOI
[10.1134/S0081543818080060](https://doi.org/10.1134/S0081543818080060)
(Crossref record; print issue dated November 2018). The author's
affiliation is the Centro de Ciencias Matemáticas, Universidad Nacional
Autónoma de México, Morelia.

The inspected copy is the Russian original as distributed by Math-Net.Ru
([record](https://www.mathnet.ru/eng/tm3942), file
`https://www.mathnet.ru/php/getFT.phtml?jrnid=tm&paperid=3942&what=fullt&option_lang=rus`).
The copy read was `garaev_2018_steklov.pdf` (189,168 bytes). It has 8 pages,
running head "ТРУДЫ МАТЕМАТИЧЕСКОГО ИНСТИТУТА ИМ. В.А. СТЕКЛОВА, 2018, т. 303,
с. 59–66", first page marked "© М.З. Гараев, 2018"; a dvips/Distiller file with
a reliable text layer, the consumed statements also read on the page images of
pages 59–60. The pages read carry no usage notice beyond that copyright line.
The English translation was not inspected: its wording and the page placement of
each statement are not recorded here, and every locator below is the Russian
original's.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Digest and reading status

Setting (page 59). F_p is the residue field modulo a large prime p, its
elements identified with {0, 1, ..., p - 1}; G is a subgroup of the
multiplicative group F_p^*; I = {L + 1, ..., L + N} (mod p) is an
interval of N = |I| < p elements; x_0 in F_p^*. The paper asks for the
asymptotic behavior and upper bounds of |x_0 G ∩ I|, the number of
elements of the coset x_0 G falling in I, and recalls (displays (1)-(2),
pages 59-60) that a bound Δ on the exponential sums over G gives
|x_0 G ∩ I| - |G||I|/p ≪ Δ log p, a route that other methods beat in
some parameter ranges (the book of Konyagin and Shparlinski and the
cited papers). Notation (page 60): A ≲ B means |A| < |B| p^{o(1)}, that
is, for every ε > 0 there is a constant c = c(ε) with |A| < c |B| p^ε.

[[garaev_2018_steklov/theorem_1|Theorem 1]] (page 60): for any
x_0 in F_p^* and any fixed constant ε > 0,
|x_0 G ∩ I| = (1 + O(p^{-ε/2})) |G||I|/p + O(R), where
R = (|I|^{1/2} + |G|^{1/2} + |I|^{1/2}|G|^{3/8} p^{-1/8}) p^ε. The
abstract (page 59) states the result for an arithmetic progression
I ⊂ F_p (its phrase, in this card's translation from the Russian) in
the form |G ∩ I| = (1 + o(1)) |G||I|/p + R with
|R| < (|I|^{1/2} + |G|^{1/2} + |I|^{1/2}|G|^{3/8} p^{-1/8}) p^{o(1)}.
Theorem 2 (page 60): for d in N and an integer λ coprime to p, with
T_p(d, λ, I) the number of solutions of x^d ≡ λ (mod p), x in I, if
d|I| < p then T(d, λ, I) ≲ p^{1/3 - 1/390}, sharpening the
p^{1/3 - c} of Cilleruelo and Garaev with an unspecified absolute c.
Corollary 1 (page 61): for a fixed non-constant f in Z[x] without
multiple roots in C, the number J_p(f) of solutions of
x^{f(x)} ≡ 1 (mod p), x in N, x <= p, satisfies
J_p(f) < p^{1/3 - 1/390 + o(1)} as p → ∞. Corollary 2 (page 61): the
number J_p of solutions of x^x ≡ 1 (mod p), x in N, x <= p - 1,
satisfies J_p ≲ p^{15/46}. The lemmas (section 3, pages 61-63) and the
proofs of Theorem 1 (section 4, pages 63-64) and Theorem 2 (section 5,
pages 64-65) rest on Lemma 1 (an exponential-sum bound over G for
|G| < p^{1/2}, derived from the sixth-moment energy bound T_3 ≲ |G|^4
of Murphy, Rudnev, Shkredov and Shteinikov [9]), Lemma 2 (a special
case of Theorem 17 of Bourgain, Garaev, Konyagin and Shparlinski [3]),
Lemma 3 (from Montgomery's Ten lectures, Ch. 1, Theorem 1) and Lemma 4
with Corollary 3; none was read.

The corpus consumes Theorem 1, in the abstract's form, and displays (1)-(2)
on research pages only. The passage introducing displays (1)-(2) calls the
deduction "the standard procedure" ("следуя стандартной процедуре", page 59).
[[../wiki/theory/models_computation/guarded_mod8/L1235_large_order_finite_reader_normality/_index|L1235's
card]] credits it as the completion step from a bound on sums over a subgroup
to the count of a coset in an interval, which its proof writes out, and
[[../wiki/research/models_computation/guarded_mod8_termination/configuration_frontier|the
configuration frontier's wall-supply paragraph]] applies display (2) with
Theorem 1.1 of
[[kowalski_2024_exponential_sums_small_subgroups/_index|the Kowalski card]] to
read a prime-denominator variant of L1235, a reading of its own that is not
independently reviewed.
[[../wiki/research/g2_divergence/coset_minimum_reduction_l419/leads/dlog_avoidance_count/_index|L419's
dlog_avoidance_count lead]] transcribes it ("displayed statement
and exponents transcribed from the publisher source") as the
"directly consumable count", names the inputs from Cilleruelo and
Garaev, Murphy, Rudnev, Shkredov and Shteinikov, and Bourgain, Konyagin,
Shparlinski and Garaev, records that the o(1), p^{o(1)} and large-p
threshold are not explicit so that no evaluation of the display is a
certified numerical bound, notes that multiplying a coset g G by g^{-1}
turns an interval into an arithmetic progression, and fences the display
against composite moduli; its
[[../wiki/research/g2_divergence/coset_minimum_reduction_l419/leads/dlog_avoidance_count/evidence/_index|evidence]]
script evaluates "the displayed core of Garaev's prime-field bound" at
prime conductors and labels the numeric column the displayed shape,
never a certified bound. The
[[../wiki/research/g2_divergence/coset_minimum_reduction_l568/leads/dlog_avoidance_count/_index|L568
copy of the lead]] names "Garaev and Cilleruelo-Garaev subgroup-interval
estimates", records Theorem 1 as the only count checked against the print,
with its error-term exponents 1/2, 1/2, 3/8, 1/8, and fences it as a
prime-modulus theorem that does not apply at its composite conductors, and
[[../wiki/research/g2_divergence/coset_minimum_reduction_l568/leads/effective_density_calibration/_index|effective_density_calibration]]
names the lead's counts as mod-p and residue-ring native, not
prime-power x2,x3 results. No claim consumes the paper. Against the
print: the lead's display is the abstract's form; the theorem itself is
stated for the coset x_0 G and an interval I of fewer than p elements,
with the error written (1 + O(p^{-ε/2})) and O(R) for a fixed ε > 0, so
the coset and interval reading the lead derives is already the printed
hypothesis, and the implied constants depend on ε with no stated
threshold for p, as the lead says. The related cards are
[[bourgain_konyagin_shparlinski_2012_cosets_small_subgroups/_index|Bourgain-Konyagin-Shparlinski
(2012)]] and
[[bourgain_glibichuk_konyagin_2006_exponential_sums_prime_fields/_index|Bourgain-Glibichuk-Konyagin
(2006)]]; the Cilleruelo-Garaev and Murphy-Rudnev-Shkredov-Shteinikov
papers are not carded.

**Read status: claims checked.** The abstract, the setting and notation
of pages 59-60 with displays (1)-(2), Theorems 1 and 2 (page 60) and
Corollaries 1 and 2 (page 61) were read clause by clause on the page images
and text layer of the Russian original; Lemmas 1-4, Corollary 3 and the
proofs (pages 61-65) were not read; the English translation was not
inspected, so its wording and page placement of Theorem 1 are unverified.

## Extracted result

- [[garaev_2018_steklov/theorem_1|Theorem 1: the coset-interval count with its error term R]].
