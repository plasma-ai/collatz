---
name: corvaja_zannier_2004_powers_algebraic_number
title: "Corvaja–Zannier (2004): approximations to powers of an algebraic number"
desc: |
  Corvaja–Zannier (2004): the Main Theorem -- for a finitely generated group
  Γ of algebraic numbers, δ ≠ 0 algebraic and ε > 0, only finitely many pairs
  (q, u) ∈ Z × Γ have |δqu| > 1, δqu not pseudo-Pisot and
  0 < ‖δqu‖ < H(u)^{−ε} q^{−d−ε}, d = [Q(u) : Q] -- settling Mahler's question
  (Theorem 1) and Mendès France's period problem (Theorem 2); the
  band_return_seed_floors route lists it as the source of its lingering-face
  import.
tags: []
sources: []
license: reserved
created: 2026-09-09T17:59:57Z
updated: 2026-11-25T05:13:14Z
---

# Corvaja–Zannier (2004): approximations to powers of an algebraic number

[[_index|..]]

[[corvaja_zannier_2004_powers_algebraic_number/main_theorem|main_theorem]]: For Γ ⊂ Q̄* finitely generated, δ ∈ Q̄* and ε > 0, only finitely many pairs
(q, u) ∈ Z × Γ with d = [Q(u) : Q] satisfy |δqu| > 1, δqu not pseudo-Pisot
and 0 < ‖δqu‖ < H(u)^{−ε} q^{−d−ε} (page 177); ‖·‖ is the distance to the
nearest integer and H the absolute Weil height; finiteness only, by the
subspace theorem.

***

## Source and access

Pietro Corvaja and Umberto Zannier, *On the rational approximations to the
powers of an algebraic number: Solution of two problems of Mahler and Mendès
France*, Acta Mathematica **193** (2004), no. 2, 175–191, DOI
[10.1007/BF02392563](https://doi.org/10.1007/BF02392563) (Crossref). The
first page's header reads "Acta Math., 193 (2004), 175–191 © 2004 by
Institut Mittag-Leffler. All rights reserved." The corpus cites no preprint
and none is recorded here.

The inspected copy is Project Euclid's file for the DOI
(`https://projecteuclid.org/journalArticle/Download?urlId=10.1007%2FBF02392563`).
The copy read was
`corvaja_zannier_2004_powers_algebraic_number.pdf`
(788,437 bytes). It has 17 PDF pages, journal pages 175–191. It is a scan whose
text layer garbles Greek letters and symbols, so the statements below were read
on the page images. The pages read print no usage notice beyond the header's
rights line. Distinct from the
[[bugeaud_corvaja_zannier_2003_gcd_upper_bound/_index|Bugeaud–Corvaja–Zannier (2003)]] and
[[corvaja_zannier_2005_height_sunit_points/_index|Corvaja–Zannier
(2005)]] cards, which the consuming route names beside this paper.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Digest and reading status

The introduction (§1, pages 175–177) recalls Mahler's theorem that for
rational α > 1 not an integer and 0 < l < 1 the fractional part of α^n
exceeds l^n for all but finitely many n, proved with a p-adic Roth theorem
after Ridout; Mahler asked which algebraic numbers share the property, a
Pisot number (a real algebraic integer α > 1 whose other conjugates have
absolute value less than 1) being a counterexample. With
‖x‖ := min{|x − m| : m ∈ Z} the distance to the nearest integer, Theorem 1
(page 176): let α > 1 be a real algebraic number and 0 < l < 1; if
‖α^n‖ < l^n for infinitely many natural numbers n, then α^d is a Pisot
number for some positive integer d, and in particular α is an algebraic
integer; the conclusion is best possible and fails without the algebraicity
hypothesis (appendix). Theorem 2 (page 176) answers Problem 6 of Mendès
France: for a real quadratic irrational α > 0 that is neither the square root
of a rational number nor a unit in the ring of integers of Q(α), the period
length of the continued fraction of α^n tends to infinity with n; for α the
square root of a rational, the period length for α^{2n+1} tends to infinity;
for α a unit it is bounded. The Definition (page 176): a complex algebraic
number α is pseudo-Pisot when (i) |α| > 1 and all its conjugates have absolute
value strictly less than 1 and (ii) its trace Tr_{Q(α)/Q}(α) is an integer;
the algebraic integers among them are the Pisot numbers. The
[[corvaja_zannier_2004_powers_algebraic_number/main_theorem|Main
Theorem]] (page 177), the tool for both theorems: for Γ ⊂ Q̄* a finitely
generated multiplicative group of algebraic numbers, δ ∈ Q̄* and ε > 0, there
are only finitely many pairs (q, u) ∈ Z × Γ with d = [Q(u) : Q] such that
|δqu| > 1, δqu is not a pseudo-Pisot number and (1.1) 0 < ‖δqu‖ < H(u)^{−ε}
q^{−d−ε}; conversely a Pisot α with q = 1 and u = α^n gives infinitely many
solutions of 0 < ‖qu‖ < H(u)^{−ε} for a suitable ε > 0. The authors read it
as a Thue–Roth inequality with a moving target, as the theorem in [CZ] — their
paper on the length of the continued fraction for the ratio of two power sums,
cited as to appear in J. Théor. Nombres Bordeaux — where they considered
quotients of power sums with integral roots instead of elements of a finitely
generated multiplicative group. §2 (pages 177–186) fixes the notation
— K a number field Galois over Q, places v with absolute values normalized
so that the product formula holds and the absolute Weil height is
H(x) = ∏_v max{1, |x|_v} — and proves the Main Theorem and Theorem 1:
Lemma 1 (page 178), which the authors note can be deduced from a theorem of
Evertse, is proved with the subspace theorem in the form [S, Chapter V,
Theorem 1D']; Lemma 2 (page 179) is a special case of the unit-equation
theorem of Evertse and van der Poorten–Schlickewei; Lemma 3 (page 180) is
the key lemma, again by the subspace theorem; then come the proof of the
Main Theorem (pages 183–184), Lemma 4 (page 184), by which an algebraic α
with positive integers q_n, log q_n = o(n), making the trace of q_n α^n a
non-zero integer for infinitely many n is a root of a rational number or an
algebraic integer, and the proof of Theorem 1 (pages 185–186). §3 (pages
186–190) proves Theorem 2 through Lemma 5 (page 188), and the appendix
(pages 190–191) constructs a real α > 1 with ‖α^n‖ ≤ 2^{−n} for infinitely
many n and no power α^d a Pisot number, necessarily transcendental by
Theorem 1. The Main Theorem as printed asserts finiteness only: no count of
the pairs and no bound on q or on H(u) appear in its statement, and the
introduction announces the Schmidt subspace theorem as the method; no
effectivity remark was read on the pages inspected.

The corpus lists the Main Theorem as a source on one route and consumes it
there as a candidate import.
[[../wiki/research/spine_potential/g1_tower_kill_l527/routes/band_return_seed_floors/_index|The
band_return_seed_floors route]] names it in its sources, and on its
lingering face D_i ≤ log₂ r_i + O(1) reads every block of a realizer as a
Main-Theorem data point with q = M_i ∈ Z, u = 3^{b_i} 2^{−a_i} in Γ = ⟨2, 3⟩
and 0 < ‖qu‖ = C_i/2^{a_i} < (12/5)·2^{−D_{i+1}−1}; its stated lever is the
free integer-multiplier slot, pricing the mantissa at |q|^{−1−ε} without the
height degradation of the Matveev-lane bounds, with strict positivity
discharged by the carry's oddness; the composed candidate is marked
demand-side only and pending adversarial audit, and the route names the
Corvaja–Zannier gcd bounds, Levin's generalizations and
Bugeaud–Corvaja–Zannier as adjacent print of the same multiplier-slot shape,
all ineffective. No claim consumes the theorem.

Against the print, the route's reading fits the statement with δ = 1 and
d = 1 (u rational), where q^{−d−ε} is q^{−1−ε}, and three hypotheses need
saying at the instance. Inequality (1.1) carries the factor H(u)^{−ε} as well
as q^{−d−ε}, so the height of u = 3^b 2^{−a}, H(u) = max(3^b, 2^a), enters the
threshold the route must beat; the route's summary names only the q-factor.
The hypothesis |δqu| > 1 must hold for each pair used. And for rational δqu
the pseudo-Pisot exclusion is automatic once ‖δqu‖ > 0, since a rational
pseudo-Pisot number is an integer of absolute value greater than 1. The
statement's q^{−d−ε} reads q as a positive integer; the route writes |q|.
The route's lingering-face section carries these cautions beside its import.

**Read status: claims checked.** The introduction (pages 175–177) —
Theorems 1 and 2, the Definition and the Main Theorem — and the notation
paragraph of §2 (page 177) were read clause by clause on the page images;
in the remainder of §2, in §3 and in the appendix only the section headings,
the statements of Lemmas 1–5 and the appendix's statement were read on the
page images, for their location and shape. No proof is verified.

## Outside formalization

Ralf Stephan's Lean formalization of the whole paper is registered on
Palomar as
[PALOMAR-2026-09-27-000002, version 1](https://palomar-registry.org/entry?id=PALOMAR-2026-09-27-000002&version=1),
registered 2026-09-27: the library `CorvajaZannier2004` of his repository
[Subspace-Theorems](https://github.com/rwst/Subspace-Theorems), under
Apache-2.0, at the commit the record pins, built on that repository's
libraries ArithmeticHeights and DiophantineApproximation, whose Subspace
Theorem it uses. The registry record, read through Palomar's public data
interface on 2026-11-25, names as formalized the Main Theorem, Lemmas 1–5,
Theorems 1 and 2, the Proposition in the proof of Theorem 2 and the
Appendix; it compares eleven statements, among them
`finite_setOf_not_isPseudoPisot` and `exists_isPisot_pow_of_frequently`,
and calls the library free of `sorry` and within the axioms `propext`,
`Quot.sound` and `Classical.choice`. It records the toolchain
`leanprover/lean4:v4.35.0-rc3`, a check by the registry's workflow with the
nanoda and con-ron kernels, a trust level of high, an automated review with
outcome neutral and no warnings, and the paper's authors as not contacted.
The advisory of 2026-08-02 on a Lean 4 kernel soundness defect
(https://openwall.com/lists/oss-security/2026/08/02/1) states the affected
range as all Lean 4 versions up to and including v4.31.0, with nightlies
through 2026-07-27, and the fix as nightly-2026-07-29; v4.35.0-rc3 lies
outside that range. The formal statements were not read against the paper
here, and the development has not been built, replayed or audited: these
are the registry's and the author's checks, reported and not counted, the
read status above is unchanged, and no corpus page consumes the
formalization.

## Extracted result

- [[corvaja_zannier_2004_powers_algebraic_number/main_theorem|Main Theorem: finitely many well-approximating pairs (q, u) in Z × Γ]].
