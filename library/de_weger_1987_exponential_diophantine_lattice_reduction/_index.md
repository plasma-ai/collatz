---
name: de_weger_1987_exponential_diophantine_lattice_reduction
title: "de Weger (1987): solving exponential Diophantine equations using lattice basis reduction algorithms"
desc: |
  B. M. M. de Weger (1987), J. Number Theory 26, 325–367: algorithms
  finding all solutions of 0 < x − y < y^δ (Section 4: Theorems 4.1, 4.3
  and 4.6) and of x + y = z (Section 5: Theorems 5.1, 5.3 and 5.4) in
  integers composed of fixed primes, from Gelfond–Baker bounds reduced by
  the L³ lattice basis reduction algorithm; the paper in which the held
  1989 tract says its Chapter 5 and Chapter 6 results were published.
  Publisher's PDF held; claims checked for the six theorems and Lemmas
  2.1–2.3, no proof read.
tags: []
sources: []
license: reserved
created: 2026-09-22T09:30:58Z
updated: 2026-10-07T19:28:02Z
---

# de Weger (1987): solving exponential Diophantine equations using lattice basis reduction algorithms

[[_index|..]]

[[de_weger_1987_exponential_diophantine_lattice_reduction/de_weger_1987_exponential_diophantine_lattice_reduction.pdf|de_weger_1987_exponential_diophantine_lattice_reduction.pdf]]: ...

***

## Source and access

B. M. M. de Weger, *Solving exponential Diophantine equations using
lattice basis reduction algorithms*, Journal of Number Theory **26**
(1987), 325–367. DOI
[10.1016/0022-314X(87)90088-6](https://doi.org/10.1016/0022-314X(87)90088-6).
The running head reads "JOURNAL OF NUMBER THEORY 26, 325-367 (1987)"; the
first page gives the author's affiliation as the Mathematisch Instituut,
Rijksuniversiteit Leiden, with a footnote naming a present address at the
Department of Applied Mathematics, University of Twente, and records
"Communicated by M. Waldschmidt" and "Received June 5, 1986". The held
file is the publisher's PDF, fetched 2026-09-22 from
`https://www.sciencedirect.com/science/article/pii/0022314X87900886/pdf`
(the article's open-archive PDF link on ScienceDirect, whose per-request
query string is not recorded). It has 43 PDF
pages carrying the printed pages 325–367, a 2003 Acrobat Capture scan
with an OCR text layer that garbles the displays and some letters, so
statements must be read on the page images; the first page prints
"Copyright © 1987 by Academic Press, Inc. All rights of reproduction in
any form reserved." and no license notice. Held as
[de_weger_1987_exponential_diophantine_lattice_reduction.pdf](de_weger_1987_exponential_diophantine_lattice_reduction.pdf):
1,811,806 bytes.

The held tract carded at
[[de_weger_1989_algorithms_diophantine_equations/_index|de Weger (1989)]]
opens both its Chapter 5 (page 102) and its Chapter 6 (page 115) with
"The results of this chapter have been published in de Weger [1987]." It
says on page 116 that de Weger [1987] used van der Poorten [1977] in place
of Yu's lemma and refers to a Correction to de Weger [1987], which its
bibliography (page 212) lists as an erratum in J. Number Theory 31 (1989),
88–89; that card's
[[de_weger_1989_algorithms_diophantine_equations/sunit_census_statement_interfaces|S-integer statement interfaces]]
record both. Which theorem of this paper corresponds to the tract's
Theorem 5.2, whose statement falls on the tract scan's missing printed
pages 104–105, is identified below from the two records as Theorem 4.3,
the tract's own text of Theorem 5.2 remaining unread; the Correction is
not held.

## Digest and reading status

The paper turns Gelfond–Baker lower bounds for linear forms in
logarithms into procedures that find every solution of two problems in
S-integers, S being the set of positive integers whose prime divisors
lie in a fixed finite set: the inequality 0 < x − y < y^δ for a fixed
δ ∈ (0, 1) (Section 4, the real case) and the equation x + y = z
(Section 5, the p-adic case). In each case a theorem gives an explicit
upper bound on the prime exponents of a solution, and the L³ basis
reduction algorithm of Lenstra, Lenstra and Lovász, applied to a
lattice built from the logarithms, lowers that bound to a size that
enumeration can finish; the introduction (pages 325–328) says the
reduced bound is usually about the logarithm of the initial one.
Section 3 (pages 329–335) gives an integer-only variant of the
reduction algorithm (Table I, page 330), defines l(Γ) as the euclidean
length of the shortest nonzero vector of a lattice Γ (page 334), quotes
as Lemma 3.1 (page 335) the Lenstra–Lenstra–Lovász inequality
l(Γ) ≥ 2^{−(n−1)/2} |b_1| for a reduced basis b_1, …, b_n, and names
the Fincke–Pohst algorithm for listing all short vectors. The PDF page
number is the printed page number less 324 throughout.

**Linear-forms inputs (Section 2, pages 328–329).** The section fixes
rational integers p_1, …, p_n (n ≥ 2) with 2 ≤ p_1 < ⋯ < p_n and
[Q(p_1^{1/2}, …, p_n^{1/2}) : Q] = 2^n, integers b_1, …, b_n and
B = max_i |b_i|; Sections 4 and 5 apply the lemmas to distinct primes.
Lemma 2.1 (Waldschmidt): if Λ = b_1 log p_1 + ⋯ + b_n log p_n is
nonzero then, with V_i = max(1, log p_i), Ω = V_1 ⋯ V_n,
C_1 = 2^{9n+26} n^{n+4} Ω log(eV_{n−1}) and C_2 = C_1 log(eV_n),
|Λ| > exp{−(C_1 log B + C_2)}. Lemma 2.2 (van der Poorten): for a prime
p dividing no p_i and Λ = b_1 log_p p_1 + ⋯ + b_n log_p p_n nonzero,
choose μ, κ with 2/(n+1) ≤ μ ≤ 2 and 0 < κ < μ/2 and put
V_i = max(e, log p_i), Ω = V_1 ⋯ V_n, G_p = p(p − 1) for p = 2, 3 and
G_p = p − 1 for p ≥ 5, ε = (μ − κ)/((1 + κ)(1 + μ)(n + 1)) (the print's
slash is read with all three factors under it),
k = max{(16n)^{(1+1/κ)(n+1)}, (8/ε)^{(1+μ)(n+1)}, 16^{1/ε}} and
C_3 = 4(n+1)^{n+1} k^{1+μ} (G_p/log p) Ω; then B ≤ 7 or
ord_p(Λ) ≤ C_3 (log B)². The text after the lemma says it follows from
the proof of van der Poorten's Theorem 2 with the factor n(2D²)^{n+1}
omitted because D = 1, that μ and κ may be chosen to minimize C_3, that
Schinzel gives a sharper bound for n = 2, and that the constant is
expected to sharpen considerably; a note added in proof (footnote,
page 329) says that K. R. Yu has since found such a sharpening, due in
the 1986 Durham conference proceedings, and that his results bring the
Section 5 bounds below the square root of those derived from Lemma 2.2.
Lemma 2.3, with its proof in Pethő and de Weger, is the bound
x < (2a^{1/h} + 2b^{1/h} log(h^h b))^h for real x with
x ≤ a + b (log x)^h, given a ≥ 0, h ≥ 1 and b > (e²/h)^h.

**The inequality (Section 4, pages 335–347).** Primes p_1 < ⋯ < p_t
with t ≥ 2; S = {p_1^{x_1} ⋯ p_t^{x_t} : x_i ∈ Z, x_i ≥ 0}; a fixed
real 0 < δ < 1; the inequality (4.1) is 0 < x − y < y^δ in x, y ∈ S.
Because the finitely many z ∈ N with (zx, zy) again a solution can be
found from a solution, (x, y) = 1 is assumed, and
X = max_i ord_{p_i}(xy). The section head quotes Tijdeman: there is a
computable c, depending on p_t alone, with x − y > y/(log y)^c for all
x, y ∈ S with x > y ≥ 3, citing Shorey and Tijdeman's Theorem 1.1.
Theorem 4.1 (page 335), with
C_4 = 2^{9t+26} t^{t+4} max(1, 1/log p_1) log p_2 ⋯ log p_t
log(e log p_{t−1})/(1 − δ) and
C_5 = 2 log 2/log p_1 + 2C_4 log(eC_4 log p_t), states that the
solutions of (4.1) satisfy X < C_5. The Examples after its proof (page
336) give C_4 < 2.30 × 10^17 and C_5 < 1.97 × 10^19 for t = 2,
2 ≤ p_i ≤ 199, δ = 9/10, and C_4 < 8.37 × 10^33 and C_5 < 1.35 × 10^36
for t = 6, 2 ≤ p_i ≤ 13, δ = 1/2. Section 4.B treats t = 2 by
continued fractions, extending the list of Cijsouw, Korlaar and
Tijdeman (primes below 20, δ = 1/2) to δ = 9/10 and primes below 200.
Theorem 4.3 (page 342): (a) the inequality (4.8),
|p_1^{x_1} − p_2^{x_2}| < min(p_1^{x_1}, p_2^{x_2})^δ, with p_1 < p_2 <
200 prime and the conditions (4.9) — integers x_1 ≥ 2 and x_2 ≥ 2, and
either δ = 1/2, or δ = 9/10 with min(p_1^{x_1}, p_2^{x_2}) > 10^15 —
has only the 77 solutions of Table II (pages 338–339); (b) with p_1,
p_2 non-powers, 2 ≤ p_1 < p_2 ≤ 50, and the conditions (4.9), it has
only the 74 solutions of Table III (pages 340–341). The remarks that
follow say that the tables' column headed delta is the real number
with |p_1^{x_1} − p_2^{x_2}| equal to the minimum raised to that power,
that the theorem does not demand (x_1, x_2) = 1, and that the many
solutions with δ = 9/10 below the 10^15 threshold are easy to find.
Section 4.C treats t ≥ 3 with the lattice generated by the columns of
the t × t matrix with γ on the diagonal of its first t − 1 rows and
θ_1, …, θ_t, θ_i = [γC_0 log p_i], as its last row, in the signed
exponents x_i = ord_{p_i}(x/y) with X = max_i |x_i| (page 343);
Lemma 4.4 and Corollary 4.5 (pages 343–344) are the reduction steps.
The worked example (pages 345–347) starts from
X < 1.35 × 10^36, taken from the Section 4.A example for the six
primes, and ends with the box (4.17), |x_1| ≤ 42, |x_2| ≤ 27,
|x_3| ≤ 18, |x_4| ≤ 15, |x_5| ≤ 12, |x_6| ≤ 11, which the text says
every solution satisfies. Theorem 4.6 (page 347): the inequality
0 < x − y < y^{1/2} in x, y ∈ S = {2^{x_1} ⋯ 13^{x_6} : x_i ∈ Z,
x_i ≥ 0} with (x, y) = 1 has exactly 605 solutions; 571 of them satisfy
ord_2(xy) ≤ 19, ord_3(xy) ≤ 12, ord_5(xy) ≤ 8, ord_7(xy) ≤ 7,
ord_11(xy) ≤ 5 and ord_13(xy) ≤ 5, and the remaining 34 are listed in
Table IV (page 346; columns x_1, …, x_6, x, y, x − y).

**The equation (Section 5, pages 347–365).** Primes p_1 < ⋯ < p_t with
t ≥ 3, S as before, the equation (5.1) x + y = z in x, y, z ∈ S with
x, y, z assumed relatively prime, and m(a) = max_i ord_{p_i}(a) for
a ∈ S; the section's opening paragraph (page 348) recalls Mahler's
theorem that m(xyz) is bounded on the solutions and points to Shorey
and Tijdeman's Corollary 1.2 for an explicit bound. Theorem 5.1
(page 348) puts s = [2t/3],
P = p_1 ⋯ p_t, V_i = max(e, log p_i), Ω = V_{t−s+1} ⋯ V_t, G_2 = 2,
G_3 = 6, G_{p_i} = p_i − 1 for p_i ≥ 5, G = max_i G_{p_i}/log p_i and
C_6 = 2^{9s+26} s^{s+4} Ω log(eV_{t−1}); with μ, κ, ε and k chosen as
in Lemma 2.2 for n = s, it puts C_7 = 4(s+1)^{s+1} k^{1+μ} G Ω,
C_8 = 4(C_6 + C_7 log(P/p_1))/log p_1, C_9 = C_8 (log C_8)² and
C_10 = max(C_9, C_7 (log C_9)²), and states that all solutions of (5.1)
satisfy m(xyz) < C_10. The constants are van der Poorten's: the choice
of μ and κ in the statement is Lemma 2.2's. The Examples after the
proof (page 350) give C_10 < 6.75 × 10^41 for {2, 3, 5} (μ = 1,
κ = 5/13) and C_10 < 3.37 × 10^73 for {2, 3, 5, 7, 11, 13} (μ = 1,
κ = 3/7). Section 5.B (pages 350–352) builds the p-adic approximation
lattices Γ_m and Γ*_m from the p-adic digits of
θ_i = −log_p(p_i)/log_p(p_0), and Lemma 5.2 (page 352) is the exclusion
step. Section 5.C (page 353) sets up the three-prime equation (5.8),
x ± y = wz in powers of 2, 3 and 5 with w ∈ Z, |w| ≤ 10^6 and
(w, z) = 1, takes X < 6.75 × 10^41 from the Section 5.A example, where
|w| = 1, asserts without a shown check that the w with |w| ≤ 10^6 do
not change the bound, and its argument (page 356) twice invokes
Theorem 4.3(a) with Table II to bound min(x, y) when the minus sign
holds. Theorem 5.3 (page 360): the
equation x ± y = wz with x = p_0^{x_0}, y = p_1^{x_1}, z = p^u,
(p, p_0, p_1) = (2, 3, 5), (3, 2, 5) or (5, 2, 3), nonnegative integers
x_0, x_1, u, and w ∈ Z with |w| ≤ 10^6 and p ∤ w, has exactly 291
solutions for p = 2, 412 for p = 3 (the print's "p − 3", page 360, is
read as p = 3) and 570 for p = 5, and Table VII (pages 357–359;
columns x_0, p_0^{x_0}, x_1, p_1^{x_1}, sign, u, w) gives all solutions
with u ≥ 3. The statement's p ∤ w and the set-up's (w, z) = 1 differ
only at u = 0, where z = 1. Section 5.D (pages 360–363) reduces the
six-prime bound m(xyz) < 3.37 × 10^73 in three rounds of six lattices
to m(xyz) ≤ 56 and then enumerates (Table VIII, page 362). Theorem 5.4
(page 363): x + y = z in x, y, z ∈ S = {2^{x_1} ⋯ 13^{x_6} : x_i ∈ Z,
x_i ≥ 0} with (x, y) = 1 and x ≤ y has exactly 545 solutions; 514 of
them satisfy ord_2(xyz) ≤ 12, ord_3(xyz) ≤ 7, ord_5(xyz) ≤ 5,
ord_7(xyz) ≤ 4, ord_11(xyz) ≤ 3 and ord_13(xyz) ≤ 3, and the remaining
31 are given in Table IX (page 364). Section 5.E (pages 363–365)
defines, for positive integers x, y, z with (x, y) = 1 and x + y = z,
G as the product of the primes dividing xyz and c(x, y, z) =
log z/log G, states Oesterlé's question whether c is bounded by an
absolute constant and Masser's conjecture that c < 1 + ε once z exceeds
a bound depending on ε alone, and lists in Table X (page 365) the
examples with c ≥ 1.4 met during the proofs of Theorems 4.6 and 5.4 —
an unsystematic search, the text says, with no completeness claimed —
whose largest value is 1.626, at x = 11², y = 3² · 5⁶ · 7³ and
z = 2²¹ · 23.

**The tract's counterparts.** No corpus page consumes a statement of
this paper; the corpus reaches it through
[[de_weger_1989_algorithms_diophantine_equations/_index|de Weger (1989)]],
whose Chapters 5 and 6 open by saying their results were published here
(printed pages 102 and 115) and whose printed page 116 says this paper used van der Poorten's lemma
where the tract uses Yu's. The Section 4 statements read here agree
with the tract's Theorems 5.1 and 5.5 as the tract card's
[[de_weger_1989_algorithms_diophantine_equations/sunit_census_statement_interfaces|S-integer statement interfaces]]
transcribe them: Theorem 4.1 is the tract's Theorem 5.1 with t for s
and C_4, C_5 for C_1, C_2; Theorem 4.6 is the tract's Theorem 5.5 with
the same 605, 571 and 34, the same six bounds and the same table
columns; the box (4.17) is the tract's (5.17) digit for digit; and the
Tijdeman statement at the head of Section 4 is the one the tract quotes
on its page 102. Two facts bear on records the tract card leaves open.
First, the tract's Theorem 5.2, whose statement falls on the tract
scan's missing pages, is by position and role the paper's Theorem 4.3:
that theorem has parts (a) and (b), and its part (a) is what the proof
of Theorem 5.3 invokes (page 356), the role the tract's Remark 1
(printed 106) gives Theorem 5.2(a) in the proof of its Theorem 6.2. The
tract scan's printed page 106, which carries the end of Theorem 5.2's
proof, also has the p_1 = 15, p_2 = 23 coincidence that the paper
discusses after Theorem 4.3 (page 343), and its Remark 2 gives 35 seconds
for the computations of Theorem 5.2's proof, the figure the paper gives
for Theorem 4.3 (page 342). The tract's own text of Theorem 5.2 remains
unread, so this is an identification from the two records, not a reading
of the tract's statement.
Second, the paper prints C_5 < 1.35 × 10^36 for t = 6, 2 ≤ p_i ≤ 13,
δ = 1/2 (page 336), where C_5 is defined by the tract's formula for
C_2; the interfaces page could not find such a display in the tract
because its end-of-Section-5.2 example is on the missing pages, and
retained only the readable X < 1.35 · 10^36 of printed 108, the same
number the paper's page 345 takes from Section 4.A. Whether the tract's
missing page prints the inequality for C_2 is still not known here; the
pillai_source_pass citation compared on the interfaces page is not
changed by this reading. The Section 5 statements differ from the
tract's Chapter 6 as transcribed there: Theorem 5.1 bounds m(xyz) by
C_10, built from Lemma 2.2's μ, κ and k with s = [2t/3] of t primes,
where the tract's Theorem 6.1 uses Yu's constants with t = [2s/3] of s
primes and bounds m(xyz) ≤ C_8, and the numerical examples differ
accordingly (6.75 × 10^41 and 3.37 × 10^73 here, 3.98 · 10^17 and
5.60 · 10^27 in the tract); Theorem 5.3 states the three-prime counts
and the u ≥ 3 table exactly as the tract's Theorem 6.2 does, but does
not carry the tract's added clause bounding x_0 and x_1 when u ≤ 2. The
Correction to this paper that the tract's page 116 cites is not held,
and nothing in this paper refers to it.

**Hooks.** No corpus page cites this paper directly; the corpus reaches
it through the tract.
[[de_weger_1989_algorithms_diophantine_equations/_index|The de Weger (1989) card]]
names it as the publication of its Chapters 5 and 6.
[[../wiki/research/g1_tower/recycling_funnel_l427/routes/bounded_type_hop_ceiling/_index|The bounded_type_hop_ceiling route]]
and
[[../wiki/research/g1_tower/bounded_recycling_exclusion_l579/leads/pillai_source_pass/_index|the pillai_source_pass lead]]
read Chapter 5's Tijdeman quotation from the tract, not from this paper;
the same theorem of Tijdeman
is quoted here at the head of Section 4 (page 335). The paper's two
Diophantine problems sit beside the S-unit shelf's
[[evertse_1984_sums_of_s_units/_index|Evertse (1984)]] and
[[gyory_yu_2006_s_unit_decomposable_form_bounds/_index|Győry–Yu (2006)]],
and its linear-forms lemmas beside
[[yu_1989_linear_forms_padic_logarithms/_index|Yu (1989)]] on the
linear-forms shelf. Prospective: no page consumes any statement of this
paper.

**Read status: claims checked.** Lemmas 2.1, 2.2 and 2.3 with the
Section 2 conventions (pages 328–329), the Tijdeman statement and the
definitions at the head of Section 4 (page 335), Theorems 4.1, 4.3,
4.6, 5.1, 5.3 and 5.4 with their Examples, the remarks that follow them
and the local definitions they use (pages 335–336, 342–343, 345,
347–348, 350, 353, 356, 360 and 363), the box (4.17), the Section 5.E
definitions and the captions and column headers of Tables II, III, IV,
VII and IX were read clause by clause on the page images, the text
layer serving only to locate labels; the abstract, the introduction
and Section 5.E's remarks were read as prose. Lemma 3.1, Lemma 4.2,
Lemma 4.4, Corollary 4.5 and Lemma 5.2 were located and read at
statement level only, and their lattice notation is not carried into
this card. Unread: printed pages 331–333 of Section 3, every proof, the
computational passages of Sections 4.B, 4.C, 5.C and 5.D beyond the
sentences named above, and every table row; no count was rechecked, no
proof grade is claimed, and no result page is extracted.
