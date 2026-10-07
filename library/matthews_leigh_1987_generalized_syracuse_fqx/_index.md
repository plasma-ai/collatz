---
name: matthews_leigh_1987_generalized_syracuse_fqx
title: "Matthews–Leigh (1987): a generalization of the Syracuse algorithm in F_q[x]"
desc: |
  Matthews–Leigh (1987), J. Number Theory 25, 274–278: the Matthews–Watts
  mappings on F_q[x] and its d-adic completion (mixing stated as there,
  not proved here); two mappings on F_2[x] with provably divergent
  trajectories (Examples 1–2, pages 275–278) whose residues mod x follow
  a block pattern with no frequency limit, the second also with
  periodic trajectories T^{2^n}(g_n) = g_n for every n ≥ 1 (least period
  2^n by its (2.22), a consequence the note does not state); L30's
  matthews_cousin_falsifiers lead pins. PDF held; claims checked, proofs
  unverified.
tags: []
sources: []
license: reserved
created: 2026-09-22T11:41:29Z
updated: 2026-10-07T19:37:08Z
---

# Matthews–Leigh (1987): a generalization of the Syracuse algorithm in F_q[x]

[[_index|..]]

[[matthews_leigh_1987_generalized_syracuse_fqx/matthews_leigh_1987_generalized_syracuse_fqx.pdf|matthews_leigh_1987_generalized_syracuse_fqx.pdf]]: ...

***

## Source and access

K. R. Matthews and G. M. Leigh, *A generalization of the Syracuse
algorithm in F_q[x]*, Journal of Number Theory **25** (1987), 274–278.
DOI
[10.1016/0022-314X(87)90032-1](https://doi.org/10.1016/0022-314X(87)90032-1).
The running head reads "JOURNAL OF NUMBER THEORY 25, 274-278 (1987)"
and the printed title "A Generalization of the Syracuse Algorithm in
F_q[x]"; the first page gives the authors' affiliation as the
Department of Mathematics, University of Queensland, St. Lucia,
Brisbane, and records "Communicated by E. Bombieri" and "Received
February 1, 1985". The held file is the publisher's PDF, fetched
2026-09-22 from
`https://www.sciencedirect.com/science/article/pii/0022314X87900321/pdf`
(the article's open-archive PDF link on ScienceDirect, whose per-request
query string is not recorded). It has 5 PDF
pages carrying the printed pages 274–278, a 2003 Acrobat Capture scan
with an OCR text layer that garbles the displays and the subscripts, so
statements must be read on the page images; the first page prints
"Copyright © 1987 by Academic Press, Inc. All rights of reproduction in
any form reserved." and no license notice. Held as
[matthews_leigh_1987_generalized_syracuse_fqx.pdf](matthews_leigh_1987_generalized_syracuse_fqx.pdf):
205,832 bytes.

The paper's one reference is the Matthews–Watts paper carded at
[[matthews_watts_1984_generalized_syracuse/_index|Matthews–Watts (1984)]],
printed here as "Acta Arith. 43 (1984), 75–83" where that card's held
copy prints the pages 167–175; the mapping T on Z and the conjectures
(i)–(iv) the note refers to are that paper's.

## Digest and reading status

The note runs five printed pages, 274–278, on five file pages (file page
= printed page − 273). It carries the Matthews–Watts mappings from Z to
the polynomial ring F_q[x], asserts that their measure theory carries
over, and then shows by two worked examples over F_2 that at least the
analogue of Conjecture (iv) does not: it produces trajectories that are
proved never to become periodic and whose residues mod x nevertheless
follow a fixed block pattern, so that the proportion of steps landing in
either residue class has no limit. Everything below was read on the page
images at 200–400 dpi; the OCR text layer was not relied on.

**Setting (Section 1, page 274).** Fix a polynomial d over F_q of
positive degree and a complete residue system R_d = {x_1, …, x_{N(d)}}
mod d, where N(d) = q^{deg d}. For each class i choose a multiplier m_i
coprime to d, and let r_i be the element of R_d congruent to m_i x_i mod
d. The map T sends f ≡ x_i (mod d) to (m_i f − r_i)/d, display (1.1);
the choice of r_i makes the division exact. A trajectory {T^K(f)}, K ≥
0, is called divergent when it never becomes periodic, and the note's
object of study is how divergent trajectories distribute among residue
classes mod powers of d. The note states, with the words "As in [1]"
(page 274) and no proof of its own, that T extends continuously to the
d-adic completion G of F_q[x], preserves the Haar measure μ normalised
by μ(B(j, d^α)) = 1/N(d^α), and is strongly mixing; the print writes the
ball B(j, d^α) as the set of f in F_q[x] congruent to j mod d^α. It says
that analogues of Conjectures (i)–(iv) of Matthews–Watts suggest
themselves but that the polynomial picture looks harder to predict, and
it does not restate those conjectures. Its declared purpose is to show
that the analogue of Conjecture (iv) fails: it produces divergent
trajectories for which the frequency lim_{N→∞} (1/N) card{K ≤ N : T^K(f)
≡ j (mod d)}, display (1.2) on page 275, has no limit. For the second
example it adds (page 275) that most trajectories appear to be
eventually periodic and that the note establishes only that infinitely
many periods occur.

**Lemma 2.1 (page 275).** Let f in G be the d-adic sum over K ≥ 0 of
r_{i_K} d^K/(m_{i_0} ⋯ m_{i_K}), display (2.1), for any sequence of
indices i_K with 1 ≤ i_K ≤ N(d). Then for every s ≥ 0, T^s(f) is the sum
of the same shape started at K = s, with the power d^{K−s} and the
product of multipliers from m_{i_s} on, display (2.2), and consequently
T^s(f) ≡ x_{i_s} (mod d), display (2.3). The print's proof is two lines:
induction for (2.2), and for (2.3) the congruence of the K = s term
r_{i_s}/m_{i_s} with x_{i_s} mod d. A trajectory's residue sequence can
thus be prescribed by writing its starting point as such a series, which
is what both examples do.

**Example 1 (pages 275–277).** On F_2[x] with d = x, T(f) = f/x when x
divides f and T(f) = ((x + 1)³ f + 1)/x otherwise, display (2.4); in the
notation of (1.1), x_1 = 0, x_2 = 1, m_1 = 1, m_2 = (x + 1)³, r_1 = 0,
r_2 = 1. The note proves (page 276) that the trajectory of the constant
1 is divergent: with K_n = 6(2^n − 1) for n ≥ 0, T^{K_n}(1) = (1 + x² +
x³)^{2^n − 1}, display (2.5), so the trajectory passes through
polynomials of unbounded degree and cannot cycle. It also proves that
the residue of T^s(1) mod x is 1 exactly on the first and third of four
consecutive blocks of each interval [K_n, K_{n+1}), of lengths 2^{n+1},
2^n, 2^n and 2^{n+1} in that order, and 0 on the second and fourth (the
index sequence (2.6) and the congruence (2.7)). Remark 1 (page 276)
draws the counting consequence: below K_n each residue occurs K_n/2
times, display (2.8), while below 2^{n+3} − 6, which is K_n + 2^{n+1},
residue 0 occurs 3·2^n − 3 times and residue 1 occurs 5·2^n − 3 times,
displays (2.9)–(2.10); the proportion of residue 1 therefore returns to
1/2 along one subsequence and approaches 5/8 along another, and the
frequency (1.2) has no limit for j = 0 or for j = 1. Remark 2 (page 276)
is an empirical aside: most trajectories of this map seem to be
divergent, not necessarily with "the above regularity exhibited by
(2.7)" (page 276). The proof (pages 276–277) sets f_n = (1 + x² +
x³)^{2^n − 1}, display (2.11), takes the block sums S_n of the tail
series (2.2) from K_n over [K_n, K_{n+1}), display (2.12), evaluates
S_n in closed form with p = (1 + x)³, display (2.13), states the
recursion f_n = S_n + (x^{3·2^{n+1}}/p^{3·2^n}) f_{n+1}, display
(2.14), with its proof omitted as straightforward, and iterates it to
identify f_n with the tail series from K_n, hence with T^{K_n}(f) by
(2.2), display (2.15); then f_0 = f = 1 gives (2.5), and (2.7) is (2.3).
None of these identities was checked here.

**Example 2 (pages 277–278).** Same ring and modulus, multiplier (x +
1)² on the odd class: T(f) = f/x when x divides f and T(f) = ((x + 1)²
f + 1)/x otherwise, display (2.16). The note states that the trajectory
of 1 + x + x³ is divergent because, with L_n = 5(2^n − 1) for n ≥ 0,
T^{L_n}(1 + x + x³) = (1 + x^{3·2^n+1} + x^{3·2^n+2})/(1 + x + x²),
display (2.17), an exact quotient in F_2[x]; that the residue mod x is
1 throughout [L_n, L_n + 3·2^n), display (2.18), and on the rest of the
interval, [L_n + 3·2^n, L_{n+1}), is 1 exactly at the odd K, display
(2.19); and that the frequency (1.2) again has no limit for j = 0 or j
= 1 (the proportion of residue 1 moves between 4/5 and 7/8). The print
says the argument is similar to Example 1's and writes none of it out.
Then, for n ≥ 1, g_n = 1 + x + ⋯ + x^{2^n − 2} = (1 + x^{2^n − 1})/(1 +
x), display (2.20), satisfies T^{2^n}(g_n) = g_n, display (2.21), and
T^s(g_n) ≡ 1 (mod x) for s = 0 and for odd s below 2^n − 1, ≡ 0 (mod x)
for even s strictly between 0 and 2^n and for s = 2^n − 1, display
(2.22) on page 278. The proof (page 278) takes the index sequence i_j
of period 2^n given by (2.23)–(2.24), gets T^{2^n}(f) = f and (2.22)
from Lemma 2.1, and identifies the series f with g_n for n ≥ 2 by
summing a geometric series in x^{2^n}/q^{2^{n−1}}, q = x² + 1, display
(2.25) and the unnumbered closing display; that closing display is
printed with the left side "f_n" although the object is the f of (2.1),
and the n = 1 case (g_1 = 1) is not written out separately. Not checked
here. A consequence the print leaves to the reader when it claims only
infinitely many periods (page 275): the least period of g_n is exactly
2^n, because a shorter period p would divide 2^n; if p is even, (2.22)
puts the residue 0 at s = p while g_n ≡ 1 (mod x), and if p = 1, then
s = 2^n − 1 is also a period, where (2.22) again puts the residue 0.

**Hooks.**
[[../wiki/research/wall/foundations/golden_mean_conjugacy_l30/leads/matthews_cousin_falsifiers/_index|L30's
matthews_cousin_falsifiers lead]] is the paper's one corpus hook. It
pins the paper, through entry 122 of the shelf's
[[lagarias_2003_annotated_bibliography_1/_index|Lagarias
annotated bibliography]] and the publisher's abstract, as the
theorem-grade falsifier of almost-everywhere-to-pointwise transfer in
the generalized 3x + 1 category: Matthews–Watts supply the a.e. model,
this note a divergent trajectory whose residue statistics provably fail
to be uniform. Read against the print: the two maps are instances of
(1.1) over F_2 with d = x, so the lead's "maps of the same shape" is
right, and the print's F_q[x] frame is realised only at q = 2; "provably
divergent" matches pages 276–277, where divergence is proved for the
trajectory of 1 and asserted for that of 1 + x + x³ with the proof left
as similar, and for no others (Remark 2's "most trajectories" is an
observation, not a theorem); the lead's quoted
"regular behavior" is the bibliography's phrase, where the abstract
credits the trajectories with "an unexpected regularity" (page 274) and
Remark 2 speaks of the regularity of (2.7); the lead's "does not obey
the expected uniformity of distribution" follows the abstract's "a
certain expected uniformity of distribution" (page 274), and the precise
printed statement is that the frequency (1.2) has no limit for j = 0 and
j = 1 along these two trajectories (pages 276 and 277). The lead's title
"to F_q[x]" is the bibliography's rendering; the print reads "in F_q[x]"
on page 274 and in its running head, as the lead itself records; the review
number MR 88f:11116 is the bibliography's, not the print's; journal,
volume, year and pages agree with the print. The division of labour the
lead relies on is also the print's: the almost-everywhere side is
asserted here only as carried over from Matthews–Watts, and only as
measure preservation and strong mixing on G (page 274); the
equidistribution of Haar-almost every point, which the ergodic theorem
draws from these, is not stated in this note, so the a.e. model rests on
[[matthews_watts_1984_generalized_syracuse/theorem_3|Matthews–Watts
Theorem 3]] and this note contributes the pointwise counterexample; the
note proves nothing about the residue distribution of a generic
trajectory, so a phrase such as "provably non-generic distribution"
would combine this note's non-existent frequency with Matthews–Watts's
almost-everywhere equidistribution;
[[../wiki/research/wall/foundations/golden_mean_conjugacy_l30/_index|the L30
collection]] and its
[[../wiki/research/wall/foundations/golden_mean_conjugacy_l30/leads/_index|leads
index]] say only that the residue frequencies provably have no limit,
which is the print's statement. The lead's page
range "Examples 1 and 2, pages 275-278" agrees with the print (Example 1
on 275–277, Example 2 on 277–278). Its parenthetical, repeated in the
leads index (the research leads register carries the lead's description
without it), the Lagarias card's read-status sentence and the p-adic
shelf's row carry this card's read status. The lead's upgrade condition
asks for the divergent-trajectory constructions to be read at corpus
grade; their statements are claims checked below, their proofs are
not verified, and whether that meets the condition is the lead's
decision. The lead's secondary bridge offers these trajectories to
[[../wiki/research/wall/foundations/divergence_dichotomy_l29/doors/lambda_meets_z_plus/_index|L29's
lambda_meets_z_plus door]] as navigation only; nothing about that door
was checked. No claim card consumes any statement of this paper. On the
p-adic dynamics shelf the paper sits beside
[[matthews_watts_1984_generalized_syracuse/_index|Matthews–Watts
(1984)]] and [[matthews_1992_borel_measures/_index|Matthews
(1992)]].

**Read status: claims checked.** Read clause by clause on the page
images: the abstract; the Section 1 setting with display (1.1) and the
frequency (1.2), and the sentences around them (pages 274–275); Lemma
2.1 with (2.1)–(2.3) (page 275); Example 1's map (2.4) with its
parameter list, (2.5), the index sequence (2.6), (2.7), Remark 1 with
(2.8)–(2.10) and its conclusion, and Remark 2 (pages 275–276); Example
2's map (2.16), (2.17)–(2.19) and their conclusion, g_n in (2.20),
(2.21) and (2.22) (pages 277–278); the acknowledgement and the single
reference (page 278). The exponents in (2.13)–(2.15), (2.20) and (2.25)
were confirmed on 400 dpi crops. Nothing on the five pages remains
unread at statement level. No proof grade: the proofs of Lemma 2.1, of
(2.5) and (2.7) through (2.11)–(2.15), of (2.17)–(2.19) (not written out
in the print) and of (2.21)–(2.22) through (2.23)–(2.25) were read as
text to locate them and were not checked, and the measure-theoretic
assertions of page 274 are not proved in this note at all. As a reading
aid, not a proof check, the displayed statements (2.5), (2.7)–(2.10),
(2.17)–(2.19), (2.21)–(2.22) and the least-period consequence were
iterated here over F_2[x] for n ≤ 9 and hold; that awards no grade. No
result page is extracted. A consumer of this card's statements discloses
that they are claims checked and unverified at proof level.
