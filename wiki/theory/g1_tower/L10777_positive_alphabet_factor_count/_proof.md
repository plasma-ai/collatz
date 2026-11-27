---
name: theory/g1_tower/L10777_positive_alphabet_factor_count/_proof
desc: |
  A sharp formal divisibility count for positive coefficient alphabets, with the singleton exception explicit.
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g1_tower/L10777_positive_alphabet_factor_count/_proof

***

Let $\Psi_G=(x^G-1)/(x-1)$ and let $P\mid\Psi_G$ be monic of degree $k$.
Reduce $C$ modulo $P$. The last $G-k$ coefficients determine the first $k$
uniquely, because the powers $1,x,\ldots,x^{k-1}$ are a basis modulo $P$.
Monicity makes the determined coefficients integer linear combinations of
the free ones. Thus at most $|D|^{G-k}$ choices can succeed.

Suppose $|D|\ge2$ and equality holds. Every assignment of the free
coefficients then completes. A determined coefficient has the form
$\sum_j a_j c_j$, with integer $a_j$. Its range over independent $c_j\in D$
has diameter

$$(\max D-\min D)\sum_j|a_j|.$$

Its range lies in $D$, so $\sum_j|a_j|\le1$. Zero and minus a coordinate
cannot belong to a positive alphabet. Therefore each determined coefficient
copies exactly one free coordinate.

The whole rational solution space $\{C:\deg C<G,\ P\mid C\}$ consequently
consists of coefficient vectors constant on a partition into $G-k$ classes.
This statement holds on the whole space: the coefficient relations are
linear identities obtained by polynomial reduction, not only observations
on alphabet points. Because $P\mid x^G-1$, the space is invariant under
cyclic shift. Its equality partition is therefore translation invariant on
$\mathbb Z/G\mathbb Z$.

To see the resulting form directly, the class of zero is a subgroup:
translation invariance makes differences of equivalent indices equivalent
to zero. Every class is a coset of that subgroup. Thus the classes are the
residue classes modulo a divisor $p$ of $G$, with $p=G-k$. The space is
exactly the space of $p$-periodic coefficient vectors. Its monic generator is

$$1+x^p+\cdots+x^{G-p}=\frac{x^G-1}{x^p-1}.$$

This generator is $P$, by equality of the spaces and their least monic
degree-$k$ members. Conversely this factor permits exactly $|D|^p$ periodic
choices, proving sharpness.

For $|D|=1$, the only polynomial is $c\Psi_G$, and every permitted $P$
divides it. Thus the count and its upper bound both equal one. For example
$G=4$, $P=x+1$ is not a repetition factor of the displayed form, yet attains
equality for a singleton alphabet.

All assertions concern formal factors. Homogenizing gives a corresponding
factor of a block numerator, but says nothing about divisibility by the
remaining specialized integer denominator. The evidence checks all products
of nontrivial cyclotomic factors for $2\le G\le8$ and the alphabets
$\{1\},\{1,2\},\{5,11\},\{5,7,11\}$: 112 cases, including nine singleton
exceptions and 57 nondegenerate equalities. The proof above, not those finite
counts, establishes the general statement.
