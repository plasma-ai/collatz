---
name: regev_stephens_davidowitz_2016_reverse_minkowski_theorem
title: "Regev–Stephens-Davidowitz (2016): A reverse Minkowski theorem"
desc: |
  Proves Dadush's reverse Minkowski conjecture: a lattice all of whose
  sublattices have determinant at least one has Gaussian mass at most 3/2 at
  parameter 1/(10(log n + 2)), hence few points in every ball. Context for
  the geometry-of-numbers counts on the cycle side: short kernel vectors of
  the census linear form and the exponent lattice of L78.
tags: []
sources: []
license: CC-BY-4.0
created: 2026-09-21T17:56:01Z
updated: 2026-10-08T01:29:58Z
---

# Regev–Stephens-Davidowitz (2016): A reverse Minkowski theorem

[[_index|..]]

[[regev_stephens_davidowitz_2016_reverse_minkowski_theorem/regev_stephens_davidowitz_2016_reverse_minkowski_theorem.pdf|regev_stephens_davidowitz_2016_reverse_minkowski_theorem.pdf]]: ...

***

[Canonical PDF](regev_stephens_davidowitz_2016_reverse_minkowski_theorem.pdf).
[Full paper Markdown text](regev_stephens_davidowitz_2016_reverse_minkowski_theorem.md).
The arXiv abstract page for the held version names the Creative Commons
Attribution 4.0 license (https://arxiv.org/abs/1611.05979v6, read 2026-10-02);
the file carries the stamp "arXiv:1611.05979v6 [math.MG] 7 Jul 2022" and prints
no notice.

Oded Regev, Noah Stephens-Davidowitz, "A Reverse Minkowski Theorem,"
arXiv:1611.05979 (version 1 of 18 November 2016; the copy read for this card is
version 6 of 7 July 2022, and the labels cited here are that version's). An
extended abstract appeared in Proceedings of the 49th Annual ACM SIGACT
Symposium on Theory of Computing (STOC 2017), 941--953, DOI
10.1145/3055399.3055434, and the journal version in Annals of Mathematics 199
(2024), no. 1, 1--49, DOI 10.4007/annals.2024.199.1.1 (bibliographic data from
Crossref and the arXiv record, read 2026-10-07).

## Overview

The paper proves Dadush’s conjectured reverse form of Minkowski’s theorem for
Euclidean lattices. If a rank-$n$ lattice $\mathcal L$ has
$\det(\mathcal L')\ge 1$ for every sublattice $\mathcal L'\subseteq\mathcal L$,
then, with $t=10(\log n+2)$,
$$
\rho_{1/t}(\mathcal L)=\sum_{y\in\mathcal L}e^{-\pi t^2\lVert y\rVert^2}\le \frac32.
$$
This is Theorem 1.2, the principal result. It gives the point-counting estimate
$|\mathcal L\cap rB_2^n|\le (3/2)e^{\pi t^2r^2}$. The hypothesis asks that no
sublattice, of any rank, have covolume below one; it is essential because a
lattice may contain many short vectors in a low-dimensional dense sublattice
while having arbitrarily large total determinant, as explained in Section 1. The
classical lower point-counting theorem motivating the question is quoted as
Theorem 1.1 and is not proved as a new result.

The scale-invariant formulation uses
$$
\eta_{\det}(\mathcal L)=\max_{\mathcal L'\subseteq\mathcal L}\det(\mathcal L')^{-1/\operatorname{rank}(\mathcal L')}
$$
and the dual smoothing parameter $\eta^*(\mathcal L)$. Equation (1) gives
$$
\frac23\eta_{\det}(\mathcal L)\le \eta^*(\mathcal L)\le 10(\log n+2)\eta_{\det}(\mathcal L).
$$
The lower inequality follows from Poisson summation, equations (5)–(6), while
the upper inequality is Theorem 1.2 plus scaling. The example $\mathbb Z^n$
shows that the logarithmic loss cannot simply be replaced by a constant: Section
1 records $\eta^*(\mathbb Z^n)=\sqrt{\log n/\pi}+o(1)$.

Section 5 extends the estimate to every Gaussian parameter. Theorem 1.3 gives,
under the same determinant hypothesis, an exponentially decaying estimate below
$1/t$, a bound of the form $(Cst)^{n/2}$ for $1/t<s<t$, and
$\rho_s(\mathcal L)\le 2s^n$ for $s\ge t$. The first range is sharpened in
Theorem 5.1; the large-parameter result is Theorem 5.2; and Corollary 5.6 makes
the intermediate estimate explicit as $4(e^8st)^{n/2}$. Corollary 1.4 converts
these into uniform bounds for lattice points in shifted Euclidean balls. The
conversion is proved at the start of Section 5 using the shifted-mass inequality
of Claim 2.2. Approximate log-convexity, Theorem 5.5, supplies the interpolation
between small and large parameters, via the comparison between lattice mass and
Voronoi-cell Gaussian mass in Lemma 5.4.

The structural input is the canonical filtration of a lattice developed in
Section 2.4. Proposition 2.5 shows that its successive quotient lattices are
scalings of stable lattices, that their normalized determinants are strictly
ordered, and that stable lattices are compact, closed under duality and direct
sums, with boundary points characterized by proper stable sublattices and stable
quotients. Lemma 2.3 establishes the splitting inequality
$$
\rho_s(\mathcal L)\le \rho_s(\mathcal L')\rho_s(\mathcal L/\mathcal L')
$$
for a primitive sublattice $\mathcal L'$. Claims 2.6–2.7 and Corollary 2.9
provide the corresponding comparison for fundamental bodies and Voronoi cells.

The analytic core is Sections 3–4. Theorem 3.1 proves that, at the identity,
varying a lattice and linearly varying its fixed Voronoi cell give the same
first variation for radial integrals. Lemma 4.1 bounds lattice Gaussian mass by
the reciprocal Gaussian measure of its Voronoi cell. Theorem 4.2 says that a
symmetric convex body of volume at least one, in isotropic Gaussian position at
parameter $s\le1/[10(\log n+2)]$, has Gaussian measure at least $2/3$. Its proof
combines Bobkov’s global-maximality statement, Proposition 4.3, with the
$\ell\ell^*$ theorem quoted as Theorem 4.7 and the positional estimate proved in
Theorem 4.6. Theorem 4.12 applies the first-variation formula to show that a
local extremum of Voronoi-cell Gaussian mass is in isotropic Gaussian position.
Compactness and boundary splitting then yield the stable case by induction in
Proposition 4.14; the canonical filtration gives the general case in the proof
of Theorem 1.2.

The paper also obtains covering-radius consequences. Theorem 1.5 proves
$$
(2\pi e)^{-1/2}\mu_{\det}(\mathcal L)\le\mu(\mathcal L)\le10(\log n+10)^{3/2}\mu_{\det}(\mathcal L),
$$
as equation (2). Lemma 6.1 converts a dual Gaussian-mass estimate into a
covering-radius bound; Theorem 6.2 applies this to stable lattices; and
Proposition 6.4 passes from stable factors to arbitrary lattices using the
reverse AM–GM inequality of Lemma 6.3. Theorem 6.8 gives the stronger upper
bound $5\sqrt{\log n+1}\,L_n\mu_{\det}(\mathcal L)$ in terms of the isotropic
constant $L_n$; a universal bound for $L_n$ would require the cited Slicing
Conjecture. The paper explicitly does not obtain the sharp stable-lattice
estimate needed for Minkowski’s conjecture (3).

For extreme parameters, Theorem 1.6 proves the optimal comparison
$\rho_s(\mathcal L)\le\rho_s(\mathbb Z^n)$ when $s\le\sqrt{2\pi/(n+2)}$ or
$s\ge\sqrt{(n+2)/(2\pi)}$. Section 7 derives this from the Laplacian formula in
Claim 7.1, exclusion of local maxima in Proposition 7.2, boundary induction in
Proposition 7.3, and duality in Corollary 7.4. The all-parameter comparison
displayed as equation (4) is only proposed as a future goal, not proved. Section
8 assesses sharpness: Claim 8.1 treats $\mathbb Z^n$, Claim 8.2 counts its
points in balls, and Proposition 8.3 shows that stable random lattices nearly
attain the large-radius point-counting scale.

## Bears on

**Bears on.** A possible technique, not a consumed result. The
[[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/leads/linear_form_kernel/_index|linear-form kernel lead]]
on L526 writes the fixed-defect census at the cell $(7,5)$ as one
$\mathbb Z$-linear form whose kernel, modulo the lead's prime $P$, is a
lattice of determinant $P$ in dimension 46, so that census collisions are
short kernel vectors, and
[[../wiki/theory/g0_cycles/L78_coprime_hit_lattice/_index|L78]] bounds the
successive minima of the exponent lattice $L_p\subseteq\mathbb Z^2$ by
Minkowski's theorems. Theorem 1.2 and Corollary 1.4 run the other way: they
cap the number of lattice points in a ball of radius $r$, with any centre, by a
bound depending only on $n$ and $r$, for every lattice whose sublattices all
have determinant at least $1$. Every sublattice of $\mathbb Z^n$ meets that
hypothesis, since for an integral basis matrix $B$ the Gram determinant
$\det(B^TB)$ is a positive integer, so the count applies to the kernel lattice
but does not see its determinant $P$; and a count uniform in the centre is a
phase-blind summary of the kind that
[[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/relative_phase_wall|the relative-phase wall]]
shows cannot decide the lead's containment question alone. L78's lattice is
two-dimensional, and its evidence computes the successive minima exactly, so
there the theorem is context. No claim or lead cites the source.
