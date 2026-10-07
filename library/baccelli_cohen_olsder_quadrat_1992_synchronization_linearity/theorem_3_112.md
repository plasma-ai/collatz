---
name: baccelli_cohen_olsder_quadrat_1992_synchronization_linearity/theorem_3_112
title: "Theorem 3.112: cyclicity of max-plus matrix powers"
desc: |
  Theorem 3.112 (web edition, page 150): every matrix over
  (R ∪ {−∞}, max, +) with maximum cycle mean e = 0 is asymptotically
  cyclic with asymptotic cyclicity the cyclicity rho of its critical
  graph, and is rho-cyclic when G(A) and G(A^rho) are connected; with
  Theorem 3.109 (page 149, the strongly connected, cyclicity-1 case) and
  Theorem 3.23 (page 111, the eigenvalue of an irreducible matrix is its
  maximum cycle mean).
tags: []
sources: []
created: 2026-09-09T17:54:16Z
updated: 2026-10-07T05:43:05Z
---

# Theorem 3.112: cyclicity of max-plus matrix powers

[[baccelli_cohen_olsder_quadrat_1992_synchronization_linearity/_index|Source digest]]

***

## Statement

Setting (Chapter 3, Section 3.7, page 143 of the web edition). Matrices
have entries in R_max = (R ∪ {−∞}, max, +), with epsilon = −∞ and
e = 0; A^k is the k-th max-plus power, so (A^k)_{ij} is the maximum
weight of a path of length k from j to i in the precedence graph G(A),
and |x|_e-convergence means |exp(x_n) − exp(x)| -> 0. An m.s.c.s. is a
maximal strongly connected subgraph (Definition 2.2, page 37); a graph
is connected if any two nodes are joined by a chain and strongly
connected if any two nodes are joined by a path (pages 36–37); A is
irreducible if no renumbering of its nodes gives it an upper triangular
block structure (Definition 2.13, page 44), which holds if and only if
G(A) is strongly connected (Theorem 2.14, page 45).

Theorem 3.23 (Section 3.2.4, page 111). If A is irreducible, or
equivalently if G(A) is strongly connected, there exists one and only
one eigenvalue (but possibly several eigenvectors). This eigenvalue is
equal to the maximum cycle mean of the graph,

    lambda = max over circuits zeta of G(A) of |zeta|_w / |zeta|_l ,

the weight of zeta divided by its length.

Standing assumption of Section 3.7 (page 143): the maximum cycle mean is
e; otherwise A is normalized by dividing all its entries by the maximum
cycle mean lambda, and A^k = lambda^k (lambda^{-1} A)^k, that is, in
ordinary arithmetic, (A^k)_{ij} = k lambda + ((lambda^{-1} A)^k)_{ij}.

Definition 3.94 (page 143), for a normalized n × n matrix A: a circuit
zeta of G(A) is critical if it has maximum weight |zeta|_w = e; the
critical graph G^c(A) consists of those nodes and arcs of G(A) which
belong to a critical circuit; the cyclicity of an m.s.c.s. is the gcd
of the lengths of all its circuits, and the cyclicity c(G) of a graph G
is the lcm of the cyclicities of all its m.s.c.s.'s. Q is the spectral
projector of Definition 3.103 and Theorem 3.105 (page 147), with
AQ = QA = Q^2.

Theorem 3.109 (page 149). Suppose that G(A) is strongly connected. Then
there exists a K such that A^k = Q for all k >= K, if and only if the
cyclicity of each m.s.c.s. of G^c(A) is equal to 1.

Definition 3.111 (page 150). A matrix A is cyclic if there exist d and M
such that A^{m+d} = A^m for all m >= M; the least such d is the
cyclicity of A, and A is d-cyclic. A is asymptotically cyclic if there
exists d such that, for all eta > 0, there exists M such that, for all
m >= M, sup_{ij} |(A^{m+d})_{ij} − (A^m)_{ij}|_e <= eta; the least such
d is the asymptotic cyclicity of A.

Theorem 3.112 (page 150). Any matrix is asymptotically cyclic. The
asymptotic cyclicity d of matrix A is equal to the cyclicity rho of
G^c(A). Moreover if G(A) and G(A^rho) are connected, the matrix is
rho-cyclic.

Unwinding the normalization, rho-cyclicity of lambda^{-1} A reads
(A^{m+rho})_{ij} = rho lambda + (A^m)_{ij} for all m >= M, so that for
m >= M each entry (A^m)_{ij} is lambda m plus a quantity in R ∪ {−∞}
depending only on m mod rho.

## Proof and use

**Read status: claims checked; proofs not verified.** Theorems 3.109 and
3.112 with Definitions 3.94 and 3.111 were read on the page images of
pages 143 and 148–150 of the web edition (identified on the
source digest); Theorem 3.23 and the graph definitions were read in the
text layer, and Theorem 2.14 (page 45) on the page image. The proof of
Theorem 3.109 (page 149) is a variant of that of Theorem 3.108, using
that in a strongly connected G(A) every long maximum-weight path crosses
the critical graph; the proof of Theorem 3.112 (pages 150–151) applies
Theorems 3.108 and 3.109 to B = A^rho, whose critical graph has a loop
at every node, and shows d >= rho by a circuit-length argument. Neither
proof was read past its first lines.

In the corpus, step (1) of Lemma N on
[[../wiki/theory/models_computation/L41_trajectory_forcing_kill/_proof|L41's
proof page]] cites "the max-plus cyclicity theorem for irreducible
matrices (Synchronization and Linearity, ch. 3)" for the within-component
normal form: on a strongly connected component C with at least one
edge, (A_C^{⊗l})_{xy} = lambda_C l + phi^C_{xy}(l mod gamma_C) for all
l >= L_C, with lambda_C the maximum cycle mean of C. Theorem 3.23
supplies lambda_C, and the displayed form is the rho-cyclicity of
lambda_C^{-1} A_C with gamma_C a multiple of rho. Cautions on the
locator: when the critical graph of the block has cyclicity rho = 1,
Theorem 3.109 gives the form directly (finite convergence to Q). When
rho > 1, the exact-periodicity clause of Theorem 3.112 is printed under
the hypothesis that G(A_C) and G(A_C^rho) are connected, and an
irreducible block whose graph has cyclicity c > 1 fails it -- rho is a
multiple of c, since every critical circuit is a circuit of G(A_C), so
G(A_C^rho) has no arc between the c cyclic classes; L41's dimension-3
witness, whose component {1, 2} carries a single circuit of length 2,
is such a block. The first clause of Theorem 3.112 then yields
asymptotic cyclicity only. The exact form nevertheless holds for every
irreducible matrix: it is the cyclicity theorem of, for instance,
Heidergott–Olsder–van der Woude, *Max Plus at Work* (2006), Theorem 3.9
(not held), and it follows from Theorem 3.109 applied to each cyclic
class of G(A_C^rho), on which A_C^rho is strongly connected with
critical cyclicity 1; that block reduction is not printed in this book.
This is recorded as a finding about which printed statement L41's
citation reaches, not as a gap in Lemma N's mathematics, and it is not
adjudicated here. L41 consumes the theorem at proof level; its standing
paragraph says the citation's irreducibility hypothesis was audited, but
no record of that review is retained (L41 is tier 0).
