---
name: evertse_gyory_stewart_tijdeman_1988_s_unit_equations
title: "Evertse–Győry–Stewart–Tijdeman (1988): S-unit equations in two unknowns"
desc: |
  Evertse–Győry–Stewart–Tijdeman (1988): α_1 x + α_2 y = α_3 in S-units of a
  number field has at most two solutions outside finitely many S-equivalence
  classes (Theorem 1, ineffective), at most s + 1 outside explicitly
  height-bounded classes, and, once there are s + 2, an effective height
  ceiling on the solutions for an S-equivalent integral triple (Theorems 2–3,
  Baker's method, s = |S|); §5 shows no group-free bound exists in more than
  two unknowns. Read by the hop-ceiling route and the est_uniform_count_check
  lead.
tags: []
sources: []
license: reserved
created: 2026-09-09T17:57:39Z
updated: 2026-10-07T19:27:54Z
---

# Evertse–Győry–Stewart–Tijdeman (1988): S-unit equations in two unknowns

[[_index|..]]

[[evertse_gyory_stewart_tijdeman_1988_s_unit_equations/evertse_gyory_stewart_tijdeman_1988_s_unit_equations.pdf|evertse_gyory_stewart_tijdeman_1988_s_unit_equations.pdf]]: ...

[[evertse_gyory_stewart_tijdeman_1988_s_unit_equations/section_5|section_5]]: For K = Q and every sufficiently large s there are a set S of s places and
infinitely many pairwise S-inequivalent (n + 1)-tuples for which
α_1 x_1 + ... + α_n x_n = α_{n+1} (n > 2) has at least
exp((4 + o(1))(s/log s)^{1/2}) non-degenerate S-unit solutions (pages 464,
476): no bound independent of the group holds outside finitely many
classes.

[[evertse_gyory_stewart_tijdeman_1988_s_unit_equations/theorem_1|theorem_1]]: For S a finite set of places of K containing the infinite ones, there is a
finite set of triples in (K*)^3 such that every triple not S-equivalent to
one of them gives α_1 x + α_2 y = α_3 at most two solutions in S-units
(page 462); ineffective, through Evertse's 1984 theorem; "two" is sharp for
s > 1.

[[evertse_gyory_stewart_tijdeman_1988_s_unit_equations/theorem_2|theorem_2]]: With s = |S|, infinite places included, and P ≥ 2 bounding the rational
primes under the finite places of S, every triple not S-equivalent to an
integral triple of multiplicative height at most exp{(C_1 s)^{C_2 s} P^{d+1}}
gives (1) at most s + 1 solutions; C_1, C_2 explicitly computed from d and
|D_K| (page 463); Baker's method.

[[evertse_gyory_stewart_tijdeman_1988_s_unit_equations/theorem_3|theorem_3]]: If β_1 x' + β_2 y' = β_3 has at least s + 2 solutions in S-units, some
S-equivalent integral triple (α_1, α_2, α_3) has every solution of
α_1 x + α_2 y = α_3 satisfying
max(h(x), h(y)) ≤ exp{(C_3 s)^{C_4 s} P^{2d+2}}, C_3, C_4 effectively
computable from d and |D_K| (page 463); the ceiling is for the normalized
triple.

***

## Source and access

J.-H. Evertse, K. Győry, C. L. Stewart and R. Tijdeman, *On S-unit equations
in two unknowns*, Inventiones Mathematicae **92** (1988), no. 3, 461–477, DOI
[10.1007/BF01393743](https://doi.org/10.1007/BF01393743) (Crossref). The
article's header reads "Invent. math. 92, 461–477 (1988) © Springer-Verlag
1988"; page 477 prints "Oblatum 12-V-1987 & 3-XII-1987"; page 464 records
that Theorem 1 was established at the L.M.S. Durham conference of July 1986.
The publisher's copy is subscription access and was not inspected.

The inspected copy is the Göttingen digitization (GDZ) of the volume, article
log id LOG_0028 of work PPN356556735_0092
(`https://gdz.sub.uni-goettingen.de/download/pdf/PPN356556735_0092/LOG_0028.pdf`;
PURL `http://resolver.sub.uni-goettingen.de/purl?PPN356556735_0092`). Held
as
[evertse_gyory_stewart_tijdeman_1988_s_unit_equations.pdf](evertse_gyory_stewart_tijdeman_1988_s_unit_equations.pdf):
1,531,118 bytes. It has 19 PDF pages (a GDZ title-and-terms sheet, journal pages
461–477 on PDF pages 2–18, and a blank page) and is the copy the
est_uniform_count_check lead read. The article pages carry no text layer, so
every statement below was read on the page images. Its first sheet prints these
terms, quoted verbatim: "The Goettingen State and University Library provides
access to digitized documents strictly for noncommercial educational, research
and private purposes and makes no warranty with regard to their use for other
purposes. Some of our collections are protected by copyright. Publication and/or
broadcast in any form (including electronic) requires prior written permission
from the Goettingen State- and University Library. Each copy of any part of this
document must contain there Terms and Conditions. With the usage of the
library's online system to access or download a digitized document you accept
the Terms and Conditions. Reproductions of material on the web site may not be
made for or donated to other repositories, nor may be further reproduced without
written permission from the Goettingen State- and University Library. For
reproduction requests and permissions, please contact us. If citing materials,
please give proper attribution of the source." The card records the terms as
printed.

## Digest and reading status

Setting (§0, page 461). K is an algebraic number field of degree d with
discriminant D_K and ring of integers O_K; M_K is its set of places; S is a
finite subset of M_K containing all infinite places; α ∈ K is an S-unit when
|α|_v = 1 for every valuation from a place v ∈ M_K \ S, and U_S is the group
of S-units. The equation is

    (1)  α_1 x + α_2 y = α_3   in x, y ∈ U_S,

with α_1, α_2, α_3 ∈ K*; ν_S(α_1, α_2, α_3) is its number of solutions.
Triples (α_1, α_2, α_3) and (β_1, β_2, β_3) in (K*)³ are S-equivalent when
(2) β_i = λ ε_i α_{σ(i)} for a permutation σ of (1, 2, 3), some λ ∈ K* and
S-units ε_i; ν_S is invariant under S-equivalence. Evertse's bound
ν_S ≤ 3 × 7^{d+2s}, s = |S|, is recalled, and pages 461–462 note that no
bound polynomial in s exists, since the Erdős–Stewart–Tijdeman paper, held on
[[erdos_stewart_tijdeman_1988_many_solutions/_index|its own card]],
gives for K = Q sets S of arbitrarily large cardinality with
ν_S(1, 1, 1) > exp(C(s/log s)^{1/2}); Győry's bound s + 3t under Győry's
condition (3) is recalled as well.
[[evertse_gyory_stewart_tijdeman_1988_s_unit_equations/theorem_1|Theorem 1]]
(page 462): there is a finite set 𝒜 of triples in (K*)³ such that every
triple not S-equivalent to one of them has at most two solutions; for s > 1
"two" cannot be improved, and the proof, resting on the Main Theorem on
S-Unit Equations (Lemma 1, page 465, Theorem 1 of Evertse 1984 in
projective form) proved by the p-adic Thue–Siegel–Roth–Schmidt method, "is
therefore ineffective" and "does not enable one to describe" the
exceptional triples. The height of (4)–(5), page 462, is multiplicative:
h(α) = (|a_0| ∏ max(1, |α_i|))^{1/n} for the minimal polynomial
a_0 ∏(X − α_i) ∈ Z[X].
[[evertse_gyory_stewart_tijdeman_1988_s_unit_equations/theorem_2|Theorem 2]]
(page 463): with s = |S| and P ≥ 2 an upper bound for the rational primes
under the finite places of S, every triple not S-equivalent to a triple in
(O_K \ {0})³ of height at most exp{(C_1 s)^{C_2 s} P^{d+1}} has at most
s + 1 solutions, C_1 and C_2 explicitly computed numbers depending only on d
and |D_K|; the method is Baker's and its p-adic analog, and the exceptional
classes are "at least in principle, effectively determinable".
[[evertse_gyory_stewart_tijdeman_1988_s_unit_equations/theorem_3|Theorem 3]]
(page 463): if β_1 x' + β_2 y' = β_3 has at least s + 2 solutions in
S-units, then some S-equivalent triple in (O_K \ {0})³ has all its
solutions of (1) with max(h(x), h(y)) ≤ exp{(C_3 s)^{C_4 s} P^{2d+2}}, C_3
and C_4 effectively computable in d and |D_K|. Page 464 notes the K = Q case
of Theorem 1 in the authors' survey [6], the extension to K ⊂ C with U_S any
finitely generated or finite-rank group (through van der Poorten–Schlickewei
and Laurent), and the equation (7) α_1 x_1 + ... + α_n x_n = α_{n+1} in
n > 2 unknowns, whose degenerate solutions (a vanishing proper subsum) can be
infinite in number; it announces the
[[evertse_gyory_stewart_tijdeman_1988_s_unit_equations/section_5|§5
example]] (page 476): for K = Q and every sufficiently large s there are a set
S of cardinality s and infinitely many pairwise S-inequivalent
(n + 1)-tuples for which (7) has at least exp((4 + o(1))(s/log s)^{1/2})
non-degenerate solutions, so the constants two and s + 1 of Theorems 1–2
have no analog in more than two unknowns; and it cites the Evertse–Győry
bound of 2^{(n+1)!} proper linear subspaces, held on
[[evertse_gyory_1988_weighted_unit_equations/_index|the Evertse–Győry
card]], whose Theorem 4 generalizes Theorem 1 here (at n = 2, the print
notes, with the weaker bound 2^6 in place of 2). §1 (pages 464–466)
proves Theorem 1: Lemma 1 restates Evertse's theorem for points of
P^n(U_S), which "consists precisely of all (1, 0, S)-admissible points";
three distinct solutions of (9) α_1 x + α_2 y = 1 give the vanishing S-unit
sum (10); the possible vanishing proper subsums are enumerated in cases
(a) (none vanishes), (b1), (b2), (c1)–(c3); case (b2) is impossible and
each other case yields finitely many values of x_2/x_1 and y_2/y_1; and
the Remark notes that "two" becomes "one" when α_1 = α_2 and (x, y),
(y, x) are identified. §2 (pages 466–467) fixes valuations and
heights (displays (12)–(20)). §3 (pages 467–471) opens by fixing notation
— S has r + 1 infinite and t finite places, s = r + t + 1, U_S has rank
s − 1, and c_1, c_2, ... are effectively computable numbers > 1 depending
only on d and |D_K| — and collects Lemmas 2–7 (independent units, with
the class number and regulator bounded after Siegel and Zimmert,
S-integer representations, Lemma 6 the Baker and van der Poorten lower
bounds for linear forms in logarithms at infinite and finite places,
Lemma 7 Győry's height bound for the solutions). §4 (pages 471–475)
proves Theorems 2 and 3, with c_20, c_21, ... "explicitly computable";
the proof of Theorem 3 (page 475) combines Theorem 2 with Lemma 7. §5
(page 476) builds the example from Theorem 3 of the Erdős–Stewart–Tijdeman
paper: a set W of s − 1 primes and an integer c with x_1 − x_2 = c having
at least exp((4 + o(1))(s/log s)^{1/2}) solutions in positive integers
composed of primes from W, S = {∞} ∪ W, and
the equations x_1 − x_2 + q_j x_3 + x_4 + ... + x_n = c + q_j + n − 3 for
primes q_j chosen beyond W, pairwise S-inequivalent by a q_k-adic argument
(43). No numerical value of C_1, ..., C_4 was read.

The corpus consumes Theorems 2 and 3 as a candidate, and the §5 example and
Theorem 1 as fences.
[[../wiki/research/g1_tower/recycling_funnel_l427/routes/bounded_type_hop_ceiling/_index|The
bounded-type hop-ceiling route]], in its "effective slice dichotomy"
section, fixes an odd pair (m, m′) and a depth offset d′, reads THEOREM U's
four-term hop identity as the two-unknown S-unit equation
m·x + (1 − m′·2^{d′})·y = 1 with x = 3^d, y = 2^g over S = {∞, 2, 3}, notes
that the constants are then absolute, and reads Theorem 3 as a dichotomy:
per slice either at most four hops (s + 1 with s = 3) or every hop's (d, g)
under one effective ceiling — flagged there as unprobed, with the
S-equivalence normalization still to be unwound and no H1 or tending
content. The
[[../wiki/research/g1_tower/bounded_bank_sunit_exclusion_l580/leads/est_uniform_count_check/_index|est_uniform_count_check
lead]] read this copy and records three facts from it: the §5 example does
not contact L611's import, which never quantifies over the group; Theorems 2
and 3 are the printed effective complement at n = 2 to the ineffective
Evertse finiteness; and page 464's identification of P^n(U_S) with the
(1, 0, S)-admissible points is the published precedent for the S-unit
reading of L580's sums, with Theorem 1's proof pattern (a vanishing S-unit
sum from hypothetical solutions, a proper-subsum census, Evertse 1984 face
by face) named as a novelty contact and page 462's ineffectivity sentence
confirmed. No theory page cites this print:
[[../wiki/theory/g1_tower/L611_ess_uniform_count_import_row/_index|L611's uniform-count
import row]] records the §5 lower bound as its coefficient-class fence in
the form carried by Evertse 2004, held on
[[evertse_2004_multiplicative_group_subspaces/carried_count_bounds|that
card's carried-count page]] under the name Győry–Stewart–Tijdeman–Evertse,
and the
[[../wiki/research/g1_tower/bounded_bank_sunit_exclusion_l580/leads/evertse_primary_pass/_index|evertse_primary_pass
lead]] points to L611 for that attribution. Lemma 1 here is Theorem 1 of
[[evertse_1984_sums_of_s_units/_index|the Evertse 1984 card]].

Against the print, the readings match with three notes. The route's locator
"Theorems 2 and 3, pp. 463 and 475" carries its own caution, which the print
confirms: both statements are on page 463, and page 475 carries the proof of
Theorem 3. The heights in Theorems
2–3 are the multiplicative h of (5), so for a rational S-unit 3^d the
ceiling bounds 3^d itself, and s counts every place of S including the
infinite ones, as the route's s = 3 for {∞, 2, 3} does. The carried statement
on L611 reads exp(2 r^{1/2}(log r)^{−1/2}) for a rank-r subgroup Γ of (Q*)^n,
where page 464 prints exp((4 + o(1))(s/log s)^{1/2}) with s = |S|. The print
relates no such Γ to s: its only rank statement is that U_S has rank s − 1
(page 467), and its §5 solutions (x_1, x_2, 1, ..., 1) lie in
U_S × U_S × {1}^{n−2}, of rank 2(s − 1); reading r = 2(s − 1), this card's
identification and not the print's, turns the print's constant into
2√2 + o(1) in r, so the carrier's form is weaker than the print for large r
and does not contradict it. This paper is distinct from the held
[[tijdeman_wang_1988_sums_products_prime_powers/_index|Tijdeman–Wang
(1988)]] card, which the hop-ceiling route names separately as a count bound
composing with its size displays, and from the Stewart cards
[[stewart_1975_greatest_prime_factor/_index|(1975)]] and
[[stewart_1980_two_bases/_index|(1980)]].

**Read status: claims checked.** §0 (pages 461–464) with Theorems 1–3, the
definitions (1)–(5) and the announcement of the §5 result, §1 through
Lemma 1 and the case census (pages 464–466), the opening of §3 (page 467),
the statements of Lemmas 6–7 (page 470), the opening of §4 (page 471), the
proof of Theorem 3 (page 475), §5 (page 476) and the references (page 477)
were read clause by clause on the page images. No proof is verified;
Lemmas 2–5 and the body of the proof of Theorem 2 (pages 467–474) were
read only at low resolution for their structure, and the values of
C_1, ..., C_4 were not located.

## Extracted results

- [[evertse_gyory_stewart_tijdeman_1988_s_unit_equations/theorem_1|Theorem 1: at most two solutions outside finitely many classes]].
- [[evertse_gyory_stewart_tijdeman_1988_s_unit_equations/theorem_2|Theorem 2: at most s + 1 solutions outside height-bounded classes]].
- [[evertse_gyory_stewart_tijdeman_1988_s_unit_equations/theorem_3|Theorem 3: an effective height ceiling when there are s + 2 solutions]].
- [[evertse_gyory_stewart_tijdeman_1988_s_unit_equations/section_5|§5: an S-unit equation in more than two unknowns with many solutions]].
