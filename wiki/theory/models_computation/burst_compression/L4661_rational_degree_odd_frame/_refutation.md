---
name: theory/models_computation/burst_compression/L4661_rational_degree_odd_frame/_refutation
title: "Rational degree and odd frames: counterexamples"
desc: "Characteristic-two minimal indices obstruct the entire integral constant image, while exact one-degree padded frames repair the finite instances."
tags: []
sources: []
created: 2026-10-28T18:40:00Z
updated: 2026-10-28T18:40:00Z
---

# Rational degree and odd frames: counterexamples

***

Use the local bit convention $\epsilon_{M+1-2n+j}=b_j$.
The exact retained windows are

- $n=8$: $b=01101001011010011001011$;
- $n=10$: $b=00110110100101101001100101101$.

The executable inputs give the authoritative complete bit lists. Their
rational indices, certified by exact lifted row-reduced bases and a
complete good-prime module calculation, are respectively

$$(38,38,38,39,39,41,43,48,58),$$

$$(61,61,61,61,61,61,61,64,73,80,90).$$

Over $\mathbb F_2[Y]$ the exact lists are

$$(38,38,38,39,39,40,44,47,59),$$

$$(61,61,61,61,61,61,61,63,74,79,91).$$

For a complete minimal polynomial basis over a field, evaluation at zero
on $K_L$ has rank equal to the number of indices at most $L$. To see this,
the polynomial kernel is saturated in the free module: its quotient is
isomorphic to the image of $A$, a torsion-free module over the PID.
It is therefore a direct summand, and every module basis remains
independent after evaluation at zero. The predictable-degree property
writes each degree-$L$ relation as $\sum p_jR_j$, with
$\deg p_j\le L-d_j$. Exactly the basis vectors with $d_j\le L$ can
contribute constants, proving the rank formula. The unit pivot makes
projection of constant relations onto free constants injective.

Every integral relation reduces to a characteristic-two relation.
Thus at degree 58 the first window has free constant rank at most 8,
and at degree 90 the second has rank at most 10. The retained integral
families attain these ranks. They cannot contain full odd frames, despite
having full rational specialization rank at those degrees.

At degrees 59 and 91, respectively, retained integer relations have odd
free constant determinant, coefficient heights $H_f=52$ and $1756$,
and complete L4498 price bit lengths 410 and 620. Both prices are below
$R_n$. Every original equation and denominator is checked. This is an
exact finite repair, not a theorem that $d_{\max}(\mathbb F_2)$ always
suffices for an integral frame or that one degree of padding always works.

The words are shifted Thue-Morse windows generated at indices
$17n,\ldots,20n-2$ and placed in the local interval above. The shift
relative to the unshifted word at $M=18n$ is $n-1$ and varies with $n$.
These fixtures do not represent one fixed Thue-Morse source cofinally.
The distinction has no effect on the exact all-window counterexamples.
Author-recorded finite evidence; no independent or formal verification.
