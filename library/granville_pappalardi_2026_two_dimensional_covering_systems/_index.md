---
name: granville_pappalardi_2026_two_dimensional_covering_systems
title: "Granville–Pappalardi (2026): Two dimensional covering systems and possible prime producing a^m - b^n"
desc: |
  For a prime p not dividing ab, the pairs (m, n) with p | a^m - b^n are the
  nonnegative points of one congruence lattice modulo lcm(ord_p a, ord_p b);
  for coprime a, b a square-free modulus prime to ab shares a factor with
  every a^m - b^n exactly when these lattices cover Z^2, conjectured to be
  the only obstruction to prime values. At (2, 3) this is L73's lattice.
tags: []
sources: []
license: CC-BY-4.0
created: 2026-09-05T23:37:39Z
updated: 2026-10-07T20:33:23Z
---

# Granville–Pappalardi (2026): Two dimensional covering systems and possible prime producing a^m - b^n

[[_index|..]]

[[granville_pappalardi_2026_two_dimensional_covering_systems/conjecture_1|conjecture_1]]: Predicts infinitely many prime values outside a fixed finite-prime
obstruction when neither base is a perfect power.

[[granville_pappalardi_2026_two_dimensional_covering_systems/conjecture_2|conjecture_2]]: Extends the prime-value conjecture with exponent coprimality conditions for
bases having maximal perfect-power exponents.

[[granville_pappalardi_2026_two_dimensional_covering_systems/corollary_1|corollary_1]]: Characterizes a fixed finite-prime obstruction for all exponent pairs by a
two-dimensional covering system.

[[granville_pappalardi_2026_two_dimensional_covering_systems/granville_pappalardi_2026_two_dimensional_covering_systems.pdf|granville_pappalardi_2026_two_dimensional_covering_systems.pdf]]: ...

[[granville_pappalardi_2026_two_dimensional_covering_systems/proposition_3|proposition_3]]: Represents all nonnegative exponent pairs giving divisibility by a fixed
prime as one uniquely reduced two-dimensional congruence lattice.

***

Andrew Granville and Francesco Pappalardi, *Two dimensional covering systems
and possible prime producing $a^m-b^n$*, arXiv:2601.10296v2,
11 April 2026,
[DOI 10.48550/arXiv.2601.10296](https://doi.org/10.48550/arXiv.2601.10296).

The retained
[13-page PDF](granville_pappalardi_2026_two_dimensional_covering_systems.pdf) is
arXiv v2. The arXiv record says that v2 replaces the original submission of 15
January 2026 and corrects a mistake found by a referee. The record inspected on
5 September 2026 listed no journal reference. All result pages therefore cite
v2; no claim is made that the v1 statements are interchangeable. The arXiv
record (https://arxiv.org/abs/2601.10296, read 2026-10-02) names the Creative
Commons Attribution 4.0 license.

The paper begins with the finite-prime obstruction

$$
\gcd(41^m-34^n,3\cdot5\cdot7)>1
\qquad(m,n\geq0).
$$

For general $a,b$, condition (1.1) asks for an integer $Q$ such that

$$
\gcd(a^m-b^n,Q)>1
\qquad\text{for all positive integers }m,n.
$$

The paper's conjectures predict that this is the only obstruction, with an
adjusted coprimality condition when $a$ or $b$ is a perfect power.

For its Section 2 classification, the source fixes positive integers $a,b,Q$
with $\gcd(a,b)=1$, takes $Q$ to be square-free, and assumes
$\gcd(Q,ab)=1$. Corollary 1's standalone opening repeats only the last of
these conditions. The global positivity and square-freeness conventions are
retained on its result page because they are needed for the stated minimality
equivalence.

For integers $u,v,r$ with $r\geq1$, put

$$
S(u,v,r)=\{(m,n)\in\mathbb Z^2:mv\equiv nu\pmod r\}.
$$

A finite set of triples is a two-dimensional covering system when the
corresponding sets $S(u,v,r)$ cover $\mathbb Z^2$.
[[granville_pappalardi_2026_two_dimensional_covering_systems/proposition_3|Proposition 3]]
turns divisibility by a fixed prime into one uniquely reduced such lattice,
and
[[granville_pappalardi_2026_two_dimensional_covering_systems/corollary_1|Corollary 1]]
classifies the obstruction for a fixed $Q$ by a two-dimensional covering. The
print writes the lattices as a set; its minimality clause is read here with
the lattices indexed by the primes dividing $Q$, so equal lattice sets arising
from different primes remain separate entries.

## Compiled scope

The introduction, Conjectures 1--2, the definitions in Section 2.1,
Proposition 3, and Corollary 1 were read on PDF pp. 1--5. Their statements are
transcribed below. Proofs, computations, and the later classification and
construction sections were not compiled or independently checked.

## Results and conjectures

- [[granville_pappalardi_2026_two_dimensional_covering_systems/conjecture_1|Conjecture 1]]
- [[granville_pappalardi_2026_two_dimensional_covering_systems/conjecture_2|Conjecture 2]]
- [[granville_pappalardi_2026_two_dimensional_covering_systems/proposition_3|Proposition 3]]
- [[granville_pappalardi_2026_two_dimensional_covering_systems/corollary_1|Corollary 1]]

## Bears on

**Bears on.** At $(a,b)=(2,3)$,
[[granville_pappalardi_2026_two_dimensional_covering_systems/proposition_3|Proposition 3]]
describes the object of
[[../wiki/theory/g0_cycles/L73_divisor_lattice_structure/_index|L73, the divisor-lattice structure claim of the cycle area]]:
for a prime $p\nmid6$, the pairs $(m,n)\in\mathbb Z_{\geq0}^2$ with
$p\mid2^m-3^n$ are the nonnegative points of one lattice modulo
$\operatorname{lcm}(\operatorname{ord}_p2,\operatorname{ord}_p3)$, which the
paper writes as a unique reduced triple $(u,v,L)$ and L73 as its relation
lattice $L_p$ with the second coordinate negated. The source is a published
statement of that structure and of a normal form for it, a possible second
reference beside L73's in-tree proof rather than a consumed result; its proof
was not checked here. Corollary 1's covering criterion asks when one modulus
shares a factor with every $a^m-b^n$, a different question from the
divisibility $D\mid\rho$ that the cycle equation $x_{\min}D=\rho$ imposes at a
single pair, and the prime-value Conjectures 1 and 2 bear on no claim of the
corpus. No lead consumes the source.
