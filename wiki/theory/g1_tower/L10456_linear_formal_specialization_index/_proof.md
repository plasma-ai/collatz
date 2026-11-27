---
name: theory/g1_tower/L10456_linear_formal_specialization_index/_proof
title: Proof of the entire linear formal image and its exact specialization index
desc: A primitive cofactor generator gives the complete polynomial kernel; its value at two can lose odd prime factors five and thirteen.
created: 2026-10-29T01:55:00Z
updated: 2026-10-29T02:05:24Z
---

# Proof of the entire linear formal image and its exact specialization index

This proves [[theory/g1_tower/L10456_linear_formal_specialization_index/_index|L10456]] at author standing.
The square augmented matrix at $u=2$ has nonzero determinant modulo
three, by the normal-order hypothesis. Hence $D(u)$ has row rank
$M-1$ over $\mathbb Q(u)$, where $M=n-1$. The signed cofactor
vector $q$ spans its one-dimensional fraction-field kernel.
Write $q=g_0v$, dividing by its entire polynomial gcd in the UFD
$\mathbb Z[u]$. The coordinates of $v$ have gcd one, including
integer content.

Every polynomial kernel vector is $sv$ over $\mathbb Q(u)$.
Writing $s=A/B$ in coprime UFD terms, each irreducible factor of $B$
would have to divide every coordinate of $v$. Thus $B$ is a unit,
and $s\in\mathbb Z[u]$. This proves the complete polynomial-kernel
identity; no saturation is silently added.

The head identity $h(q)(2)=g_0(2)h(v)(2)$ has ternary-unit left side.
Both right factors are integers, so both are ternary units. Thus $v$
itself supplies a head. Every nonzero polynomial multiple increases
the largest coordinate degree by its own degree, proving the exact
minimum cap.

All integer values of a multiplier $s(2)$ occur already for constant
polynomials. The full specialization image is therefore $\mathbb Z v(2)$.
The specialized matrix also has rank $M-1$ over $\mathbb Q$. The
primitive integer generator on that rational line is $v(2)/g$, where
$g$ is the gcd of its coordinates. Its head remains a ternary unit
because $3\nmid g$, and the index is exactly $g$.

The numerical examples are proved by the retained polynomial witnesses
in the linked evidence. For each of the four orders the verifier
reconstructs the literal coefficients, checks the square rank modulo
three, every polynomial kernel equation, the complete coordinate gcd,
and the unit head. It also reconstructs the raw cofactor divisor by a
fraction-free polynomial determinant. The removed polynomial gcds
are respectively $u^{123},u^{258},u^{426},u^{626}$; their specializations
are retained exactly. Evaluation of the primitive vectors then gives
the stated indices, including the odd primes five and thirteen.

Because both scalar lattices have rank one and their primitive head is
a unit, the least scalar head norm is exactly $\|v(2)\|_1/g$ and the
least specialized formal-head norm is exactly $\|v(2)\|_1$.
The paid formal coefficient norm of $v$ is an upper bound, not a
minimum over its polynomial multiples. Nothing here asserts the
corresponding degree-four image index or excludes cheaper cofinal orders.
