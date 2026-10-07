---
name: bell_coons_rowland_2013_mahler_dichotomy/theorem_1
desc: |
  The simultaneous differential and Mahler conditions imply rationality.
tags: []
sources: []
created: 2026-09-05T00:00:00Z
updated: 2026-10-07T08:11:02Z
---

# bell_coons_rowland_2013_mahler_dichotomy/theorem_1

***

Source: [[bell_coons_rowland_2013_mahler_dichotomy/_index|Bell–Coons–Rowland]],
journal print, Theorem 1 and the k-Mahler definition (2), both on p. 3.
The authors attribute this result to Bézivin and supply a new proof.
Read status: **claims checked**; proofs not verified.

Fix an integer $k\ge2$. Let $F(z)\in\mathbb C[\![z]\!]$ be $k$-Mahler, meaning
that there exist a non-negative integer $d$ and polynomials
$a_0,\ldots,a_d\in\mathbb C[z]$ with $a_0a_d\ne0$ such that

$$
\sum_{i=0}^{d}a_i(z)F(z^{k^i})=0.
$$

If $F$ is D-finite, then $F\in\mathbb C(z)$. Here D-finite means that
$F$ satisfies a nontrivial homogeneous linear differential equation with
polynomial coefficients:

$$
\sum_{j=0}^{s}b_j(z)F^{(j)}(z)=0,
\qquad b_j\in\mathbb C[z]\text{ not all zero}.
$$

This is a function-level result. In particular, combined with the standard
fact that algebraic series are D-finite, it yields the rational-or-transcendental
dichotomy for Mahler series. It does not say that a transcendental Mahler
function has no algebraic special values. Such a conclusion needs a value
theorem with its own regularity and convergence hypotheses.

The source explains that its proof reduces to rationality of a meromorphic
Mahler function with finitely many singularities. That is a description of
the paper's mechanism, not a retained proof audit. This page does not extract
the separate natural-boundary theorem or transfer it to a p-adic disc.
