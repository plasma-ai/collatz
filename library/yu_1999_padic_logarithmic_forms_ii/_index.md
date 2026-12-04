---
name: yu_1999_padic_logarithmic_forms_ii
title: "Yu (1999): p-adic logarithmic forms and group varieties II"
desc: |
  Kunrui Yu (1999), Acta Arith. 89, 337–378: part II of the p-adic
  logarithmic forms and group varieties series, refining the 1998 part I.
  Theorem 1 (pages 338–339) bounds ord_𝔭 Ξ, Ξ = α_1^{b_1} ⋯ α_n^{b_n} − 1
  ≠ 0, by C(n, d, 𝔭) h′(α_1) ⋯ h′(α_n) log B under (1.2) and (1.9) with
  the constant (1.10), which page 339 says lets part I's n^{n−1} become
  c_𝔭^{n−1}; Theorem 2 (page 339) is the δ-form. Theorem 1 supplies
  native terminal-carry height bounds and the rational 2-adic separation
  used in L10000 and L10004. Journal PDF held; claims checked, no proof
  verified.
tags: []
sources: []
license: LicenseRef-CC-BY
created: 2026-09-22T05:58:28Z
updated: 2026-10-28T08:57:57Z
---

# Yu (1999): p-adic logarithmic forms and group varieties II

[[_index|..]]

[[yu_1999_padic_logarithmic_forms_ii/yu_1999_padic_logarithmic_forms_ii.pdf|yu_1999_padic_logarithmic_forms_ii.pdf]]: ...

***

## Source and access

Kunrui Yu, *p-adic logarithmic forms and group varieties II*, Acta
Arithmetica **89** (1999), no. 4, 337–378. DOI
[10.4064/aa-89-4-337-378](https://doi.org/10.4064/aa-89-4-337-378). The
first page prints the running head "ACTA ARITHMETICA LXXXIX.4 (1999)" and
the author's affiliation (Hong Kong). The held file is the journal's PDF in
the Polish digital mathematics library,
`https://matwbn.icm.edu.pl/ksiazki/aa/aa89/aa8944.pdf`;
the publisher's article page for the DOI offers the article as an open-access
download under a CC-BY license, no version named (read 2026-10-02). It has 42
PDF pages carrying the printed pages 337–378, with a text layer (a dvipdfm
rendering of the typeset text, not a bitmap scan). Held as
[yu_1999_padic_logarithmic_forms_ii.pdf](yu_1999_padic_logarithmic_forms_ii.pdf).

## Digest and reading status

The paper is the second of Yu's series on p-adic logarithmic forms and
group varieties. Page 337 says that it continues part I, reference [10]
there, and that its purpose is to refine part I's results. Its results are
Theorems 1 and 2 of §1 (pages 338–339), both deduced in §14 and §15 (pages
377–378) from the central Theorem 7.1 (page 343), which §8–§13 (pages
344–377) prove through Proposition 9.1 (page 349) under the standing
assumption (7.5). §2 (pages 340–343) collects the new constants and two
lemmas; page 343 then says the paper relies on part I's §2♣–§6♣ and numbers
its own sections §7–§15 to match part I's, a club marking every part I
item, as in (8.9)♣ or Theorem 7.1♣ (page 340). Page numbers below are the
printed ones; PDF page k carries printed page k + 336.

Setting (pages 337–338). α_1, …, α_n (n ≥ 1) are non-zero algebraic numbers
in a number field K of degree d; 𝔭 is a prime ideal of O_K above the
rational prime p, with ramification index e_𝔭 and residue class degree f_𝔭;
ord_𝔭 α is the exponent of 𝔭 in the principal fractional ideal (α), with
ord_𝔭 0 = ∞. On this card 𝔭 is always the prime ideal and p the rational
prime below it, and a bare e is Euler's number, never the ramification
index e_𝔭; the print keeps the two apart by the fraktur subscript. Ξ =
α_1^{b_1} ⋯ α_n^{b_n} − 1 (1.1) with rational integers b_j, and Ξ ≠ 0. From
the foot of page 337 on, K is assumed to satisfy (1.2): ζ_3 ∈ K when p = 2,
and either p^{f_𝔭} ≡ 3 (mod 4) or ζ_4 ∈ K when p > 2, where ζ_m =
e^{2πi/m}; the print does not spell out the case K = Q, where (1.2) fails
at p = 2 and holds at p > 2 exactly when p ≡ 3 (mod 4). q = 2 for p > 2 and
q = 3 for p = 2 (1.3); u is the largest k ≥ 0 with ζ_{q^k} ∈ K and α_0 =
ζ_{q^u} (1.4); h′(α_j) = max(h_0(α_j), f_𝔭 log p/d) (1.5), h_0 the absolute
logarithmic Weil height, (1/δ)(log a_0 + Σ_i log max(1, |α^{(i)}|)) over
the δ conjugates, a_0 > 0 the leading coefficient of the minimal polynomial
over Z; κ ≥ 0 is the integer with φ(p^κ) ≤ 2e_𝔭 < φ(p^{κ+1}), φ Euler's
function, and ϑ = (p − 2)/(p − 1) when p ≥ 5 with e_𝔭 = 1 and ϑ =
p^κ/(2e_𝔭) otherwise (1.6); Φ(𝔭) = p^{f_𝔭} − 1 (1.7); B is a real number
with B ≥ max(|b_1|, …, |b_n|, 3) (1.8); and ω_q(n) (q = 2, 3) are the
sequences of positive rationals of part I's §5, recalled on pages 341–342,
with ω_q(n) ≤ n!/2^{n−1} for every n noted on page 338. So q, u, κ, ϑ and
the a and c below depend on p, e_𝔭 and K but not on n.

Theorem 1 (pages 338–339). Under (1.9), ord_𝔭 α_j = 0 for 1 ≤ j ≤ n, and Ξ
≠ 0: ord_𝔭 Ξ < C(n, d, 𝔭) h′(α_1) ⋯ h′(α_n) log B, where (1.10) sets C(n,
d, 𝔭) = (c/(e_𝔭 ϑ)) · max(p^{−f_𝔭 e_𝔭 ϑ}, q^{−n}) · (a e p^κ)^n · (n +
1)^{n+2}/(n − 1)! · ω_q(n) · Φ(𝔭)/q^u · d^{n+2}/(f_𝔭 log p)³ · max(f_𝔭 log
p, log(e^4 (n + 1) d)), with a = 16, c = 712 for p > 2 and a = 32, c = 58
for p = 2. The e in (a e p^κ)^n is Euler's number: on the page image at 600
dpi it carries no subscript while e_𝔭 ϑ in the same display does, and (7.4)
on page 343 writes the same quantity as e p^κ/(e_𝔭 ϑ). Under the Kummer
condition (1.11), [K(α_0^{1/q}, α_1^{1/q}, …, α_n^{1/q}) : K] = q^{n+1},
C(n, d, 𝔭) may be divided by ω_q(n). (1.12) sets C*(n, d, 𝔭) = C(n, d,
𝔭)/(n + 1). Six factors of (1.10) involve n, an accounting of this card
that the print does not make: max(p^{−f_𝔭 e_𝔭 ϑ}, q^{−n}), which is at most
1; (a e p^κ)^n and d^{n+2}, exponential in n; (n + 1)^{n+2}/(n − 1)!, at
most e^{n+1} n (n + 1)² because n! ≥ (n/e)^n; ω_q(n), the factor with the
factorial growth, bounded on page 338 by n!/2^{n−1} and removed under
(1.11); and the logarithm log(e^4 (n + 1) d) inside the last maximum. The
three remaining factors, c/(e_𝔭 ϑ), Φ(𝔭)/q^u and (f_𝔭 log p)^{−3}, do not
involve n.

Theorem 2 (page 339). Under (1.9) and (1.13), ord_p b_n = min_{1≤j≤n} ord_p
b_j, the order at the rational prime p of the rational integers b_j, with
B, B_n and Ψ satisfying (1.14), max_j |b_j| ≤ B, |b_n| ≤ B_n ≤ B and Ψ =
p^{f_𝔭} (8n³ d log(5d))^n, and Ξ ≠ 0: for every real δ with 0 < δ ≤ d^{n−1}
h′(α_1) ⋯ h′(α_{n−1}) f_𝔭 log p, ord_𝔭 Ξ < C*(n, d, 𝔭) d^{−n} max(d^n
h′(α_1) ⋯ h′(α_n) h̃, δB/B_n), where h̃ = 3 log(δ^{−1} Ψ (d^{n−1} h′(α_1) ⋯
h′(α_{n−1}))² B_n). Under (1.11), C* may be divided by ω_q(n) and Ψ may be
taken as max(p^{f_𝔭}, (5n)^{2n} d). Unlike (1.8), (1.14) puts no floor of 3
under B. Page 339 adds that versions over K_0 = Q(α_1, …, α_n) and its
prime ideals 𝔭_0, without assuming ord_{𝔭_0} α_j = 0, and versions for
rational α_j follow as in Yu [9], III, §4; the print does not state them.

The consequence displayed on page 337. Before (1.2) is imposed, page 337
displays, as a consequence of Theorem 1, ord_𝔭 Ξ < 19 (20 √(n + 1)
d)^{2(n+1)} e_𝔭^{n−1} · p^{f_𝔭}/(f_𝔭 log p)² · log(e^5 nd) h_1 ⋯ h_n log B,
with h_j = max(h_0(α_j), log p) and B as in (1.8). The page derives nothing
and does not say which hypotheses of Theorem 1 the display inherits beyond
(1.8); no page read here returns to it.

Comparison with part I (pages 339–340). Page 339 says that Theorems 1 and
2, for n ≥ 2, "indicate that we can replace" (page 339) the term n^{n−1} in
part I's C(n, d, 𝔭) and C*(n, d, 𝔭), Theorems 1 and 2 there, by c_𝔭^{n−1}
with c_𝔭 = 2e ϑ e_𝔭 f_𝔭 log p, ϑ from (1.6), and that this improves on part
I when n > c_𝔭, a gain the page calls significant in applications. Page 340
records that this paper and part I together let the 2/3 in Stewart–Yu's abc
theorem [7] be replaced by 1/3, referring to a subsequent joint paper; that
the refinement was stimulated by Matveev's 1996 Oberwolfach lecture [5] on
removing a factor n! from complex linear-form estimates, while the p-adic
argument here is described as different in approach and independent in
substance; and that the new idea is a pigeon-hole argument on the integral
points (λ_1, …, λ_r) of the vectors λ = (λ_{−1}, λ_0, λ_1, …, λ_r) in the
set Λ♣ that this paper's §10 defines at (10.14) (page 353), which yields
better auxiliary rational functions (§10) inside part I's structure.

Constants and lemmas of §2 (pages 340–343). (2.1) fixes ς_1 and ς_2 in four
cases: (I) p = 3, or p = 5 with e_𝔭 ≥ 2, 1.2133 and 1.0202; (II) p ≥ 5 with
e_𝔭 = 1, 1.3128 and 1.0415; (III) p ≥ 7 with e_𝔭 ≥ 2, 1.3701 and 1.0568; (IV)
p = 2, 1.176 and 1.014. For an integer r with r/(f_𝔭 log p) > e_𝔭 ϑ +
0.6 (2.2), (2.3) sets ϱ = (f_𝔭 log p)/r, χ(x) = e^{−ϱx}(x + e_𝔭 ϑ) and x_0
= 1/ϱ − e_𝔭 ϑ, so that x_0 > 0.6 and x_0 is irrational because log p is;
(2.4) picks the integer 𝔪 as 1 when 0.6 < x_0 < 1 and, when x_0 > 1, as
[x_0] or [x_0] + 1 according as the fractional part {x_0} is at most, or
exceeds, 1/ϱ − 1/(e^ϱ − 1); and (2.5) defines 𝔑 by e_𝔭 𝔑 = (𝔪 + e_𝔭 ϑ)/(1 +
10^{−100}/(2n)). The Remark on page 341 says that 𝔪 enters the equivalence
relation (10.15) on Λ♣ and 𝔑 the estimate (11.24), and that without (2.2)
one takes 𝔪 = 0, whereupon 𝔑 is part I's θ of (8.1)♣ and the construction
returns to part I's. Lemma 2.1 (page 341): 𝔪 + e_𝔭 ϑ < ς_1 r/(f_𝔭 log p)
(2.6) and 1/χ(𝔪) < ς_2/χ(x_0) (2.7); the proof rests on (2.8), ϑ ≥ ϑ_0 with
e_𝔭 ϑ_0 = 3/2, 3/4, 1/2 and 2 in the cases (I)–(IV). Pages 341–342 recall
ω_q(n): ω_q(1) = ω_q(2) = 1 and, for n > 2, ω_2(n) = 4^{s−n} (s + n +
1)!/(2s + 1)! with s = [1/4 + √(n + 17/16)] ((5.1)♣, (5.3)♣) and ω_3(n) =
6^{t−n} (2t + n + 1)!/(3t + 1)! with t the unique integer satisfying g(t) ≤
0 < g(t + 1) for g(t) = 9t³ − 8t² − (8n + 5)t − 2n(n + 1), that is, t =
[x_n] for the unique real zero x_n of g ((5.2)♣, (5.4)♣). Lemma 2.2 (page
342): for n ≥ 2, ω_2(n)/ω_2(n − 1) ≥ (n + 2)/4 (2.9) and ω_3(n)/ω_3(n − 1)
≥ (n + 4)/6 (2.10); its proof (pages 342–343) checks small n directly,
cites part I's discussion after (5.20)♣, and for (2.10) shows t(n) − t(n − 1)
∈ {0, 1} for n ≥ 5 (2.11), the range 5 ≤ n ≤ 31 by computer.

Theorem 7.1 and its Remark (pages 343–344). Under (1.9) and (1.13), for
multiplicatively independent α_1, …, α_n and b_1, …, b_n not all zero:
ord_𝔭 Ξ < C*(n, d, 𝔭) h′(α_1) ⋯ h′(α_n) (h* + log c*) (7.1), with C* from
(1.12), c* from part I's (5.24)♣ (not read) and h* (7.2) the largest of
log((f_𝔭 log p/(2d)) max_{1≤j<n} (|b_n|/h′(α_j) + |b_j|/h′(α_n))), log B°,
6n log(5n) + 1.2 log d and 2 f_𝔭 log p, where B° is the least |b_j| over
the non-zero b_j (7.3); under (1.11), C* may be divided by ω_q(n) and log
c* dropped. The Remark says that when n/(f_𝔭 log p) < e_𝔭 ϑ + 0.6, Theorem
7.1 follows from part I's Theorem 7.1♣: (7.4) bounds C*(n, d, 𝔭)♣/C*(n, d,
𝔭) by (c♣/c) (a♣/a)^n (q e_𝔭 ϑ/(e p^κ))^n (n/(e_𝔭 ϑ f_𝔭 log p))^{n−1},
hence by the same expression with (1 + 0.6/(e_𝔭 ϑ))^{n−1} in the last
place, and that is below 1; a♣/a is (p − 1)/(2(p − 2)) when p ≥ 5 with e_𝔭
= 1 and 1 otherwise. In the notation of page 339 the last factor of the
first bound is (2en/c_𝔭)^{n−1}, an identity this card notes. So §8–§13
assume (7.5), n/(f_𝔭 log p) > e_𝔭 ϑ + 0.6 (page 344); equality is
impossible because ϑ is rational and log p is not, the fact page 340 uses
for x_0.

Proofs (pages 344–378, structure only). §8 (page 344) states the basic
hypothesis: with L = b_1 z_1 + ⋯ + b_n z_n (8.1), a set of linearly
independent linear forms L_0 = q^ν z_0, L_1, …, L_r in z_0, …, z_n with
rational integer coefficients through which L = B_0 L_0 + ⋯ + B_r L_r with
rational B_i and B_r ≠ 0 (8.2), whose exponentials α′_i lie in K with ord_𝔭
α′_i = 0 and Kummer degree q^{r+1} (8.3), and with height bounds σ_i
(8.4)–(8.5) whose product is at most ψ(r) h′(α_1) ⋯ h′(α_n) (8.6), ψ(r) =
((a/q) e² p^κ d)^{n−r} ω_q(n) min(c*/q^ν, 1) (8.7); part I's §5♣ supplies
such forms for r = n, and r is taken least. The text layer locates Lemmas
8.1 and 8.2 (page 345), §9 with Proposition 9.1 (pages 346–351, the
proposition on 349), §10 with Lemma 10.1 (pages 351–356), §11 with Lemmas
11.1–11.4 (pages 356–372), §12 (pages 372–373) and §13 (pages 373–377),
which ends by declaring Proposition 9.1 and with it Theorem 7.1 proved
(page 377). §14 (pages 377–378): Lemma 14.1 reduces Theorem 1 to
multiplicatively independent α_j through (14.1), C(n, d, 𝔭)/C(n − 1, d, 𝔭)
> C*(n, d, 𝔭)/C*(n − 1, d, 𝔭) > (16/9) e² (n + 2) d for n ≥ 2, drawn from
Lemma 2.2, the definitions (1.10) and (1.12) and the inequality (1 +
1/n)^{n+1} > e, after which the argument is part I's Lemma 14.1♣; the proof
of Theorem 1 settles n = 1 by [9], II, Lemma 1.4, assumes n ≥ 2,
independence, (1.13) by the symmetry of the bound in the α_j, and B > 260
(8e²)^n n^{3/2} p^{f_𝔭} d (14.2), and applies Theorem 7.1 with (n + 1) log
B ≥ h* + log c*, where c̃ = ((3/4) log³(5d) f_𝔭 log p)^n n! ≥ c* (14.3) by
(5.21)♣ and (5.24)♣. §15 (page 378): Lemma 15.1 is the same reduction for
Theorem 2, whose proof takes n = 1 from Theorem 1 and the rest from part
I's Theorem 2♣ with (14.1). The references [1]–[10] (page 378) include [5]
Matveev's Oberwolfach abstract (Tagungsbericht 11/1996) and [6] Matveev's Izv.
Math. 62 (1998) paper, [7] Stewart–Yu, Math. Ann. 291 (1991), [8] Yu, Acta
Arith. 53 (1989), [9] the Compositio Math. papers II and III (74 (1990), 91
(1994)) and [10] part I, J. Reine Angew. Math. 502 (1998), 29–92; the paper
was received on 16 November 1998.

**Hooks.**
[[../wiki/theory/models_computation/source_elimination/L10366_odd_power_three_odd_terminals/_index|The three-odd terminal classification]]
uses Theorem 1 with F=Q(zeta_3), p=2, d=2, e_𝔭=1, f_𝔭=2,
q=3, u=1, κ=2 and ϑ=2. Its two units are 3 and a negative
positive-odd carry, with integer exponents m+2 and -1.
The field choice meets (1.2); rational valuations are ordinary v2.
The substitution into (1.10) gives a constant less than 2^31,
with modified heights log 3 and the logarithm of the carry.
[[../wiki/theory/models_computation/source_elimination/L10367_fixed_odd_count_terminal_finiteness/_index|The fixed-odd-count finiteness theorem]]
iterates the same specialization for the native changing carry.
These are explicit statement-level applications, with no independent
reconstruction of Yu's proof.
[[../wiki/theory/models_computation/source_elimination/L10000_center_family_shadow_bound/_index|L10000 consumes Theorem 1 for a resonant family of rational centers]],
and [[../wiki/theory/models_computation/source_elimination/L10004_changing_center_transport/_index|L10004 consumes Theorem 1 for actual changing rational targets]].
Both use K=Q(ζ_3), the inert prime above 2, n=2, rational unit inputs,
integer exponents (A,-1), and a nonzero form. They retain every height
factor and use a bound C(2,2,𝔭)<1.1×10^9 from (1.10); this is
statement-level consumption, not a verification of the theorem's proof.
The following links are bibliographic
or comparative uses:
[[yu_1998_padic_logarithmic_forms_i/_index|The Yu (1998) card]]
records part I's page-33 announcement that part II replaces the n^{n−1} of
C(n, d, 𝔭) and C*(n, d, 𝔭) by c_𝔭^{n−1}, with c_𝔭 = 2eθ e_𝔭 f_𝔭 log p and
an improvement when n > c_𝔭: against this print, page 339 makes the
statement for n ≥ 2 as what Theorems 1 and 2 "indicate", writes c_𝔭 through
the ϑ of (1.6) in place of part I's θ, which by (2.5) with 𝔪 = 0 and the
page-341 Remark equals ϑ/(1 + 10^{−100}/(2n)), and gives the same condition
n > c_𝔭; a fact about two records, the 1998 card's sentence transcribing
part I. That card also quotes this card's "refining the 1998 part I", which
is page 337's own statement of purpose.
[[yu_2007_padic_logarithmic_forms_iii/_index|The Yu (2007) card]]
cites part II with journal, volume, issue, pages and DOI: the running head
"ACTA ARITHMETICA LXXXIX.4 (1999)" (page 337) and the pages 337–378 agree,
and the DOI is the publisher's, not printed.
[[../wiki/research/spine_potential/g2_prime_top_density_kill_l528/routes/moved_corner_residue_pincer/_index|L528's
moved_corner_residue_pincer route]] lists "II: Acta Arith. 89 (1999)" in
the lineage of Yu's Acta Math. 211 (2013) constant in a theorem-level
comparison of published constants and consumes nothing of this print;
journal, volume and year agree with the running head, the 2013 constant is
not in this print, and the factors of (1.10) that involve n are accounted
for in the Theorem 1 paragraph.
[[yu_1989_linear_forms_padic_logarithms/_index|The Yu (1989) card]]
names the series as later work than the theorem
[[../wiki/theory/g1_tower/L591_linear_forms_import_row/_index|L591]] consumes
through de Weger's tract; reference [8] on page 378 is that 1989 paper and
the received date 16 November 1998 confirms the order.
[[gyory_yu_2006_s_unit_decomposable_form_bounds/_index|The Győry–Yu
(2006) card]] says that paper cites neither part I nor part II, which
nothing in this print can check. [[diophantine_linear_forms|The
linear-forms shelf]] lists this card as a series member with a
parenthetical read status that matches this card's.
**Read status: claims checked.** Pages 337–344 and 377–378 were read on the
page images, with (1.10), (7.4) and the page-339 comparison remark read
on 400–600 dpi crops; pages 345–376 were located through the text layer's
headings and result labels only, apart from the display (10.14) on page
353, read on the page image. Read clause by clause: the setting
(1.1)–(1.8) with the ord_𝔭 convention and ζ_m (pages 337–338); Theorem 1
with (1.9)–(1.12) (pages 338–339); Theorem 2 with (1.13)–(1.14), its
δ-range and h̃ (page 339); the consequence displayed on page 337; the
comparison remark with c_𝔭 (page 339); the recall (5.1)♣–(5.4)♣ of ω_q(n)
(pages 341–342); and Theorem 7.1 with (7.1)–(7.3) and its Remark with
(7.4)–(7.5) (pages 343–344). Read as statements only: (2.1)–(2.8) with the
page-341 Remark and Lemma 2.1 (pages 340–341), Lemma 2.2 (page 342), the
page-340 remarks on abc, Matveev and the pigeon-hole idea, the display
(10.14) that the pigeon-hole remark cites (page 353), the basic
hypothesis (8.1)–(8.7) (page 344), Lemmas 14.1 and 15.1 with (14.1)–(14.3)
and the structure of §14 and §15 (pages 377–378), and the references (page
378). The terminal-carry applications use the displayed Theorem 1,
including (1.2), the modified heights, unit conditions and every factor
of (1.10); those clauses were checked on the page images at 338–339.
The series comparisons use the 1998 card's transcription of part I's
announcement and the bibliographic mentions recorded above.
Unread: pages 345–376 apart
from the heading map and (10.14) on page 353; Proposition 9.1 and Lemmas
8.1, 8.2, 10.1 and 11.1–11.4; every part I item cited with a club, c* of
(5.24)♣ among them; and the derivation of the page-337 display. No proof is
verified, the proofs of Lemmas 2.1 and 2.2 on pages 341–343 and the
reductions of §14 and §15 included, and this card extracts no result page.
