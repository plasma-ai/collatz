---
name: baccelli_cohen_olsder_quadrat_1992_synchronization_linearity
title: "Baccelli–Cohen–Olsder–Quadrat (1992): the max-plus cyclicity theorem"
desc: |
  Baccelli–Cohen–Olsder–Quadrat (1992), Chapter 3 only: the max-plus
  cyclicity theorem, Theorem 3.112 (web edition page 150) with Theorems
  3.109 and 3.23 behind it -- the powers of a matrix over (R ∪ {−∞}, max,
  +) are asymptotically periodic with period the cyclicity of the critical
  graph, and exactly periodic under the printed connectedness hypotheses
  -- the classical theorem that L41's Lemma N cites for its
  within-component normal form. Nothing else in the book is carded.
tags: []
sources: []
license: reserved
created: 2026-09-09T17:54:16Z
updated: 2026-10-07T05:43:05Z
---

# Baccelli–Cohen–Olsder–Quadrat (1992): the max-plus cyclicity theorem

[[_index|..]]

[[baccelli_cohen_olsder_quadrat_1992_synchronization_linearity/baccelli_cohen_olsder_quadrat_1992_synchronization_linearity.pdf|baccelli_cohen_olsder_quadrat_1992_synchronization_linearity.pdf]]: ...

[[baccelli_cohen_olsder_quadrat_1992_synchronization_linearity/theorem_3_112|theorem_3_112]]: Theorem 3.112 (web edition, page 150): every matrix over
(R ∪ {−∞}, max, +) with maximum cycle mean e = 0 is asymptotically
cyclic with asymptotic cyclicity the cyclicity rho of its critical
graph, and is rho-cyclic when G(A) and G(A^rho) are connected; with
Theorem 3.109 (page 149, the strongly connected, cyclicity-1 case) and
Theorem 3.23 (page 111, the eigenvalue of an irreducible matrix is its
maximum cycle mean).

***

## Source and access

François Baccelli, Guy Cohen, Geert Jan Olsder, and Jean-Pierre Quadrat,
*Synchronization and Linearity: An Algebra for Discrete Event Systems*,
Wiley Series in Probability and Mathematical Statistics, John Wiley &
Sons, Chichester, 1992, ISBN 0 471 93609 X. The book is out of print and
the authors host a free electronic edition; the inspected copy is that
file
(`https://www.rocq.inria.fr/metalau/cohen/documents/BCOQ-book.pdf`,
linked from Guy Cohen's page
`https://www.rocq.inria.fr/metalau/cohen/SED/SED1-book.html`). Held
as
[baccelli_cohen_olsder_quadrat_1992_synchronization_linearity.pdf](baccelli_cohen_olsder_quadrat_1992_synchronization_linearity.pdf):
4,344,993 bytes. It has 501 PDF pages, PDF creation date 6 February 2002,
opening with a "Preface to the Web Edition". Its copyright statement reads,
verbatim: "One may freely use and print this document for one's own purpose or
even distribute it freely, but not commercially, provided it is distributed in
its entirety and without modifications, including this preface and copyright
statement. Any use of the contents should be acknowledged according to the
standard scientific practice." The card records the notice as printed; it names
no license, so the copyright stands. The preface warns that the corrections of
this edition "may result in a different pagination with respect to the original
paper version of the book" while "there are, however, no changes in the
numbering of equations, theorems, remarks, etc."; so the theorem numbers below
hold for the 1992 print, the page numbers are the web edition's (printed page n
is PDF page n + 16), and the print was not inspected. The statements were read
on the page images.

## Digest and reading status

Only the consumed statement is carded: the cyclicity theorem for
max-plus matrix powers in Chapter 3, "Max-Plus Algebra", Section 3.7,
"Asymptotic Behavior of A^k" (pages 143–151), with the definitions and
the two earlier results it rests on. The setting is R_max = (R ∪ {−∞},
max, +) with zero element epsilon = −∞ and unit e = 0, A^k the k-th
max-plus power of an n × n matrix, G(A) its precedence graph, a
maximal strongly connected subgraph written m.s.c.s. (Definition 2.2,
page 37), the cycle mean of a circuit its weight divided by its length
(Definition 2.18, page 46), a graph connected when any two nodes are joined by a
chain and strongly connected when any two nodes are joined by a path
(pages 36–37), and A irreducible when no renumbering of its nodes gives
it an upper triangular block structure (Definition 2.13, page 44), which
holds if and only if G(A) is strongly connected (Theorem 2.14, page 45).
Theorem 3.23 (Section 3.2.4, page 111): if A is irreducible, or
equivalently G(A) is strongly connected, there exists one and only one
eigenvalue (but possibly several eigenvectors), equal to
the maximum cycle mean lambda = max over circuits zeta of G(A) of
|zeta|_w / |zeta|_l; Remark 3.24 (page 112) adds that for a general
matrix every eigenvalue is a cycle mean. Section 3.7 (page 143) assumes
the maximum cycle mean is e, normalizing A by lambda otherwise through
A^k = lambda^k (lambda^{-1} A)^k, so that all circuits have nonpositive
weight and some have weight e. Definition 3.94 (page 143), for a
normalized matrix: a circuit is critical if its weight is e; the
critical graph G^c(A) consists of the nodes and arcs of G(A) lying on
critical circuits; the cyclicity of an m.s.c.s. is the gcd of the
lengths of its circuits, and the cyclicity of a graph the lcm of the
cyclicities of its m.s.c.s.'s. Definition 3.103 and Theorem 3.105 (page
147) give the spectral projector Q, with AQ = QA = Q^2. Theorem 3.108
(page 148): the powers A^k converge to Q, in the topology
|x_n − x|_e = |exp(x_n) − exp(x)| -> 0 that makes convergence to epsilon
meaningful, if and only if the cyclicity of each m.s.c.s. of G^c(A) is
1. Theorem 3.109 (page 149): suppose G(A) is strongly connected; then
there is a K with A^k = Q for all k >= K if and only if the cyclicity of
each m.s.c.s. of G^c(A) is 1. Definition 3.111 (page 150): A is cyclic
if there are d and M with A^{m+d} = A^m for all m >= M, the least such d
its cyclicity, and asymptotically cyclic if there is a d such that for
every eta > 0 some M has sup_{ij} |(A^{m+d})_{ij} − (A^m)_{ij}|_e <= eta
for all m >= M.
[[baccelli_cohen_olsder_quadrat_1992_synchronization_linearity/theorem_3_112|Theorem
3.112]] (page 150): any matrix is asymptotically cyclic, its asymptotic
cyclicity equals the cyclicity rho of G^c(A), and if G(A) and G(A^rho)
are connected the matrix is rho-cyclic; the proof (pages 150–151)
applies Theorems 3.108–3.109 to B = A^rho. Nothing else in the book was
read, and no proof is verified.

The corpus consumes the theorem in one place, at proof level.
[[../wiki/theory/models_computation/L41_trajectory_forcing_kill/_index|L41]]
lists the book in its sources as "ch. 3 (max-plus cyclicity theorem)",
and
[[../wiki/theory/models_computation/L41_trajectory_forcing_kill/_proof|its
proof]] cites "the max-plus cyclicity theorem for irreducible matrices
(Synchronization and Linearity, ch. 3)" in step (1) of Lemma N for the
within-component normal form: for a strongly connected component C with
at least one edge, integers gamma_C >= 1 and L_C and the maximum cycle
mean lambda_C such that (A_C^{⊗l})_{xy} = lambda_C l + phi^C_{xy}(l mod
gamma_C) for all l >= L_C, with phi^C_{xy} equal to −∞ exactly on the
residues with no walk of length l. L41's standing paragraph describes a
review that audited the Baccelli cyclicity citation against its actual
irreducibility hypothesis; no record of that review is retained, and L41
is author-recorded (tier 0). Comparison with the print:
lambda_C is Theorem 3.23; the displayed form says that
lambda_C^{-1} A_C is cyclic in the sense of Definition 3.111 with
cyclicity dividing gamma_C, which for an irreducible matrix whose
critical graph has cyclicity rho = 1 is Theorem 3.109 (finite
convergence to Q), and for rho > 1 is the rho-cyclicity clause of
Theorem 3.112. That clause is printed under the hypothesis that G(A_C)
and G(A_C^rho) are connected, and for an irreducible A_C whose own
graph has cyclicity c > 1 the graph G(A_C^rho) is not connected: every
critical circuit is a circuit of G(A_C), so rho is a multiple of c and
A_C^rho has no arc between the c cyclic classes. L41's dimension-3
sharpness witness is such a case, its component {1, 2} carrying one
circuit of length 2, so for that block the printed clause does not
apply as stated, while the first clause of Theorem 3.112 gives only
asymptotic cyclicity. The exact form is true for every irreducible
matrix -- it is the cyclicity theorem as stated, for instance, in
Heidergott–Olsder–van der Woude, *Max Plus at Work* (2006), Theorem 3.9,
not held here, and it follows from Theorem 3.109 applied block by block
to the cyclic classes, on each of which A_C^rho is strongly connected
with critical cyclicity 1 -- but that block argument is not printed in
this book. This is a locator-precision finding for L41's citation,
recorded here and not adjudicated: the mathematics of Lemma N is not
questioned, only which printed statement covers its rho > 1 blocks.
[[../wiki/theory/models_computation/L51_per_residue_affine_impossibility/_index|L51]]
consumes the per-residue affine output of Lemma N and cites nothing
from the book; the
[[../wiki/research/models_computation/trajectory_forcing_kill_l41/doors/single_rate_reduction/_index|single_rate_reduction
door]] records the refuted single-rate version without citing it.

**Read status: claims checked.** The opening of Section 3.7 and
Definition 3.94 (page 143), Theorems 3.108 and 3.109 with their proofs'
first lines (pages 148–149), Definition 3.111 and Theorem 3.112 with
the opening of its proof (page 150) were read clause by clause on the
page images of the web edition; Theorem 3.23 and Remark 3.24 (pages
111–112), Definitions 2.2, 2.13 and 2.18 and the connectedness
definitions (pages 36–46) were read in the text layer for their
statements, and Theorem 2.14 (page 45) on the page image. No proof is
verified, the rest of the book is unread, and
the 1992 print was not inspected.

## Extracted result

- [[baccelli_cohen_olsder_quadrat_1992_synchronization_linearity/theorem_3_112|Theorem 3.112: cyclicity of max-plus matrix powers, with Theorems 3.109 and 3.23]].
