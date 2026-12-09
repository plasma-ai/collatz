---
name: evertse_ferretti_2013_quantitative_subspace/proposition_4_4
title: "Proposition 4.4: small-parameter cover and printed quantifier"
desc: "The printed single-space claim is separated from the finite-union conclusion supported by its class argument."
tags: []
sources:
- Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem, Annals of Mathematics 177 (2013), 513-590.
created: 2026-10-27T17:25:42Z
updated: 2026-12-09T06:13:11Z
---

# Proposition 4.4: small-parameter cover and printed quantifier

[[evertse_ferretti_2013_quantitative_subspace/_index|Source and edition]]

***

## Printed statement, with a qualification

Use the complete
[[evertse_ferretti_2013_quantitative_subspace/definitions|common twisted-height data]],
and let $d=[K:\mathbb Q]$ and $A\ge1$. Put

$$
S_Q(K)=\{x\in K^n:H_{\mathcal L,c,Q}(x)
 \le\Delta_{\mathcal L}^{1/n}Q^{-\delta}\}.
$$

Proposition 4.4, journal pp 527–528 (files 15–16), prints the following
quantifiers: there are proper $K$-linear spaces $T_1,\ldots,T_t\subset K^n$,
with $t\le(80n)^{nd}$, such that for every

$$
A\le Q<2A^{1+\delta/2}
$$

there is one $T_i$ containing **all** of $S_Q(K)$. The upper endpoint is
excluded; $A=1$ is allowed. This single-space-per-$Q$ assertion is not
retained as a valid premise: the example below contradicts it. The May 3,
2012 author preprint pp 19–20 has the same quantifier.

## What the class argument supports

The weaker conclusion is a fixed finite cover of the union over the
parameter interval:

$$
\bigcup_{A\le Q<2A^{1+\delta/2}}S_Q(K)
 \subseteq\bigcup_{i=1}^tT_i,\qquad t\le(80n)^{nd}.
$$

This is an author interpretation of the printed proof, not a published
erratum or an independently accepted replacement theorem. Its mechanism
can be checked without substituting the stronger quantifier:

For any point in that union the comparison of weights gives
$H_{\mathcal L,c,A}(x)<2\Delta_{\mathcal L}^{1/n}A^{-\delta/2}$, as in
(4.8). At each infinite place transform the local evaluations using the
fixed $A$ and weights. Lemma 4.3 partitions $\mathbb C^n$ into at most
$(20n)^nM^2$ subsets on each of which every determinant of $n$ vectors is
at most $M^{-1}$ times the product of their sup norms. With $M=2^n$,
the combined classes over all infinite places number at most $(80n)^{nd}$.

Within one class the archimedean determinant estimate, the finite-place
ultrametric estimate and the product formula give, for $n$ such points,

$$
\prod_{v\in M_K}\|\det(x_1,\ldots,x_n)\|_v
 < M^{-1}(2A^{-\delta/2})^n=A^{-n\delta/2}\le1.
$$

A nonzero determinant would have product one. Thus each class spans a
proper $K$-space, independently of the choice of $Q$ in the interval.
Nothing in this argument puts different classes at the same $Q$ into the
same space. The norm factors in Lemma 4.3's (4.7) are necessary: display
(4.9) omits them, while the following determinant estimate uses them.
This page uses (4.7), not that abbreviated display as a stronger inequality.
Lemma 4.3's externally cited proof has not been re-derived here.

This interval count does not justify the final numerical simplification
in the proof of Theorem 2.2. Its
[[evertse_ferretti_2013_quantitative_subspace/theorem_2_2|separate global union bound and count gap]]
keep that issue distinct from the conditional interval cover.

## Rational witness against the printed single-space quantifier

The repository's L8173 example uses $K=\mathbb Q$, $n=2$ and local forms
$(X,Y)$ at every place except $2$, where they are $(X+Y,Y)$.
Only the weights at $2$ are nonzero, with $(c_{1,2},c_{2,2})=(-1/2,1/2)$.
The three distinct forms have $H_{\mathcal L}=\Delta_{\mathcal L}=1$;
all local tuples have full rank, local weight sums are zero and the sum
of local maximal weights is $1/2$.

Choose $R=3$, $\delta=1/4$, $A=Q=2$. The vectors $(1,1)$ and $(1,-1)$
both have twisted height $2^{-1/2}<2^{-1/4}$ and determinant $-2$.
Hence $S_2(\mathbb Q)$ cannot lie in a proper rational subspace of
$\mathbb Q^2$, however many spaces the list contains. It can lie in a
finite union of proper spaces. This example is within the printed
interval and within the small-Q range $Q<C_0=16$; it says nothing against
the large-Q theorem.

## Coverage

**Read status: printed statement and qualification checked; source proof not
verified.** Journal pp 525–530 (files 13–18) were read on images for the
common assumptions, Proposition 4.2, Lemma 4.3's statement, Proposition
4.4's statement and class proof, and its use in Theorem 2.2. The author's
May 2012 pp 19–20 were compared on images in the stated scope only. The
witness was checked by substitution into the source definitions; this is
an author check and does not promote the corpus claim or repair.
