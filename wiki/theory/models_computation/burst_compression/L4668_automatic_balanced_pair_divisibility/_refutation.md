---
name: theory/models_computation/burst_compression/L4668_automatic_balanced_pair_divisibility/_refutation
title: "Automatic full balanced-pair divisibility: refutation"
desc: "A single defective alternating pair realizes a pole at one."
tags: []
sources: []
created: 2026-10-29T00:30:00Z
updated: 2026-10-29T00:30:00Z
---

# Automatic full balanced-pair divisibility: refutation

***

Let $\epsilon_j=j\bmod2$, except $\epsilon_{98}=1$ and
$\epsilon_{99}=0$. This is one fixed infinite balanced-pair word.
At $n=6$, $M=108$, its terminal columns are $4,\ldots,12$ and
the even pivot columns are $4,6,8$. The Gaussian denominator is

$$
 D=Y^6(1-Y^4)(1-Y^8).
$$

The literal integer polynomials $R$ in
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/integral_graphs/degree_and_folding/odd_lifts/evidence/_index|the pole input]] have degree $84$,
satisfy every original row $AR=0$, and obey

$$
 R_k=(Y-1)g_k\quad(k\in\mathcal F),\qquad
 (R_4(1),R_6(1),R_8(1))=(-1,2,-1),\qquad \deg g=83.
$$

Every $g_k$ is integral. The separately retained numerator vector $N$
satisfies

$$
 (Y-1)N=-DR_{\mathcal P},\qquad
 A_{\mathcal P}N=D A_{\mathcal F}g.
$$

The even rows and the invertibility of $B$ imply $N=UCg$.
The odd rows then imply $Sg=0$. Each component of $N$ is divisible
by $Y^6$ and by exactly one power of $Y-1$, whereas $D$ has order
two at one. Thus $D\nmid N$ and $R^*=R/(Y-1)$ has a genuine
simple pole with the displayed nonzero residues. All these identities
are checked over $\mathbb Z[Y]$, without a modular-rank inference.

The exact input is part of the statement's finite evidence; its replay
reconstructs the matrix directly from the specified infinite word.
The counterexample's specified free constant is even. No claim about
all odd residual vectors follows from this example alone. In particular
it does not refute the cofinal odd supplier, and its formal word is not
an ordinary divergent Collatz witness. The eventual-alternation source
exclusion already applies to its possible ordinary-source question.

The repair is to retain the actual remaining cyclotomic factors, as in
[[theory/models_computation/burst_compression/L4667_balanced_pair_cyclotomic_clearing/_index|the clearing theorem with its full degree and height charges]].
