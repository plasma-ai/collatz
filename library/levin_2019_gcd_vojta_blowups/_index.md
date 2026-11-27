---
name: levin_2019_gcd_vojta_blowups
title: "Levin (2019): Greatest common divisors and Vojta's conjecture for blowups of algebraic tori"
desc: |
  Aaron Levin, *Greatest common divisors and Vojta's conjecture for blowups of
  algebraic tori*, Invent. Math. 215 (2019) 493-533 (doi
  10.1007/s00222-018-0831-z). Log gcd of two fixed coprime polynomials, not
  both zero at the origin, at points of a finitely generated subgroup of G_m^n
  is below ε times the height off finitely many translates of proper
  subgroups; unconditional cases of Vojta's conjecture for toric blowups;
  large gcds of terms of two simple recurrences classified. Claims checked.
tags: []
sources: []
license: reserved
created: 2026-07-25T02:26:23Z
updated: 2026-10-24T11:18:18Z
---

# Levin (2019): Greatest common divisors and Vojta's conjecture for blowups of algebraic tori

[[_index|..]]

***

## Source

The copy read is the publisher's PDF, Springer's per-article download,
fetched 2026-09-22 through
`https://doi.org/10.1007/s00222-018-0831-z` (the paper is not open
access and was never posted to arXiv; the author's Michigan State page
links a read-only Springer SharedIt copy, rdcu.be/8ANE; the file prints
no license notice, and this card claims no redistribution right). It has 41
PDF pages carrying the printed pages 493–533, the publisher's typeset
file with a reliable text layer; the first page prints the running head
"Invent. math. (2019) 215:493–533", the DOI, the title, "Aaron Levin",
"Received: 18 April 2017 / Accepted: 26 September 2018 / Published
online: 4 October 2018", "© Springer-Verlag GmbH Germany, part of
Springer Nature 2018", the abstract, "Mathematics Subject Classification
Primary 11J25; Secondary 11G35 · 11B37", the NSF grant footnote and the
Michigan State address; no download stamp or license notice is printed.
The copy read was `levin_2019_gcd_vojta_blowups.pdf`
(661,286 bytes).

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Digest and reading status

Aaron Levin, *Greatest common divisors and Vojta's conjecture for
blowups of algebraic tori*, Invent. Math. 215 (2019) 493–533 (doi
10.1007/s00222-018-0831-z). The publisher's PDF was read (see Source): 41
file pages carrying the printed pages 493–533, so a file page is the
printed page minus 492; the text layer is reliable for prose but drops
the letter Γ and the bar of Q̄, so the statements below were read on the
page images. The paper does three things with Schmidt's Subspace
Theorem. It bounds the greatest common divisor of two fixed coprime
polynomials in any number of variables at the points of a finitely
generated multiplicative group (Theorem 1.1, page 494; proved in Section
3, pages 513–520, as Theorems 3.1–3.3), extending the two-variable
bounds of Corvaja–Zannier and the a^n − 1, b^n − 1 bound of
Bugeaud–Corvaja–Zannier, which it restates (Theorems 1.2–1.3, page 495;
Theorems 1.5–1.6, page 497). It proves, unconditionally, instances of
Vojta's conjecture for the blowup of a nonsingular projective toric
variety along centres that sit in general position with the boundary of
the torus (Theorem 1.14, page 503; Theorem 1.16, page 505; Section 4,
pages 520–526). And it classifies when terms F(m), G(n) of two algebraic
simple linear recurrences can share a large common divisor (Theorem
1.11, page 501; Section 5, pages 526–531). Section 2 (pages 505–513)
fixes the conventions: absolute values on a number field k normalized so
that the product formula holds, the absolute logarithmic height h, the
ring O_{k,S} of S-integers and its unit group, Laurent's theorem on
Zariski closures of subsets of finitely generated subgroups of G_m^n
(Theorem 2.1, page 507), and the Subspace Theorem in Schlickewei's form
over a finite set of places (Theorem 2.4 projective and Theorem 2.6
affine, page 512). The title's object is the torus G_m^n with its toric
compactifications, not projective space alone; P^n is one case (Theorems
1.16, 4.1 and 4.3). The references (pages 531–533) are 45 items.

**The gcd theorem (Theorem 1.1, page 494; Theorem 3.1, page 513).** Fix
a positive integer n, a finitely generated subgroup Γ of G_m^n(Q̄), and
two nonconstant polynomials f, g in Q̄[x_1, …, x_n] that are coprime and
not both zero at the origin. Then for every ε > 0 there are finitely
many translates of proper algebraic subgroups of G_m^n whose union Z has
the property that, at every point u = (u_1, …, u_n) of Γ outside Z, the
generalized log gcd of f(u) and g(u) is strictly less than ε times the
largest of h(u_1), …, h(u_n). There is no O(1) term: the proof removes
it by enlarging Z (page 517, in the proof of Theorem 3.2). Remark 1.15
(pages 503–504) states the general trade for Theorem 1.14's inequality —
without the O(1), Z must be allowed to depend on the choice of height
functions and on ε — and names Theorem 1.1 as an inequality without O(1)
whose Z can be chosen independent of the field, the place set and Γ "up
to finitely many points" (page 504); the proofs give no independence of
Z from ε, since their constructions depend on ε. The gcd is the one of
Definition 1.4 (page 496), the print's "generalized logarithmic greatest
common divisor": for algebraic α, β not both zero, log gcd(α, β) is
minus the sum, over all places v of a number field containing both, of
min{0, log max{|α|_v, |β|_v}}, equivalently h([1 : α : β]) − h([α : β]),
and the archimedean places are included. The display on page 496 that
motivates the definition writes the ordinary log gcd of two integers as
the same sum over the nonarchimedean places of Q; since two integers not
both zero have max{|a|, |b|} ≥ 1, the archimedean term is zero and on
integers Definition 1.4 returns the ordinary log gcd. Page 497 says
Theorem 1.1 is Corvaja–Zannier's Theorem 1.5 with G_m^2 replaced by
G_m^n, n ≥ 2. Section 3 restates it over a number field k with S a
finite set of places of k that includes the archimedean ones and f, g
over k, for every point of G_m^n(O_{k,S}) off Z (Theorem 3.1, page 513;
page 513 notes that k and S can be chosen with Γ inside G_m^n(O_{k,S})
and f, g over k, which makes the two theorems equivalent), and splits
the sum over places. Theorem 3.2 (page 513) takes the places outside S: for
coprime f, g in k[x_1, …, x_n], with no hypothesis at the origin, and
every ε > 0, the sum over v ∉ S of −min{0, log max{|f(u)|_v, |g(u)|_v}}
is less than ε max_i h(u_i) for all u in G_m^n(O_{k,S}) off finitely
many translates of proper algebraic subgroups. Theorem 3.3 (page 518)
takes the places in S for one polynomial: for f in k[x_1, …, x_n] with
f(0) ≠ 0, the sum over v ∈ S of −min{0, log |f(u)|_v} is less than ε
max_i h(u_i) off such a set. Together they give Theorem 3.1 (page 520).
The proof of Theorem 3.2 (pages 514–517) applies the affine Subspace
Theorem to the values at u of a basis of the degree-at-most-m part of
the ideal (f, g), choosing at each place of S a monomial basis of the
quotient ordered by |u^i|_v, and wins the factor ε from the
Hilbert-function count (quotient of dimension O(m^{n−2}) against an
ideal of dimension m^n/n! + O(m^{n−1})); Laurent's theorem then turns
the Zariski closed exceptional set into translates of subgroups. The
proof of Theorem 3.3 (pages 518–519) is a d-uple-embedding application
of the Subspace Theorem that the print credits to Evertse and to
Corvaja–Zannier's two-variable version. Neither proof was checked here.

**Effectivity in the print.** The paper states no effective form of
Theorem 1.1 and does not call it ineffective. Remark 2.5 (page 512)
records Vojta's refinement of the Subspace Theorem — its exceptional set
can be chosen depending only on the hyperplanes H_{i,v}, not on ε, k or
S, and is effectively computable, while the O(1) constant is not — and
Remark 1.15 draws from it only the independence of Z from k, S and Γ
noted above, with the finitely-many-points proviso for inequalities that
carry no O(1) term, Theorem 1.1 among them, and never independence from
ε. No threshold, constant or description of the exceptional translates
is given for Theorem 1.1.

**Prior results as restated.** Theorem 1.2 (page 495) is
Bugeaud–Corvaja–Zannier's theorem, recorded on its own card as [[bugeaud_corvaja_zannier_2003_gcd_upper_bound/_index|the Math.
Z. 2003 gcd bound]]: for multiplicatively independent integers a, b and
every ε > 0, log gcd(a^n − 1, b^n − 1) ≤ ε n for all but finitely many
n. The print writes this bound with ≤ where that card's transcription of
the original has a strict inequality; the two are equivalent for all but
finitely many n and the difference is recorded, not resolved. Below it
the print cites the Adleman–Pomerance–Rumely lower bound, for some
constant c > 0 and all integers a, b > 1 infinitely many positive
integers n with log gcd(a^n − 1, b^n − 1) above exp(c log n / log log n),
as showing the bound close to optimal. Theorem 1.3 (page 495) is the
S-unit-integer version, credited to Corvaja–Zannier and to
Hernández–Luca: for S = {∞, p_1, …, p_t} and every ε > 0, log gcd(u − 1,
v − 1) ≤ ε max{log |u|, log |v|} for all but finitely many pairs of
multiplicatively independent S-unit integers u, v. Theorem 1.5 (page
497) is the n = 2 case of Theorem 1.1 and Theorem 1.6 (page 497) the n =
2 case of Theorem 3.2, both from the Corvaja–Zannier paper carded as
[[corvaja_zannier_2005_height_sunit_points/_index|the
Monatshefte height paper]]; page 497 also records their remark that
Theorem 1.3's multiplicative independence can be weakened to avoiding
the finitely many subgroups u^p = v^q with p, q coprime integers and
|p|, |q| ≤ 1/ε. Theorems 1.7–1.10 (pages 499–500) are the Hadamard
quotient theorem, Corvaja–Zannier's infinitely-often divisibility
theorem, Luca's two-term recurrence gcd bound and Fuchs'
simple-recurrence bound, read at statement level only.

**Linear recurrences (Theorem 1.11, page 501; Lemma 5.1, page 526;
Theorem 5.3, page 528).** Let F(n) = Σ c_i α_i^n and G(n) = Σ d_j β_j^n
be algebraic simple linear recurrences, k a number field containing
every c_i, α_i, d_j, β_j, and S_0 the set of places of k at which every
root has absolute value below 1. Part (a): there are δ > 0 and N such
that at each v in S_0, −min{0, log max{|F(m)|_v, |G(n)|_v}} exceeds δ
min{m, n} once m, n ≥ N — the trivial way to a large common divisor.
Part (b): for ε > 0, if the sum of that quantity over the places
outside S_0 exceeds ε max{m, n} for infinitely many pairs (m, n), then
all but finitely many of those pairs lie on finitely many lines (m, n)
= (a_i t + b_i, c_i t + d_i), t ∈ Z, with integers a_i, b_i, c_i, d_i
and a_i c_i ≠ 0, along which the restricted recurrences F(a_i · + b_i)
and G(c_i · + d_i) have a nontrivial common factor; when S_0 is empty
the same holds for log gcd(F(m), G(n)) > ε max{m, n}. A common factor
is taken in the ring of algebraic simple recurrences whose roots lie in
a torsion-free group, which page 500 identifies with a Laurent
polynomial ring over Q̄, hence a unique factorization domain. The proof
of part (b) (pages 528–531) first reduces, along finitely many
arithmetic progressions, to F, G whose combined roots generate a
torsion-free group of rank r (page 528); Lemma 5.2 (pages 526–527) then
lets the sum outside S_0 be replaced by the sum outside a larger S (page
529); monomial factors are cleared (harmless for the sum outside S,
page 529); Theorem 3.2 in G_m^{2r} is applied to the points (u_1^m, …,
u_r^m, u_1^n, …, u_r^n), and each exceptional translate that holds
infinitely many such points gives a linear relation a m + b n = c (page
530); restricting to the resulting progressions, what remains is the
case of coprime F, G on a common index, handled by Theorem 3.2 in G_m^r
(pages 530–531). Not checked here.

**Vojta's conjecture (Section 1.2, pages 501–505; Section 4, pages
520–526).** Conjecture 1.12 (page 502) is Vojta's Main Conjecture for a
nonsingular complete X with a normal crossings divisor D and a big
divisor A: m_{D,S}(P) + h_K(P) ≤ ε h_A(P) + O(1) off a proper Zariski
closed set. Conjecture 1.13 (page 502) is its version for an admissible
pair (X, V), V open in X with complement D_0 a normal crossings divisor
and K_{(X,V)} = K_X + D_0, for sets of S-integral points on V; Lemma 2.3
(page 511) derives it from Conjecture 1.12. Theorem 1.14 (page 503): X
an n-dimensional nonsingular projective toric variety, π : X̃ → X a
birational morphism from a nonsingular projective X̃, Ṽ = π^{−1}(G_m^n),
D_0 = X̃ \ Ṽ reduced, A big and D effective on X̃, with π(Exc(π)) ∪ Supp
π_*D in general position with X \ G_m^n (containing no point where n
boundary components meet, page 503); then for every ε > 0 there is a
proper Zariski closed Z in X̃ with m_{D,S}(P) + h_{K_X̃ + D_0}(P) ≤ ε
h_A(P) + O(1) at every P in π^{−1}(G_m^n(O_{k,S})) outside Z, so the
pair (X̃, Ṽ) satisfies Vojta's conjecture whenever it is admissible.
Theorem 1.16 (page 505): for a closed subscheme Y of P^n, defined over a
number field, of codimension at least 2 that avoids the n + 1 coordinate
points and a finitely generated Γ in G_m^n(Q̄), h_Y(P) ≤ ε h(P) + O(1)
on Γ outside finitely many translates of proper subgroups; page 504
derives the introduction's inequality (1) from Theorem 1.14, for a
nonsingular Y meeting the coordinate hyperplanes transversally, by
reading the blowup of P^n along Y back on P^n; Theorem 1.16 replaces
transversality by avoidance of the coordinate points and is obtained on
page 522 by combining Theorems 4.1 and 4.3 with Remark 4.2; page 494
calls inequality (1) a geometric or projective version of Theorem 1.1.
Section 4 reaches these through Theorem 4.1 (page 521, the proximity
function of a divisor on P^n avoiding the coordinate points, from
Theorem 3.3), Theorem 4.3 (page 522, the counting function of a
subscheme of P^n of codimension at least 2, from Theorem 3.2), their
toric forms Theorems 4.4 and 4.5 (pages 523–524) and a canonical-divisor
computation (pages 525–526). Page 505 attributes the n = 2 cases to
Corvaja–Zannier's Theorem 1.5 and names Yasufuku's and McKinnon's
related results.

**Corpus hooks and how the print compares.** Two claims consume statements
from this source.
[[../wiki/theory/g2_divergence/L887_farey_source_linear_window_escape/_index|L887]]
consumes the statement of Theorem 3.2 (page 513), whose proof (pages
514–517) its author read, at this card's standing, claims checked and
proof unverified, with the published hypotheses retained; that use gives
the source no higher standing.

[[../wiki/theory/g0_cycles/L1055_proper_prefix_conductor_gcd/_index|L1055]]
specializes Theorem 1.1 (page 494), with Definition 1.4 (page 496), to
the fixed polynomials X-1 and Y-1 on pairs of rational S-units. Its
nonzero determinant hypothesis excludes the identity translates;
the other exceptional translates contribute a bounded divisor. The
result is a proper-prefix conductor gcd bound with no effective
constant, not a bound for the full cycle numerator. The specialization
has author standing, tier 0, and retains this card's source standing:
claims checked, proof unverified.

The other consumers below use the name and shape of the gcd theorems.
The comparisons are between each consumer's description of the paper's
hypotheses and the print; no separate source result page is extracted.

[[../wiki/research/g0_cycles/area1_shell_l372/doors/bcz_gcd_upper_bound/_index|L372's
bcz_gcd_upper_bound door]] reads gcd(2^A − 3^K, ρ(w)), with ρ(w) a sum
of products of powers of 2 and 3, as "the moving-target form of the
Bugeaud–Corvaja–Zannier / Levin gcd problem", recording that Theorem
1.1 (page 494) fixes f and g and varies only u in Γ and that neither
print has a moving-target theorem, plans "fixed run-rank via Levin
as-is" as the first step of its staircase, and sets as its first test
the exact quantifier gap between "Levin's strongest theorem (Theorem
1.1, p. 494, fixed f and g)" and the staircase-sum statement. The print
agrees: the phrase "moving target" does not occur in the text layer,
and in every gcd theorem of the paper the two polynomials are fixed
before the point varies — u moves in Γ, f and g do not. The gcd theorem
of widest scope is Theorem 1.1 (equivalently
Theorem 3.1); the statement nearest a two-index object like 2^A − 3^K is
Theorem 1.11(b), whose recurrences F(m) and G(n) are each single-index,
with the two indices coupled through the exceptional translates in
G_m^{2r}. The moving-target descriptor fits Grieve–Wang (Trans. AMS 373
(2020)), which the frontier lead's citation audit below records as a
separate row. What the door's memo has to fit Theorem 1.1 to is fixed by
the print: a number n of variables and polynomials f, g that do not
change with the word; coprimality as polynomials, not Laurent
polynomials (page 529 shows monomial factors can be cleared when the sum
is taken outside S, as in Theorem 3.2); not both zero at the origin
(with f = x_1 − x_2 vanishing there, g needs a nonzero constant term);
an exceptional set of finitely many translates of proper algebraic
subgroups that may depend on ε (Remark 1.15); and the right side ε max_i
h(u_i), which for u_i = 2^a or 3^b is ε times a log 2 or b log 3 — the
door's "eps * A" up to that constant and the choice of the largest
coordinate. Whether the staircase sum at bounded run-rank meets these
hypotheses is the memo the door owes, not decided here.

[[../wiki/research/g0_cycles/area1_shell_l372/leads/demand_set_published_frontier/_index|L372's
demand_set_published_frontier lead]], through its
[[../wiki/research/g0_cycles/area1_shell_l372/leads/demand_set_published_frontier/evidence/p1_gcd_citations|P1
citation audit]], names Levin among the "Corvaja–Zannier / Levin / Luca
/ Fuchs" kin and quarantines the row: no statement is transcribed and
none is used as support until a primary source is opened. Its opened
rows are Bugeaud–Corvaja–Zannier, Ailon–Rudnick, Cohen–Sonn,
Nguyen-Dang, Grieve–Wang and Silverman; the print restates the first
(Theorem 1.2), cites Ailon–Rudnick and Silverman, and predates
Grieve–Wang. This card's read opens the print at statement level; the
lead's quarantine is its own record and stands.

[[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/s_unit_ascent_path/_index|L526's
s_unit_ascent_path route]] lists Levin in the "subspace-school
moving-gcd family (Bugeaud–Corvaja–Zannier, Corvaja–Zannier, Levin;
conditional completion = Vojta for blowups, Silverman 2005, with Levin's
Theorem 1.14, p. 503, unconditional for blowups of nonsingular
projective toric varieties in general position)", calls the family
rank-blind, cites page 495 for the Adleman–Pomerance–Rumely growth it
sets beside Bugeaud–Corvaja–Zannier's Remark 2, and says the site's
target height "violates every o(h) moving-target hypothesis". Against
the print: the family label and the Subspace-Theorem method agree with
the paper, rank-blind fits Theorem 1.1, whose n is fixed before Γ and Z
are chosen, the Theorem 1.14 clause matches the print's unconditional
theorem for blowups of toric varieties in general position with the
boundary, and page 495 cites the Adleman–Pomerance–Rumely bound as
recorded above; but no theorem of the paper has a moving target or an
o(h) hypothesis (that hypothesis is Grieve–Wang's).

[[../wiki/research/spine_potential/g1_tower_kill_l527/routes/clearance_carry_perimeter_rail/_index|L527's
clearance_carry_perimeter_rail route]] states its print gap as:
Bugeaud–Corvaja–Zannier "and its descendants require fixed bases with
one shared exponent (BCZ), fixed polynomials f, g at a point u varying
in a finitely generated Γ of any rank (Levin, Theorem 1.1, p. 494), or
slowly-moving targets (Grieve–Wang, TAMS; target height = o(argument
height))". The print agrees: Theorem 1.1 has no shared exponent and no
moving target; bases and exponents are free within a finitely generated
Γ of any rank, and its restriction is the third one the route names,
the polynomials f, g and the number of variables fixed, so a target
coupled to the argument — the route's own mantissa — falls outside the
statement for that reason, not because of a shared exponent or an o(h)
hypothesis. Whether Theorem 1.1
can be fitted to the route's object is the same fixed-shape question the
L372 door owes; this digest does not decide it.

[[../wiki/research/spine_potential/g1_tower_kill_l527/routes/band_return_seed_floors/_index|L527's
band_return_seed_floors route]] names "Levin's generalizations" beside
the Corvaja–Zannier and Bugeaud–Corvaja–Zannier gcd bounds as adjacent
print of its multiplier-slot shape, "all ineffective; no effective
variant is in print on this shape", and
[[corvaja_zannier_2004_powers_algebraic_number/_index|the
Corvaja–Zannier Acta card]] repeats the route's words. Against the
print: no effective form of Theorem 1.1 is stated and the only
effectivity remarks are Remarks 1.15 and 2.5 above; the route's label is
a consumer reading consistent with that absence, not a sentence of the
print.

The shelf catalog [[diophantine_s_unit|diophantine_s_unit]]
links the slug without a statement. The "Levin-Wang" almost-unit gcd
bounds named on L527's unexplored_leads_tower door are a different,
joint paper, not this one; that door is not a consumer of this card.

Read status: claims checked — Theorem 1.1 (page 494) with Definition 1.4 (page 496) and the place, height and S-integer conventions of Section 2.3 (page 508); Theorems 3.1 and 3.2 (page 513) and Theorem 3.3 (page 518); Theorem 1.11 (page 501) and the coprimality convention of page 500 — the print's equivalent of part (a) is Lemma 5.1 (page 526) and its restatement of part (b) is Theorem 5.3 (page 528), both read at statement level below; Theorem 1.14 (page 503) and Theorem 1.16 (page 505), with the general-position, big-divisor, proximity-function and S-integral-point definitions of pages 503, 506 and 511 read from the text layer; and the restated Theorems 1.2 and 1.3 (page 495) and 1.5 and 1.6 (page 497) — each read clause by clause on the page image with the text layer as a check; Remarks 1.15 (pages 503–504) and 2.5 (page 512) read for the effectivity record. Read at statement level only, from the text layer and not against any consumer: Conjectures 1.12–1.13 (page 502), Theorem 2.1 (page 507), Theorems 2.4 and 2.6 (page 512), Theorems 1.7–1.10 (pages 499–500), Theorems 4.1–4.5 (pages 521–524), Lemma 5.1 (page 526), Lemma 5.2 (pages 526–527) and Theorem 5.3 (page 528). Unread: every proof (Sections 3–5 were skimmed only to name their instruments and page ranges), the rest of Sections 2.1–2.2 (pages 505–507) beyond Theorem 2.1 and the definitions named above, and the references (pages 531–533). Apart from L887's use of Theorem 3.2 and L1055's specialization of Theorem 1.1 with Definition 1.4, the other consumers use only the name and shape of the gcd theorems — on L372's bcz_gcd_upper_bound door, whose first test, the quantifier gap between the paper's gcd theorem and the staircase-sum statement, remains the read this card owes, and as a named member of the family on L526's s_unit_ascent_path route and L527's clearance_carry_perimeter_rail and band_return_seed_floors routes; L372's demand_set_published_frontier lead keeps its Levin row quarantined; no result page is extracted; proofs not verified.
