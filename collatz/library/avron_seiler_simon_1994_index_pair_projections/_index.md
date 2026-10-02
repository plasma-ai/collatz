---
name: library/avron_seiler_simon_1994_index_pair_projections
title: "Avron–Seiler–Simon (1994): the index of a pair of projections"
desc: |
  J. Avron, R. Seiler and B. Simon (1994), J. Funct. Anal. 120, 220–237:
  the Kato dual B = 1 − P − Q of A = P − Q with A² + B² = 1 and
  AB + BA = 0 (Theorem 2.1); the index of a Fredholm pair of projections
  (Section 3); and tr((P − Q)^{2n+1}) = index(P, Q), an integer, for
  P − Q in the trace ideal I_{2n+1} (Theorem 4.1), the "ASS relative
  index" L66's aadic_duality_orbit_transport lead names. Scan held, no
  text layer; pair index and Theorem 4.1 claims checked, proofs not read.
tags: []
sources: []
license: reserved
created: 2026-09-22T11:41:29Z
updated: 2026-09-22T11:41:29Z
---

# Avron–Seiler–Simon (1994): the index of a pair of projections

[[library/_index|..]]

[[library/avron_seiler_simon_1994_index_pair_projections/avron_seiler_simon_1994_index_pair_projections.pdf|avron_seiler_simon_1994_index_pair_projections.pdf]]: ...

***

## Source and access

J. Avron, R. Seiler and B. Simon, *The index of a pair of projections*,
Journal of Functional Analysis **120** (1994), 220–237. DOI
[10.1006/jfan.1994.1031](https://doi.org/10.1006/jfan.1994.1031). The
running head reads "JOURNAL OF FUNCTIONAL ANALYSIS 120, 220–237 (1994)";
the first page gives the authors' affiliations as the Department of
Physics, Technion, Haifa (Avron), the Fachbereich Mathematik,
Technische Universität Berlin (Seiler) and the Division of Physics,
Mathematics and Astronomy, California Institute of Technology (Simon),
and records "Communicated by L. Gross" and "Received March 1, 1993". The
held file is the publisher's PDF, fetched 2026-09-22 from
`https://www.sciencedirect.com/science/article/pii/S0022123684710317/pdf`
(the article's open-archive PDF link on ScienceDirect, whose per-request
query string is not recorded). It has 18 PDF pages carrying the printed
pages 220–237, a 1999 scan (Acrobat PDFWriter) with no text layer: no
page yields any extractable text, so the file was identified on the
image of its first page and every statement must be read on the page
images. The first page prints "Copyright © 1994 by Academic Press, Inc.
All rights of reproduction in any form reserved." and no license notice.
Held as
[avron_seiler_simon_1994_index_pair_projections.pdf](avron_seiler_simon_1994_index_pair_projections.pdf):
497,873 bytes, SHA-256
`1682e59f01b7e2ff6e5ab74cf950c3df2f95f0b7fc051bb212ed210aa247011d`.

## Digest and reading status

The paper studies two orthogonal projections P and Q on a Hilbert space
through the difference A = P − Q and the operator B = 1 − P − Q, which it
names the Kato dual of A. Its printed pages 220–237 are PDF pages 1–18
(printed page = PDF page + 219). For this digest the abstract and
introduction (pages 220–221) and the statements of Sections 2–6 and the
appendix (pages 222–236) were read on the page images, and the statements
the two consumers named below rest on were read clause by clause: the
Section 3 definition of a Fredholm pair and Proposition 3.1 (page 224),
the kernel and cokernel identifications (3.2a)–(3.2b) (page 225),
Proposition 3.2 (page 225), Theorem 4.1 (page 227), the appendix's
definition of a Fredholm operator (page 233) and the shift example
(page 221).

**What the paper proves.** Section 2 (pages 222–224): Theorem 2.1 gives
A² + B² = 1, which the paper attributes to Kato, and the anticommutation
AB + BA = 0, which it presents as new; Corollary 2.2 has (P − Q)²
commuting with P and Q; Theorem 2.3 says that when ‖P − Q‖ < 1 there is
a unitary V with VPV⁻¹ = Q and VQV⁻¹ = P (2.7), its proof taking
V = sgn(B), sharpening Kato's unitary U with UQU⁻¹ = P. Section 3
(pages 224–227) defines the index of a pair: for orthogonal projections
P, Q on a separable Hilbert space, the pair (P, Q) is Fredholm when QP,
restricted to Ran P and regarded as a map into Ran Q, is a Fredholm
operator, and the index of that operator is, in the paper's words, "the
index of the pair, written index (P, Q)" (page 224). Proposition 3.1
characterizes Fredholm pairs: 1 and −1 are isolated in spec(P − Q), and
the eigenspaces Ker(P − Q − 1) and Ker(P − Q + 1) are finite dimensional;
then index(P, Q) = dim Ker(P − Q − 1) − dim Ker(P − Q + 1) (3.1). Its
proof identifies the kernel of the restricted QP with Ran P ∩ Ker Q =
Ker(P − Q − 1) (3.2a) and the orthogonal complement of its range inside
Ran Q with Ran Q ∩ Ker P = Ker(P − Q + 1) (3.2b), the form of the index
the abstract states. Proposition 3.2: the pair is Fredholm exactly when
P − Q = F + D with F and D self-adjoint, F of finite rank and ‖D‖ < 1.
Theorem 3.3 (page 226) extends Theorem 2.3: a Fredholm pair is
interchanged by some unitary if and only if its index is 0. Theorem 3.4:
index(Q, P) = −index(P, Q), invariance under conjugating both
projections by one unitary, and additivity index(P, R) = index(P, Q) +
index(Q, R) for Fredholm pairs (P, Q) and (Q, R) when P − Q or Q − R is
compact; the two-by-two example on page 227 shows that the compactness
hypothesis cannot be dropped. Section 4 (pages 227–228): Theorem 4.1
takes self-adjoint projections with P − Q lying in some trace ideal
I_{2n+1} and concludes that tr((P − Q)^{2n+1}) is an integer equal to
index(P, Q), with tr((P − Q)^{2n+1}) = tr((P − Q)^{2m+1}) for every
m ≥ n (4.1); Theorem 4.2 has the eigenvalue multiplicities of P − Q
symmetric, m_λ = m_{−λ} for λ ≠ ±1. Page 228 gives two proofs of
Theorem 4.1, one through Lidskii's theorem and the symmetry of Theorem
4.2, one through a commutator identity (4.2) that makes the odd traces
stabilize; neither was checked here. Section 5 (pages 228–231) sets
Q = UPU⁻¹ for a unitary U and writes index(P; U) for index(P, UPU⁻¹);
Proposition 5.1 (page 229) gives additivity in U, conjugation invariance
and index(P; Uⁿ) = n · index(P; U); Theorem 5.2 (page 229) has (P, U)
Fredholm exactly when the compression PUP is Fredholm on Ran P, with
index(P; U) = −index(PUP on Ran P) = index(PU⁻¹P on Ran P); Theorem 5.3
(page 230) expresses index(P; U) as tr((P − UPU⁻¹)^{2n+1}) and as
tr(([P, U]U*)^{2n+1}) when the commutator [P, U] lies in I_{2n+1}, and
as the difference tr((P − PUPU⁻¹P)ⁿ) − tr((P − PU⁻¹PUP)ⁿ) of two traces
of n-th powers under I_n hypotheses; a remark on page 231 places the γ_n
difference formula in Hörmander and Fedosov and credits Connes with a
special case of the commutator-trace formula β_n. Section 6 (pages
231–232), Theorem 6.1, drops self-adjointness: for arbitrary projections
on a separable Hilbert space with P − Q ∈ I_{2n+1}, the pair is Fredholm
and the stabilized odd trace is again index(P, Q).
The appendix (pages 232–236) collects the Fredholm theory used, from the
definition on page 233 (a closed operator with closed range and
finite-dimensional kernel and range complement,
index(T) = dim Ker T − dim (Ran T)^⊥) through Theorem A.4, Corollary A.5,
Theorem A.6 with its algebraic-multiplicity index formula (A.1) and trace
form (A.2), Theorem A.7 (index of a product, (A.3)) and Lemmas A.8–A.9.
Page 237 carries the acknowledgments, a note added in proof recording
that Kato had the anticommutation relation of Theorem 2.1(2) in an
unpublished 1971 manuscript and pointing to C. Davis's 1958 paper on the
separation of two subspaces, and ten references, among them Effros's
integrality of tr(P − Q) for trace-class P − Q, Kato's 1955 report and
1966 book, and Simon's *Trace Ideals*.

**Conventions that matter to the consumers.** Projections are orthogonal
(self-adjoint) throughout Sections 2–5, and the Section 3 definition asks
for a separable Hilbert space. Every trace in the paper is the ordinary
trace of a trace-class operator, and I_p is what the print calls the
trace ideal (pages 220, 227, 231); the print never says Schatten class
and cites Simon's *Trace Ideals* [10] for Lidskii's theorem (pages 228,
235). The index is signed so that vectors of Ran P annihilated by Q
count positively and vectors of Ran Q annihilated by P count negatively.
The introduction's example (page 221) fixes this sign on ℓ²(Z): Ran P is
the sequences vanishing at every n ≤ −1 and Ran Q the sequences
vanishing at every n ≤ 0, so P − Q is the projection onto the n = 0
coordinate, and the print records tr(P − Q) = 1 and Q = UPU⁻¹ for the
left shift U. When P and Q commute, P − Q is diagonal in a common
eigenbasis with entries 1, 0 and −1, so by Proposition 3.1 the pair is
Fredholm exactly when both eigenspaces at ±1 are finite dimensional, and
when it is not, Theorem 4.1 is unavailable as well: an operator with
infinitely many eigenvalues of modulus one is not compact and so lies in
no I_{2n+1}.

**Hooks.**
[[research/wall/foundations/no_affine_linearization_l66/leads/aadic_duality_orbit_transport/_index|L66's aadic_duality_orbit_transport lead]]
lists the paper's DOI among its sources and uses the pair index twice in
its own candidate proofs, both times by the notion rather than by a
numbered statement. In its centrality paragraph it says that a
Fredholm-pair index of the positivity projection P_+ against a projection
commuting with it, when defined at all, is a bare difference of two
diagonal counts: that is (3.1) read for commuting projections, whose two
eigenspaces at ±1 are Ran P_+ ∩ Ker Q and Ran Q ∩ Ker P_+ by
(3.2a)–(3.2b). In its paragraph on the four failed receptions it says
that the "ASS relative index" of P_+ against a projection Q of the
profinite C*-diagonal is undefined, because such a Q is periodic on the
integer basis and the kernel or cokernel of the pair is therefore
infinite, and that P_+ − Q has infinitely many diagonal entries of
modulus one, so no Schatten-ideal regularization exists either: the
first clause is the Section 3 definition with (3.2a)–(3.2b), the second
is the failure of Theorem 4.1's hypothesis P − Q ∈ I_{2n+1}. Both uses
agree with the print.
[[theory/wall/foundations/L586_recorded_transport_pair_form/evidence/verify/report|The L586 verification record]]
re-derives the second step under its Subject A claim A4 (a
profinite-diagonal Q has periodic support, so the pair is not Fredholm
and P_+ − Q is not compact) and restates the first under claim A1 (a
defined relative index against a commuting projection has only
block-dimension content); both agree with the print. Two differences of
wording are recorded here as facts about the records, and neither
consumer is changed: the paper calls the invariant the index of the pair,
index(P, Q), and never "relative index", the consumers' term; and the
paper says trace ideal I_{2n+1} where the lead says Schatten ideal. One
sign to keep in view when the lead is read beside the paper: the lead
computes indices of compressions P_+ w P_+ directly, and Theorem 5.2
relates such a compression index to the pair index with a sign change,
index(P; U) = −index(PUP on Ran P); the lead does not cite the theorem,
and no comparison arises. No claim consumes a statement of this paper;
the two uses above frame a research argument and its review. No subject
guide covers operator theory; on the shelves the card sits with the
lead's other operator-algebra sources,
[[library/mori_2025_collatz_operators/_index|Mori (2025)]] and
[[library/juschenko_monod_2013_cantor_systems_amenable/_index|Juschenko–Monod (2013)]],
which have no guide row either.

**Read status: claims checked** for the Section 3 definition of a
Fredholm pair and Proposition 3.1 with (3.1) (page 224), the
identifications (3.2a)–(3.2b) (page 225), Proposition 3.2 (page 225),
Theorem 4.1 (page 227), the appendix's definition of a Fredholm operator
(page 233) and the shift example (page 221), each read clause by clause
on the page images and compared with the two consumers named above,
which agree with the print. Theorems 2.1, 2.3, 3.3, 3.4, 4.2, 5.1–5.3
and 6.1 and the appendix's other statements were read at statement level
to frame these and are consumed nowhere, so they carry no grade. No
proof was verified: pages 222–236 print the proofs, and none was
compared with its statement, so no proof grade applies. This card
extracts no result page.
